# M5 planetary dial and Moon-phase globe: concept gate and detail design

Phase 2, module M5: the Copernican planetary dial above the lion gallery (I14) and the Moon-phase
globe in the lunette above it (I15). One stepper turns M5's daily arbor at 1 rev per mean day
(`docs/gear-trains.md` §7). Every ratio after it is gearing, from the trains accepted in Phase 1.

**Status: detail design, part 1 (the planetarium) for review (§15).** The concept was accepted
(Paul, PR #20, 7–8 Nov 2026; decisions in §11 and §14.4). Part 2 will add the Moon-phase globe.
Tags as in `docs/reference-notes.md`.

<p align="center"><img src="img/m5/m5_concept.png" width="980" alt="Schematic: the planetary dial and Moon globe in elevation; side section of the coaxial planet stack with the reverted pairs; the Moon gearing on the Earth arm, with the idler"></p>

*Schematic only, not to final dimensions. Heights are from `docs/envelope.md` §2 [E].*

## 1. What M5 shows

**I14, the planetary dial** [S: DA p. 51–53; ELS i2; mechanism-inventory I14].
- A Copernican "planétaire" on a large azure dial, on the storey above the lion gallery.
- The gilded Sun disc in the centre "n'est soutenu par aucun support" (has no visible support).
  Twelve rays lead from it to the twelve signs of the zodiac painted round the edge.
- "Sept petites sphères dorées" (seven small gilded spheres): Mercury, Venus, the Earth, the Moon,
  Mars, Jupiter and Saturn, sized to the planets' apparent dimensions.
- Each planet goes round the Sun in its own period; the Moon goes round the Earth "dans l'espace
  du mois lunaire".
- "Autour d'un cercle de 2m,20 de diamètre sont peints les douze signes du Zodiaque" [S: ELS i2].
- **In the replica the rates are NASA/JPL's mean motions**, tropical (Paul, PR #3;
  `docs/gear-trains.md` §4F). The arrangement is Schwilgué's: every planet is driven from the
  Earth's tube by a reverted pair, so every arm is coaxial with the Sun.

**I15, the Moon-phase globe** [S: DA p. 53–55; ELS i3; mechanism-inventory I15].
- "Un globe spécialement destiné à rendre visibles les phases de la lune. En tournant sur son
  axe, ce globe, qui est incliné, s'éclaire et s'obscurcit."
- "Un globe de 40 centimètres de diamètre, mi-partie doré, mi-partie noir", axis tilted about 40°
  [S: ELS i3]. That is **Ø 50 mm** at 1:8.
- It turns once per synodic month.

## 2. What is known, and what is not

