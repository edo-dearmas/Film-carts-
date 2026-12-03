"""Sheet 9: crate box part views, hole schedule, bend list, vent schedule. Positions read from the model parameters."""
import sys
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
import os; os.environ.setdefault("ES_SHEET", "details_sheet.py")
import shopclean, es_text  # noqa: F401  (shop hygiene + Spanish, Issue 01)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import cart_model as cm
from fitting import fit_tables

cm.configure("cart", show_load=False)
parts = cm.build(); P = cm.P
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
L, W, A = P["L"], P["W"], P["tube"]
U = P["under_box"]; BD, BT, LIP, HEM, TAB, PL = U["depth"], U["t"], U["lip"], U["hem"], U["tab"], U["play"]
XB0, XB1 = bb["Under-floor box"].xmin, bb["Under-floor box"].xmax      # 1 clear to the inner faces of bars 1 and 3
BL = XB1 - XB0
GX = P["cross_x"][1] - 8 - XB0          # guide, box-local
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."
bays = P["bays"]
yc = [A + bays[0] / 2, A + bays[0] + 16 + bays[1] / 2, A + bays[0] + 32 + bays[1] + bays[2] / 2, W - A - bays[3] / 2]
cx = (P["caster_x_push"], P["caster_x_push"] + P["wheelbase"])
_hx, _hy, _cy0 = P["caster_holes"][0] / 2, P["caster_holes"][1] / 2, (W - P["track"]) / 2   # pneumatic (7 Nov): computed (was 52.5 / 12 / +40 hard-coded)
hole_x = [c + d for c in cx for d in (-_hx, _hx)]
hole_y = [_cy0 - _hy, _cy0 + _hy, W - _cy0 - _hy, W - _cy0 + _hy]
riv_x = list(range(60, L - 59, 150))
RIV = 17                                 # rivet line from the long's outer face (pan sheet)
DR, BG = U.get("drains", True), U.get("bungee", True)


def R(ax, x, y, w, h, fc="none", ec=INK, lw=0.6, z=3, **kw):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z, **kw))


def dim(ax, p1, p2, off, text, vertical=False, fs=6.3):
    (x1, y1), (x2, y2) = p1, p2
    kw = dict(color=RED, lw=0.5, zorder=9)
    if vertical:
        xo = x1 + off
        ax.plot([x1, xo], [y1, y1], **kw); ax.plot([x2, xo], [y2, y2], **kw)
        ax.annotate("", (xo, y1), (xo, y2), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=0.5, mutation_scale=6), zorder=9)
        ax.text(xo + (5 if off >= 0 else -5), (y1 + y2) / 2, text, rotation=90, va="center", ha="left" if off >= 0 else "right", fontsize=fs, color=RED,
                bbox=dict(fc="white", ec="none", pad=0.2, alpha=0.85), zorder=9)
    else:
        yo = y1 + off
        ax.plot([x1, x1], [y1, yo], **kw); ax.plot([x2, x2], [y2, yo], **kw)
        ax.annotate("", (x1, yo), (x2, yo), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=0.5, mutation_scale=6), zorder=9)
        ax.text((x1 + x2) / 2, yo + (4 if off >= 0 else -4), text, ha="center", va="bottom" if off >= 0 else "top", fontsize=fs, color=RED,
                bbox=dict(fc="white", ec="none", pad=0.2, alpha=0.85), zorder=9)


def frame(ax, xl, yl, title):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#c4c4c4"); s.set_linewidth(0.6)
    ax.set_title(title, fontsize=9, loc="left", fontweight="bold", pad=3)


def table(ax, title, cols, rows, widths, fs=6.2, scale=1.2):
    ax.axis("off"); ax.set_title(title, fontsize=9, loc="left", fontweight="bold", pad=2)
    t = ax.table(cellText=rows, colLabels=cols, loc="upper left", colWidths=widths, cellLoc="left")
    t.auto_set_font_size(False); t.set_fontsize(fs); t.scale(1, scale)
    for (r, c), cell in t.get_celld().items():
        cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
        if r == 0:
            cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")


fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, "4x4 FLAG CART — CRATE BOX, HOLES, BENDS AND VENTS — REV 01  (sheet 9 of 9)", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, "Every drilled hole, fold and vent of the cart on one sheet. Box views in the box's own datums (x from its push-end outer face, y from side A, z from its underside). Hole positions on bars\n"
         f"and plates in cart coordinates: x from the push face, y from side A, z from the under-frame underside (= {P['ground']} above the ground). Folded dimensions are outside dimensions; the shop adds its own bend allowance.",
         fontsize=8.2, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.008, FOOT, ha="right", fontsize=6.5, color="#666")

