# ELO — Manjunath's Module Spec
## AI Brain, Backend Server, Learning Modules & Parent Reports

> **From:** Dharanish (Team Lead)
> **To:** Manjunath — AI & Backend Lead
> **Read alongside:** `ELO_Project_Knowledge_Base.md` (project vision) + `00_ELO_Master_Integration_Contract.md` (interfaces — this is the law)

You own **the brain**. If ELO says something intelligent, safe, or empathetic, it came from you. You also own the **backend server that everyone else talks to**, which means the entire system's stability rests on your API being reliable.

---

## 1. Your Scope

**Conversational Engine**
- LLM integration, prompt engineering, memory, context

**Learning Module**
- Kid-safe Q&A
- Homework help (guided, no direct-cheating)
- Vocabulary builder
- Storytelling
- Step-by-step math solver

**Parent Reports (generated content)**
- Daily summary
- Emotion summary
- Learning progress

**Backend Infrastructure**
- FastAPI server
- SQLite database (see §5 of Master Contract)
- REST APIs for parent app
- WebSocket for the robot
- STT / TTS pipeline
- Safety filter (this is not optional — it runs on every LLM output)
- Emotion engine (maps LLM output + child's detected emotion → robot state + eye + LED)

> **Practical adjustment I'm making:** you did *not* originally have STT/TTS + Emotion Engine explicitly listed, but the KB assumes they exist and they're clearly server-side. I'm making them yours because splitting them across modules will kill our integration. Everything AI/audio-brain-side is one owner: you. If load becomes too much late-stage, we'll offload TTS to a cloud provider (ElevenLabs / Edge TTS) — those are trivial to swap.

---

## 2. What You Build — Directory Layout

```
backend/
├── main.py                  # FastAPI entrypoint
├── requirements.txt
├── .env.example             # keys placeholders (you own this)
├── routes/
│   ├── ws.py                # WebSocket /ws/robot (Pi ↔ Backend)
│   ├── robot.py             # /api/v1/robot/*
│   ├── parent.py            # /api/v1/auth, /children, /restrictions
│   └── reports.py           # /api/v1/reports/*
├── ai/
│   ├── llm.py               # provider abstraction (OpenAI / Groq / Gemini)
│   ├── prompts/
│   │   ├── system.txt       # ELO base personality
│   │   ├── math_helper.txt
│   │   ├── vocab.txt
│   │   ├── story.txt
│   │   └── checkin.txt      # emotional check-in
│   ├── safety.py            # topic filter, output filter
│   ├── emotion_engine.py    # LLM output + child emotion → robot state
│   ├── memory.py            # per-child conversation context (short + long)
│   └── learning.py          # dispatchers for qa/math/vocab/story
├── stt_tts/
│   ├── stt.py               # Whisper / Google STT wrapper
│   └── tts.py               # Edge TTS / ElevenLabs wrapper
├── db/
│   ├── schema.sql
│   ├── models.py            # SQLAlchemy models
│   └── seed.py
└── reports/
    ├── daily.py
    └── mood.py
```

---

## 3. LLM & Prompt Engineering

### 3.1 Provider
Default: **OpenAI GPT-4o-mini** (cheap, safe, fast). Provide `LLM_PROVIDER` env var so we can swap to Groq/Gemini without a code change.

### 3.2 System prompt (base)

Live in `ai/prompts/system.txt`. It MUST contain:

- ELO's identity (friendly robot companion, ages 6-12).
- Explicit refusal categories: adult content, violence, medical claims, emotional diagnosis, direct homework answers, manipulation/dependency language, unrestricted browsing.
- Style: short sentences (max 25 words per sentence), warm, encouraging, curious. Adjust vocabulary to `child.age`.
- **Homework rule:** Never give the final answer directly. Ask a guiding question first. If the child asks 3+ times, give a step-by-step *explanation* with a *different* example number, not the same one.
- Emotion awareness: if `child_emotion` is `sad|angry|fearful`, prepend a short empathetic acknowledgment ("It's okay to feel that way…") before the learning content.

### 3.3 Subject prompts
Load `system.txt` + subject-specific prompt (`math_helper.txt`, etc.) based on `LearningRequest.type`.

### 3.4 Memory
- **Short-term:** last 8 turns per child, in-process.
- **Long-term:** summary row per session in `sessions.summary` (LLM-generated at session end).
- On session start, load the last 3 session summaries as context — this is what makes ELO *feel* like it remembers the child.

---

## 4. Safety Filter (BLOCKING, no exceptions)

Every LLM output goes through `safety.check(text, child_profile, restrictions)` **before** it is TTS'd. If it fails:
- Log to `robot_events` with `event_type='restricted_query'`.
- Replace output with a gentle redirect string.
- Push a notification to the parent app.
- Set robot state to `ALERT` briefly, then back to `IDLE`.

Filter checks (in order):
1. Restricted topics from `restrictions.blocked_topics`.
2. Age-inappropriate language / concepts.
3. PII (child asking to share their address/phone → refuse + notify).
4. Medical claims / emotional diagnosis in ELO's output.

---

## 5. Emotion Engine (this is the glue everyone else depends on)

Every LLM response is annotated by `emotion_engine.decide(llm_output, child_emotion) -> RobotStatePacket`.

```python
RobotStatePacket = {
  "state":       "SPEAKING",           # from FSM in Master Contract §2.1
  "eyes":        "happy",              # from 10 states in §2.2
  "led":         "yellow",             # color name from §2.3
  "head_motion": "nod_small",          # 'none'|'nod_small'|'nod_big'|'shake'|'tilt_left'|'tilt_right'
  "text":        "...",
  "audio_url":   "/audio/response_001.wav",
  "duration_ms": 3200
}
```

**Simple decision rules for MVP** (no fancy ML — a lookup is fine):
- If LLM output celebrates → `eyes=happy`, `led=yellow`, `head_motion=nod_small`.
- If child looks sad → `eyes=caring`, `led=cyan`, `head_motion=tilt_left`, prepend empathy line.
- If LLM is asking a probing question → `eyes=thinking`, `led=purple` (briefly), then `speaking`.
- Restricted → `eyes=focus`, `led=red`.
- Default → `eyes=speaking`, `led=white`, `head_motion=none`.

Every packet is sent to Pi via WebSocket message `type: "state"` (see §3.1.2a of Master Contract).

---

## 6. STT / TTS

- **STT:** Whisper (local `whisper.cpp` or OpenAI API). Time budget: <1.5 s for 5-sec utterance.
- **TTS:** Edge TTS (free, decent voices) as default, ElevenLabs behind an env flag for demo day. Save WAV to `/audio/` and return relative URL to Pi.

Pipeline per user utterance:
```
Pi uploads WAV → POST /audio → STT → LLM (with memory + child emotion)
              → Safety filter → Emotion Engine → TTS → save WAV
              → WS send state packet with audio_url
```

Total target latency: **<4 s p95**. This is the single most important user-facing number.

---

## 7. Learning Module Behaviors

| Type | Behavior |
|---|---|
| `qa` | Kid-safe answer; if blocked topic → redirect to safe topic |
| `homework` | Never-direct-answer rule; Socratic guidance |
| `vocab` | Word of the day: definition + kid example + tiny quiz next session |
| `story` | 60-90 sec bedtime story, no scary themes, ends warmly |
| `math` | Step-by-step reasoning; state one step, wait for child's answer, then next |

---

## 8. Parent Reports

`GET /api/v1/reports/daily?child_id=&date=` returns:
```json
{
  "child_id": "c_001",
  "date": "2026-07-14",
  "usage_minutes": 42,
  "questions_asked": 14,
  "topics": ["multiplication", "solar system", "animals"],
  "new_vocabulary": ["luminous", "gigantic"],
  "mood_summary": { "happy": 22, "neutral": 15, "sad": 5 },
  "highlight": "Learned to add two-digit numbers.",
  "concerns": []
}
```

`highlight` and `concerns` are LLM-generated 1-line summaries from `sessions.summary` rows.

---

## 9. FastAPI Endpoints (full list, matches §3.3 of Master Contract)

Implement everything in the table in the Master Contract. Additionally:

- `POST /audio` — Pi uploads WAV, returns `{ "audio_id": "..." }`.
- `GET  /audio/{id}` — retrieve WAV.
- `WS   /ws/robot` — the main real-time channel.
- `GET  /healthz` — for CI.

All routes return the standard error envelope from the contract.

---

## 10. Mock Mode

```
python main.py --mock-llm         # LLM returns canned responses
python main.py --mock-audio       # STT/TTS skipped, uses text only
```

This lets Akhilesh, Deepak and Dharanish work while you finalize the LLM integration.

---

## 11. Deliverables

| # | Deliverable | Due |
|---|---|---|
| 1 | FastAPI skeleton with all routes returning stubs; DB schema created | Week 2 |
| 2 | `POST /audio` + WebSocket loop-back working (echo state packet) | Week 3 |
| 3 | LLM + safety + emotion engine integrated; end-to-end voice → voice | Week 4 |
| 4 | Learning modules (qa, math, vocab, story) with prompt files | Week 5 |
| 5 | Report endpoints returning real DB data | Week 6 |
| 6 | Deployment guide (`docker-compose.yml` for local run) + `.env.example` + API docs auto-generated at `/docs` | Week 7 |

---

## 12. Dependencies & Handoffs

| You need from | What |
|---|---|
| **Dharanish** | Pi network setup so it can reach the backend; shared `.env` mechanism |
| **Akhilesh** | Vision packets in the exact JSON shape (§3.1.1a of contract) |
| **Deepak** | Wireframes of parent app so we agree on report field names |

| Who needs from you | What |
|---|---|
| **Everyone** | A working `/healthz`, mock-mode server, and `openapi.json` (auto from FastAPI) |
| **Akhilesh** | Confirmation on emotion label list + state names (locked in contract) |
| **Deepak** | Stable REST contract by end of Week 3 |

---

## 13. Non-negotiables

1. **Safety filter runs on every LLM output.** No feature ships that bypasses it.
2. **No secrets in git.** Every key lives in `.env`, and `.env` is in `.gitignore`.
3. **All datetimes UTC in the DB**, converted to local time only in the parent app.
4. **Auto-generated `/docs`** (FastAPI Swagger) must be up-to-date — Deepak reads it.
5. **Don't break the contract silently.** Any change to a field name = PR + team sign-off.

You are the load-bearing wall of this project. If the backend is solid, integration week is boring (which is what we want). If it wobbles, everyone else stalls.

— Dharanish
