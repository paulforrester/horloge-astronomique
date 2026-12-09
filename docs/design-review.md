# Project and design review, 9 December 2026

Requested by Paul when the three parallel sessions (E1; M5–M7; firmware and simulator) were folded
back into one. It answers three questions:
1. What has been accomplished?
2. What is still open?
3. Do the decisions and the modules, designed in parallel, contradict each other?

**Method.** Every design document, `spec/clock.yaml`, the open PRs (#27, #28) and the key CAD and
firmware files were read in full on `main` at `331e2fc`. Each finding below cites its file. The
conflicts in §3 were re-checked against the source by hand. Nothing was changed: this document only
reports. The fixes are proposed in §6 and wait for Paul.

**In one paragraph.** The design is in good shape and no finding undoes a module. Ten of the
fifteen modules are designed in detail or in concept, the firmware core and the simulator exist,
and the ratio work is done. The real problems sit **between** modules: the case depth was never
fixed and the modules have outgrown the 200 mm plan; the firmware still follows E1's and the
mean-time decisions as they stood before 8 November; and two timing assumptions about E2 were
passed on wrongly (one of them by this session). The shared documents (`architecture.md`,
`decisions.md`, `README.md`, the BOM's totals) have also fallen behind.

---

## 1. Accomplished

### 1.1 By phase

| Phase | Content | State |
|---|---|---|
| 0 | Specification, research, decisions D1–D12 | Done (PRs #1, #2) |
| 1 | Ratio engineering, `tools/ratios`, `spec/clock.yaml`, `docs/gear-trains.md` | Done (PR #3) |
| 2 | Parametric CAD | In progress: see §1.2 |
| 3 | Electronics, firmware, simulator | Design gate, firmware core and simulator done (PRs #19, #22, #25); board layer, bench prototype and PCB to come |
| Local | Tolerance tests, printing, woodworking, bring-up | Not started. The test rig is designed but not printed; BOM Batch 1 is not ordered |

### 1.2 By module

| Module | What it is | State | PRs |
|---|---|---|---|
| CAD library, test rig, coupons | gears, parts, worm, bevel; one-stepper rig; tolerance coupons | Designed, print files ready. **Not printed** | #4 |
| M2 | main dial, calendar ring, setter, year counter, E6 nightly drive | Detail design done (v1). 174 parts, 0 interference, calendar right for 2026–2426 | #5–#10, #12, #14 |
| M1 + M1b | mean-time and legal-time hands, the show releases | Detail design done. 30 printed parts | #11, #13 |
| E2 | the four ages and Death | Parts 1, 2a, 2b done (ring, stops, walk drive, state module, counting trains). 168 parts. **Parts 2c (arms, push pins, Death's forearm) and 3 (figures) to do** | #15–#17, #21 |
| E1 | the two genies | Concept and detail part 1 done (count wheel, strike, glass drive). 71 parts. Hourglass printed; bells by sample set. **Part 2 (figures, plinths, bell mount) to do** | #18, #23, #26; **#27 open** |
| M7 | weekday carousel | Detail design done. Figures are placeholders | #20, #24 |
| M5 | planetarium and Moon globe | Concept and detail part 1 (planetarium) done. 123 parts. **Part 2 (Moon globe, dial, sensors) to do** | #20, #28 |
| M6 | celestial globe | Concept only, all concept decisions settled. No CAD | #20 |
| M0 | controller, firmware, simulator | Design gate (F1–F10); firmware core with 33 host tests; 100-year simulator run, every train within budget | #19, #22, #25 |
| E3, E4 | procession (D15), rooster | **Not started** | — |
| M3 | equations (v1.5) | Not started. M2 provisions it | — |
| M4 / E5 | computus (v2) | Not started | — |
| Case | wooden case (D12) | **Not started. Depth still TBD** | — |

### 1.3 Open pull requests

- **PR #27 (E1, docs only):** records the bell decision (a sample set chosen by ear) and where to buy
  it. **Merged by Paul on 9 December, after this review was written.**
- **PR #28 (M5 part 1):** **merged by Paul on 9 December, after this review was written**, once the
  reasons for its changes from the concept were set out on the PR. Its three proposals (the Moon
  train's new form, the Ø100 drum, the 26 mm drum depth) went in as proposed; `docs/m5-design.md`
  §15.9 still lists them as questions and should record them as settled.

---

## 2. The decisions

### 2.1 Project decisions (`docs/decisions.md`)

D1–D16 are all accepted. Three more records are all labelled **"D-next"**, because the parallel
sessions could not take a number. They need numbers now.

| Record | Content | Proposed number |
|---|---|---|
| D-next (firmware) | F1–F10: carrier PCB after a bench prototype; PCA9685 + DRV8833; RV-3028; phase restored at power-up; separate 6 V rail; quiet hours 22:00–07:00; Arduino IDE; faulted shows off; `sensors:`/`events:` in the spec; the simulator plan | **D17** |
| D-next (E1) | one gearmotor and a count wheel; cross shaft; scotch yoke; 78 mm figures; make-up strokes at E2's resync | **D18** |
| D-next (M5–M7) | **Bordeaux mean time for the whole clock** (UT − 2.28 min) | **D19** |

Later decisions superseded parts of earlier ones. That is recorded, but the **older text was left
standing**, so the file now reads as if both held:

| Older text | Superseded by | Ref |
|---|---|---|
| D2 summary: "Strasbourg time … noon show 12:29 CET" | D14 (shows on legal time) and D-next M5–M7 (Bordeaux mean time) | decisions.md:19 |
| D6 summary: aluminium-extrusion rack | D12 R4 (rack not used) | decisions.md:23, 681 |
| D9 body: "automata stay on mean time", "+11 h in autumn" | D14 (legal time; +23 h) | decisions.md:446, 454 |
| D3 body: 2 × MCP23017; "RV-3028 or DS3231"; 5–6 event motors | F3; BOM (3 × MCP23017); 7 gearmotors in v1 | decisions.md:162, 170, 185 |
| D5: the Gregorian century rule listed under v2 **and** moved into v1 | D5's own recommendation (v1) | decisions.md:285–290 |
| D-next (E1) item 6: "a bought miniature hourglass" | Paul, 8 Nov: printed and painted | decisions.md:903 |

### 2.2 Decisions recorded only in module documents

These are real decisions by Paul with no entry in `decisions.md`. They are consistent with each
other except where §3 says otherwise.

| Where | Decisions |
|---|---|
| `main-dial-feasibility.md` | **"F1–F4"** (eclipse scale 4; layout; hemisphere dome; go-ahead for the rig). The names collide with the firmware's F1–F10 |
| `gear-trains.md` §9 | 1–6, including M3 convention B and the accepted E6 pinion safety factor 2.65 |
| `m1-design.md` §7, §10 | E2 holds its own state (option B); 12 h face, four hands; one cassette for M1 and M1b; plug-in motors |
| `m2-design.md` §11 | design approved; noon at the top; printed carrier; clockwise ring; letter colours; E6 by finger and star; 60:1 worms |
| `e2-design.md` §9, §11.8, §12.7 | turntable; three event motors; heights; cadence; two geared stop shafts; 45° changes; **walk train releases the racks**; gathering pawl; home optos; rack springs; Death one stroke per 3 s |
| `e1-design.md` §12, §15–§17 | count wheel; cross shaft; motor folded inside; printed hourglass; bells by sample set (PR #27) |
| `m5/m6/m7-design.md` | drum A′; module 0.8 for planet trains; Moon globe by belt; pedestal drive; meridian A′; lay shaft; faithful carousel size |

**Recommendation:** keep the detail in the module documents, but add one index table to
`decisions.md` that lists every such decision in one line with its link, and rename the
feasibility study's F1–F4 (for example to "MD1–MD4").

---

## 3. Conflicts between modules

Graded: **A** = a real conflict in the design or its behaviour, to fix or decide; **B** = text that
is out of date, with no effect on the design.

### A1. The case depth, and no common datum (the largest open item)

No document fixes where each module sits in depth, and each module measures from its own front
face. The depths the modules now need:

| Module | Extent in depth (own frame) | Depth |
|---|---|---|
| M1 | +6 to −103 | 112 mm (m1-design.md:272) |
| E1 | +29 to −126 | 155 mm (e1-design.md:595) |
| M2 | +24 to −166 | 190 mm (m2-design.md:45) |
| M5 | +49 to −166.5 | 215.5 mm (m5-design.md §15.3) |
| M7 | −15 to −250 behind M2's dial face | 235 mm (m7-design.md:356) |
| E2 | −66 to +235 | 301 mm (e2-design.md:792) |

- The envelope still plans for **"≥ 200 mm interior depth"** (envelope.md:53), and D6 for about
  0.25 m. E2 and M7 already exceed both.
- The original's facade is stepped, so the stages need not share one front plane. But the planes are
  not defined, so no one can say today whether the modules fit a case of a given depth.
- **Heights** come from the envelope's estimates (±(3 % + 15 mm)). Three stacks are closer than
  that uncertainty:
  - M7's figures top out at ≈ 450 mm; E1's lowest part is at ≈ 457 mm (7 mm). M7's document lists
    its neighbour as "M1, E1: none" and checks only M1's 479 mm (m7-design.md:84; e1-design.md:522).
  - M2's lowest part is ≈ 18 mm above the floor (m2-design.md:613).
  - M5's Moon-globe cassette (a 169-tooth wheel, Ø171), if centred on the globe at ≈ 1074 mm, would
    reach ≈ 1160 mm; E2's underside is at ≈ 1210 mm.
- **Motor access (D16, "from behind").** Several motors do not come out backwards: E2's state
  stepper withdraws **to the right** (e2-design.md:539), its walk motor drops out below, its strike
  motors slide along X; E1's motor lifts out upwards; M6's sits in the pedestal under the globe. All
  were tested for removal, but the case must leave those paths free, and D16 should record them.

**Proposed:** a master layout model (`cad/case/layout.py`): every module's envelope and motor
withdrawal path placed in one case frame, with a test that fails on any overlap. It needs one
decision from Paul: the case's interior depth (§4.2).

### A2. Mean time: Bordeaux was decided, Strasbourg is still built in

- Decision (PR #20, 8 Nov): the whole clock runs on **Bordeaux mean time, UT − 137 s**
  (decisions.md:866–889).
- Still Strasbourg (UT + 1860 s): `spec/clock.yaml:440`, the firmware's time law
  (firmware-design.md:391), the simulator's report, M1's document and model (m1-design.md:34),
  M7 §7 (m7-design.md:177).
- Effect if built as coded: the gilt hands, the main dial, the calendar's midnight and the carousel
  would all be 33.3 min from the decision.
- The firmware document's "E6 at 23:29 CET" (firmware-design.md:511) is wrong under either meridian.
  Bordeaux mean midnight is 01:02 CET.

### A3. E1 is one motor; the firmware and the spec still have two

- E1 (decided 8 Nov): **one** gearmotor with a count wheel; inputs are the **bell lock** and the
  **count wheel's home** (e1-design.md:441–447).
- Firmware and spec: separate bell and hourglass motors, and an `E1.hourglass_lock` input
  (`firmware/core/show_chain.h:22`; `spec/clock.yaml:475–476, 495–496`).
- Consequences in the counts: 7 gearmotors in v1 and 8 in v2 (not 8 and 9); **4 × DRV8833**, not 5;
  the BOM says both (bom.md:72, 211, 225).
- E1's timings (stroke 0.30 s, cue to stroke 0.025 s, glass 3.0 s) exist but the spec still has
  `nominal_s: null`, which gives 60 s timeouts.

### A4. Quiet hours and E1's count wheel

- E1's count wheel stays in step only if quiet hours skip whole cycles. E1 writes the rule as "the
  22:00 show runs, 07:00 is silent" (e1-design.md:448–451).
- The firmware does the opposite: 22:00 is silent, 07:00 strikes
  (`firmware/core/schedule.cpp:23–27`).
- **Checked by hand [D]:** both conventions keep the count. A window from one :00 to another skips
  4 + 10(k − 1) + 6 = 10k strokes, a whole number of cycles. So the default F6 window works as
  coded, and it is what "quiet from 22:00" naturally means. The rule to write down is: **the window
  starts and ends at the same quarter of the hour.** A window set from Home Assistant that breaks it
  (say 22:30–06:45) would cause up to nine make-up strokes each morning.
- **A real conflict remains:** with E2 silent, the firmware still turns the hourglass alone on the
  hour (`show_chain.cpp:102–113`). E1 can no longer do that: "run to home" from mid-cycle would ring
  the missing strokes at night. E1's document says the glass does not turn in quiet hours.

### A5. E1's make-up strokes are not in the firmware

E1 needs the controller to count bell-lock closings since home and to run the count wheel on at
E2's resync (e1-design.md:445–463). The firmware has no such count, and the FRAM record has no
field for it (`firmware/core/persist.h:135`).

### A6. E2's resync: "one program turn" is wrong (this session's error)

- On PR #21 this session told the firmware session that one silent walk restores the right age,
  whatever age waits. The firmware document now says so (firmware-design.md:541–545).
- E2's own design says otherwise: each program turn moves the ring exactly one age, and a show takes
  **(due − waiting) mod 4 + 1** turns (e2-design.md:357–361; `layout.simulate_walk`).
- Correct rule: to leave the due age waiting, run **(due − waiting) mod 4** silent turns (0 to 3).
  That needs the ring's position, which the firmware keeps in FRAM.
- If FRAM is lost, the bell-station Hall still finds it: run turns until an age is caught at the
  bell (that is the due age), then three more. At 22.5 s per turn that is up to about 2.6 min, so
  the resync must start earlier than "a minute before the quarter".
- The resync is not coded yet, so only the documents and one constant change.

### A7. The hour's timeline is 2 s later than E1 and the firmware assume

- E2's strike shaft drops the figure at 1 s of each 3 s turn and closes its lock at the end of the
  turn (e2-design.md:726–734). So after four pairs the quarter train locks at **12 s**, not 10 s.
- E1 and the firmware both start the hourglass and the walk on "at the lock, ≈ 10 s"
  (e1-design.md:109; firmware-design.md:498–499). As built, the old man would stand 3.8 s after his
  last stroke before walking, and Death would start at ≈ 25.8 s, not 23.8 s.
- Paul's observation is that he walks on after the fourth stroke and Death follows at once.
- **Proposed:** the controller starts the walk on and the glass from the last cue (cue + 1 s), not
  from the lock; the strike shaft finishes its turn meanwhile. To confirm in E2 part 2c, since the
  age's arm must be clear of the bell by then.

### A8. Event-motor speed: F2 allows no trimming, two modules assume it

- F2: event motors are only switched on and braked; only E2's walk has a real PWM pin
  (firmware-design.md:889–896).
- E2's strike trains need 20 rpm at the shaft for the 3 s cadence, which is sourced. The BOM
  suggests a "380:1 at reduced voltage" (bom.md:194), but the 6 V rail has no reduced voltage.
- E1 says "PWM trims it" (e1-design.md:167, 351).
- **Options:** (a) set each speed with the printed gear pair once the motor's speed is measured
  (the 12/24 pair is free to change); (b) give the three timed motors real PWM pins. (a) costs
  nothing and is recommended; it makes the motor speed test part of the bench work.

### A9. The simulator contradicts M2 on the year 2100

- M2's calendar has Schwilgué's wheel C and satellite and is right through 2100, 2200, 2300 and
  2400 (m2-design.md:43; D5).
- The simulator models v1 as counting 2100 as a leap year and reports "365 wrong days, expected"
  (sim/report.md:14).
- The simulator's calendar model uses the plain 4-year rule and says 2100 "needs the computus"
  (`sim/calendar_ring.py:8, 17–19`), as `architecture.md:111` and D5's table still do. D5's own
  recommendation moved the rule into v1, and M2 built it, so the simulator and those two lines are
  out of date.

### A10. Smaller mismatches

| # | Finding | Ref |
|---|---|---|
| a | **A test fails on main:** `spec_gen.h` is stale (its hash is `910ad239…`, the spec's is `5f4f54c2…`) since PR #24 edited the spec | firmware/spec_gen/spec_gen.h |
| b | M5's Moon-globe witness Hall was decided, but is missing from the spec, the architecture and the firmware (M5 has 3 inputs, not 2; connector 9 pins, not 8) | m5-design.md:259 |
| c | The test rig does not measure what M1 waits for: no `HALL_RANGE` test, a different clutch (10–20 N·mm against M1's 3.0–13.5), and no D16 slip-fit coupling | test-rig.md:84–95; m1-design.md:330, 456 |
| d | M2's model reports arbor W's direction inverted (`sense["W"] = -sense["I"]`); M7 found it | m2 mechanism.py:486 |
| e | M5 (PR #28): the motor reduction is module 1.25 in the code and 1.0 in the document; Ø5 arbors where D4 says Ø8 for reductions; clamp clutches where architecture §7 says wave washers | m5 mechanism.py:43 |
| f | M7's setting spline is module 0.7, below the 0.8 default, and the document does not say so | m7 mechanism.py:44 |
| g | Steppers: six in v1 (M1, M1b, E2 state, M2, M5, M6) and M3 later. The BOM's "6-socket" carrier leaves no place for M3; the firmware plans 8 sockets. E2's state stepper is missing from the spec's `motor.reduction` and from the torque budget | bom.md:67; clock.yaml:173 |
| h | Connectors: the BOM says 4–22 pins; E2 needs 24 | bom.md:219 |
| i | E2 walk on: the spec has 13.83 s; E2 says the controller trims it to 10 s | e2-design.md:586 |
| j | The firmware's counting-train timeouts are per stroke, but its state machine times the whole run (Death's twelve take ≈ 36 s) | firmware/core/event_motor.cpp:44 |
| k | E1's quoted genie-to-age gap (0.7–0.9 s) is now ≈ 0.93 s [D]; harmless, Paul accepted the range | e1-design.md:334 |
| l | The bells: E2 still says "Ø21, to source" and does not record the sample set or the rule that its bells sound higher than E1's | e2-design.md:414 |
| m | E1 is time-matching state in an event train (its count), which principle P2 reserves for the state train. Paul accepted it knowingly; noted for the record | e1-design.md:405 |

### B. Out-of-date text (no effect on the design)

- **`README.md`:** the status table stops at PR #21; E2 2b and M7 read "for review"; "the Apostles"
  (D15 changed the procession).
- **`architecture.md`:** PlatformIO (F7: Arduino IDE); 2 × MCP23017 and ≈ 27 inputs (3 and 31); one
  5 V rail (F5); releases on M1 (they are on M1b); M1b "optional"; M7 "7:1 in M7" (it is 1:1) and
  "about 240 mm" (109 mm); "E1 × 1–2"; automata "on mean time"; M6 "epicyclic".
- **`mechanism-inventory.md`, `gear-trains.md`:** several "TBD" and "in review" lines since settled.
- **Module documents:** M2 and the test rig still say "Status: Proposed"; E2 says "part 1 for
  review"; M7 "for review"; M1 §4 still describes a direct drive; E1 §1 and §4 still say E1 holds
  no state; M7 §4.2 puts the deck above the ring (it is behind it).
- **`bom.md`:** superseded totals left beside the new ones (MCP23017, DRV8833, connectors, RTC); the
  aluminium extrusion row; the speaker row; "nothing needs buying yet".
- **`firmware-design.md`:** "E1 and E2 2b not designed yet"; five quiet-hours classes (the code has
  three); the simulator "checks the spec hash" (it does not).

---

## 4. Open items

### 4.1 Waiting on Paul now

| # | Item | Recommendation |
|---|---|---|
| 1 | **PR #27** (E1 bells, docs) | merged, 9 Dec |
| 2 | **PR #28, Moon train** 48/23 × 31/17 × 39/12: same ratio, three meshes, no idler | merged as proposed, 9 Dec |
| 3 | **PR #28, drum Ø100** instead of Ø95 (inside the photo's ±10 %) | merged as proposed, 9 Dec |
| 4 | **PR #28, drum depth 26 mm** (20 mm only if the rig shows a much lighter Moon load) | merged as proposed, 9 Dec |
| 5 | **Order BOM Batch 1** (test rig, coupons, bell samples) and the controller rows | after §6 step 2 corrects the rig |

### 4.2 Decisions this review raises

| # | Decision | Options |
|---|---|---|
| 1 | **Case interior depth** (A1) | E2 as designed needs ≈ 301 mm and M7 ≈ 250 mm, plus glazing: about 320 mm in all [E]. Less means shrinking E2's ring or M7's carousel. To be proposed with numbers from the master layout |
| 2 | **Start of the walk on and the glass** (A7) | from the last cue (recommended), or from the lock, 2 s later |
| 3 | **How event-motor speeds are set** (A8) | by the gear pair (recommended), or PWM pins |
| 4 | **Quiet-hours rule** (A4) | keep 22:00 silent and 07:00 struck; windows snap to the hour (recommended) |
| 5 | **Decision numbers** D17–D19 and the index (§2) | as proposed |

### 4.3 Design work remaining (cloud)

- **E2:** part 2c (arms, push pins, Death's forearm); part 3 (figures).
- **E1:** part 2 (figures with wings, plinths, bell mount sized from the chosen bell).
- **M5:** part 2 (Moon globe, belt and cassette, dial, zodiac band, sensors, fixings).
- **M6:** detail design.
- **M7:** the seven figures (four deities have no photograph yet).
- **E3 and E4:** concept gates, then detail. Nothing exists yet.
- **The case:** depth, stage planes, joinery, cut lists; the internal frame that carries the works.
- **Firmware:** the board layer and sketch (step 1b); then the carrier PCB (F1).
- **M3** (v1.5) and **M4/E5** (v2): later.

### 4.4 Needs hardware (local phase)

- Print the coupons and the test rig; set `FITS`, the minimum module and the backlash.
- Measure the Hall range, clutch torques, gearmotor speeds, the E6 loads, the weighted pawls and
  hooks (E2), the trip shaft (E2), the sceptre spring (E1).
- Choose the bells by ear. Bench prototype of the controller.

### 4.5 Still unknown, from sources

- The case's depth in the original; how the original moves the ages, the genies and the planets.
- Ungerer 1922 and Bach, Rieb & Wilhelm 1992 are still to obtain.
- Side photographs wanted: the Moon globe's axis (M5), the celestial globe's pole (M6).

---

## 5. What is sound

- **The project rules hold everywhere.** Every stepper outputs a plain clockwork rate (1 rev/h or
  1 rev/day through 24:1); every astronomical ratio is in gears; every show is an event with its
  own motor; all steppers run forward only.
- **The ratios agree** between `spec/clock.yaml`, `gear-trains.md`, the CAD and the simulator. The
  100-year run puts every train inside its budget.
- **Module interfaces that were checked and agree:** M2 → M7 (arbor W, position, rate, direction);
  M3 → M2 (two shafts, provisioned); M1b → shows (windows match the firmware); E2's nine inputs and
  its 8.7 s lead; E2 → E1 cue; the E2 counting trains' stop rule.
- **D4's seven-tube limit** is met by M5 (seven tubes) and M2 (six).

---

## 6. Proposed order of work

1. **Done on 9 December:** PRs #27 and #28 are merged.
2. **One "consistency" PR** (no new design): renumber D17–D19 and index the decisions; bring the
   spec, the firmware, the simulator and the documents to Bordeaux mean time and to E1's one motor;
   correct the resync rule, the hour's timeline and the quiet-hours rule as decided in §4.2; fix
   the failing test, the 2100 model and the BOM's totals; refresh `architecture.md` and `README.md`;
   add the missing tests to the test rig.
3. **The master layout and the case depth** (A1), as its own gate: it decides whether E2 and M7 keep
   their faithful sizes.
4. Then back to one module at a time. Suggested order: E2 part 2c, M5 part 2, E1 part 2 with E2's
   figures, M6, E3 and E4.