# ---- crate box plan (floor)
ax = fig.add_axes([0.02, 0.555, 0.46, 0.33])
R(ax, 0, 0, BL, W, fc="#e9e9e9")
R(ax, 0, 0, BT, W, fc="#555"); R(ax, BL - BT, 0, BT, W, fc="#555")                 # end walls
R(ax, BT, 0, BL - 2 * BT, BT + BT, fc="#999"); R(ax, BT, W - 2 * BT, BL - 2 * BT, 2 * BT, fc="#999")   # lips + hems
R(ax, GX, 2 * BT, 16, W - 4 * BT, fc="#777")                                         # guide
drains = [(30, 30), (30, W - 30), (BL - 30, 30), (BL - 30, W - 30), (GX - 14, 50), (GX - 14, W - 50), (GX + 16 + 14, 50), (GX + 16 + 14, W - 50)] if DR else []
for x, y in drains:
    ax.add_patch(Circle((x, y), 5, fc="white", ec=INK, lw=0.6, zorder=6))
frame(ax, (-120, BL + 160), (-150, W + 90), "S2 CRATE BOX — PLAN of the floor (open long sides along y 0 and y 540)")
dim(ax, (0, W + 10), (BL, W + 10), 30, f"{BL:g} outside")
dim(ax, (BL + 10, 0), (BL + 10, W), 40, f"{W} outside", vertical=True)
if DR:
    dim(ax, (0, -20), (30, -20), -30, "30", fs=5.8); dim(ax, (BL - 30, -20), (BL, -20), -30, "30", fs=5.8)
dim(ax, (0, -75), (GX, -75), -20, f"{GX:g} to the guide")
dim(ax, (GX, -75), (GX + 16, -75), -50, "16", fs=5.8)
if DR:
    dim(ax, (-15, 0), (-15, 30), -20, "30", vertical=True, fs=5.8)
    dim(ax, (-60, 0), (-60, 50), -20, "50", vertical=True, fs=5.8)
ax.text(45, W / 2 + 95, (f"8 drains Ø10: corners 30 / 30 from the outside;\n4 beside the guide, centres 14 from its faces, y 50 / 490.\n" if DR else "No holes in the floor.\n") + f"Guide SHS 16x16x1.5 across the floor, 3 clear of the hems,\nends capped (K2), stitched to the floor. Lips {LIP} high along\nboth open sides, top hemmed {HEM} inward (the crate's slide).\nCorner reliefs run 4.5 into the floor, round end (sheet 10).",
        fontsize=6.4, color=BLUE, va="center", bbox=dict(fc="white", ec="none", pad=1, alpha=0.9), zorder=8)

# ---- end wall elevation
ax = fig.add_axes([0.02, 0.27, 0.30, 0.26])
R(ax, 0, 0, W, BD, fc="#e9e9e9")
R(ax, A + PL, BD, W - 2 * A - 2 * PL, TAB, fc="#d5d5d5")
R(ax, 0, 0, W, BT, fc="#555")
for y in U["bolt_y"]:
    ax.add_patch(Circle((y, BD + TAB / 2), 3.3, fc="white", ec=INK, lw=0.6, zorder=6))
    yt_ = y + U["tether"] if y < W / 2 else y - U["tether"]
    ax.add_patch(Circle((yt_, BD - 12), 2, fc="white", ec=INK, lw=0.5, zorder=6))
for y in ((40, W - 40) if BG else ()):
    ax.add_patch(Circle((y, BT + 100), 4, fc="white", ec=INK, lw=0.6, zorder=6))
for y in (0, W - BT):
    R(ax, y, 0, BT, LIP, fc="#999")
frame(ax, (-110, W + 90), (-80, BD + TAB + 80), "S2 END WALL (both alike), seen from inside the box")
dim(ax, (0, -15), (W, -15), -30, f"{W}")
dim(ax, (A + PL, BD + TAB + 10), (W - A - PL, BD + TAB + 10), 20, f"tab {W - 2 * A - 2 * PL:g} x {TAB}, corners broken 3x45 (laps the bar's inner face)")
dim(ax, (W + 10, 0), (W + 10, BD), 25, f"{BD} (wall top = z 0)", vertical=True)
dim(ax, (W + 10, BD), (W + 10, BD + TAB / 2), 60, f"{TAB / 2:g}", vertical=True, fs=5.8)
if BG:
    dim(ax, (-20, 0), (-20, BT + 100), -20, f"{BT + 100:g}", vertical=True, fs=6)
