"""Tessellate the Issue 01 cart model for the web explorer (internal). Read-only on the project."""
import sys, json, base64, re, struct
import numpy as np
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
import cadquery as cq
import cart_model as cm, bom, caps

cm.configure("cart", show_load=True)
parts = [dict(p) for p in cm.build()]
parts, cap_parts = caps.apply(parts)      # tube ends closed with their K1/K2 plates, as built

# --- BOM references (ref, sheet, English name) by model part name
ref = {}
for r, sh, en, es, sec, names, note in bom.CUT:
    for n in names:
        ref[n] = (r, sh, en)
for row in bom.SHEETS:
    r, sh, en, name = row[0], row[1], row[2], row[5]
    for n in (name if isinstance(name, list) else [name]):
        ref[n] = (r, sh, en)
BUY = {b[0]: b for b in bom.BOUGHT}
manual = {
    "Under-floor box weld nuts (5)": ("N4", 2, "M6 weld nuts (5)"),
    "Caster bar weld nuts push end (8)": ("N1", 2, "M8 weld nuts (8)"),
    "Caster bar weld nuts far end (8)": ("N1", 2, "M8 weld nuts (8)"),
    "Mouth bar catch magnet (keeper B)": ("M2", 7, "Catch magnet"),
    "Mouth bar parking magnet (post A)": ("M1", 7, "Parking magnet"),
    "Mouth bar pivot rivet nut": ("N8", 7, "Pivot rivet nut M6"),
    "Mouth bar pivot bolt": ("N9", 7, "Pivot bolt M6x25 + washer"),
    "Mouth bar pivot sleeve": ("N10", 7, "Pivot sleeve"),
    "Caster 260mm push end (swivel+brake)": ("C1", 8, "Caster 260 pneumatic, swivel, wheel brake"),
    "Caster 260mm far end (rigid)": ("C2", 8, "Caster 260 pneumatic, rigid"),
}
ref.update(manual)

# weights and cut lengths as the package states them (EN section tables, perforation factor), not raw model volume
KG, CUTLEN = {}, {}
_names = {r[0]: r[5] for r in bom.CUT}
for row in bom.cutlist():
    for n in _names[row["ref"]]:
        KG[n] = row["unit_kg"]; CUTLEN[n] = row["length"]
for row, src in zip(bom.sheets(), bom.SHEETS):
    for n in (src[5] if isinstance(src[5], list) else [src[5]]):
        KG[n] = row["kg"]

STEEL, ALU = 7.85e-6, 2.70e-6
CAT = dict(base="steel", frame="steel", divider="steel", plate="steel", handle="steel", alu="alu", ring="hw", caster="caster", crate="crate")


def clean(s):
    if not s:
        return None
    s = re.sub(r"\s*\([^()]*(original|practice)[^()]*\)", "", s)   # internal remarks stay internal
    return s.strip()


def tess(shape, tol=0.2, ang=0.25):
    v, t = shape.tessellate(tol, ang)
    return np.array([(p.x, p.y, p.z) for p in v], dtype="<f4"), np.array(t, dtype="<u2" if len(v) < 65536 else "<u4")


out, blob = [], bytearray()


def push(name, cat, shape, **meta):
    """shape: one shape, or [(shape or (V, T)), ...]; with a list, 'sp' marks where the second material starts."""
    shapes = shape if isinstance(shape, list) else [shape]
    Vs, Ts, off, sp = [], [], 0, None
    for i, sh in enumerate(shapes):
        V, T = sh if isinstance(sh, tuple) else tess(sh)
        if i == 1:
            sp = sum(len(t) for t in Ts)
        Vs.append(V); Ts.append(T.astype("<u4") + off); off += len(V)
    V = np.concatenate(Vs); T = np.concatenate(Ts)
    assert len(V) < 65536
    T = T.astype("<u2")
    while len(blob) % 4:
        blob.append(0)
    vo = len(blob); blob.extend(V.tobytes())
    io = len(blob); blob.extend(T.tobytes())
    lo, hi = V.min(axis=0), V.max(axis=0)
    out.append(dict(n=name, c=cat, vo=vo, vn=len(V), io=io, tn=len(T),
                    bb=[round(float(x), 1) for x in (*lo, *hi)], **({"sp": sp} if sp is not None else {}), **meta))


