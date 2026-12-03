"""Sheet 10 (Issue 01): developments of the laser parts, for reference; drawn from flats.py (the same geometry as the DXFs). Spanish at the source."""
import os, sys
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
os.environ.setdefault("ES_SHEET", "flats_sheet.py"); os.environ["ES_NATIVE"] = "1"
import shopclean, es_text  # noqa: F401
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyBboxPatch
import flats
from fitting import fit_tables

INK = "#111"; RED = "#c0392b"; BLUE = "#1f4e79"; GREY = "#777"
fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, "CARRO DE BANDERAS 4x4 — DESARROLLOS DE CHAPA (REFERENCIA)", fontsize=14, fontweight="bold", va="top")
fig.text(0.02, 0.953, f"Desarrollos calculados con radio interior = espesor y K = {flats.K:g} (pliegue de 90°: deducción 1.74 x e; dobladillo cerrado: largo - 0.5 x e). El taller los ajusta a su propio utillaje;\n"
         "mandan las medidas de la pieza plegada (hojas 2, 5, 6, 7 y 9). Un DXF por pieza (archivo CB4-015): mm, escala 1:1, capas CORTE, PLIEGUE_ARRIBA, PLIEGUE_ABAJO y DOBLADILLO_180, sin cotas ni textos.",
         fontsize=8.3, va="top", color="#333", linespacing=1.4)
BY = {p["ref"]: p for p in flats.PARTS}


def dimh(ax, x0, x1, y, txt, fs=6.5):
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=RED, lw=0.6, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y, txt, ha="center", va="bottom", fontsize=fs, color=RED, bbox=dict(fc="white", ec="none", pad=0.4))


def dimv(ax, y0, y1, x, txt, fs=6.5):
    ax.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", color=RED, lw=0.6, shrinkA=0, shrinkB=0))
    ax.text(x, (y0 + y1) / 2, txt, ha="center", va="center", rotation=90, fontsize=fs, color=RED, bbox=dict(fc="white", ec="none", pad=0.4))


MATS = {"DC01": "DC01", "AW5754-H22": "EN AW-5754 H22", "AW5754-perforada-Rv5-8": "EN AW-5754 perforada Rv5-8", "S275JR": "S275JR"}


def panel(rect, ref, pad=0.09, dims=True, rot=False, extra="", note=None, title=None):
    p = BY[ref]
    ax = fig.add_axes(rect); ax.set_aspect("equal"); ax.axis("off")
    x0, y0, x1, y1 = flats.bbox(p)
    w, h = x1 - x0, y1 - y0
    m = max(w, h) * pad
    ax.add_patch(Polygon(p["outline"], closed=True, fc="#eeeeee", ec=INK, lw=0.9, zorder=2))
    for x, y, d in p["holes"]:
        ax.add_patch(Circle((x, y), d / 2, fc="white", ec=INK, lw=0.5, zorder=3))
    for x, y, d, ext in p["slots"]:
        ax.add_patch(FancyBboxPatch((x - ext / 2 - d / 2, y - d / 2), ext + d, d, boxstyle=f"round,pad=0,rounding_size={d / 2}", fc="white", ec=INK, lw=0.5, zorder=3))
    for a, b, kind in p["bends"]:
        col = BLUE if kind.startswith("ABAJO") else ("#2e7d32" if kind.startswith("DOBLADILLO") else RED)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=col, lw=0.8, ls=(0, (6, 3)), zorder=4)
    if dims:
        dimh(ax, x0, x1, y0 - m * 0.45, f"{w:.1f}")
        dimv(ax, y0, y1, x1 + m * 0.45, f"{h:.1f}")
    if note:
        ax.text(x0, y0 - m * 0.8, note, fontsize=6.3, color="#333", va="top")
    ax.set_xlim(x0 - m, x1 + m * 1.1); ax.set_ylim(y0 - m * (1.5 if note else 1.1), y1 + m * 0.55)
    ax.set_title(title or f"{p['title']} — {MATS[p['mat']]} {p['t']:g} mm — {p['qty']} ud.{extra}", fontsize=8.6, loc="left", fontweight="bold", pad=2)
    return ax, p


