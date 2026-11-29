# Voice Booking for District Hospitals

A voice-first prototype that helps patients in district hospitals book a follow-up, find the right department, and check whether an Ayushman Bharat visit is covered. The patient speaks, the agent answers, and the booking appears on a dashboard.

**Prototype for demonstration. Not an official Ayushman Bharat or National Health Authority service.** Coverage answers are indicative. Hospital staff confirm every answer.

Built for the Scaler Whispr Flow hackathon, Round 2. Started as a NexovAI assignment, which covered the base voice booking flow. Round 2 adds departments, the indicative coverage check, language handling, and the government-style dashboard.

## The problem

Many patients with diabetes or hypertension in district towns miss follow-up visits because they don't know whether their visit is covered, which department to choose, or how to book without several trips to the counter. Many of them are elderly or have low literacy, and online portals and OTPs don't work for them.

## What the app does

1. The patient calls from the dashboard (or the voice bot) and is greeted in their language.
2. The agent asks the reason for the visit and suggests a department: General Medicine, Diabetes OPD, or Cardiology.
3. The agent asks whether the patient has an Ayushman Bharat card and explains, in plain words, what is and is not covered.
4. The agent offers up to three slots, asks for the 10-digit phone number, reads it back digit by digit, and books the confirmed slot.
5. The dashboard shows each booking with its department and coverage status.

The caller is identified only by the phone number they say out loud. There is no login or OTP.

## Stack

- **Voice pipeline:** Pipecat (Python), SmallWebRTC transport, Silero VAD
- **Speech-to-text and text-to-speech:** ElevenLabs realtime STT and TTS
- **LLM:** Google Gemini (`gemini-3.5-flash-lite`) with function calling
- **Data:** SQLite with mock departments, doctors, slots, and appointments
- **API:** FastAPI
- **Dashboard:** React + Vite

## Tools the agent can call

- `check_doctor_availability(doctor_name, date)`
- `book_appointment(doctor_name, date, time, patient_phone, coverage_status)`
- `cancel_appointment(patient_phone, doctor_name)`
- `check_scheme_coverage(scheme, visit_type)`: returns covered, partly covered, or not covered. It uses a fixed mapping and is indicative only.

## Languages tested

- English: tested end to end.
- Hindi and Telugu: prompt rules are included. Test them separately before relying on them.

## Setup

### 1. Environment

Copy `server/.env.example` to `server/.env` and add your keys:

- `ELEVENLABS_API_KEY`
- `GOOGLE_API_KEY`

Do not commit `.env`.

### 2. Voice bot (port 7860)

```powershell
cd server
uv sync
uv run bot.py
```

### 3. Dashboard API (port 8000)

```powershell
cd server
uv run uvicorn api:app --port 8000 --reload
```

### 4. Dashboard (port 5173)

```powershell
cd web
npm install
npm run dev
```

Open `http://localhost:5173`, click **Try Call**, and allow the microphone.

To reset the mock data, stop the servers, then run `del server\caredesk.db` and `uv run python database.py` from the `server` folder.

## Limits

- Coverage is a fixed mapping, not real scheme rules.
- Bookings are stored in a local database. They do not reach any hospital queue system yet.
- Interoperability with existing government health platforms is the planned next step, not a current integration.
- The phone number is not verified.
