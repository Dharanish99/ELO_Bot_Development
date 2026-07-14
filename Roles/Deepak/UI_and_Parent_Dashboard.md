# ELO — Deepak's Module Spec
## Parent App / Dashboard

> **From:** Dharanish (Team Lead)
> **To:** Deepak
> **Read alongside:** `ELO_Project_Knowledge_Base.md` (project vision) + `00_ELO_Master_Integration_Contract.md` (interfaces)

You own **the parent's window into ELO**. Parents will judge the product on your app more than on the robot itself — this is where trust is earned. Your work is the one thing that turns "cool robot" into "I'll pay for this."

---

## 1. Your Scope (unchanged, only clarified)

- Parent login & auth
- Dashboard (usage, live status, mood glance)
- Child profile CRUD
- Daily reports view (learning, mood, usage)
- Robot settings (start/stop, sleep, privacy, volume)
- Screen-time controls (max daily minutes, blocked topics)
- Notifications (restricted attempts, long inactivity, weekly summary)

> **Practical adjustment I'm making:** the original list mentioned "Robot UI" as a deliverable — that's actually Akhilesh's screen on the Pi, not yours. I'm removing it from your side. Your three deliverables are: **Parent App (mobile-first web)**, **Dashboard (desktop view of same app)**, and **the notification/settings layer**. Same code, two responsive layouts.

---

## 2. Tech Stack (fixed)

