"""Top frame + pan: one dimensioned sheet (plan from above, cross-section, end elevation, long section, member table, notes).
Two 25x25 longs lying on the post tops, no end members; the pan (1315 x 527, 50 lip, 2.0 aluminium) riveted on them, nothing under it
(recheck 4 Nov: the two 20x20 pan supports were not on the reference and the 2.0 alu pan is stiffer than its 1.2 steel one: removed)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import cart_model as cm

cm.configure("cart", show_load=True)
cm.P["rev"] = "01"
parts = cm.build(); P = cm.P
L, W, G, A = P["L"], P["W"], P["ground"], P["tube"]
H = P["H"]; HT = H + P["gel_rise"]
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
import massfix  # review 02: EN 10219 tube sections
kg = {p["name"]: p["wp"].val().Volume() * (2.7e-6 if p["group"] == "alu" else 7.85e-6) * massfix.factor(p["name"]) for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#9a9a9a"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

PL, PW, PH, PT = P["pan"]
pan = bb["Top gel pan"]; tl = bb["Top long A"]; tlB = bb["Top long B"]
sups = sorted((p for p in parts if p["name"].startswith("Pan support")), key=lambda p: bb[p["name"]].xmin)
crates = sorted((p for p in parts if p["name"].startswith("Milk crate")), key=lambda p: bb[p["name"]].xmin)
fp = bb["Gel deck far plate"]
PX, PY = pan.xmin, pan.ymin
Z_FLOOR = pan.zmin + PT
LIP_TOP = pan.zmax
tot = kg["Top gel pan"] + sum(kg[p["name"]] for p in sups)
RIV = 17                         # rivet line from the long's outer face (recheck: 12.5 put the dome head on the lip's bend)
RIV_X = list(range(60, L - 59, 150))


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


def lab(ax, text, xy, txy, col=BLUE, fs=7, ha="left"):
    ax.annotate(text, xy, txy, fontsize=fs, color=col, ha=ha, va="center", zorder=30,   # review 02: above the geometry
                arrowprops=dict(arrowstyle="-", color=col, lw=0.5), bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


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
fig.text(0.02, 0.978, f"4x4 MINI FLAG CART — TOP FRAME + PAN — REV {P['rev']}", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, f"Two 25x25 longs lying on the post tops, no end members, and a folded pan {PL} x {PW} with a {PH} lip riveted on them; nothing under the pan (it spans the {W - 2 * A} between the longs).\n"
         f"Pan in {PT:g} mm aluminium 5754 (E, for weight), powder-coated separately and riveted on after the steel is coated.\n"
         f"All mm. Model z = 0 at the underside of the under-frame; ground {G} below it. Posts stop at z {HT - A:g}; pan longs z {tl.zmin:g}-{tl.zmax:g} (frame sheet); pan floor top z {Z_FLOOR:g} ({G + Z_FLOOR:g} AGL), lip top z {LIP_TOP:g} ({G + LIP_TOP:g} AGL).",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.012, FOOT, ha="right", fontsize=6.5, color="#666")

# ============ PLAN FROM ABOVE
ax = fig.add_axes([0.02, 0.555, 0.60, 0.32])
R(ax, 0, 0, L, A, "#4a4a4a", z=2); R(ax, 0, W - A, L, A, "#4a4a4a", z=2)                   # pan longs (under)
R(ax, PX, PY, PL, PW, "#e4e4e4", ec=INK, lw=0.8, z=3)                                        # pan
R(ax, PX + PT, PY + PT, PL - 2 * PT, PW - 2 * PT, "#f2f2f2", ec="#888", lw=0.4, z=4)          # inside the lip
for xx in RIV_X:   # 9 per side, x 60 to 1260 (60 from each frame end)
    for yy in (RIV, W - RIV):
        ax.add_patch(Circle((xx, yy), 3, fc="white", ec=INK, lw=0.4, zorder=8))                   # rivets into the longs
for xx in (A, L - A):
    ax.plot([xx, xx], [0, W], color=GREY, lw=0.5, ls=(0, (3, 2)), zorder=5)                   # posts (hidden)
for p in crates:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#dbe7f3", ec="#6b8db5", lw=0.5, z=6)
    ax.text((b.xmin + b.xmax) / 2, W / 2, "crate 483 x 330\n(fit check)", ha="center", va="center", fontsize=6, color="#3b5f8a", zorder=7)
frame(ax, (-200, L + 330), (-275, W + 220), "PLAN FROM ABOVE  (push end on the left, side A at the bottom; three 19 x 13 in crates ghosted crosswise)")
dim(ax, (PX, W), (PX + PL, W), 150, f"{PL} pan")
dim(ax, (0, W), (L, W), 95, f"{L} longs, on the post tops")
dim(ax, (L + 40, PY), (L + 40, PY + PW), 0, f"{PW} pan", vertical=True, fs=6.5)
dim(ax, (L + 130, 0), (L + 130, W), 0, f"{W} over the longs", vertical=True, fs=6.5)
chain(ax, [0] + RIV_X + [L], -105, fs=6)
ax.text(0, -165, f"pan x {PX:g}-{PX + PL:g}, y {PY:g}-{PY + PW:g}: {(L - PL) / 2:g} in from each end, {PY:g} in from each side.\nRivets: Ø4.8, 9 per side at x {RIV_X[0]}-{RIV_X[-1]} (150 c/c), "
        f"y {RIV:g} / {W - RIV:g} (centres), down through the floor into the longs' top walls.", fontsize=6.5, color=RED, va="top")
balloon(ax, "A1", (PX + 300, PY + 10), (PX + 300, -40))
balloon(ax, "F3", (L - 100, 12), (L + 60, -60))

# ============ CROSS-SECTION at mid-length
ax = fig.add_axes([0.645, 0.555, 0.335, 0.32])
zlo = HT - 150
for yc in (0, W - A):
    R(ax, yc, zlo, A, HT - A - zlo, "#d0d0d0", ec="#aaa", z=1)                              # posts beyond (stop at HT - 25)
    R(ax, yc, tl.zmin, A, A, "#151515", z=6)                                                # pan longs cut
R(ax, PY, pan.zmin, PW, PT, "#111", z=7)                                                     # pan floor cut
R(ax, PY, pan.zmin, PT, PH, "#111", z=7); R(ax, PY + PW - PT, pan.zmin, PT, PH, "#111", z=7)  # lips cut
for yy in (RIV, W - RIV):
    ax.plot([yy, yy], [tl.zmax - 8, pan.zmin + PT + 2], color=INK, lw=1.4, zorder=8)           # rivet
    ax.add_patch(Rectangle((yy - 4.75, pan.zmin + PT), 9.5, 2, fc="#666", ec=INK, lw=0.3, zorder=8))   # dome head
cb = bb[crates[1]["name"]]; R(ax, cb.ymin, cb.zmin, cb.ymax - cb.ymin, 55, "#dbe7f3", ec="#6b8db5", lw=0.5, z=2)   # crate (cropped)
ax.text(W / 2, cb.zmin + 25, f"crate 483 wide: its rim bears {cb.ymin - A:.0f} in from each long's inner face", ha="center", fontsize=6, color="#3b5f8a", zorder=3)
frame(ax, (-140, W + 190), (zlo - 20, HT + 190), f"CROSS-SECTION at mid-length (x = {L / 2:g}), looking toward the far end")
dim(ax, (0, HT + 110), (W, HT + 110), 0, f"{W} over the longs")
dim(ax, (PY, HT + 75), (PY + PW, HT + 75), 0, f"{PW} pan")
dim(ax, (W + 20, tl.zmin), (W + 20, HT), 0, "25 long", vertical=True, fs=6)
dim(ax, (W + 65, HT), (W + 65, LIP_TOP), 0, f"{PH} lip", vertical=True, fs=6)
dim(ax, (W + 125, zlo + 40), (W + 125, LIP_TOP), 0, f"lip {G + LIP_TOP:g} AGL", vertical=True, fs=6)
lab(ax, f"pan floor on the longs' top faces (y {PY:g}-{A} and {W - A}-{W - PY:g}); \nrivet centres {RIV:g} in from each long's outer face (y {RIV:g} / {W - RIV:g}):\nthe Ø9.5 dome head clears the lip's inside bend (ends at y {PY + PT + 2:g}); sealant bead inboard of the rivets", (RIV, pan.zmin), (W / 2 - 40, zlo + 35), ha="center")

# ============ END ELEVATION (from the push end)
ax = fig.add_axes([0.645, 0.30, 0.335, 0.235])
for yc in (0, W - A):
    R(ax, yc, zlo, A, HT - A - zlo, "#2a2a2a", z=6)                                          # posts
    R(ax, yc, tl.zmin, A, A, "#4a4a4a", z=6)                                                 # longs end-on
R(ax, PY, pan.zmin, PW, PH, "#bdbdbd", ec=INK, lw=0.8, z=5)                                 # pan end lip (face)
R(ax, fp.ymin, fp.zmin, fp.ymax - fp.ymin, fp.zmax - fp.zmin, "#e6e6e6", ec="#aaa", z=1)    # far plate beyond
frame(ax, (-140, W + 190), (zlo - 20, HT + 120), "END ELEVATION from the push end: nothing under the pan's ends")
dim(ax, (PY, HT + 70), (PY + PW, HT + 70), 0, f"{PW}")
dim(ax, (W + 20, pan.zmin), (W + 20, LIP_TOP), 0, f"{PH}", vertical=True, fs=6)
lab(ax, f"the pan stops {(L - PL) / 2:g} short of the frame ends; its end lips are free: no end member", (W / 2, pan.zmin + 25), (W / 2, zlo + 40), ha="center")

# ============ LONG SECTION along the centre line
ax = fig.add_axes([0.02, 0.30, 0.60, 0.235])
R(ax, 0, tl.zmin, L, A, "#e6e6e6", ec="#aaa", z=1)                                           # long B beyond
R(ax, 0, zlo, A, HT - A - zlo, "#d0d0d0", ec="#aaa", z=1); R(ax, L - A, zlo, A, HT - A - zlo, "#d0d0d0", ec="#aaa", z=1)   # posts beyond
R(ax, PX, pan.zmin, PL, PT, "#111", z=7)                                                     # floor cut
R(ax, PX, pan.zmin, PT, PH, "#111", z=7); R(ax, PX + PL - PT, pan.zmin, PT, PH, "#111", z=7)   # end lips cut
R(ax, fp.xmin, fp.zmin, fp.xmax - fp.xmin, fp.zmax - fp.zmin, "#bdbdbd", ec="#777", z=2)     # far plate (gel sheet) beyond
for p in crates:
    b = bb[p["name"]]; R(ax, b.xmin, b.zmin, b.xmax - b.xmin, 120, "#dbe7f3", ec="#6b8db5", lw=0.5, z=2)
frame(ax, (-150, L + 330), (zlo - 20, HT + 190), "LONG SECTION on the centre line (y = 270), looking toward side B")
dim(ax, (PX, HT + 110), (PX + PL, HT + 110), 0, f"{PL} pan, nothing under it between the post tops", fs=6.5)
dim(ax, (0, HT + 150), (PX, HT + 150), 0, f"{PX:g}", fs=6)
dim(ax, (L + 40, tl.zmin), (L + 40, HT), 0, "25", vertical=True, fs=6)
dim(ax, (L + 40, HT), (L + 40, LIP_TOP), 0, f"{PH}", vertical=True, fs=6)
dim(ax, (L + 140, tl.zmin), (L + 140, LIP_TOP), 0, f"{LIP_TOP - tl.zmin:g} long underside to lip top", vertical=True, fs=6)
dim(ax, (-40, HT - A), (-40, HT), -30, "posts stop here", vertical=True, fs=6)
lab(ax, f"longs 25x25x1.5 x {L} on the post tops (frame sheet);\nthe pan's {PH} lips run full length on them", (600, tl.zmin + 12), (560, zlo + 62), ha="center")
lab(ax, f"the gel-shelf far plate's return sits {pan.zmin - fp.zmax:g} under the pan floor", (fp.xmin + 15, fp.zmax), (1120, zlo + 22), ha="center")

# ============ MEMBER TABLE + notes
ax = fig.add_axes([0.02, 0.03, 0.96, 0.245]); ax.axis("off")
ax.set_title("TOP FRAME + PAN MEMBERS (all read from the model; Ref. = cut-list reference, as on the balloons)", fontsize=9.5, loc="left", fontweight="bold")
rows = [
    ["A1", "Pan", f"aluminium 5754 {PT:g} mm, folded", f"{PL} x {PW} x {PH}", f"x {PX:g}-{PX + PL:g}, y {PY:g}-{PY + PW:g}, floor z {pan.zmin:g}-{Z_FLOOR:g}, lip to {LIP_TOP:g}", f"{kg['Top gel pan']:.1f}", f"M: {PL} x {PW}, {PH} lip.  E: aluminium 5754 for weight" if PH == 50 else f"M: {PL} x {PW}.  E: {PH} lip; aluminium 5754 for weight"],
    ["F3", "Pan longs (2)", "SHS 25x25x1.5", f"{L}", f"z {tl.zmin:g}-{tl.zmax:g}, on the post tops, full length (frame sheet)", "-", "M: two longs, no end members"],
    ["F1", "Posts (4)", "SHS 25x25x1.5", "frame sheet", f"stop at z {HT - A:g} under the longs", "-", "M"],
]
t = ax.table(cellText=rows, colLabels=["Ref.", "Member", "Section", "Size", "Position (model coords)", "kg", "Basis / notes"], loc="upper left",
             colWidths=[0.025, 0.11, 0.13, 0.09, 0.36, 0.04, 0.245], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.5); t.scale(1, 1.15)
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


_next(fig.text(0.02, _YB[0], "Basis column: M = fixed dimension, P = shop practice (an equivalent may be proposed in writing), E = client requirement.", fontsize=7, color="#333", va="top"))
_next(fig.text(0.02, _YB[0], f"Top frame + pan: {tot:.2f} kg (the pan; the longs are counted with the frame).  Fit check on the model: three 19 x 13 x 11 in crates crosswise inside the lip, 0 clashes; "
         f"a 48 in gel roll lies lengthwise ({PL - 2 * PT:g} inside).", fontsize=8, va="top"))
_next(fig.text(0.02, _YB[0], _wrapn(f"NOTES.  Pan: {PT:g} mm aluminium EN AW-5754 H22, press-brake folded, inside radius 2, corner reliefs 5 x 5, corners not welded (a bead of MS-polymer sealant in each corner after coating), R5 in plan (eye height); edges deburred R1. Top {G + LIP_TOP:g} AGL.\n"
         f"Rivet holes: the 18 holes are laser-cut in the flat pan (DXF): Ø5.1, and Ø6 at the two outer positions at each end, both sides (x 60, 210, 1110, 1260: aluminium grows 0.3 mm more than steel at the ends over a 45 K swing; the dome head still covers it).\n"
         f"With the pan longs welded and BEFORE their caps go on: clamp the pan in place, drill the longs' top wall Ø5.1 through the pan's holes (long-series drill, square to the floor), pan off, blow the swarf out of the tubes, then cap and coat.\n"
         f"Fixing: the pan goes on AFTER powder coat (the steel is coated; the pan is coated separately: chromate-free conversion + the same powder; hung from its Ø6 holes at x 60 / 1260). Ø4.8 aluminium blind rivets, STAINLESS mandrel, 9 per side at x {RIV_X[0]}-{RIV_X[-1]}\n"
         f"(150 c/c), y {RIV:g} / {W - RIV:g}, set with an extended or slim nose (the lip stands {PH} high, {RIV - PY - PT:g} from the hole); material thickness range to cover 3.5-5.0. Sealant: an MS-polymer bead on each long's top face between the rivet line and its inner edge\n"
         f"(y {RIV + 5:g}-{A - 1:g} and {W - A + 1:g}-{W - RIV - 5:g}), never on the rivet line (it would spoil the rivet grip). Tolerances: pan flat within 2; diagonals within 2; the longs' tops coplanar within 1.5 before the pan goes on.", 240),
         fontsize=6.8, color="#333", va="top", linespacing=1.35))
plt.savefig(f"pan_sheet_rev{P['rev']}.pdf"); plt.savefig(f"pan_sheet_rev{P['rev']}.png", dpi=110)
print("ok", round(tot, 2))
