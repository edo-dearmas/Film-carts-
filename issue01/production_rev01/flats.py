"""Issue 01: flat patterns (reference developments) of the laser parts, one DXF per part + sheet 10.
Developed from the OUTSIDE dimensions on the part sheets with inside radius = thickness and K = 0.44:
  90° bend deduction BD = 2(R + t) - (pi/2)(R + K t) = 1.738 t ; closed 180° hem: flat = hem - 0.5 t (approx.).
The shop adjusts to its own tooling; the formed sizes on sheets 2, 5, 6 and 9 govern.
Coordinates in mm, origin at a corner of the part's outside outline (the floor for folded parts)."""
import math, os, re, sys, zipfile
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
import cart_model as cm

K = 0.44
RELIEF_DEPTH = 4.5     # review 02 (foreman): S2 corner reliefs run past the 3.0 bend zone into the floor


def bd(t, r=None):
    r = t if r is None else r
    return 2 * (r + t) - math.pi / 2 * (r + K * t)


def inset(t, r=None):          # bend centre line, measured in from the outside edge of the flat floor
    r = t if r is None else r
    return (r + t) - math.pi / 4 * (r + K * t)


cm.configure("cart", show_load=False)
P = cm.P
L, W, A = P["L"], P["W"], P["tube"]


def fillet(pts, corners, r):
    """review 03: round the listed convex 90-degree corners of a counter-clockwise outline to radius r.
    Returns (points, bulge): each corner becomes two tangent points, the first carrying the DXF bulge of a 90-degree arc."""
    import math
    out, bulge = [], {}
    n = len(pts)
    for k, v in enumerate(pts):
        if not any(abs(v[0] - c[0]) < 1e-6 and abs(v[1] - c[1]) < 1e-6 for c in corners):
            out.append(v); continue
        a, b = pts[k - 1], pts[(k + 1) % n]
        ua = (a[0] - v[0], a[1] - v[1]); ub = (b[0] - v[0], b[1] - v[1])
        la, lb = math.hypot(*ua), math.hypot(*ub)
        assert la >= r - 1e-6 and lb >= r - 1e-6, (v, la, lb)
        t1 = (round(v[0] + ua[0] / la * r, 4), round(v[1] + ua[1] / la * r, 4)); t2 = (round(v[0] + ub[0] / lb * r, 4), round(v[1] + ub[1] / lb * r, 4))
        if not (out and math.hypot(out[-1][0] - t1[0], out[-1][1] - t1[1]) < 1e-6):
            out.append(t1)
        bulge[len(out) - 1] = math.tan(math.pi / 8)
        out.append(t2)
    if len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < 1e-6:
        out.pop()
    return out, bulge


def tray():
    t = P["tray_t"]; d = bd(t); e = (P["tray_rim"] + t) - d; ep = (P["tray_push_rim"] + t) - d; c = A + 2   # 27 notch
    push = [(-ep, W - c), (-ep, c)] if P.get("tray_push_rim") else []          # 11 Nov: no stopper, the floor ends at the push face
    pts = [(c, -e), (L - c, -e), (L - c, c), (L, c), (L + e, c), (L + e, W - c), (L, W - c), (L - c, W - c), (L - c, W + e), (c, W + e),
           (c, W - c), (0, W - c)] + push + [(0, c), (c, c)]
    pts, blg = fillet(pts, [(c, -e), (L - c, -e), (L + e, c), (L + e, W - c), (L - c, W + e), (c, W + e)], 5.0)      # review 03: the wing ends' free corners, R5 (they were only asked for in the notes)
    i = inset(t)
    bends = [((c, i), (L - c, i), "ARRIBA 90°"), ((c, W - i), (L - c, W - i), "ARRIBA 90°"), ((L - i, c), (L - i, W - c), "ARRIBA 90°")] + ([((i, c), (i, W - c), "ARRIBA 90°")] if P.get("tray_push_rim") else [])
    holes = []
    if P.get("floor_drain"):
        y = A
        for bw in P["bays"]:
            for x in (35, L - 34):
                holes.append((x, y + bw / 2, P["floor_drain"]))
            y += bw + P["div"]
    for x in P["tray_plug"]["x"]:                  # review 02: plug-weld holes to the end tubes B2
        for y in P["tray_plug"]["y"]:
            holes.append((x, y, P["tray_plug"]["d"]))
    return dict(ref="S1", name="bandeja-base", title="S1 Bandeja base", mat="DC01", t=t, qty=1, outline=pts, bulge=blg, holes=holes, slots=[], bends=bends,
                formed=f"{L} x {W}; alas de {P['tray_rim'] + t:g} exterior ({P['tray_rim']} sobre el fondo) en los lados y la trasera; abierta y a ras en el extremo de empuje; esquinas de las alas a radio 5")