R = 4.75                                    # 3/8 in rod


def rods(*segs):
    """Round rods as one mesh: segs = ((x, y, z), (dx, dy, dz), length)."""
    Vs, Ts, off = [], [], 0
    for p0, d, ln in segs:
        V, T = tess(cq.Solid.makeCylinder(R, ln, cq.Vector(*p0), cq.Vector(*d)), 0.3, 0.5)
        Vs.append(V); Ts.append(T.astype("<u4") + off); off += len(V)
    return np.concatenate(Vs), np.concatenate(Ts)


def flag_shapes(bb):
    """A 4x4 flag as it is: a 3/8 in rod frame 1219 square, the fabric inside it, a 3/8 in pin 197 long at mid-side toward the mouth."""
    x1, z0, z1 = bb.xmax, bb.zmin, bb.zmax
    x0 = x1 - 1219; yc = (bb.ymin + bb.ymax) / 2
    frame = rods(((x0, yc, z0 + R), (1, 0, 0), 1219), ((x0, yc, z1 - R), (1, 0, 0), 1219),
                 ((x0 + R, yc, z0), (0, 0, 1), z1 - z0), ((x1 - R, yc, z0), (0, 0, 1), z1 - z0),
                 ((x0, yc, (z0 + z1) / 2), (-1, 0, 0), 197))
    cloth = cq.Workplane("XY").box(1219 - 2 * R, 1.6, (z1 - z0) - 2 * R, centered=False).translate((x0 + R, yc - 0.8, z0 + R)).val()
    return [frame, cloth]


steel_model = 0.0
for p in parts:
    s = p["wp"].val()
    g, name = p["group"], p["name"]
    meta = {}
    if g == "ghost":
        if name.startswith("4x4 flag"):
            m = re.match(r"4x4 flag bay (\d) #(\d+)", name)
            cat = "flag"; k_ = int(m.group(2))
            meta = dict(bay=int(m.group(1)), k=k_, fab=("silk" if k_ in (5, 6, 9, 10) else "solid"), t="4x4 flag",
                        d="3/8 in rod frame 1219 square, pin 197 long at mid-side toward the mouth. Drawn at 12.5 pitch for the fit check; solid and silk shown.")
            s = flag_shapes(s.BoundingBox())
        elif "mirror" in name:
            cat = "mirror"; meta = dict(t="4x4 mirror board (42 x 42 in)", d="Fit-check volume: 1067 square, 32 thick with the yoke folded")
        else:
            cat = "gel"; meta = dict(t="Gel roll", d="Fit-check volume: 48 in roll on the gel shelf")
    elif g == "crate":
        cat = "crate"; meta = dict(t="Half crate" if name.startswith("Half") else "Milk crate", d="Fit-check volume")
    else:
        cat = CAT[g]
        r = ref.get(name)
        vol = s.Volume()
        kg = None
        if g != "caster":
            kg = vol * (ALU if g == "alu" else STEEL)
            if g not in ("alu", "ring"):
                steel_model += kg
        meta = dict(t=(r[2] if r else name), d=clean(p["section"]))
        if r:
            meta["ref"], meta["sh"] = r[0], r[1]
        if r and r[0] in BUY and BUY[r[0]][5] not in (None, "None"):
            q = 8 if "(8)" in name else 5 if "(5)" in name else 1
            kg = float(BUY[r[0]][5]) * q
        kg = KG.get(name, kg)
        if kg is not None:
            meta["kg"] = round(kg, 3 if kg < 1 else 2)
        if name in CUTLEN:
            meta["len"] = CUTLEN[name]
        if name == "Mouth bar (swing)":
            cat = "bar"
    push(name, cat, s, **meta)

