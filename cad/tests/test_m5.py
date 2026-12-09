"""M5 part 1, the planetarium (docs/m5-design.md §15): fit, the spec's trains, meshes, senses, the Moon's
train turning inside the drum, the arms' planes, the motor's withdrawal."""
import math
from fractions import Fraction
from pathlib import Path

import pytest
import yaml

bd = pytest.importorskip("build123d")

from cad.modules.m5_planets import mechanism as M

SPEC = yaml.safe_load((Path(__file__).resolve().parents[2] / "spec" / "clock.yaml").read_text())
TRAINS = {t["id"]: t for t in SPEC["trains"]}


@pytest.fixture(scope="module")
def built():
    a, data = M.build()
    return a, M.check(a, data)


def test_no_interference_and_everything_fits_the_bed(built):
    a, r = built
    assert r["interference"] == []
    assert r["bed_fit_single"] == [] and r["bed_fit_dual"] == []


def test_the_trains_are_the_spec_trains():
    as_lists = lambda st: [list(p) for p in st]
    assert as_lists(M.YEAR) == TRAINS["M5.earth"]["stages"]
    for k, st in M.PLANET.items():
        assert as_lists(st) == TRAINS[f"M5.{k}"]["stages"], k
        assert TRAINS[f"M5.{k}"]["gear_module"] == M.M_PLANET
    assert as_lists(M.MOON) == TRAINS["M5.moon_arm"]["stages"]
    assert TRAINS["M5.moon_arm"]["face_width_mm"] == M.FACE_MOON
    assert TRAINS["M5.earth"]["face_width_mm"] == M.FACE_YEAR
    # the three-mesh Moon train has exactly the ratio accepted in Phase 1 (78/23 x 62/17)
    assert M.ratios()["moon_turns_per_earth_turn_relative"] == Fraction(78, 23) * Fraction(62, 17)
    assert M.ratios()["motor_turns_per_daily_turn"] == 24


def test_every_planet_pair_is_reverted():
    # both meshes of a planet share one centre distance, so its tube is coaxial with the Earth's
    for k, (p1, p2) in M.PLANET.items():
        assert sum(p1) == sum(p2), k


def test_every_mesh_is_engaged(built):
    """Pull each driven wheel 0.4 mm towards its driver: it must collide (no gap where a mesh is meant)."""
    a, r = built
    pos = dict(r["positions"])
    pos["O"] = (0.0, 0.0)
    pos.update({f"moon_{k}": v for k, v in r["moon_pins"].items()})
    checks = [("earth_cluster_front", "jupiter_wheel_56", "O", "jupiter"), ("jupiter_pinion_17", "jupiter_output_54", "jupiter", "O"),
              ("earth_cluster_front", "saturn_wheel_75", "O", "saturn"), ("saturn_pinion_12", "saturn_output_80", "saturn", "O"),
              ("earth_cluster_front", "mars_wheel_48", "O", "mars"), ("mars_pinion_35", "mars_output_48", "mars", "O"),
              ("earth_cluster_front", "mercury_wheel_67", "O", "mercury"), ("mercury_pinion_136", "mercury_output_66", "mercury", "O"),
              ("earth_cluster_rear", "venus_wheel_63", "O", "venus"), ("venus_pinion_79", "venus_output_54", "venus", "O"),
              ("earth_cluster_rear", "Y2_pinion_12", "O", "Y2"), ("Y2_wheel_97", "Y1_pinion_13", "Y2", "Y1"),
              ("Y1_wheel_99", "D_pinion_15", "Y1", "D"), ("D_wheel_72", "R1_pinion_12", "D", "R1"),
              ("R1_wheel_48", "motor_pinion_12", "R1", "motor"),
              ("moon_sun_wheel_48", "moon_compound_23_31", "O", "moon_A"),
              ("moon_compound_23_31", "moon_compound_17_39", "moon_A", "moon_C"),
              ("moon_compound_17_39", "moon_pinion_12", "moon_C", "moon_E")]
    for drv, dvn, p1, p2 in checks:
        (x1, y1), (x2, y2) = pos[p1], pos[p2]
        d = math.hypot(x2 - x1, y2 - y1)
        moved = a[dvn].shape.moved(bd.Location((-(x2 - x1) / d * 0.4, -(y2 - y1) / d * 0.4, 0)))
        assert (a[drv].shape & moved).volume > 0.03, (drv, dvn)


def test_senses():
    s = M.senses()
    for k in M.PLANET:
        assert s[k] == s["earth"], k           # every planet turns with the Earth
    assert s["moon_relative_to_earth"] == +1   # and the Moon runs forwards round it (docs/m5-design.md §3)


