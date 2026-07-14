# ELO — Akhilesh's Module Spec
## Face Tracking, Emotion Detection & Robot Eye Display

> **From:** Dharanish (Team Lead)
> **To:** Akhilesh
> **Read alongside:** `ELO_Project_Knowledge_Base.md` (project vision) + `00_ELO_Master_Integration_Contract.md` (interfaces — this is what you build against)

You own **the "face" of the robot** — everything the child sees on screen and everything the robot sees through its camera. You are the first and last impression of ELO.

---

## 1. Your Scope (unchanged from original allotment)

**Vision (runs on Raspberry Pi):**
1. Face detection
2. Face tracking (continuous, real-time)
3. Facial emotion detection

**Robot Display (runs on Raspberry Pi, 5" HDMI):**
4. Eye animation engine with 10 states:
   `calm/idle · listening · thinking · speaking · sleepy · happy · caring · sad · surprised · focus`

> **Practical adjustment I'm making:** you originally had "emotion animations" as a separate item — I'm folding it into the eye engine as *states* (see §4). This is a rename, not extra work. It simplifies your API surface and matches what the backend will send you.

---

## 2. What You Build — Directory Layout

You own these folders inside the monorepo:

```
robot-pi/
├── vision/
│   ├── face_tracker.py       # detection + tracking → emits face coords
│   ├── emotion_detector.py   # child's facial emotion → emits label
│   └── vision_main.py        # runs both, publishes to Pi's internal bus
└── eyes/
    ├── eye_engine.py         # Pygame renderer
    ├── animations/           # one file per state
    │   ├── idle.py
    │   ├── listening.py
    │   ├── thinking.py
    │   ├── speaking.py
    │   ├── happy.py
    │   ├── caring.py
    │   ├── sad.py
    │   ├── sleepy.py
    │   ├── surprised.py
    │   └── focus.py
    └── assets/               # sprites if any, colors, sizes
```

---

## 3. Face Tracking & Emotion Detection

### 3.1 Tech stack (fixed)
- **OpenCV** (camera capture)
- **MediaPipe Face Detection + Face Mesh** (detection + landmarks)
- **Emotion**: use a lightweight pretrained model — recommended **FER (fer library)** or **DeepFace with `enforce_detection=False`**. If Pi CPU is too slow, fall back to running emotion detection **on the backend PC** (Manjunath will accept an image frame if you can't do it on-Pi).
- Target: **10 FPS minimum** for tracking, emotion label at **2 Hz** is fine.

### 3.2 What you output (per §3.1.1a of the Master Contract)

Every 200 ms, publish this JSON on the Pi's internal message queue (Dharanish is providing a `bus.py` — you just call `bus.publish("vision", payload)`):

```json
{
  "type": "vision",
  "child_id": "c_001",
  "face_present": true,
  "face_center": [0.52, 0.48],       // normalized 0..1 (x=0 left, y=0 top)
  "face_box":    [0.40, 0.30, 0.65, 0.72],
  "detected_emotion": "happy",       // ONE OF: neutral|happy|sad|angry|surprised|fearful|disgusted
  "confidence": 0.83,
  "timestamp": 1731412345.123
}
```

**Do not invent new emotion labels.** Stick to the 7 in the contract.

### 3.3 Face tracking → head aiming

You do **not** directly drive the servos. You emit `face_center`. The backend converts it to `pan_delta`/`tilt_delta` and sends an `aim` command back through the Pi's serial bridge.

However, to keep latency low, you MAY implement an **optional local aim mode**: when `mode == FOCUS`, compute pan/tilt deltas locally and hand them to Dharanish's `serial_client.send_aim(pan_delta, tilt_delta)`. This is a nice-to-have, not a must.

Deadband: don't move if face is within ±5% of image center. Prevents servo jitter.

### 3.4 Privacy mode
When backend sends `{"type":"mode","mode":"PRIVACY"}`, you must:
- **Stop publishing vision messages.**
- Release the camera (`cap.release()`).
- Show a "camera off" icon in the eye display.

---

## 4. Eye Animation Engine

### 4.1 Visual language (locked)
- **Black background**, full screen.
- Two **white round circles** as eyes.
- No pupils / no eyebrows for MVP — geometry only. Emotion is conveyed by **shape, spacing, blink, and micro-motion** of the two circles.
- Screen resolution assumption: **800×480** (5" HDMI). Center the eyes; leave ~15% margin.

### 4.2 API your engine must expose

```python
class EyeEngine:
    def set_state(self, state: str) -> None:
        """state ∈ {calm, listening, thinking, speaking, happy,
                    caring, sad, sleepy, surprised, focus}"""

    def blink(self) -> None: ...
    def look_at(self, x: float, y: float) -> None:
        """x,y normalized 0..1; used in FOCUS/tracking mode"""

    def run_forever(self) -> None: ...   # blocking loop
```

The engine listens on the internal bus for state commands from `main.py` (Dharanish's orchestrator).

### 4.3 The 10 states — visual spec

| State | Eye shape | Motion | Blink rate |
|---|---|---|---|
| **calm / idle** | Full circles, level | Gentle sway ±3 px, slow | 1 blink / 4 s |
| **listening** | Full circles, slightly larger (attention) | Micro-tilt toward speaker | 1 / 3 s |
| **thinking** | Circles roll upper-left → upper-right | Continuous slow scan | rare |
| **speaking** | Circles pulse ±10% radius in sync with TTS beats | Small bob | normal |
| **happy** | Circles morph into upward crescents (^ ^) | Bounce nod | very frequent |
| **caring** | Circles narrow slightly, tilt inward | Slow gentle sway | slow |
| **sad** | Downward crescents (v v), eyes lower on screen | Droop | very slow |
| **sleepy** | Half-closed (bottom half only) | Occasional full close, reopen | very slow |
| **surprised** | Large round circles (+30% radius) | Freeze briefly | none |
| **focus** | Circles follow `look_at(x,y)` target | Track face | normal |

Blinks are triggered by a timer; you do not need external calls.

### 4.4 Performance target
- 30 FPS on Pi 4, single core.
- Use Pygame `Surface` blitting, no per-frame allocation.
- No image files needed — draw everything with `pygame.draw.circle` / `arc` / `ellipse`.

---

## 5. How You Fit Into the System

```
[Camera] → vision/ ─┐
                    ├─→ bus (Pi internal) ─→ websocket_client (Dharanish) ─→ Backend
[Bus subscribe] ────┘
       ↑
       └── eyes/ receives state commands from backend
```

You **never** talk to the ESP32 directly. You **never** talk to the backend directly. Your only I/O is:
- **Camera** (read)
- **Display** (write)
- **Internal bus** (publish vision, subscribe to state)

This keeps your module testable in isolation — you can develop with a webcam on your laptop.

---

## 6. Mock Mode (mandatory)

Every module ships with a `--mock` flag. Yours:

```
python vision_main.py --mock       # emits fake face data & random emotions
python eye_engine.py  --demo       # cycles through all 10 states, 3s each
```

The `--demo` mode is what we show mentors before hardware arrives.

---

## 7. Deliverables (what you hand back to me)

| # | Deliverable | Format | Due (relative) |
|---|---|---|---|
| 1 | `vision/` package working with a webcam | Python code + short video | Week 2 |
| 2 | Emotion detector benchmarked on Pi (FPS + accuracy note) | Code + 1-page README | Week 3 |
| 3 | `eyes/` engine — all 10 states runnable in demo mode | Python code + demo video | Week 3 |
| 4 | Vision + Eyes integrated on a Pi, publishing/subscribing via bus | Live demo | Week 5 |
| 5 | Final tuning: blink timing, tracking smoothness, calibration doc | Doc + video | Week 7 |

### File format for each hand-off
- Code goes into your branch `feat/akhilesh/*`
- Each deliverable has a `README.md` explaining how to run it and what to expect

---

## 8. Dependencies & Handoffs

| You need from | What |
|---|---|
| **Dharanish** | `bus.py`, `serial_client.py`, Pi image with OS + camera enabled |
| **Manjunath** | Confirm the 7 emotion labels and the 10 eye state names (already locked in contract) |
| **Deepa Sahana** | Final head cavity dimensions so we know display fits + camera FoV clearance |

| Who needs from you | What |
|---|---|
| **Manjunath** | Vision JSON payload conforming to §3.1.1a |
| **Dharanish** | You must consume state commands via bus, not directly from serial |

---

## 9. Rules of the Road

1. Stick to the **7 emotion labels** and **10 eye states** — no new ones without contract update.
2. Keep the eye engine **pure Pygame** — no web tech, no Electron.
3. If Pi CPU melts on emotion detection, tell me by end of Week 2 — we'll offload it to backend.
4. Ship `--mock` from day 1 so nobody waits on you.
5. Commit small, commit often.

You've got this. Come to me the moment anything in the Master Contract looks wrong — better to fix it in week 1 than in week 7.

— Dharanish
