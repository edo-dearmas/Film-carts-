"""Formula checks against the worked numbers in the film-cart-design skill (section 5)."""
import math

from cartlab import physics as ph


def test_shs_25x25x1_5_mass():
    assert abs(ph.kg_per_m({"kind": "shs", "a": 25, "t": 1.5}) - 1.06) < 0.01


def test_step_ratios_match_skill():
    # F/W 0.2 / 0.3 / 0.5 at h/D 1 / 2 / 5.3 %
    assert abs(ph.step_force_ratio(2.5, 250) - 0.2) < 0.01
    assert abs(ph.step_force_ratio(5.0, 250) - 0.29) < 0.02
    assert abs(ph.step_force_ratio(13.25, 250) - 0.5) < 0.02


def test_cable_hit_example():
    # 220 kg, 250 wheel, 20 mm cable: ~700 N on the loaded front pair
    f = ph.step_force_ratio(20, 250) * 220 * ph.G / 2
    assert 680 < f < 720


def test_tip_example_cart():
    # track 444, CoG 750: 16.5 deg sideways
    assert abs(ph.tip_angle(222, 750) - 16.5) < 0.1


def test_ramp_per_degree():
    # ~38 N per degree at 220 kg (frictionless part)
    assert abs(ph.ramp_force(220, 1, c=0) - 37.7) < 0.5


def test_drop_factor():
    assert abs(ph.drop_factor(50, 8) - 4.67) < 0.02


def test_iso_slopes():
    assert abs(ph.slope_deg(23) - 13.0) < 0.05
    assert abs(ph.slope_deg(27) - 15.1) < 0.05
