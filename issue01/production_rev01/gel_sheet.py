"""Gel shelf: one dimensioned sheet (plan at the shelf level with the pan off, long section through lane 1, mouth elevation,
far plate detail, member table, notes). Edo's addition (E): 48 in gel rolls lie lengthwise on a perforated aluminium base plate on flat bars across the cage longs,
side by side, closed by a 1.5 mm far plate at the back, open at the mouth (no gate, no stop: Edo runs his own cord across the mouth); the pan sits 90 higher (gel_rise)."""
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
kg = {p["name"]: p["wp"].val().Volume() * 7.85e-6 * massfix.factor(p["name"]) for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#9a9a9a"; GOLD = "#e3cf8a"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

beds = sorted((p for p in parts if p["name"].startswith("Gel bed flat bar")), key=lambda p: bb[p["name"]].xmin)

rolls = sorted((p for p in parts if p["name"].startswith("Gel roll")), key=lambda p: bb[p["name"]].ymin)
tie = bb["Gel bed mouth tie"]; fp = bb["Gel deck far plate"]
cl = bb["Gel deck frame long A"]; tl = bb["Top long A"]; pan = bb["Top gel pan"]
ups = sorted((p for p in parts if p["name"].startswith("Divider") and "upright" in p["name"]), key=lambda p: bb[p["name"]].ymin)
NL = P["gel_lanes"]; LANE = (W - 2 * A) / NL; FPT = P["far_plate_t"]; RD = P["roll_d"]
BH, BT, LIP = P["gel_bar_in"]; TW, TT_ = P["gel_tie"]; RET = P["far_plate_return"]
ZSUP = beds[0]["wp"].val().BoundingBox().zmax           # bar tops = support level under the base plate
base = bb["Gel shelf base plate"]; GBT = base.zmax - base.zmin
BASE_KG = (base.xmax - base.xmin) * (base.ymax - base.ymin) * GBT * 2.7e-6 * 0.65   # perforated, ~35 % open
ZBED = base.zmax                                       # roll bottoms = base plate top
_hy = sorted((bb[p["name"]].ymin, bb[p["name"]].ymax) for p in parts if p["name"].startswith("Divider") and "upright push" in p["name"])
TIE_Y = [round((_hy[i][1] + _hy[i + 1][0]) / 2) for i in range(len(_hy) - 1)]   # tie rivets in the gaps between the bar heads
LIPR = cl.zmax - ZBED                                   # side lip the rolls see
BEDX = " / ".join(f"{bb[p['name']].xmin:g}" for p in beds)
RIV_FOOT_X = fp.xmin + 12.5                              # check 4 Nov: foot rivets 16 off the far plate face (drill and riveter room), 12.5 in from the foot edge
CLEAR = tl.zmin - ZBED
CLEAR2 = pan.zmin - ZBED          # recheck 4 Nov: no pan supports; the pan floor is the limit over the bed
STEP = tie.zmax - ZBED
X_FAR = L - A                       # recheck 4 Nov: the far plate stands between the far posts, in their plane (front face x = L - A)
gel_parts = [p for p in parts if p["name"].startswith("Gel") and p["group"] in ("frame", "plate", "rope")]
tot = sum(kg[p["name"]] for p in gel_parts if p["name"] not in ("Gel deck frame long A", "Gel deck frame long B"))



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
                fontsize=fs, color=col, zorder=40, bbox=dict(fc="white", ec="none", pad=0.3, alpha=1.0))   # figures above every leader
    else:
        yo = y1 + off
        ax.plot([x1, x1], [y1, yo], **kw); ax.plot([x2, x2], [y2, yo], **kw)
        ax.annotate("", (x1, yo), (x2, yo), arrowprops=dict(arrowstyle="<|-|>", color=col, lw=0.5, mutation_scale=6), zorder=9)
        ax.text((x1 + x2) / 2, yo + (5 if off >= 0 else -5), text, ha="center", va="bottom" if off >= 0 else "top",
                fontsize=fs, color=col, zorder=40, bbox=dict(fc="white", ec="none", pad=0.3, alpha=1.0))   # figures above every leader


