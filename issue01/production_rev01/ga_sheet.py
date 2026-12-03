"""Sheet 1: general arrangement, rev 01 (production issue). Heights above ground on the 260 mm pneumatic casters.
Reads the model; weights and bought-part figures come from bom.py so all package documents agree."""
import sys
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
import os; os.environ.setdefault("ES_SHEET", "ga_sheet.py")
import shopclean, es_text  # noqa: F401  (shop hygiene + Spanish, Issue 01)
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import matplotlib.image as mpimg
import cart_model as cm
import bom
from fitting import fit_tables

cm.configure("cart", show_load=True)
parts = cm.build(); P = cm.P
NFLG = int((P['bays'][0] - P['flag_clear']) // P['flag_t'])   # flags per bay, counted as the model's fit check counts them
L, W, G, A = P["L"], P["W"], P["ground"], P["tube"]
bb = {p["name"]: p["wp"].val().BoundingBox() for p in parts}
grp = {p["name"]: p["group"] for p in parts}
INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; LOAD = "#7fb2e0"
FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."
FILL = {"base": "#3a3a3a", "frame": "#222", "divider": "#555", "handle": "#222", "plate": "#8c8c8c", "alu": "#b7c3cc"}
S = bom.summary()


def R(ax, x, y, w, h, fc="#555", ec=INK, lw=0.4, z=3, **kw):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z, **kw))


def dim(ax, p1, p2, off, text, vertical=False, fs=6.8, col=RED):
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


