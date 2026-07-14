# ELO — Dharanish's Module Spec (Team Lead + Hardware Lead)
## Raspberry Pi, ESP32, Electronics, Firmware & System Orchestration

> **From:** Dharanish (Team Lead) → to Dharanish (Hardware Lead)
> **Read alongside:** `ELO_Project_Knowledge_Base.md` (vision) + `00_ELO_Master_Integration_Contract.md` (interfaces — you co-author this)

You wear two hats: **hardware/electronics lead**, and **team lead** enforcing the Master Integration Contract. This spec covers the hardware hat. The team-lead hat is: keep everyone aligned, run the weekly integration sync, unblock people fast.

---

## 1. Your Scope (unchanged, only sharpened)

**Hardware/Electronics:**
- Raspberry Pi 4 setup (OS, camera, audio, network)
- ESP32 firmware (servo + LED + serial protocol)
- Power distribution (dual 5V rails: Pi 3A, servos 3A)
- Wiring & harness build
- Servo control (MG90S × 2)
- WS2812B LED control
- Microphone integration (USB or I2S)
- Speaker integration (MAX98357A I2S amp)
- Camera connection (USB or CSI ribbon)
- GPIO connections
- PCB or perfboard fabrication
- Hardware bring-up & testing

**Team Lead layer (yours, not on the original list):**
- Own the Master Integration Contract
- Own the **Pi orchestrator** (`robot-pi/main.py`) which glues Akhilesh's vision + eyes to Manjunath's backend to the ESP32
- Own the **internal Pi bus** (`bus.py`) that Akhilesh and the orchestrator share
- Own `communication/websocket_client.py` and `communication/serial_client.py`

---

## 2. What You Build — Directory Layout

```
robot-pi/
├── main.py                       ← orchestrator (state machine)
├── config.yaml                   ← ports, urls, ids
├── bus.py                        ← in-process pub/sub for Pi
└── communication/
    ├── websocket_client.py       ← talks to backend
    └── serial_client.py          ← talks to ESP32

esp32-firmware/
├── elo_controller.ino            ← main sketch
├── config.h                      ← pin map, LED count
├── serial_protocol.h/.cpp        ← parses PAN/TILT/LED/... lines
├── servo_driver.h/.cpp           ← ESP32Servo, rate-limited
└── led_driver.h/.cpp             ← FastLED / NeoPixel, animations

docs/wiring/
├── wiring_diagram.pdf
├── circuit_schematic.pdf
├── power_budget.pdf
└── bring_up_checklist.md
```

---

## 3. ESP32 Firmware — pin map and protocol

### 3.1 Pin map (baseline; adjust to whatever ESP32 board you use — document it!)

| Function | ESP32 Pin | Notes |
|---|---|---|
| Serial to Pi (UART2 RX) | GPIO 16 | ← Pi TX (GPIO 14) |
| Serial to Pi (UART2 TX) | GPIO 17 | → Pi RX (GPIO 15) |
| Pan servo signal | GPIO 18 | 50 Hz PWM |
| Tilt servo signal | GPIO 19 | 50 Hz PWM |
| WS2812B data | GPIO 5 | 12 LEDs (adjust to your ring/strip) |
| Status LED (onboard) | GPIO 2 | heartbeat blink |

### 3.2 Serial protocol (must match §3.2 of Master Contract exactly)

**Every line ends with `\n`. ESP32 replies `OK\n` or `ERR:<reason>\n`.**

Implemented commands: `PAN`, `TILT`, `LED`, `LEDRGB`, `LEDANIM`, `NOD`, `SHAKE`, `STATE`, `RESET`, `PING`.

Enforce these guards on the firmware side:
- Clamp pan to 0..180, tilt to 60..130. Reply `ERR:OUTOFRANGE` if violated (do not silently clip — that hides Pi bugs).
- Rate-limit servo motion to **180°/sec** (~5.6 ms per degree). Interpolate large jumps.
- `STATE:<NAME>` is a macro that internally issues LED + motion. Full list from Master Contract §2.1.
- `PING` returns `PONG` within 20 ms. Used by orchestrator health check.

### 3.3 LED animations
- `SOLID` (default)
- `BREATHE` (0.2 Hz sine on brightness)
- `PULSE` (2 Hz sawtooth)
- `CHASE` (rotating dot, used for THINKING)

---

## 4. Raspberry Pi Setup

### 4.1 OS & base
- **Raspberry Pi OS Lite (64-bit)**, headless-ish (we have HDMI display for eyes only, so the OS boots to a Pygame kiosk).
- Enable: SSH, I2S audio, camera, UART (disable console-on-UART).
- Static IP or mDNS `elo.local` for backend to reach it if we ever go LAN-only.

### 4.2 Autostart
Systemd unit `elo-pi.service` that runs `robot-pi/main.py` on boot in kiosk mode. On crash → auto-restart with 3s delay.