- **React 18 + Vite** (Manjunath's backend serves OpenAPI; use `openapi-typescript` to generate the client — do NOT hand-write API calls)
- **Tailwind CSS** for styling
- **React Router** for navigation
- **Recharts** for mood trend graphs
- **Zustand** for client state (lighter than Redux, plenty for MVP)
- **Auth:** JWT stored in memory + refresh cookie (Manjunath's `/auth/login`)

Deploy as a static build served by the FastAPI backend during MVP (single origin, no CORS pain).

---

## 3. Screens & Routes

| Route | Screen | Primary data source |
|---|---|---|
| `/login` | Parent login | `POST /auth/login` |
| `/` | Dashboard | `GET /children`, `GET /robot/status`, `GET /reports/daily` (today) |
| `/child/:id` | Child profile detail | `GET /children/{id}` |
| `/child/:id/reports` | Reports list (calendar) | `GET /reports/daily?date=...` |
| `/child/:id/reports/:date` | Daily report detail | same |
| `/child/:id/mood` | Mood trend (7d / 30d) | `GET /reports/mood?range=7d` |
| `/child/:id/restrictions` | Blocked topics, screen-time | `GET/PUT /restrictions/{id}` |
| `/robot` | Robot control panel | `POST /robot/command`, `GET /robot/status` |
| `/notifications` | Alerts inbox | `GET /notifications` |
| `/settings` | Parent account settings | (client-side + auth API) |

### 3.1 Dashboard (home) — the money screen

Above the fold on mobile you must show:
1. **Robot live status pill** — Online/Offline · Current state (from `/robot/status`)
2. **Today's usage** — minutes used vs. limit (progress bar)
3. **Today's mood glance** — 3 emojis with counts (from `/reports/daily`)
4. **Alerts** — if any restricted-topic attempt in last 24h, a red banner

Below the fold: quick actions (Sleep, Privacy, Stop), and "See today's report" CTA.

### 3.2 Daily Report screen

Layout:
- Header: date, total minutes, sessions count
- Learning card: topics covered, questions asked, new vocabulary (chips), math topics
- Mood card: donut chart of emotions detected during sessions
- Highlight card: LLM-generated 1-liner ("Great progress on multiplication today!")
- Concerns card (only if `concerns[]` non-empty): shown in soft orange, not red

### 3.3 Restrictions screen

- Toggle: **Fun mode** (looser — allows jokes/stories with less strict tone)
- Multi-select chips: blocked topics — pre-populated list ("violence", "romance", "politics", "brand names", "social media", "adult content") + free-text add
- Slider: **Max daily minutes** (15..180)
- Toggles: mic enabled, camera enabled
- Save button → `PUT /restrictions/{child_id}`

### 3.4 Robot Control panel

Big obvious buttons:
- 🟢 Start / 🔴 Stop
- 😴 Sleep mode
- 🔒 Privacy mode (mic + camera off)
- 🔊 Volume slider (0–100)
- Live camera thumbnail? **NO for MVP** — privacy first.

---

## 4. Notifications

Types the backend will emit; you just render them:
- `restriction_hit` — "ELO redirected a question about X."
- `long_inactivity` — "ELO hasn't been used in 5 days."
- `daily_summary_ready` — link to today's report.
- `weekly_summary` — Sunday evening.

Show unread count as a red dot on the bell icon. Mark read via API (Manjunath will provide `PATCH /notifications/{id}`).

---

## 5. Design Principles (non-negotiable for a parent-facing product)

1. **Mobile-first.** Design at 375 px width first; desktop is a wider layout of the same components.
2. **Never show child's raw transcripts by default.** Aggregate summaries only. Raw view requires a "reveal" click and logs a `robot_events` row.
3. **Speak like a friend, not a database.** "12 questions today" not "count_qa: 12".
4. **Two-tap max** for any critical action (Sleep, Privacy).
5. **Loading states everywhere.** Skeletons, not spinners.
6. **Colors:** warm neutrals + one accent color (I suggest a soft teal `#2AB3A6` — but pick once and stick with it).

---

## 6. What You Do NOT Build

- The API — Manjunath does. You consume it.
- Any real-time WebSocket to the robot — status is polled from `/robot/status` at 5 s interval. Keep it simple.
- Push notifications to phones — MVP is web-only. Bell icon inside the app is enough.
- Payment / billing — out of scope.

---

## 7. Mock Mode (mandatory)

Because Manjunath's backend arrives around Week 3, you can't wait. Ship a **mock API layer** from day 1:

```
src/api/index.ts       # real axios client (from openapi-typescript)
src/api/mock.ts        # returns hard-coded JSON
src/api/switch.ts      # picks based on VITE_MOCK=1
```

Every screen must be fully clickable in mock mode by end of Week 2 for the mentor review.

---

## 8. Deliverables

| # | Deliverable | Due |
|---|---|---|
| 1 | Figma / wireframes of all 9 screens (mobile + desktop) | Week 1 |
| 2 | Working shell app with routing + mock API + all screens rendering fake data | Week 2 |
| 3 | Auth + child profile CRUD wired to real backend | Week 4 |
| 4 | Reports + mood charts on real data | Week 5 |
| 5 | Restrictions + robot control panel wired live | Week 6 |
| 6 | Notifications + polish + final responsive pass + deploy build | Week 7 |

---

## 9. Dependencies & Handoffs

| You need from | What |
|---|---|
| **Manjunath** | `openapi.json`, `.env` with base URL, at least mock data for `/reports/daily` by Week 3 |
| **Dharanish** | Static hostname / port for the backend during dev (I'll set up a dev tunnel) |

| Who needs from you | What |
|---|---|
| **Manjunath** | Field-name confirmation on daily report JSON (agree in Week 2) |
| **Dharanish (me)** | A build I can serve behind the backend by Week 7 |

---

## 10. Non-negotiables

1. **Every API call goes through the generated client.** No inline `fetch("/api/...")`.
2. **No hardcoded child IDs / parent IDs.** Always from auth context.
3. **Privacy-first defaults:** blocked topics ON by default (violence, adult content, romance, brand names) for a fresh profile.
4. **No child transcripts on the dashboard.** Only in the "reveal" view.
5. **Ship mock mode from day 1** — this is the fastest way to unblock yourself and demo the UX to the mentors.

The robot can be amazing, but if the parent app feels janky the whole project reads as a toy. Make it feel like a real product.

— Dharanish
