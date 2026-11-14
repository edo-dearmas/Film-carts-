"""Parametric 4x4 flag-cart generator.

Builds a list of members (axis-aligned boxes with a mass) from a concept config.
Coordinates: x along the length from the push face (mouth) = 0, y across from side A = 0,
z up from the ground (AGL). All in mm.

It is a design-stage model: square-cornered boxes, masses from section tables, no welds,
no fasteners. Calibrate it against a cart of known tare (known_tare_kg) before trusting a
weight to better than ~10 %.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .physics import ALUMINIUM_DENSITY, STEEL_DENSITY, kg_per_m


@dataclass
class Member:
    name: str
    group: str
    box: tuple  # (x0, y0, z0, x1, y1, z1)
    mass: float

    @property
    def cog(self):
        x0, y0, z0, x1, y1, z1 = self.box
        return ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)


@dataclass
class Cart:
    name: str
    members: list = field(default_factory=list)
    payload: list = field(default_factory=list)  # (name, mass, (x, y, z))
    dims: dict = field(default_factory=dict)

    @property
    def tare(self) -> float:
        return sum(m.mass for m in self.members)

    @property
    def payload_mass(self) -> float:
        return sum(p[1] for p in self.payload)

    def cog(self, laden: bool = True):
        items = [(m.mass, m.cog) for m in self.members]
        if laden:
            items += [(p[1], p[2]) for p in self.payload]
        mt = sum(i[0] for i in items)
        return tuple(sum(i[0] * i[1][k] for i in items) / mt for k in range(3))

    def by_group(self) -> dict:
        out: dict = {}
        for m in self.members:
            out[m.group] = out.get(m.group, 0.0) + m.mass
        return out


def _bar(name, group, sec, p0, p1, cross):
    """A straight member from p0 to p1 (axis-aligned) with square-ish cross-section size `cross`."""
    (x0, y0, z0), (x1, y1, z1) = p0, p1
    length = abs(x1 - x0) + abs(y1 - y0) + abs(z1 - z0)
    cy, cz = cross
    if abs(x1 - x0) > 0:
        box = (min(x0, x1), y0, z0, max(x0, x1), y0 + cy, z0 + cz)
    elif abs(y1 - y0) > 0:
        box = (x0, min(y0, y1), z0, x0 + cy, max(y0, y1), z0 + cz)
    else:
        box = (x0, y0, min(z0, z1), x0 + cy, y0 + cz, max(z0, z1))
    return Member(name, group, box, length / 1000.0 * kg_per_m(sec))


def _sheet(name, group, box, area_mm2, t, material="steel"):
    dens = ALUMINIUM_DENSITY if material == "aluminium" else STEEL_DENSITY
    return Member(name, group, box, area_mm2 * t * dens)


def _cross(sec):
    if sec.get("kind") == "flat":
        return (sec["t"], sec["h"])
    if sec.get("kind") == "round":
        return (sec["d"], sec["d"])
    return (sec["a"], sec["a"])


def build(cfg: dict) -> Cart:
    f = cfg["frame"]
    L, W = f["length"], f["width"]
    zb, zt, zf = f["bottom_agl"], f["top_agl"], f["floor_agl"]
    tube = f["tube"]
    a = tube["a"]
    cart = Cart(cfg.get("name", "concept"))
    M = cart.members

    # Under-frame: two longs, two ends, two axle bars that carry the caster plates.
    cs = cfg["casters"]
    wb = cs["wheelbase"]
    x_axle = ((L - wb) / 2, (L + wb) / 2)
    for y in (0, W - a):
        M.append(_bar("under-frame long", "frame", tube, (0, y, zb), (L, y, zb), (a, a)))
    for x in (0, L - a):
        M.append(_bar("under-frame end", "frame", tube, (x, 0, zb), (x, W, zb), (a, a)))
    ab = cs.get("axle_bar", tube)
    abx, abz = _cross(ab) if ab.get("kind") != "flat" else (ab["h"], ab["t"])
    for x in x_axle:
        M.append(_bar("axle bar", "frame", ab, (x - abx / 2, 0, zb), (x - abx / 2, W, zb), (abx, abz)))

    # Posts and top frame.
    for x in (0, L - a):
        for y in (0, W - a):
            M.append(_bar("post", "frame", tube, (x, y, zb + a), (x, y, zt), (a, a)))
    for y in (0, W - a):
        M.append(_bar("top long", "frame", tube, (0, y, zt - a), (L, y, zt - a), (a, a)))
    for x in (0, L - a):
        M.append(_bar("top end", "frame", tube, (x, 0, zt - a), (x, W, zt - a), (a, a)))

    # Side rails and far-end crossbars.
    r = cfg.get("rails", {})
    rsec = r.get("section", tube)
    cy, cz = _cross(rsec)
    for h in r.get("heights_above_floor", []):
        z = zf + h
        for y in (0, W - cy):
            M.append(_bar("side rail", "rails", rsec, (0, y, z), (L, y, z), (cy, cz)))
        if r.get("far_end", True):
            M.append(_bar("far crossbar", "rails", rsec, (L - cy, 0, z), (L - cy, W, z), (cy, cz)))

    # Dividers at the mouth, floor to top frame, centred.
    d = cfg.get("dividers", {})
    n = int(d.get("count", 0))
    if n:
        dsec = d.get("section", {"kind": "shs", "a": 16, "t": 1.5})
        da = _cross(dsec)[0]
        pitch = d.get("pitch", 57)
        y0 = W / 2 - pitch * (n - 1) / 2 - da / 2
        for i in range(n):
            y = y0 + i * pitch
            M.append(_bar("divider bar", "dividers", dsec, (a, y, zf), (a, y, zt - a), (da, da)))
            if d.get("mid_bars"):
                zm = zf + d.get("mid_bar_height", r.get("heights_above_floor", [0, 800])[-1])
                M.append(_bar("divider mid bar", "dividers", dsec, (a, y, zm), (L - a, y, zm), (da, da)))
            if d.get("floor_strips"):
                M.append(_bar("floor strip", "dividers", {"kind": "flat", "h": 12, "t": 3}, (0, y, zf), (L, y, zf), (12, 3)))

    # Tray with rims on both long sides and the far end.
    tr = cfg.get("tray", {"t": 2.0, "rim": 50})
    area = L * W + 2 * L * tr["rim"] + W * tr["rim"]
    M.append(_sheet("tray", "sheet", (0, 0, zf - tr["t"], L, W, zf), area, tr["t"]))

    # Top pan.
    p = cfg.get("top_pan")
    if p:
        pl, pw, lip = p["length"], p["width"], p["lip"]
        area = pl * pw + 2 * (pl + pw) * lip
        ztop = p.get("top_agl", zt + lip)
        x0 = (L - pl) / 2
        y0 = (W - pw) / 2
        M.append(_sheet("top pan", "sheet", (x0, y0, ztop - lip, x0 + pl, y0 + pw, ztop), area, p["t"], p.get("material", "steel")))

    # Casters, handles, extras.
    tw = cs.get("track", W - 100)
    for x in x_axle:
        for y in ((W - tw) / 2, (W + tw) / 2):
            dwh = cs["wheel_d"]
            M.append(Member("caster", "casters", (x - dwh / 2, y - 40, 0, x + dwh / 2, y + 40, zb), cs["mass_each_kg"]))
    h = cfg.get("handles", {})
    if h.get("mass_kg"):
        M.append(Member("handles", "handles", (-h.get("reach", 60), 0, 1000, 0, W, 1250), h["mass_kg"]))
    for e in cfg.get("extras", []):
        z = e.get("z_agl", zf + 100)
        M.append(Member(e["name"], "extras", (0, 0, z - 10, L, W, z + 10), e["mass_kg"]))

    for pl_ in cfg.get("payload", []):
        cart.payload.append((pl_["name"], pl_["mass_kg"], (L / 2, W / 2, zf + pl_["z_above_floor"])))

    # Overall dimensions.
    reach = h.get("reach", 0)
    pins = cfg.get("pins", {"orientation": "forward", "projection": 110})
    pin_out = pins.get("projection", 0) if pins.get("orientation", "forward") == "forward" else 0
    far = cfg.get("far_reach", 0)
    top = max(zt, (p or {}).get("top_agl", zt))
    if pins.get("orientation") == "up":
        top = max(top, zf + pins.get("flag_height", 1219) + pins.get("projection", 200))
    cart.dims = {
        "length_overall": L + reach + far,
        "length_loaded": L + far + max(reach, pin_out),
        "width_overall": cfg.get("width_overall", W),
        "height_overall": top,
        "floor_agl": zf,
        "track": tw,
        "wheelbase": wb,
    }
    return cart