def crate_box():
    ub = P["under_box"]; t = ub["t"]; d = bd(t)
    xb0 = P["cross_x"][0] + 2.5 + ub.get("end_clear", 0); xb1 = P["cross_x"][2] - 2.5 - ub.get("end_clear", 0)
    BL = xb1 - xb0; H = ub["depth"]; tab = ub["tab"]; pl = ub["play"]
    ew = H - d; et = ew + tab; lip = (ub["lip"] - d) + (ub["hem"] - 0.5 * t); g = 2 * t + 0.5   # lips stop R + t + 0.5 short of the end bends (relief past the bend zone)
    ty0, ty1 = A + pl, W - A - pl; ch = 3
    RD = RELIEF_DEPTH; rr = g / 2                                                                          # review 02: each corner relief runs RD into the floor, round end (R g/2)

    def rel(x0, x1, inward):      # relief from the lip edge (y 0 or W) into the floor, x0 -> x1, round end; inward = +1 at y 0, -1 at y W
        yb = (0 if inward > 0 else W); ys = yb + inward * (RD - rr); xc = (x0 + x1) / 2
        arc = [(xc - (x1 - x0) / 2 * math.cos(a), ys + inward * rr * math.sin(a)) for a in [k * math.pi / 8 for k in range(9)]]
        if x0 > x1:
            arc = [(xc + (x0 - x1) / 2 * math.cos(a), ys + inward * rr * math.sin(a)) for a in [k * math.pi / 8 for k in range(9)]]
        return [(x0, ys)] + arc[1:-1] + [(x1, ys)]
    pts = ([(g, -lip), (BL - g, -lip)] + rel(BL - g, BL, 1) + [(BL, 0), (BL + ew, 0), (BL + ew, ty0), (BL + et - ch, ty0), (BL + et, ty0 + ch), (BL + et, ty1 - ch),
           (BL + et - ch, ty1), (BL + ew, ty1), (BL + ew, W), (BL, W)] + rel(BL, BL - g, -1) + [(BL - g, W + lip), (g, W + lip)] + rel(g, 0, -1) + [(0, W), (-ew, W), (-ew, ty1),
           (-et + ch, ty1), (-et, ty1 - ch), (-et, ty0 + ch), (-et + ch, ty0), (-ew, ty0), (-ew, 0), (0, 0)] + rel(0, g, 1))
    i = inset(t); hl = ub["lip"] - d
    bends = [((i, 0), (i, W), "ARRIBA 90°"), ((BL - i, 0), (BL - i, W), "ARRIBA 90°"), ((g, i), (BL - g, i), "ARRIBA 90°"), ((g, W - i), (BL - g, W - i), "ARRIBA 90°"),
             ((g, -hl), (BL - g, -hl), "DOBLADILLO 180° hacia dentro"), ((g, W + hl), (BL - g, W + hl), "DOBLADILLO 180° hacia dentro")]
    holes = []
    gx0 = 345.5; gx1 = gx0 + 16
    if ub.get("drains", True):                      # Edo 5 Nov: no drains
        for xx in (30, BL - 30):
            for yy in (30, W - 30):
                holes.append((xx, yy, 10))
        for xx in (gx0 - 14, gx1 + 14):
            for yy in (50, W - 50):
                holes.append((xx, yy, 10))
    for sgn, x0 in ((-1, 0), (1, BL)):
        for yy in ub["bolt_y"]:
            holes.append((x0 + sgn * (H + tab / 2 - d), yy, 6.6))                                # knob holes in the tabs
        for yy in (ub["bolt_y"][0] + ub["tether"], ub["bolt_y"][-1] - ub["tether"]):
            holes.append((x0 + sgn * (H - 12 - d), yy, 4.0))                                     # chain anchors, 12 below the wall top
        if ub.get("bungee"):
            for yy in (40, W - 40):
                holes.append((x0 + sgn * (t + 100 - d), yy, 8.0))                                # bungee holes, 100 above the floor
    return dict(ref="S2", name="caja-inferior", title="S2 Caja inferior", mat="DC01", t=t, qty=1, outline=pts, holes=holes, slots=[], bends=bends,
                formed=f"{BL:g} x {W} x {H} exterior, lados largos abiertos con pestaña de {ub['lip']} y dobladillo de {ub['hem']}, lengüetas {tab} x {ty1 - ty0:g}; escotes de alivio de las esquinas {g:g} de ancho y {RELIEF_DEPTH:g} dentro del fondo, con fondo redondo")