def chain(ax, hs, v, fs=6.5, col=RED, tick=10, labels=None, vertical=False):
    if vertical:
        ax.plot([v, v], [min(hs), max(hs)], color=col, lw=0.5, zorder=9)
        for h in hs:
            ax.plot([v - tick, v + tick], [h, h], color=col, lw=0.5, zorder=9)
        for i, (a, b) in enumerate(zip(hs[:-1], hs[1:])):
            ax.text(v - tick - 3, (a + b) / 2, labels[i] if labels else f"{abs(b - a):g}", ha="right", va="center", fontsize=fs, color=col, zorder=40, rotation=90, bbox=dict(fc="white", ec="none", pad=0.25, alpha=1.0))
        return
    ax.plot([min(hs), max(hs)], [v, v], color=col, lw=0.5, zorder=9)
    for h in hs:
        ax.plot([h, h], [v - tick, v + tick], color=col, lw=0.5, zorder=9)
    low = False
    for i, (a, b) in enumerate(zip(hs[:-1], hs[1:])):
        short = abs(b - a) < 45
        low = (not low) if short else False
        ax.text((a + b) / 2, (v - tick - 3) if low else (v + tick + 3), labels[i] if labels else f"{abs(b - a):g}", ha="center",
                va="top" if low else "bottom", fontsize=fs, color=col, zorder=9)


def lab(ax, text, xy, txy, col=BLUE, fs=7, ha="left"):
    # leader below every label box and every dimension figure (both opaque), so it never strikes through text
    ax.plot([txy[0], xy[0]], [txy[1], xy[1]], color=col, lw=0.5, zorder=29.5, solid_capstyle="butt")
    ax.text(txy[0], txy[1], text, fontsize=fs, color=col, ha=ha, va="center", zorder=30, bbox=dict(fc="white", ec="none", pad=0.6, alpha=1.0))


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
fig.text(0.02, 0.978, f"4x4 MINI FLAG CART — GEL SHELF — REV {P['rev']}", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, f"E: 48 in gel rolls lie lengthwise, side by side, on a {GBT:g} mm perforated aluminium base plate carried by {["no", "one", "two", "three", "four"][len(beds)]} flat bars on edge let in between the cage longs (the longs stand {LIPR:g} above it: rolls cannot roll off the sides), against a {FPT:g} mm plate at the far end;\n"
         f"the mouth is open and level (no gate, no stop: the client runs his own cord across the mouth; the base plate runs over the tie on the divider bar heads to the mouth); the pan frame sits {P['gel_rise']} above the cage frame to make the room ({CLEAR2:g} clear from the bed to the pan floor: rolls up to Ø{int(CLEAR2 - 9) // 5 * 5}).\n"
         f"All mm. Model z = 0 at the underside of the under-frame; ground {G} below it. Cage longs z {cl.zmin:g}-{cl.zmax:g} (frame sheet); pan longs z {tl.zmin:g}-{tl.zmax:g} on the post tops (pan sheet).",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.012, FOOT, ha="right", fontsize=6.5, color="#666")

# ============ PLAN at the shelf level, pan off (push end on the left, side A at the bottom)
ax = fig.add_axes([0.02, 0.555, 0.60, 0.32])
R(ax, 0, 0, L, A, "#4a4a4a", z=4); R(ax, 0, W - A, L, A, "#4a4a4a", z=4)                   # pan longs (on the post tops, above)
R(ax, A, 0, L - 2 * A, A, "#6a6a6a", z=3); R(ax, A, W - A, L - 2 * A, A, "#6a6a6a", z=3)   # cage longs (below)
for cx_, cy_ in ((0, 0), (0, W - A), (L - A, 0), (L - A, W - A)):
    R(ax, cx_, cy_, A, A, "#1a1a1a", z=6)                                                    # posts