def test_the_moon_train_turns_forwards_when_the_drum_turns(built):
    """Turn the drum by Δ. In the drum's frame the fixed wheel turns -Δ, so the first compound turns
    +Δ·48/23, the second -Δ·(48/23)(31/17), and the pinion +Δ·12.37: the Moon gains on the Earth. With
    those turns the three meshes stay clear; with the Moon turning backwards the last one clashes."""
    a, r = built
    A, C, E = (r["moon_pins"][k] for k in "ACE")
    d = 7.0
    k1 = 48 / 23
    k2 = k1 * 31 / 17
    k3 = k2 * 39 / 12
    assert k3 == pytest.approx(12.3683, abs=1e-4)
    Z = bd.Axis.Z

    def carried(name, xy, own):                 # carried round by the drum, then turned about its own pin
        s = a[name].shape.rotate(Z, d)
        c, sn = math.cos(math.radians(d)), math.sin(math.radians(d))
        nx, ny = xy[0] * c - xy[1] * sn, xy[0] * sn + xy[1] * c
        return s.rotate(bd.Axis((nx, ny, 0), (0, 0, 1)), own)
    sun = a["moon_sun_wheel_48"].shape
    c1 = carried("moon_compound_23_31", A, +d * k1)
    c2 = carried("moon_compound_17_39", C, -d * k2)
    p_fwd = carried("moon_pinion_12", E, +d * k3)
    p_back = carried("moon_pinion_12", E, -d * k3)
    assert (sun & c1).volume < 1e-3
    assert (c1 & c2).volume < 1e-3
    assert (c2 & p_fwd).volume < 1e-3
    assert (c2 & p_back).volume > 0.03


def test_arms_never_touch(built):
    """Each arm, with its sphere, against every other turning body, at 24 relative angles."""
    a, _ = built
    Z = bd.Axis.Z
    body = lambda *names: bd.Compound([a[n].shape for n in names])
    groups = {k: body(f"arm_{k}", f"planet_{k}") for k in ("mercury", "venus", "mars", "jupiter", "saturn")}
    groups["earth"] = body("earth_drum", "drum_cover", "moon_arm", "moon", "planet_earth")
    still = body("sun", "dial")
    names = list(groups)
    for i, ki in enumerate(names):
        for step in range(24):
            turned = groups[ki].rotate(Z, 15.0 * step)
            assert (turned & still).volume < 1e-3, (ki, "sun/dial", step)
            for kj in names[i + 1:]:
                assert (turned & groups[kj]).volume < 1e-3, (ki, kj, step)


def test_the_moon_sweeps_clear_of_venus(built):
    # the Moon's circle round the Earth (42.5 - 8 - its radius) stays outside Venus's sphere (25 + its radius)
    assert M.ORBIT["earth"] - M.MOON_ARM - M.SPHERE["moon"] / 2 > M.ORBIT["venus"] + M.SPHERE["venus"] / 2 + 3.0
    assert M.ORBIT["earth"] + M.MOON_ARM + M.SPHERE["moon"] / 2 < M.ORBIT["mars"] - M.SPHERE["mars"] / 2 - 3.0


def test_tube_stack_is_within_d4(built):
    # seven tubes, OD 4 ... 10, on a Ø3 arbor: D4's limit, each nesting with 0.10 mm clearance
    ods = sorted(M.TUBE.values())
    assert ods == [4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]
    assert M.ARBOR == 3.0


def test_motor_withdraws_through_the_rear_plate(built):
    a, r = built
    bb = a["motor_pinion_12"].shape.bounding_box()
    assert max(bb.size.X, bb.size.Y) < 22.5                       # the pinion passes the plate's Ø22.5 hole
    mx, my = r["positions"]["motor"]
    out = bd.Compound([a[n].shape for n in ("motor_pinion_12", "motor_shaft", "motor_adapter", "motor_nema17")])
    for dz in (5.0, 15.0, 30.0):
        moved = out.moved(bd.Location((0, 0, -dz)))
        for n in ("rear_plate", "R1_wheel_48", "D_pinion_15", "Y1_wheel_99", "rod_R1", "rod_D"):
            assert (moved & a[n].shape).volume < 1e-3, (n, dz)


def test_depth(built):
    _, r = built
    assert r["envelope"]["z"][0] >= -170.0       # behind the dial face, motor included
    assert r["envelope"]["z"][1] <= 50.0         # in front of it
