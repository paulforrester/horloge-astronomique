"""M5, the planetary dial: detail design, part 1 (docs/m5-design.md §15).

Part 1 is the planetarium: the coaxial stack, the year train, the five planet trains, the Moon gearing
in the Earth's drum, the arms, the plates and the motor. Part 2 (a later PR) adds the Moon-phase globe
and its belt, the dial's lettering and zodiac band fixing, the sensors and the endshake details.

Settled in the concept gate (PR #20, Paul, 7-8 Nov 2026):
- the trains of `spec/clock.yaml` (`M5.*`): the shared year train 15/99 x 13/97 x 12/89 from the daily
  arbor (module 1.0, 8 mm faces), and a reverted pair per planet from the Earth's wheels (module 0.8);
- A': the Ø95 raised central disc is the Earth's drum; the Moon gearing is inside it;
- the motor plugs in from behind (D16), through 24:1 (12/48 x 12/72, module 1.25).

The tubes, inside out (D4: 0.45 mm wall, 1 mm steps, on a fixed Ø3 arbor):
    Ø3 fixed (Sun) | 4 Mercury | 5 Venus | 6 FIXED (the Moon's sun wheel) | 7 Earth | 8 Mars | 9 Jupiter | 10 Saturn
An inner tube stands out further at both ends. So from the dial backwards the wheels come in the order
Saturn, Jupiter, Mars outputs | bridge plate | the Earth's six wheels | mid plate (holds tube 6) |
Venus, Mercury outputs | back plate (holds the Ø3 arbor) | year train stages 1-2 and the 24:1 | rear plate.

The Moon train is 48/23 x 31/17 x 39/12: the accepted ratio (78/23 x 62/17 = 4836/391) in three external
meshes, so the Moon turns forwards without an idler (docs/m5-design.md §3, §15.2).

Coordinates: origin at the planetary dial's centre on the dial face; +X right, +Y up, +Z to the viewer.
Longitudes on the dial: 0° at +X (Bélier), counter-clockwise, as on the original (§14.1).
Run:  python -m cad.modules.m5_planets.mechanism [out_dir]
"""
from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import build123d as bd

from cad.lib import motor_mount as MM
from cad.lib import parts
from cad.lib.assembly import BED_DUAL, BED_SINGLE, Assembly, write_dae
from cad.lib.gears import Gear, centre_distance, mesh_rotation, pair_shifts, spur_gear
from cad.lib.hardware import BEARINGS, Tube

# --- parameters ------------------------------------------------------------------------------------
M_PLANET, M_YEAR, M_MOTOR = 0.8, 1.0, 1.25     # modules (parameters; §6 of the design doc)
BACKLASH = 0.15
FACE, FACE_YEAR, FACE_MOON, FACE_MOTOR = 4.0, 8.0, 6.0, 6.0
GAP = 1.0                                      # axial gap between neighbouring levels
PLATE_R = 142.0
PILLAR_R, PILLAR_ANGLES = 134.0, (45.0, 135.0, 250.0, 315.0)

TUBE = {"mercury": 4.0, "venus": 5.0, "fixed": 6.0, "earth": 7.0, "mars": 8.0, "jupiter": 9.0, "saturn": 10.0}
ARBOR = 3.0

# trains (driver, driven) per mesh, as in spec/clock.yaml (a test compares them)
YEAR = [(15, 99), (13, 97), (12, 89)]
PLANET = {"mercury": [(135, 67), (136, 66)], "venus": [(70, 63), (79, 54)], "mars": [(35, 48), (35, 48)],
          "jupiter": [(15, 56), (17, 54)], "saturn": [(17, 75), (12, 80)]}
MOON = [(48, 23), (31, 17), (39, 12)]
REDUCTION = [(12, 48), (12, 72)]

# where the intermediate arbors stand (polar angle, degrees): found by a search that keeps every shaft
# clear of the wheels it passes (docs/m5-design.md §15.3); the model's interference check confirms it
ANGLE = {"jupiter": 67.4, "saturn": 224.4, "mars": 160.2, "venus": 329.2, "mercury": 203.5, "Y2": 111.0}
REAR_ANGLE = {"Y1": 255.8, "D": 311.8, "R1": 21.3, "motor": 327.4}   # each from the arbor before it

# the dial (measured on Paul's photograph, §14.2) [E]
ORBIT = {"mercury": 15.0, "venus": 25.0, "earth": 42.5, "mars": 62.0, "jupiter": 85.0, "saturn": 132.0}
SPHERE = {"mercury": 2.5, "venus": 3.0, "earth": 5.0, "mars": 3.0, "jupiter": 5.0, "saturn": 3.5, "moon": 2.5}
MOON_ARM = 8.0
DRUM_R, DRUM_WALL = 50.0, 1.5                  # Ø100: the photograph gives Ø95 ±10 %; 100 lets module 0.8 fit
SUN_D, SUN_BALL = 18.0, 10.0
DIAL_D, BAND_D = 275.0, 343.0
MOON_EARTH_LEAD = 18.0                         # the Earth stub stands 18° ahead of the first compound's pin

# the moment the model shows: Paul's photograph, 30 Oct 2026 09:08 UT. Mean longitudes [D: §14.1]
LONGITUDE = {"mercury": 33.0, "venus": 41.4, "earth": 38.7, "mars": 90.8, "jupiter": 128.9, "saturn": 18.3}
MOON_ELONGATION = 19.16 / 29.530589 * 360.0    # the Moon was 19.16 days old [D: §14.3]


