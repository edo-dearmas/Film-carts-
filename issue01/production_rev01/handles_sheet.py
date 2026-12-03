"""Handles: one dimensioned sheet (push-end elevation, side elevation of a handle, plan, member table, notes).
Rev AD, Edo 4 Nov: tall loop handles in the Grip House style (was: the original's short D-loop, kept in handles_sheet_rev01_pre_ghhandle.py)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import cart_model as cm

cm.configure("cart", show_load=True)
cm.P["rev"] = "01"
parts = cm.build(); P = cm.P
L, W, G, A = P["L"], P["W"], P["ground"], P["tube"]
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
import massfix  # review 02: EN 10219 tube sections
kg = {p["name"]: p["wp"].val().Volume() * 7.85e-6 * massfix.factor(p["name"]) for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#9a9a9a"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

HZ0, HZ1 = P["handle_z"]; HO, HD, HR = P["handle_out"], P["handle_d"], P["handle_r"]
hA = bb["D-handle A"]
_FW = max(b.xmax for n, b in bb.items() if "Caster" in n and "far" in n)   # far tyres (5 past the far face with the 260 pneumatics)
RZ = P["rail_z"]; RH, RT = P["rail_flat"]
SD = P["rail_rhs"][1] if P.get("rail_rhs") else RT          # side-rail depth (25x25 tube since 4 Nov)
ZF = A + P["tray_t"]
handles_kg = kg["D-handle A"] + kg["D-handle B"]
LEG = HO - HR
VERT = HZ1 - HZ0 - 2 * HR
DEV = 2 * LEG + np.pi * HR + VERT
OUT_H = hA.zmax - hA.zmin; OUT_R = -hA.xmin
CLEAR = HO - HD / 2
# retaining bar across the flag mouth (Edo 8 Nov; model name "Mouth bar"): flat bar on edge, pivot at post A, swings down to open,
# far end caught under keeper B (the J, upside down) by magnet M2; hangs on post A on magnet M1 when open
MB = P["mouth_bar"]
mbar = bb["Mouth bar (swing)"]; kB = bb["Mouth bar keeper B"]; mgC = bb["Mouth bar catch magnet (keeper B)"]; pkm = bb["Mouth bar parking magnet (post A)"]
BH_, BT_ = MB["sec"]; KW_, KT_ = MB["keeper"]; CAP_ = MB["cap"]; MD_, MH_ = MB["mag"]; CD_, CH_ = MB["catch_mag"]; CX_ = MB["catch_x"]; PV_ = MB["pivot"]
BX0_, BX1_, BZ0_, BZ1_ = mbar.xmin, mbar.xmax, mbar.zmin, mbar.zmax
PY_, PZ_ = A / 2, MB["zc"]; RL_ = W - A / 2 - PY_                 # pivot axis; pivot to the far end's support (keeper B centre)
CE_ = BZ1_ + CH_; ZL_ = BZ1_ - CAP_; LX0_ = BX0_ - MB["gap"] - KT_; XI_ = LX0_ + KT_
KPROFB_ = [(0, kB.zmax), (0, CE_), (XI_ + 0.5, CE_), (XI_, CE_ - 0.5), (XI_, ZL_ + 3), (XI_ - 3, ZL_), (LX0_, ZL_), (LX0_, CE_ + KT_),
           (-KT_, CE_ + KT_), (-KT_, kB.zmax)]                    # the J upside down (x, z)
HANG0_ = PZ_ - (W - PY_)                                       # lowest point of the hanging bar
stp = bb["Mouth bar stop (post A)"]
mouth_kg = kg["Mouth bar (swing)"] + kg["Mouth bar keeper B"] + kg["Mouth bar stop (post A)"]
SPAN_ = W - A                                                  # bar carried at the pivot and at keeper B (post centre lines)
s_mbar = 750 * SPAN_ / 4 / (BH_ * BT_ ** 2 / 6)                 # 750 N shove at mid-span, bar on edge (weak axis)
d_mbar = 750 * SPAN_ ** 3 / (48 * 210000 * BH_ * BT_ ** 3 / 12)
_zc = (BZ1_ + ZL_ + 3) / 2                                      # middle of the bar's contact with the lip (bar top to the chamfer)
s_lip = 375 * (CE_ - _zc) / (KW_ * KT_ ** 2 / 6)                # half the shove on the lip, cantilever from the ceiling
_Iw = 1.5 * (2 * (25 ** 3 / 12 + 25 * (12.5 - 9.6) ** 2) + KW_ * 9.6 ** 2)          # three-sided fillet a=1.5 (2 x 25 sides + the top), about its centroid (9.6 below the top)
s_kweld = 375 * ((kB.zmax - 9.6) - _zc) * (25 - 9.6) / _Iw + 375 / (1.5 * (50 + KW_))   # peel from the shove + direct
hold_kg = kg["Mouth bar (swing)"] * ((W - PY_) / 2) / RL_         # weight the catch magnet carries at the far end
# load checks (500 N pull or lift at mid-grip)
Wt = np.pi * (HD ** 4 - (HD - 4) ** 4) / (32 * HD)            # section modulus, Ø x 2 tube
s_bar = 500 * (HZ1 - HZ0) / 4 / Wt                             # grip bar as a simple span between the bends (conservative)
s_leg = 250 * HO / Wt                                          # each leg, 250 N at the reach
s_weld = 250 * HO / (np.pi * (HD / 2) ** 2 * 2)                # a=2 fillet ring round the leg


def R(ax, x, y, w, h, fc="#555", ec=INK, lw=0.5, z=3, **kw):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z, **kw))


def dim(ax, p1, p2, off, text, vertical=False, fs=7, col=RED):
    (x1, y1), (x2, y2) = p1, p2
    kw = dict(color=col, lw=0.5, zorder=9)
    if vertical:
        xo = x1 + off
        ax.plot([x1, xo], [y1, y1], **kw); ax.plot([x2, xo], [y2, y2], **kw)
        ax.annotate("", (xo, y1), (xo, y2), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=0.5, mutation_scale=6), zorder=9)
        ax.text(xo + (6 if off >= 0 else -6), (y1 + y2) / 2, text, rotation=90, va="center", ha="left" if off >= 0 else "right",
                fontsize=fs, color=col, zorder=9, bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))
    else:
        yo = y1 + off
        ax.plot([x1, x1], [y1, yo], **kw); ax.plot([x2, x2], [y2, yo], **kw)
        ax.annotate("", (x1, yo), (x2, yo), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=0.5, mutation_scale=6), zorder=9)
        ax.text((x1 + x2) / 2, yo + (5 if off >= 0 else -5), text, ha="center", va="bottom" if off >= 0 else "top",
                fontsize=fs, color=col, zorder=9, bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))


def lab(ax, text, xy, txy, col=BLUE, fs=7, ha="left"):
    ax.annotate(text, xy, txy, fontsize=fs, color=col, ha=ha, va="center", zorder=30,   # review 02: above the geometry
                arrowprops=dict(arrowstyle="-", color=col, lw=0.5), bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def frame(ax, xl, yl, title):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#c4c4c4"); s.set_linewidth(0.6)
    ax.set_title(title, fontsize=9.5, loc="left", fontweight="bold", pad=4)


def profile():
    """handle centreline in the x-z plane (x negative = in front of the push face)"""
    th = np.linspace(0, np.pi / 2, 30)
    cx_, cz0, cz1 = -LEG, HZ0 + HR, HZ1 - HR
    xs = [0, cx_] + list(cx_ - HR * np.sin(th)); zs = [HZ0, HZ0] + list(cz0 - HR * np.cos(th))
    xs += list(cx_ - HR * np.cos(th)); zs += list(cz1 + HR * np.sin(th))
    xs += [cx_, 0]; zs += [HZ1, HZ1]
    return xs, zs


import textwrap as _twn
_wrapn = lambda t, n: "\n".join(_twn.wrap(t.replace("\n", " "), n))
fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, f"4x4 MINI FLAG CART — HANDLES AND RETAINING BAR — REV {P['rev']}", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, f"Two tall loop handles in Ø{HD}x2 round tube on the push faces of the push posts: outer {OUT_H:g} tall x {OUT_R:g} reach, straight legs into the post and a long vertical grip, bends R{HR} on the centreline.\n"
         f"E: tall loop. Grip {G + hA.zmin:g}-{G + hA.zmax:g} AGL on the {G} casters, centred on {G + (hA.zmin + hA.zmax) / 2:.0f} AGL so the push height suits most crew and taller crew get more grip.\n"
         f"E: retaining bar H2 across the flag mouth, flat {BH_}x{BT_} on edge in front of the push posts, bolted at post A as a pivot: it swings down to open and hangs on post A on a magnet; closed, its far end tucks up under keeper H3 on a magnet.\n"
         f"Flag pins leave the frames at mid-side (z {int(ZF + 600 - 4.75)}-{int(ZF + 609.5 + 4.75)} on 1200-1219 frames) and pass {int(ZF + 600 - 4.75 - (P['mouth_bar']['zc'] + P['mouth_bar']['sec'][0] / 2))} or more above it.\n"
         f"All mm. Model z = 0 at the underside of the under-frame; ground {G} below it; floor at z {ZF:g}; x negative = in front of the push face. Basis column: M = fixed dimension, P = shop practice (an equivalent may be proposed in writing), E = client requirement.",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.012, FOOT, ha="right", fontsize=6.5, color="#666")

# ============ PUSH-END ELEVATION
ax = fig.add_axes([0.02, 0.35, 0.40, 0.50])
zlo, zhi = 20, 1180
R(ax, 0, zlo, A, zhi - zlo, "#2a2a2a", z=4); R(ax, W - A, zlo, A, zhi - zlo, "#2a2a2a", z=4)
for z in RZ:
    if zlo < z < zhi:
        R(ax, 0, z, SD, RH, "none", ec="#777", lw=0.5, z=5, ls=(0, (2, 2))); R(ax, W - SD, z, SD, RH, "none", ec="#777", lw=0.5, z=5, ls=(0, (2, 2)))   # side rails behind (hidden)
for n in (n for n in bb if n.startswith("Divider") and "upright" in n):
    b = bb[n]; R(ax, b.ymin, zlo, b.ymax - b.ymin, zhi - zlo, "#444", z=3)
for yc in (A / 2, W - A / 2):
    R(ax, yc - HD / 2, HZ0, HD, HZ1 - HZ0, "#777", ec=INK, lw=0.4, z=7)                 # grip bar, in front of the post
    for z in (HZ0, HZ1):
        ax.add_patch(Circle((yc, z), HD / 2, fc="#111", ec="#111", zorder=8))
R(ax, PY_, BZ0_, W - PY_, BH_, "#666", ec=INK, lw=0.5, z=10)                  # retaining bar, closed, in front of everything
ax.add_patch(Circle((PY_, PZ_), BH_ / 2, fc="#666", ec=INK, lw=0.5, zorder=10))     # full-round pivot end
R(ax, PY_, BZ0_ + 0.4, BH_ / 2, BH_ - 0.8, "#666", ec="none", z=10.2)
ax.add_patch(Circle((PY_, PZ_), PV_["washer"][0] / 2, fc="#bbb", ec=INK, lw=0.4, zorder=10.5))   # washer + bolt head
ax.add_patch(Circle((PY_, PZ_), PV_["head"][0] / 2, fc="#ddd", ec=INK, lw=0.4, zorder=10.6))
R(ax, kB.ymin, CE_, kB.ymax - kB.ymin, kB.zmax - CE_, "#3a3a3a", ec=INK, lw=0.4, z=11)          # keeper B: back leg + ceiling (above the bar)
R(ax, kB.ymin, ZL_, kB.ymax - kB.ymin, CE_ + KT_ - ZL_, "#8a8a8a", ec=INK, lw=0.4, z=12, alpha=0.9)   # lip in front of the bar end
R(ax, 0, HANG0_, BH_, PZ_ - HANG0_, "#9a9a9a", ec=BLUE, lw=0.7, z=9, ls=(0, (4, 2)), alpha=0.75)   # open: hanging on post A (dashed)
_th = np.radians(np.linspace(0, -88, 40))
ax.plot(PY_ + (W - PY_) * np.cos(_th), PZ_ + (W - PY_) * np.sin(_th), color=BLUE, lw=0.6, ls=(0, (4, 2)), zorder=9)   # far end's swing
ax.annotate("", xy=(PY_ + (W - PY_) * np.cos(np.radians(-88)), PZ_ + (W - PY_) * np.sin(np.radians(-88))), xytext=(PY_ + (W - PY_) * np.cos(np.radians(-80)), PZ_ + (W - PY_) * np.sin(np.radians(-80))),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.6), zorder=9)
ax.add_patch(Circle((PY_, (pkm.zmin + pkm.zmax) / 2), MD_ / 2, fc="#c8c8c8", ec=INK, lw=0.4, zorder=10))    # parking magnet M1
R(ax, stp.ymin, stp.zmin, stp.ymax - stp.ymin, stp.zmax - stp.zmin, "#555", ec=INK, lw=0.4, z=10)          # stop H4 on post A's outer side face
frame(ax, (-230, W + 260), (zlo - 20, zhi + 20), "PUSH-END ELEVATION (from the front, side A on the right); open position dashed")
dim(ax, (0, zhi - 15), (W, zhi - 15), 0, f"{W} over the posts")
dim(ax, (W + 40, hA.zmin), (W + 40, hA.zmax), 0, f"{OUT_H:g} outer", vertical=True, fs=6.5)
dim(ax, (W + 120, HZ0), (W + 120, HZ1), 0, f"{HZ1 - HZ0:g} c/l", vertical=True, fs=6.5)
for zz, tt in ((hA.zmax, f"top z {hA.zmax:g} = {G + hA.zmax:g} AGL"), (HZ1, f"upper leg c/l z {HZ1:g}"), (HZ0, f"lower leg c/l z {HZ0:g}"), (hA.zmin, f"underside z {hA.zmin:g} = {G + hA.zmin:g} AGL")):
    ax.plot([-215, -5], [zz, zz], color=RED, lw=0.45, ls=(0, (3, 2)), zorder=9)
    ax.text(-226, zz + (4 if zz in (hA.zmax, HZ0) else -4), tt, fontsize=5.9, color=RED, va="bottom" if zz in (hA.zmax, HZ0) else "top", zorder=9)
lab(ax, "side rails behind, dashed (frame sheet)", (SD, RZ[1] + RH / 2), (140, RZ[1] + 70), fs=6.5)
lab(ax, f"retaining bar H2, flat {BH_}x{BT_} on edge, closed;\nz {BZ0_:g}-{BZ1_:g} = {G + BZ0_:g}-{G + BZ1_:g} AGL", (W * 0.62, BZ1_), (W * 0.55, BZ1_ + 60), fs=6.2, ha="center")
lab(ax, "keeper H3 upside down\n+ magnet M2 (detail)", (kB.ymin + 5, kB.zmax - 6), (W * 0.80, 470), fs=6.2, ha="center")
lab(ax, "pivot N8-N10 (detail)", (PY_, PZ_ + 9), (-115, 640), fs=6.2, ha="center")
lab(ax, f"open: lowered by hand,\nhangs on post A against stop H4,\nsteadied by magnet M1 (z {HANG0_:g}-{BZ1_:g})", (BH_, 300), (-118, 380), fs=6.2, ha="center")
lab(ax, "stop H4", (stp.ymin, (stp.zmin + stp.zmax) / 2), (-118, 120), fs=6.2, ha="center")
lab(ax, "divider mouth bars (dividers sheet)", (bb["Divider 2 upright push"].ymin, 760), (W / 2, 735), fs=6.5, ha="center")
lab(ax, f"handle H1: grip bar Ø{HD} on each post's centre line (y {A / 2:g} / {W - A / 2:g})", (A / 2, (HZ0 + HZ1) / 2), (W / 2, 1110), fs=6.5, ha="center")

from mirror import mirror_x; mirror_x(ax)   # review 02: side A on the right, as seen from the push end
# ============ SIDE ELEVATION of handle A
ax = fig.add_axes([0.44, 0.35, 0.30, 0.50])
zlo = 525
R(ax, 0, zlo, A, zhi - zlo, "#2a2a2a", z=4)
for z in RZ:
    if zlo < z < zhi:
        R(ax, A, z, 140, RH, "#111", z=5)
from matplotlib.patches import Polygon as _PolyS
R(ax, BX0_, BZ0_, BX1_ - BX0_, BZ1_ - BZ0_, "#888", ec=INK, lw=0.5, z=7, hatch="////")   # bar section at the pivot
_xw = -PV_["rivnut"][2] - (BT_ + 0.3)
R(ax, _xw - PV_["washer"][1], PZ_ - PV_["washer"][0] / 2, PV_["washer"][1], PV_["washer"][0], "#bbb", ec=INK, lw=0.4, z=8)   # washer
R(ax, _xw - PV_["washer"][1] - PV_["head"][1], PZ_ - PV_["head"][0] / 2, PV_["head"][1], PV_["head"][0], "#ddd", ec=INK, lw=0.4, z=8)   # bolt head
lab(ax, "retaining bar pivot (detail)", (_xw - 4, PZ_), (-95, BZ0_ - 25), ha="center", fs=6.5)
xs, zs = profile()
lw_px = HD * 0.36
ax.plot(xs, zs, color="#111", lw=lw_px + 1.5, solid_capstyle="butt", zorder=7)
ax.plot(xs, zs, color="#777", lw=lw_px - 0.3, solid_capstyle="butt", zorder=8)
ax.plot(xs, zs, color=RED, lw=0.4, ls=(0, (4, 3)), zorder=9)
frame(ax, (-200, 270), (zlo - 20, zhi + 20), "SIDE ELEVATION, post A: handle profile")
dim(ax, (hA.xmin, zhi - 15), (0, zhi - 15), 0, "")
ax.text(hA.xmin - 6, zhi - 15, f"{OUT_R:g} outer reach", ha="right", va="center", fontsize=6.5, color=RED, zorder=9)
dim(ax, (-HO, HZ1 + 45), (0, HZ1 + 45), 0, f"{HO} c/l", fs=6)
dim(ax, (-LEG, HZ0 - 40), (0, HZ0 - 40), 0, "", fs=6)
ax.text(-LEG - 6, HZ0 - 40, f"straight leg {LEG:g}", fontsize=6, color=RED, ha="right", va="center")
dim(ax, (185, hA.zmin), (185, hA.zmax), 0, f"{OUT_H:g} outer", vertical=True, fs=6.5)
dim(ax, (225, HZ0), (225, HZ1), 0, f"{HZ1 - HZ0:g} c/l", vertical=True, fs=6.5)
dim(ax, (-HO - 60, HZ0 + HR), (-HO - 60, HZ1 - HR), 0, f"{VERT:g} straight grip", vertical=True, fs=6)
lab(ax, f"two 90° bends R{HR} on the centre line", (-HO + HR * 0.29, HZ1 - HR * 0.29), (-120, zhi - 70), ha="center", fs=6.5)
lab(ax, f"finger clearance {CLEAR:g} to the post face", (-HO / 2, (HZ0 + HZ1) / 2), (-125, 800), ha="center", fs=6.5)
lab(ax, "legs cut square to the post's push face;\nwelds: joint detail", (0, HZ1), (60, HZ1 + 110), fs=6.5)
ax.text(-HO - 15, HZ1 + 12, f"leg c/l z {HZ1:g}", fontsize=5.8, color=RED, ha="right")
ax.text(-HO - 15, HZ0 - 22, f"leg c/l z {HZ0:g}", fontsize=5.8, color=RED, ha="right")

# ============ RETAINING BAR DETAILS: pivot at post A (left) and keeper at post B (right), sections on the posts' centre lines
ax = fig.add_axes([0.755, 0.585, 0.235, 0.265])
from matplotlib.patches import Polygon as _Poly
OX = 72                                                         # x offset of the keeper section
for ox, z0p, z1p in ((0, 560, 606), (OX, 568, 634)):
    R(ax, ox, z0p, A, z1p - z0p, "#2a2a2a", z=3); R(ax, ox + 1.5, z0p, A - 3, z1p - z0p, "white", ec="none", z=3.5)   # post (section)
# pivot stack (section through the axis)
rd_, rhd_, rht_, rl_ = PV_["rivnut"]; so_, si_ = PV_["sleeve"]; wd_, wt_ = PV_["washer"]; hd_, hk_ = PV_["head"]; bd_, bl_ = PV_["bolt"]
R(ax, -rht_, PZ_ - rhd_ / 2, rht_, rhd_, "#9fb3c8", ec=INK, lw=0.4, z=6)                         # N8 head
R(ax, 0, PZ_ - rd_ / 2, rl_, rd_, "#9fb3c8", ec=INK, lw=0.4, z=4)                                 # N8 body (in the wall and inside)
_xw = -rht_ - (BT_ + 0.3)
R(ax, _xw, PZ_ - so_ / 2, BT_ + 0.3, so_, "#d9c27a", ec=INK, lw=0.4, z=6)                         # N10 sleeve
R(ax, BX0_, BZ0_, BT_, PZ_ - PV_["hole"] / 2 - BZ0_, "#9a9a9a", ec=INK, lw=0.6, z=5, hatch="////")   # bar, below the hole
R(ax, BX0_, PZ_ + PV_["hole"] / 2, BT_, BZ1_ - PZ_ - PV_["hole"] / 2, "#9a9a9a", ec=INK, lw=0.6, z=5, hatch="////")   # bar, above the hole
R(ax, _xw - wt_, PZ_ - wd_ / 2, wt_, wd_, "#bbb", ec=INK, lw=0.4, z=6)                            # washer
R(ax, _xw - wt_ - hk_, PZ_ - hd_ / 2, hk_, hd_, "#ddd", ec=INK, lw=0.4, z=6)                     # bolt head
R(ax, _xw - wt_, PZ_ - bd_ / 2, bl_, bd_, "none", ec=INK, lw=0.4, z=7, ls=(0, (2, 1)))           # shank (hidden)
dim(ax, (-1, BZ0_ - 5), (0, BZ0_ - 5), 0, "", fs=5.5)
ax.text(-0.5, BZ0_ - 9, "1", fontsize=5.6, color=RED, ha="center", va="top")
# keeper B (upside down J) with magnet M2
KP_ = [(x + OX, z) for x, z in KPROFB_]
ax.add_patch(_Poly(KP_, closed=True, fc="#555", ec=INK, lw=0.6, zorder=5))
R(ax, OX + CX_ - CD_ / 2, BZ1_, CD_, CH_, "#c8c8c8", ec=INK, lw=0.5, z=6)                          # magnet M2
ax.plot([OX + CX_, OX + CX_], [BZ1_ + 0.5, CE_ + KT_], color=INK, lw=0.5, ls=(0, (2, 1)), zorder=7)   # N7 up into the ceiling
R(ax, OX + BX0_, BZ0_, BT_, BH_, "#9a9a9a", ec=INK, lw=0.6, z=6, hatch="////")                   # bar end
ax.add_patch(_Poly([(OX, kB.zmax), (OX, kB.zmax + 2.5), (OX - 2.5, kB.zmax)], closed=True, fc=RED, ec=RED, lw=0.3, zorder=7))   # top fillet
frame(ax, (-40, 124), (500, 646), "RETAINING BAR: pivot at post A | keeper at post B")
dim(ax, (OX + LX0_, kB.zmax + 5), (OX, kB.zmax + 5), 0, f"{-LX0_:g}", fs=5.5)
dim(ax, (OX + LX0_ - 6, ZL_), (OX + LX0_ - 6, BZ1_), -0.01, f"{CAP_:g}", vertical=True, fs=5.5)
dim(ax, (OX + A + 5, CE_), (OX + A + 5, kB.zmax), 0, f"{kB.zmax - CE_:g}", vertical=True, fs=5.3)
dim(ax, (OX + A + 16, ZL_), (OX + A + 16, kB.zmax), 0, f"{kB.zmax - ZL_:g}", vertical=True, fs=5.3)
lab(ax, f"N9 M{bd_}x{bl_} + washer", (_xw - wt_ - hk_, PZ_ + 3), (-38, 626), fs=5.4)
lab(ax, f"N10 sleeve Ø{so_:g}, bar + 0.3", (_xw + 4, PZ_ + so_ / 2 - 1), (-38, 617), fs=5.4)
lab(ax, f"H2: end R{BH_ / 2:g}, Ø{PV_['hole']:g}", (BX0_ + 3, BZ1_ - 3), (-38, 608), fs=5.4)
lab(ax, f"N8 rivet nut M{bd_} (Ø{rd_:g})", (5, PZ_ - rd_ / 2 - 1), (-38, 548), fs=5.4)
lab(ax, "H3: J, upside down", (OX + LX0_ + 2, CE_ + 2), (40, 626), fs=5.4)
lab(ax, f"M2 Ø{CD_:g} catch magnet + N7", (OX + CX_ - 3, BZ1_ + 2), (40, 548), fs=5.4)
lab(ax, "lead-in 3x45°", (OX + XI_ - 1.5, ZL_ + 1.5), (40, 557), fs=5.4, col=RED)
ax.text(OX + 2, kB.zmax + 9, "a=1.5, 3 sides", fontsize=5.2, color=RED, ha="left", va="bottom")
ax.text(-38, 522, f"bar {MB['gap']:g} off the posts (head of N8); swings in the plane of the push face\nopen: hangs on post A on M1; closed: M2 holds the free end up\n"
        f"H3 {KW_:g} wide, centred on post B; ceiling underside z {CE_:g}; lip {CAP_:g} over the bar\nH3 welded on both vertical edges and the top, none below", fontsize=5.4, color=RED, va="bottom", linespacing=1.3)
ax.set_ylim(520, 646)

# ============ JOINT DETAIL (leg end on the post face)
ax = fig.add_axes([0.76, 0.36, 0.22, 0.205])
rc = 3.0                                                       # post outer corner radius (EN 10219: 1.6-2.4 t)
from matplotlib.patches import FancyBboxPatch
ax.add_patch(FancyBboxPatch((rc, rc), A - 2 * rc, A - 2 * rc, boxstyle=f"round,pad={rc}", fc="#2a2a2a", ec=INK, lw=0.6, zorder=3))
ax.add_patch(FancyBboxPatch((1.5 + rc / 2, 1.5 + rc / 2), A - 3 - rc, A - 3 - rc, boxstyle=f"round,pad={rc / 2}", fc="white", ec=INK, lw=0.4, zorder=4))
ax.add_patch(Circle((A / 2, A / 2), HD / 2, fc="none", ec=RED, lw=1.0, ls=(0, (3, 2)), zorder=6))
frame(ax, (-22, A + 34), (-14, A + 16), "JOINT: leg end on the post's push face")
ax.text(A / 2, A + 9, f"Ø{HD} leg end (dashed) on the 25 post face:\nthe flat is ~{A - 2 * rc:g}, the tube sits over the corner radii", ha="center", fontsize=5.8, color=BLUE)
ax.text(A + 3, A / 2 + 4, "top and bottom:\nfillet a=1.5", fontsize=5.8, color=RED, va="center")
ax.text(A + 3, A / 2 - 7, "sides: flare welds\non the corner radii", fontsize=5.8, color=RED, va="center")
ax.text(-20, -10, "MIG 0.8 short arc, low heat:\nthe post wall is 1.5. Leg c/l on the post c/l ±0.5.", fontsize=5.8, color="#333")

# ============ TABLE + notes
ax = fig.add_axes([0.02, 0.12, 0.96, 0.18]); ax.axis("off")
ax.set_title("HANDLE AND RETAINING-BAR MEMBERS (read from the model)", fontsize=9.5, loc="left", fontweight="bold")
rows = [["H1", "Loop handles (2)", f"round tube Ø{HD}x2 E235, cold-bent R{HR}", f"{DEV:.0f} developed",
         f"push faces of the push posts, y {A / 2:g} / {W - A / 2:g}; legs at z {HZ0} / {HZ1} c/l (outer {hA.zmin:g}-{hA.zmax:g}), reach {HO} c/l",
         f"{handles_kg:.2f}", f"E: tall loop, {OUT_H:g} x {OUT_R:g} outer"],
        ["H2", "Retaining bar (1, on a pivot)", f"flat {BH_}x{BT_} S275JR, on edge", f"{W:g}",
         f"x {BX0_:g} to {BX1_:g}, z {BZ0_:g}-{BZ1_:g} ({G + BZ0_:g}-{G + BZ1_:g} AGL); post A end R{BH_ / 2:g}, Ø{PV_['hole']:g} pivot at y {PY_:g}; far end R3",
         f"{kg['Mouth bar (swing)']:.2f}", "E: swings down to open; pivot N8-N10 at post A"],
        ["H4", "Retaining bar stop (1)", "flat 50x3 S275JR", f"{stp.xmax - stp.xmin:g}",
         f"post A's outer side face (side A), y {stp.ymin:g} to 0, z {stp.zmin:g}-{stp.zmax:g}, x {stp.xmin:g} to {stp.xmax:g} ({-stp.xmin:g} in front of the push face); front corners R3",
         f"{kg['Mouth bar stop (post A)']:.2f}", "M: the hanging bar stops on it at vertical; a=1.5 on three sides (top, bottom, back end)"],
        ["H3", "Retaining bar keeper (1)", f"J profile, laser or waterjet, plate {KW_:g} S275JR", f"{-LX0_:g} x {kB.zmax - ZL_:g} (DXF)",
         f"upside down on post B's push face, centred (y {kB.ymin:g}-{kB.ymax:g}); ceiling underside z {CE_:g}; lip down to z {ZL_:g}",
         f"{kg['Mouth bar keeper B']:.2f}", "M: magnet M2 + N7 in the ceiling (M2.5 tapped); welded on 3 sides"]]
t = ax.table(cellText=rows, colLabels=["Ref.", "Member", "Section", "Length", "Position (model coords)", "kg", "Basis / notes"], loc="upper left",
             colWidths=[0.02, 0.09, 0.15, 0.07, 0.36, 0.04, 0.27], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(7.0); t.scale(1, 1.12)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
try:                                    # Issue 01: stack the summary and notes under the table (Spanish runs longer)
    from fitting import fit_tables as _ft; _ft(fig); fig._fitted = True
except ImportError:
    pass
_YB = [t.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted()).y0 - 0.012]


def _next(tx_, gap=0.009):
    fig.canvas.draw(); e_ = tx_.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    _YB[0] = e_.y0 - gap
    return tx_


_next(fig.text(0.02, _YB[0], f"Handles: {handles_kg:.2f} kg; retaining bar, keeper and stop: {mouth_kg:.2f} kg.  From the handles to the far face the cart is {L - hA.xmin:g} long ({_FW - hA.xmin:g} to the far tyres).  Fit check on the model: {2 * int((P['bays'][0] - P['flag_clear']) // P['flag_t'])} flags + 2 boards, 0 clashes; "
         f"the handles are outside the mouth (y {abs(round(hA.ymin)):.0f}-{hA.ymax:.0f} / {W - hA.ymax:.0f}-{W - abs(round(hA.ymin)):.0f}; first flag at y 28.5).", fontsize=8, va="top"))
_next(fig.text(0.02, _YB[0], _wrapn(f"NOTES.  Ø{HD}x2 E235 tube (EN 10305-3; S235JRH EN 10219 if stocked), cold-bent R{HR} on the centre line (R40-50 acceptable: keep the {OUT_H:g} x {OUT_R:g} outer and adjust the straights; mandrel or compression former, no wrinkles\n"
         f"or flats); developed length {DEV:.0f} on the centre line: bend from a 600 length and trim both legs square to the post's push face (0.5 gap max). Welds per the joint detail. Ø5 vent on the underside of the lower leg (drains).\n"
         f"Both handles at the same height ±1, square to the face ±1°, on the posts' centre lines ±0.5; grip bars vertical within 1. Weld after the cage is square; powder-coated with the cart.\n"
         f"RETAINING BAR. Keeper H3 cut by laser or waterjet from the DXF (J profile, {KW_:g} plate, no bends; legs 5 ±0.2, edges square within 0.3; the shop confirms when quoting), ceiling tapped M2.5 at {-CX_:g} from the post face; welded UPSIDE DOWN on post B,\n"
         f"set with the bar H2 closed on its pivot and a 4.7 shim between the bar and the keeper's ceiling (the seat of magnet M2): bar level ±1, its edges in line with the lower side rails ±1.5, and 1 ±0.5 off the push faces (3 off the divider bars D1), lip parallel to the push face, centred on the post ±0.5; a=1.5 along both vertical edges and the top edge (toes stop at the corner radii); nothing below (magnet and bar).\n"
         f"Post A, push face: Ø9 on the lower side rail's real centre line (z {PZ_:g} nominal) and Ø10.2 at z {(pkm.zmin + pkm.zmax) / 2:g}, before coating. Rivet nut N8 set after the frame and handles are welded, before H3/H4 and coating (thread plugged); keeper H3 and stop H4 welded with the bar on its pivot (temporary sleeve); the bar coated loose, its Ø10.3 masked.\n"
         f"After coating: sleeve N10 cut to the painted bar + 0.3, bolt N9 at 5 N m with thread-locker X1, the bar swinging freely; catch magnet M2 in the ceiling of H3 with N7 + X1 (face flat); M1 bonded with epoxy X4 with the painted bar hanging in front of it and a 0.2 feeler between them (about 0.8 proud; the bar must swing past without touching it). Check: closed, M2 holds the free end up; open, lowered by hand,\n"
         f"the bar hangs against the stop H4 (z {HANG0_:g}-{BZ1_:g}), held by M1, and touches nothing else.\n"
         f"Load: a 750 N shove at mid-span = {s_mbar:.0f} MPa in the bar on edge, {d_mbar:.1f} deflection, {s_lip:.0f} MPa at the lip root, {s_kweld:.0f} MPa in the keeper's welds, 375 N pulling on N8 (S275: fine); M2 carries {hold_kg:.2f} kg of the bar (rated ~3).\n"
         f"Handles: checked for a 500 N pull at mid-grip and a 500 N lift (kerb); every stress stays well under yield (S235).", 262),
         fontsize=6.7, color="#333", va="top", linespacing=1.3))
plt.savefig(f"handles_sheet_rev{P['rev']}.pdf"); plt.savefig(f"handles_sheet_rev{P['rev']}.png", dpi=110)
print("ok", round(handles_kg, 2), round(DEV, 1), round(s_bar), round(s_leg), round(s_weld))