def far_plate():
    import json
    D_ = json.load(open("/home/claude/cart/production_rev01/parts.json")); D_ = D_["parts"] if isinstance(D_, dict) else D_
    fb_ = {r["name"]: r["bbox"] for r in D_}["Gel deck far plate"]
    t = P["far_plate_t"]; d = bd(t); Wd = W - 2 * A - 2; foot, face, ret = 30.0, round(fb_[5] - fb_[2], 1), P["far_plate_return"] + t
    a1 = foot - d / 2; a2 = a1 + face - d; Ltot = foot + face + ret - 2 * d
    pts = [(0, 0), (Ltot, 0), (Ltot, Wd), (0, Wd)]
    bends = [((a1, 0), (a1, Wd), "ARRIBA 90° (pie)"), ((a2, 0), (a2, Wd), "ABAJO 90° (retorno)")]
    return dict(ref="S3", name="chapa-tope-estante-geles", title="S3 Chapa tope (Z)", mat="DC01", t=t, qty=1, outline=pts, holes=[], slots=[], bends=bends,
                formed=f"Z de {Wd:g} de ancho: pie {foot:g}, cara {face:g}, retorno {ret:g} exterior ({ret - t:g} por detrás de la cara); medidas exteriores")


def pan():
    """welded-corner pan: all four flanges stop c = R + t short of each corner (corner relief through both bend zones); the TIG weld closes the corner."""
    t = 2.0; d = bd(t); PL_, PW_, PH_ = 1315, 527, 50; e = PH_ - d; c = 2 * t + 1     # review 02: R + t + 1 = 5 (was 4)
    pts = [(c, -e), (PL_ - c, -e), (PL_ - c, c), (PL_ + e, c) if False else (PL_ - c, c),
           (PL_, c), (PL_ + e, c), (PL_ + e, PW_ - c), (PL_, PW_ - c), (PL_ - c, PW_ - c), (PL_ - c, PW_ + e), (c, PW_ + e), (c, PW_ - c),
           (0, PW_ - c), (-e, PW_ - c), (-e, c), (0, c), (c, c)]
    pts = [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]
    pts, blg = fillet(pts, [(c, -e), (PL_ - c, -e), (PL_ + e, c), (PL_ + e, PW_ - c), (PL_ - c, PW_ + e), (c, PW_ + e), (-e, PW_ - c), (-e, c)], 5.0)   # review 03: the lips' free corners, R5 (eye height)
    i = inset(t)
    bends = [((c, i), (PL_ - c, i), "ARRIBA 90°"), ((c, PW_ - i), (PL_ - c, PW_ - i), "ARRIBA 90°"), ((i, c), (i, PW_ - c), "ARRIBA 90°"), ((PL_ - i, c), (PL_ - i, PW_ - c), "ARRIBA 90°")]
    import json
    D_ = json.load(open("/home/claude/cart/production_rev01/parts.json")); D_ = D_["parts"] if isinstance(D_, dict) else D_
    pb = {r["name"]: r["bbox"] for r in D_}["Top gel pan"]
    rx = list(range(60, L - 59, 150)); outer = set(rx[:2] + rx[-2:])
    holes = [(x - pb[0], y - pb[1], 6.0 if x in outer else 5.1) for x in rx for y in (17, W - 17)]   # review 02: laser-cut; the longs are drilled through them before capping and coating
    return dict(ref="A1", name="bandeja-superior", title="A1 Bandeja superior (aluminio)", mat="AW5754-H22", t=t, qty=1, outline=pts, bulge=blg, holes=holes, slots=[], bends=bends,
                formed=f"{PL_} x {PW_}, ala de {PH_}, escotes {c:g} x {c:g}, esquinas sin soldar; 18 taladros (Ø5,1; Ø6 los 4 extremos de cada lado) a 6 del pliegue: matriz V12 máx.; esquinas de las alas a radio 5")