# --- levels (z) --------------------------------------------------------------------------------------
def _stack(z_top, *thicknesses):
    """Levels going backwards from z_top, each (z0, z1), separated by GAP."""
    out, z = [], z_top
    for t in thicknesses:
        out.append((z - t, z))
        z -= t + GAP
    return out


DIAL = (-3.0, 0.0)
FP = (-11.0, -7.0)                                         # front plate (4 mm in front of it: nuts, dial boss)
L_SAT, L_JUP, L_MAR = _stack(FP[0] - 1.5, FACE, FACE, FACE)
P2 = (L_MAR[0] - GAP - 5.0, L_MAR[0] - GAP)                # bridge plate, 5 mm: two MR85ZZ per arbor
LE15, LE17, LE35, LE135, LE70, LE89 = _stack(P2[0] - GAP, FACE, FACE, FACE, FACE, FACE, FACE_YEAR)
CLAMP = (LE89[0] - 4.5, LE89[0])                           # the Earth cluster's clamp boss (the Earth's clutch)
MP = (CLAMP[0] - GAP - 4.0, CLAMP[0] - GAP)                # mid plate
L_VEN, L_MER = _stack(MP[0] - GAP, FACE, FACE)
BP = (L_MER[0] - GAP - 4.0, L_MER[0] - GAP)                # back plate
S2, S1 = _stack(BP[0] - 1.5, FACE_YEAR, FACE_YEAR)         # year stage 2 + reduction 2; year stage 1 + reduction 1
RP = (S1[0] - GAP - 4.0, S1[0] - GAP)                      # rear plate: the motor plugs in here (D16)
MOTOR_FACE = RP[0] - MM.ADAPTER["t"]
MOTOR_BOSS = (22.2, 3.0)
E_MOTOR = 0.3

# in front of the dial
ARM = {"saturn": (0.8, 3.3), "jupiter": (3.6, 6.1), "mars": (6.4, 8.9)}      # hubs; blades are 1.5 thick
DRUM_BACK = (9.4, 10.9)
DRUM_HUB = (10.9, 13.9)
ST1, ST2, ST3 = (14.5, 20.5), (21.1, 27.1), (27.7, 33.7)     # the Moon's three stages, 6 mm faces
COVER = (34.3, 35.8)
ARM.update({"venus": (36.3, 39.3), "mercury": (39.6, 42.6)})
SUN = (43.2, 44.2)
BLADE_T, BLADE_W = 1.5, 2.5

LEVEL_OUT = {"saturn": L_SAT, "jupiter": L_JUP, "mars": L_MAR, "venus": L_VEN, "mercury": L_MER}
LEVEL_DRV = {"jupiter": LE15, "saturn": LE17, "mars": LE35, "mercury": LE135, "venus": LE70}


# --- helpers -------------------------------------------------------------------------------------------
def P(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def ang(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def at(shape, xy, z=0.0):
    return shape.moved(bd.Location((xy[0], xy[1], z)))


def pair(z1, z2, m):
    x1, x2 = pair_shifts(z1, z2)
    g1, g2 = Gear(z1, m, shift=x1, backlash=BACKLASH), Gear(z2, m, shift=x2, backlash=BACKLASH)
    return g1, g2, centre_distance(g1, g2)


def gear(g, lvl, bore, rot=0.0, fit="press"):
    part = spur_gear(g, lvl[1] - lvl[0]).rotate(bd.Axis.Z, rot)
    part -= parts.disc(bore + getattr(parts.FITS, fit), lvl[1] - lvl[0] + 2, z0=-1)
    return part.moved(bd.Location((0, 0, lvl[0])))


def clamp_cut(bore, lvl, r_out=9.0):
    """The slit and the pinch-screw hole of a clamping hub (D4): the gear grips its tube by friction and
    can be turned on it by hand. This is each arm's setting clutch (architecture §7)."""
    z0, z1 = lvl
    slit = bd.Box(r_out, 0.8, z1 - z0 + 2, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)).moved(
        bd.Location((bore / 2 - 0.2, 0, z0 - 1)))
    screw = bd.Cylinder(1.0, 14.0).rotate(bd.Axis.X, 90).moved(bd.Location((bore / 2 + 3.2, 0, (z0 + z1) / 2)))
    return slit + screw


def moon_axes(earth_longitude):
    """World positions of the Moon train's pins inside the drum: A (compound 23/31), C (compound 17/39) and
    E (the pinion 12 and the Moon arm, at the Earth)."""
    (s, a), (b, c), (d, p) = MOON
    d1, d2, d3 = (M_PLANET * (s + a) / 2, M_PLANET * (b + c) / 2, M_PLANET * (d + p) / 2)
    A = P(d1, earth_longitude - MOON_EARTH_LEAD)
    E = P(ORBIT["earth"], earth_longitude)
    D = math.hypot(E[0] - A[0], E[1] - A[1])
    aa = (d2 * d2 - d3 * d3 + D * D) / (2 * D)
    h = math.sqrt(d2 * d2 - aa * aa)
    ux, uy = (E[0] - A[0]) / D, (E[1] - A[1]) / D
    C = (A[0] + aa * ux - h * uy, A[1] + aa * uy + h * ux)      # the solution nearer the axis
    C2 = (A[0] + aa * ux + h * uy, A[1] + aa * uy - h * ux)
    if math.hypot(*C2) < math.hypot(*C):
        C = C2
    return A, C, E


def positions():
    pos = {k: P(M_PLANET * sum(PLANET[k][0]) / 2, ANGLE[k]) for k in PLANET}
    pos["Y2"] = P(M_YEAR * sum(YEAR[2]) / 2, ANGLE["Y2"])
    step = lambda p, r, a: (p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a)))
    pos["Y1"] = step(pos["Y2"], M_YEAR * sum(YEAR[1]) / 2, REAR_ANGLE["Y1"])
    pos["D"] = step(pos["Y1"], M_YEAR * sum(YEAR[0]) / 2, REAR_ANGLE["D"])
    pos["R1"] = step(pos["D"], M_MOTOR * sum(REDUCTION[1]) / 2, REAR_ANGLE["R1"])
    pos["motor"] = step(pos["R1"], M_MOTOR * sum(REDUCTION[0]) / 2, REAR_ANGLE["motor"])
    return pos


