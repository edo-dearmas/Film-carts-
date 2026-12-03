import sys; sys.path.insert(0, "/home/claude/cart")
import cart_model as cm
cm.configure("cart", show_load=True)
cm.build()
S = [(p["name"], p["group"], p["wp"].val()) for p in cm.parts]
def bb(s):
    b = s.BoundingBox(); return (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)
B = [bb(s) for _, _, s in S]
hits = 0
for i, (ni, gi, si) in enumerate(S):
    if gi != "ghost": continue
    for j, (nj, gj, sj) in enumerate(S):
        if j == i or gj in ("crate",) or (gj == "ghost" and j < i): continue
        a, b = B[i], B[j]
        if any(a[k] >= b[k + 3] - 1e-6 or b[k] >= a[k + 3] - 1e-6 for k in range(3)): continue
        v = si.intersect(sj).Volume()
        if v > 1: hits += 1; print(round(v), ni, "|", nj)
print("clashes:", hits)
fl = [n for n, g, _ in S if n.startswith("4x4 flag")]
print("flags:", len(fl), "mirrors:", sum(1 for n, g, _ in S if n.startswith("4x4 mirror")))