def lab(ax, text, xy, txy, col=BLUE, fs=6.5, ha="left"):
    ax.annotate(text, xy, txy, fontsize=fs, color=col, ha=ha, va="center", zorder=10,
                arrowprops=dict(arrowstyle="-", color=col, lw=0.5), bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def frame(ax, xl, yl, title):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#c4c4c4"); s.set_linewidth(0.6)
    ax.set_title(title, fontsize=9.5, loc="left", fontweight="bold", pad=4)


def draw(ax, i, j, load=True, skip=(), only=None, alpha_sheet=0.55):
    """project every part's bounding box on axes (i, j) of (x, y, z); z shifted to AGL. Load drawn as one envelope per group."""
    lo = lambda b: (b.xmin, b.ymin, b.zmin + G)
    hi = lambda b: (b.xmax, b.ymax, b.zmax + G)
    env = {}
    for n, b in bb.items():
        g = grp[n]
        if g in skip or n in skip or (only is not None and n not in only and g not in only):
            continue
        a0, a1 = lo(b), hi(b)
        if g == "caster":
            continue
        if g in ("ghost", "crate"):
            k = n.split(" #")[0].split(" (fit")[0]
            k = "Gel roll" if k.startswith("Gel roll") else k
            if n.startswith("4x4 flag"):                  # 11 Nov: envelope of the frames only; the mid-side pins are their own thin band
                xf = b.xmax - 1219
                zc = (b.zmin + b.zmax) / 2 + G
                p0, p1 = [b.xmin, b.ymin, zc - 4.75], [xf, b.ymax, zc + 4.75]
                e = env.setdefault(k + " pins", [list(p0), list(p1)])
                e[0] = [min(u, v) for u, v in zip(e[0], p0)]; e[1] = [max(u, v) for u, v in zip(e[1], p1)]
                a0 = (xf, a0[1], a0[2])
            e = env.setdefault(k, [list(a0), list(a1)])
            e[0] = [min(u, v) for u, v in zip(e[0], a0)]; e[1] = [max(u, v) for u, v in zip(e[1], a1)]
            continue
        z = 4 if g in ("plate", "alu") else 5
        R(ax, a0[i], a0[j], a1[i] - a0[i], a1[j] - a0[j], fc=FILL.get(g, "#444"), ec=INK, lw=0.3, z=z,
          alpha=alpha_sheet if g in ("plate", "alu") else 1)
    if load:
        for k, (a0, a1) in env.items():
            R(ax, a0[i], a0[j], a1[i] - a0[i], a1[j] - a0[j], fc=LOAD, ec="#4a86c5", lw=0.5, z=2, alpha=0.22)


cxs = (P["caster_x_push"], P["caster_x_push"] + P["wheelbase"])
cy0 = (W - P["track"]) / 2
WR = P["wheel_d"] / 2
ZAGL = lambda z: z + G
pan = bb["Top gel pan"]; tray = bb["Tray (floor + rim)"]; box = bb["Under-floor box"]; hA = bb["D-handle A"]
rails = sorted({round(bb[n].zmin, 1) for n in bb if n.startswith("Side rail")})
gel_top = bb["Gel shelf base plate"].zmax; top_lo = bb["Top long A"].zmin; top_hi = bb["Top long A"].zmax
crate_top = max(bb[n].zmax for n in bb if n.startswith("Milk crate"))
H_PAN = ZAGL(pan.zmax)
BREAK = np.degrees(2 * np.arctan((ZAGL(box.zmin)) / (P["wheelbase"] / 2)))
RAMP = np.degrees(np.arcsin(690 / 3000))
OVER_L = L - hA.xmin
SWIVEL_R = 200                                     # bought 260 pneumatic swivel: swivel radius 200 (datasheet); was 193
FAR_WHEEL = max(b.xmax for n, b in bb.items() if "Caster" in n and "far" in n)
TRAIL = (SWIVEL_R ** 2 - (P["wheel_w"] / 2) ** 2) ** 0.5     # swivel trailed straight back: kingpin to the back of the tyre (offset + wheel radius), from the datasheet swivel radius
X_BACK = min(hA.xmin, P["caster_x_push"] - TRAIL)
OVER_ALL = max(FAR_WHEEL, L) - X_BACK   # handles (or a swivel trailed back) to the far wheels
OVER_W = W + 2 * 3

fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, f"4x4 FLAG CART — GENERAL ARRANGEMENT — REV {P['rev']}  (sheet 1 of {bom.N_SHEETS})", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953,
         f"Welded steel flag cart, {L} x {W} frame, on 260 mm pneumatic casters (2 swivel with brake at the push end, 2 rigid at the far end). Flags slide in at the push end, behind a swing-down retaining bar (sheet 7); a removable crate box hangs under the floor between the wheels;\n"
         f"a gel shelf sits under the top pan. All mm. HEIGHTS ON THIS SHEET ARE ABOVE GROUND (AGL). The part sheets use model z, with z 0 = underside of the under-frame = {G} AGL. Load shown pale blue (fit check only, not supplied).",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
fig.text(0.98, 0.008, FOOT, ha="right", fontsize=6.5, color="#666")

# ================= SIDE ELEVATION (from side A)
ax = fig.add_axes([0.015, 0.33, 0.45, 0.555])
ax.plot([-250, 1550], [0, 0], color="#777", lw=1, zorder=1)
draw(ax, 0, 2, skip=("D-handle A", "D-handle B"))


def _handle_loop(ax):   # review 02 (crew): the loop handle drawn as the bent tube it is (sheet 7), not as its bounding block
    from matplotlib.patches import Polygon as _Poly
    hz0, hz1 = P["handle_z"]; hr, hd = P["handle_r"], P["handle_d"]; leg = P["handle_out"] - hr
    th = np.linspace(0, np.pi / 2, 30); cx_, cz0, cz1 = -leg, hz0 + hr, hz1 - hr
    xs = [0, cx_] + list(cx_ - hr * np.sin(th)) + list(cx_ - hr * np.cos(th)) + [cx_, 0]
    zs = [hz0, hz0] + list(cz0 - hr * np.cos(th)) + list(cz1 + hr * np.sin(th)) + [hz1, hz1]
    pts = np.array([q for k, q in enumerate(zip(xs, zs)) if k == 0 or q != (xs[k - 1], zs[k - 1])], float)
    tang = np.gradient(pts, axis=0); tang /= np.linalg.norm(tang, axis=1)[:, None]
    nrm = np.c_[-tang[:, 1], tang[:, 0]] * hd / 2
    outline = np.vstack([pts + nrm, (pts - nrm)[::-1]]); outline[:, 1] += G
    ax.add_patch(_Poly(outline, closed=True, fc=FILL.get("handle", "#444"), ec=INK, lw=0.3, zorder=5))


_handle_loop(ax)
for xc in cxs:
    ax.add_patch(Circle((xc, WR), WR, fc="#6b6b6b", ec=INK, lw=0.5, zorder=6))
    ax.add_patch(Circle((xc, WR), 40, fc="#bbb", ec=INK, lw=0.4, zorder=7))
    R(ax, xc - P['caster_plate'][0] / 2, G - 8, P['caster_plate'][0], 8, fc="#999", z=6)
    R(ax, xc - 18, WR, 36, G - 8 - WR, fc="#888", z=5)
frame(ax, (-260, 1830), (-60, 2060), "SIDE ELEVATION (side A; push end on the left)")
dim(ax, (hA.xmin, 1900), (L, 1900), 0, f"{OVER_L:.0f} over the handles")
dim(ax, (X_BACK, 1985), (FAR_WHEEL, 1985), 0, (f"{OVER_ALL:.0f} overall, a swivel trailed back to the far wheels (they stand {FAR_WHEEL - L:.0f} past the far face)" if FAR_WHEEL - L > 0.5 else f"{OVER_ALL:.0f} overall (far wheels flush with the far face)"), fs=6.3)
dim(ax, (0, 1830), (L, 1830), 0, f"{L} frame")
dim(ax, (cxs[0], -30), (cxs[1], -30), 0, f"{P['wheelbase']} wheelbase (kingpins)", fs=6.3)
heights = [(ZAGL(box.zmin), "crate-box underside"), (G, "under-frame underside"), (ZAGL(tray.zmin + P['tray_t']), "floor"),
           (ZAGL(tray.zmax), "tray rim top"), (G + rails[0], "lower rails (bottom)"), (G + rails[1], "upper rails (bottom)"),
           (ZAGL(gel_top), "gel bed top"), (ZAGL(top_lo), "top frame (bottom)"), (H_PAN, "pan lip top")]
xh = 1360
prev = -1e9
for k, (h, t) in enumerate(heights):
    ht = max(h, prev + 30); prev = ht
    ax.plot([L + 5, xh + 20], [h, ht], color=RED, lw=0.35, ls=(0, (3, 2)), zorder=8)
    ax.text(xh + 25, ht, f"{h:g}  {t}", fontsize=6.2, color=RED, va="center", zorder=9,
            bbox=dict(fc="white", ec="none", pad=0.2, alpha=0.85))
ax.plot([L + 5, xh + 20], [ZAGL(crate_top)] * 2, color="#4a86c5", lw=0.35, ls=(0, (3, 2)))
ax.text(xh + 25, ZAGL(crate_top), f"{ZAGL(crate_top):g}  with 3 crates on the pan", fontsize=6.2, color="#2c6aa8", va="center")
dim(ax, (-190, ZAGL(hA.zmin)), (-190, ZAGL(hA.zmax)), 0, f"handles {ZAGL(hA.zmin):g}-{ZAGL(hA.zmax):g}", vertical=True, fs=6)
lab(ax, "crate box (2 half crates, load from either side)", ((box.xmin + box.xmax) / 2, ZAGL(box.zmin) + 40), (760, 40), fs=6.2, ha="center")
lab(ax, "gel shelf (rolls lengthwise, in from the push end)", (700, ZAGL(gel_top) + 20), (650, ZAGL(gel_top) - 120), fs=6.2, ha="center")
lab(ax, f"{2 * NFLG} flags + 2 boards (pale blue)", (650, 900), (650, 760), fs=6.2, ha="center")

# ================= PUSH-END ELEVATION
ax = fig.add_axes([0.465, 0.33, 0.15, 0.555])
ax.plot([-200, 750], [0, 0], color="#777", lw=1, zorder=1)
draw(ax, 1, 2, skip=("Under-floor box weld nuts (5)",))
for yc in (cy0, W - cy0):
    R(ax, yc - P["wheel_w"] / 2, 0, P["wheel_w"], P["wheel_d"], fc="#6b6b6b", z=6)
    R(ax, yc - P['caster_plate'][1] / 2, G - 8, P['caster_plate'][1], 8, fc="#999", z=6)
frame(ax, (-150, 740), (-60, 2060), f"PUSH-END ELEVATION (side A on the right)\nslots {P['bays'][1]:g} +1/-0, bays = rest")
dim(ax, (0, 1880), (W, 1880), 0, f"{W} frame")
dim(ax, (-3, 1950), (W + 3, 1950), 0, f"{OVER_W:g} at the caster plates", fs=6)
dim(ax, (cy0, -30), (W - cy0, -30), 0, f"{P['track']} track", fs=6.3)
bays = P["bays"]
dim(ax, (A, 560), (A + bays[0], 560), 0, f"{bays[0]:g}", fs=5.8)
dim(ax, (W - A - bays[3], 560), (W - A, 560), 0, f"{bays[3]:g}", fs=5.8)

from mirror import mirror_x; mirror_x(ax)   # review 02: side A on the right, as seen from the push end
# ================= PLAN (pan removed)
ax = fig.add_axes([0.62, 0.60, 0.37, 0.285])
R(ax, tray.xmin, tray.ymin, tray.xmax - tray.xmin, tray.ymax - tray.ymin, fc="#d9d9d9", ec=INK, lw=0.4, z=2)
for n in ("Under-frame long A", "Under-frame long B", "Under-frame end push", "Under-frame end far", "Caster bar push end", "Caster bar far end",
          "Under-frame cross bar 1", "Under-frame cross bar 2", "Under-frame cross bar 3", "Under-floor box"):
    b = bb[n]
    ax.add_patch(Rectangle((b.xmin, b.ymin), b.xmax - b.xmin, b.ymax - b.ymin, fill=False, ec="#888", lw=0.4, ls=(0, (3, 2)), zorder=3))
above = [n for n in bb if n.startswith(("Upright", "Side rail", "End crossbar", "Divider", "D-handle"))]
draw(ax, 0, 1, load=False, only=above)
ax.add_patch(Rectangle((pan.xmin, pan.ymin), pan.xmax - pan.xmin, pan.ymax - pan.ymin, fill=False, ec="#5b7486", lw=0.8, ls=(0, (6, 3)), zorder=8))
for xc in cxs:
    for yc in (cy0, W - cy0):
        ax.add_patch(Rectangle((xc - P['caster_plate'][0] / 2, yc - P['caster_plate'][1] / 2), P['caster_plate'][0], P['caster_plate'][1], fill=False, ec="#c0392b", lw=0.5, ls=(0, (1, 1.5)), zorder=8))
frame(ax, (-230, 1520), (-170, 720), "PLAN from above, pan removed")
ax.text(-200, -150, "pan outline dashed blue; under-frame, caster bars and crate box dashed grey (below the tray); caster plates dotted red", fontsize=6, color="#555")
dim(ax, (0, 600), (L, 600), 0, f"{L}")
dim(ax, (1400, 0), (1400, W), 0, f"{W}", vertical=True)
dim(ax, (cxs[0], -100), (cxs[1], -100), 0, f"{P['wheelbase']} kingpins", fs=6)
dim(ax, (-150, cy0), (-150, W - cy0), 0, f"{P['track']}", vertical=True, fs=6)
for yy, tt in ((A + bays[0] / 2, f"bay A: {NFLG} flags"), (W / 2, "two board slots"), (W - A - bays[3] / 2, f"bay B: {NFLG} flags")):
    ax.text(470, yy, tt, fontsize=6.3, color=BLUE, ha="center", va="center", zorder=12, bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.9))