def senses() -> dict:
    """Rotation senses relative to the motor (+1 = the same way). Each external mesh reverses."""
    s = {"motor": 1}
    s["R1"] = -s["motor"]
    s["D_daily"] = -s["R1"]
    s["Y1"] = -s["D_daily"]
    s["Y2"] = -s["Y1"]
    s["earth"] = -s["Y2"]
    for k in PLANET:
        s[k] = s["earth"]                     # a reverted pair: two meshes
    # the Moon arm relative to the drum, per turn of the drum: the fixed wheel turns -1 in the drum's frame,
    # and three external meshes reverse it three times: -1 x (-1)^3 = +1, so the Moon runs forwards
    s["moon_relative_to_earth"] = -1 * (-1) ** len(MOON)
    return s


def ratios() -> dict:
    f = lambda st: math.prod(Fraction(a, b) for a, b in st)
    year = f(YEAR)
    out = {"earth_turns_per_day": year, "motor_turns_per_daily_turn": 1 / f(REDUCTION),
           "moon_turns_per_earth_turn_relative": f(MOON)}
    for k, st in PLANET.items():
        out[f"{k}_turns_per_earth_turn"] = f(st)
    return out


# --- the build -----------------------------------------------------------------------------------------
def build(longitude=None, moon_elongation=MOON_ELONGATION):
    lon = dict(LONGITUDE if longitude is None else longitude)
    a = Assembly("m5_planets")
    rep = {"notes": [], "meshes": []}
    pos = positions()
    O = (0.0, 0.0)
    brg = BEARINGS["MR85ZZ"]
    fixed = lambda x, y: a.allow(x, y)

    def mesh_note(label, g1, g2, cd):
        rep["meshes"].append({"pair": label, "teeth": f"{g1.teeth}/{g2.teeth}", "module": g1.module,
                              "centre_distance": round(cd, 3)})

    # ------------------------------------------------------------------ the fixed arbor and the tubes
    a.add("arbor_fixed_3", parts.rod(ARBOR, SUN[1] + 1.0 - BP[0], z0=BP[0]), material="steel", printed=False,
          group="stack", note="fixed in the back plate; carries the Sun")
    ends = {"mercury": (L_MER[0], ARM["mercury"][1]), "venus": (L_VEN[0], ARM["venus"][1]),
            "fixed": (MP[0], ST1[1]), "earth": (CLAMP[0], DRUM_HUB[1]), "mars": (L_MAR[0], ARM["mars"][1]),
            "jupiter": (L_JUP[0], ARM["jupiter"][1]), "saturn": (L_SAT[0], ARM["saturn"][1])}
    for k, (z0, z1) in ends.items():
        a.add(f"tube_{k}_{int(TUBE[k])}", parts.tube(Tube(TUBE[k]), z1 - z0, z0=z0), material="brass", printed=False,
              group="stack", note="held still in the mid plate" if k == "fixed" else "")
    rep["tubes_mm"] = {k: round(z1 - z0, 1) for k, (z0, z1) in ends.items()}
    rep["tubes_mm"]["arbor_3"] = round(SUN[1] + 1.0 - BP[0], 1)

    # ------------------------------------------------------------------ the Earth's cluster (on tube 7)
    cl = {}                                     # the cluster's wheels, all at rotation 0
    for k, lvl in LEVEL_DRV.items():
        g1, g2, cd = pair(*PLANET[k][0], M_PLANET)
        cl[k] = (g1, g2, cd, lvl)
    g12y, g89, cd89 = pair(*YEAR[2], M_YEAR)
    bore7 = TUBE["earth"]

    def collar(d, z0, z1):
        return parts.disc(d, z1 - z0, bore=bore7 + parts.FITS.sliding, z0=z0)
    front = gear(cl["jupiter"][0], LE15, bore7, fit="sliding") + gear(cl["saturn"][0], LE17, bore7, fit="sliding") \
        + gear(cl["mars"][0], LE35, bore7, fit="sliding") + gear(cl["mercury"][0], LE135, bore7, fit="sliding")
    front += collar(10.0, LE17[1], LE15[0]) + collar(11.0, LE35[1], LE17[0]) + collar(24.0, LE135[1], LE35[0])
    rear = gear(cl["venus"][0], LE70, bore7, fit="sliding") + gear(g89, LE89, bore7, fit="sliding")
    rear += collar(2 * cl["venus"][0].root_radius, LE89[1], LE70[0])
    clamp = collar(18.0, CLAMP[0], CLAMP[1]) - clamp_cut(bore7, CLAMP)
    keys = []
    for k in range(2):                          # two Ø2 pins key the clamp collar to the 89
        xy = P(6.3, 90 + 180 * k)
        cut = at(parts.disc(2.0 + parts.FITS.press, 8.0, z0=CLAMP[0] - 0.01), xy)
        clamp -= cut
        rear -= cut
        keys.append(at(parts.rod(2.0, 7.5, z0=CLAMP[0] + 0.3), xy))
    pins = []
    for k in range(3):                          # three Ø2 pins join the two prints
        xy = P(15.0, 60 + 120 * k)
        hole = at(parts.disc(2.0 + parts.FITS.press, 9.0, z0=LE70[1] - 4.0), xy)
        front -= at(parts.disc(2.0 + parts.FITS.press, 4.6, z0=LE135[0] - 0.01), xy) + at(
            parts.disc(2.4, GAP + 0.02, z0=LE70[1] - 0.01), xy)
        rear -= hole
        pins.append(at(parts.rod(2.0, 8.0, z0=LE70[1] - 4.0), xy))
    a.add("earth_cluster_front", front, group="cluster", print_up=(0, 0, 1),
          note="15, 17, 35 and 135 teeth (module 0.8): the drivers of Jupiter, Saturn, Mars and Mercury")
    a.add("earth_cluster_rear", rear, group="cluster", print_up=(0, 0, 1),
          note="70 (Venus's driver) and the year train's 89 (module 1.0, 8 mm)")
    a.add("earth_clamp_collar", clamp, material="PETG", group="cluster",
          note="split collar with an M2 pinch screw, keyed to the 89 by two pins: it grips the Earth tube and is "
               "the Earth's setting clutch, 195-425 N·mm (docs/gear-trains.md §8)")
    for k, key in enumerate(keys):
        a.add(f"clamp_key_{k}", key, material="steel", printed=False, group="cluster")
        fixed(f"clamp_key_{k}", "earth_clamp_collar")
        fixed(f"clamp_key_{k}", "earth_cluster_rear")
    fixed("earth_clamp_collar", "earth_cluster_rear")
    fixed("earth_clamp_collar", "tube_earth_7")
    for k, pin in enumerate(pins):
        a.add(f"cluster_pin_{k}", pin, material="steel", printed=False, group="cluster")
        fixed(f"cluster_pin_{k}", "earth_cluster_front")
        fixed(f"cluster_pin_{k}", "earth_cluster_rear")
    fixed("earth_cluster_front", "earth_cluster_rear")
    for nm in ("earth_cluster_front", "earth_cluster_rear"):
        fixed(nm, "tube_earth_7")

    # ------------------------------------------------------------------ the five planet trains
    rods = {"jupiter": (LE15[0], L_JUP[1]), "mars": (LE35[0], L_MAR[1]), "saturn": (LE17[0], FP[0] + 2.5),
            "venus": (BP[1] - 2.5, LE70[1]), "mercury": (BP[1] - 2.5, FP[0] + 2.5)}
    for k in PLANET:
        xy = pos[k]
        g_drv, g_dvn, cd, lvl = cl[k]
        rot_dvn = mesh_rotation(g_drv, g_dvn, ang(O, xy), 0.0)
        a.add(f"{k}_wheel_{g_dvn.teeth}", at(gear(g_dvn, lvl, 5.0, rot_dvn), xy), group="trains",
              note=f"driven by the Earth's {g_drv.teeth}")
        mesh_note(f"{k}: Earth {g_drv.teeth} / {g_dvn.teeth}", g_drv, g_dvn, cd)
        g3, g4, cd2 = pair(*PLANET[k][1], M_PLANET)
        assert abs(cd - cd2) < 1e-9, (k, cd, cd2)                 # reverted: both pairs on one centre distance
        lo = LEVEL_OUT[k]
        a.add(f"{k}_pinion_{g3.teeth}", at(gear(g3, lo, 5.0, 0.0), xy), group="trains")
        rot_out = mesh_rotation(g3, g4, ang(xy, O), 0.0)
        out = gear(g4, lo, TUBE[k], rot_out, fit="sliding") - clamp_cut(TUBE[k], lo)
        a.add(f"{k}_output_{g4.teeth}", out, group="outputs",
              note=f"clamped on the Ø{TUBE[k]:g} tube: {k.capitalize()}'s setting clutch")
        mesh_note(f"{k}: {g3.teeth} / output {g4.teeth}", g3, g4, cd2)
        z0, z1 = rods[k]
        a.add(f"rod_{k}", at(parts.rod(5.0, z1 - z0, z0=z0), xy), material="steel", printed=False, group="trains")
        fixed(f"{k}_wheel_{g_dvn.teeth}", f"rod_{k}")
        fixed(f"{k}_pinion_{g3.teeth}", f"rod_{k}")
        fixed(f"{k}_output_{g4.teeth}", f"tube_{k}_{int(TUBE[k])}")
    rep["rods_mm"] = {k: round(z1 - z0, 1) for k, (z0, z1) in rods.items()}

    # ------------------------------------------------------------------ the year train and the 24:1
    rot_12y = mesh_rotation(g89, g12y, ang(O, pos["Y2"]), 0.0)
    a.add("Y2_pinion_12", at(gear(g12y, LE89, 5.0, rot_12y), pos["Y2"]), group="year")
    mesh_note("year 3: 12 / Earth 89", g12y, g89, cd89)
    g13, g97, cd97 = pair(*YEAR[1], M_YEAR)
    a.add("Y2_wheel_97", at(gear(g97, S2, 5.0, 0.0), pos["Y2"]), group="year")
    a.add("Y1_pinion_13", at(gear(g13, S2, 5.0, mesh_rotation(g97, g13, ang(pos["Y2"], pos["Y1"]), 0.0)), pos["Y1"]),
          group="year")
    mesh_note("year 2: 13 / 97", g13, g97, cd97)
    g15, g99, cd99 = pair(*YEAR[0], M_YEAR)
    a.add("Y1_wheel_99", at(gear(g99, S1, 5.0, 0.0), pos["Y1"]), group="year")
    a.add("D_pinion_15", at(gear(g15, S1, 5.0, mesh_rotation(g99, g15, ang(pos["Y1"], pos["D"]), 0.0)), pos["D"]),
          group="year", note="on the daily arbor D: 1 turn per mean day")
    mesh_note("year 1: 15 / 99", g15, g99, cd99)
    red2 = (S2[1] - FACE_MOTOR, S2[1])
    red1 = (S1[0], S1[0] + FACE_MOTOR)
    g12b, g72, cd72 = pair(*REDUCTION[1], M_MOTOR)
    a.add("D_wheel_72", at(gear(g72, red2, 5.0, 0.0), pos["D"]), group="drive")
    a.add("R1_pinion_12", at(gear(g12b, red2, 5.0, mesh_rotation(g72, g12b, ang(pos["D"], pos["R1"]), 0.0)), pos["R1"]),
          group="drive")
    mesh_note("reduction 2: 12 / 72", g12b, g72, cd72)
    g12a, g48, cd48 = pair(*REDUCTION[0], M_MOTOR)
    a.add("R1_wheel_48", at(gear(g48, red1, 5.0, 0.0), pos["R1"]), group="drive")
    mesh_note("reduction 1: 12 / 48", g12a, g48, cd48)
    rot_m = mesh_rotation(g48, g12a, ang(pos["R1"], pos["motor"]), 0.0)
    pin = spur_gear(g12a, red1[1] - red1[0]).moved(bd.Location((0, 0, red1[0])))
    pin += parts.disc(10.0, red1[0] - (RP[0] + MOTOR_BOSS[1] + E_MOTOR), z0=RP[0] + MOTOR_BOSS[1] + E_MOTOR)
    pin -= parts.disc(5.0 + parts.FITS.press, 50, z0=RP[0] - 10)
    pin += MM.d_key(MOTOR_FACE, RP[0] + MOTOR_BOSS[1] + E_MOTOR, red1[1])
    a.add("motor_pinion_12", at(pin.rotate(bd.Axis.Z, rot_m), pos["motor"]), group="drive",
          note="pressed on the motor's D-shaft; it comes out with the motor through the rear plate's hole (D16)")
    a.add("motor_nema17", at(MM.motor_body(MOTOR_FACE), pos["motor"]), material="black", printed=False, group="drive")
    a.add("motor_shaft", at(MM.shaft(MOTOR_FACE).rotate(bd.Axis.Z, rot_m), pos["motor"]), material="steel",
          printed=False, group="drive")
    a.add("motor_adapter", at(MM.adapter(RP[0], *MOTOR_BOSS), pos["motor"]), material="PETG", group="drive",
          note="motor adapter (D16): 2 x M3 x 8 into heat-set inserts in the rear plate")
    fixed("motor_shaft", "motor_pinion_12")
    fixed("motor_shaft", "motor_nema17")
    fixed("motor_shaft", "motor_adapter")
    fixed("motor_nema17", "motor_adapter")
    rear_rods = {"Y2": (RP[1] - 2.5, LE89[1]), "Y1": (RP[1] - 2.5, BP[0] + 2.5), "D": (RP[1] - 2.5, BP[0] + 2.5),
                 "R1": (RP[1] - 2.5, BP[0] + 2.5)}
    for k, (z0, z1) in rear_rods.items():
        a.add(f"rod_{k}", at(parts.rod(5.0, z1 - z0, z0=z0), pos[k]), material="steel", printed=False, group="year")
    rep["rods_mm"].update({k: round(z1 - z0, 1) for k, (z0, z1) in rear_rods.items()})
    for g_, r_ in (("Y2_pinion_12", "Y2"), ("Y2_wheel_97", "Y2"), ("Y1_pinion_13", "Y1"), ("Y1_wheel_99", "Y1"),
                   ("D_pinion_15", "D"), ("D_wheel_72", "D"), ("R1_pinion_12", "R1"), ("R1_wheel_48", "R1")):
        fixed(g_, f"rod_{r_}")

    # ------------------------------------------------------------------ plates, bearings, pillars
    def plate(lvl, centre_hole):
        p = parts.disc(2 * PLATE_R, lvl[1] - lvl[0], bore=centre_hole, z0=lvl[0])
        for an in PILLAR_ANGLES:
            p -= at(parts.disc(4.5, lvl[1] - lvl[0] + 2, z0=lvl[0] - 1), P(PILLAR_R, an))
        return p

    seats = []                                   # (plate, arbor, z0 of the bearing)

    def seat(pl, lvl, k, side, n=1):
        """n MR85ZZ for arbor k in a plate, from its front (+1) or rear (-1) face, and a through hole."""
        depth = brg.width * n
        z0 = lvl[1] - depth if side > 0 else lvl[0]
        cut = at(parts.disc(brg.od + parts.FITS.bearing_seat, depth + 0.02, z0=z0 - 0.01)
                 + parts.disc(6.2, lvl[1] - lvl[0] + 2, z0=lvl[0] - 1), pos[k])
        for i in range(n):
            seats.append((pl, k, z0 + i * brg.width))
        return cut

    def hole(lvl, k, d=7.0):
        return at(parts.disc(d, lvl[1] - lvl[0] + 2, z0=lvl[0] - 1), pos[k])

    fp = plate(FP, TUBE["saturn"] + parts.FITS.running) - seat("front_plate", FP, "saturn", -1) \
        - seat("front_plate", FP, "mercury", -1)
    fp += parts.disc(60.0, DIAL[0] - FP[1], bore=14.0, z0=FP[1])                      # the dial's boss
    p2 = plate(P2, TUBE["earth"] + parts.FITS.running) - hole(P2, "mercury")
    for k in ("jupiter", "mars", "saturn"):
        p2 -= seat("bridge_plate", P2, k, -1, n=2)
    mp = plate(MP, TUBE["fixed"] + parts.FITS.press) - seat("mid_plate", MP, "venus", +1) \
        - hole(MP, "mercury") - hole(MP, "Y2")
    bp = plate(BP, ARBOR + parts.FITS.press) - seat("back_plate", BP, "venus", +1) \
        - seat("back_plate", BP, "mercury", +1) - hole(BP, "Y2")
    for k in ("Y1", "D", "R1"):
        bp -= seat("back_plate", BP, k, -1)
    rp = plate(RP, 0.0)
    for k in ("Y2", "Y1", "D", "R1"):
        rp -= seat("rear_plate", RP, k, +1)
    rp -= at(parts.disc(22.5, RP[1] - RP[0] + 2, z0=RP[0] - 1) + MM.insert_holes(RP[0], RP[1] - RP[0]), pos["motor"])
    for nm, shp, note in (("front_plate", fp, "carries the Saturn tube, and the dial on its boss"),
                          ("bridge_plate", p2, "carries the Jupiter, Mars and Saturn arbors and steadies the Earth tube"),
                          ("mid_plate", mp, "holds the fixed Ø6 tube (the Moon's sun wheel)"),
                          ("back_plate", bp, "holds the fixed Ø3 arbor"),
                          ("rear_plate", rp, "the motor plugs in here (D16)")):
        a.add(nm, shp, material="PETG", group="plates", note=note)
    fixed("mid_plate", "tube_fixed_6")
    fixed("back_plate", "arbor_fixed_3")
    fixed("motor_adapter", "rear_plate")
    for i, (pl, k, z0) in enumerate(seats):
        nm = f"brg_{pl.split('_')[0]}_{k}" + (f"_{i}" if sum(1 for s in seats if s[0] == pl and s[1] == k) > 1 else "")
        a.add(nm, at(parts.bearing(brg, z0=z0), pos[k]), material="bearing", printed=False, group="plates")
        fixed(nm, pl)
        fixed(nm, f"rod_{k}")
    rep["bearings_MR85ZZ"] = len(seats)
    bays = [("a", P2[1], FP[0]), ("b", MP[1], P2[0]), ("c", BP[1], MP[0]), ("d", RP[1], BP[0])]
    for i, an in enumerate(PILLAR_ANGLES):
        xy = P(PILLAR_R, an)
        for tag, z0, z1 in bays:
            a.add(f"pillar_{tag}_{i}", at(parts.disc(10.0, z1 - z0, bore=4.5, z0=z0), xy), material="PETG",
                  group="plates")
        a.add(f"tie_rod_{i}", at(parts.rod(4.0, FP[1] + 3.2 - (RP[0] - 4.0), z0=RP[0] - 4.0), xy), material="steel",
              printed=False, group="plates", note="M4 threaded rod with nuts at both ends")
    rep["pillars_mm"] = {tag: round(z1 - z0, 1) for tag, z0, z1 in bays}

    # ------------------------------------------------------------------ dial and zodiac band (plain; lettering in part 2)
    a.add("dial", parts.disc(DIAL_D, DIAL[1] - DIAL[0], bore=TUBE["saturn"] + 0.6, z0=DIAL[0]), material="dial",
          group="front", note="plain in part 1: the rays, the lettering and the fixing come in part 2")
    fixed("dial", "front_plate")
    ring = parts.disc(BAND_D, DIAL[1] - DIAL[0], bore=DIAL_D, z0=DIAL[0])
    for q in range(4):
        wedge = bd.extrude(bd.Polygon((0, 0), (400, 0), (400, 400), (0, 400), align=None), amount=10).moved(
            bd.Location((0, 0, DIAL[0] - 1))).rotate(bd.Axis.Z, 90 * q)
        a.add(f"zodiac_band_{q}", ring & wedge, material="gold", group="front",
              note="one of four 90° segments (the band is larger than the bed); plain in part 1")
        fixed(f"zodiac_band_{q}", "dial")
    for q in range(4):
        fixed(f"zodiac_band_{q}", f"zodiac_band_{(q + 1) % 4}")

    # ------------------------------------------------------------------ arms and spheres
    def arm(k):
        z0, z1 = ARM[k]
        d = TUBE[k]
        hub = parts.disc(d + 5.0, z1 - z0, bore=d + parts.FITS.press, z0=z0)
        r = ORBIT[k]
        blade = bd.Box(r - d / 2 - 0.5, BLADE_W, BLADE_T, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)).moved(
            bd.Location((d / 2 + 0.5, 0, z0)))
        pad = parts.disc(SPHERE[k] + 1.0, BLADE_T, z0=z0).moved(bd.Location((r, 0, 0)))
        return (hub + blade + pad).rotate(bd.Axis.Z, lon[k])

    def ball(d, xy, z_base):
        s = bd.Sphere(d / 2).moved(bd.Location((0, 0, d / 2 - 0.3))) & bd.Box(
            d, d, d, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
        return at(s, xy, z_base)

    for k in ("saturn", "jupiter", "mars", "venus", "mercury"):
        a.add(f"arm_{k}", arm(k), material="black", group="arms", note="pressed on its tube")
        fixed(f"arm_{k}", f"tube_{k}_{int(TUBE[k])}")
        a.add(f"planet_{k}", ball(SPHERE[k], P(ORBIT[k], lon[k]), ARM[k][0] + BLADE_T), material="gold",
              group="arms", note=f"Ø{SPHERE[k]:g} gilt sphere [E: §14.2]")
        fixed(f"planet_{k}", f"arm_{k}")

    # ------------------------------------------------------------------ the Earth's drum and the Moon train
    A, C, Ep = moon_axes(lon["earth"])
    (zs, za), (zb, zc), (zd, zp) = MOON
    gS, ga, cdA = pair(zs, za, M_PLANET)
    gb, gc, cdB = pair(zb, zc, M_PLANET)
    gd, gp, cdC = pair(zd, zp, M_PLANET)
    a.add("moon_sun_wheel_48", gear(gS, ST1, TUBE["fixed"], 0.0), group="moon",
          note="fixed: pressed on the Ø6 tube that the mid plate holds still")
    fixed("moon_sun_wheel_48", "tube_fixed_6")
    run2 = 2.0 + parts.FITS.running
    rot_a = mesh_rotation(gS, ga, ang(O, A), 0.0)
    comp1 = spur_gear(ga, FACE_MOON).rotate(bd.Axis.Z, rot_a).moved(bd.Location((0, 0, ST1[0]))) \
        + spur_gear(gb, FACE_MOON).moved(bd.Location((0, 0, ST2[0]))) \
        + parts.disc(2 * ga.root_radius - 0.5, ST2[0] - ST1[1], z0=ST1[1])
    comp1 -= parts.disc(run2, 40, z0=ST1[0] - 5)
    a.add("moon_compound_23_31", at(comp1, A), group="moon", note="turns on a Ø2 pin in the drum")
    rot_c = mesh_rotation(gb, gc, ang(A, C), 0.0)
    comp2 = spur_gear(gc, FACE_MOON).rotate(bd.Axis.Z, rot_c).moved(bd.Location((0, 0, ST2[0]))) \
        + spur_gear(gd, FACE_MOON).moved(bd.Location((0, 0, ST3[0]))) \
        + parts.disc(2 * gc.root_radius - 0.5, ST3[0] - ST2[1], z0=ST2[1])
    comp2 -= parts.disc(run2, 40, z0=ST2[0] - 5)
    a.add("moon_compound_17_39", at(comp2, C), group="moon")
    rot_p = mesh_rotation(gd, gp, ang(C, Ep), 0.0)
    a.add("moon_pinion_12", at(gear(gp, ST3, 2.0, rot_p), Ep), group="moon",
          note="pressed on the Moon arbor, at the Earth")
    for label, g1, g2, cd in (("Moon 1: fixed 48 / 23", gS, ga, cdA), ("Moon 2: 31 / 17", gb, gc, cdB),
                              ("Moon 3: 39 / 12", gd, gp, cdC)):
        mesh_note(label, g1, g2, cd)
    drum = parts.disc(2 * DRUM_R, DRUM_BACK[1] - DRUM_BACK[0], z0=DRUM_BACK[0])
    drum += parts.disc(2 * DRUM_R, COVER[0] - DRUM_BACK[1], bore=2 * (DRUM_R - DRUM_WALL), z0=DRUM_BACK[1])
    drum += parts.disc(13.0, DRUM_HUB[1] - DRUM_HUB[0], z0=DRUM_HUB[0])
    drum -= parts.disc(TUBE["earth"] + parts.FITS.press, 10, z0=DRUM_BACK[0] - 1)
    for xy in (A, C):
        drum -= at(parts.disc(2.0 + parts.FITS.press, 5, z0=DRUM_BACK[0] + 0.5), xy)
    drum -= at(parts.disc(run2, 5, z0=DRUM_BACK[0] + 0.5), Ep)
    a.add("earth_drum", drum, material="black", group="drum", print_up=(0, 0, 1),
          note="the Ø100 raised central disc: pressed on the Earth tube, it carries the Moon train and the Earth")
    fixed("earth_drum", "tube_earth_7")
    cover = parts.disc(2 * DRUM_R, COVER[1] - COVER[0], bore=TUBE["venus"] + 0.6, z0=COVER[0])
    cover -= at(parts.disc(run2, 5, z0=COVER[0] - 1), Ep)
    for xy in (A, C):
        cover -= at(parts.disc(2.0 + parts.FITS.sliding, 1.0, z0=COVER[0] - 0.01), xy)
    a.add("drum_cover", cover, material="black", group="cover", note="the drum's face; the pins seat in it")
    fixed("drum_cover", "earth_drum")
    for nm, xy in (("moon_pin_A", A), ("moon_pin_C", C)):
        a.add(nm, at(parts.rod(2.0, COVER[0] + 0.9 - (DRUM_BACK[0] + 0.5), z0=DRUM_BACK[0] + 0.5), xy), material="steel",
              printed=False, group="moon")
        fixed(nm, "earth_drum")
        fixed(nm, "drum_cover")
    z_arm = (COVER[1] + 0.5, COVER[1] + 0.5 + BLADE_T)
    a.add("moon_arbor", at(parts.rod(2.0, z_arm[1] + 1.5 - (DRUM_BACK[0] + 0.5), z0=DRUM_BACK[0] + 0.5), Ep),
          material="steel", printed=False, group="moon", note="Ø2: runs in the drum and its cover; the Earth sits on its tip")
    fixed("moon_arbor", "moon_pinion_12")
    moon_dir = lon["earth"] + 180.0 + moon_elongation       # the Sun is at longitude + 180° seen from the Earth
    marm = parts.disc(5.0, BLADE_T, bore=2.0 + parts.FITS.press, z0=z_arm[0]) + bd.Box(
        MOON_ARM - 1.0, 1.6, BLADE_T, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)).moved(
        bd.Location((1.0, 0, z_arm[0]))) + parts.disc(SPHERE["moon"] + 0.8, BLADE_T, z0=z_arm[0]).moved(
        bd.Location((MOON_ARM, 0, 0)))
    a.add("moon_arm", at(marm.rotate(bd.Axis.Z, moon_dir), Ep), material="black", group="arms",
          note="a friction fit on the Moon arbor: the Moon's setting clutch, 9-12 N·mm (docs/gear-trains.md §8)")
    fixed("moon_arm", "moon_arbor")
    mxy = (Ep[0] + MOON_ARM * math.cos(math.radians(moon_dir)), Ep[1] + MOON_ARM * math.sin(math.radians(moon_dir)))
    a.add("moon", ball(SPHERE["moon"], mxy, z_arm[1]), material="silver", group="arms")
    fixed("moon", "moon_arm")
    earth = ball(SPHERE["earth"], (0, 0), z_arm[1] + 0.5) - parts.disc(2.0 + parts.FITS.press, 1.2, z0=z_arm[1] + 0.2)
    a.add("planet_earth", at(earth, Ep), material="gold", group="arms", note="Ø5 gilt sphere on the Moon arbor's tip")
    fixed("planet_earth", "moon_arbor")

    # ------------------------------------------------------------------ the Sun
    sun = parts.disc(SUN_D, SUN[1] - SUN[0], z0=SUN[0]) + (bd.Sphere(SUN_BALL / 2).moved(bd.Location((0, 0, SUN[1]))) & bd.Box(
        SUN_BALL, SUN_BALL, SUN_BALL, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((0, 0, SUN[1]))))
    sun -= parts.disc(ARBOR + parts.FITS.press, 3.0, z0=SUN[0] - 1)
    a.add("sun", sun, material="gold", group="arms", note="Ø18 gilt sunburst (plain here) with a Ø10 dome, on the fixed arbor")
    fixed("sun", "arbor_fixed_3")

    rep["positions"] = {k: (round(v[0], 2), round(v[1], 2)) for k, v in pos.items()}
    rep["moon_pins"] = {"A": A, "C": C, "E": Ep}
    rep["levels"] = {"dial": DIAL, "front_plate": FP, "saturn_out": L_SAT, "jupiter_out": L_JUP, "mars_out": L_MAR,
                     "bridge_plate": P2, "E15": LE15, "E17": LE17, "E35": LE35, "E135": LE135, "E70": LE70,
                     "E89": LE89, "mid_plate": MP, "venus_out": L_VEN, "mercury_out": L_MER, "back_plate": BP,
                     "S2": S2, "S1": S1, "rear_plate": RP, "motor_back": MOTOR_FACE - MM.NEMA17["length"]}
    rep["sense"] = senses()
    rep["ratios"] = {k: str(v) for k, v in ratios().items()}
    rep["shown"] = {"longitudes": lon, "moon_elongation_deg": round(moon_elongation, 1)}
    return a, rep