# --- scenario: one C-100 frame in each board slot. Thickness measured by Edo, 13 Nov: 60 at the thickest point, pads and yoke included. Yoke not drawn.
BAG = (1000, 60, 1000)          # 100 x 100 cm reflector, 60 at its thickest, pads and yoke included (tape)
flags = [o for o in out if o["c"] == "flag"]
x_stop = max(o["bb"][3] for o in flags); z0 = min(o["bb"][2] for o in flags)
bars_z = min(o["bb"][2] for o in out if o["n"].startswith("Gel bed flat bar"))
bay1_in = min(o["bb"][1] for o in out if o["n"] == "Divider 1 upright push")
bay4_in = max(o["bb"][4] for o in out if o["n"] == "Divider 3 upright push")
_dy = sorted((o["bb"][1], o["bb"][4]) for o in out if re.match(r"Divider \d upright push", o["n"]))
for i_, tag in ((0, "slot 1"), (1, "slot 2")):
    yc_ = (_dy[i_][1] + _dy[i_ + 1][0]) / 2
    fr = cq.Workplane("XY").box(*BAG, centered=False).edges("|Y").fillet(12)
    fr = fr.cut(cq.Workplane("XY").box(BAG[0] - 80, 8, BAG[2] - 80, centered=False).translate((40, 0, 40)))   # the face, set back in its frame
    push(f"C-100 frame ({tag})", "c100", fr.translate((x_stop - BAG[0], yc_ - BAG[1] / 2, z0)).val(), t="C-100 reflector frame",
         d="Drawn 1000 x 1000 x 60: 60 is the thickest point, pads and yoke included, measured on your frame (13 Nov). The yoke is not drawn.")
slot_w = _dy[1][0] - _dy[0][1]

_cap = {r[0]: r for r in bom.CAPS}
for c in cap_parts:
    push(c["name"], "steel", c["wp"].val(), t=_cap[c["ref"]][1], ref=c["ref"], sh=8, kg=round(_cap[c["ref"]][6], 4),
         d=f"Sheet 1.5 welded flush over the end of the tube ({c['on']}), which is cut 1.5 short")
S = bom.summary()
cart = [o for o in out if o["c"] in ("steel", "alu", "hw", "caster", "bar")]
env = [min(o["bb"][i] for o in cart) for i in range(3)] + [max(o["bb"][i] for o in cart) for i in range(3, 6)]
facts = dict(env=env, ground=env[2], steel_model=round(steel_model, 2), bars_z=bars_z, floor_z=z0, x_stop=x_stop,
             bag=BAG, bag_clear=round(bars_z - (z0 + BAG[2]), 1), bay1_in=bay1_in, bay4_in=bay4_in, slot=slot_w, lining=cm.P.get("mirror_lining", 0),
             nflags=len(flags), per_bay=len(flags) // 2,
             bays=list(cm.P["bays"]), pivot=[0, 12.5, cm.P["mouth_bar"]["zc"]],
             steel_kg=round(S["steel_kg"], 1), rolling_kg=round(S["rolling_kg"], 1))
json.dump(dict(parts=out, facts=facts), open("cart.json", "w"), separators=(",", ":"))
open("cart.b64", "w").write(base64.b64encode(bytes(blob)).decode())
print("parts", len(out), "bytes", len(blob), "verts", sum(o["vn"] for o in out), "tris", sum(o["tn"] for o in out))
print(json.dumps(facts))
print("no ref:", [o["n"] for o in out if o["c"] in ("steel", "alu", "hw", "caster", "bar") and "ref" not in o])
print("leftover words:", [o["n"] for o in out if re.search("original|replica|Backstage|Grip House|Edo", (o.get("d") or "") + o["n"])])
