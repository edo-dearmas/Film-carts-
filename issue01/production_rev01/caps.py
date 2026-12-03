"""Tube-end caps K1/K2 as solids, for the 3D outputs only (the shop STEP and the internal explorer).

The drawings, the cut list and the notes already carry the caps (bom.CAPS, bom.CAP_DED: the tubes are cut 1.5 short
and a 1.5 plate closes the length). The model draws those tubes at finished length with open ends; apply() cuts the
last 1.5 off each capped end and returns the cap plates, so the 3D shows what gets built. 11 Nov 2026.
"""
import cadquery as cq

T = 1.5
SPEC = [   # model part, axis of the tube, capped ends, ref
    ("Under-frame long A", 0, ("lo", "hi"), "K1"), ("Under-frame long B", 0, ("lo", "hi"), "K1"),
    ("Top long A", 0, ("lo", "hi"), "K1"), ("Top long B", 0, ("lo", "hi"), "K1"),
    ("Divider 1 upright push", 2, ("hi",), "K2"), ("Divider 2 upright push", 2, ("hi",), "K2"), ("Divider 3 upright push", 2, ("hi",), "K2"),
    ("Under-floor box guide", 1, ("lo", "hi"), "K2"),
]


def apply(parts):
    """parts: the list from cart_model.build(). Returns (parts with the capped tubes cut short, list of cap parts)."""
    by = {p["name"]: p for p in parts}
    caps, n = [], {"K1": 0, "K2": 0}
    for name, ax, ends, ref in SPEC:
        p = by[name]
        bb = p["wp"].val().BoundingBox()
        lo = [bb.xmin, bb.ymin, bb.zmin]; hi = [bb.xmax, bb.ymax, bb.zmax]
        for end in ends:
            a, b = list(lo), list(hi)
            if end == "lo":
                b[ax] = lo[ax] + T
            else:
                a[ax] = hi[ax] - T
            slab = cq.Workplane("XY").box(b[0] - a[0], b[1] - a[1], b[2] - a[2], centered=False).translate(tuple(a))
            p["wp"] = p["wp"].cut(slab)
            n[ref] += 1
            sec = round(max(b[i] - a[i] for i in range(3) if i != ax))
            caps.append(dict(name=f"Tube-end cap {sec}x{sec} #{n[ref]} ({name}, {end})", ref=ref, k=n[ref], wp=slab, group="plate",
                             section=f"Sheet {T:g}, {sec} x {sec}, welded flush over the tube end", length=None, on=name))
    return parts, caps