def check(a: Assembly, data: dict) -> dict:
    env = a.envelope()
    return {
        "interference": [{"a": x, "b": y, "volume_mm3": round(v, 3)} for x, y, v in a.interference()],
        "bed_fit_single": [r for r in a.bed_fit(BED_SINGLE) if not r["fits"]],
        "bed_fit_dual": [r for r in a.bed_fit(BED_DUAL) if not r["fits"]],
        "envelope": {"x": [round(env.min.X, 1), round(env.max.X, 1)], "y": [round(env.min.Y, 1), round(env.max.Y, 1)],
                     "z": [round(env.min.Z, 1), round(env.max.Z, 1)]},
        "parts": len(a.items),
        "printed": len([i for i in a.items if i.printed]),
        "bought": len([i for i in a.items if not i.printed]),
        **data,
    }


def renders(a: Assembly, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    a.render(out / "m5_front.png", elev=0, azim=-90, up="y", title="M5 planetary dial, front (30 Oct 2026, 09:08 UT)",
             tolerance=0.2, size=(8, 8))
    a.render(out / "m5_three_quarter.png", elev=18, azim=-125, up="y", title="M5, three-quarter (plates and dial hidden)",
             hide=("plates", "front"), tolerance=0.2)
    a.render(out / "m5_rear.png", elev=15, azim=55, up="y", title="M5, rear three-quarter (plates hidden)",
             hide=("plates", "front"), tolerance=0.2)
    a.render(out / "m5_drum.png", elev=0, azim=-90, up="y", title="M5, the Moon train inside the Earth's drum (drum hidden)",
             hide=("plates", "front", "arms", "cover", "drum", "trains", "outputs", "cluster", "year", "drive", "stack"),
             tolerance=0.05, size=(7, 7))
    a.render(out / "m5_side.png", elev=0, azim=0, up="y", title="M5, side (dial at the left; plates shown)",
             hide=("front",), tolerance=0.2)


def main(out_dir="export/m5_planets"):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    a, data = build()
    res = check(a, data)
    (out / "m5_planets.json").write_text(json.dumps(res, indent=2, default=str))
    print(json.dumps({k: res[k] for k in ("interference", "bed_fit_single", "envelope", "parts", "printed", "bought")},
                     indent=2))
    renders(a, out)
    write_dae(a, out / "m5_planets.dae")
    return a, res


if __name__ == "__main__":
    main(*sys.argv[1:])