def shelf_base():
    import json
    D_ = json.load(open("/home/claude/cart/production_rev01/parts.json")); D_ = D_["parts"] if isinstance(D_, dict) else D_
    bbx = {r["name"]: r["bbox"] for r in D_}["Gel shelf base plate"]
    Lb, Wb, n = bbx[3] - bbx[0], bbx[4] - bbx[1], 5
    pts = [(n, 0), (Lb - n, 0), (Lb - n, n), (Lb, n), (Lb, Wb - n), (Lb - n, Wb - n), (Lb - n, Wb), (n, Wb), (n, Wb - n), (0, Wb - n), (0, n), (n, n)]
    return dict(ref="A2", name="base-perforada-estante-geles", title="A2 Base perforada (aluminio)", mat="AW5754-perforada-Rv5-8", t=1.5, qty=1, outline=pts, holes=[], slots=[], bends=[],
                formed=f"{Lb:g} x {Wb:g} sin plegar, esquinas escotadas 5 x 5; de chapa perforada Rv5-8 (Ø5 a 8 al tresbolillo)")


def caps():
    out = []
    for ref, s, q in (("K1", 25, 8), ("K2", 16, 5)):
        pts, blg = fillet([(0, 0), (s, 0), (s, s), (0, s)], [(0, 0), (s, 0), (s, s), (0, s)], 3.0)      # review 03: the tube's outside corner radius (EN 10219: about 2 t), so no corner stands proud
        out.append(dict(ref=ref, name=f"tapon-{s}x{s}", title=f"{ref} Tapón {s} x {s}", mat="DC01", t=1.5, qty=q, outline=pts, bulge=blg,
                        holes=[], slots=[], bends=[], formed=f"{s} x {s}, plano, esquinas a radio 3 (ajustar al tubo real)"))
    return out


def caster_bar():
    w, Lb, t = P["caster_bar"][0], 540.0, P["caster_bar"][1]
    hx = (w - P["caster_holes"][0]) / 2
    cy0 = (540.0 - P["track"]) / 2; hh = P["caster_holes"][1] / 2
    hy = [cy0 - hh, cy0 + hh, 540.0 - cy0 - hh, 540.0 - cy0 + hh]      # pneumatic (6 Nov): 14.5 / 119.5 / 420.5 / 525.5 (was 12 / 92 / 448 / 528)
    holes = [(y, x, P.get("caster_nut_hole", 12.6)) for y in hy for x in (hx, hx + P["caster_holes"][0])]
    return dict(ref="B4", name="pletina-portarruedas", title="B4 Pletina portarruedas (láser recomendado)", mat="S275JR", t=t, qty=2, outline=[(0, 0), (Lb, 0), (Lb, w), (0, w)],
                holes=holes, slots=[], bends=[], formed=f"{Lb:g} x {w:g} x {t:g}; también de pletina 180x{t:g} cortada a {w:g} y taladrada")


