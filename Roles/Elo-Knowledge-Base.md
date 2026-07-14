# ELO Project Knowledge Base

## ELO: Child-Safe Emotion-Aware Pan-Tilt Learning Companion Robot

**Project Name:** ELO  
**Full Title:** ELO: A Child-Safe Emotion-Aware Pan-Tilt Learning Companion Robot  
**Target Users:** Children aged 6 to 12  
**Primary Customers:** Parents, schools, tuition centres, STEM labs, and educational institutions  
**Project Type:** AI + Robotics + Human-Robot Interaction + Child Learning Companion  
**MVP Approach:** Build a reliable, limited-scope desktop social robot with strong robotics presence, expressive eyes, safe AI learning features, emotional check-ins, RGB mood lighting, and a parent dashboard.

---

# 1. Purpose of This Document

This Markdown document is a complete knowledge base for the ELO project. It can be shared with teammates, mentors, faculty, judges, or any AI assistant to understand the full project direction and continue the work.

It includes:

- Project vision
- Problem statement
- Target customers and users
- Final MVP scope
- Feature explanations
- Hardware architecture
- Software architecture
- Parent app plan
- AI safety restrictions
- CAD and 3D printing requirements
- Development roadmap
- Team division
- Demo flow
- Future scope
- Prompts/context for AI agents

---

# 2. Project Vision

ELO is a desktop social robot designed for children aged 6 to 12. It helps children learn, ask questions safely, practise vocabulary, solve math step by step, receive homework guidance, and express their emotions in a child-friendly way.

Unlike a normal chatbot or smart speaker, ELO has a physical robotic body. It can move its head, track the child’s face, show expressive eyes on a display, use RGB mood lighting, speak through a speaker, listen through a microphone, and provide parent-supervised interaction.

The long-term vision is to create a low-cost, safe, friendly, and educational AI robot companion that supports child learning, emotional awareness, and healthy routines.

---

# 3. Core One-Line Pitch

> **ELO is a child-safe desktop social robot that helps children aged 6 to 12 learn, ask questions, practise skills, express emotions, and build routines through safe AI conversation, expressive digital eyes, pan-tilt head movement, face tracking, mood lighting, and parent supervision.**

---

# 4. Problem Statement

Children today are increasingly dependent on passive digital screens, mobile apps, and video content for learning and entertainment. These tools may provide information, but they often lack:

- Physical presence
- Emotional expression
- Guided interaction
- Parent-supervised learning summaries
- Safe topic boundaries
- Personalized encouragement
- Human-like engagement
- Healthy routine-building support

Parents are often unable to sit with children continuously during learning sessions. At the same time, generic AI chatbots are not always designed for children and may not provide enough restrictions, emotional clarity, or parent visibility.

## Final Problem Statement

> **Children aged 6 to 12 need a safe, engaging, and interactive learning companion that can answer questions, guide homework without giving shortcuts, help with vocabulary and math, support emotional check-ins, encourage healthy routines, and provide parents with daily reports and control. Existing chatbots, smart speakers, and learning apps lack physical presence, expressive interaction, and child-focused supervision. ELO solves this by combining safe AI learning with a physical pan-tilt social robot, expressive digital eyes, face tracking, mood lighting, and a parent dashboard.**

---

# 5. Main Selling Point

The strongest selling point of ELO is:

> **ELO turns AI learning into a safe, expressive, parent-supervised robot companion for children.**

ELO is not just a chatbot. It is an embodied AI companion with:

- A face
- Eyes
- Voice
- Head movement
- Emotional behaviour
- Parent monitoring
- Learning support
- Child-safe restrictions

## Simple Selling Line

> **ELO makes learning feel like interacting with a friendly robot, not just using another screen.**

---

# 6. Target Users and Customers

## 6.1 Primary Users

### Children aged 6 to 12

They use ELO for:

- Asking questions
- Learning new words
- Practising math
- Getting homework guidance
- Reading support
- Emotional check-ins
- Breathing exercises
- Encouragement
- Fun educational interaction

## 6.2 Primary Customers

### Parents

Parents may buy or adopt ELO because it helps children:

- Learn safely
- Reduce passive screen time
- Build study habits
- Practise emotional expression
- Stay curious
- Receive friendly encouragement
- Use AI under supervision

### Schools

Schools may use ELO as:

- An AI learning companion
- A STEM/robotics teaching tool
- A classroom interactive assistant
- A demonstration of human-robot interaction
- A safe AI education platform

### Tuition Centres

Tuition centres may use ELO for:

- Interactive Q&A
- Vocabulary practice
- Math practice
- Student engagement
- Learning activity summaries

### STEM Labs and Robotics Clubs

They may use ELO as a platform for:

- AI learning
- Robotics
- Embedded systems
- Servo control
- Eye animation
- Face tracking
- Parent dashboard development

---

# 7. What ELO Is and Is Not

## 7.1 ELO Is

- A child-safe learning companion robot
- A desktop social robot
- An AI tutor assistant
- An emotion-aware interaction system
- A parent-supervised educational robot
- A robotics + AI project platform
- A low-cost, student-buildable prototype

## 7.2 ELO Is Not

- Not a therapist
- Not a medical device
- Not a replacement for parents
- Not a replacement for teachers
- Not a full humanoid robot
- Not a fully autonomous emotional diagnosis system
- Not a homework cheating tool
- Not an unrestricted chatbot for children

