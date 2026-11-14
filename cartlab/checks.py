"""Automatic checks for a generated cart: envelope, stability, casters, ramp, step, proportions, tare.

Each check returns rows: (group, check, value, limit, result, note).
Results: PASS, MARGINAL, FAIL, INFO.
"""
from __future__ import annotations

import math

from . import physics as ph
from .data import table


def _grade(spare: float, marginal: float) -> str:
    if spare < 0:
        return "FAIL"
    if spare < marginal:
        return "MARGINAL"
    return "PASS"


def envelope(cart, cfg) -> list:
    d = cart.dims
    rows = []
    for v in table("vans"):
        spare = v["door_height_mm"] - d["height_overall"]
        res = "FAIL" if spare < 0 else ("MARGINAL" if spare < 50 else "PASS")
        rows.append(("van", f"{v['model']} rear door, upright", f"{d['height_overall']:.0f} high",
                     f"{v['door_height_mm']:.0f} door", res,
                     f"{spare:+.0f} spare (rule: >= 50)"))
    for lft in table("lifts"):
        sl = lft["car_depth_mm"] - d["length_loaded"]
        sw = lft["car_width_mm"] - d["width_overall"]
        sd = lft["door_clear_mm"] - d["width_overall"]
        worst = min(sl, sw, sd)
        rows.append(("lift", lft["name"], f"{d['length_loaded']:.0f} x {d['width_overall']:.0f} loaded",
                     f"{lft['car_depth_mm']:.0f} x {lft['car_width_mm']:.0f}, door {lft['door_clear_mm']:.0f}",
                     _grade(worst, 10), f"length {sl:+.0f}, width {sw:+.0f}, door {sd:+.0f}; turning doesn't help"))
    for dr in table("doors"):
        s = dr["clear_width_mm"] - d["width_overall"]
        rows.append(("door", dr["name"], f"{d['width_overall']:.0f} wide", f"{dr['clear_width_mm']:.0f} clear",
                     _grade(s, 20), f"{s:+.0f} spare; handles and caster swing decide the marginal cases"))
    return rows


def stability(cart, cfg) -> list:
    rows = []
    cs = cfg["casters"]
    off = cs.get("swivel_offset", 0)
    b_lat = cart.dims["track"] / 2
    b_lat_trail = b_lat - off / 2
    b_long = cart.dims["wheelbase"] / 2
    for laden in (False, True):
        _, _, h = cart.cog(laden)
        tag = "laden" if laden else "unladen"
        lat = ph.tip_angle(b_lat, h)
        lat_t = ph.tip_angle(b_lat_trail, h)
        lon = ph.tip_angle(b_long, h)
        lim_lat = ph.slope_deg(23)          # ISO 22915-16 lateral, unladen and spread load
        lim_lon = ph.slope_deg(27 if laden else 36)
        rows.append(("stability", f"lateral tip, {tag}", f"{lat:.1f} deg (CoG {h:.0f})", f">= {lim_lat:.1f} deg",
                     _grade(lat - lim_lat, 1.0), "swivels straight"))
        rows.append(("stability", f"lateral tip, {tag}, swivels trailing in", f"{lat_t:.1f} deg", f">= {lim_lat:.1f} deg",
                     _grade(lat_t - lim_lat, 1.0), f"swivel offset {off:.0f}"))
        rows.append(("stability", f"longitudinal tip, {tag}", f"{lon:.1f} deg", f">= {lim_lon:.1f} deg",
                     _grade(lon - lim_lon, 1.0), "CoG assumed mid-wheelbase"))
    return rows