for p in beds:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#111", z=5)    # bed bars (on edge, between the longs)
R(ax, tie.xmin, tie.ymin, tie.xmax - tie.xmin, tie.ymax - tie.ymin, "#8a8a8a", z=5)            # mouth tie
R(ax, fp.xmin, fp.ymin, X_FAR - fp.xmin, fp.ymax - fp.ymin, "#bdbdbd", ec="#555", z=5)       # far plate foot (plan)
R(ax, X_FAR + FPT, fp.ymin, RET, fp.ymax - fp.ymin, "#bdbdbd", ec="#555", z=5)                    # top return (plan)
R(ax, X_FAR, fp.ymin, FPT, fp.ymax - fp.ymin, "#111", z=7)                                     # far plate (cut)
R(ax, base.xmin, base.ymin, base.xmax - base.xmin, base.ymax - base.ymin, "#f0f0f0", ec="#555", lw=0.6, z=5.5, hatch="....", alpha=0.55)   # base plate (perforated) over the bars, tie and foot
for p in ups:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#111", z=8)   # divider bar heads under the tie
for p in rolls:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, GOLD, ec="#b39b4a", lw=0.5, z=6.5, alpha=0.75)   # rolls (ghost), on the plate
frame(ax, (-200, L + 330), (-275, W + 240), "PLAN AT THE SHELF LEVEL, pan removed  (push end on the left, side A at the bottom; six Ø50 rolls ghosted)")
dim(ax, (A, W), (L - A, W), 150, f"{L - 2 * A} clear between the posts")
_pts = [0, tie.xmin, tie.xmax] + [v for p in beds for v in (bb[p["name"]].xmin, bb[p["name"]].xmax)] + [fp.xmin, X_FAR, L]
chain(ax, _pts, -120, fs=6,
      labels=[f"{b_ - a_:g}" for a_, b_ in zip(_pts[:-2], _pts[1:-1])] + [""])
ax.text(L + 10, -105, f"{L - X_FAR:g}", fontsize=6, color=RED, ha="left", va="top")
ax.text(0, -168, f"from the push face: mouth tie x {tie.xmin:g}-{tie.xmax:g} (on the divider bar heads), bed bars x {BEDX} (on edge, between the longs),\nfar plate at x {X_FAR:g} with a 30 foot and a {RET + FPT:g} return (outside); base plate x {base.xmin:g}-{base.xmax:g} over all of them, 7 rivets (o);\nrolls (1220) lie on the plate, pushed back to the far plate: x {X_FAR - 1220:g}-{X_FAR:g}.", fontsize=6.3, color=RED, va="top")
dim(ax, (L + 60, A), (L + 60, W - A), 0, f"{W - 2 * A} between the longs (see the fit table)", vertical=True, fs=6.5)
balloon(ax, "G1", (bb[beds[0]["name"]].xmin + 15, 470), (bb[beds[0]["name"]].xmin + 15, W + 110))
balloon(ax, "G2", (tie.xmin + 20, 300), (-120, 300))
balloon(ax, "S3", (X_FAR, 300), (L + 290, 60))
balloon(ax, "A2", (900, 110), (900, -60))
for _x, _ys in (((tie.xmin + tie.xmax) / 2, [100] + TIE_Y + [440]), (RIV_FOOT_X, [100, 270, 440])):
    ax.plot([_x] * len(_ys), _ys, ls="none", marker="o", ms=3.2, mfc="white", mec=RED, mew=0.9, zorder=9)   # R2 rivets

# ============ LONG SECTION through lane 1
ax = fig.add_axes([0.02, 0.335, 0.60, 0.21])
R(ax, A, cl.zmin, L - 2 * A, A, "#e6e6e6", ec="#aaa", z=1)                                    # cage long B beyond
R(ax, 0, tl.zmin, L, A, "#e6e6e6", ec="#aaa", z=1)                                           # pan long B beyond
R(ax, 0, 25, A, HT - A - 25, "#d0d0d0", ec="#aaa", z=1); R(ax, L - A, 25, A, HT - A - 25, "#d0d0d0", ec="#aaa", z=1)   # posts beyond
for p in beds:
    b = bb[p["name"]]; R(ax, b.xmin, b.zmin, b.xmax - b.xmin, b.zmax - b.zmin, "#151515", z=6)  # bed bars cut
