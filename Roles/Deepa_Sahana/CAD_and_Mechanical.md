# ELO — Deepa Sahana's Module Spec
## CAD, Mechanical Design, 3D Printing & Assembly

> **From:** Dharanish (Team Lead)
> **To:** Deepa Sahana
> **Read alongside:** `ELO_Project_Knowledge_Base.md` (project vision) + `00_ELO_Master_Integration_Contract.md` (interfaces — read §1 & §2 at minimum)

You own **the physical robot itself**. Every other subsystem lives *inside* what you build. Weight, balance, servo mounting, cable routing — if any of these is wrong, the whole project fails no matter how good the software is. You are our safety-critical member.

---

## 1. Your Scope (unchanged, only clarified)

- Full CAD design of ELO's body
- Head, base, neck design
- Pan-tilt mechanism
- Servo mounts (2× MG90S)
- Camera mount (USB / Pi camera)
- Display mount (5" HDMI panel, 800×480)
- Wire routing paths
- Speaker placement (front-facing, avoid muffling)
- Microphone placement (top of head, away from speaker)
- WS2812B RGB LED placement (ring around base, or halo behind head)
- 3D printing of all parts
- Final assembly
- Weight optimization / balance

> **Practical adjustment I'm making:** I'm adding **cable-routing channels** as an explicit deliverable, and I'm asking you to publish **an exploded assembly view + a picture-based build guide**. In every student robotics team I've seen, the CAD is done well but the *assembly documentation* is missing — and the lead ends up assembling alone at midnight the day before demo. Not this time. Your build guide is what lets me assemble it with you in one afternoon, not two nights.

---

## 2. Design Language (locked)

- **Shape:** rounded-square head sitting on a rounded-square base, connected by a short neck that holds the pan-tilt mechanism.
- **Vibe:** friendly, non-threatening, "Pixar desk lamp" energy. Not a spider, not a face — a small, curious desk companion.
- **Palette:** matte white + one soft accent color (mint or peach). The RGB LED does the color work — the plastic stays neutral.
- **Size target:** roughly **200 mm tall × 130 mm wide × 130 mm deep** (small enough for a child's desk).
- **Weight target:** **< 700 g total** (so the pan-tilt doesn't strain MG90S servos).

---

## 3. Mechanical Requirements

### 3.1 Pan-Tilt Mechanism
- 2 × **MG90S** metal-gear servos.
- Pan servo in the base/neck junction. Range: **180°** rotation (Serial cmd `PAN:0..180`, 90 = center).
- Tilt servo in the neck/head junction. Range: **60° to 130°** on the wire (90 = level, i.e. +40° up / −30° down). Do **not** design a mechanism that lets tilt go beyond this — it strains the head cable and cracks the mount.
- The head's center of mass must sit **within 15 mm** of the tilt axis. Balance the display + camera around it.

### 3.2 Head Cavity — what must fit inside
- **5" HDMI display** (~120 × 75 × 6 mm active area; check exact PCB dimensions on your unit)
- **USB Camera** or **Pi Camera** aimed forward, above or below the display
- **Microphone** at the top with a small acoustic slot
- Ribbon cables + HDMI + USB routed down through the tilt axis (see §3.4)

### 3.3 Base Cavity — what must fit inside
- **Raspberry Pi 4 Model B** (~85 × 56 × 20 mm; leave 10 mm around USB/Ethernet)
- **ESP32 dev board** (~55 × 28 × 8 mm)
- **Perfboard / PCB** with the power distribution (Dharanish will size this — assume ~70 × 60 mm)
- **Speaker + MAX98357A amplifier** (front-facing; a grille pattern on the front of the base)
- **WS2812B ring** (~50 mm diameter) around the top rim of the base or inside a translucent halo band
- **Cable outlet** at the back for USB-C power (Pi) and 5V DC barrel (servos)
- **Ventilation** — at least two slots for passive Pi airflow

### 3.4 Cable Routing (critical — this is where student projects fail)
- The head-to-base cables (display HDMI, USB camera, mic) MUST pass through the **tilt axis** so they don't twist on tilt movement. Design a **cable strain-relief loop** ~20 mm slack.
- Servo signal wires stay in the neck; keep them away from the mic wire (EMI).
- Power (5V rails) and signal wires routed on **opposite sides** of the base.

### 3.5 Mounts
- **Servo mount:** slot-fit + 2 M2 screws per servo. Do NOT rely on friction.
- **Camera mount:** replaceable insert (so we can swap USB cam ↔ Pi cam without reprinting the head).
- **Display mount:** foam-tape edge + 4 M3 corner posts.
- **LED mount:** either translucent ring insert or a diffuser band — you pick, based on print quality.

---

## 4. Deliverables

| # | Deliverable | Format | Due |
|---|---|---|---|
| 1 | Rough concept sketches / block model of the robot | PDF or Fusion360 screenshots | Week 1 |
| 2 | CAD v1: full assembly, no internals fitted | STEP + STL | Week 2 |
| 3 | Internal fitment: Pi, ESP32, display, servos, camera, mic all placed with clearances | Fusion360 assembly + collision check screenshot | Week 3 |
| 4 | Cable-routing pass + strain relief through tilt axis | Annotated drawings | Week 3 |
| 5 | First print of head + base (may still have small tolerance issues) | Physical parts | Week 4 |
| 6 | Final print (post-tolerance fixes), all parts | Full set of STL + printed parts | Week 5 |
| 7 | **Assembly Guide** (see §5 — mandatory format) | PDF with photos | Week 6 |
| 8 | Assembled robot handed to Dharanish for electronics fit-up | Physical | Week 6 |
| 9 | Final weight report + balance check | 1-page PDF | Week 7 |

Everything committed to `cad/` in the monorepo:
```
cad/
├── source/       # .f3d or .step
├── stl/          # final printable files
├── drawings/     # PDF drawings, dimensions, exploded view
└── assembly_guide.pdf
```

---

## 5. Assembly Guide format (mandatory)

This is the deliverable that lowers our integration risk more than any other.

For each part / subassembly, one page containing:
1. Numbered exploded view (screenshot from CAD)
2. Bill of materials for that step (parts + fasteners + wires)
3. Photo of that step in real life (once printed)
4. Torque / fit notes ("do NOT overtighten the servo horn — 4-finger tight")
5. Cable routing arrows

End with a full **wiring cross-reference** table that says which cable enters which hole (Dharanish will provide the electronics side — you cross-reference the hole labels).

---

## 6. Dependencies & Handoffs

| You need from | What |
|---|---|
| **Dharanish** | Exact PCB / perfboard footprint (Week 2); confirmed display + camera dimensions (Week 2); speaker size |
| **Akhilesh** | Confirmation of display resolution + camera FoV so the front cavity is right |

| Who needs from you | What |
|---|---|
| **Dharanish** | Internal clearances by Week 3 so I can start soldering to match |
| **Everyone** | Printed body by Week 5 so integration week isn't sabotaged by mechanical delays |

---

## 7. Print Settings (baseline — adjust per printer)

- Material: **PLA+** (easy, food-safe adjacent, matte white)
- Layer height: 0.2 mm
- Walls: 3 perimeters (structural parts), 2 (cosmetic)
- Infill: **25% gyroid** everywhere (light but strong)
- Supports: only where unavoidable — orient parts to minimize
- Tolerance: design holes at **+0.2 mm** oversize for screws, **+0.3 mm** for shafts

---

## 8. Non-negotiables

1. **Total weight under 700 g** — this is a servo lifespan issue, not a preference.
2. **Cables pass through the tilt axis with slack.** No exceptions.
3. **All internal parts are removable without cutting anything.** Screws only.
4. **Assembly guide with photos.** If it's not photographed, it's not delivered.
5. **Print at least one full head + base by Week 4.** We MUST catch tolerance issues before the final print.

You are the reason ELO exists as an object in the real world. Every other person on this team is building software or wiring — you're the only one making a *thing*. Take pride in it, and let me know the second you hit a mechanical problem so we can adjust the electronics side to help.

— Dharanish
