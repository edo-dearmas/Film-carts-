"""Dividers: one dimensioned sheet (mouth elevation from the push end, plan at rail level, long section through a slot,
member table, fit check). Three 16x16 bars at the mouth and one horizontal bar per line at the upper-rail level to the far crossbar
(Edo, after the Grip House Mini 4x4 Cart Basic: no floor or top strips); two board slots, two flag bays."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
import cart_model as cm

cm.configure("cart", show_load=True)
cm.P["rev"] = "01"
parts = cm.build(); P = cm.P
L, W, G, A = P["L"], P["W"], P["ground"], P["tube"]
TT, RIM = P["tray_t"], P["tray_rim"]
ZF = A + TT
D, DT = P["div"], P["div_t"]
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
import massfix  # review 02: EN 10219 tube sections
kg = {p["name"]: p["wp"].val().Volume() * 7.85e-6 * massfix.factor(p["name"]) for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#9a9a9a"; GOLD = "#d9c27a"; PURPLE = "#c9b4d9"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

ups = sorted((p for p in parts if p["name"].startswith("Divider") and "upright" in p["name"]), key=lambda p: bb[p["name"]].ymin)
mids = sorted((p for p in parts if p["name"].startswith("Divider") and "mid rail" in p["name"]), key=lambda p: bb[p["name"]].ymin)
MIDLEN = round(bb[mids[0]["name"]].xmax - bb[mids[0]["name"]].xmin, 1)   # mid bar length, read from the model
flags = [p for p in parts if p["name"].startswith("4x4 flag")]
mirrors = [p for p in parts if p["name"].startswith("4x4 mirror")]
bays = P["bays"]
bay_y = []; y = A
for i, b_ in enumerate(bays):
    bay_y.append((y, b_)); y += b_ + (D if i < 3 else 0)
up = bb[ups[0]["name"]]; md = bb[mids[0]["name"]]
RZ = P["rail_z"]; RH, RT = P["rail_flat"]; FH = P.get("far_upper_h", RH)
SD = P["rail_rhs"][1] if P.get("rail_rhs") else RT          # side-rail depth (25x25 tube since 4 Nov)
zc_top = bb["Gel deck frame long A"].zmax
mf, mt = P["mirror"]
NFL = int((bays[0] - P["flag_clear"]) // P["flag_t"])   # flags per bay, counted as the model's fit check counts them
FLW = NFL * P["flag_t"]; SLOT = bays[1]; BAT = bays[0] - 9;   # go-batten: the flags need FLW + 4; the old "bay - 2" left no margin for the 490, plumb and straightness
FLW = NFL * P["flag_t"]; PITCH = SLOT + D; LIN = P.get("mirror_lining", 0)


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


def chain(ax, hs, v, fs=6.5, col=RED, tick=10, labels=None):
    ax.plot([min(hs), max(hs)], [v, v], color=col, lw=0.5, zorder=9)
    for h in hs:
        ax.plot([h, h], [v - tick, v + tick], color=col, lw=0.5, zorder=9)
    for i, (a, b) in enumerate(zip(hs[:-1], hs[1:])):
        ax.text((a + b) / 2, v + tick + 3, labels[i] if labels else f"{abs(b - a):g}", ha="center", va="bottom", fontsize=fs, color=col, zorder=9)


def lab(ax, text, xy, txy, col=BLUE, fs=7, ha="left", relpos=None, under=False):
    if under:   # leader below the dimension texts (their white boxes mask it where it crosses them)
        ax.plot([txy[0], xy[0]], [txy[1], xy[1]], color=col, lw=0.5, zorder=8)
        ax.text(txy[0], txy[1], text, fontsize=fs, color=col, ha=ha, va="center", zorder=30, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
        return
    ax.annotate(text, xy, txy, fontsize=fs, color=col, ha=ha, va="center", zorder=30,   # review 02: above the geometry
                arrowprops=dict(arrowstyle="-", color=col, lw=0.5, **({"relpos": relpos} if relpos else {})), bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def balloon(ax, n, xy, txy, r=None, note=False):
    """part balloon: a circle with the cut-list ref; note flag (note=True): a square with the note number. Fixed paper size (Issue 01 check)."""
    s_ = str(n)
    ax.annotate(s_, xy, txy, ha="center", va="center", fontsize=7, color=BLUE, fontweight="bold", zorder=12,
                bbox=dict(boxstyle=("square,pad=0.35" if note else "circle,pad=0.28"), fc="white", ec=BLUE, lw=0.8),
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6, shrinkA=0, shrinkB=0))


def frame(ax, xl, yl, title):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#c4c4c4"); s.set_linewidth(0.6)
    ax.set_title(title, fontsize=9.5, loc="left", fontweight="bold", pad=4)


import textwrap as _twn
_wrapn = lambda t, n: "\n".join(_twn.wrap(t.replace("\n", " "), n))
fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, f"4x4 MINI FLAG CART — DIVIDERS — REV {P['rev']}", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, f"Three {D}x{D}x{DT:g} bars 2 back from the push face, floor to {P['H'] - up.zmax:g} under the top of the cage longs (under the gel-shelf tie and base plate), and one {D}x{D} horizontal bar per line at the upper-rail level, from the mouth bar to the upper far crossbar. No floor or top strips.\n"
         f"E: the stacks are held at the mouth and at 2/3 height, like the side rails; the floor is bare.\n"
         f"All mm. Model z = 0 at the underside of the under-frame; ground {G} below it; floor at z {ZF:g}. Basis column: M = fixed dimension, P = shop practice (an equivalent may be proposed in writing), E = client requirement.",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.012, FOOT, ha="right", fontsize=6.5, color="#666")

# ============ MOUTH ELEVATION (from the push end, side A on the left) with the load
ax = fig.add_axes([0.02, 0.33, 0.40, 0.545])
R(ax, 0, G, W, A, "#d9d9d9", ec="#aaa"); R(ax, 0, G + A, W, TT, "#9a9a9a", ec="#777")              # under-frame end + floor
R(ax, 0, G + ZF, TT, RIM, "#111", z=5); R(ax, W - TT, G + ZF, TT, RIM, "#111", z=5)                 # tray side walls
for yc in (0, W - A):
    R(ax, yc, G + 25, A, bb["Upright push A"].zmax - 25, "#2a2a2a", z=6)                             # posts
for z in P["rail_z"]:
    pass
b = bb["Gel deck frame long A"]
for yc in (0, W - A):
    R(ax, yc, G + b.zmin, A, b.zmax - b.zmin, "#4a4a4a", z=6)                                         # cage longs end-on
b = bb["Top long A"]
for yc in (0, W - A):
    R(ax, yc, G + b.zmin, A, b.zmax - b.zmin, "#4a4a4a", z=6)                                         # pan longs end-on
for p in flags:                                                                                        # load (ghost)
    bf = bb[p["name"]]; R(ax, bf.ymin, G + bf.zmin, bf.ymax - bf.ymin, bf.zmax - bf.zmin, GOLD, ec="#a08a30", lw=0.2, z=2)
for p in mirrors:
    bm = bb[p["name"]]; R(ax, bm.ymin, G + ZF, bm.ymax - bm.ymin, mf, PURPLE, ec="#7a5a9a", lw=0.3, z=2)   # the board as labelled: 32 x 1067 on the floor (yoke not drawn)
for p in ups:
    bu = bb[p["name"]]; R(ax, bu.ymin, G + bu.zmin, bu.ymax - bu.ymin, bu.zmax - bu.zmin, "#111", z=7)
for z in RZ:                                                                                          # side rails end-on (flat 25x5)
    R(ax, 0, G + z, SD, RH, "#6a6a6a", z=6); R(ax, W - SD, G + z, SD, RH, "#6a6a6a", z=6)
ax.plot([-60, W + 60], [0, 0], color="#444", lw=0.8)
frame(ax, (-230, W + 470), (-30, G + zc_top + 200), f"MOUTH, from the push end (side A on the right), loaded: {NFL} flags per bay, a board per slot")
# bay chain under the floor line
ys = [A]
for y0_, bw_ in bay_y:
    ys += [y0_ + bw_]
    if y0_ + bw_ < W - A - 1:
        ys += [y0_ + bw_ + D]
chain(ax, ys, G - 60, fs=6.5, labels=[f"{bays[0]:g}", "", f"{bays[1]:g}", "", f"{bays[2]:g}", "", f"{bays[3]:g}"])
ax.text(W / 2, G - 110, f"bays {bays[0]:g} / {bays[1]:g} / {bays[2]:g} / {bays[3]:g}, bars {D} (sum 490); bar centres {D + bays[1]:g} apart", ha="center", fontsize=6.5, color=RED)
dim(ax, (0, G + zc_top + 60), (W, G + zc_top + 60), 40, f"{W}")
dim(ax, (W + 40, G + ZF), (W + 40, G + up.zmax), 40, f"{up.zmax - ZF:g} bar, floor to {P['H'] - up.zmax:g} under the cage-long top", vertical=True, fs=6.5)
dim(ax, (-40, G + ZF), (-40, G + ZF + 1219), -90, f"1219 flag ({bb['Gel bed flat bar 1'].zmin - ZF - 1219:g} spare under the gel bed bars at z {bb['Gel bed flat bar 1'].zmin:g})", vertical=True, fs=6.5)
dim(ax, (-40, G + ZF), (-40, G + ZF + mf), 0, f"{mf} board (yoke off)", vertical=True, fs=6.5)
balloon(ax, "D1", (bb[ups[1]["name"]].ymin + D / 2, G + 160), (-120, G + 160))   # review 02: clear of the flag dimension text
lab(ax, f"board {mt} thick in a\n{bays[1]:g} slot: {bays[1] - mt:g} play", (bay_y[1][0] + bays[1] / 2, G + ZF + 500), (W + 240, G + ZF + 330), fs=6.3, under=True)
lab(ax, f"{NFL} flags x {P['flag_t']:g} = {FLW:g}\nin {bays[0]:g}: {bays[0] - FLW:g} play", (W - A - 60, G + ZF + 900), (W + 240, G + ZF + 900), fs=6.3, under=True)
dim(ax, (W + 40, G + ZF), (W + 40, G + md.zmin), 150, f"{md.zmin - ZF:g} floor to mid bar underside (= upper rail)", vertical=True, fs=6.5)

from mirror import mirror_x; mirror_x(ax)   # review 02: side A on the right, as seen from the push end
# ============ PLAN AT THE FLOOR (push end on the left)
ax = fig.add_axes([0.44, 0.60, 0.55, 0.275])
R(ax, 0, 0, L, W, "#ececec", lw=0.3, z=2)                                                           # bare floor below
for cx_, cy_ in ((0, 0), (0, W - A), (L - A, 0), (L - A, W - A)):
    R(ax, cx_, cy_, A, A, "#2a2a2a", z=6)
R(ax, A, 0, L - 2 * A, SD, "#6a6a6a", z=5); R(ax, A, W - SD, L - 2 * A, SD, "#6a6a6a", z=5)        # upper side rails
R(ax, L - RT, A, RT, W - 2 * A, "#6a6a6a", z=5)                                                       # upper far crossbar
for p in mids:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#8a8a8a", lw=0.3, z=4)
for p in ups:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#111", z=7)
frame(ax, (-200, L + 200), (-170, W + 170), "PLAN AT THE UPPER-RAIL LEVEL: mouth bars, mid bars to the far crossbar, side rails")
dim(ax, (md.xmin, 0), (md.xmax, 0), -70, f"mid bars x {md.xmin:g}-{md.xmax:g} ({md.xmax - md.xmin:g}), to the inner face of the upper far crossbar", fs=6.5)
dim(ax, (up.xmin, W), (up.xmax, W), 40, f"{D}", fs=6)
lab(ax, f"bars 2 back from the push face (clear of the retaining bar), x {up.xmin:g}-{up.xmax:g}, y {bb[ups[0]['name']].ymin:g} / {bb[ups[1]['name']].ymin:g} / {bb[ups[2]['name']].ymin:g} from side A (+{D})", (up.xmin + 6, bb[ups[2]["name"]].ymin + D / 2), (-150, -140), fs=6.5, ha="left", relpos=(0.03, 1.0))
lab(ax, f"mid bars welded to the mouth bar and to the far crossbar; the floor stays bare", (1250, bb[mids[0]["name"]].ymin), (1000, W + 120), fs=6.5, ha="center")
balloon(ax, "D2", (660, bb[mids[0]["name"]].ymin + D / 2), (660, 120))

# ============ LONG SECTION through slot 1 (y = centre of the first slot)
ax = fig.add_axes([0.44, 0.33, 0.55, 0.245])
ycs = bay_y[1][0] + bays[1] / 2
R(ax, 0, G, L, A, "#d9d9d9", ec="#aaa"); R(ax, 0, G + A, L, TT, "#9a9a9a", ec="#777")             # under-frame band + floor
R(ax, up.xmin, G + up.zmin, up.xmax - up.xmin, up.zmax - up.zmin, "#111", z=7)                      # bar (beyond, at y 204-220)
R(ax, md.xmin, G + md.zmin, md.xmax - md.xmin, md.zmax - md.zmin, "#8a8a8a", z=6)                   # mid bar (beyond)
R(ax, L - RT, G + RZ[1] + P.get("far_upper_dz", 0), RT, FH, "#6a6a6a", z=6); R(ax, L - RT, G + RZ[0], RT, RH, "#6a6a6a", z=6)   # far crossbars (cut); the upper one centred on the upper rail
b = bb["Gel deck long A"] if "Gel deck long A" in bb else bb["Gel deck frame long A"]
R(ax, b.xmin, G + b.zmin, b.xmax - b.xmin, b.zmax - b.zmin, "#e3e3e3", ec="#aaa", z=1)             # cage long (beyond)
for p in mirrors[:1]:
    bm = bb[p["name"]]; R(ax, bm.xmax - mf, G + ZF, mf, mf, PURPLE, ec="#7a5a9a", lw=0.3, z=1, alpha=0.5)   # the board itself, 1067 square on the floor
bp = bb["Gel deck far plate"]; R(ax, bp.xmin, G + bp.zmin, bp.xmax - bp.xmin, bp.zmax - bp.zmin, "none", ec=GREY, lw=0.5, ls=(0, (2, 2)), z=4)
ax.plot([-100, L + 100], [0, 0], color="#444", lw=0.8)
frame(ax, (-120, L + 420), (G - 150, G + zc_top + 160), f"LONG SECTION through slot 1 (y = {ycs:g}), board in the slot; bar and mid bar beyond")
dim(ax, (L + 30, G + ZF), (L + 30, G + up.zmax), 40, f"{up.zmax - ZF:g} floor to bar top", vertical=True, fs=6.5)
dim(ax, (L + 30, G + ZF), (L + 30, G + md.zmin), 150, f"{md.zmin - ZF:g} to the mid bar (underside)", vertical=True, fs=6)
dim(ax, (md.xmin, G - 10), (md.xmax, G - 10), -50, f"mid bars x {md.xmin:g}-{md.xmax:g}", fs=6.5)
lab(ax, "bar foot: a=1.5 on three sides, as welded + a bead in front,\nground flush with the push face (notes)", (10, G + ZF + 6), (130, G + 330), fs=6.2)
lab(ax, "mid bar: top and bottom fillets + corner seams\nto the mouth bar; fillets all round\nto the far crossbar (notes)", (420, G + md.zmax), (560, G + 1010), fs=6.2, ha="center")
balloon(ax, "D2", (900, G + md.zmin + D / 2), (1120, G + 960))
balloon(ax, "K2", (up.xmin + D / 2, G + up.zmax - 0.7), (-70, G + up.zmax - 120))                 # review 03

# ============ MEMBER TABLE + notes
ax = fig.add_axes([0.02, 0.03, 0.96, 0.27]); ax.axis("off")
ax.set_title("DIVIDER MEMBERS (all read from the model; Ref. = cut-list reference, as on the balloons)", fontsize=9.5, loc="left", fontweight="bold")
rows = [
    ["D1", "Divider bars (3)", f"SHS {D}x{D}x{DT:g}", f"{up.zmax - up.zmin:g}", f"x {up.xmin:g}-{up.xmax:g} (2 back from the push face, over the end tube), y {bb[ups[0]['name']].ymin:g} / {bb[ups[1]['name']].ymin:g} / {bb[ups[2]['name']].ymin:g} (+{D}), z {up.zmin:g}-{up.zmax:g}", f"{sum(kg[p['name']] for p in ups):.1f}", f"P: 16x16 stock, {PITCH:g} c/c.  Heads at z {up.zmax:g} under the gel-shelf tie (E); cut {up.zmax - up.zmin - 1.5:g} + 1.5 cap"],
    ["D2", "Mid bars (3)", f"SHS {D}x{D}x{DT:g}", f"{md.xmax - md.xmin:g}", f"x {md.xmin:g}-{md.xmax:g}, z {md.zmin:g}-{md.zmax:g} ({md.zmin - ZF:g} above the floor = upper rail bottom), same y as the bars", f"{sum(kg[p['name']] for p in mids):.1f}", "E: flags held at 2/3 height, boards at 76 %; to the mouth bar and the upper far crossbar"],
]
t = ax.table(cellText=rows, colLabels=["Ref.", "Member", "Section", "Length", "Position (model coords)", "kg", "Basis / notes"], loc="upper left",
             colWidths=[0.02, 0.12, 0.1, 0.07, 0.33, 0.04, 0.32], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.8); t.scale(1, 1.15)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
tot = sum(kg[p["name"]] for p in ups + mids)
try:                                    # Issue 01: stack the summary and notes under the table (Spanish runs longer)
    from fitting import fit_tables as _ft; _ft(fig); fig._fitted = True
except ImportError:
    pass
_YB = [t.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted()).y0 - 0.012]


def _next(tx_, gap=0.009):
    fig.canvas.draw(); e_ = tx_.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    _YB[0] = e_.y0 - gap
    return tx_


_next(fig.text(0.02, _YB[0], f"Dividers: {tot:.1f} kg of steel.  Fit check run on the model: {2 * NFL} flags ({P['flag_t']:g} thick, {bays[0] - FLW:g} play per bay) and two {mf} boards ({mt} thick, {bays[1] - mt:g} play per slot; the slots take boards up to {SLOT - 2 * LIN - 4:g} thick) with zero clashes.", fontsize=8, va="top"))
_next(fig.text(0.02, _YB[0], _wrapn("NOTES.  Bars and mid bars are one assembly on the divider lines; the mid bars tie into the upper far crossbar and nothing else touches the posts or side rails. DATUM side A (tray wall outer face).\n"
         f"TOLERANCES: the SLOTS are the toleranced feature: {SLOT:g} +1/-0 bar face to bar face, gauged between the mouth bars 10 above the floor, at mid-bar and at top level, and between the mid bars at x 1300; the bar group (y {bb[ups[0]['name']].ymin:g} / {bb[ups[1]['name']].ymin:g} / {bb[ups[2]['name']].ymin:g} nominal) centred on the cart within 1; the bays take the remainder\n"
         f"({bays[0]:g} nominal between the bar and the cage long at the top; {bays[0] + A - P['tray_t']:g} between the bar and the tray wall at flag height). Acceptance (shop gauges): a {BAT:g} go-bar passes each bay at the mouth (10 or more above the floor) and, at mid-bar height, along the whole bay; a {SLOT:g} go / {SLOT + 1.1:g} no-go gauge each slot, 10 above the floor, at mid-bar and at top level and at x 1300; at mid-span (x 660), where the mid bars are free, a {SLOT - 3:g} go-gauge only. Bars plumb within 1 across the\n"
         f"cart (y) and 3 along it (x), no part of a bar in front of the posts' push plane; mid bars straight within 1 sideways and 3 vertically over {MIDLEN:g}, any vertical bow set upward. BUILD: the three bars are TACKED to the tray before the posts (an open table; base note 11), two {SLOT + 0.5:g} spacers between the bars holding the slots (not a fixed-pitch comb: the 16 tube may be ±0.5);\n"
         "they are WELDED after the side ladders stand, the heads clamped to a temporary flat across the push posts at the head height plus a clamped diagonal: foot a=1.5 (leg 2) on the two sides and the back to the 2.0 floor over the end tube, as welded, NOT ground (16 long, at the mouth only);\n"
         "in front, one short bead on the push face joining bar foot, floor edge and end tube across the 2 mm ledge, ground flush with the push face. Mid bars AFTER\n"
         f"the cage and the far crossbar, BEFORE the gel far plate and the tie: cut to fit (nominal {MIDLEN:g}), top + bottom fillets and corner seams to the mouth bar, fillets all round to the crossbar (the bar lands 12.5 above its bottom\n"
         f"edge), outer-middle-outer in short runs. Bars cut 1.5 short, capped 16x16x1.5 flush, edges eased (radius 1); Ø5 vent on the far-end face of each bar 50 above the floor and on the underside of each mid bar 50 from the mouth (never on a face the gear slides on).\n"
         f"The bar heads ({up.zmax:g}, {P['H'] - up.zmax:g} under the cage-long tops: the gel-shelf tie and base plate lie on them) are tied at the gel-shelf stage; until then a sacrificial 16x16 comb (shop offcut) is tacked across them and the cart is not used (a sideways\n"
         "knock on a free head bends the bar). Do not steer or lift the cart by the divider. Bars 2 back from the push face: the retaining bar swings 3 in front of them.", 240),
         fontsize=6.8, color="#333", va="top", linespacing=1.35))
plt.savefig(f"divider_sheet_rev{P['rev']}.pdf"); plt.savefig(f"divider_sheet_rev{P['rev']}.png", dpi=110)
print("ok", round(tot, 1))
