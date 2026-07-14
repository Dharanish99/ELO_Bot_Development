# ELO — Master Integration Contract (v1.0)

> **Owner:** Dharanish (Team Lead)
> **Audience:** All 5 team members
> **Read this BEFORE you start coding.** Everyone builds against these interfaces. If you need a change, propose it in the team channel — do not silently deviate.

This document is the **shared contract** between all subsystems of ELO. It exists so that face-tracking, AI backend, robot display, parent app, hardware and CAD can be developed **in parallel** and snap together at integration week without a rewrite.

The full project background lives in `ELO_Project_Knowledge_Base.md` (the KB). This document is the *interface layer* — the KB is the *vision layer*.

---

## 1. System Topology (who talks to whom)

```
              ┌──────────────────────────┐
              │   Parent Dashboard (Web) │   ← Deepak
              │      React + Tailwind    │
              └────────────┬─────────────┘
                           │ HTTPS (REST)
                           ▼
┌────────────────────────────────────────────────────┐
│              Backend Server (PC / Cloud)           │   ← Manjunath
│                    FastAPI (Python)                │
│   /robot   /parent   /reports   /ws (WebSocket)    │
│                                                    │
│   Modules: AI Tutor · Emotion Engine · Safety      │
│            Filter · STT · TTS · Report Generator   │
└─────────────┬──────────────────────────┬───────────┘
              │ WebSocket (JSON)          │
              │ + HTTP for audio blobs    │
              ▼                            │
┌─────────────────────────────────┐        │
│   Raspberry Pi 4 (Robot Face)   │  ← Akhilesh (vision + eyes)
│  Python · Pygame · OpenCV       │        │
│  ┌────────────────────────────┐ │        │
│  │ Face Tracking & Emotion    │ │        │
│  │ Detection (MediaPipe)      │─┼────────┘  (sends face coords + emotion tag)
│  ├────────────────────────────┤ │
│  │ Eye Animation Engine       │ │
│  ├────────────────────────────┤ │
│  │ Mic capture / Speaker play │ │
│  └────────────────────────────┘ │
└─────────────┬───────────────────┘
              │ Serial (UART) @115200 baud
              ▼
     ┌──────────────────────┐
     │       ESP32          │   ← Dharanish (electronics + firmware)
     │  Arduino / C++       │
     │  · Servo control     │
     │  · WS2812B RGB LEDs  │
     └──────────────────────┘
              │ Power + Signal
              ▼
     ┌──────────────────────┐
     │  Robot Body (CAD)    │   ← Deepa Sahana
     │  Head · Neck · Base  │
     │  Pan-Tilt · Mounts   │
     └──────────────────────┘
```

---

## 2. Canonical Vocabulary (use these names EXACTLY in code)

### 2.1 Robot States (finite state machine)
```
IDLE · LISTENING · THINKING · SPEAKING · SLEEP · PRIVACY · FOCUS · ALERT
```

### 2.2 Emotion / Eye Expressions (10 total)
```
calm | listening | thinking | speaking | happy | caring | sad | sleepy | surprised | focus
```

### 2.3 LED Mood Colors (RGB, WS2812B)
| Robot State / Emotion | Color name | RGB (0-255) |
|---|---|---|
| Listening | Blue | `(0, 120, 255)` |
| Thinking | Purple | `(150, 0, 200)` |
| Speaking | Soft White | `(255, 240, 220)` |
| Happy | Warm Yellow | `(255, 200, 60)` |
| Caring | Cyan | `(0, 220, 200)` |
| Sad | Dim Blue | `(20, 40, 120)` |
| Focus | Steady Blue | `(0, 80, 200)` |
| Alert / Restriction | Red | `(255, 30, 30)` |
| Privacy | Soft White (breathing) | `(180, 180, 180)` |
| Sleep | Dim Purple | `(60, 0, 90)` |

### 2.4 Detected Child Emotions (from face → sent to backend)
```
neutral | happy | sad | angry | surprised | fearful | disgusted
```
> Backend uses these to decide whether to trigger an emotional check-in.

---

## 3. Communication Contracts

### 3.1 Pi ⇄ Backend  (WebSocket, endpoint: `ws://<backend>:8000/ws/robot`)

**Every message is JSON. Every message has a `type` field.**

#### 3.1.1 Pi → Backend