def strap():
    Ls, w, t = 194.5, 20.0, 3.0
    return dict(ref="B6", name="fleje-caja-inferior", title="B6 Fleje (opcional en láser)", mat="S275JR", t=t, qty=1, outline=[(0, 0), (Ls, 0), (Ls, w), (0, w)],
                holes=[(35.0, w / 2, 4.0)], slots=[], bends=[],
                formed=f"{Ls:g} x {w:g} x {t:g}; Ø4 a 35 del extremo superior; el Ø6,6 del pomo, en la prueba de montaje (hoja 9)")


def keeper():
    """H3 (8 Nov): retaining-bar keeper, a J profile cut from 15 plate (no bends), welded UPSIDE DOWN on post B.
    Drawn as cut (J upright): DXF x = 19 + model x (post face at 19), y = distance from the back leg's free end."""
    import math
    mb = P["mouth_bar"]; kt = mb["keeper"][1]; gap = mb["gap"]; bt = mb["sec"][1]
    lt = mb["zc"] - mb["sec"][0] / 2 - mb["mag"][1]; z0 = lt - mb["back"]; ztop = lt + mb["mag"][1] + mb["cap"]   # same profile as before (seat 4.5 below the bar)
    lx0 = -(gap + bt + gap + kt)                         # lip outer face, -19
    X = lambda x: x - lx0; Y = lambda z: z - z0
    xi = lx0 + kt                                        # lip inner face, -14
    r = 0.5                                              # lip-root inside corner R0.5 (the Ø13 magnet's edge sits 0.5 further in)
    arc = [(X(xi + r - r * math.sin(a)), Y(lt + r - r * math.cos(a))) for a in (0, math.pi / 6, math.pi / 3, math.pi / 2)]
    outline = [(X(0), Y(z0)), (X(0), Y(lt))] + arc + [(X(xi), Y(ztop - 3)), (X(xi - 3), Y(ztop)), (X(lx0), Y(ztop)), (X(lx0), Y(lt - kt)),
               (X(-kt), Y(lt - kt)), (X(-kt), Y(z0))]
    outline = [(round(x, 3), round(y, 3)) for x, y in outline]
    outline, blg = fillet(outline, [(round(X(lx0), 3), round(Y(ztop), 3)), (round(X(lx0), 3), round(Y(lt - kt), 3)), (round(X(-kt), 3), round(Y(z0), 3))], 2.0)   # review 03: the three exposed corners (hip height), R2
    return dict(ref="H3", name="soporte-barra-retencion", title="H3 Soporte de la barra de retención (perfil en J)", mat="S275JR", t=mb["keeper"][0], qty=1,
                outline=outline, bulge=blg, holes=[], slots=[], bends=[],
                formed=f"perfil en J {X(0):g} x {Y(ztop):g}, sin plegar, esquinas vistas a radio 2; va invertido; rosca M2,5 en el techo a {-mb['catch_x']:g} de la cara de empuje (N7, imán M2)")


PARTS = [tray(), crate_box(), far_plate(), pan(), shelf_base()] + caps() + [caster_bar(), strap(), keeper()]


def fname(p):
    return f"{p['ref']}_{p['name']}_{p['mat']}_{str(p['t'] if p['t'] % 1 else int(p['t'])).replace('.', ',')}mm_x{p['qty']}_rev01.dxf"


def _scrub(path):
    """review 03: the DXF carries the author, not the library's name; creation stamps agree"""
    L = open(path, encoding="utf8", errors="surrogateescape").read().split("\n")
    ren = {"EZDXF": "CB4", "EZDXF_META": "CB4_META", "CREATED_BY_EZDXF": "CREADO", "WRITTEN_BY_EZDXF": "GUARDADO"}
    tdc = None
    for i, ln in enumerate(L):
        t = ln.strip()
        if t == "$LASTSAVEDBY":
            L[i + 2] = "Edoardo de Armas"
        elif t == "$TDCREATE":
            tdc = L[i + 2]
        elif t in ren:
            L[i] = ln.replace(t, ren[t])
    import datetime as _dt
    import bom as _bom
    jd = (_dt.date.fromisoformat(_bom.ISSUE_DATE) - _dt.date(1858, 11, 17)).days + 2400001.0     # re-check 12b: DXF Julian day starts at midnight (11 Nov 00:00 = 2461356.0)
    for i, ln in enumerate(L):
        if re.fullmatch(r"\s*\d+\.\d+\.\d+\S* @ \S+", ln):      # cold check 13: no tool version or real save time in CREADO / GUARDADO
            L[i] = _bom.ISSUE_DATE
    for i, ln in enumerate(L):
        if ln.strip() in ("$TDCREATE", "$TDUCREATE", "$TDUPDATE", "$TDUUPDATE"):
            L[i + 2] = f"{jd:.9f}"
    open(path, "w", encoding="utf8", errors="surrogateescape").write("\n".join(L))


