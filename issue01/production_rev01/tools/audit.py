import sys, itertools; sys.path.insert(0, "/home/claude/cart")
import cart_model as cm
cm.configure("cart", show_load=True)
cm.build()
S = [(p["name"], p["group"], p["wp"].val()) for p in cm.parts]
def bb(s):
    b = s.BoundingBox(); return (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)
B = [bb(s) for _, _, s in S]
# 1) all-pairs intersections (volume), skipping crate-vs-anything and ghost-vs-ghost
print("=== OVERLAPS (mm^3) ===")
n_pairs = 0
for i, j in itertools.combinations(range(len(S)), 2):
    ni, gi, si = S[i]; nj, gj, sj = S[j]
    if "crate" in (gi, gj) and gi != gj and not (gi == "ghost" or gj == "ghost"): pass
    if gi == "ghost" and gj == "ghost": continue
    a, b = B[i], B[j]
    if any(a[k] >= b[k + 3] - 1e-6 or b[k] >= a[k + 3] - 1e-6 for k in range(3)): continue
    try: v = si.intersect(sj).Volume()
    except Exception: v = -1
    if v > 1:
        n_pairs += 1
        print(f"{v:9.0f}  {ni}  |  {nj}")
print("overlapping pairs:", n_pairs)
# 2) floating parts: does each steel part touch (share a face / overlap within 0.5 mm) another steel part?
print("=== CONTACT CHECK (steel/plastic parts with no neighbour within 0.5 mm) ===")
def near(a, b, tol=0.5):
    return all(a[k] <= b[k + 3] + tol and b[k] <= a[k + 3] + tol for k in range(3))
for i, (ni, gi, si) in enumerate(S):
    if gi in ("ghost", "crate", "caster"): continue
    touching = [S[j][0] for j in range(len(S)) if j != i and S[j][1] not in ("ghost", "crate", "caster") and near(B[i], B[j])]
    if not touching:
        print("FLOATING:", ni)
print("=== KEY CLEARANCES ===")
P = cm.P; a = P["tube"]; zf = P["end_h"] + P["floor_t"]
HT = P["H"] + P["gel_rise"]
print("flag bay clear height floor->deck frame underside:", P["H"] - a - zf, "(flag 1219 + wear 3 ->", P["H"] - a - zf - 3 - 1219, "spare)")
print("flag bay clear length between uprights:", P["L"] - 2 * a, "(1219 -> ", P["L"] - 2 * a - 1219, "spare)")
gel = [s for n, g, s in S if n.startswith("Gel tube")]
gz = max((bb(s)[5] for s in gel), default=None); gz is not None and print("gel tube top z:", gz, " raised top frame underside z:", HT - a, " pan supports underside:", HT - 20, " gap:", HT - 20 - gz)
hz = [bb(s) for n, g, s in S if n.startswith("D-handle")]
print("handle z range:", hz[0][2], hz[0][5], " gel gate z:", [bb(s)[2:6:3] for n, g, s in S if n.startswith("Gel gate")])
_r = [bb(s) for n, g, s in S if n.startswith("Flag retention")]
rod = _r[0] if _r else None
if rod is None: raise SystemExit(0)
print("retention rod z:", rod[2], rod[5], " x:", rod[0], rod[3], " y:", rod[1], rod[4], " lower rail z:", P["rail_z"][0], P["rail_z"][0] + a)
# retention rod vs flag ghost positions: flags at x_stop-1219 .. x_stop ; rod at x= a/2 (12.5) -> flags end at x = L-a-1219 = 76 -> gap
print("flag push-end edge x:", P["L"] - a - 1219, "  rod x centre:", a / 2, " -> gap flag to rod:", P["L"] - a - 1219 - a / 2 - 8)
# crates vs pan
pl, pw, ph, pt = P["pan"]; ca, cl, ch = P["crate"]
print("pan inside:", pl - 2 * pt, "x", pw - 2 * pt, " crates need:", 3 * cl, "x", ca, " spare:", pl - 2 * pt - 3 * cl, pw - 2 * pt - ca)
# caster swing: swivel radius from king pin ~ wheel offset; check pad and base rail positions
cx0 = P["caster_x_push"]; cy0 = (P["W"] - P["track"]) / 2
print("caster centres x:", cx0, cx0 + P["wheelbase"], " y:", cy0, P["W"] - cy0, " plate y:", cy0 - P["caster_plate"][1] / 2, cy0 + P["caster_plate"][1] / 2)
print("base underside AGL:", P["ground"], " under caster bar:", P["ground"] - P["caster_bar"][1])
# mass budget
import json
D = json.load(open("/home/claude/cart/parts.json"))
from collections import defaultdict
m = defaultdict(float)
for r in D["parts"]:
    k = r["name"]
    import re
    k = re.sub(r"\s[AB]\d?$|\s\d+$|\s(push|far).*$", "", k)
    m[k] += r["mass"]
print("=== MASS BY MEMBER (kg) ===")
for k, v in sorted(m.items(), key=lambda t: -t[1]):
    if v > 0.05: print(f"{v:6.2f}  {k}")
print("steel total:", D["steel_kg"], " groups:", D["group_kg"])