# ================= RENDER
ax = fig.add_axes([0.62, 0.33, 0.17, 0.25]); ax.axis("off")
ax.imshow(mpimg.imread("/home/claude/cart/production_rev01/render_load.png")[40:1180, 260:1100])
ax.set_title("Loaded (model fit check, 0 clashes)", fontsize=8, loc="left", fontweight="bold", pad=2)

# ================= HEIGHTS / FIT box
ax = fig.add_axes([0.80, 0.33, 0.19, 0.25]); ax.axis("off")
ax.set_title("WHAT IT CARRIES / WHERE IT GOES", fontsize=8.5, loc="left", fontweight="bold", pad=2)
txt = (f"• {2 * NFLG} flags 4x4 (1219 sq), {NFLG} per outer bay\n"
       f"• 2 reflector / mirror boards in the two {P['bays'][1]:g} slots,\n   up to {P['bays'][1] - 2 * P.get('mirror_lining', 0) - 4:g} thick\n"
       f"• gel shelf: 12-13 slim rolls Ø34-38, or 8 Ø58,\n   or 7 Ø60-64 (48 in), or 5 in 89 boxes ≤ 1290 long\n"
       f"• top pan: 3 milk crates crosswise\n"
       f"• crate box: 2 half crates (483 x 330 x 165)\n"
       f"• design payload {S['payload_rated']} kg on a smooth floor (set by the\n   casters, {S['caster_rating']} kg each; cart {S['rolling_kg']:.0f} kg empty)\n\n"
       f"ENVELOPE\n"
       f"• overall {OVER_ALL:.0f} L x {OVER_W:g} W x {H_PAN:g} H (pan lip)\n"
       f"• break-over about 20° (crate box {ZAGL(box.zmin):g} off the ground)\n\n"
       f"CASTERS (16 x M8 bolts)\n"
       f"• 260 pneumatic C1/C2, {P['ground']} tall: floor {ZAGL(tray.zmin + P['tray_t']):g},\n   pan lip {H_PAN:g}, {S['rolling_kg']:.0f} kg empty")