ax.text(W / 2, BD - 46, f"2 x Ø6.6 (knobs) at y {U['bolt_y'][0]} / {U['bolt_y'][-1]}, {TAB / 2:g} above the wall top;\n2 x Ø4 (hanging points for coating) at y {U['bolt_y'][0] + U['tether']} / {U['bolt_y'][-1] - U['tether']}, 12 below it", ha="center", va="center", fontsize=6.2, color=BLUE, linespacing=1.3)
if BG:
    ax.text(W / 2, BT + 100 - 26, "2 x Ø8 bungee holes at y 40 / 500, 100 above the floor", ha="center", va="top", fontsize=6.2, color=BLUE)

# ---- lip detail
ax = fig.add_axes([0.33, 0.27, 0.15, 0.26])
R(ax, 0, 0, 60, BT, fc="#555")
R(ax, 0, 0, BT, LIP, fc="#555")
R(ax, BT, LIP - HEM, BT, HEM, fc="#555")
frame(ax, (-40, 80), (-25, 60), "LIP SECTION (side A)")
dim(ax, (-5, 0), (-5, LIP), -12, f"{LIP}", vertical=True, fs=6)
dim(ax, (BT + 10, LIP - HEM), (BT + 10, LIP), 12, f"hem {HEM}", vertical=True, fs=6)
ax.text(34, -9, f"floor {BT:g}", fontsize=6, color=BLUE)
ax.text(-35, -18, "inside R = t on every fold;\nhem closed flat (180°)", fontsize=6, color=BLUE)

