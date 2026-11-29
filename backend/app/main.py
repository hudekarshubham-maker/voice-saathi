import os, re, sqlite3
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DB = os.getenv("DATABASE_PATH", str(Path(__file__).resolve().parent.parent / "voice_saathi.db"))
SEEDS = [
    ("1234567890", "Asha Patil", 850, "2026-12-05"),
    ("9876543210", "Ramesh Shinde", 1240, "2026-12-10"),
    ("5550011223", "Meena Deshmukh", 460, "2026-12-15"),
]

def connect():
    Path(DB).parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    with connect() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS bills(
          consumer TEXT PRIMARY KEY, name TEXT, amount INTEGER, due TEXT,
          status TEXT DEFAULT 'PENDING', txn TEXT)""")
        c.execute("""CREATE TABLE IF NOT EXISTS payments(
          txn TEXT PRIMARY KEY, consumer TEXT, amount INTEGER, created TEXT)""")
        for row in SEEDS:
            c.execute("INSERT OR IGNORE INTO bills(consumer,name,amount,due) VALUES(?,?,?,?)", row)

def bill_for(number):
    with connect() as c:
        row = c.execute("SELECT * FROM bills WHERE consumer=?", (number,)).fetchone()
        return dict(row) if row else None

app = FastAPI(title="Voice Saathi API", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup():
    init_db()

class Chat(BaseModel):
    message: str = Field(min_length=1, max_length=500)
    language: str = "mr-IN"
    consumer_number: str | None = None

class Pay(BaseModel):
    consumer_number: str = Field(pattern=r"^\d{10}$")
    confirmed: bool

def lang_code(language):
    return "mr" if language.startswith("mr") else "hi" if language.startswith("hi") else "en"

TEXT = {
 "mr": {
  "ask":"कृपया तुमचा १० अंकी ग्राहक क्रमांक सांगा.",
  "missing":"हा क्रमांक डेमो यादीत सापडला नाही. कृपया पुन्हा तपासा.",
  "bill":"{name}, तुमचे वीज बिल ₹{amount} आहे. देय तारीख {due} आहे. पेमेंट करायचे आहे का?",
  "paid":"हे बिल आधीच भरलेले आहे.",
  "unknown":"माफ करा, मला समजले नाही. वीज बिल तपासायचे आहे का?"
 },
 "hi": {
  "ask":"कृपया अपना १० अंकों का उपभोक्ता नंबर बताइए.",
  "missing":"यह नंबर डेमो रिकॉर्ड में नहीं मिला। कृपया दोबारा जांचें।",
  "bill":"{name}, आपका बिजली बिल ₹{amount} है। अंतिम तारीख {due} है। क्या आप भुगतान करना चाहते हैं?",
  "paid":"यह बिल पहले ही जमा हो चुका है।",
  "unknown":"माफ कीजिए, मैं समझ नहीं पाया। क्या आप बिजली बिल चेक करना चाहते हैं?"
 },
 "en": {
  "ask":"Please say your 10-digit electricity consumer number.",
  "missing":"I could not find that number in the demo records. Please check and try again.",
  "bill":"{name}, your electricity bill is ₹{amount}, due on {due}. Would you like to pay it?",
  "paid":"This bill is already marked as paid.",
  "unknown":"Sorry, I did not understand. Would you like to check an electricity bill?"
 }
}

def reply(lang, key, **kwargs):
    return TEXT[lang][key].format(**kwargs)

@app.get("/health")
def health():
    return {"status":"ok", "service":"voice-saathi"}

@app.get("/api/demo-bills")
def demo_bills():
    return {"records":[{"consumer_number":n,"customer_name":name,"amount":amt,"due_date":due} for n,name,amt,due in SEEDS]}

@app.post("/api/assistant")
def assistant(data: Chat):
    lang = lang_code(data.language)
    text = data.message.strip().lower()
    yes = {"yes","yes please","ok","okay","confirm","pay","pay now","हो","होय","करा","हां","हाँ","कर दो","ठीक है"}
    no = {"no","no thanks","नाही","नको","नहीं","मत करो"}
    if data.consumer_number and text in yes:
        b = bill_for(data.consumer_number)
        if b and b["status"] != "PAID":
            return {"reply":"पेमेंटची पुष्टी झाली." if lang=="mr" else "भुगतान की पुष्टि हुई।" if lang=="hi" else "Payment confirmed. Processing your demo payment.","intent":"PAYMENT_CONFIRMATION","next_step":"PAYMENT_CONFIRMED","consumer_number":data.consumer_number,"bill":b}
    if text in no:
        return {"reply":"ठीक आहे. पेमेंट केलेले नाही." if lang=="mr" else "ठीक है, भुगतान नहीं किया गया।" if lang=="hi" else "No problem. No payment was made.","intent":"DECLINED","next_step":"DONE"}
    match = re.search(r"(?<!\d)(\d{10})(?!\d)", text)
    number = match.group(1) if match else data.consumer_number
    if number:
        b = bill_for(number)
        if not b:
            return {"reply":reply(lang,"missing"),"intent":"LOOKUP","next_step":"COLLECT_NUMBER"}
        if b["status"] == "PAID":
            return {"reply":reply(lang,"paid"),"intent":"STATUS","next_step":"DONE","consumer_number":number,"bill":b}
        return {"reply":reply(lang,"bill",name=b["name"],amount=b["amount"],due=b["due"]),"intent":"BILL_LOOKUP","next_step":"CONFIRM_PAYMENT","consumer_number":number,"bill":b}
    keywords = ["bill","electricity","light","वीज","लाईट","बिल","बिजली","bijli","भरा","pay"]
    if any(k in text for k in keywords):
        return {"reply":reply(lang,"ask"),"intent":"BILL_LOOKUP","next_step":"COLLECT_NUMBER"}
    return {"reply":reply(lang,"unknown"),"intent":"UNKNOWN","next_step":"WELCOME"}

@app.get("/api/bills/{consumer}")
def get_bill(consumer: str):
    if not re.fullmatch(r"\d{10}", consumer):
        raise HTTPException(400, "Consumer number must contain 10 digits")
    b = bill_for(consumer)
    if not b:
        raise HTTPException(404, "Bill not found")
    return b

@app.post("/api/payments")
def payment(data: Pay):
    if not data.confirmed:
        raise HTTPException(400, "Explicit confirmation is required")
    b = bill_for(data.consumer_number)
    if not b:
        raise HTTPException(404, "Bill not found")
    if b["status"] == "PAID":
        raise HTTPException(409, "Bill is already paid")
    txn = "VS" + uuid4().hex[:10].upper()
    created = datetime.now(timezone.utc).isoformat()
    with connect() as c:
        c.execute("INSERT INTO payments VALUES(?,?,?,?)", (txn,data.consumer_number,b["amount"],created))
        c.execute("UPDATE bills SET status='PAID', txn=? WHERE consumer=?", (txn,data.consumer_number))
    return {"success":True,"transaction_id":txn,"amount":b["amount"],"created_at":created,"status":"SUCCESS","bill":bill_for(data.consumer_number),"simulation":True}


# Serve the production Vite build from the same service on Render.
# API routes above take precedence; all other paths are handled by the SPA.
FRONTEND_DIST = Path(os.getenv("FRONTEND_DIST", "/app/frontend_dist"))
if FRONTEND_DIST.is_dir():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIST), html=True), name="frontend")
