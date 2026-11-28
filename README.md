# Voice Saathi

**Boliye, aur kaam ho jayega.** Voice-first electricity bill assistant for India.

## Run
```bash
docker compose up --build
```
Open http://localhost:3000. API docs: http://localhost:8000/docs.

No API keys or .env file are required. Bills and payments are simulated; the prototype is not connected to a utility, bank, UPI or payment gateway.

## Demo consumer numbers
- 1234567890 — Asha Patil — ₹850 — due 2026-12-05
- 9876543210 — Ramesh Shinde — ₹1,240 — due 2026-12-10
- 5550011223 — Meena Deshmukh — ₹460 — due 2026-12-15

Select Marathi, Hindi or English. Speak “check my electricity bill”, give a demo consumer number, then explicitly confirm payment. Browser speech support varies; text entry and demo buttons are fallbacks.

## Stack
React + Vite, FastAPI, SQLite, Web Speech API, SpeechSynthesis and Docker Compose.