# ---- hole schedule
_tie = bb["Gel bed mouth tie"]; _fp = bb["Gel deck far plate"]
_hy = sorted((bb[p["name"]].ymin, bb[p["name"]].ymax) for p in parts if p["name"].startswith("Divider") and "upright push" in p["name"])
_tie_y = [round((_hy[i][1] + _hy[i + 1][0]) / 2) for i in range(len(_hy) - 1)]
_k0_ = P["caster_x_push"]; _k1_ = _k0_ + P["wheelbase"]; _hw_ = (P["caster_bar"][0] + 2 * P.get("caster_notch_clear", 0)) / 2
bom_NX = (_k0_ - _hw_, _k0_ + _hw_, _k1_ - _hw_, _k1_ + _hw_)
holes = [
    ["B4 caster bars (2)", "Ø10.6 for M8 weld-nut pilots", "16", f"x {' / '.join(f'{v:g}' for v in hole_x)}; y {' / '.join(f'{v:g}' for v in hole_y)} (pattern {P['caster_holes'][0]:g} x {P['caster_holes'][1]:g} per caster)"],
    ["B3 cross bars 1 and 3", "Ø8.1 for M6 weld-nut pilots", "4", f"y {' / '.join(str(v) for v in U['bolt_y'])}, z {TAB / 2:g} ({TAB / 2:g} above the bar's bottom edge); nut on the outer face"],
    ["B3 cross bar 2", "Ø8.1 for M6 weld-nut pilot", "1", f"y {W / 2:g}, z {TAB / 2:g}; nut on the far face"],
    ["B6 strap", "Ø4; Ø6.6 drilled at the trial fit", "1 + 1", f"centred: Ø4 at z -15 (spare hanging point, below bar 2); Ø6.6 (knob) at z {TAB / 2:g}, marked through bar 2's weld nut with an M6 transfer screw at the trial fit, drilled with the box off"],
    ["S2 crate box tabs", "Ø6.6", "4", f"y {' / '.join(str(v) for v in U['bolt_y'])}, {TAB / 2:g} above the wall top (knob screws)"],
    ["S2 crate box end walls", "Ø4", "4", f"y {U['bolt_y'][0] + U['tether']} / {U['bolt_y'][-1] - U['tether']}, 12 below the wall top (the coater hangs the box from them)"],
] + ([["S2 crate box end walls", "Ø8 (bungee)", "4", "y 40 / 500, 100 above the floor"]] if BG else []) + ([["S2 crate box floor", "Ø10 drains", "8", "see the plan: 30 / 30 corners; beside the guide at y 50 / 490"]] if DR else []) + (
    [["S1 base tray floor", f"Ø{P['floor_drain']} drains", "8", f"x 35 and {L - 34}; y {' / '.join(f'{v:g}' for v in yc)} (centre of every bay and slot)"]] if P.get("floor_drain") else []) + [
    ["S1 base tray floor", "Ø8 for plug welds", "8", f"x {' / '.join(str(v) for v in P['tray_plug']['x'])}; y {' / '.join(str(v) for v in P['tray_plug']['y'])} (over the end tubes B2; welded from above, ground flush)"],
    ["B1 under-frame longs", f"notch {2 * _hw_:g} long", "4", f"x {bom_NX[0]:g}-{bom_NX[1]:g} and {bom_NX[2]:g}-{bom_NX[3]:g} (0.5 clear each side of the bar): bottom wall removed, both side walls cut 6 deep (the caster bar sits in it, flush underneath)"],
    ["A1 pan + F3 top longs", "Ø5.1: laser-cut in the pan; the longs drilled through it", "18", f"x {riv_x[0]}-{riv_x[-1]} at 150 (9 per side); y {RIV} / {W - RIV}; the longs drilled with the pan clamped on, before their caps and before coating"],
    ["A1 pan only", "Ø6 instead of Ø5.1 (laser)", "8", f"the outer two rivet positions at each end, both sides: x 60 / 210 / 1110 / 1260 (slip for expansion; the coater hangs the pan from x 60 / 1260)"],
    ["A2 shelf base + G2 mouth tie", "Ø5.1 in the tie (R2)", "4", f"through a perforation of A2: x {(_tie.xmin + _tie.xmax) / 2:g}; y ≈ 100 / {_tie_y[0]:g} / {_tie_y[1]:g} / 440 (between the divider bar heads); at the trial fit, before coating"],
    ["A2 shelf base + S3 far-plate foot", "Ø5.1 in the foot (R2)", "3", f"through a perforation of A2 (opened to Ø6.5, slip): x {_fp.xmin + 12.5:g}; y ≈ 100 / 270 / 440; at the trial fit, before coating"],
    ["F1 post A (push end)", "Ø10.2 (parking magnet M1)", "1", f"push face, y {A / 2:g}, z {P['mouth_bar']['park_z']:g}; before coating, masked; the magnet bonded after coating, about 0.8 proud (0.2 feeler to the hanging bar)"],
    ["F1 post A (push end)", "Ø9 (rivet nut N8, the bar's pivot)", "1", f"push face, y {A / 2:g}, z {P['mouth_bar']['zc']:g}; size to the nut's maker; before coating; N8 set after the frame and handles are welded, before H3/H4 and coating, thread plugged"],
    ["H3 retaining-bar keeper (1)", "M2.5 tapped (screw N7 for magnet M2)", "1", f"through the ceiling, on the plate's mid-plane, {-P['mouth_bar']['catch_x']:g} in front of the post face"],
    ["H2 retaining bar", "Ø10.3 (pivot, sleeve N10)", "1", "through the 12 at the post A end: centre of the R12.5 end, 12.5 from the end, mid-height"],
]
def below(ax, gap=0.032):
    """fit the tables drawn so far and return the figure y just under this axes' table, less a gap for the next title."""
    fit_tables(fig); r = fig.canvas.get_renderer()
    return min(t.get_window_extent(r).transformed(fig.transFigure.inverted()).y0 for t in ax.tables) - gap


ax = fig.add_axes([0.50, 0.60, 0.48, 0.28])
table(ax, "HOLE SCHEDULE (cart coordinates unless stated)", ["Part", "Hole", "Qty", "Position"], holes, [0.19, 0.2, 0.04, 0.57], fs=5.9, scale=1.04)
_y = below(ax)