def write_dxf(p, path):
    import ezdxf
    doc = ezdxf.new("R2010", setup=["linetypes"])      # review 03: line types only (no library dimension style)
    doc.header["$INSUNITS"] = 4; doc.header["$MEASUREMENT"] = 1
    doc.layers.add("CORTE", color=7); doc.layers.add("PLIEGUE_ARRIBA", color=1, linetype="DASHED"); doc.layers.add("PLIEGUE_ABAJO", color=5, linetype="DASHDOT"); doc.layers.add("DOBLADILLO_180", color=3, linetype="DASHED")
    msp = doc.modelspace()
    blg = p.get("bulge", {})
    msp.add_lwpolyline([(x, y, blg.get(k, 0.0)) for k, (x, y) in enumerate(p["outline"])], format="xyb", close=True, dxfattribs={"layer": "CORTE"})
    for x, y, dd in p["holes"]:
        msp.add_circle((x, y), dd / 2, dxfattribs={"layer": "CORTE"})
    for x, y, dd, ext in p["slots"]:          # slot along x: two half circles + two lines
        r = dd / 2; x0, x1 = x - ext / 2, x + ext / 2
        msp.add_line((x0, y - r), (x1, y - r), dxfattribs={"layer": "CORTE"}); msp.add_line((x0, y + r), (x1, y + r), dxfattribs={"layer": "CORTE"})
        msp.add_arc((x1, y), r, -90, 90, dxfattribs={"layer": "CORTE"}); msp.add_arc((x0, y), r, 90, 270, dxfattribs={"layer": "CORTE"})
    for a, b, kind in p["bends"]:
        msp.add_line(a, b, dxfattribs={"layer": "PLIEGUE_ABAJO" if kind.startswith("ABAJO") else "DOBLADILLO_180" if kind.startswith("DOBLADILLO") else "PLIEGUE_ARRIBA"})
    doc.saveas(path)
    _scrub(path)


def bbox(p):
    xs = [q[0] for q in p["outline"]]; ys = [q[1] for q in p["outline"]]
    return min(xs), min(ys), max(xs), max(ys)


if __name__ == "__main__":
    out = "/home/claude/cart/production_rev01/dxf"
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        os.remove(os.path.join(out, f))
    for p in PARTS:
        write_dxf(p, os.path.join(out, fname(p)))
    z = "/home/claude/cart/production_rev01/carro_4x4_dxf_rev01.zip"
    import bom as _bom2
    _dt6 = tuple(int(v) for v in _bom2.ISSUE_DATE.split("-")) + (0, 0, 0)     # re-check 12b: entries dated with the issue
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(os.listdir(out)):
            zi = zipfile.ZipInfo(f, date_time=_dt6); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            zf.writestr(zi, open(os.path.join(out, f), "rb").read())
    import json
    json.dump({p["ref"]: [round(bbox(p)[2] - bbox(p)[0], 1), round(bbox(p)[3] - bbox(p)[1], 1)] for p in PARTS},
              open("/home/claude/cart/production_rev01/flat_blanks.json", "w"), indent=0)   # review 02: bom.py reads the blanks from here
    for p in PARTS:
        x0, y0, x1, y1 = bbox(p)
        print(f"{p['ref']:3s} {x1 - x0:8.1f} x {y1 - y0:7.1f}  holes {len(p['holes'])}  bends {len(p['bends'])}  {fname(p)}")