### 4.3 Audio
- **Speaker via I2S + MAX98357A** (GPIO 18, 19, 21 — check your wiring; but if 18/19 collide with servo pins on ESP32 it doesn't matter, that's on ESP32 side).
- **Mic via USB** (simplest). If USB port count is tight, move mic to I2S later.

### 4.4 Camera
- **USB webcam** default. Pi camera CSI is fine too. Akhilesh's vision module autodetects.

---

## 5. Orchestrator (`robot-pi/main.py`) — the glue

This is the single process that ties everything on the Pi together. It's small but critical.

```
   [ vision_main.py ]  ─┐
                        │           ┌─────────────────┐
   [ eye_engine.py ] ◄──┼─── bus ──►│    main.py      │◄──► websocket_client ──► Backend
                        │           │  (this process) │
                        └───────────►│                 │──► serial_client ──► ESP32
                                     └─────────────────┘
```

State machine (mirror of §2.1 of contract):

```
IDLE ─── vision detects face ───► LISTENING
LISTENING ─── child speaks (mic activity) ───► LISTENING (keep recording)
              ─── silence 700ms ───► THINKING (upload utterance, wait for backend)
THINKING ─── state packet arrives ───► SPEAKING (play audio, set eyes/LED)
SPEAKING ─── audio ends ───► LISTENING
Any ─── parent PRIVACY cmd ───► PRIVACY (mute + camera off)
Any ─── parent SLEEP cmd ───► SLEEP
No face for 60s ───► IDLE
```

You expose a tiny CLI: `--mock-ws`, `--mock-serial`, `--demo` (cycle states for hardware bring-up).

---

## 6. Electronics — Power Budget

| Rail | Draws from | Load |
|---|---|---|
| 5V @ 3A (USB-C) | Pi PSU | Raspberry Pi 4 + display + camera + mic |
| 5V @ 3A (barrel) | Servo PSU | 2× MG90S servos + WS2812B LEDs + ESP32 |
| Common ground | — | tie Pi GND ↔ ESP32 GND ↔ servo GND (mandatory) |

**Never power servos from Pi's 5V rail.** They will brown-out the Pi mid-move.

Add a **1000 µF electrolytic** across the servo rail near the ESP32 to absorb servo current spikes, and a **470 µF** on the LED rail.

---

## 7. Deliverables

| # | Deliverable | Due |
|---|---|---|
| 1 | Master Integration Contract v1.0 signed off by all 5 | Week 1 |
| 2 | Wiring diagram + circuit schematic + power budget PDF | Week 2 |
| 3 | Pi image (OS + audio + camera + UART + autostart) + bring-up checklist | Week 2 |
| 4 | ESP32 firmware v1 implementing full serial protocol; passes `PING`, `PAN`, `TILT`, `LED*` tests | Week 3 |
| 5 | `bus.py` + `websocket_client.py` + `serial_client.py` (mock-capable) | Week 3 |
| 6 | `main.py` orchestrator with state machine + `--demo` mode | Week 4 |
| 7 | Perfboard/PCB assembled with power distribution | Week 5 |
| 8 | Full electronics fit inside Deepa's body, cable-managed | Week 6 |
| 9 | Bring-up checklist executed end-to-end; wiring photos in `docs/wiring/` | Week 7 |
| 10 | ESP32 firmware documentation (README + protocol reference) | Week 8 |

---

## 8. Dependencies & Handoffs

| You need from | What |
|---|---|
| **Deepa** | Internal footprints by Week 3, printed base by Week 5 |
| **Manjunath** | WS endpoint URL, `.env`, `openapi.json` |
| **Akhilesh** | Confirmation his vision code will call `bus.publish("vision", ...)` |

| Who needs from you | What |
|---|---|
| **Everyone** | Working `--mock` clients so they aren't blocked on real hardware |
| **Akhilesh** | Pi image + `bus.py` (Week 2) |
| **Deepa** | PCB dimensions (Week 2) |

---

## 9. Non-negotiables

1. **Serial protocol must match the Master Contract byte-for-byte.** Any change = update the contract first.
2. **Servos never run off the Pi rail.** Common ground, separate 5V.
3. **Bring-up checklist is mandatory** before Week 7 integration — you and Deepa run it together on real hardware.
4. **Firmware must survive garbage input on serial** without crashing (`ERR:BADCMD`, keep listening).
5. As **team lead**, you own the weekly 30-minute sync. If someone silently deviates from the contract, that's on you to catch — do a `git log` sweep and read PR titles every Friday.

You have the hardest role: you must both build electronics *and* keep four other tracks synchronized. Ruthlessly protect the interfaces — the contract is the only reason this project can be built in parallel at all.

— Dharanish (to yourself, from yourself, in team-lead mode)