**a) Vision update (~5 Hz)**
```json
{
  "type": "vision",
  "child_id": "c_001",
  "face_present": true,
  "face_center": [0.52, 0.48],       // normalized x,y (0..1) of face center
  "face_box": [0.40, 0.30, 0.65, 0.72],
  "detected_emotion": "happy",
  "confidence": 0.83,
  "timestamp": 1731412345.123
}
```

**b) Speech (child spoke)**
```json
{
  "type": "user_utterance",
  "child_id": "c_001",
  "audio_url": "/tmp/utt_1234.wav",   // Pi uploads via POST /audio first, sends URL
  "transcript_hint": null,             // optional local STT
  "timestamp": 1731412350.001
}
```

**c) Session events**
```json
{ "type": "session_start", "child_id": "c_001" }
{ "type": "session_end",   "child_id": "c_001" }
{ "type": "heartbeat",     "battery": null, "cpu_temp": 58.2 }
```

#### 3.1.2 Backend → Pi

**a) State command (drives eyes + LEDs + servos + speech)**
```json
{
  "type": "state",
  "state": "speaking",
  "eyes": "happy",
  "led": "yellow",
  "head_motion": "nod_small",         // see §3.2 for allowed motions
  "text": "Great job! You solved it.",
  "audio_url": "/audio/response_001.wav",
  "duration_ms": 3200
}
```

**b) Direct servo aim (used during face tracking)**
```json
{
  "type": "aim",
  "pan_delta": -12,     // relative degrees; Pi maps this to ESP32
  "tilt_delta": 4
}
```

**c) Mode change**
```json
{ "type": "mode", "mode": "PRIVACY" }   // IDLE | SLEEP | PRIVACY | FOCUS
```

### 3.2 Pi → ESP32  (Serial UART, 115200 baud, newline-terminated)

**Every command is ONE line ending in `\n`. ESP32 replies with `OK\n` or `ERR:<reason>\n`.**

| Command | Meaning | Range |
|---|---|---|
| `PAN:<deg>` | Absolute pan angle | `0..180` (90 = center) |
| `TILT:<deg>` | Absolute tilt angle | `60..130` (90 = center, +40°/-30° from level) |
| `LED:<COLOR>` | Solid color by name | `BLUE`, `PURPLE`, `WHITE`, `YELLOW`, `CYAN`, `DIMBLUE`, `RED`, `DIMPURPLE`, `OFF` |
| `LEDRGB:<r>,<g>,<b>` | Solid custom color | each 0..255 |
| `LEDANIM:<pattern>` | Animation | `BREATHE`, `PULSE`, `CHASE`, `SOLID` |
| `NOD:<count>` | Nod N times | 1..5 |
| `SHAKE:<count>` | Shake head no | 1..3 |
| `STATE:<NAME>` | Preset macro (color + motion) | `IDLE`, `LISTENING`, `THINKING`, `SPEAKING`, `HAPPY`, `CARING`, `SAD`, `SLEEP`, `ALERT` |
| `RESET` | Return to IDLE, servos to 90/90 | — |
| `PING` | Health check | replies `PONG\n` |

**Rate limit:** Pi must not send more than 20 commands/sec. Servo moves are rate-limited on ESP32 to max 180°/sec to protect gears.

### 3.3 Parent App ⇄ Backend  (HTTPS REST, base `/api/v1`)

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/auth/login` | Parent login → JWT |
| `GET`  | `/children` | List children profiles |
| `POST` | `/children` | Create child profile |
| `GET`  | `/children/{id}` | Child profile |
| `PATCH`| `/children/{id}` | Update profile |
| `GET`  | `/reports/daily?child_id=&date=` | Daily summary |
| `GET`  | `/reports/mood?child_id=&range=7d` | Mood trend |
| `GET`  | `/reports/learning?child_id=` | Learning progress |
| `GET`  | `/restrictions/{child_id}` | Get restrictions |
| `PUT`  | `/restrictions/{child_id}` | Update blocked topics, max daily minutes |
| `POST` | `/robot/command` | Manual control (start/stop/sleep/privacy) |
| `GET`  | `/robot/status` | Live robot status |
| `GET`  | `/notifications` | Alerts (restricted topic attempts, long inactivity) |

**Auth:** `Authorization: Bearer <jwt>` on all endpoints except `/auth/login`.

**Standard error envelope:**
```json
{ "error": { "code": "RESTRICTION_VIOLATION", "message": "…" } }
```

---

## 4. Database Schema (single source of truth — SQLite for MVP, Postgres-ready)

```sql
children (
  id TEXT PRIMARY KEY,          -- 'c_001'
  name TEXT, age INT, grade TEXT, learning_level TEXT,
  parent_id TEXT, created_at TIMESTAMP
)