---

# 8. Final MVP Scope

The MVP must focus only on the most important features that can be built reliably by a fresher robotics team within limited time.

## 8.1 Must-Build MVP Features

1. Face tracking
2. Pan-tilt head movement
3. Expressive white round eyes on display
4. Eye animations for listening, thinking, speaking, happy, sad, caring, sleepy, surprised, and focus mode
5. RGB mood lighting
6. Head nodding and emotional movement
7. Voice-based AI learning interaction
8. Kid-safe Q&A
9. Vocabulary builder
10. Math step-by-step helper
11. Homework guidance
12. Emotion check-ins
13. Breathing exercises
14. Encouragement messages
15. Parent dashboard/web app
16. Daily reports
17. Restrictions and safety controls
18. Privacy mode

## 8.2 Removed From MVP

These are useful but should not be built in the first version:

1. Touch response
2. Native Android/iOS app
3. Face recognition
4. Camera-based facial emotion detection
5. Servo ears
6. Vibration motor
7. Fully offline AI
8. Multiple child profiles
9. Smart-home control
10. Advanced analytics
11. Live video feed to parent app
12. Payment/subscription system
13. Emotion diagnosis

---

# 9. Final Product Positioning

## Recommended Project Title

# **ELO: A Child-Safe Emotion-Aware Pan-Tilt Learning Companion Robot**

## Recommended Subtitle

> **A desktop social robot that helps children learn, express emotions, and build routines through safe AI conversation, expressive digital eyes, face tracking, mood lighting, and parent supervision.**

## Competition/Hackathon Positioning

ELO belongs to the following domains:

- Social robotics
- Educational technology
- Human-robot interaction
- Child-safe AI
- AI-powered learning assistance
- Embedded systems
- Parent-supervised AI products

---

# 10. Feature Details

## 10.1 Face Tracking

### Purpose

Face tracking makes ELO feel alive and robotic. It allows ELO to look toward the child during interaction.

### What It Does

- Detects the child’s face using the camera
- Finds whether the face is left, right, up, or down in the frame
- Sends pan/tilt commands to move the head
- Keeps the face centered
- Gives the feeling of eye contact

### MVP Implementation

- Use camera frames from the Raspberry Pi
- Send frames or face-position data to the PC backend
- Run face detection using OpenCV or MediaPipe
- Calculate target pan and tilt angles
- Send servo commands to ESP32

### Important Rule

Do face tracking, not face recognition. Face recognition increases complexity and privacy risk.

---

## 10.2 Pan-Tilt Head

### Purpose

The pan-tilt head is the main visible robotics feature. It proves that ELO is a robot and not just software.

### Movements

- Pan left
- Pan right
- Tilt up
- Tilt down
- Head nod
- Thinking movement
- Sad/caring downward tilt
- Happy small nod
- Idle scanning motion

### Recommended Range

- Pan: about 180° total movement
- Tilt: around +40° upward and -30° downward

### Hardware

- 2 x MG90S metal gear servos
- Pan-tilt bracket or 3D printed neck mechanism
- ESP32 for control
- Separate 5V servo power supply

---

## 10.3 Expressive Eyes

### Final Eye Style

The eyes must be:

- Two white round circles
- On a black display background
- No black pupils
- No black centers
- No blue iris
- Minimal and clean
- Eyebrows should not appear in normal/default expressions
- Brows may appear only for certain emotions such as sad or worried

### Required MVP Eye Expressions

1. Calm / idle
2. Listening
3. Thinking
4. Speaking
5. Happy
6. Caring
7. Sad
8. Sleepy
9. Surprised
10. Focus mode

### How Expressions Are Created

Use variations in:

- Eye size
- Eye spacing
- Eye vertical position
- Blink timing
- Lid shape
- Motion
- Optional brows only for sad/worried expressions

### Suggested Implementation

Use Python Pygame on Raspberry Pi for lightweight full-screen eye animations.

---

## 10.4 RGB Mood Lighting

### Purpose

RGB lighting helps children understand the robot’s state visually.

### Mood Mapping

| Robot State | Light Colour |
|---|---|
| Listening | Blue |
| Thinking | Purple |
| Speaking | Soft white or blue |
| Happy | Warm yellow |
| Caring | Cyan |
| Sad | Dim blue |
| Focus mode | Steady blue |
| Alert/restriction | Red |
| Privacy mode | Soft white |
| Sleep mode | Dim purple |

### Hardware

- WS2812B addressable RGB LED strip or ring
- Controlled by ESP32
- Separate power if needed

---

## 10.5 Head Nodding and Body Language

### Purpose

Movement makes ELO feel emotionally present.

### Behaviour Mapping

| Emotion/State | Head Movement |
|---|---|
| Listening | Turns toward child |
| Thinking | Slight side-to-side movement |
| Speaking | Small natural movement |
| Happy | Quick small nod |
| Caring | Slow gentle tilt |
| Sad | Head tilts downward |
| Surprised | Slight upward movement |
| Focus | Still and attentive |
| Sleepy | Head slowly lowers |

---

## 10.6 Voice Interaction

### Purpose

Children interact with ELO naturally through speech.

### Flow