ax.text(0, 0.98, txt, fontsize=6.2, va="top", linespacing=1.27, transform=ax.transAxes)

# ================= SHEET INDEX + WEIGHT ROLL-UP
ax = fig.add_axes([0.015, 0.11, 0.47, 0.19]); ax.axis("off")
ax.set_title("SHEET INDEX AND WEIGHT (read from the model)", fontsize=9, loc="left", fontweight="bold", pad=2)
rows = [[str(r["sheet"]), bom.DRAWINGS[r["sheet"]], r["title"], r["content"], f"{r['kg']:.2f}" if r["kg"] else "-"] for r in S["sheets"]] + [["9", bom.DRAWINGS[9], "Details", "crate box views, hole schedule, bend list, vent schedule", "-"],
        ["10", bom.DRAWINGS[10], "Flat patterns", "sheet-metal flats for reference; DXF files to cut from (one per part)", "-"]]
rows += [["", "", "Bought parts", f"casters (4) {S['casters_kg']:.2f}, fasteners and rivets {S['fasteners_kg']:.2f}", f"{S['casters_kg'] + S['fasteners_kg']:.2f}"],
         ["", "", "Powder coat", f"about {S['powder_m2'] + S['alu_m2']:.1f} m² (steel {S['powder_m2']:.1f} + aluminium {S['alu_m2']:.1f}) at 80 µm nominal", f"{S['powder_kg']:.2f}"],
         ["", "", "ROLLING WEIGHT", f"steel {S['steel_kg']:.2f} + aluminium {S['alu_kg']:.2f} + bought {S['casters_kg'] + S['fasteners_kg']:.2f} + powder {S['powder_kg']:.2f}", f"{S['rolling_kg']:.1f}"]]