R(ax, tie.xmin, tie.zmin, tie.xmax - tie.xmin, tie.zmax - tie.zmin, "#151515", z=6)              # tie cut
b = bb[ups[0]["name"]]; R(ax, b.xmin, cl.zmin - 60, b.xmax - b.xmin, b.zmax - cl.zmin + 60, "#2a2a2a", z=5)   # divider bar head (cropped)
R(ax, X_FAR, fp.zmin, FPT, fp.zmax - fp.zmin, "#151515", z=6); R(ax, fp.xmin, ZSUP - FPT, 30, FPT, "#151515", z=6)   # far plate + foot cut
R(ax, base.xmin, base.zmin, base.xmax - base.xmin, GBT, "#7a7a7a", z=7)                                                 # base plate cut
R(ax, X_FAR, fp.zmax - FPT, FPT + RET, FPT, "#151515", z=6)                                                             # top return cut
R(ax, pan.xmin, pan.zmin, pan.xmax - pan.xmin, pan.zmax - pan.zmin, "#ededed", ec="#aaa", z=1)   # pan beyond
rb = bb[rolls[0]["name"]]
R(ax, rb.xmin, ZBED, rb.xmax - rb.xmin, RD, GOLD, ec="#b39b4a", lw=0.5, z=2)                      # roll Ø50
R(ax, rb.xmin, ZBED, rb.xmax - rb.xmin, 75, "none", ec="#b39b4a", lw=0.5, ls=(0, (3, 2)), z=2)    # roll Ø75 dashed
frame(ax, (-200, L + 330), (cl.zmin - 70, HT + 160), f"LONG SECTION through lane 1 (y = {A + LANE / 2:.1f}), looking toward side B")
dim(ax, (L + 25, ZBED), (L + 25, cl.zmax), 0, f"{LIPR:g} lip", vertical=True, fs=5.5)
dim(ax, (L + 105, ZBED), (L + 105, pan.zmin), 0, f"{CLEAR2:g} to the pan", vertical=True, fs=6)
dim(ax, (L + 25, tl.zmin), (L + 25, HT), 0, "25", vertical=True, fs=5.5)
dim(ax, (L + 215, cl.zmin), (L + 215, HT), 0, f"{cl.zmin:g}-{HT:g} ({G + cl.zmin:g}-{G + HT:g} AGL)", vertical=True, fs=5.5)

lab(ax, f"mouth open and level: the base plate runs over the tie (the divider bars stop at z {bb[ups[0]['name']].zmax:g} under it)\nto 2 from the push face; rolls slide straight in and out on it", (tie.xmax, tie.zmax), (560, HT + 115), ha="center")
lab(ax, f"far plate {FPT:g} mm folded Z, z {fp.zmin:g}-{fp.zmax:g} (to the post tops), between the far posts:\nfillet a=1.5 behind, the front butt filled and dressed; 30 foot under the base plate; {RET + FPT:g} return (outside) at the top", (X_FAR, HT - 60), (800, cl.zmin - 38), ha="center")
lab(ax, f"bed bars {BH}x{BT} on edge let in between the longs, tops {LIP:g} below them; {GBT:g} base plate on the bars, tie and foot, {LIPR:g} below the longs (side lip)", (bb[beds[0]["name"]].xmin + 2, ZBED), (1010, HT + 65), ha="center")

# ============ MOUTH ELEVATION
ax = fig.add_axes([0.645, 0.50, 0.335, 0.375])
zlo = cl.zmin - 120
for yc in (0, W - A):
    R(ax, yc, zlo, A, HT - A - zlo, "#2a2a2a", z=6)                                            # posts
    R(ax, yc, tl.zmin, A, A, "#4a4a4a", z=6)                                                   # pan longs end-on
    R(ax, yc, cl.zmin, A, A, "#4a4a4a", z=6)                                                   # cage longs end-on