1. Child speaks
2. Raspberry Pi records audio
3. Audio is sent to PC/cloud
4. Speech-to-text converts it into text
5. AI tutor generates a safe response
6. Text-to-speech generates audio
7. Raspberry Pi plays the response
8. Eyes show speaking animation

### Recommended Approach

For MVP, use cloud or PC-based speech-to-text and text-to-speech. Avoid running heavy STT/TTS locally on Raspberry Pi 1GB.

---

## 10.7 Kid-Safe Q&A

### Purpose

Children can ask general learning questions.

Example:

Child: “Why is the sky blue?”  
ELO: “Great question! The sky looks blue because sunlight spreads in the air, and blue light spreads more than other colours.”

### Rules

- Use simple language
- Age-appropriate explanation
- Avoid unsafe topics
- Avoid excessive detail
- Encourage curiosity
- Ask follow-up questions

---

## 10.8 Vocabulary Builder

### Purpose

ELO helps children learn new words.

### Features

- Word of the day
- Meaning
- Simple example sentence
- Child practice sentence
- Positive feedback

### Example

ELO: “Today’s word is curious. Curious means wanting to learn or know more. Can you use curious in a sentence?”

---

## 10.9 Math Step-by-Step Helper

### Purpose

ELO helps children solve math problems without giving direct shortcuts.

### Rule

ELO must guide step by step, not simply give the answer immediately.

### Example

Child: “What is 8 times 3?”  
ELO: “Let us solve it together. 8 times 3 means 8 added three times: 8 plus 8 plus 8. What do you get?”

### Supported MVP Math Topics

- Addition
- Subtraction
- Multiplication
- Division
- Simple fractions
- Word problems
- Basic patterns

---

## 10.10 Homework Guidance

### Purpose

ELO helps children understand homework concepts.

### Important Restriction

ELO must not directly complete homework for the child.

### Behaviour

- Explains the concept
- Gives hints
- Asks guiding questions
- Encourages the child to try
- Checks understanding

---

## 10.11 Emotion Check-Ins

### Purpose

Children learn to identify and express feelings.

### Flow

ELO asks:

> “How are you feeling today — happy, sad, angry, tired, nervous, or excited?”

Child responds.

ELO reacts with:

- Matching eyes
- Matching light
- Gentle voice response
- Optional breathing exercise
- Encouragement

### Supported MVP Emotions

- Happy
- Sad
- Angry
- Nervous
- Tired
- Excited
- Confused
- Bored

---

## 10.12 Breathing Exercise

### Purpose

ELO helps children calm down when they feel nervous, angry, or stressed.

### Example Exercise

ELO says:

1. “Let us breathe in slowly.”
2. “Hold for a moment.”
3. “Now breathe out slowly.”
4. “Great job. Let us do it two more times.”

### Robot Behaviour

- Caring eyes
- Cyan or soft blue light
- Slow head movement
- Gentle voice

---

## 10.13 Encouragement Messages

### Purpose

ELO motivates children during learning.

### Examples

- “Good try! Let us solve it together.”
- “You are doing better than you think.”
- “Mistakes help us learn.”
- “Great job completing your focus time.”
- “I am proud of your effort.”

---

## 10.14 Restrictions and Safety Controls

### Purpose

ELO must be safe for children.

### Safety Features

- Age-appropriate responses
- Restricted topics
- Parent-controlled allowed subjects
- No unsafe advice
- No medical claims
- No emotional diagnosis
- No adult content
- No violent or harmful content
- No unrestricted browsing
- No direct homework cheating
- No manipulation or dependency language

### Parent Control Options

- Learning-only mode
- Fun chat on/off
- Allowed subjects
- Blocked topics
- Max daily usage time
- Privacy mode
- Mic/camera controls
- Report visibility

---

# 11. Parent App / Dashboard

## 11.1 App Type

For MVP, build a **web dashboard / PWA**, not a native Android/iOS app.

This can still look like a mobile app and open in a phone browser.

## 11.2 Parent Dashboard Purpose

The parent app gives parents visibility and control.

Parents can:

- View daily reports
- See what the child learned
- See mood check-ins
- Control restrictions
- Set schedules
- Enable privacy mode
- Start/stop robot sessions

---

## 11.3 Parent App Screens

### Screen 1: Dashboard

Shows:

- Today’s usage time
- Current robot status
- Last session summary
- Mood check-in result
- Learning topics
- Focus/learning sessions

### Screen 2: Daily Report

Shows:

- Questions asked
- Subjects discussed
- Vocabulary words learned
- Math topics practised
- Homework guidance sessions
- Mood check-in result
- Breathing exercises completed
- Encouragement moments
- Total usage time

### Screen 3: Restrictions

Parents can set:

- Allowed subjects
- Blocked topics
- Learning-only mode
- Fun mode on/off
- Maximum usage time
- Safe response level
- Mic on/off
- Camera on/off

### Screen 4: Robot Control

Controls:

- Start robot
- Stop robot
- Sleep mode
- Privacy mode
- Volume
- Study schedule
- Restart session

### Screen 5: Child Profile

Includes:

- Child name
- Age
- Grade/class
- Preferred subjects
- Learning level
- Parent notes

---

## 11.4 Parent Report Data

For MVP, store summaries instead of full raw conversations.

Example daily report:

```json
{
  "date": "2026-07-12",
  "usage_minutes": 24,
  "mood_checkin": "nervous",
  "learning_topics": ["photosynthesis", "multiplication", "vocabulary"],
  "vocabulary_words": ["curious", "observe"],
  "math_topics": ["multiplication"],
  "breathing_exercises_completed": 1,
  "restricted_queries_blocked": 0,
  "summary": "The child asked science questions, practised multiplication, and completed one calming breathing exercise."
}
```

---

# 12. Hardware Architecture

## 12.1 Overall Hardware Design

ELO uses a hybrid architecture:

- Raspberry Pi 4 Model B 1GB as robot face and communication client
- ESP32 as actuator and lighting controller
- PC/cloud as AI brain
- 3D printed body as robot structure

```mermaid
flowchart TD
    Child[Child User]
    Robot[ELO Robot Body]
    Pi[Raspberry Pi 4 1GB]
    ESP[ESP32 Controller]
    PC[PC / Cloud AI Brain]
    Parent[Parent Web Dashboard]

    Child -->|Voice + Face| Robot
    Robot --> Pi
    Pi -->|Audio / Camera / State| PC
    PC -->|AI Response + Mood + Commands| Pi
    Pi -->|Servo / LED Commands| ESP
    ESP -->|Pan-Tilt Head + RGB LEDs| Robot
    PC -->|Reports + Controls| Parent
    Parent -->|Restrictions + Settings| PC
```

---

## 12.2 Hardware Components Table

| Sl. No. | Component | Quantity | Priority | Purpose |
|---:|---|---:|---|---|
| 1 | Raspberry Pi 4 Model B 1GB | 1 | Must-have | Runs robot face, audio/video capture, and communication client |
| 2 | ESP32 Development Board | 1 | Must-have | Controls servos, RGB LEDs, and hardware commands |
| 3 | 5-inch HDMI Display | 1 | Must-have | Shows animated expressive eyes |
| 4 | USB Camera / Pi Camera | 1 | Must-have | Captures face for tracking |
| 5 | USB Microphone | 1 | Must-have | Captures child voice |
| 6 | Speaker | 1 | Must-have | Plays ELO voice responses |
| 7 | MAX98357A Amplifier | 1 | Recommended | Drives internal speaker if using raw speaker |
| 8 | MG90S Servo Motor | 2 | Must-have | One for pan, one for tilt |
| 9 | Pan-Tilt Bracket | 1 | Must-have | Mechanical neck mechanism |
| 10 | WS2812B RGB LED Strip/Ring | 1 | Must-have | Mood lighting |
| 11 | microSD Card 32GB/64GB | 1 | Must-have | Raspberry Pi OS and project files |
| 12 | Raspberry Pi 5V 3A USB-C Power Supply | 1 | Must-have | Stable Pi power |
| 13 | Separate 5V 2A/3A Servo/LED Supply | 1 | Must-have | Powers servos and LEDs safely |
| 14 | LM2596 Buck Converter | 1 | Recommended | Voltage regulation if using battery/adaptor input |
| 15 | Cooling Fan/Heatsink | 1 | Recommended | Keeps Pi stable |
| 16 | Push Button | 1-2 | Recommended | Privacy mode / stop / reset |
| 17 | Wires and Connectors | 1 set | Must-have | Electrical connections |
| 18 | Breadboard / Perfboard | 1 | Must-have | Prototyping and stable wiring |
| 19 | Screws, Standoffs, Cable Ties | 1 set | Must-have | Assembly and mounting |
| 20 | 3D Printed Head and Body | 1 set | Must-have | Final physical robot chassis |
| 21 | Micro-HDMI Cable/Adapter | 1 | Must-have | Connects Pi to display |
| 22 | USB Hub | 1 | Optional | If USB ports are insufficient |
| 23 | Camera Privacy Shutter | 1 | Optional | Physical privacy feature |

---

## 12.3 Hardware Roles

### Raspberry Pi 4 Model B 1GB

Responsibilities:

- Runs eye display
- Records audio
- Plays audio
- Captures camera frames
- Communicates with PC backend
- Sends commands to ESP32

It should not run heavy AI locally.

### ESP32

Responsibilities:

- Pan servo control
- Tilt servo control
- RGB LED control
- Smooth head movements
- Hardware command execution

### PC / Cloud

Responsibilities:

- Speech-to-text
- AI tutor response
- Emotion engine
- Safety filters
- Face tracking processing
- Parent dashboard backend
- Report generation

---

## 12.4 Power Rules

Important power safety rules:

1. Do not power servos from Raspberry Pi GPIO pins.
2. Use separate 5V supply for servos and LEDs.
3. Raspberry Pi, ESP32, servo supply, and LED supply must share common ground.
4. Use stable power adapters for demo reliability.
5. Avoid battery in MVP unless required.

---

# 13. CAD and Mechanical Design

## 13.1 Overall Physical Form

ELO should have three clear parts:

1. Rounded-square display head
2. Visible pan-tilt neck mechanism
3. Compact square/rounded body base

## 13.2 Head Design Requirements

The head must hold:

- 5-inch display
- Camera above display
- Cable routing
- Tilt servo mount
- Display bezel
- Ventilation gaps

The face should be:

