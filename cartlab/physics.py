"""Closed-form cart physics used by the checks.

Every function states its formula. Units: mm, kg, N, degrees, unless named.
Sources: film-cart-design skill sections 5 and 10; cart-engineering-basics.md.
"""
from __future__ import annotations

import math

G = 9.81
STEEL_DENSITY = 7.85e-6  # kg/mm^3
ALUMINIUM_DENSITY = 2.70e-6  # kg/mm^3


def shs_area(a: float, t: float) -> float:
    """Square hollow section area in mm^2, corner radii ro = 2t, ri = t.

    A = a^2 - (a - 2t)^2 - (4 - pi)(ro^2 - ri^2). 25x25x1.5 gives 135.2 mm^2 = 1.06 kg/m.
    """
    ro, ri = 2 * t, t
    return a * a - (a - 2 * t) ** 2 - (4 - math.pi) * (ro * ro - ri * ri)


def kg_per_m(section: dict) -> float:
    """Mass per metre for a section dict: {kind: shs|flat|solid|round, ...}."""
    kind = section.get("kind", "shs")
    dens = ALUMINIUM_DENSITY if section.get("material") == "aluminium" else STEEL_DENSITY
    if kind == "shs":
        area = shs_area(section["a"], section["t"])
    elif kind == "flat":
        area = section["h"] * section["t"]
    elif kind == "solid":
        area = section["a"] ** 2
    elif kind == "round":
        d, t = section["d"], section["t"]
        area = math.pi / 4 * (d * d - (d - 2 * t) ** 2)
    else:
        raise ValueError(f"unknown section kind {kind}")
    return area * dens * 1000.0


def step_force_ratio(h: float, d: float) -> float:
    """Force to climb a step, as a fraction of the wheel load: F/W = sqrt(h(2R - h)) / (R - h)."""
    r = d / 2
    if h >= r:
        return math.inf
    return math.sqrt(h * (2 * r - h)) / (r - h)


def ramp_force(mass_kg: float, angle_deg: float, c: float = 0.015) -> float:
    """Force to push up (or hold back) a ramp: F = m g (sin a + c cos a)."""
    a = math.radians(angle_deg)
    return mass_kg * G * (math.sin(a) + c * math.cos(a))


def tip_angle(b: float, h: float) -> float:
    """Static tip angle in degrees: tan(theta) = b / h."""
    return math.degrees(math.atan2(b, h))


def drop_factor(h: float, deflection: float) -> float:
    """Impact factor for a drop h onto a spring of static deflection d: n = 1 + sqrt(1 + 2h/d)."""
    return 1 + math.sqrt(1 + 2 * h / deflection)


def caster_load(total_kg: float, n: int, s: float) -> float:
    """Design load per caster: (cart + load) / (n - 1) x S (three-wheel rule)."""
    return total_kg / (n - 1) * s


def swivel_envelope(offset: float, d: float, w: float) -> float:
    """Swivel sweep radius about the kingpin: R = sqrt((s + D/2)^2 + (w/2)^2)."""
    return math.sqrt((offset + d / 2) ** 2 + (w / 2) ** 2)


def slope_deg(percent: float) -> float:
    """Convert a test-table slope in percent to degrees."""
    return math.degrees(math.atan(percent / 100))
