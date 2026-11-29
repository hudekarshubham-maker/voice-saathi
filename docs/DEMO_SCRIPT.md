# Voice Saathi — 2:30 Demo Video Script

**Target duration:** 2 minutes 20 seconds to 2 minutes 50 seconds.
**Format:** Screen recording with microphone audio; keep the browser and app visible.
**Important:** Use a seeded demo consumer number. The payment is simulated.

## 0:00–0:15 — Introduce the problem
**On screen:** Open the Voice Saathi app.
**Narration:** “Checking an electricity bill can mean navigating forms, portals and unfamiliar language. Voice Saathi is a voice-first assistant that helps people check a bill through a guided conversation in Marathi, Hindi or English.”

## 0:15–0:35 — Choose language and start speaking
**On screen:** Select Marathi. Tap the microphone.
**Say:** “मला लाईट बिल तपासायचे आहे.”
If speech recognition is unavailable, use the text input and explain that the browser may not support speech recognition.
**Expected:** Assistant asks for the 10-digit consumer number.

## 0:35–0:55 — Give a demo consumer number
**On screen:** Speak or type 1234567890.
**Expected:** Assistant displays Asha Patil’s demo bill, amount ₹850 and due date 5 December 2026.
**Narration:** “The assistant looks up a seeded example record and reads back the amount and due date. These are demo records, not live utility data.”

## 0:55–1:20 — Confirm payment
**On screen:** Say “हो” or “yes” when asked whether to pay.
**Expected:** Assistant asks for confirmation and completes the simulated payment. Show the transaction receipt.
**Narration:** “Nothing is paid without an explicit confirmation. This prototype simulates the transaction and creates a demo receipt. It does not connect to a bank, UPI app or electricity provider.”

## 1:20–1:45 — Show language and fallback
**On screen:** Reset the conversation, switch to Hindi or English. Show the text input fallback briefly.
**Narration:** “Users can switch between Marathi, Hindi and English. Where browser speech input is unavailable, text entry keeps the demo usable.”

## 1:45–2:15 — Explain how it is built
**On screen:** Briefly show repository README and Docker Compose file.
**Narration:** “The app uses React, FastAPI and SQLite, with browser speech capabilities. It starts locally with Docker Compose and does not require API keys.”

## 2:15–2:35 — Close
**On screen:** Return to the app and show the bill/receipt.
**Narration:** “Voice Saathi is a working prototype of a simpler way to access everyday civic services. The next step is a supervised pilot with authorized utility data and approved payment integration.”

## Recording checklist
- Keep the final video under 3 minutes.
- Record in a quiet room; confirm microphone permission before starting.
- Use a demo account only; do not show personal consumer or payment details.
- Show the full flow: request → consumer number → bill → explicit confirmation → receipt.
- Keep the simulated-payment disclaimer visible or spoken.
- Upload to YouTube as Public or Unlisted and verify the link opens in an incognito window.