R_TOTAL = len(rows)
rows += [["", "CB4-011 to 015", "Other documents of the set", "CB4-011 fabrication notes · CB4-012 inspection record · CB4-013 cut list (.xlsx) · CB4-014 STEP model · CB4-015 DXF flats (zip)", "-"]]   # review 02: the rest of the set, in the register
t = ax.table(cellText=rows, colLabels=["Sheet", "Drawing no.", "Part", "Contents", "kg (steel + aluminium)"], loc="upper left", colWidths=[0.045, 0.085, 0.25, 0.55, 0.07], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.3); t.scale(1, 0.98)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0 or (r == R_TOTAL and c >= 0):
        cell.set_text_props(fontweight="bold")
    if r == 0:
        cell.set_facecolor("#efefef")

# ================= GENERAL NOTES
ax = fig.add_axes([0.5, 0.05, 0.49, 0.262]); ax.axis("off")
ax.set_title("GENERAL NOTES (detail in the fabrication notes, CB4-011)", fontsize=9, loc="left", fontweight="bold", pad=2)
notes_src = [
    '1. Dimensions govern; do not scale; print at A3, 100 %. Views are identified by their titles, not by their position on the sheet. The STEP (same rev) is for checking and CAM; its sheet parts have sharp corners. B1, B5, F3 and D1 are modelled cut short, with their caps K1/K2 on; the B3 holes, A1 rivet holes and vents are not modelled and the perforated A2 is modelled solid: cut and drill per sheets 8-9. mm. Flat patterns: one DXF per laser part (sheet 10), developed with K = 0.44 and inside radius = thickness; the shop adjusts them to its own bend deduction.',
    '2. Material: square tube S235JRH (EN 10219-1/-2); round tube Ø25x2 E235 (EN 10305-3); flat bar S275JR (EN 10025-2); sheet DC01 (EN 10130) 1.5 and 2.0; pan aluminium EN AW-5754 H22, 2.0; gel shelf base perforated aluminium EN AW-5754, 1.5 (Rv5-8). No substitution of section or thickness without written approval. Material certificates EN 10204 type 2.2.',
    '3. Welding MIG/MAG, wire ISO 14341-A G3Si1 Ø0.8, Ar/CO2. Fillet a=1.5 throughout (every joint has a 1.5 tube wall or sheet of 2 or less); every accessible side; stitch and plug welds on sheet seams as drawn. Grind flush ONLY: faces that flags, boards or gel rolls slide on (inside the bays and slots, cage longs, plug welds), the push end (not the H1/H3/H4 fillets or the three inner fillets of each D1 foot), the caster seats, the seats under the tray and under the gel-shelf tie, and under the gel base plate; the fillets of the mid bars on the upper back bar and the end fillets of the back bars are NOT ground (they are the whole throat); elsewhere welds stay as welded: full, clean, no spatter or sharp edges. Build order: CB4-011 §5 (the tray goes on before the posts; the crate box bolts on after paint). Weld quality ISO 5817 level C (level D on joints hidden after assembly).',
    '4. Tolerances: ISO 2768-mK and ISO 13920-BF unless stated. Critical: board slots {SLOTG:g} +1/-0, the bar group centred ±1 (the bays, {BAYG:g} nominal, take the remainder); under-frame 1320 +2/-0 so that the clear length between posts is 1270 +2/-0; diagonals within 3 at every level; caster-bar undersides coplanar within 1 (a rocking cart is a reject). ISO 8015. Laser-cut parts ISO 9013-341.',
    '5. Every closed tube vented Ø5 before coating (sheet 9); open tube ends capped with 1.5 plates (K1/K2, sheet 8). Deburr all cut edges; edges eased (radius 1); the free corners of the tray wings and of the top pan lips R5 and the caps R3 (all in the DXFs); caster bars B4 square; bar H2: pivot end R12.5, free end R3; stop H4 R3; keeper H3 per its DXF.',
    '6. Finish: steel shot-blasted Sa 2½ (fine grit on the sheet parts); no aqueous phosphate (the laps and hems would hold it). Exterior polyester powder, black hammer (martelé), else RAL 9005 exterior fine texture; 80 µm nominal. Mask M8/M6/M2.5 threads, the N8 thread, the Ø10.2 in post A, the Ø10.3 in H2 and the caster seats (zinc-rich primer on the seats before fitting). Aluminium pan and shelf base coated separately (chromate-free conversion + same powder) and riveted on after coating, the shelf base first; sealant bead between the pan and the steel. Hang the frame from the pan longs at x ≈ 100 / 1220, the pan from its Ø6 holes at x 60 / 1260, the crate box from its Ø4 holes. Corrosivity C3 (ISO 12944-2). Film thickness recorded by the coater, min / max (ISO 19840, on flat outer faces: none under 64 µm, at most 20 % under 80, none over 160). OPTION, quoted separately: zinc-rich epoxy powder primer 60-80 µm under the same topcoat, steel only; then total film none under 120 µm, none over 250.',
    '7. Casters, bolts, rivets: per sheet 8, bought by the shop (quote also without casters: the client may supply them). Have the casters before drilling the caster bars.',
    '8. Build only what is drawn: no gussets, extra rails, brackets or accessory mounts that are not drawn. Questions on the drawings go to the client in writing.',
    '9. Inspection: the shop fills in and signs the inspection record (CB4-012) at its hold points: fit-up before welding, before coating, before delivery.',
]
notes_src = [n_.replace('{SLOTG:g}', f"{P['bays'][1]:g}").replace('{BAYG:g}', f"{P['bays'][0]:g}") for n_ in notes_src]
import textwrap as _twg
notes = "\n".join("\n".join(_twg.wrap(n_, 182, subsequent_indent="    ", break_on_hyphens=False)) for n_ in notes_src)   # wrapped here: a long source line widens the Spanish block and clips it
ax.text(0, 0.995, notes, fontsize=5.7, va="top", linespacing=1.15, transform=ax.transAxes)   # Edo 5 Nov: the notes grew (grinding rule, primer option)

# ================= REVISION BLOCK (stacked under the sheet index)
fit_tables(fig)
_ib = t.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
ax = fig.add_axes([0.015, _ib.y0 - 0.075, 0.47, 0.06]); ax.axis("off")
rv = [[bom.ISSUE, bom.ISSUE_DATE, "First issue, for quotation", "Edoardo de Armas"]]
t = ax.table(cellText=rv, colLabels=["Rev", "Date", "Description", "Drawn / approved"], loc="upper left", colWidths=[0.06, 0.12, 0.6, 0.22], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(6.8); t.scale(1, 1.25)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")

fit_tables(fig)
out = "/home/claude/cart/production_rev01/sheets/ga_sheet_rev01"
plt.savefig(out + ".pdf"); plt.savefig(out + ".png", dpi=110)
print("ok", OVER_L, OVER_W, H_PAN, round(BREAK, 1), round(RAMP, 1))
