"""Frame + rails: one dimensioned sheet (side elevation, far-end elevation, cage-frame plan, joint detail, member table).
Members on this sheet: the four posts, the two flat-bar rails per side, the two far crossbars (upper one with hook-keeper tabs),
the cage top frame (the original's top frame, 1247 above the floor) and the pan frame above it (Edo's gel-shelf layer).
Everything is read from the model."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import cart_model as cm

cm.configure("cart", show_load=False)
cm.P["rev"] = "01"
parts = cm.build(); P = cm.P
L, W, G, A, T = P["L"], P["W"], P["ground"], P["tube"], P["tube_t"]
TT, RIM = P["tray_t"], P["tray_rim"]
ZF = A + TT
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
import massfix  # review 02: EN 10219 tube sections
kg = {p["name"]: p["wp"].val().Volume() * 7.85e-6 * massfix.factor(p["name"]) for p in parts}
sec = {p["name"]: p["section"] for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#9a9a9a"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

posts = [p for p in parts if p["name"].startswith("Upright")]
rails = [p for p in parts if p["name"].startswith("Side rail")]
cross = [p for p in parts if p["name"].startswith("End crossbar far")]
cage = [p for p in parts if p["name"].startswith("Gel deck frame")]
panf = [p for p in parts if p["name"] in ("Top long A", "Top long B")]
FH = P.get("far_upper_h", RH if "RH" in dir() else 25)
RH, RT = P["rail_flat"]
SD = P["rail_rhs"][1] if P.get("rail_rhs") else RT          # side-rail depth (25x25 tube since 4 Nov)
FH = P.get("far_upper_h", RH)
FDZ = P.get("far_upper_dz", 0)      # 11 Nov: the upper far crossbar centred on the upper rail (-12.5)
RZ = P["rail_z"]
TAB_Y, TAB_W, TAB_H = P["far_tabs"] if P.get("far_tabs") else ((), 0, 0)
zc0, zc1 = bb["Gel deck frame long A"].zmin, bb["Gel deck frame long A"].zmax
zp0, zp1 = bb["Top long A"].zmin, bb["Top long A"].zmax
post_z0, post_z1 = bb["Upright push A"].zmin, bb["Upright push A"].zmax
tops = [p for p in parts if p["name"].startswith("Divider") and "mid rail" in p["name"]]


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
    ax.annotate(text, xy, txy, fontsize=fs, color=col, ha=ha, va="center", zorder=10,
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
fig.text(0.02, 0.978, f"4x4 MINI FLAG CART — FRAME AND RAILS — REV {P['rev']}", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, "Posts, square-tube side rails, flat-bar far crossbars, the cage longs (two longs, no end members, 1247 above the floor) and the pan longs over the post tops,\n"
         f"{P['gel_rise']} higher, with the gel shelf between them ({P['gel_rise'] - 25:g} clear between the two). All mm. Model z = 0 at the underside of the under-frame; ground {G} below it; floor at z {ZF:g}.\n"
         "Basis column: M = fixed dimension, P = shop practice (an equivalent may be proposed in writing), E = client requirement.",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.012, FOOT, ha="right", fontsize=6.5, color="#666")

# ============ SIDE ELEVATION (side A, looking at the outside face)
ax = fig.add_axes([0.02, 0.37, 0.56, 0.5])
# base band + tray wall for reference
R(ax, 0, G, L, A, "#d9d9d9", ec="#aaa"); R(ax, A, G + ZF, L - 2 * A, RIM, "#d9d9d9", ec="#aaa")
for x0 in (P["caster_x_push"], P["caster_x_push"] + P["wheelbase"]):
    ax.add_patch(Circle((x0, 100), 100, fc="#f3f3f3", ec="#bbb", lw=0.5, zorder=1))
ax.plot([-150, L + 150], [0, 0], color="#444", lw=0.8)
for p in posts:
    b = bb[p["name"]]
    if b.ymin < 10:
        R(ax, b.xmin, G + b.zmin, b.xmax - b.xmin, b.zmax - b.zmin, "#2a2a2a", z=6)
for p in rails:
    b = bb[p["name"]]
    if b.ymin < 10:
        R(ax, b.xmin, G + b.zmin, b.xmax - b.xmin, b.zmax - b.zmin, "#6a6a6a", z=5)
for nm in ("Gel deck frame long A", "Top long A"):
    b = bb[nm]; R(ax, b.xmin, G + b.zmin, b.xmax - b.xmin, b.zmax - b.zmin, "#4a4a4a", z=5)
# upper far crossbar (50 tall) and its tabs seen edge-on at the far face
R(ax, L - RT, G + RZ[1] + FDZ, RT, FH + TAB_H, "#4a4a4a", z=6)
frame(ax, (-540, L + 560), (-40, G + zp1 + 150), "SIDE ELEVATION, side A (outside face). Rails and cage long between the posts; the pan long lies on the post tops.")
dim(ax, (0, G + zp1), (L, G + zp1), 70, f"{L} overall")
dim(ax, (A, G + ZF + 160), (L - A, G + ZF + 160), 0, f"{L - 2 * A} clear between the posts (rails, cage longs)", fs=6.5)  # in the open flag bay (the gap under the pan long is too small now)
xr = L + 60
dim(ax, (xr, 0), (xr, G + ZF), 0, f"{G + ZF:g} floor", vertical=True, fs=6.5)
dim(ax, (xr, 0), (xr, G + RZ[0]), 90, f"{G + RZ[0]:g} lower rail bottom", vertical=True, fs=6.5)
dim(ax, (xr, 0), (xr, G + RZ[1]), 180, f"{G + RZ[1]:g} upper rail bottom", vertical=True, fs=6.5)
dim(ax, (xr, 0), (xr, G + zc0), 270, f"{G + zc0:g} cage long underside", vertical=True, fs=6.5)
dim(ax, (xr, 0), (xr, G + zp1), 360, f"{G + zp1:g} pan long top", vertical=True, fs=6.5)
xl_ = -60
dim(ax, (xl_, G + ZF), (xl_, G + RZ[0]), 0, f"{RZ[0] - ZF:g} floor to lower rail", vertical=True, fs=6.5)
dim(ax, (xl_, G + ZF), (xl_, G + RZ[1]), -100, f"{RZ[1] - ZF:g} floor to upper rail", vertical=True, fs=6.5)
dim(ax, (xl_, G + ZF), (xl_, G + zc0), -200, f"{zc0 - ZF:g} floor to cage long (flag 1219 + 28)", vertical=True, fs=6.5)
# the gap between the cage long and the pan long, labelled inside the gap (the rolls lie lower, on the base plate: their headroom is on sheet 5)
_bed = bb["Gel shelf base plate"].zmax; _pan = bb["Top gel pan"].zmin
ax.annotate("", (A + 45, G + zc1), (A + 45, G + zp0), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=0.5, mutation_scale=5), zorder=9)
ax.text(A + 75, G + (zc1 + zp0) / 2, f"{zp0 - zc1:g} clear between the longs (the rolls get {_pan - _bed:.0f}: sheet 5)", ha="left", va="center", fontsize=6.3, color=RED, zorder=9,
        bbox=dict(fc="white", ec="none", pad=0.2, alpha=0.9))
dim(ax, (xl_, G + post_z0), (xl_, G + post_z1), -380, f"post {post_z1 - post_z0:g}", vertical=True, fs=6.5)
balloon(ax, "F1", (12, G + 1000), (120, G + 1120))
balloon(ax, "F4", (600, G + RZ[0] + 12), (600, G + RZ[0] - 90))
balloon(ax, "F6", (L - 2, G + RZ[1] + 30), (L - 150, G + RZ[1] + 120))
balloon(ax, "F2", (660, G + zc0 + 12), (660, G + zc0 - 90))
balloon(ax, "F3", (1180, G + zp1 - 12), (1230, G + zp1 - 120))

# ============ FAR-END ELEVATION (looking at the far face; side A on the left)
ax = fig.add_axes([0.60, 0.37, 0.19, 0.5])
R(ax, 0, G, W, A, "#d9d9d9", ec="#aaa"); R(ax, A, G + ZF, W - 2 * A, RIM, "#d9d9d9", ec="#aaa")
for p in posts:
    b = bb[p["name"]]
    if b.xmin > L / 2:
        R(ax, b.ymin, G + b.zmin, b.ymax - b.ymin, b.zmax - b.zmin, "#2a2a2a", z=6)
R(ax, A, G + RZ[0], W - 2 * A, RH, "#6a6a6a", z=5)                     # lower far crossbar 25x5
R(ax, A, G + RZ[1] + FDZ, W - 2 * A, FH, "#6a6a6a", z=5)               # upper far crossbar 50x5
for yk in TAB_Y:
    R(ax, yk - TAB_W / 2, G + RZ[1] + FDZ + FH, TAB_W, TAB_H, "#4a4a4a", z=6)
for nmA, nmB in (("Gel deck frame long A", "Gel deck frame long B"), ("Top long A", "Top long B")):   # long ends seen end-on
    for nm in (nmA, nmB):
        b = bb[nm]; R(ax, b.ymin, G + b.zmin, b.ymax - b.ymin, b.zmax - b.zmin, "#4a4a4a", z=7)
b = bb["Gel deck far plate"]; R(ax, b.ymin, G + b.zmin, b.ymax - b.ymin, b.zmax - b.zmin, "none", ec=GREY, lw=0.5, z=2, ls=(0, (2, 2)))   # gel far plate (gel sheet), dashed
for p in tops:   # divider mid bars seen end-on through the open frame (dashed)
    b = bb[p["name"]]; R(ax, b.ymin, G + b.zmin, b.ymax - b.ymin, b.zmax - b.zmin, "none", ec=GREY, lw=0.5, z=4, ls=(0, (2, 2)))
ax.plot([-60, W + 60], [0, 0], color="#444", lw=0.8)
frame(ax, (-150, W + 150), (-40, G + zp1 + 150), "FAR-END ELEVATION (side A left)")
dim(ax, (0, G + zp1), (W, G + zp1), 60, f"{W}")
dim(ax, (A, G + zc0), (W - A, G + zc0), -60, f"{W - 2 * A} between the posts", fs=6.5)
ys = [A] + [yk - TAB_W / 2 for yk in TAB_Y] + [yk + TAB_W / 2 for yk in TAB_Y]
for yk in TAB_Y:
    ax.plot([yk, yk], [G + RZ[1] + FDZ + FH + TAB_H, G + RZ[1] + FDZ + FH + TAB_H + 40], color=RED, lw=0.5, zorder=9)
    ax.text(yk, G + RZ[1] + FDZ + FH + TAB_H + 45, f"{yk:g}", ha="center", va="bottom", fontsize=6, color=RED)
dim(ax, (W + 20, G + RZ[1] + FDZ), (W + 20, G + RZ[1] + FDZ + FH), 30, f"{FH}", vertical=True, fs=6)
balloon(ax, "F5", (W / 2, G + RZ[0] + 12), (W / 2, G + RZ[0] - 110))

# ============ PLAN OF THE CAGE TOP FRAME (looking down; pan frame removed)
ax = fig.add_axes([0.80, 0.60, 0.19, 0.27])
for p in cage:
    b = bb[p["name"]]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "#4a4a4a", z=5)
for cx_, cy_ in ((0, 0), (0, W - A), (L - A, 0), (L - A, W - A)):
    R(ax, cx_, cy_, A, A, "#2a2a2a", z=6)
b = bb["Gel deck far plate"]; R(ax, b.xmin, b.ymin, b.xmax - b.xmin, b.ymax - b.ymin, "none", ec=GREY, lw=0.5, z=4, ls=(0, (2, 2)))
ax.set_aspect("equal")
frame(ax, (-120, L + 160), (-160, W + 260), "CAGE LONGS, plan (pan longs removed)")
dim(ax, (0, W), (L, W), 150, f"{L}")
dim(ax, (A, W), (L - A, W), 70, f"{L - 2 * A} longs", fs=6.5)
dim(ax, (L, 0), (L, W), 60, f"{W}", vertical=True)
lab(ax, f"dashed: gel far plate; mid bars {zc0 - bb['Divider 1 mid rail 1'].zmin:g} lower", (1280, 400), (900, -110), ha="center", fs=6.5)
balloon(ax, "F2", (400, 12), (300, -70))

# ============ JOINT DETAIL: rail to post (plan section through the lower rail)
ax = fig.add_axes([0.80, 0.37, 0.19, 0.2])
R(ax, 0, 0, A, A, "#2a2a2a", z=6); R(ax, 1.5, 1.5, A - 3, A - 3, "white", ec="none", z=6)   # post section (hollow)
R(ax, -0.0, 0, 0, 0, "none")
R(ax, A, 0, 120, SD, "#6a6a6a", z=5); R(ax, A, 1.5, 120, SD - 3, "white", ec="none", z=5)   # rail tube, flush inside and out
ax.plot([A, A], [0, A], color=RED, lw=1.2, zorder=8)
frame(ax, (-30, 175), (-60, 70), "RAIL TO POST (plan section through a rail)")
dim(ax, (0, A + 6), (A, A + 6), 10, "25 post", fs=6)
dim(ax, (A + 120, 0), (A + 120, SD), 8, f"{SD:g}", vertical=True, fs=6)
ax.text(72, -40, f"SHS {RH}x{SD:g}x1.5, flush with the post inside and out.\nTop and bottom: fillet a=1.5. Sides: flare welds on the\npost's corner radii, filled flush; inner (bay) side dressed,\nouter side as welded (do not thin the 1.5 walls). Weld on the bench.", ha="center", va="center", fontsize=6, color=BLUE)

# ============ MEMBER TABLE
ax = fig.add_axes([0.02, 0.03, 0.96, 0.31]); ax.axis("off")
ax.set_title("FRAME MEMBERS (all read from the model; Ref. = cut-list reference, as on the balloons)", fontsize=9.5, loc="left", fontweight="bold")
pk = kg["Upright push A"]; rk = kg["Side rail A1"]; ck1 = kg["End crossbar far 1"]; ck2 = kg["End crossbar far 2"]
pk4 = sum(v for n, v in kg.items() if n.startswith("Upright ")); rk4 = sum(v for n, v in kg.items() if n.startswith("Side rail "))   # the four real parts (post A has the pivot holes)
cage_kg = sum(kg[p["name"]] for p in cage); pan_kg = sum(kg[p["name"]] for p in panf)
rows = [
    ["F1", "Posts (4)", f"SHS 25x25x{T:g}", f"{post_z1 - post_z0:g}", f"corners, z {post_z0:g}-{post_z1:g}; tops closed by the pan longs lying on them", f"{pk4:.1f}", f"M: flush, stop under the top longs.  E: pan longs {P['gel_rise']:g} above the cage longs (gel shelf)"],
    ["F4", "Side rails (4)", f"SHS {RH}x{SD:g}x1.5", f"{L - 2 * A}", f"y 0-{SD:g} and {W - SD:g}-{W} (flush inside and out), z {RZ[0]}-{RZ[0] + RH} and {RZ[1]}-{RZ[1] + RH}", f"{rk4:.1f}", f"E: lower rails level with the retaining bar H2, {RZ[0] - ZF:g} above the floor.  M: upper rails at {RZ[1] - ZF:g} (2/3 of a flag).  E: frame tube; Ø5 vent underside"],
    ["F5, F6", "Far crossbars (2)", f"flat {RH}x{RT} / {FH}x{RT} on edge", f"{W - 2 * A}", f"x {L - RT}-{L} (flush with the far face); the lower one at the lower rails' height, the upper one {FH} tall and centred on the upper rails (z {RZ[1] + FDZ:g}-{RZ[1] + FDZ + FH:g})", f"{ck1 + ck2:.1f}", f"M: lower 25 tall, upper 50 tall, flat bar.  Push end: swing-down retaining bar (sheet 7)"],
    ["F2", "Cage longs (2)", f"SHS 25x25x{T:g}", f"{L - 2 * A}", f"between the posts, z {zc0:g}-{zc1:g} ({zc0 - ZF:g} above the floor); no end members", f"{cage_kg:.1f}", "M; between the posts, which continue to the pan longs (E)"],
    ["F3", "Pan longs (2)", f"SHS 25x25x{T:g}", f"{L}", f"lying on the post tops, full length, z {zp0:g}-{zp1:g}; no end members, the pan spans between them", f"{pan_kg:.1f}", f"M: longs on the posts, pan on the longs.  E: {P['gel_rise']:g} above the cage longs.  Cut 1317, capped 1.5 each end"],
]
t = ax.table(cellText=rows, colLabels=["Ref.", "Member", "Section", "Length", "Position (model coords)", "kg", "Basis / notes"], loc="upper left",
             colWidths=[0.02, 0.12, 0.11, 0.08, 0.31, 0.04, 0.32], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.8); t.scale(1, 1.15)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
tot = pk4 + rk4 + ck1 + ck2 + cage_kg + pan_kg
try:                                    # Issue 01: stack the summary and notes under the table (Spanish runs longer)
    from fitting import fit_tables as _ft; _ft(fig); fig._fitted = True
except ImportError:
    pass
_YB = [t.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted()).y0 - 0.012]


def _next(tx_, gap=0.009):
    fig.canvas.draw(); e_ = tx_.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    _YB[0] = e_.y0 - gap
    return tx_


_next(fig.text(0.02, _YB[0], f"Frame: {tot:.2f} kg of steel (posts {pk4:.2f}, rails {rk4:.2f}, crossbars {ck1 + ck2:.2f}, cage longs {cage_kg:.2f}, pan longs {pan_kg:.2f}).  "
         f"Heights above ground: floor {G + ZF:g}, rails {G + RZ[0]:g} / {G + RZ[1]:g}, cage longs {G + zc0:g}-{G + zc1:g}, pan long top {G + zp1:g}.\n"
         f"Ladder jig, measured from the post foot: lower rail underside {RZ[0] - post_z0:g}, upper rail underside {RZ[1] - post_z0:g}, cage long underside {zc0 - post_z0:g}, post {post_z1 - post_z0:g}.", fontsize=8, va="top", linespacing=1.35))
_next(fig.text(0.02, _YB[0], _wrapn("NOTES.  Build: side ladders flat on the bench (two posts + two rails + cage long per side, jig-held): weld all four seams at every rail and cage-long end and dress the inner (bay) face flush on the bench, turning the ladder over; the outer face stays as welded (sheet 1 note 3); rails straight within 2 after dressing; then stand them on the under-frame after the tray is on\n"
         "(base note 11) and join with the far crossbars; square and plumb, diagonals <= 3 at every level; pan longs on the post tops AFTER the gel shelf (gel sheet).  Welds: side rails (25x25 tube) butt\n"
         "to the post faces, flush inside and out: fillet a=1.5 top and bottom, both flush sides filled, the inner side dressed flush; far crossbars (flat bar) butt to the post faces, far face flush: fillet a=1.5 on the three open sides, flush side filled (not ground). Cage longs: as the rails (flush inside and out; the gel rolls slide on the inner face). Pan longs on the post tops: fillet a=1.5 on the open sides,\n"
         "closes the post; Ø5 vent in each post below the long; the pan longs are cut 1.5 short each end and capped with a 25x25x1.5 plate welded flush over the end. Rivet holes: with the pan longs welded and BEFORE their caps, clamp the pan A1 in place and drill the longs Ø5.1 through its 18 laser-cut holes\n"
         "(sheet 6); pan off, blow the swarf out, then cap.  Datums: push face (x), side A (y), under-frame underside (z); heights from z 0, not from the tray floor. ISO 2768-mK; posts cut as a matched set +0/-0.5; clear 1270 +2/-0 (re-check after welding); side rails straight\n"
         "within 2. Tube S235JRH, flat bar S275JR.  Coating: hang the frame from the pan longs at x ≈ 100 and 1220 (the marks hide under the pan).  Edges R1.", 228),
         fontsize=7, color="#333", va="top", linespacing=1.35))
pass
plt.savefig(f"frame_sheet_rev{P['rev']}.pdf"); plt.savefig(f"frame_sheet_rev{P['rev']}.png", dpi=110)
print("ok", round(tot, 1))