| Item | Value | Tag |
|---|---|---|
| Dial centre | ≈ 810 mm above the floor | [E: envelope §2, plate ±(3 % + 15 mm)] |
| Zodiac circle | Ø 2.20 m, so **Ø 275 mm** at 1:8 | [S: ELS i2] |
| Zodiac band, outer | ≈ 2.75 m, so ≈ 343 mm: larger than the bed, **printed in segments** | [E: envelope §3] |
| Moon globe | Ø 0.40 m, so **Ø 50 mm**; half gilt, half black; axis "incliné", about 40° | [S: ELS i3; DA p. 53–55] |
| Moon globe centre | ≈ 1074 mm, **≈ 264 mm above the dial centre** | [E: envelope §2]; [D: 1074 − 810] |
| Trains | `M5.earth` 15/99 × 13/97 × 12/89; Mercury 135/67 × 136/66; Venus 70/63 × 79/54; Mars 35/48 × 35/48; Jupiter 15/56 × 17/54; Saturn 17/75 × 12/80; `M5.moon_arm` 78/23 × 62/17; `M5.moon_globe` 19/83 × 25/169 | [S: `spec/clock.yaml`, accepted PR #3] |
| Ratio errors | Earth −0.012, Mercury −0.096, Venus +0.54, Mars −0.67, Jupiter −0.52, Saturn +0.51, Moon arm +0.58, Moon globe +0.94 °/century: all inside the 1°/century target | [D: `docs/gear-trains.md` §8] |
| Strength | Earth train 8 mm faces, safety factor 6; Moon arm 8 mm faces; every other train ≥ 27 (at module 1.0) | [D: `docs/gear-trains.md` §5, §8] |
| Orbit radii on the dial | **TBD.** Not to scale on the original (Saturn would be 9.5 times the Earth's) | photo (§10) |
| Sphere sizes | **TBD**: "proportionnées" to the apparent sizes | photo (§10) |
| Sun disc size | **TBD.** IMG_0766 shows a darker central circle with the rays starting at its edge, very roughly **Ø 0.6 m (≈ 76 mm at 1:8)** | [E, weak: chord 190 px and sagitta 75 px on the gallery crop, scaled by the M1 bezel (315 px ≈ 0.98 m); upward view not corrected; ±25 %]. Whether that circle is the Sun disc is not clear from the crop |
| Zodiac direction | the signs appear to run **counter-clockwise** (Balance, Scorpion, Sagittaire down the left side) | [E: gallery crop, `docs/img/m1/original_gallery.jpg`]; confirm on a full photograph |
| How the original's arms, tubes and Moon are built | not described beyond the gear table | [S: LEF gear table only]; Ungerer 1922, Bach/Rieb 1992 |
| Moon-globe axis | "incliné", "about 40°": **from what, and in which plane, is TBD** | photo (§10) |

## 3. A correction found at this gate: the planetarium Moon turns backwards

The accepted `M5.moon_arm` train has the right **ratio** but, as written, the wrong **sense**.

- It is an epicyclic: a fixed 78-tooth wheel on the dial's axis, a compound 23/62 on the Earth
  arm, and a 17-tooth pinion on the Moon arm, whose pivot is at the Earth.
- Look at it from the Earth arm. The fixed wheel turns backwards at −θ while the arm turns +θ.
  Each external mesh reverses:
  - the 23 turns at +θ × 78/23;
  - the 17 turns at −θ × (78/23) × (62/17) = **−12.37 θ** [D].
- So the Moon arm turns **backwards** relative to the Earth arm, and backwards in space too
  (−11.37 θ). The Moon must turn forwards: relative to the Earth arm it gains the synodic rate,
  **+12.37 θ** [D: 365.24219 / 29.53059], and +13.37 θ in space.
- **Fix: an idler** between the 62 and the 17, on the Earth arm. An idler changes the sense and
  not the ratio, so the ratio, the error (+0.58°/century) and every tooth count stay as accepted.
- **Why the check missed it.** `tools/ratios` compares ratios as magnitudes and does not model
  idlers (`tools/ratios/core.py`, header). Its load model already assumes the Moon runs forwards
  (`(1 + ratio)` in `tools/ratios/spec.py`), so that model is right once the idler is in.
- **What changes in the shared files** (in the detail PR, as a small append-only note): the
  `M5.moon_arm` note in `spec/clock.yaml` gains "plus an idler between 62 and 17: three external
  meshes, so the Moon arm turns forwards". The detail design adds a sense test for every M5
  output.
- The planets do not have this problem: each reverted pair is two external meshes, so every
  planet turns with the Earth's tube. The Moon globe's sense is a separate check (4.6).

## 4. Proposed concept

**4.1 Where M5 sits.**
- The dial's centre is at ≈ 810 mm (§2). M1's top is at ≈ 623 mm [D: 567 + 56], so the
  planetary works can reach down to about 640 mm.
- With module 0.8 for the planet trains (§6), the largest reach from the axis is 136 mm
  (§4.3), so the plates fit inside a Ø ≈ 290 mm outline: from ≈ 665 to ≈ 955 mm. That clears M1
  below and leaves the lunette (≈ 1000–1150 mm) for the Moon globe [D: on [E] heights].
- M5's own NEMA 17 plugs in from behind on the D16 adapter (`cad/lib/motor_mount.py`), through a
  printed 24:1 reduction (12/48 × 12/72, as M2) to the daily arbor (architecture §3).

**4.2 The coaxial stack (front to back).**
- A **fixed Ø3 arbor** on the axis carries the Sun disc at the front, and the Moon's fixed
  78-tooth wheel just behind it (4.4).
- **Six brass tubes** turn on it, 0.45 mm wall, 1 mm steps (D4): within D4's limit of seven tubes
  on a Ø3 arbor.

| Tube | OD | Carries at the front | Carries at the back |
|---|---|---|---|
| Earth | 4 | the Earth arm, frontmost, with the Moon gearing (4.4) | the year train's 89, and the five drivers 135, 70, 35, 15, 17 |
| Mercury | 5 | Mercury's arm | its output 66 |
| Venus | 6 | Venus's arm | its output 54 |
| Mars | 7 | Mars's arm | its output 48 |
| Jupiter | 8 | Jupiter's arm | its output 54 |
| Saturn | 9 | Saturn's arm, nearest the dial | its output 80 |

- **Why the Earth innermost.** The innermost tube stands out furthest at both ends. At the back
  it must carry six wheels. At the front its arm must sit right behind the Moon's fixed wheel,
  which the fixed arbor can only carry in front of every tube.
- **The others in orbit order**, the inner planets in front. An arm sweeps every radius inside its
  own planet. With the inner planets' arms in front, each sphere can stand in front of its own arm
  without ever meeting a larger orbit's arm. Only Mercury's and Venus's spheres pass behind the
  Earth arm, so they must fit in the gap behind it. The detail design checks every pair.
- **Torque on the Earth tube** [D]. It carries the planetarium's 139 N·mm. A Ø4 × 0.45 tube has
  J = π/32 × (4⁴ − 3.1⁴) = 16.1 mm⁴, so the shear stress is 139 × 2 / 16.1 = 17 MPa, well under
  brass's yield in shear [E: ≈ 100 MPa for CuZn alloys; the detail design cites the supplier's
  grade]. The gear-to-tube joints carry it; the detail design sizes them (clamped hubs, D4).

**4.3 The planet trains (reverted pairs).**
- Each planet has its own intermediate arbor. The first mesh takes off the Earth tube, the second
  comes back to the planet's tube. Arbor radii [D: m (z1 + z2) / 2]:

| Planet | Teeth | Arbor radius, m 1.0 | m 0.8 | Reach of its largest wheel, m 1.0 | m 0.8 |
|---|---|---|---|---|---|
| Mercury | 135/67 × 136/66 | 101 | 80.8 | **170** | **136** |
| Venus | 70/63 × 79/54 | 66.5 | 53.2 | 107 | 85.6 |
| Mars | 35/48 × 35/48 | 41.5 | 33.2 | 66.5 | 53.2 |
| Jupiter | 15/56 × 17/54 | 35.5 | 28.4 | 64.5 | 51.6 |
| Saturn | 17/75 × 12/80 | 46 | 36.8 | 84.5 | 67.6 |

- The five arbors stand at different angles round the axis, each clear of the others' wheels.
- Eleven wheels are centred on the axis (six on the Earth tube, one on each planet tube), so they
  need eleven levels. At 4 mm faces with 1.5 mm gaps, and the 89 at 8 mm, the stack behind the
  front plate is about 65 mm [E: 10 × 5.5 + 9.5, ±20 %].

**4.4 The Moon round the Earth (recommended: A, §5).**
- The accepted epicyclic, plus the idler of §3, on the Earth arm, at module 0.8:
  - the fixed 78 (Ø 64 over the tips [D: 0.8 × 80]) on the fixed arbor, behind the Sun disc;
  - the compound 23/62 on the arm, 40.4 mm out [D: 0.4 × (78 + 23)];
  - an idler (about 20 teeth), then the 17-tooth pinion at the Earth, which carries the Moon arm.
- The idler also frees the geometry: the Earth can stand anywhere from about 50 to 88 mm from the
  axis [D: 40.4 + 0.4 × (62 + 20) + 0.4 × (20 + 17) = 88 when in line], so the Earth's orbit
  radius can be chosen for the look, not the gears.
- The gears ride on the arm in front of the dial. A two-plate arm, gilt or painted, encloses them,
  so the arm reads as one bar. The fixed wheel hides behind the Sun disc if the disc is at least
  Ø 66 mm (§2 suggests ≈ 76 mm).
- **Strength at module 0.8** [D]. Capacity scales with m², so 0.64 × 82 = 52 N·mm for the Moon
  arm (8 mm faces). Its clutch window becomes 9 … 26 N·mm, still open. `check` re-runs in the
  detail design.

**4.5 The planets on the dial.**
- Each arm carries its gilt sphere on its own clutched hub (setting, architecture §7).
- The Moon arm has its own clutch at the Earth.
- **Orbit radii and sphere sizes: from a photograph (§9).** Until then they are parameters.
  A placeholder that fits the gearing: Mercury 40, Venus 55, Earth 75, Mars 92, Jupiter 110,
  Saturn 128 mm [E: evenly spaced inside the 137.5 mm zodiac circle, with Mercury outside the
  Sun disc and the Moon's 10 mm arm clear of Venus and Mars].
- **Dial.** A Ø 275 mm azure disc with the twelve rays, printed in one piece (it fits the bed,
  envelope §3). The zodiac band is printed in four 90° segments, as M2's calendar ring is
  (`docs/m2-design.md` §6). Lettering by the M2 method (two-colour inlay, `cad/lib/lettering.py`).
  The signs and their direction follow a photograph (§2).
- **Depth in front of the dial** [E]: six arm planes, about 4 mm apart, plus the Earth arm's
  gear box and the spheres: about 30–40 mm from the dial face to the Sun disc.

**4.6 The Moon globe (recommended: B, §7).**
- A belt carries the **daily** rate from M5's daily arbor up 264 mm to a small cassette behind the
  lunette: a GT2 timing belt, 1:1, all shafts parallel to the dial's axis.
- The cassette holds the accepted train 19/83 × 25/169 (the 169 is 171 mm at module 1.0, as
  accepted in Phase 1 decision 3). Its output turns once per synodic month.
- The output turns the globe's axis through a friction coupling (setting, architecture §7).
  The tilt of the axis is open (§8). If it lies in the wall's plane, one bevel pair at the tilt
  angle turns the motion onto it. If the globe's axis can be the cassette's last arbor, no bevel
  is needed.
- **The globe** is printed in two colours, gilt and black, as one sphere or two hemispheres
  (Ø 50 mm, well inside the bed).
- **Sense.** Seen from the room, the gilt half must grow from the right after New Moon, as the
  waxing Moon does in the northern hemisphere. The belt keeps the sense, the train's two external
  meshes keep it, and the bevel (if any) sets it. The detail design tests it.
- **Witness (new).** A magnet on the globe's wheel passes a Hall once per synodic month, at New
  Moon. Architecture §6 lists only M5's input index and the Earth-arm witness. The belt makes the
  globe a separate train that could slip on its own, so it needs its own witness (§11, item 6).

**4.7 Sensing and setting** (architecture §6–§7).
- Index: a Hall on the daily arbor (as listed).
- Witness: the Earth arm at a reference longitude (as listed), and the Moon globe (4.6).
- Setting: every arm and the Moon arm on friction-clutched hubs, turned forwards by hand to the
  setting sheet; the globe on its friction coupling. The simulator's setting sheet gives each
  angle.

## 5. Decision 1: how the Moon goes round the Earth

| Option | How | For | Against |
|---|---|---|---|
| **A. The accepted epicyclic, plus an idler** (4.4) | Fixed 78 behind the Sun; 23/62, an idler and the 17 on the Earth arm, in front of the dial, enclosed in a two-plate arm | Keeps the accepted train and its error (+0.58°/century); one extra idler. The Earth's radius is free (50–88 mm). | Gears in front of the dial. They need a covered arm and a Sun disc of at least Ø 66 mm. The arm is the thickest of the six (≈ 12 mm). |
| B. A sidereal-month tube and a 1:1 belt along the arm | A seventh coaxial tube turns at the Moon's sidereal rate, made by a new train behind the dial. A tiny 1:1 belt (or gear, idler, gear) along the Earth arm keeps the Moon arm parallel to that tube | A slim arm and no wheel at the centre; the Sun disc can be any size | A new train to engineer and accept (Phase 1 work again). A seventh tube, D4's maximum. A belt or three gears along the arm still. |
| C. Schwilgué's differential (k/K 83/122, l/L 14/196, J/j 312/24 [S: LEF]) | As the original | Faithful | His 312-tooth wheel is 251 mm even at module 0.8, and how the original arranged it is not known. Not recommended. |

**Recommendation: A**, with the idler. It keeps an accepted train and adds one part.

## 6. Decision 2: module for the planet trains

| Option | For | Against |
|---|---|---|
| **Module 0.8 for the planet trains and the Moon gearing; 1.0 for the year train and the 24:1 reduction** | The reach is 136 mm, so the plates fit the bed in one piece (≈ Ø 290). D4 already says to use 0.8 for the planetary coaxials. Every planet train keeps a safety factor ≥ 17 [D: 0.64 × 27]. | Needs the 0.2 mm nozzle for those gears (approved for M2's ring). |
| Module 1.0 throughout | Stronger teeth; the 0.4 mm nozzle | Mercury's 136 reaches 170 mm from the axis, so the plates are ≈ 350 mm wide: larger than the bed, made in two pieces and joined. The works grow wider than the zodiac circle (275 mm). |

**Recommendation: 0.8 for the planet and Moon trains, 1.0 for the year train** (the Earth train
stays at 1.0 and 8 mm faces, so its safety factor of 6 is kept). The module stays a parameter,
as CLAUDE.md requires.

## 7. Decision 3: how the Moon globe is driven

| Option | How | For | Against |
|---|---|---|---|
| A. Train in M5's main box, monthly shaft up | 19/83 × 25/169 behind the planetary dial; a 1:1 link carries the monthly output up 264 mm | The globe end is only a bearing | The 171 mm wheel competes for space behind the planetary dial. Any play in the link is play at the globe directly. |
| **B. Daily belt up, train at the globe** (4.6) | A 1:1 GT2 belt carries the daily rate up; the train sits in a small cassette behind the lunette | The 171 mm wheel goes where there is room. The globe train divides any play in the belt by 29.5. The cassette comes out on its own. | A belt and a tensioner. A second witness. |
| C. Its own stepper | The globe gets a small module with its own motor at 1 rev/day | No link at all | A seventh stepper and driver channel for a 50 mm globe. |

**Recommendation: B.** One stepper for the module, as rule 3 allows, and a link whose play does
not show.

## 8. Decision 4: the Moon globe's axis

The sources say only that the axis is "incliné", "about 40°" [S: DA; ELS i3].
- If the boundary between the gilt and black halves contains the axis, any axis direction shows
  the phases: the terminator then looks like the Moon's, a half-ellipse.
- So the tilt is a matter of appearance, and of following the original.

**Proposed:** follow a photograph (§10). Until then, the model uses an axis in the wall's plane,
40° from the vertical, as a parameter. **TBD** which way it leans.

## 9. Decision 5: what the dial looks like

To size from a photograph (§10), all parameters until then:
- the six orbit radii and the Moon's arm (placeholder in 4.5);
- the seven sphere sizes;
- the Sun disc (≥ Ø 66 mm if option A in §5);
- the zodiac band's segments, signs and direction;
- the colours: DA's azure, as on M2's dial (Paul kept DA's 1844 scheme on M2, 4 Nov 2026).

## 10. What Paul could provide

- **A frontal photograph of the planetary dial**, and one of the Moon globe in its lunette, if he
  has them. With the M1 bezel (0.98 m) or the zodiac circle (2.20 m [S]) as the scale, they give
  the orbit radii, the sphere and Sun sizes, the arm shapes, the zodiac's direction, and the
  globe's tilt.

## 11. Decisions (accepted as recommended, Paul, PR #20, 7 Nov 2026)

1. **The planetarium Moon's sense** (§3): accept the idler fix. Ratio and tooth counts are
   unchanged; the `spec/clock.yaml` note gains one line in the detail PR.
2. **The Moon round the Earth: A**, the accepted epicyclic plus the idler, on a covered Earth
   arm, with the fixed wheel behind the Sun disc (§5). **Revised after the photographs: A′, the central
   disc as the Earth's drum (§14.4), approved by Paul on 8 Nov 2026.**
3. **Module 0.8** for the planet and Moon trains, **1.0** for the year train and the motor
   reduction (§6). *(The detail design builds the motor reduction at module 1.25, as M2's: §15.1
   item 7.)*
4. **The Moon globe: B**, a daily belt up to a small cassette behind the lunette (§7).
5. **The globe's axis** (§8) and **the dial's look** (§9): from photographs; parameters until
   then.
6. **A new witness** on the Moon globe, added to architecture §6 in the detail PR (4.6).

## 12. After the gate: the detail design

- **CAD:** `cad/modules/m5_planets/`: the plates and pillars, the motor adapter and 24:1, the
  year train, the coaxial stack and its five intermediate arbors, the arms and spheres, the Earth
  arm's Moon gearing, the dial and zodiac segments, the belt and the Moon-globe cassette.
- **Checks:** the ratio error of every train (from `tools/ratios`); **the sense of every output**,
  including the Moon arm and the globe's waxing side; every mesh engaged; no interference between
  the five intermediate arbors' wheels; the arm planes and spheres over a full Saturn period;
  strength at module 0.8 (`check`); endshake; motor access (D16); bed fit and print poses.
- **Files:** print files, SketchUp files with an exploded view, BOM rows.

## 13. BOM impact (to be added as rows in the detail PR)

| Item | Qty [E] | Note |
|---|---|---|
| NEMA 17, TMC2209, D16 mount set | 1 | already counted in Batch 2 (M5 is listed) |
| Ø3 ground rod | ≈ 0.15 m | the fixed centre arbor |
| Brass tube, 0.45 mm wall, OD 4, 5, 6, 7, 8, 9 | one ≈ 100 mm length of each | the coaxial stack; a second set of Batch 1's lengths, or longer lengths |
| Ø5 ground rod | ≈ 0.6 m | daily arbor, year train, five intermediate arbors, the globe cassette |
| Bearings MR85ZZ / MR63ZZ | ≈ 16 / ≈ 4 | the arbors; the Moon gearing on the Earth arm |
| GT2 timing belt, closed loop, 6 mm, and two printed 20-tooth pulleys | 1 | length from the CAD (≈ 600 mm) [E] |
| Wave washers | 8 | the six arms, the Moon arm and the globe coupling |
| Hall switches + magnets | 3 + 3 | index, Earth witness, Moon-globe witness; within Batch 2's 20 + 30 |
| Connector | 1 | already counted |
| Screws, heat-set inserts | small | from the Batch 1 assortments |

The 0.2 mm nozzle is already on the list for M2.

## 14. Measured from Paul's photograph (8 Nov 2026), and one change to propose

<p align="center"><img src="img/m5/original_planetary.jpg" width="600" alt="The planetary dial on 30 Oct 2026 at 10:08 CET: gilt zodiac band with French sign names, dark field, raised central disc, small gilt Sun, seven small spheres on thin arms"> <img src="img/m5/original_moon_globe.jpg" width="300" alt="The Moon globe in its lunette on 30 Oct 2026: gilt with a dark crescent on the right, on a starry blue ground"></p>

*IMG_0766 (Paul, 30 Oct 2026, 10:08 CET = 09:08 UT), crops: the planetary dial and the Moon
globe.*

**14.1 Which sphere is which.** I computed the planets' heliocentric mean longitudes for the
moment of the photograph from JPL's elements (Table 1, plus the precession to the date) and
measured each sphere's angle on the dial [D: angles from the Sun's centre, 0° at the right,
counter-clockwise, the vertical stretched by 1/0.86 to undo the upward view (the zodiac circle
measures 1080 px across and ≈ 930 px high)]:

| Sphere | Angle on the dial | Mean longitude, 30 Oct 2026 09:08 UT [D] | Difference |
|---|---|---|---|
| Mercury | ≈ 39° | 33.0° | +6° |
| Venus | ≈ 44° | 41.4° | +3° |
| Earth (with the Moon beside it) | ≈ 36° | 38.7° | −3° |
| Mars | ≈ 85° | 90.8° | −6° |
| Jupiter | ≈ 123° | 128.9° | −6° |
| Saturn | ≈ 15° | 18.3° | −3° |

- Every sphere sits within 6° of its planet's mean longitude: the identification is certain,
  and the reading error (a few degrees at these small radii, in an upward view) explains the
  differences.
- **The dial runs counter-clockwise with 0° (Bélier) at the right** and 90° (Écrevisse) at the
  top [S: the graduation 0–360 by tens on the band]. §2's estimate is confirmed.
- **The original shows mean motions**, as the replica does.

**14.2 Sizes** [E ±10 % for radii, ±30 % for the spheres]. Scale: the zodiac circle, 2.20 m
[S: ELS], measures 1080 px across, so 491 px/m, and 275 mm at 1:8 is 3.93 px/mm.

| Item | Original | **1:8** |
|---|---|---|
| Mercury's orbit radius | 0.12 m | **15 mm** |
| Venus | 0.20 m | **25 mm** |
| Earth | 0.34 m | **42.5 mm** |
| Mars | 0.49 m | **62 mm** |
| Jupiter | 0.68 m | **85 mm** |
| Saturn | 1.06 m | **132 mm** |
| Moon from the Earth | 0.06 m | ≈ 8 mm |
| **Raised central disc** (dark, with a rim) | 0.76 m | **Ø 95 mm** |
| Sun (gilt sunburst) | 0.15 m | **Ø 18 mm** with rays; the ball ≈ Ø 10 mm |
| Spheres | — | Jupiter and the Earth ≈ 4.5–5 mm; Saturn ≈ 3.5; Mars and Venus ≈ 3; Mercury and the Moon ≈ 2.5 |

- So §4.5's placeholder radii (40 … 128 mm) and §2's Sun estimate (≈ 76 mm, which was the
  central disc, not the Sun) are replaced.
- **The arms.** Mercury, Venus and the Earth stand on thin wires in front of the central disc.
  The arms of Mars, Jupiter and Saturn come out **from behind the disc's edge**: each visible rod
  starts at about the disc's radius.
- **Colours today:** a dark slate field (DA says azure), a gilt band with the French sign names
  (BÉLIER, TAUREAU, GÉMEAUX, ÉCREVISSE, LION, VIERGE, BALANCE, SCORPION, SAGITTAIRE …), the signs'
  symbols and painted figures, and the graduation. For M2 Paul kept DA's 1844 scheme; the same
  choice is assumed here unless he says otherwise.

**14.3 The Moon globe.** Mostly gilt, with a dark crescent on the right, on a blue starry ground.
The Moon was 19.2 days old [D: from the mean new Moon of 6 Jan 2000, 18:14 UT, and the synodic
month], waning gibbous, which is lit on the left as seen from the north. The globe agrees. Its
terminator is close to vertical. A faint horizontal line crosses the globe at mid-height,
perhaps a seam. The tilt of the axis still cannot be read from one view; it stays a parameter
(§8).

**14.4 The change to propose: the central disc as the Earth's drum.**

The measured radii break the accepted arrangement (§5 A, §4.2):
- Mercury (15 mm) and Venus (25 mm) lie **inside** the fixed 78-tooth wheel (Ø 64 at module 0.8).
  In the accepted stack that wheel is in front of every arm, so it would hide them.
- The original's Sun is Ø 18 mm, so it cannot hide that wheel either.

The photograph suggests the answer: the Ø 95 mm raised disc.

| Option | How | For | Against |
|---|---|---|---|
| **A′. The disc turns with the Earth (proposed)** | The Ø 95 disc is a shallow drum on the Earth tube. The Moon gearing (fixed wheel, compound, idler, pinion) is inside it, the Earth sphere and the Moon on its face at 42.5 mm. Mercury and Venus are on tubes inside the Earth's, so their arms are in front of the drum. Mars, Jupiter and Saturn are on tubes outside it, so their arms come out from behind its edge, as in the photograph. The fixed wheel is on a fixed tube between Venus's and the Earth's. | Matches the photograph: the radii, the small Sun, the disc, the outer arms from behind it. All the Moon gearing is hidden. A plain dark disc looks the same turning or still. | Tubes, inside out: fixed Ø3 (Sun), Mercury 4, Venus 5, **fixed 6**, Earth 7, Mars 8, Jupiter 9, Saturn 10. That is D4's limit of seven tubes. The fixed Ø6 tube must be held at the back, between gear levels. **The Moon gearing must fit inside r 47.5 mm**: at module 0.8 the compound's 62 reaches 66 mm, so it needs module 0.5 [D: then it reaches 41 mm] or a new, more compact Moon train. At module 0.5 the capacity falls to a quarter [D: m²]: with 12 mm faces the clutch window is 9 … 15 N·mm [D: 82 × 0.25 × 12/8 / 2]. Tight but open. A train search in the detail design may find a better one. |
| A. As accepted | Moon gears on the arm in front; fixed wheel in front of all arms | Already accepted | Hides Mercury and Venus at their measured radii, or needs them moved out past ≈ 35 mm and a Sun ≥ Ø 66 mm, unlike the original |
| A″. Larger drum | As A′, with the drum and the Earth's orbit enlarged (e.g. Ø 120, Earth at 55 mm), keeping module 0.8 | Stronger Moon gearing | The proportions no longer match the original's |

**Recommendation: A′**, with the Moon train re-searched for compactness in the detail design.
Fall back to module 0.5 with 12 mm faces if no better train is found. The Earth tube is now
Ø7 instead of Ø4, which is stiffer for its 139 N·mm.

**Decided: A′** (Paul, 8 Nov 2026: "I approve the M5 & M6 proposals"). It replaces A in §11 item 2.
Everything else in §11 stands.

## 15. Detail design, part 1: the planetarium

`cad/modules/m5_planets/mechanism.py`; tests in `cad/tests/test_m5.py`. Coordinates: origin at the
dial's centre on its face, +X right, +Y up, +Z towards the viewer. Longitudes run counter-clockwise
from 0° at +X, as on the original (§14.1).

The detail design comes in two parts, so each can be checked before the next:
- **Part 1 (this section):** the coaxial stack, the year train, the five planet trains, the Moon
  train in the Earth's drum, the arms, the plates and the motor.
- **Part 2 (next PR):** the Moon-phase globe with its belt and cassette (§7 B), the dial's rays
  and lettering, the zodiac band and how it is fixed, the sensors, and the endshake of every
  tube.

<p align="center"><img src="img/m5/m5_front.png" width="430" alt="Model, front: azure dial, gilt band, black central drum with the Earth and Moon on it, Mercury and Venus in front, Mars, Jupiter and Saturn on arms from behind the drum"> <img src="img/m5/m5_side.png" width="470" alt="Model, side: arms and drum in front of five plates with the wheels between them, the motor behind"></p>
<p align="center"><img src="img/m5/m5_three_quarter.png" width="450" alt="Model, three-quarter with plates hidden"> <img src="img/m5/m5_drum.png" width="380" alt="The Moon train: the fixed 48, the compounds 23/31 and 17/39, the pinion 12"></p>

*The model at the moment of Paul's photograph (30 Oct 2026, 09:08 UT): every planet at its mean
longitude (§14.1), the Moon 19.2 days old. Compare with the photograph in §14. The dial and band
are plain in part 1.*

### 15.1 What changed from the concept, and why

The concept (§4–§7, §14.4) fixed the ratios and the look. It did not lay the wheels out in three
dimensions. Doing that showed places where wheels would have passed through each other or through
the drum's wall. None of the changes alters a ratio or what is seen on the dial, except the drum's
5 mm. (Paul asked for this account on PR #28, 9 Dec 2026.)

**1. Five plates instead of two.**
- **The concept (§4.3):** each planet's intermediate arbor runs from a front plate to a back
  plate, "at different angles round the axis, each clear of the others' wheels".
- **What stops it:** the wheels on the centre tubes are full discs, so standing at a different
  angle does not avoid them. The Earth's 135-tooth wheel is Ø 110 (radius 54.8 over the tips
  [D: 0.8 × 137 / 2]). Venus's arbor stands 53.2 mm from the axis, Saturn's 36.8, Mars's 33.2 and
  Jupiter's 28.4 (§4.3). All four would have to pass through that wheel. Only Mercury's (80.8 mm)
  clears it.
- **Now:** each arbor is short and is held by the plates next to its own two wheels (15.3). That
  needs a bridge plate and a mid plate between the front and back ones, and a rear plate for the
  motor.
- **Cost:** three more printed plates; the bridge and mid plates add 9 mm of depth. Jupiter's and
  Mars's arbors are held in one plate only, by two bearings side by side, which the test rig
  should confirm.

**2. The year train's first two stages sit behind the back plate.**
- **The concept (§4.3):** the year train (15/99 × 13/97 × 12/89) was counted inside the same stack
  as the planet trains.
- **What stops it:** the 97-tooth wheel is 99 mm across on an arbor 50.5 mm from the axis
  [D: (12 + 89) / 2 at module 1.0], so its rim comes within 1 mm of the axis. It would cut through
  the tube stack at any level the tubes pass.
- **Now:** those two stages turn behind the back plate, where the tubes have ended. The 24:1 motor
  reduction shares that space.
- **Cost:** about 20 mm of depth between the back plate and the rear plate. The module is 166.5 mm
  deep behind the dial, the same as M2's 166 mm.

**3. The Moon train is 48/23 × 31/17 × 39/12** (15.2).
- **The concept:** the accepted 78/23 × 62/17, plus an idler so that the Moon turns forwards (§3).
  When the drum was approved (A′, §14.4), the concept already warned that this train does not fit
  inside it at module 0.8: its 62-tooth wheel reaches 66 mm from the axis and the drum's radius
  was 47.5. It gave two ways out: module 0.5 with 12 mm faces, or a more compact train to be
  searched for in the detail design.
- **Now:** the search found one. 48 × 31 × 39 / (23 × 17 × 12) = 4836/391, exactly the accepted
  ratio, so the error is still +0.578°/century. Three meshes turn the Moon forwards with no idler,
  and every wheel stays inside r 48.5 mm.
- **Cost:** two compounds instead of one. The faces go from 8 mm to 6 mm, which narrows the Moon's
  clutch window to 9 … 12 N·mm on the assumed load. The alternative, module 0.5, would put the
  Moon on teeth smaller than anything the tolerance test covers.

**4. The drum is Ø 100, not Ø 95.**
- **The concept:** Ø 95, measured from the photograph to ±10 % (§14.2).
- **What stops it:** the Earth is 42.5 mm from the axis, and the Moon's 12-tooth pinion sits
  there. At module 0.8 the pinion with its clearance needs 48.3 mm of radius
  [D: 42.5 + 0.8 × (6 + 1 + 0.3)]; Ø 95 gives 47.5.
- **Now:** Ø 100, inside the photograph's uncertainty.
- **The alternative:** keep Ø 95 with a smaller module for the Moon train, below the tested
  default.

**5. The drum is 26 mm deep.**
- **The concept:** "a shallow drum", with no depth given.
- **Why 26 mm:** the three-mesh train needs three levels of 6 mm wheels, with their gaps and the
  two walls.
- **The alternative:** 20 mm with 4 mm faces. On the present load estimate (3 N·mm, generous) the
  clutch window would then close. If the rig shows the Moon's load is much lower, 20 mm becomes
  possible.

**6. The setting clutches are at the back**, as clamping hubs (15.4).
- **The concept (§4.5; architecture §7):** each arm slips on its own friction hub at the front.
- **What stops it:** Mars's, Jupiter's and Saturn's arms come out from behind the drum and stack
  within 8 mm. There is no room for three clutched hubs there.
- **Now:** a planet is still set by turning its arm by hand. What slips is the planet's output
  wheel on its tube, at the back. Nothing changes in how the clock is set.
- **Cost:** printed clamps may relax over time; the rig should check that. The fallback is M1's
  wave-washer clutch.

**7. The motor reduction is at module 1.25,** not the 1.0 of §6 and §11 item 3. It is the same
reduction as M2's (12/48 × 12/72 at module 1.25, `docs/m2-design.md` §3), inside D4's range of
1.0–1.25 for motor reductions. The concept's 1.0 was not carried into the model
(`M_MOTOR` in `mechanism.py`); the year train stays at 1.0.

### 15.2 The Moon train

- **48/23 × 31/17 × 39/12 = 58032/4692 = 4836/391**, which is exactly 78/23 × 62/17 [D]. So the
  ratio and its error are the ones accepted in Phase 1: **+0.578°/century** in the Moon's phase.
- **Three external meshes**, so the Moon turns forwards with no idler (§3). A test turns the drum
  7° and checks that the three meshes stay clear with the Moon turning +12.37 times as far, and
  that they clash with it turning backwards.
- It is the smallest three-mesh train that meets 1°/century with pinions of 12 teeth or more
  [D: exhaustive search, pinions 12–24, wheels ≤ 56; it found only one other ratio, which is
  further off].
- **Where it sits.** The fixed 48 is on the fixed Ø6 tube. The compounds 23/31 and 17/39 turn on
  Ø2 pins in the drum, and the 12 is on the Moon arbor at the Earth. Every wheel is inside
  r 48.5 mm.
- **Strength** [D: `tools.ratios check`, module 0.8, 6 mm faces]: capacity 24 N·mm at the Moon
  arm, running safety factor 8, clutch window **9 … 12 N·mm**. The window is narrow. It follows
  from the 3 N·mm load assumed for a 2.5 mm sphere on an 8 mm arm [E, generous]. The test rig
  should measure the real friction; if it is as small as expected, the window opens downwards.
- The drum is **26 mm deep** (z 9.4 … 35.8) for three 6 mm stages. That is deeper than the
  original's disc looks. With 4 mm faces it would be 20 mm, but the clutch window would close
  under the present load estimate.

### 15.3 The stack, the levels and the arbors

**Tubes** (D4: 0.45 mm wall, on the fixed Ø3 arbor; seven tubes is D4's limit):

| Tube | Length [D: model] | Front | Back |
|---|---|---|---|
| Ø3 arbor, fixed | 136 mm | the Sun | pressed in the back plate |
| 4 Mercury | 129 | arm | output 66 |
| 5 Venus | 120 | arm | output 54 |
| 6 **fixed** | 97 | the Moon's 48 (inside the drum) | pressed in the mid plate |
| 7 Earth | 85 | the drum | the cluster and its clamp |
| 8 Mars | 35 | arm | output 48 |
| 9 Jupiter | 28 | arm | output 54 |
| 10 Saturn | 20 | arm | output 80; runs in the front plate |

**Levels, from the dial backwards** (z in mm, dial face = 0):

| Level | z | What |
|---|---|---|
| Sun, Mercury and Venus arms, drum, Mars, Jupiter and Saturn arms | +44 … +1 | in front of the dial |
| Dial | −3 … 0 | |
| Front plate | −11 … −7 | |
| Saturn, Jupiter, Mars outputs | −16.5 … −12.5, −21.5 … −17.5, −26.5 … −22.5 | 80, 54, 48 with their pinions 12, 17, 35 |
| **Bridge plate** | −32.5 … −27.5 | bearings of the Jupiter, Mars and Saturn arbors; steadies the Earth tube |
| The Earth's cluster | −37.5 … −66.5 | 15, 17, 35, 135, 70 (module 0.8), then the year train's 89 (module 1.0, 8 mm) |
| Clamp collar | −71 … −66.5 | the Earth's clutch |
| **Mid plate** | −76 … −72 | holds the fixed Ø6 tube; Venus's bearing |
| Venus, Mercury outputs | −81 … −77, −86 … −82 | 54, 66 with their pinions 79, 136 |
| **Back plate** | −91 … −87 | holds the Ø3 arbor |
| Year stage 2 (13/97) and reduction 12/72 | −100.5 … −92.5 | |
| Year stage 1 (15/99) and reduction 12/48 | −109.5 … −101.5 | |
| **Rear plate** | −114.5 … −110.5 | the motor plugs in here (D16) |
| Motor | −166.5 … −118.5 | |

- **Depth: 166.5 mm behind the dial face and 49 mm in front** [D: model]. M2 needs 166 mm behind
  (`docs/m2-design.md` §2).
- **The cluster is two prints** joined by three Ø2 pins. Each has its largest wheel on the bed
  and smaller wheels above, so neither needs support.
- **Where the arbors stand** [D: a search over the angles; the model's interference check
  confirms it]. Each must clear every wheel it passes:

| Arbor | From the axis | At | Held in |
|---|---|---|---|
| Jupiter | 28.4 mm | 67° | bridge plate (two MR85ZZ) |
| Mars | 33.2 | 160° | bridge plate (two MR85ZZ) |
| Saturn | 36.8 | 224° | bridge plate (two) and front plate |
| Venus | 53.2 | 329° | mid and back plates |
| Mercury | 80.8 | 204° | front and back plates |
| Y2 (year, 12 and 97) | 50.5 | 111° | back and rear plates |
| Y1, D (daily), R1 | — | behind the back plate | back and rear plates |

- **Jupiter's and Mars's arbors are held in one plate only**, by two bearings side by side. They
  cannot reach the front plate: Saturn's output wheel (r 32.8) is in the way. Their wheels
  overhang by 10–15 mm each side. The loads are a few N·mm [E]; the test rig should confirm that
  the play is acceptable.
- **Plates:** five PETG discs Ø 284 (they fit the bed), on four M4 tie rods at r 134 with printed
  spacers. They are hidden behind the Ø 275 dial and its band.

### 15.4 Setting clutches

- **Each planet:** its output wheel is a clamping hub (a slit and an M2 pinch screw, D4) on its
  tube. Turning the arm by hand slips the wheel on the tube. Windows from
  `docs/gear-trains.md` §8: 30 … 87–122 N·mm.
- **The Earth:** a PETG clamp collar behind the 89, keyed to it by two pins: 195 … 425 N·mm. On a
  Ø7 tube that needs about 190 N of grip [D: 195 / (0.3 × 3.5)], which loads the brass at 6 MPa
  [D: 186 N / (7 × 4.5 mm)] and squeezes it by under 2 µm [D: p r² / (E t), with E ≈ 100 GPa [E]]. The
  tube inside has 50 µm of clearance all round (D4), so it stays free.
- **The Moon:** the Moon arm is a friction fit on its Ø2 arbor: 9 … 12 N·mm.
- **[E] to confirm on the rig:** that printed clamps hold their grip over time (creep). The
  fallback is M1's wave-washer clutch (`docs/m1-design.md` §9.5).

### 15.5 Senses and ratios (tested)

- motor → R1 → D (daily) → Y1 → Y2 → Earth: five meshes, so the Earth turns against the motor.
  The firmware sets the motor's direction so that the Earth turns counter-clockwise.
- Every planet turns with the Earth (two meshes each). The Moon gains on the Earth (15.2).
- The trains in the model are the trains in `spec/clock.yaml`, mesh for mesh; a test compares
  them. The ratio errors are those of `docs/gear-trains.md` §8: Earth −0.012, Mercury −0.096,
  Venus +0.54, Mars −0.67, Jupiter −0.52, Saturn +0.51, Moon +0.58 °/century.

### 15.6 Checks (`pytest cad/tests/test_m5.py`)

| Check | Result |
|---|---|
| Interference, 123 parts | **none** |
| Bed fit, single and dual nozzle | every printed part fits; the plates are Ø 284, the dial Ø 275 |
| Trains equal the spec; both meshes of each planet on one centre distance | yes |
| Every mesh engaged (18 meshes: 0.4 mm closer clashes) | yes |
| The Moon train turning with the drum | clear forwards, clashes backwards |
| Arms: each turning body against every other, at 24 angles | never touch |
| The motor draws out through the rear plate (5, 15, 30 mm) | clear |
| Strength (`tools.ratios check`) | 25 trains, 0 problems; planets' safety factor ≥ 17 at module 0.8 |

### 15.7 Print and SketchUp files

- `export/print/m5_planets/`: 58 distinct STLs for 74 prints, with the manifest. Every wheel and
  plate prints flat with no support.
- `export/sketchup/m5_planets.dae` and `m5_planets_exploded.dae` (apart along the arbor).

<p align="center"><img src="img/m5/m5_exploded.png" width="800" alt="Model, exploded along the arbor, plates hidden"></p>

### 15.8 Shared files changed

- `spec/clock.yaml`: `gear_module: 0.8` on the five planet trains; `M5.moon_arm` in its new form
  (same ratio). `docs/gear-trains.md` §8 is regenerated from it, with a note in its §7. Only M5's
  rows change: the planets' capacities, the Moon's row, and the Earth's load (139 → 144 N·mm,
  from the Moon's third mesh).

### 15.9 Open items, and what Paul is asked

1. **Approve the Moon train's new form** (15.2) and **the Ø 100 drum** (15.1 item 4).
2. **The drum's depth, 26 mm.** Accept it, or accept 4 mm Moon faces (20 mm) if the rig shows
   the Moon's load is well under 3 N·mm.
3. **For part 2:** the Moon globe's axis is still not known (§8). A photograph of the globe from
   the side would settle it.
4. **To confirm on the test rig [E]:** the clamp clutches' grip over time; the single-plate
   Jupiter and Mars arbors; Ø2 pins as bearings for the Moon compounds; module 0.8 teeth with the
   0.2 mm nozzle.
5. **Not modelled yet:** the pinch screws themselves, thrust faces and endshake, the cover's
   fixing, the dial's fixing to the front plate's boss, the band's carrier, the Halls (index on
   D, witness on the Earth), and the tabs to the works' frame.