- Glossy black front
- Two white round eyes on screen
- Minimal and friendly

## 13.3 Neck Design Requirements

The neck must support:

- Pan servo
- Tilt servo
- Mechanical stability
- Smooth motion
- Wire pass-through
- Head weight balance

Recommended first approach:

- Use ready-made pan-tilt bracket for prototype
- Later convert to custom 3D printed neck

## 13.4 Body/Base Design Requirements

The body must hold:

- Raspberry Pi
- ESP32
- Speaker
- Amplifier
- Power input
- RGB LED strip
- Buttons
- Wiring
- Ventilation

The body should include:

- Speaker grille
- RGB light strip location
- Rear access panel
- Cable holes
- Screw mounts
- Rubber feet

## 13.5 CAD Design Guidelines

- Keep the design simple
- Avoid complex curves in first print
- Make display mount removable
- Keep electronics accessible
- Leave enough internal space for wires
- Print small test parts before final body
- Design around actual measured components

---

# 14. Software Architecture

## 14.1 General Software Stack

| Layer | Suggested Tech |
|---|---|
| Robot Face | Python + Pygame |
| Robot Client | Python |
| Camera Capture | OpenCV |
| Face Tracking | OpenCV / MediaPipe on PC |
| Audio Recording | PyAudio / sounddevice |
| Speech-to-Text | Whisper API / Google STT / browser STT / cloud STT |
| AI Tutor | OpenAI / Groq / Gemini API |
| Emotion Engine | LLM classification + rule mapping |
| Text-to-Speech | Edge TTS / Google TTS / ElevenLabs / pyttsx3 for fallback |
| Backend | FastAPI / Node.js Express |
| Real-Time Communication | WebSocket / HTTP |
| Parent Dashboard Frontend | React + Vite + Tailwind CSS |
| Database | SQLite for MVP, PostgreSQL/Supabase later |
| ESP32 Firmware | Arduino C++ |
| LED Control | FastLED / Adafruit NeoPixel |
| Servo Control | ESP32Servo / Servo library |

---

## 14.2 Main Software Modules

```mermaid
flowchart LR
    A[Robot Face Module] --> B[Robot Client]
    B --> C[Backend Server]
    C --> D[AI Tutor Module]
    C --> E[Emotion Engine]
    C --> F[Safety Filter]
    C --> G[Report Generator]
    C --> H[Parent Dashboard]
    C --> I[Face Tracking Module]
    B --> J[ESP32 Controller]
```

---

## 14.3 Robot Face Module

Runs on Raspberry Pi.

Responsibilities:

- Display eyes
- Animate blinking
- Change expressions
- Show listening/thinking/speaking states
- Run idle animations
- Receive state commands from backend

Recommended implementation:

- Python Pygame
- Fullscreen black background
- Two white round eyes

---

## 14.4 Robot Client Module

Runs on Raspberry Pi.

Responsibilities:

- Records audio
- Captures camera frames
- Sends data to backend
- Receives responses
- Plays TTS audio
- Updates eye state
- Sends movement commands to ESP32

---

## 14.5 Backend Server

Runs on PC or cloud.

Responsibilities:

- Receives audio/text/frame input
- Converts speech to text
- Runs AI tutor
- Applies safety restrictions
- Detects emotion
- Generates behaviour command
- Stores report data
- Sends commands to robot
- Serves parent dashboard

---

## 14.6 AI Tutor Module

Responsibilities:

- Kid-safe Q&A
- Vocabulary builder
- Math step-by-step helper
- Homework guidance
- Reading/story explanations if added

AI tutor style:

- Simple
- Encouraging
- Age-appropriate
- Step-by-step
- Safe
- Never gives harmful content

---

## 14.7 Emotion Engine

Responsibilities:

- Understand child’s emotional tone from text
- Ask mood check-ins
- Trigger encouragement
- Trigger breathing exercise
- Select robot expression
- Select LED colour
- Select head movement

Example mapping:

```json
{
  "emotion": "nervous",
  "response_mode": "calm_support",
  "eyes": "caring",
  "led": "cyan",
  "head_motion": "slow_tilt",
  "activity": "breathing_exercise"
}
```

---

## 14.8 Safety Filter

Responsibilities:

- Check if the child’s request is safe
- Apply parent restrictions
- Block unsafe topics
- Rewrite responses in child-safe style
- Prevent direct homework cheating
- Prevent over-personal emotional dependency

---

## 14.9 Behaviour Engine

The behaviour engine converts AI/emotion states into robot actions.

Example:

```json
{
  "robot_state": "thinking",
  "eyes": "thinking",
  "led": "purple",
  "head": "look_left_right",
  "speech": "Let me think about that."
}
```

---

# 15. Communication Workflow

## 15.1 Full Interaction Workflow

```mermaid
sequenceDiagram
    participant C as Child
    participant R as ELO Robot/Pi
    participant B as Backend PC/Cloud
    participant A as AI Tutor
    participant E as ESP32
    participant P as Parent App

    C->>R: Speaks or sits near robot
    R->>B: Sends audio / camera frame
    B->>B: Speech-to-text and face tracking
    B->>A: Sends safe prompt
    A->>B: Returns child-safe answer
    B->>B: Emotion detection + safety filter
    B->>R: Sends response + eye state + audio
    B->>E: Sends movement/light command through Pi
    E->>R: Moves head and changes RGB light
    R->>C: Speaks and shows expression
    B->>P: Updates daily report
```