for p in ups:
    b = bb[p["name"]]; R(ax, b.ymin, zlo, b.ymax - b.ymin, b.zmax - zlo, "#111", z=5)          # divider bars (cropped)
R(ax, tie.ymin, tie.zmin, tie.ymax - tie.ymin, tie.zmax - tie.zmin, "#8a8a8a", z=7)             # tie (end-on: lies on the heads)
R(ax, base.ymin, base.zmin, base.ymax - base.ymin, GBT, "#555", z=7.5)                           # base plate on the tie
R(ax, pan.ymin, pan.zmin, pan.ymax - pan.ymin, pan.zmax - pan.zmin, "#ededed", ec="#aaa", z=1)   # pan
for p in rolls:
    b = bb[p["name"]]; ax.add_patch(Circle(((b.ymin + b.ymax) / 2, ZBED + RD / 2), RD / 2, fc=GOLD, ec="#b39b4a", lw=0.5, zorder=2))
    ax.add_patch(Circle(((b.ymin + b.ymax) / 2, ZBED + 37.5), 37.5, fc="none", ec="#b39b4a", lw=0.5, ls=(0, (3, 2)), zorder=2))
for p in beds:
    b = bb[p["name"]]; R(ax, b.ymin, b.zmin, b.ymax - b.ymin, b.zmax - b.zmin, "#d8d8d8", ec="#999", z=1)   # bed bars beyond (between the longs)
frame(ax, (-150, W + 300), (zlo - 20, HT + 175), "MOUTH ELEVATION (from the push end, side A on the right; pan on, rolls Ø50 / Ø75 ghosted)")
dim(ax, (W + 25, ZBED), (W + 25, pan.zmin), 0, f"{CLEAR2:g} to the pan", vertical=True, fs=6)
dim(ax, (W + 85, ZBED), (W + 85, cl.zmax), 0, f"{LIPR:g} lip", vertical=True, fs=5.5)
dim(ax, (W + 85, tl.zmin), (W + 85, HT), 0, "25", vertical=True, fs=5.5)
dim(ax, (W + 150, zlo + 130), (W + 150, HT - A), 0, f"posts to z {HT - A:g}", vertical=True, fs=6)
lab(ax, f"mouth open and level: nothing in front of the posts, nothing inside the opening;\nthe base plate's top is the bed level", (W / 2, ZBED), (W / 2, HT + 100), ha="center")
lab(ax, f"tie {TW}x{TT_} lying on the three bar heads (bars stop at z {bb[ups[0]['name']].zmax:g}), between the posts: welded to both posts\nand to each head (dividers sheet: tie before use); top at z {tie.zmax:g}, under the {GBT:g} base plate (bed z {ZBED:g})", (W / 2, tie.zmax), (W / 2, zlo + 35), ha="center")

from mirror import mirror_x; mirror_x(ax)   # review 02: side A on the right, as seen from the push end
# ============ FAR PLATE detail
ax = fig.add_axes([0.645, 0.255, 0.335, 0.225])
R(ax, fp.ymin, fp.zmin, fp.ymax - fp.ymin, fp.zmax - fp.zmin, "#dcdcdc", ec="#333", z=3)
ax.plot([fp.ymin, fp.ymax], [ZSUP - FPT, ZSUP - FPT], color="#333", lw=0.8, ls=(0, (4, 2)), zorder=4)
ax.plot([fp.ymin, fp.ymax], [fp.zmax - FPT, fp.zmax - FPT], color="#333", lw=0.8, ls=(0, (4, 2)), zorder=4)
frame(ax, (fp.ymin - 120, fp.ymax + 160), (fp.zmin - 50, fp.zmax + 110), "FAR PLATE (from the push end): folded Z, no holes")
dim(ax, (fp.ymin, fp.zmax), (fp.ymax, fp.zmax), 85, f"{fp.ymax - fp.ymin:g} plate (between the far posts, 1 clear each side)")
dim(ax, (fp.ymax + 20, fp.zmin), (fp.ymax + 20, fp.zmax), 0, f"{fp.zmax - fp.zmin:g}", vertical=True, fs=6.5)
lab(ax, f"fold line: 30 foot toward the mouth at z {ZSUP - FPT:g} (top at {ZSUP:g}, under the base plate)", (fp.ymin + 60, ZSUP - FPT), (fp.ymin + 120, fp.zmin - 30), ha="left")
lab(ax, f"top fold: {RET + FPT:g} return outside ({RET} behind the face) toward the far end\nat z {fp.zmax - FPT:g} (stops drumming); no holes in the face", (W / 2, fp.zmax - FPT), (fp.ymin + 20, fp.zmax + 40), ha="left")