def casters(cart, cfg) -> list:
    cs = cfg["casters"]
    total = cart.tare + cart.payload_mass
    rows = []
    for s, where in ((1.5, "smooth floors"), (2.0, "seams and thresholds"), (2.5, "truck-deck transfers")):
        need = ph.caster_load(total, cs["n"], s)
        rows.append(("casters", f"load per caster, S {s} ({where})", f"{need:.0f} kg", f"{cs['rating_kg']:.0f} kg rated",
                     _grade(cs["rating_kg"] - need, 1e-9), f"{total:.0f} kg total over {cs['n']} casters, three-wheel rule"))
    dwh = cs["wheel_d"]
    for h in (10, 20, 30):
        r = ph.step_force_ratio(h, dwh)
        f = r * total * ph.G / 2
        rows.append(("rolling", f"{h} mm cable, front pair square-on", f"{f:.0f} N", "momentum does most of it",
                     "INFO", f"F/W {r:.2f} at h/D {100 * h / dwh:.1f} %"))
    env = ph.swivel_envelope(cs.get("swivel_offset", 0), dwh, cs.get("wheel_width", 85))
    rows.append(("casters", "swivel sweep radius", f"{env:.0f}", "keep frame, box, brake, toes outside (+120 at feet)", "INFO", ""))
    return rows


def ramp(cart, cfg) -> list:
    rp = cfg.get("van_ramp")
    if not rp:
        return []
    total = cart.tare + cart.payload_mass
    ang = math.degrees(math.asin(rp["sill_mm"] / rp["length_mm"]))
    f = ph.ramp_force(total, ang)
    people = math.ceil(f / 150)
    rows = [("ramp", f"push up a {rp['length_mm']:.0f} ramp to a {rp['sill_mm']:.0f} sill ({ang:.1f} deg)",
             f"{f:.0f} N", "150 N per person to start (EN 1757 at 250 kg)", "INFO",
             f"about {people} people, or a winch or tail-lift; same force to hold back")]
    if rp.get("rating_kg"):
        spare = rp["rating_kg"] - (total + 80)
        rows.append(("ramp", "ramp rating with one person on it", f"{total + 80:.0f} kg", f"{rp['rating_kg']:.0f} kg",
                     _grade(spare, 1e-9), "cart + load + one 80 kg person"))
    return rows


def proportions(cart, cfg) -> list:
    d = cart.dims
    hw = d["height_overall"] / d["width_overall"]
    rows = []
    if d["width_overall"] <= 600:
        res = "PASS" if hw <= 3.15 else ("MARGINAL" if hw <= 3.25 else "FAIL")
        rows.append(("proportions", "height / width (mini class 2.95-3.15)", f"{hw:.2f}", "<= 3.15", res,
                     "benchmarks: Backstage MINI 2.95, Hippo 2.99, Grip House Mini 3.15; lower is steadier"))
    else:
        res = "PASS" if 2.3 <= hw <= 2.8 else "MARGINAL"
        rows.append(("proportions", "height / width (truck class 2.4-2.8)", f"{hw:.2f}", "2.4-2.8", res, ""))
    return rows


def tare(cart, cfg) -> list:
    rows = [("weight", "tare, generator estimate", f"{cart.tare:.1f} kg", "", "INFO",
             ", ".join(f"{k} {v:.1f}" for k, v in cart.by_group().items()))]
    known = cfg.get("known_tare_kg")
    if known:
        err = 100 * (cart.tare - known) / known
        rows.append(("weight", "estimate vs known tare", f"{err:+.0f} %", f"known {known} kg", "INFO",
                     "calibration of the generator on this cart"))
    allow = cfg.get("allowance_pct", 10)
    design = cart.tare * (1 + allow / 100)
    rows.append(("weight", f"tare with {allow:.0f} % allowance", f"{design:.1f} kg", "", "INFO",
                 "unmodelled plates, strips, tabs, welds; the generator ran 1-15 % light on known carts"))
    tmax = (cfg.get("targets") or {}).get("tare_max_kg")
    if tmax:
        rows.append(("weight", "tare target (with allowance)", f"{design:.1f} kg", f"<= {tmax} kg", _grade(tmax - design, 1e-9), ""))
    rows.append(("weight", "payload modelled", f"{cart.payload_mass:.0f} kg", "", "INFO",
                 "; ".join(f"{p[0]} {p[1]:.0f}" for p in cart.payload)))
    return rows


def run_all(cart, cfg) -> list:
    rows = []
    for fn in (envelope, stability, casters, ramp, proportions, tare):
        rows += fn(cart, cfg)
    return rows