bends = [
    ["S1 base tray, DC01 2.0", f"2 side walls and the far wall {P['tray_rim'] + P['tray_t']:g} outside ({P['tray_rim']} above the floor) up 90°; no fold at the push end (open, flush)", "2", "corners notched 27 x 27 round the posts; corners not welded"],
    ["S2 crate box, DC01 1.5", f"2 end walls {BD} up 90° (with tabs {TAB}); 2 lips 20 up 90°; 2 hems 8, 180° in", "1.5", "corner reliefs 4.5 into the floor, round end; not welded"],
    ["S3 gel far plate, DC01 1.5, 488 wide", f"Z: foot 30 outside at 90° toward the mouth (bottom); return {P['far_plate_return'] + P['far_plate_t']:g} outside ({P['far_plate_return']:g} behind the face) at 90° toward the far end (top)", "1.5", "no holes; cut to fit between the far posts"],
    ["A1 top pan, 5754 H22 2.0", "4 lips 50 outside up 90°", "2", "corner reliefs 5 x 5; corners not welded (MS-polymer sealant after coating)"],
    ["H1 loop handles, Ø25x2", "two 90° bends, R45 on the centre line, 355 between leg centre lines, 380 x 76 outer", "32.5", "R40-50 ok; bend from 600 and trim; mandrel or compression former"],
]
ax = fig.add_axes([0.50, _y - 0.17, 0.48, 0.17])
table(ax, "BEND LIST", ["Part", "Folds", "Inside radius", "Note"], bends, [0.2, 0.43, 0.07, 0.3], fs=5.9, scale=1.04)
_y = below(ax)

vents = [
    ["B1 under-frame longs (2)", "underside, x 1300 (beyond the far caster notch)"], ["B2 under-frame ends (2)", "underside, centre"],
    ["F1 posts (4)", "inner face, 50 below the top long"], ["F2 cage longs (2)", "underside, 60 from the far end"],
    ["F3 top longs (2)", "underside, 60 from the far end"], ["F4 side rails (4)", "underside, 60 from the far end"], ["D1 mouth bars (3)", "far-end face, 50 above the floor"],
    ["D2 mid bars (3)", "underside, 50 from the mouth"],
    ["B5 crate-box guide", "far-side face, 30 from side A"], ["H1 loop handles (2)", "underside of the lower leg (drains)"],
]
ax = fig.add_axes([0.50, _y - 0.2, 0.48, 0.2])
_h = (len(vents) + 1) // 2   # review 02: two pairs of columns (the schedule ran into the title block)
vents2 = [vents[i] + (vents[i + _h] if i + _h < len(vents) else ["", ""]) for i in range(_h)]
table(ax, "VENT SCHEDULE: one Ø5 per closed tube before coating", ["Member", "Where", "Member", "Where"], vents2, [0.22, 0.28, 0.22, 0.28], fs=5.9, scale=1.05)
print("vent table bottom", round(below(ax, 0.0), 3))
ax = fig.add_axes([0.02, 0.06, 0.46, 0.17]); ax.axis("off")
ax.text(0, 1, "NOTES\n1. S2 is removable without tools: after coating, 4 star-knob screws M6 (N5, Ø25) with conical spring washers (N6, bonded to the knobs with X4)\n    from inside the box into the weld nuts on bars 1 and 3, 1 through the strap B6 into bar 2; each knob kept captive by an O-ring N11 rolled onto\n    its stud behind the tab (or strap) after coating: unscrewed, the knobs stay in the box. Trial-fit before coating. Half crates: the client lends two for the trial fit;\n    height with feet ≤ 167 (172 of passage over the lip): measure them before folding S2. Edges eased (radius 1).\n2. Weld the guide B5 to the floor (a 15 stitch each side at both ends and at mid-length), ends capped (K2) and 3 clear of the hems; the strap B6 to\n    the guide; all before coating.\n3. Weld nuts DIN 929: pilot into the hole, projections on the bar face; weld before the bar is fitted. B4 outer rows (M8) end up inside the longs (14 AF\n    in a 22 cavity): flats parallel to the long's walls (6.0 / 2.0 clear); a fillet ~5 long on each of the four flats beside the two corners pointing ±x.\n    HOLD POINT: each nut takes 30 N m before the bar goes in.\n4. Rivet holes: laser-cut in the pan; the top longs drilled Ø5.1 through them before their caps and before coating (swarf blown out). A2 trial-fitted\n    before coating and the steel drilled Ø5.1 through its perforations. After coating: A2 first (R2 rivets, thin MS-polymer bead along each bed bar),\n    then A1 (MS-polymer bead inboard of the rivet line, not on it).",
        fontsize=6.3, va="top", linespacing=1.3, transform=ax.transAxes)
fit_tables(fig)
out = "/home/claude/cart/production_rev01/sheets/details_sheet_rev01"
plt.savefig(out + ".pdf"); plt.savefig(out + ".png", dpi=110)
print("ok", hole_x, hole_y, yc)
