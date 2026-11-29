# Voice Saathi — Hackathon Pitch Deck

**Tagline:** बोलिए, और काम हो जाएगा.
**Theme:** Public infrastructure and civic services
**Prototype status:** Working software prototype; utility records and payments are simulated.

## Slide 1 — Voice Saathi
**A voice-first way to access everyday civic services**
- Check an electricity bill using natural speech.
- Designed for Marathi, Hindi and English.
- Guided conversation, not a complex form.
- Demonstrates bill lookup, explicit confirmation and a simulated receipt.
Presenter: “For many people, a simple digital task can still feel difficult when the interface expects reading, typing and navigating multiple screens. Voice Saathi starts with the way people already communicate: speaking.”

## Slide 2 — The problem
**Digital services are not equally easy for everyone to use**
- Long forms, small text, unfamiliar terminology and multi-step navigation create friction.
- People more comfortable speaking a local language may struggle with English-first interfaces.
- A routine bill check can require remembering a consumer number, finding the correct portal and understanding payment steps.
- This is a focused prototype problem, not a claim that every Indian consumer faces the same barrier.

## Slide 3 — Who faces it, where and how often?
**Everyday electricity consumers across India**
- Potential users: rural and urban households, senior citizens, first-time digital users and people more comfortable in a regional language.
- Context: at home or wherever a phone or computer with a microphone is available.
- Frequency: electricity bills recur monthly; the task returns every billing cycle and whenever a user needs to check an outstanding amount.
- Initial pilot audience: Marathi-speaking consumers, with Hindi and English also available.
Scale framing: India has a very large electricity consumer base. The first pilot should measure task completion, time to retrieve a bill, language success and user confidence rather than assume adoption.

## Slide 4 — The voice-first solution
1. User chooses Marathi, Hindi or English.
2. User says they want to check their electricity bill.
3. Assistant asks for the 10-digit consumer number.
4. User speaks or types the number.
5. Assistant retrieves the matching demo bill and speaks the amount and due date.
6. User explicitly confirms or declines payment.
7. On confirmation, the prototype creates a simulated transaction and displays a receipt.

## Slide 5 — Why voice comes first
- Speaking is a familiar, low-friction interaction for people who find forms difficult.
- Local-language speech can make the service feel more approachable.
- The assistant asks one question at a time and provides spoken feedback.
- Text entry remains available as an accessibility and browser-compatibility fallback.
- The product is voice-led, not voice-only: the screen displays bill details and a receipt for review.

## Slide 6 — Prototype and dependencies
**Implemented:** React + Vite web interface; browser Web Speech API where supported; SpeechSynthesis; FastAPI backend; SQLite demo records; rule-based intent and confirmation flow; Docker Compose; no API keys required to launch.

**Limitations and safeguards:**
- Consumer records are seeded examples, not live utility data.
- Payment is simulated; no bank, UPI, utility or payment gateway is connected.
- Browser speech recognition availability and language quality vary by device and browser.
- User confirmation is required before the simulated payment endpoint accepts a payment.

## Slide 7 — Launch and validation plan
1. Run a supervised pilot with a small group of consumers in Maharashtra.
2. Test Marathi, Hindi and English in quiet and noisy environments.
3. Measure successful bill lookup, time-to-completion, misunderstood inputs and user confidence.
4. Work with a utility or authorized service provider for secure, consent-based bill retrieval.
5. Integrate an approved payment provider only after security, privacy, compliance and reconciliation reviews.
6. Expand language coverage and accessibility based on pilot evidence.

Success measures: task completion rate, median completion time, speech correction rate, repeat usage and user-reported ease.

## Slide 8 — Ask and vision
**Make essential public services easier to access**
- Support a controlled pilot with a utility partner.
- Provide secure, authorized access to bill data and approved payment rails.
- Help validate regional-language speech experiences with real users.
- Extend the conversational pattern to other recurring civic tasks only after the electricity-bill flow is proven.

Closing: “Voice Saathi is a small prototype for a larger idea: public services should adapt to the way people communicate, not make people adapt to complicated interfaces.”

## Presenter notes / accuracy
- Do not describe the seeded bills as live MSEDCL or utility data.
- Do not claim real payment, live deployment, production readiness or government partnership.
- The prototype demonstrates a simulated end-to-end journey.
- Replace scale assumptions with official figures and citations if the hackathon submission requires quantified market sizing.