# ============ MEMBER TABLE + notes
ax = fig.add_axes([0.02, 0.03, 0.60, 0.29]); ax.axis("off")
ax.set_title("GEL SHELF MEMBERS (all read from the model; Ref. = cut-list reference, as on the balloons)", fontsize=9.5, loc="left", fontweight="bold")
rows = [
    ["G1", f"Bed bars ({len(beds)})", f"flat {BH}x{BT} on edge", f"{W - 2 * A}", f"x {BEDX}, between the longs' inner faces, z {bb[beds[0]['name']].zmin:g}-{ZSUP:g} (tops {LIP:g} below the longs)", f"{sum(kg[p['name']] for p in beds):.1f}", "E: carry the base plate"],
    ["G2", "Mouth tie", f"flat {TW}x{TT_}", f"{tie.ymax - tie.ymin:g}", f"x {tie.xmin:g}-{tie.xmax:g}, y {tie.ymin:g}-{tie.ymax:g}, z {tie.zmin:g}-{tie.zmax:g}, on the divider bar heads, between the posts", f"{kg['Gel bed mouth tie']:.1f}", "E: ties the bar heads; carries the plate's front edge"],
    ["S3", "Far plate", f"sheet {FPT:g}", f"{fp.ymax - fp.ymin:g} x {fp.zmax - fp.zmin:g}", f"x {X_FAR:g}-{X_FAR + FPT:g} between the far posts (1 clear each side), z {fp.zmin:g}-{fp.zmax:g}; 30 foot toward the mouth (top at {ZSUP:g}), {RET + FPT:g} return outside ({RET} behind the face) toward the far end; no holes; cut to fit", f"{kg['Gel deck far plate']:.1f}", "E: closes the shelf; foot carries the plate"],
    ["A2", "Base plate", f"perforated alu {GBT:g}, Ø5 at 8", f"{base.xmax - base.xmin:g} x {base.ymax - base.ymin:g}", f"x {base.xmin:g}-{base.xmax:g}, y {base.ymin:g}-{base.ymax:g}, z {base.zmin:g}-{base.zmax:g}, on the bars, tie and foot; corners notched 5x5; 7 rivets", f"{BASE_KG:.1f}", "E: shelf floor: nothing drops onto the flags"],
    ["F2", "Cage longs (2)", "SHS 25x25x1.5", f"{L - 2 * A}", f"z {cl.zmin:g}-{cl.zmax:g}, between the posts (frame sheet)", "-", "M; the bed bars are let in between them"],
]
t = ax.table(cellText=rows, colLabels=["Ref.", "Member", "Section", "Length", "Position (model coords)", "kg", "Basis / notes"], loc="upper left",
             colWidths=[0.025, 0.11, 0.12, 0.065, 0.42, 0.04, 0.22], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.0); t.scale(1, 1.06)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
_fit = fig.text(0.645, 0.245, _wrapn(f"Gel shelf: {tot:.1f} kg of steel + {BASE_KG:.1f} kg aluminium base plate.  Fit check on the model: 6 rolls Ø{RD} x 1220 side by side, 0 clashes.\n"
         f"FIT (490 wide, {CLEAR2:g} clear, pitch Ø+2): slim 1 in-core colour rolls Ø34-38 → 12-13 across; 1 in-core diffusion Ø40-46 → 10-11; 2 in-core colour Ø58 → 8;\n"
         f"2 in-core heavy diffusion Ø60-64 → 7; 48 in black foil in its tube Ø55-60 → 7-8; flexible reflector roll in its 89 box (box up to 1290 long) → 5.  Two 24 in rolls go in line (41 spare).\n"
         f"Never: boxed 48 in rolls (boxes 1308-1321 overhang the mouth) and 60 in widths (1524 long).", 118), fontsize=6.4, va="top", linespacing=1.3)