sessions (
  id TEXT PRIMARY KEY,
  child_id TEXT REFERENCES children(id),
  start_time TIMESTAMP, end_time TIMESTAMP,
  duration_sec INT, summary TEXT
)

learning_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  session_id TEXT REFERENCES sessions(id),
  type TEXT,       -- 'qa' | 'vocab' | 'math' | 'story'
  topic TEXT, question TEXT, answer TEXT,
  timestamp TIMESTAMP
)

mood_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  child_id TEXT, session_id TEXT,
  detected_mood TEXT,   -- happy|sad|angry|neutral|surprised|fearful|disgusted
  action_taken TEXT,    -- 'checkin' | 'breathing' | 'none'
  timestamp TIMESTAMP
)

restrictions (
  child_id TEXT PRIMARY KEY,
  blocked_topics TEXT,   -- JSON array
  max_daily_minutes INT,
  mic_enabled BOOLEAN, camera_enabled BOOLEAN,
  fun_mode BOOLEAN
)

robot_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  child_id TEXT, event_type TEXT,   -- 'privacy_on','sleep','restricted_query'
  payload TEXT, timestamp TIMESTAMP
)
```

Manjunath owns migrations. Everyone else reads via API.

---

## 5. Repository Layout (agreed monorepo)

```
elo-project/
├── robot-pi/                 ← Akhilesh + Dharanish (Pi side)
│   ├── main.py               ← orchestrator / state machine
│   ├── eyes/                 ← Pygame animation engine
│   ├── vision/               ← face tracking + emotion (Akhilesh)
│   ├── audio/                ← mic capture, speaker playback
│   ├── communication/        ← websocket_client.py, serial_client.py
│   └── config.yaml
├── esp32-firmware/           ← Dharanish
│   ├── elo_controller.ino
│   ├── led_driver.h/.cpp
│   └── servo_driver.h/.cpp
├── backend/                  ← Manjunath
│   ├── main.py               ← FastAPI app
│   ├── routes/               ← robot.py, parent.py, reports.py, ws.py
│   ├── ai/                   ← llm.py, prompts/, safety.py, emotion_engine.py
│   ├── stt_tts/
│   ├── db/                   ← models.py, schema.sql
│   └── requirements.txt
├── parent-dashboard/         ← Deepak
│   ├── src/                  ← React + Tailwind
│   └── package.json
├── cad/                      ← Deepa Sahana
│   ├── step/  stl/  drawings/
│   └── assembly_guide.pdf
└── docs/                     ← this contract + KB + wiring diagrams
```

Branch naming: `feat/<member>/<short-name>`. PR must reference the section of this contract it implements.

---

## 6. Integration Milestones

| Week | Milestone | Gate criteria |
|---|---|---|
| 1 | Contracts locked | This document signed off by all 5 |
| 2 | Skeletons up | Every module returns dummy data over the correct interface (mock mode) |
| 3 | Vertical slice #1 | Face → Backend → State command → Eyes + LED (no LLM yet) |
| 4 | AI online | LLM + STT + TTS end-to-end in sandbox |
| 5 | Mechanicals in | Printed body + servos moving on real commands |
| 6 | Parent app live | Reports pulling real DB rows |
| 7 | Full integration | All modules on real hardware, one clean 5-min demo |
| 8 | Polish + docs | Bugs, cabling, README, video |

---

## 7. Non-negotiables (Team Lead's rules)

1. **Nobody invents new field names.** If you need a new one, add it here first.
2. **Every module ships a `--mock` mode** that fakes its inputs, so downstream teammates aren't blocked.
3. **No secret keys in git.** Use `.env` (Manjunath will provide `.env.example`).
4. **Safety filter runs BEFORE TTS.** No exception.
5. **Every commit runs a lint + a schema test** (Manjunath will provide the CI).
6. **When in doubt, over-communicate.** Post in `#elo-integration` before diverging.

— Dharanish, Team Lead
