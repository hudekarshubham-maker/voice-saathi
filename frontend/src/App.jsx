import {useEffect,useRef,useState} from 'react';
import {Mic,MicOff,Send,RotateCcw,Volume2,Zap,ReceiptText,CheckCircle2,ShieldCheck,Languages} from 'lucide-react';
const LANGS=[{code:'mr-IN',name:'मराठी'},{code:'hi-IN',name:'हिन्दी'},{code:'en-IN',name:'English'}];
const WELCOME={'mr-IN':'नमस्कार! मी Voice Saathi. तुमचे वीज बिल तपासण्यासाठी तुमचा १० अंकी ग्राहक क्रमांक सांगा.','hi-IN':'नमस्ते! मैं Voice Saathi हूं। बिजली बिल चेक करने के लिए अपना १० अंकों का उपभोक्ता नंबर बताइए।','en-IN':'Namaste! I am Voice Saathi. Say “check my electricity bill” to get started.'};
const DEMOS=[['Asha Patil','1234567890','₹850'],['Ramesh Shinde','9876543210','₹1,240'],['Meena Deshmukh','5550011223','₹460']];
export default function App(){
 const [language,setLanguage]=useState('mr-IN'),[messages,setMessages]=useState([]),[draft,setDraft]=useState('');
 const [listening,setListening]=useState(false),[busy,setBusy]=useState(false),[bill,setBill]=useState(null),[receipt,setReceipt]=useState(null),[error,setError]=useState('');
 const recognition=useRef(null),bottom=useRef(null);
 useEffect(()=>{bottom.current?.scrollIntoView({behavior:'smooth'});},[messages,bill,receipt]);
 useEffect(()=>()=>{recognition.current?.stop();window.speechSynthesis?.cancel();},[]);
 function say(text){if(!window.speechSynthesis)return;window.speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang=language;u.rate=.92;window.speechSynthesis.speak(u);}
 function add(role,text){setMessages(m=>[...m,{id:Date.now()+Math.random(),role,text,time:new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})}]);}
 function welcome(){if(messages.length)return;add('assistant',WELCOME[language]);say(WELCOME[language]);}
 async function completePayment(number){
  setBusy(true);setError('');
  try{const r=await fetch('/api/payments',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({consumer_number:number,confirmed:true})});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Payment failed');setReceipt(d);setBill(d.bill);const msg=language.startsWith('mr')?'पेमेंट यशस्वी झाले. व्यवहार क्रमांक '+d.transaction_id:language.startsWith('hi')?'भुगतान सफल हुआ। ट्रांज़ैक्शन नंबर '+d.transaction_id:'Payment successful. Transaction ID '+d.transaction_id;add('assistant',msg);say(msg);}catch(e){setError(e.message);}finally{setBusy(false);}
 }
 async function send(value){
  const text=(value??draft).trim();if(!text||busy)return;setDraft('');setError('');add('user',text);setBusy(true);
  try{const r=await fetch('/api/assistant',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:text,language,consumer_number:bill?.consumer||null})});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Assistant unavailable');add('assistant',d.reply);say(d.reply);if(d.bill)setBill(d.bill);if(d.next_step==='COLLECT_NUMBER')setBill(null);if(d.next_step==='PAYMENT_CONFIRMED'&&d.consumer_number){setBusy(false);await completePayment(d.consumer_number);}}
  catch(e){setError(e.message);}finally{setBusy(false);}
 }
 function listen(){
  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR){setError('Speech recognition is not supported here. Use text entry or demo accounts.');return;}
  welcome();const rec=new SR();rec.lang=language;rec.interimResults=false;rec.maxAlternatives=3;
  rec.onstart=()=>{setListening(true);setError('');};rec.onresult=e=>{const t=e.results[0][0].transcript;setDraft(t);send(t);};
  rec.onerror=e=>{setError(e.error==='no-speech'?'No speech detected. Move closer to the microphone and try again.':'Voice input issue: '+e.error+'. You can type instead.');setListening(false);};
  rec.onend=()=>setListening(false);recognition.current=rec;rec.start();
 }
 function reset(){recognition.current?.stop();window.speechSynthesis?.cancel();setMessages([]);setBill(null);setReceipt(null);setDraft('');setError('');}
 return <main className="shell">
 <header><div className="brand"><span className="logo"><Zap fill="currentColor"/></span><span><b>Voice Saathi</b><small>बोलिए, और काम हो जाएगा</small></span></div><label className="lang"><Languages size={17}/><select value={language} onChange={e=>setLanguage(e.target.value)}>{LANGS.map(l=><option key={l.code} value={l.code}>{l.name}</option>)}</select></label></header>
 <section className="hero"><small>● YOUR VOICE, YOUR SAATHI</small><h1>Digital help,<br/><em>just by speaking.</em></h1><p>Check your electricity bill in Marathi, Hindi or English. No complicated forms. No typing required.</p></section>
 <section className="layout"><article className="chat card">
 <div className="heading"><div><small>VOICE ASSISTANT</small><h2>How can I help?</h2></div><button className="iconbtn" onClick={reset}><RotateCcw/></button></div>
 <div className={'micwrap '+(listening?'listening':'')}><button className="mic" onClick={()=>listening?recognition.current?.stop():listen()}>{listening?<MicOff/>:<Mic/>}</button></div><div className="status">{listening?'Listening… speak now':busy?'Thinking…':'Tap the microphone to speak'}</div><div className="hint">Try: “Mala light bill bharaycha aahe”</div>
 <div className="messages">{messages.length===0?<div className="empty"><span>✦</span><b>Start a conversation</b><p>Ask to check your electricity bill. Your assistant will guide you one step at a time.</p><button onClick={welcome}>Hear welcome message <Volume2 size={15}/></button></div>:messages.map(m=><div className={'line '+m.role} key={m.id}><div className="bubble"><small>{m.role==='assistant'?'VOICE SAATHI':'YOU'}</small><p>{m.text}</p><time>{m.time}</time></div></div>)}<div ref={bottom}/></div>
 <form className="entry" onSubmit={e=>{e.preventDefault();send();}}><input value={draft} onChange={e=>setDraft(e.target.value)} placeholder="Or type what you would say…"/><button disabled={!draft.trim()||busy}><Send size={18}/></button></form>
 <div className="footnote"><span><ShieldCheck size={14}/> Demo only · No real payment</span><button onClick={()=>{const m=[...messages].reverse().find(x=>x.role==='assistant');if(m)say(m.text)}} disabled={!messages.length}><Volume2 size={14}/> Repeat</button></div>{error&&<div className="error">{error}</div>}
 </article><aside className="side"><article className="card bill"><div className="billtop"><ReceiptText/><small>DEMO BILL</small></div><h3>Your electricity bill</h3>
 {bill?<><small className="muted">TOTAL OUTSTANDING</small><div className="amount">₹{Number(bill.amount).toLocaleString('en-IN')}</div><div className="details"><span>Consumer</span><b>{bill.name}</b><span>Consumer number</span><b>{bill.consumer}</b><span>Due date</span><b>{bill.due}</b><span>Status</span><b className={bill.status==='PAID'?'green':'amber'}>{bill.status}</b></div>{bill.status!=='PAID'&&!receipt&&<button className="pay" disabled={busy} onClick={()=>completePayment(bill.consumer)}>Confirm simulated payment →</button>}</>:<div className="placeholder"><i/><i/><i/><p>Your bill details will appear here after you share your consumer number.</p></div>}</article>
 {receipt&&<article className="card receipt"><CheckCircle2/><h3>Payment successful!</h3><p>Demo transaction complete.</p><div><span>Transaction ID</span><b>{receipt.transaction_id}</b></div><div><span>Amount paid</span><b>₹{receipt.amount}</b></div><div><span>Status</span><b className="green">SUCCESS</b></div><small>Simulated transaction · Not a real payment</small></article>}
 <article className="card demos"><b>✦ Try a demo account</b><small>Tap to test without speaking</small>{DEMOS.map(([name,num,amt])=><button key={num} onClick={()=>send(num)} disabled={busy}><span><b>{name}</b><small>{num}</small></span><strong>{amt}</strong></button>)}</article><div className="safety"><ShieldCheck/><p><b>Your safety matters.</b><br/>We ask before payment. No bank or payment details are collected.</p></div></aside></section>
 <footer>© 2026 Voice Saathi · Hackathon prototype <span>Built for Bharat, one conversation at a time.</span></footer></main>;
}