try:                                   # fit the table now (as the sheet runner would at save) so the notes can start under it
    from fitting import fit_tables; fit_tables(fig); fig._fitted = True
except ImportError:
    pass
fig.canvas.draw(); _tb = t.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
_fe = _fit.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
fig.text(0.02, min(_tb.y0, _fe.y0) - 0.012, _wrapn(f"NOTES.  No gate and no stop by design: the mouth is open and level.\n"
         f"Build (after the frame and dividers): bed bars cut to fit between the longs, tops gauged {LIP:g} below the longs' tops, a=1.5 both faces each end, stopping 2 below the bar top; tie laid on the three bar heads, squared to the posts,\n"
         f"welded to both posts from below and on its edges (nothing on its top face) and to three sides of each head, 1x45 chamfer on its push edge (cut to fit, nominal {tie.ymax - tie.ymin:g}); far plate folded (foot and return), cut to fit between the far posts' inner faces (488 nominal, 1 clear each\n"
         f"side), its face in the posts' plane (front face flush with their mouth faces ±0.5), foot toward the mouth, foot top at the bed level ±0.5; back: fillet a=1.5 along both edges to the posts' inner faces, one 20 stitch at each end; front: the 1 mm square butt filled and dressed flush; foot ends tacked 10 to the longs from below; before the pan longs go on. Every weld under the base plate stops 2 below the support level or is dressed flush with it.\n"
         f"BASE PLATE A2 (after coating, and BEFORE the top pan A1: the foot rivets cannot be reached under the pan): perforated aluminium EN AW-5754 {GBT:g} (Ø5 at 8 staggered, ~35 % open), cut {base.xmax - base.xmin:g} x {base.ymax - base.ymin:g} to fit after the frame is welded (1 clear each side, 3 short of the far plate), corners notched 5 x 5, cut edges dressed smooth (the mouth edge on the sheet's plain margin or cut between two rows of holes, never through the holes), no folds; trial-fitted BEFORE coating to drill the steel through it, then coated with the top pan; bedded on a thin bead of MS-polymer sealant (X2) along each bar top (no rattle). "
         f"7 large-flange blind rivets R2 Ø4.8 (flange Ø14), each through the nearest perforation (within 5 of the position; the plate is not drilled): 4 into the tie at x {(tie.xmin + tie.xmax) / 2:g}, y ≈ 100 / {TIE_Y[0]:g} / {TIE_Y[1]:g} / 440 (between the bar heads: nothing under the tie there), "
         f"3 into the foot at x {RIV_FOOT_X:g}, y ≈ 100 / 270 / 440, those 3 perforations opened to Ø6.5 (slip: the aluminium grows ~0.5 more than the steel on a hot day); the steel drilled Ø5.1 through the perforations at the trial fit, before coating (long-series bit or angle drill at the foot); "
         f"extended-nose riveter; material thickness with the coating ~{TT_ + GBT + 0.3:g} at the tie, ~{FPT + GBT + 0.3:g} at the foot; the heads stand ~2: rolls ride over them.\n"
         f"Tolerances: bed-bar tops, tie top and foot top coplanar within 1; far plate plumb within 2. Ease every bar end (radius 1). Flags stop at z 1246, the bars' bottoms are at {bb[beds[0]['name']].zmin:g}.\n"
         "", 370),
         fontsize=6.1, color="#333", va="top", linespacing=1.28)
plt.savefig(f"gel_sheet_rev{P['rev']}.pdf"); plt.savefig(f"gel_sheet_rev{P['rev']}.png", dpi=110)
print("ok", round(tot, 2))
