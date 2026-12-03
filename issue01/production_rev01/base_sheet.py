"""Base: one fully dimensioned sheet (plan with numbered notes, underside, long section, cross-section, member table).
Rev AC: the production cart's base as measured from Backstage's drawings: 2.0 mm folded tray with a 50 rim on both sides
and the far end, flush at the push end, on a 25x25 tube under-frame, flat caster bars under it. Everything is read from the model."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import cart_model as cm

cm.configure("cart", show_load=False)
cm.P["rev"] = "01"
parts = cm.build(); P = cm.P
L, W, G, A = P["L"], P["W"], P["ground"], P["tube"]
TT, RIM = P["tray_t"], P["tray_rim"]
ZF = A + TT                      # floor top (model z); z = 0 is the underside of the under-frame
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
import massfix  # review 02: EN 10219 tube sections
kg = {p["name"]: p["wp"].val().Volume() * 7.85e-6 * massfix.factor(p["name"]) for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#9a9a9a"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

strips = sorted((p for p in parts if "floor rail" in p["name"]), key=lambda p: bb[p["name"]].ymin)
ups = sorted((p for p in parts if p["name"].startswith("Divider") and "upright" in p["name"]), key=lambda p: bb[p["name"]].ymin)
bars = [p for p in parts if p["name"].startswith("Caster bar") and "nuts" not in p["name"]]
cbnuts = [p for p in parts if p["name"].startswith("Caster bar weld nuts")]
crosses = sorted((p for p in parts if p["name"].startswith("Under-frame cross")), key=lambda p: bb[p["name"]].xmin)
cross_c = [round((bb[p["name"]].xmin + bb[p["name"]].xmax) / 2, 1) for p in crosses]
bar_w = bb[bars[0]["name"]].xmax - bb[bars[0]["name"]].xmin
bar_t = P["caster_bar"][1]; NUT_D, NUT_H = P["caster_nut"]
cy0 = (W - P["track"]) / 2
cx = (P["caster_x_push"], P["caster_x_push"] + P["wheelbase"])
tray_kg = kg["Tray (floor + rim)"]
spans = [round(cross_c[0] - 2.5 - A, 1), round(cross_c[1] - cross_c[0] - 5, 1), round(cross_c[2] - cross_c[1] - 5, 1), round(L - A - cross_c[2] - 2.5, 1)]
strip_y = [round((bb[p["name"]].ymin + bb[p["name"]].ymax) / 2, 1) for p in strips]
D = P["div"]; DT = P["div_t"]
CPX, CPY, CPT = P["caster_plate"]; HX, HY = P["caster_holes"][0] / 2, P["caster_holes"][1] / 2
row_y = cy0 - HY
up_y = [bb[p["name"]].ymin for p in ups]
UB = P["under_box"]; BD, BT, HEM, TAB, LIP = UB["depth"], UB["t"], UB["hem"], UB["tab"], UB["lip"]
BOXKG = sum(v for k, v in kg.items() if k.startswith("Under-floor box") and "nuts" not in k)   # M6 weld nuts are bought (N4)
us_ = bb["Under-floor box strap"]
XB0, XB1 = bb["Under-floor box"].xmin, bb["Under-floor box"].xmax   # box outside (1 clear to the inner faces of bars 1 and 3)
BL_IN = XB1 - XB0 - 2 * BT                             # inside length
SWR = 200                                              # swivel radius of the bought 260 pneumatic swivel (datasheet "radio de giro" 200); was 193 for the 250 BSR
WR = P["wheel_d"] / 2
ug_ = bb["Under-floor box guide"]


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


def chain(ax, hs, v, fs=6.5, col=RED, tick=10, vertical=False, labels=None):
    if vertical:
        ax.plot([v, v], [min(hs), max(hs)], color=col, lw=0.5, zorder=9)
        for h in hs:
            ax.plot([v - tick, v + tick], [h, h], color=col, lw=0.5, zorder=9)
        for i, (a, b) in enumerate(zip(hs[:-1], hs[1:])):
            ax.text(v - tick - 3, (a + b) / 2, labels[i] if labels else f"{abs(b - a):g}", ha="right", va="center", fontsize=fs, color=col, zorder=40, rotation=90, bbox=dict(fc="white", ec="none", pad=0.25, alpha=1.0))
    else:
        ax.plot([min(hs), max(hs)], [v, v], color=col, lw=0.5, zorder=9)
        for h in hs:
            ax.plot([h, h], [v - tick, v + tick], color=col, lw=0.5, zorder=9)
        for i, (a, b) in enumerate(zip(hs[:-1], hs[1:])):
            ax.text((a + b) / 2, v + tick + 3, labels[i] if labels else f"{abs(b - a):g}", ha="center", va="bottom", fontsize=fs, color=col, zorder=40, bbox=dict(fc="white", ec="none", pad=0.25, alpha=1.0))


def balloon(ax, n, xy, txy, r=None, note=False):
    """part balloon: a circle with the cut-list ref; note flag (note=True): a square with the note number. Fixed paper size (Issue 01 check)."""
    s_ = str(n)
    ax.annotate(s_, xy, txy, ha="center", va="center", fontsize=7, color=BLUE, fontweight="bold", zorder=12,
                bbox=dict(boxstyle=("square,pad=0.35" if note else "circle,pad=0.28"), fc="white", ec=BLUE, lw=0.8),
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6, shrinkA=0, shrinkB=0))


def lab(ax, text, xy, txy, col=BLUE, fs=7, ha="left"):
    # leader below every label box and every dimension figure (both opaque), so it never strikes through text
    ax.plot([txy[0], xy[0]], [txy[1], xy[1]], color=col, lw=0.5, zorder=9.5, solid_capstyle="butt")
    ax.text(txy[0], txy[1], text, fontsize=fs, color=col, ha=ha, va="center", zorder=10, bbox=dict(fc="white", ec="none", pad=0.6, alpha=1.0))


def frame(ax, xl, yl, title):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#c4c4c4"); s.set_linewidth(0.6)
    ax.set_title(title, fontsize=9.5, loc="left", fontweight="bold", pad=4)


fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, f"4x4 MINI FLAG CART — BASE — REV {P['rev']}", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, f"The base: a {TT:g} mm folded steel tray with walls {RIM + TT:g} outside ({RIM} above the floor) on both long sides and the far end, open and flush at the push end,\n"
         f"on a 25x25 tube under-frame with the caster bars let into it, a removable crate box under the floor between the wheels, 260 mm pneumatic casters. All mm. Model z = 0 at the underside of the under-frame; ground {G} below it.\n"
         "Basis column: M = fixed dimension, P = shop practice (an equivalent may be proposed in writing), E = client requirement.", fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.5, 0.008, FOOT, ha="center", fontsize=7, color="#666")

# ============ PLAN FROM ABOVE + numbered notes
ax = fig.add_axes([0.02, 0.565, 0.96, 0.31])
R(ax, 0, 0, L, W, "#d2d2d2", lw=0.3, z=2)                                                 # tray floor
R(ax, A, 0, L - 2 * A, TT, "#111", z=5); R(ax, A, W - TT, L - 2 * A, TT, "#111", z=5)   # side walls
R(ax, L - TT, A, TT, W - 2 * A, "#111", z=5)                                               # far wall
if P.get("tray_push_rim"):
    R(ax, 0, A, TT, W - 2 * A, "#111", z=5)                                                # push stopper wall (none since 11 Nov: flush mouth)
for cx_, cy_ in ((0, 0), (0, W - A), (L - A, 0), (L - A, W - A)):
    R(ax, cx_, cy_, A, A, "#2a2a2a", z=6)                                                  # posts
for p in ups:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#111", z=6)
hidden = [(0, A), (L - A, L)] + [(bb[p["name"]].xmin, bb[p["name"]].xmax) for p in crosses] + [(x0 - bar_w / 2, x0 + bar_w / 2) for x0 in cx]
for x0, x1 in hidden:
    for xx in (x0, x1):
        ax.plot([xx, xx], [A, W - A], color=GREY, lw=0.5, ls=(0, (3, 2)), zorder=4)
bay_y = []
y = A
for i, b_ in enumerate(P["bays"]):
    bay_y.append((y, b_)); y += b_ + (D if i < 3 else 0)
for y0_, bw_ in (bay_y if P.get("floor_drain") else []):
    for x_ in (35, L - 34):
        ax.add_patch(Circle((x_, y0_ + bw_ / 2), 5, fc="white", ec=INK, lw=0.4, zorder=7))
frame(ax, (-330, 4010), (-255, 790), "PLAN FROM ABOVE  (push end on the left, side A at the bottom; dashed = members under the tray)")
dim(ax, (0, W), (L, W), 175, f"{L} overall (frame and tray)")
dim(ax, (A, W), (L - A, W), 95, f"{L - 2 * A} clear between the posts")
dim(ax, (L, 0), (L, W), 70, f"{W} overall", vertical=True)
dim(ax, (L, A), (L, W - A), 150, f"{W - 2 * A} clear inside", vertical=True)
# bay chain on the left
ys = [A]
for y0_, bw_ in bay_y:
    ys += [y0_ + bw_]
    if y0_ + bw_ < W - A - 1:
        ys += [y0_ + bw_ + D]
chain(ax, ys, -70, fs=6.5, vertical=True, tick=8, labels=[f"{P['bays'][0]:g}", "", "", "", "", "", f"{P['bays'][3]:g}"])
ax.text(110, W / 2, f"{D} / {P['bays'][1]:g} / {D} / {P['bays'][2]:g} / {D}  (bars {D + P['bays'][1]:g} c/c)", rotation=90, ha="center", va="center", fontsize=6.3, color=RED, zorder=9,
        bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
# centre-line chain below
chain(ax, [0, cx[0]] + cross_c + [cx[1], L], -130, fs=6.5)
ax.text(0, -190, f"centre lines of the members under the tray, from the push face: caster bar {cx[0]}, 25x5 bars {cross_c[0]:g} / {cross_c[1]:g} / {cross_c[2]:g}, caster bar {cx[1]}.\nClear floor spans {spans[0]:g} / {spans[1]:g} / {spans[2]:g} / {spans[3]:g}.", ha="left", va="top", fontsize=6.5, color=RED)
# balloons
balloon(ax, "S1", (560, 100), (560, -30))
balloon(ax, 2, (3, 400), (-240, 500), note=True)
balloon(ax, 3, (L - 1, 420), (L + 60, 600), note=True)
balloon(ax, "D1", (8, 270), (-240, 300))
balloon(ax, "F1", (L - 12, W - 12), (L + 200, 680))
balloon(ax, 7, (35, bay_y[0][0] + bay_y[0][1] / 2), (-240, 100), note=True)
balloon(ax, "B3", (cross_c[1], 60), (cross_c[1] + 150, -30))
balloon(ax, "B4", (cx[1] - bar_w / 2 - 1, 80), (cx[1] - 40, -30))
balloon(ax, "B1", (250, A / 2), (250, -30))                      # review 03: every cut-list ref on this sheet has a balloon
balloon(ax, "B2", (A / 2, 200), (-240, 200))
balloon(ax, "K1", (L - 0.5, A / 2), (L + 130, -30))
notes = [
    (1, f"TRAY (S1): {TT:g} mm sheet, press-brake folded. Floor {L} x {W}; walls {RIM + TT:g} outside ({RIM} above the floor) on both long sides (x {A + 2}-{L - A - 2}: between the posts, 2 clear) and across the far end\n"
        f"    (y {A + 2}-{W - A - 2}); corners notched 27 x 27 round the posts (2 mm clearance). The 1270 +2/-0 clear between the posts governs; walls cut to suit.   M: 50 rim on three sides.   P: gauge."),
    (2, f"PUSH END: open. The floor ends flush with the push face of the end tube, between the posts (y {A + 2}-{W - A - 2}), with no lip: flags and boards slide straight in.\n"
        "    Floor edge flush 0/-1, deburred and eased; seams 15 long at 100 c/c to the end tube, ground flush with the push face.   M: flush.   P: seams."),
    (3, f"FAR WALL: the same wall, {RIM + TT:g} outside ({RIM} above the floor), nothing taller.   M."),
    (4, f"DIVIDER BARS (D1): three {D}x{D}x{DT:g} 2 back from the push face (clear of the retaining bar), x {bb[ups[0]['name']].xmin:g}-{bb[ups[0]['name']].xmax:g} (over the push end tube), y {up_y[0]:g} / {up_y[1]:g} / {up_y[2]:g} (+{D}), {D + P['bays'][1]:g} c/c, from the floor to z {bb[ups[0]['name']].zmax:g}.\n"
        f"    Inside the 490: bay {P['bays'][0]:g} / bar {D} / slot {P['bays'][1]:g} / bar {D} / slot {P['bays'][2]:g} / bar {D} / bay {P['bays'][3]:g}.   P: 16x16 stock.   Slots {P['bays'][1]:g} +1/-0 (gauge), the bar group centred ±1; bays take the remainder."),
    (5, "FLOOR: bare, no strips; the divider lines are held at the upper-rail level (dividers sheet).   E."),
    (6, "POSTS (F1): 25x25x1.5, standing on the under-frame corners, outside the tray walls, flush with the frame sides and ends.   M.   (Counted with the frame.)"),
] + ([(7, f"DRAINS: Ø{P['floor_drain']} at both ends of every bay and slot (8), x 35 and {L - 34}: clear of the end tubes, the 25x5 bars and the far caster bar; Ø8 so a 3/8 in flag rod cannot catch.   E.")]
     if P.get("floor_drain") else [(7, "FLOOR HOLES: no drains; only the 8 plug-weld holes Ø8 over the end tubes (note 11).   E.")]) + [
    (8, f"UNDER THE TRAY (dashed; B1, B2, B3): under-frame 25x25x1.5 = two longs {L}, two ends {W - 2 * A}; plus three 25x5 flat bars on edge inside it, centres x {cross_c[0]:g} / {cross_c[1]:g} / {cross_c[2]:g},\n"
        f"    clear floor spans {spans[0]:g} / {spans[1]:g} / {spans[2]:g} / {spans[3]:g}. Bars 1 and 3 carry the under-floor box (13), bar 2 its strap.   P: the bars keep the 2 mm floor flat."),
    (9, f"CASTER BARS (B4): {bar_t:g} mm plate laser-cut from the DXF with its holes (recommended) or flat 180 x {bar_t:g} cut to {bar_w:g} and drilled, {bb[bars[0]['name']].ymax - bb[bars[0]['name']].ymin:g} long, LET INTO the under-frame, centres x {cx[0]} / {cx[1]} (notch {bar_w + 2 * P['caster_notch_clear']:g} wide in both longs, {P['caster_notch_clear']:g} clear each side: bottom wall removed, both side walls cut {bar_t:g} deep), flush underneath;\n"
        f"    8 x M8 DIN 929 weld nuts on top, pilots in Ø10.6 holes (pattern {2 * HX:g} x {2 * HY:g} per caster). The outer row (y {row_y:g}) ends up inside the long ({NUT_D:g} AF in a 22 cavity): flats parallel to the long's walls ({NUT_D:g} across in y: {row_y - NUT_D / 2 - 1.5:g} / {23.5 - row_y - NUT_D / 2:g} clear); a fillet ~5 long on each of the four flats beside the two corners pointing ±x, never on the flats facing the walls;\n"
        f"    weld the nuts before the bar goes in, then HOLD POINT: every nut takes 30 N m on a bolt before the bar goes in. Trial-fit the bar in a tube offcut. Undersides coplanar ≤ 1."),
    (10, "TUBE ENDS AND VENTS (K1): the four open ends of the under-frame longs get a 25x25x1.5 cap plate welded flush over the end (the longs are cut 1.5 short each end: sheet 8); Ø5 vent per closed tube before powder coat (sheet 9).   P."),
    (11, "BUILD ORDER AND WELDS (detail: CB4-011 §4-5): under-frame upside down on a flat table; caster bars dropped into the notches and tacked, undersides coplanar ≤ 1; bottom-wall cut edges butt-welded\n"
        "    and ground flush; each long's outer wall to the bar end: a flush seam along the full 175, dressed; nothing proud in the caster seats (175 x 140). Turn UPRIGHT, before the tray: bar-to-long fillets a=1.5 from above; re-check coplanarity; zinc primer X3 on the bars' top faces and the tray above them. Tray BEFORE the posts: 4 plug welds Ø8 per end\n"
        "    into B2 from above (x 14 / 1306, y 115 / 241 / 299 / 425), ground flush; from below a=1.5 stitch 20/100 on the longs' inner faces and 15/100 both sides of each 25x5 bar; none on the folds or in the\n"
        "    B2-B4 pockets. Then the divider bars (tacked; dividers sheet), then the posts in the 27 x 27 notches: foot welded on all four faces, the 2 mm notch gap filled; only the push face dressed, without thinning the wall."),
    (12, f"MATERIALS, DATUMS, TOLERANCES: tube S235JRH EN 10219-1, flat bar S275JR, tray DC01 2.0 inside radius 2.0; datums = push face (x) and side A (y). Positions are centres (c/l) unless marked 'edge'.\n"
        f"    ISO 2768-mK; under-frame 1320 +2/-0 (the 1270 clear between the posts follows); diagonals <= 3; slots {P['bays'][1]:g} +1/-0, the bar group centred ±1, bays the remainder; caster-bar undersides coplanar <= 1.\n"
        f"    Caster-bar holes Ø10.6 (weld-nut pilot 10.5; check the nut maker's hole) at x {cx[0] - HX:g} / {cx[0] + HX:g} and {cx[1] - HX:g} / {cx[1] + HX:g}, y {row_y:g} / {cy0 + HY:g} / {W - cy0 - HY:g} / {W - row_y:g}.\n"
        f"    Caster bolts and washers: N2 / N3 (sheet 8), 22 N m; threads and seats masked from paint, seats zinc-primed. Edges eased (radius 1); the tray walls' free corners R5 (in the DXF); the caster bars B4 keep square corners."),
    (13, f"UNDER-FLOOR CRATE BOX (S2, B5, B6; E): {BT:g} mm folded tray, open on both long sides with {LIP} lips hemmed {HEM}; {XB1 - XB0:g} x {W} x {BD} outside, between bars 1 and 3 (1 clear each end; the knobs draw it in);\n"
        f"    end-wall tabs {UB['tab']} tall, {UB['play']} in from the longs; guide 16x16x1.5 across the floor at x {ug_.xmin:g}-{ug_.xmax:g}, 3 clear of the hems, ends capped; strap 20x3 up to bar 2.\n"
        f"    REMOVABLE, tool-free: 4 star-knob screws M6 (2 per end, from inside the box) into weld nuts on bars 1 and 3, 1 through the strap into bar 2; each knob kept captive in the box by an O-ring on its stud (N11). Sheet 9."),
]
yt = 780
for n, t in notes:
    ax.add_patch(Rectangle((1700 - 18, yt - 16 - 18), 36, 36, fc="white", ec=BLUE, lw=0.8, zorder=11))   # note flag (square); part balloons are circles with the ref
    ax.text(1700, yt - 16, str(n), ha="center", va="center", fontsize=7, color=BLUE, fontweight="bold", zorder=12)
    import textwrap as _tw
    t = "\n".join(_tw.wrap(" ".join(part.strip() for part in t.split("\n")), 184, subsequent_indent="    "))   # review 02: inside the panel
    tx_ = ax.text(1745, yt, t, ha="left", va="top", fontsize=5.5, color="#222", zorder=10, linespacing=1.0)   # review 02: notes grew ~3 lines; review 03: 1.0
    fig.canvas.draw()
    eb_ = tx_.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    yt = eb_.y0 - 4

# ============ FROM BELOW
ax = fig.add_axes([0.02, 0.305, 0.33, 0.235])
R(ax, 0, 0, L, W, "#c3c3c3", lw=0.3, z=2)                                                   # tray underside
R(ax, 0, 0, L, A, "#3a3a3a"); R(ax, 0, W - A, L, A, "#3a3a3a"); R(ax, 0, A, A, W - 2 * A, "#3a3a3a"); R(ax, L - A, A, A, W - 2 * A, "#3a3a3a")
for p in crosses:
    b = bb[p["name"]]; R(ax, b.xmin, A, b.xmax - b.xmin, W - 2 * A, "#6a6a6a", z=4)
ub_ = bb["Under-floor box"]; R(ax, ub_.xmin, 0, ub_.xmax - ub_.xmin, W, "#dedede", ec="none", z=3)      # box floor (open sides)
R(ax, ub_.xmin, 0, BT, W, "#333", z=4); R(ax, ub_.xmax - BT, 0, BT, W, "#333", z=4)                               # end walls
R(ax, ub_.xmin + BT, 0, ub_.xmax - ub_.xmin - 2 * BT, 2 * BT, "#333", z=4); R(ax, ub_.xmin + BT, W - 2 * BT, ub_.xmax - ub_.xmin - 2 * BT, 2 * BT, "#333", z=4)   # lips (hemmed)
R(ax, ug_.xmin, ug_.ymin, 16, ug_.ymax - ug_.ymin, "#777", z=4)                                                     # guide
if UB.get("drains"):          # review 03: no drains since 5 Nov; the circles were still drawn
    for _x in (ub_.xmin + 30, ub_.xmax - 30):
        for _y in (30, W - 30):
            ax.add_patch(Circle((_x, _y), 5, fc="white", ec=INK, lw=0.4, zorder=8))
    for _x in (ug_.xmin - 14, ug_.xmax + 14):
        for _y in (50, W - 50):
            ax.add_patch(Circle((_x, _y), 5, fc="white", ec=INK, lw=0.4, zorder=8))
for yc in (cy0, W - cy0):
    ax.add_patch(Circle((cx[0], yc), SWR, fc="none", ec=BLUE, lw=0.5, ls=(0, (2, 2)), zorder=7))                  # swivel sweep
for x0 in cx:
    R(ax, x0 - bar_w / 2, 0, bar_w, W, "#222", z=5)
    for yc in (cy0, W - cy0):
        _px, _py = (CPX, CPY) if x0 == cx[0] else P.get("caster_plate_rigid", (CPX, CPY))
        R(ax, x0 - _px / 2, yc - _py / 2, _px, _py, "none", ec=RED, lw=0.6, z=7, ls="--")
        for dx in (-HX, HX):
            for dy in (-HY, HY):
                ax.add_patch(Circle((x0 + dx, yc + dy), 5, fc="white", ec=INK, lw=0.4, zorder=8))
frame(ax, (-170, L + 170), (-330, W + 150), "FROM BELOW  (same orientation)")
balloon(ax, "S2", (520, 400), (470, W + 95)); balloon(ax, "B6", (ug_.xmin + 4, W / 2), (620, W + 95)); balloon(ax, "B5", (ug_.xmax - 4, 480), (770, W + 95))
dim(ax, (cx[0], 0), (cx[1], 0), -70, f"{P['wheelbase']} kingpin to kingpin")
dim(ax, (0, 0), (cx[0], 0), -130, f"{cx[0]}", fs=6.5)
dim(ax, (cx[1], 0), (L, 0), -130, f"{L - cx[1]}", fs=6.5)
dim(ax, (L + 20, cy0), (L + 20, W - cy0), 50, f"{P['track']} track", vertical=True)
dim(ax, (cx[0] - bar_w / 2, W), (cx[0] + bar_w / 2, W), 50, f"{bar_w:g}")
dim(ax, (cx[1] - HX, W), (cx[1] + HX, W), 50, f"{2 * HX:g} holes", fs=6)
dim(ax, (-20, cy0 - HY), (-20, cy0 + HY), -50, f"{2 * HY:g}", vertical=True, fs=6)
lab(ax, f"caster plates dashed: {CPX:g} x {CPY:g}, swivel and rigid; holes {2 * HX:g} x {2 * HY:g}: Ø10.6 in the bar, M8 weld nuts;\n"
        f"confirm the casters before drilling. Blue: swivel sweep R{SWR}, {XB0 - cx[0] - SWR:g} clear of the box (measure it with the pedal: 225 max).\n"
        f"Grey: box floor, open both sides, {LIP} lips; dark: end walls bolted to bars 1 and 3; guide under bar 2", (cx[0] + CPX / 2, cy0 - CPY / 2), (L / 2, -262), ha="center")

# ============ LONG SECTION
ax = fig.add_axes([0.365, 0.305, 0.405, 0.235])
R(ax, 0, G, L, A, "#e6e6e6", ec="#aaa")                                  # long B beyond
R(ax, A, G + ZF, L - 2 * A, RIM, "#e6e6e6", ec="#aaa")                   # side wall B beyond
R(ax, 0, G, A, A, "#151515", z=6); R(ax, L - A, G, A, A, "#151515", z=6)   # end tubes cut
for p in crosses:
    b = bb[p["name"]]; R(ax, b.xmin, G, b.xmax - b.xmin, A, "#151515", z=6)
for x0 in cx:
    R(ax, x0 - bar_w / 2, G, bar_w, bar_t, "#151515", z=7)
    R(ax, x0 - CPX / 2, G - CPT, CPX, CPT, "#999", z=4)
R(ax, 0, G + A, L, TT, "#6d6d6d", z=6)                                   # floor cut
ub = bb["Under-floor box"]
R(ax, ub.xmin, G - BD, ub.xmax - ub.xmin, BT, "#333", z=5)                                   # box floor (cut)
R(ax, ub.xmin, G - BD, BT, BD + TAB, "#333", z=5); R(ax, ub.xmax - BT, G - BD, BT, BD + TAB, "#333", z=5)   # end walls + tabs on the bars
ug = bb["Under-floor box guide"]; R(ax, ug.xmin, G - BD + BT, 16, 16, "#555", z=6)                           # guide cut
R(ax, us_.xmin, G + us_.zmin, us_.xmax - us_.xmin, us_.zmax - us_.zmin, "#e6e6e6", ec="#aaa", z=1)               # strap beyond (centre line)
R(ax, ub.xmin + BT, G - BD, ub.xmax - ub.xmin - 2 * BT, LIP, "#e6e6e6", ec="#aaa", lw=0.5, z=1)                  # lip beyond
for _i, _x in enumerate((ub.xmin + BT + (ug.xmin - ub.xmin - BT - 330) / 2, ug.xmax + (ub.xmax - BT - ug.xmax - 330) / 2)):
    R(ax, _x, G - BD + BT, 330, 165, "#dbe7f3", ec="#6b8db5", lw=0.6, z=2)                   # half crates (ghost)
    ax.text(_x + 165, G - BD + 82, "half crate\n330 x 165", ha="center", va="center", fontsize=5.5, color="#3b5f8a", zorder=3)
dim(ax, (ub.xmin, G - BD - 30), (ub.xmax, G - BD - 30), 0, "", fs=6)
_bk = dict(fontsize=6, color=RED, va="bottom", zorder=9, bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))   # text split either side of the guide's leader
ax.text(ug.xmin - 14, G - BD - 25, f"box {ub.xmax - ub.xmin:g} outside", ha="right", **_bk)
ax.text(ug.xmax + 14, G - BD - 25, f"(x {ub.xmin:g}-{ub.xmax:g}), {BL_IN:g} inside", ha="left", **_bk)
dim(ax, (ub.xmax + 30, G - BD), (ub.xmax + 30, G), 0, f"{BD} deep, {BD - BT:g} clear", vertical=True, fs=6)
dim(ax, (ub.xmin - 30, 0), (ub.xmin - 30, G - BD), 0, f"{G - BD:g} AGL", vertical=True, fs=6)
R(ax, L - TT, G + ZF, TT, RIM, "#111", z=7)                               # far wall cut
if P.get("tray_push_rim"):
    R(ax, 0, G + ZF, TT, P["tray_push_rim"], "#111", z=7)                 # push stopper wall cut (none: flush mouth)
for x0 in cx:
    ax.add_patch(Circle((x0, WR), WR, fc="#f0f0f0", ec="#999", lw=0.5, zorder=1))
    R(ax, x0 - 20, WR, 40, G - CPT - WR, "#e8e8e8", ec="#aaa", z=1)
ax.plot([-100, L + 100], [0, 0], color="#444", lw=0.8)
frame(ax, (-150, L + 520), (-75, 700), "LONG SECTION through flag bay A (y = 115), looking toward side B")
balloon(ax, "C1", (cx[0] + 70, 55), (268, 30)); balloon(ax, "C2", (cx[1] - 75, 60), (950, 32))
dim(ax, (L + 40, 0), (L + 40, G), 30, f"{G} under-frame", vertical=True, fs=6.3)
dim(ax, (L + 40, 0), (L + 40, G + ZF), 130, f"{G + ZF:g} floor", vertical=True, fs=6.3)
dim(ax, (L + 40, 0), (L + 40, G + ZF + RIM), 250, f"{G + ZF + RIM:g} rim top (AGL)", vertical=True, fs=6.3)
dim(ax, (-40, G), (-40, G + A), -30, "25", vertical=True, fs=6)
dim(ax, (-40, G + ZF), (-40, G + ZF + RIM), -70, f"{RIM} rim", vertical=True, fs=6)
dim(ax, (cx[0] - bar_w / 2, G - CPT), (cx[0] + bar_w / 2, G - CPT), -25, f"{bar_w:g} x {bar_t:g} bar let in", fs=6)
edges_ = [A] + [v for c in cross_c for v in (c - 2.5, c + 2.5)] + [L - A]
chain(ax, edges_, G + 120, fs=6.5, labels=[f"{spans[0]:g}", "", f"{spans[1]:g}", "", f"{spans[2]:g}", "", f"{spans[3]:g}"])
ax.text(L / 2, G + 178, "clear floor spans between the end tubes and the 25x5 bars", ha="center", fontsize=6.5, color=RED, zorder=40, bbox=dict(fc="white", ec="none", pad=0.3, alpha=1.0))
lab(ax, "push end: open, the floor flush with the push face (M)", (2, G + ZF - 1), (350, G + 260), ha="center")
lab(ax, "floor 2.0 on the under-frame (the band behind is tray side wall B)", (500, G + A + 1), (720, G + 310), ha="center")
lab(ax, "far wall 50 above the floor, between the far posts", (L - 1, G + ZF + 25), (1060, G + 230), ha="center")
lab(ax, "25x5 bars on edge inside the under-frame; bars 1 and 3 carry the box end walls", (cross_c[0], G + 12), (420, G + 375), ha="center")
lab(ax, f"open both sides, {LIP} lip (light, beyond): crates slide in over it; 16x16 guide across the floor, 20x3 strap up to bar 2", (ug.xmin + 8, G - BD + BT + 16), (ug.xmin + 40, -32), ha="center")

# ============ CROSS-SECTION at the push caster line
ax = fig.add_axes([0.785, 0.305, 0.195, 0.235])
x0 = cx[0]
R(ax, 0, G, A, A, "#151515"); R(ax, W - A, G, A, A, "#151515")            # longs cut
R(ax, 0, G + A, W, TT, "#6d6d6d", z=6)                                    # floor cut
R(ax, 0, G + ZF, TT, RIM, "#111", z=7); R(ax, W - TT, G + ZF, TT, RIM, "#111", z=7)   # rim walls cut
R(ax, 0, G, W, bar_t, "#151515", z=7)                                     # caster bar cut, let into the band
for yc_ in (cy0, W - cy0):
    for dy in (-HY, HY):
        R(ax, yc_ + dy - NUT_D / 2, G + bar_t, NUT_D, NUT_H, "#777", z=8)   # weld nuts
for p in ups:
    b = bb[p["name"]]; R(ax, b.ymin, G + ZF, b.ymax - b.ymin, 200, "#e6e6e6", ec="#aaa", z=1)   # divider bars beyond, cropped
for yc_ in (cy0, W - cy0):
    R(ax, yc_ - CPY / 2, G - CPT, CPY, CPT, "#999", z=4)
    R(ax, yc_ - 30, G - 60, 60, 46, "#bbb", ec="#888", z=2)
    ax.add_patch(Rectangle((yc_ - P["wheel_w"] / 2, 0), P["wheel_w"], 200, fc="#f0f0f0", ec="#999", lw=0.5, zorder=1))   # tyre, cropped (85 wide pneumatic)
    for dy in (-HY, HY):
        ax.plot([yc_ + dy, yc_ + dy], [G - 20, G + 2], color=RED, lw=1.2, zorder=8)
ax.plot([-60, W + 60], [0, 0], color="#444", lw=0.8)
frame(ax, (-140, W + 150), (-30, 700), f"CROSS-SECTION at x = {x0} (push casters)")
dim(ax, (0, G + 120), (W, G + 120), 30, f"{W}")
dim(ax, (cy0, 0), (W - cy0, 0), -5, f"{P['track']} track")
dim(ax, (W + 20, G + ZF), (W + 20, G + ZF + RIM), 30, f"{RIM} rim", vertical=True, fs=6.5)
dim(ax, (-20, G), (-20, G + ZF), -40, f"tube 25 (bar {bar_t:g} inside) + floor {TT:g}", vertical=True, fs=6)
lab(ax, f"bar let into the band, flush underneath; outer bolt row {row_y:g}\nin from the side, its weld nut inside the long tube cavity;\nM8x25 8.8 from below through the plate", (row_y, G + bar_t + NUT_H), (W / 2, G + 360), ha="center")
lab(ax, "bare floor; the divider bars rise from it at the mouth (beyond)", (270, G + ZF + 2), (W / 2, G + 255), ha="center")

# ============ MEMBER TABLE
ax = fig.add_axes([0.02, 0.03, 0.96, 0.25]); ax.axis("off")
ax.set_title("BASE MEMBERS (all read from the model; Ref. = cut-list reference, as on the balloons)", fontsize=9.5, loc="left", fontweight="bold")
rows = [
    ["S1", "Tray (floor + rim)", f"sheet {TT:g}, folded", f"{L} x {W}, walls {RIM + TT:g} outside", f"floor z {A}-{ZF:g}; walls {RIM + TT:g} outside ({RIM} above the floor) on both sides (x {A + 2}-{L - A - 2}) and the far end (y {A + 2}-{W - A - 2}), open and flush at the push end", f"{tray_kg:.1f}", "M: 50 rim on three sides, flush push end.  P: 2.0 sheet"],
    ["B1", "Under-frame longs (2)", "SHS 25x25x1.5", f"{L}", f"y 0-25 and {W - A}-{W}, z 0-25", f"{2 * kg['Under-frame long A']:.1f}", "M.  Cut 1317, capped 1.5 each end"],
    ["B2", "Under-frame ends (2)", "SHS 25x25x1.5", f"{W - 2 * A}", f"x 0-25 and {L - A}-{L}, between the longs", f"{2 * kg['Under-frame end push']:.1f}", "P"],
    ["B3", "Under-frame flat bars (3)", "flat 25x5 on edge", f"{W - 2 * A}", f"x {cross_c[0]:g} / {cross_c[1]:g} / {cross_c[2]:g}, z 0-25, between the longs", f"{sum(kg[p['name']] for p in crosses):.1f}", f"P: clear floor spans {spans[0]:g} / {spans[1]:g} / {spans[2]:g} / {spans[3]:g}; bars 1 and 3 carry the box, bar 2 its strap"],
    ["B4", "Caster bars (2)", f"flat {bar_w:g} x {bar_t:g}", f"{bb[bars[0]['name']].ymax - bb[bars[0]['name']].ymin:g}", f"x {cx[0]} and {cx[1]} centres, z 0-{bar_t:g} inside the band, full width y 0-{W}", f"{sum(kg[p['name']] for p in bars):.1f}", "M: let into the band, flush underneath; laser-cut from the DXF (recommended).  8 x M8 weld nuts each (bought, N1)"],
    ["D1", "Divider bars (3)", f"SHS {D}x{D}x{DT:g}", f"{bb[ups[0]['name']].zmax - bb[ups[0]['name']].zmin:g}", f"x {bb[ups[0]['name']].xmin:g}-{bb[ups[0]['name']].xmax:g} (2 back from the push face), y {up_y[0]:g} / {up_y[1]:g} / {up_y[2]:g} (+{D}), z {ZF:g}-{bb[ups[0]["name"]].zmax:g}, up to the gel-shelf tie", f"{sum(kg[p['name']] for p in ups):.1f}", f"P: 16x16 stock.  Cut {bb[ups[0]['name']].zmax - bb[ups[0]['name']].zmin - 1.5:g} + 1.5 cap = {bb[ups[0]['name']].zmax - bb[ups[0]['name']].zmin:g} finished (dividers sheet)"],
] + ([["–", "Drains (8)", f"Ø{P['floor_drain']} holes", "-", f"x 35 and {L - 34}, on the centre line of every bay and slot", "-", "E: clear of the end tubes and the far caster bar"]] if P.get("floor_drain") else []) + [
    ["F1", "Posts (4)", "SHS 25x25x1.5", "frame sheet", "on the under-frame corners, outside the tray walls", "-", "M: flush with the frame.  Counted with the frame"],
    ["S2, B5, B6", "Crate box + guide + strap", f"sheet {BT:g}; SHS 16x16; flat 20x3", f"{XB1 - XB0:g} x {W} x {BD}", f"x {XB0:g}-{XB1:g}, z -{BD} to 0; 5 M6 knobs", f"{BOXKG:.1f}", f"E: 2 half crates; floor {G - BD} AGL; removable"],
    ["C1, C2", "Casters (4)", "260, pneumatic", f"{G} tall", f"centres x {cx[0]} / {cx[1]}, y {cy0:g} / {W - cy0:g}; holes {2 * HX:g} x {2 * HY:g}", "bought", f"E: 2 swivel + wheel brake, 2 rigid, plates {CPX:g} x {CPY:g} ({CPY / 2 - cy0:g} past each side); bought C1 / C2"],
]
t = ax.table(cellText=rows, colLabels=["Ref.", "Member", "Section", "Length", "Position (model coords)", "kg", "Basis / notes"], loc="upper left",
             colWidths=[0.02, 0.13, 0.1, 0.08, 0.3, 0.04, 0.33], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.7); t.scale(1, 1.12)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
tot = tray_kg + 2 * kg["Under-frame long A"] + 2 * kg["Under-frame end push"] + sum(kg[p["name"]] for p in crosses) + sum(kg[p["name"]] for p in bars) + sum(kg[p["name"]] for p in strips) + BOXKG   # divider bars counted on the dividers sheet
try:
    from fitting import fit_tables; fit_tables(fig); fig._fitted = True
except ImportError:
    pass
_tb = t.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
fig.text(0.02, _tb.y0 - 0.006, f"Base: {tot:.1f} kg of steel (tray {tray_kg:.1f}, caster bars {sum(kg[p['name']] for p in bars):.1f}, crate box {BOXKG:.1f}, tube and bar {tot - tray_kg - sum(kg[p['name']] for p in bars) - BOXKG:.1f}; the divider bars are on the dividers sheet) + casters ~15 kg.  "
         f"Floor {G + ZF:g} off the ground, rim top {G + ZF + RIM:g}.  Outside {L} x {W}, inside {L - 2 * A} x {W - 2 * A}.  Kingpins {P['wheelbase']} apart, track {P['track']}.", fontsize=8, va="top")
plt.savefig(f"base_sheet_rev{P['rev']}.pdf"); plt.savefig(f"base_sheet_rev{P['rev']}.png", dpi=110)
print("ok", round(tot, 1), spans, cross_c)