ax, p = panel([0.02, 0.56, 0.47, 0.325], "S1", note="pliegues ARRIBA 90° (rojo, a trazos); 8 taladros Ø8 para las soldaduras de tapón a B2 (x 14 / 1306); sin desagües")
ax, p = panel([0.51, 0.56, 0.47, 0.325], "A1", note="4 alas ARRIBA 90°; escotes de alivio de 5 x 5 en las esquinas, sin soldar (selladas con polímero MS después de pintar);\n18 taladros de remache en el DXF (Ø5,1; Ø6 en los 4 extremos de cada lado)")
ax, p = panel([0.02, 0.245, 0.36, 0.31], "S2", note="alas de los extremos ARRIBA 90° (con lengüetas); pestañas ARRIBA 90° y dobladillo 180° hacia dentro (verde, capa DOBLADILLO_180);\n12 taladros: Ø6,6 (pomos) en las lengüetas, Ø4 (para colgarla) y Ø8 (pulpo) en las paredes extremas; sin desagües;\nescotes de alivio de las esquinas 4,5 dentro del fondo, con fondo redondo")
ax, p = panel([0.40, 0.355, 0.36, 0.205], "A2", note="sin pliegues; de chapa perforada estándar; borde de la boca (x 0) en el margen liso\no entre dos filas de taladros, nunca por ellos")
ax, p = panel([0.80, 0.255, 0.08, 0.30], "S3", pad=0.12)
ax.set_title("S3 Chapa tope (Z)\nDC01 1.5 mm — 1 ud.", fontsize=8.0, loc="left", fontweight="bold", pad=2)
ax.text(0, -30, "sentido de plegado:\npie ARRIBA (rojo),\nretorno ABAJO (azul);\nmontada: pie abajo,\nretorno arriba", fontsize=6.0, color=INK, va="top")
ax, p = panel([0.40, 0.255, 0.22, 0.075], "B4", pad=0.11, title="B4 Pletina portarruedas (láser recomendado) — S275JR 6 — 2 ud.")
ax, p = panel([0.64, 0.255, 0.14, 0.05], "B6", pad=0.08, title="B6 Fleje (opción láser)\nS275JR 3 — 1 ud.")
ax, p = panel([0.895, 0.455, 0.09, 0.065], "K1", pad=0.45)
ax.set_title("K1 Tapón 25 x 25\nDC01 1.5 — 8 ud.", fontsize=7.5, loc="left", fontweight="bold", pad=2)
ax, p = panel([0.895, 0.355, 0.09, 0.065], "K2", pad=0.6)
ax.set_title("K2 Tapón 16 x 16\nDC01 1.5 — 5 ud.", fontsize=7.5, loc="left", fontweight="bold", pad=2)
ax, p = panel([0.895, 0.232, 0.09, 0.093], "H3", pad=0.3, note="sin plegar; va invertido;\nrosca M2,5 en el techo")     # 8 Nov: retaining-bar keeper, a J profile (no bends)
ax.set_title("H3 Soporte en J\nS275JR 15 — 1 ud.", fontsize=7.5, loc="left", fontweight="bold", pad=2)

# file table
ax = fig.add_axes([0.02, 0.03, 0.96, 0.19]); ax.axis("off")
ax.set_title("ARCHIVOS DXF (CB4-015, carro_4x4_dxf_rev01.zip) — mandan las medidas de la pieza plegada", fontsize=9, loc="left", fontweight="bold", pad=2)
rows = []
for q in flats.PARTS:
    x0, y0, x1, y1 = flats.bbox(q)
    nb = len(q["bends"]); nh = len(q["holes"]) + len(q["slots"])
    rows.append([q["ref"], q["title"].split(" ", 1)[1], f"{MATS[q['mat']]} {q['t']:g}", str(q["qty"]), f"{x1 - x0:.1f} x {y1 - y0:.1f}",
                 str(nb) if nb else "-", str(nh) if nh else "-", q["formed"], flats.fname(q)])
t = ax.table(cellText=rows, colLabels=["Ref.", "Pieza", "Material y espesor", "Cant.", "Desarrollo", "Pliegues", "Taladros", "Pieza plegada", "Archivo DXF"], loc="upper left",
             colWidths=[0.03, 0.12, 0.10, 0.035, 0.07, 0.045, 0.045, 0.33, 0.225], cellLoc="left")
t.auto_set_font_size(False); t.set_fontsize(5.8); t.scale(1, 0.92)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
fit_tables(fig)
out = "/home/claude/cart/production_rev01/sheets/flats_sheet_rev01"
plt.savefig(out + ".pdf"); plt.savefig(out + ".png", dpi=110)
print("ok")
