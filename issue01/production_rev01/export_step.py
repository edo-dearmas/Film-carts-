"""Shop STEP, rev 01: steel, aluminium and placeholder casters only (no load ghosts); product names carry the cut-list refs."""
import sys
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
import cadquery as cq
import cart_model as cm
import bom
import caps

import unicodedata


def _a(s):   # Spanish names, ASCII in the STEP (accents dropped)
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


ref = {}
for r, sh, en, es, sec, names, note in bom.CUT:
    for i, n in enumerate(names, 1):
        ref[n] = _a(f"{r}-{i}_{es}" if len(names) > 1 else f"{r}_{es}")
for r, sh, en, es, mat, name, note, blank in bom.SHEETS:
    if isinstance(name, list) and len(name) > 1:     # several identical parts in one row
        for i, n in enumerate(name, 1):
            ref[n] = _a(f"{r}-{i}_{es}")
    elif isinstance(name, list):
        ref[name[0]] = _a(f"{r}_{es}")
    else:
        ref[name] = _a(f"{r}_{es}")
ref["Under-floor box weld nuts (5)"] = "N4_tuercas soldables M6 (5, comerciales)"
ref["Caster bar weld nuts push end (8)"] = "N1-1_tuercas soldables M8 (8, comerciales)"
ref["Caster bar weld nuts far end (8)"] = "N1-2_tuercas soldables M8 (8, comerciales)"
ref["Mouth bar catch magnet (keeper B)"] = "M2_iman de cierre D13 (comercial)"
ref["Mouth bar parking magnet (post A)"] = "M1_iman de reposo D10 (comercial)"
ref["Mouth bar pivot rivet nut"] = "N8_tuerca remachable M6 (comercial)"
ref["Mouth bar pivot bolt"] = "N9_tornillo M6x25 y arandela (comercial)"
ref["Mouth bar pivot sleeve"] = "N10_casquillo de giro (comercial)"

cm.configure("cart", show_load=False)
parts, cap_parts = caps.apply(cm.build())          # 11 Nov: the tube ends are closed in the 3D as they are on the cart (K1/K2)
assy = cq.Assembly(name="carro_4x4_rev01")
k = {"C1": 0, "C2": 0}
for p in parts:
    if p["group"] in ("crate", "ghost"):
        continue
    n = p["name"]
    if p["group"] == "caster":
        c = "C1" if "swivel" in n else "C2"
        k[c] += 1
        nm = f"{c}-{k[c]}_rueda 260 neumatica (comercial; simplificada)"
    else:
        nm = ref[n]
    col = cq.Color(0.15, 0.15, 0.15) if p["group"] not in ("caster", "alu", "plate") else (cq.Color(0.7, 0.72, 0.75) if p["group"] == "alu" else cq.Color(0.45, 0.45, 0.45))
    assy.add(p["wp"], name=nm.replace(" ", "_").replace(",", ""), color=col)
_capname = {r[0]: r[2] for r in bom.CAPS}
for c in cap_parts:
    assy.add(c["wp"], name=_a(f"{c['ref']}-{c['k']}_{_capname[c['ref']]}").replace(" ", "_").replace(",", ""), color=cq.Color(0.15, 0.15, 0.15))
assy.export("/home/claude/cart/production_rev01/carro_4x4_rev01.step")
import re as _re
_p = "/home/claude/cart/production_rev01/carro_4x4_rev01.step"
_t = open(_p, encoding="latin-1").read()
_t = _re.sub(r"FILE_NAME\((.*?)\);", "FILE_NAME('CB4-014 carro_4x4_rev01','" + bom.ISSUE_DATE + "T00:00:00',('Edoardo de Armas'),(''),'CB4-014 Rev. 01','','');", _t, count=1, flags=_re.S)
_t = _re.sub(r"FILE_DESCRIPTION\(\((.*?)\)", "FILE_DESCRIPTION(('Carro de banderas 4x4 - modelo 3D CB4-014 Rev. 01 (para presupuesto)')", _t, count=1, flags=_re.S)
open(_p, "w", encoding="latin-1").write(_t)
print("ok", len(assy.children))