---

## 15.2 Face Tracking Workflow

```mermaid
flowchart TD
    A[Camera captures frame] --> B[Frame sent to PC backend]
    B --> C[Detect face using OpenCV/MediaPipe]
    C --> D[Find face center]
    D --> E[Compare with screen center]
    E --> F[Calculate pan/tilt correction]
    F --> G[Send command to ESP32]
    G --> H[Move pan-tilt head]
```

---

## 15.3 AI Learning Workflow

```mermaid
flowchart TD
    A[Child asks question] --> B[Speech-to-text]
    B --> C[Safety filter]
    C --> D{Allowed?}
    D -->|No| E[Give safe refusal / redirect]
    D -->|Yes| F[Classify mode: Q&A / Vocabulary / Math / Homework]
    F --> G[Generate child-friendly response]
    G --> H[Emotion and behaviour mapping]
    H --> I[Speak answer + eyes + head + LED]
    I --> J[Save summary to report]
```

---

## 15.4 Parent App Workflow

```mermaid
flowchart TD
    A[Parent opens dashboard] --> B[Login]
    B --> C[View child profile]
    C --> D[View daily report]
    C --> E[Set restrictions]
    C --> F[Control robot mode]
    E --> G[Backend updates safety rules]
    F --> H[Robot receives mode command]
    D --> I[Parent understands learning and mood activity]
```

---

# 16. API and Command Design

## 16.1 Robot State Command

Backend can send state commands to robot.

Example:

```json
{
  "state": "speaking",
  "eyes": "happy",
  "led": "yellow",
  "head_motion": "nod_small",
  "text": "Great job! You solved it.",
  "audio_url": "/audio/response_001.wav"
}
```

## 16.2 ESP32 Command Examples

Simple serial commands:

```text
PAN:90
TILT:30
LED:BLUE
NOD:2
STATE:HAPPY
STATE:THINKING
STATE:CARING
RESET
```

JSON command alternative:

```json
{
  "pan": 90,
  "tilt": 25,
  "led": "cyan",
  "motion": "slow_tilt"
}
```

---

# 17. Database Plan

## 17.1 MVP Database

Use SQLite for MVP.

Tables:

### children

- id
- name
- age
- grade
- preferred_subjects
- created_at

### sessions

- id
- child_id
- start_time
- end_time
- duration_minutes
- session_summary

### learning_logs

- id
- session_id
- type
- topic
- summary
- created_at

### mood_logs

- id
- session_id
- mood
- support_action
- created_at

### restrictions

- id
- child_id
- allowed_subjects
- blocked_topics
- max_usage_minutes
- fun_chat_allowed
- camera_enabled
- microphone_enabled

### robot_events

- id
- session_id
- event_type
- robot_state
- created_at

---

# 18. Suggested Folder Structure

```text
elo-project/
│
├── robot-pi/
│   ├── main.py
│   ├── eyes/
│   │   ├── eye_engine.py
│   │   ├── expressions.py
│   │   └── assets/
│   ├── audio/
│   │   ├── recorder.py
│   │   └── player.py
│   ├── camera/
│   │   └── capture.py
│   ├── communication/
│   │   ├── websocket_client.py
│   │   └── esp32_serial.py
│   └── config.py
│
├── esp32-firmware/
│   ├── elo_controller.ino
│   ├── servo_control.h
│   ├── led_control.h
│   └── command_parser.h
│
├── backend/
│   ├── main.py
│   ├── routes/
│   │   ├── robot.py
│   │   ├── parent.py
│   │   └── reports.py
│   ├── ai/
│   │   ├── tutor.py
│   │   ├── emotion_engine.py
│   │   ├── safety_filter.py
│   │   └── prompts.py
│   ├── face_tracking/
│   │   └── tracker.py
│   ├── audio/
│   │   ├── stt.py
│   │   └── tts.py
│   ├── database/
│   │   ├── models.py
│   │   └── db.py
│   └── report_generator.py
│
├── parent-dashboard/
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── services/
│   │   └── App.jsx
│   └── package.json
│
├── cad/
│   ├── head/
│   ├── body/
│   ├── neck/
│   └── mounts/
│
├── docs/
│   ├── project_knowledge_base.md
│   ├── hardware_report.md
│   ├── demo_script.md
│   └── presentation_notes.md
│
└── README.md
```

---

# 19. Development Roadmap

## Phase 1: Project Freeze and Planning

Duration: 1 week

Tasks:

- Freeze MVP features
- Finalize hardware architecture
- Finalize software architecture
- Decide display size
- Decide pan-tilt design
- Divide team roles

Deliverables:

- Final project scope
- Hardware purchase list
- Architecture diagram

---

## Phase 2: Eye Animation Prototype

Duration: 1 week

Tasks:

- Build Pygame eye display
- Add blinking
- Add expressions
- Add state switching

Deliverable:

- Eyes working on laptop or Raspberry Pi

---

## Phase 3: Pan-Tilt Hardware Prototype

Duration: 1 week

Tasks:

- Connect ESP32
- Test servos
- Test pan/tilt motion
- Implement command parser
- Test nodding and reset

Deliverable:

- Head movement works through commands

---

## Phase 4: Face Tracking

Duration: 1 to 2 weeks

Tasks:

- Connect camera
- Detect face
- Calculate pan/tilt correction
- Smooth servo motion
- Test with child/adult face positions

Deliverable:

- ELO follows a face

---

## Phase 5: Voice + AI Tutor

Duration: 2 weeks

Tasks:

- Audio recording
- Speech-to-text
- AI tutor prompt
- Text-to-speech
- Speaker playback
- Eye state during listening/thinking/speaking

Deliverable:

- Child can ask and receive safe learning responses

---

## Phase 6: Emotion Engine

Duration: 1 week

Tasks:

- Add mood check-in
- Add emotion classification
- Add encouragement messages
- Add breathing exercise
- Map emotions to eyes, head, and light

Deliverable:

- ELO performs emotional support interactions

---

## Phase 7: Parent Dashboard

Duration: 1 to 2 weeks

Tasks:

- Build dashboard UI
- Add child profile
- Add daily report
- Add restrictions screen
- Add robot control screen
- Connect backend APIs

Deliverable:

- Parent can view reports and control restrictions

---

## Phase 8: CAD and 3D Printing

Duration: 2 weeks, parallel with software

Tasks:

- Measure actual components
- Design head
- Design body
- Design neck mount
- Print test parts
- Print final body

Deliverable:

- Physical robot body ready

---

## Phase 9: Final Integration

Duration: 1 week

Tasks:

- Mount display
- Mount camera
- Mount servos
- Mount speaker and mic
- Mount LEDs
- Connect Pi and ESP32
- Test full system

Deliverable:

- Fully assembled MVP robot

---

## Phase 10: Demo Polish

Duration: 1 week

Tasks:

- Smooth robot movement
- Improve expressions
- Prepare demo script
- Prepare parent app demo
- Record backup video
- Prepare presentation

Deliverable:

- Final project demo ready

---

# 20. Team Role Division

## Team Member 1: CAD and Mechanical

Responsibilities:

- 3D model of head
- 3D model of body
- Neck mechanism
- Servo mounting
- Display mounting
- Camera mounting
- Speaker grille
- Final assembly

## Team Member 2: Hardware and Embedded

Responsibilities:

- ESP32 firmware
- Servo control
- LED control
- Power wiring
- Pi to ESP32 communication
- Hardware debugging

## Team Member 3: AI and Backend

Responsibilities:

- AI tutor
- Emotion engine
- Safety filter
- Report generation
- Backend APIs
- Face tracking

## Team Member 4: Robot UI and Parent Dashboard

Responsibilities:

- Eye animations
- Parent dashboard frontend
- Report UI
- Restriction UI
- Robot control UI
- Demo interface

If the team has only 3 members:

1. CAD + hardware
2. AI + backend
3. Eyes + parent dashboard

---

# 21. Demo Flow

## Scene 1: Wake Up and Face Tracking

Child sits in front of ELO.

ELO detects the face and turns its head toward the child.

ELO says:

> “Hi! Ready to learn something fun today?”

Robot state:

- Calm eyes
- Blue/white light
- Head faces child

---

## Scene 2: Learning Q&A

Child asks:

> “Why do plants need sunlight?”

ELO responds:

> “Great question! Plants use sunlight to make their food. This process is called photosynthesis.”

Robot state:

- Thinking eyes while processing
- Speaking eyes while replying
- Small head movement

---

## Scene 3: Vocabulary Builder

Child says:

> “Teach me a new word.”

ELO responds:

> “Today’s word is curious. Curious means wanting to learn or know more. Can you use it in a sentence?”

---

## Scene 4: Math Helper

Child says:

> “Help me with 8 times 3.”

ELO responds:

> “Let us solve it step by step. 8 times 3 means 8 added three times: 8 plus 8 plus 8. What do you get?”

---

## Scene 5: Emotion Check-In

ELO asks:

> “How are you feeling today?”

Child says:

> “I feel nervous.”

ELO responds:

> “That is okay. Let us take three slow breaths together.”

Robot state:

- Caring eyes
- Cyan light
- Slow head movement

---

## Scene 6: Parent Report

Parent opens dashboard and sees:

- Child asked 4 science questions
- Learned 2 vocabulary words
- Practised multiplication
- Mood check-in: nervous
- Breathing exercise completed
- Total session time: 18 minutes

This completes the story: learning + emotion + robotics + parent supervision.

---

# 22. Testing Plan

## 22.1 Hardware Testing

Test:

- Servo pan movement
- Servo tilt movement
- RGB LED colours
- Display startup
- Camera detection
- Microphone recording
- Speaker playback
- Power stability
- Pi and ESP32 communication

## 22.2 Software Testing

Test:

- Eye expressions
- Speech-to-text accuracy
- AI tutor responses
- Safety filter
- Emotion check-ins
- Breathing exercise
- Report generation
- Parent dashboard controls

## 22.3 Demo Reliability Testing

Test:

- Full demo flow repeatedly
- Offline fallback expressions
- Servo smoothness
- Camera lighting conditions
- Audio clarity
- Backup scripted mode

---

# 23. AI Prompting Rules for ELO

## 23.1 AI Tutor Behaviour

The AI must:

- Speak simply
- Be age-appropriate
- Encourage the child
- Explain step by step
- Ask guiding questions
- Avoid harmful or adult content
- Avoid giving direct homework answers without explanation
- Redirect unsafe questions

## 23.2 Example System Prompt

```text
You are ELO, a child-safe AI learning companion robot for children aged 6 to 12.
Your job is to help the child learn safely, stay curious, practise vocabulary and math, and express emotions.
Use simple, friendly, age-appropriate language.
Guide children step by step instead of directly doing homework for them.
If the child asks an unsafe, adult, harmful, or restricted question, gently refuse and redirect to a safe learning topic.
When the child feels sad, nervous, angry, or tired, respond supportively and suggest a simple breathing exercise or encouragement.
Do not claim to be a therapist, doctor, parent, or teacher replacement.
Keep answers short and interactive.
```

---

# 24. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Raspberry Pi 1GB is slow | Keep AI on PC/cloud, use Pi only as robot client |
| Servo jitters or Pi reboots | Use separate servo power supply and common ground |
| AI gives unsafe response | Use safety filter + strict system prompt + parent restrictions |
| Face tracking is unstable | Use low resolution, smoothing, and fallback idle mode |
| CAD does not fit components | Measure actual parts before final design; print test mounts |
| Parent app takes too much time | Build simple web dashboard first |
| Voice recognition fails in noise | Use push-to-talk or typed demo fallback |
| Internet/API fails | Add offline scripted demo mode |
| Too many features | Stick to MVP scope and phase future features |

---

# 25. Future Scope

After MVP, ELO can be improved with:

- Touch response
- Native mobile app
- Multiple child profiles
- Better parent analytics
- Face emotion detection
- Local offline AI modules
- Servo ears or side fins
- Vibration feedback
- Storytelling mode
- Reading companion mode
- Classroom group mode
- Teacher dashboard
- Personalized learning plans
- More languages
- Cloud deployment
- Camera privacy shutter
- Subscription-based learning content

---

# 26. Final MVP Definition

> **ELO MVP is a child-safe desktop social robot for ages 6 to 12. It uses a Raspberry Pi 4 1GB, ESP32, display, camera, microphone, speaker, pan-tilt servos, and RGB LEDs to provide face tracking, expressive digital eyes, head movement, voice-based AI learning, emotional check-ins, breathing exercises, encouragement messages, and a parent web dashboard with daily reports and restrictions.**

---

# 27. Final Technical Summary

## Robot Hardware

- Raspberry Pi 4 Model B 1GB
- ESP32
- 5-inch display
- Camera
- Microphone
- Speaker
- 2 MG90S servos
- RGB LED strip
- 3D printed body

## Main Software

- Python Pygame for eyes
- Python robot client on Pi
- ESP32 Arduino firmware
- FastAPI backend
- OpenCV/MediaPipe for face tracking
- LLM API for tutor
- STT and TTS API
- React parent dashboard
- SQLite database

## Main Features

- Face tracking
- Pan-tilt head
- Expressive eyes
- Mood lighting
- Voice conversation
- Kid-safe Q&A
- Vocabulary builder
- Math helper
- Homework guidance
- Emotion check-ins
- Breathing exercises
- Parent reports
- Restrictions

---

# 28. Final Message to Teammates

ELO should not become a huge unrealistic project. We must focus on building a clean and reliable MVP.

Our goal is not to build every possible feature. Our goal is to build a robot that clearly proves:

1. It is a real robot.
2. It can look at the child.
3. It can express emotions.
4. It can talk and teach safely.
5. It can support emotional check-ins.
6. It gives parents visibility and control.

If we build these features properly, ELO will be a strong and presentable AI + robotics project.

---

# 29. AI Agent Context Prompt

Use this prompt when giving the project to another AI assistant:

```text
You are helping us build ELO, a child-safe emotion-aware pan-tilt learning companion robot for children aged 6 to 12.

ELO is a desktop social robot with a Raspberry Pi 4 Model B 1GB, ESP32, 5-inch display, camera, microphone, speaker, two MG90S servos for pan-tilt movement, RGB mood lighting, and a 3D printed body.

The Raspberry Pi acts as the robot face and communication client. It runs the animated eyes, captures audio/video, plays responses, and communicates with the backend and ESP32. The ESP32 controls servos and RGB LEDs. A PC/cloud backend handles AI tutor responses, speech-to-text, text-to-speech, emotion engine, safety restrictions, face tracking, reports, and parent dashboard APIs.

The MVP features are face tracking, pan-tilt head, expressive white round eyes, listening/thinking/speaking animations, RGB mood lighting, head nodding, kid-safe Q&A, vocabulary builder, math step-by-step helper, homework guidance, emotion check-ins, breathing exercises, encouragement messages, parent dashboard, daily reports, restrictions, and privacy controls.

Do not add unnecessary features like touch response, native mobile app, face recognition, camera-based facial emotion detection, servo ears, offline LLM, or advanced analytics in the MVP unless explicitly asked.

All responses and designs should stay practical for a fresher robotics team building a semester MVP. Prioritize reliability, clarity, safety, and demo quality.
```

---

# 30. End of Document

This document defines the current accepted scope and direction of the ELO project. Any future work should follow this MVP-first approach unless the team deliberately decides to expand the scope after completing the core prototype.
