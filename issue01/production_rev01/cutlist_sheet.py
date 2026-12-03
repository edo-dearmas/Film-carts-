"""Sheet 8: cut list, sheet-metal parts, bought parts, stock (no prices). Same data as the workbook (bom.py)."""
import sys
sys.path.insert(0, "/home/claude/cart/production_rev01")
import os; os.environ.setdefault("ES_SHEET", "cutlist_sheet.py"); os.environ["ES_NATIVE"] = "1"   # written in Spanish here
import shopclean, es_text  # noqa: F401  (shop hygiene + Spanish, Issue 01)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import bom
from make_xlsx import ES_CUT, ES_SHEET, ES_BOUGHT
from fitting import fit_tables

FOOT = "Planos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."
S = bom.summary()
fig = plt.figure(figsize=(16.54, 11.69))
fig.text(0.02, 0.978, "CARRO DE BANDERAS 4x4 — LISTA DE CORTE Y COMPRAS", fontsize=14, fontweight="bold", va="top")
_l1 = fig.text(0.02, 0.953, "Mismos datos que el libro carro_4x4_lista_corte_rev01.xlsx. Longitudes en mm, del modelo 3D; corte recto salvo indicación. Pesos del modelo (descontados escotes y taladros).", fontsize=8.3, va="top", color="#333")
fig.text(0.02, 0.953 - 8.3 * 1.4 / 72 / fig.get_figheight(), "Comprar las ruedas primero y taladrar las pletinas portarruedas según ellas.", fontsize=8.3, va="top", color="#333")   # cold check 12: one line per Text (a two-line Text ignores the font-feature fix for file names)



def table(ax, title, cols, rows, widths, fs=6.4, scale=1.22, bold_last=False):
    ax.axis("off")
    ax.set_title(title, fontsize=9, loc="left", fontweight="bold", pad=2)
    t = ax.table(cellText=rows, colLabels=cols, loc="upper left", colWidths=widths, cellLoc="left")
    t.auto_set_font_size(False); t.set_fontsize(fs); t.scale(1, scale)
    for (r, c), cell in t.get_celld().items():
        cell.PAD = 0.025                     # cold check 4: the default 10 % side padding wasted a fifth of every wide notes column
        cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
        if r == 0:
            cell.set_text_props(fontweight="bold"); cell.set_facecolor("#efefef")
        if bold_last and r == len(rows):
            cell.set_text_props(fontweight="bold"); cell.set_facecolor("#f5f5f5")


cut = bom.cutlist()
rows = []
for r in cut:
    ln = 600 if r["ref"] == "H1" else r["length"]
    rows.append([r["ref"], str(r["sheet"]), r["es"], bom.es_sec(r["section"]), r["grade"].replace(" EN", " / EN"), f"{ln:g}", str(r["qty"]),
                 f"{r['model_kg']:.2f}", ES_CUT[r["ref"]]])
rows.append(["", "", "TOTAL barra y tubo", "", "", "", str(sum(r["qty"] for r in cut)), f"{sum(r['model_kg'] for r in cut):.2f}", ""])
def below(ax, gap=0.026):
    """fit the tables drawn so far and return the figure y just under this axes' table, less a gap for the next title."""
    fit_tables(fig); r = fig.canvas.get_renderer()
    return min(t.get_window_extent(r).transformed(fig.transFigure.inverted()).y0 for t in ax.tables) - gap


ax = fig.add_axes([0.02, 0.565, 0.96, 0.33])
table(ax, "LISTA DE CORTE — barra y tubo", ["Ref.", "Hoja", "Pieza", "Perfil", "Material", "Long. corte", "Cant.", "kg", "Notas"], rows,
      [0.025, 0.03, 0.13, 0.07, 0.1, 0.05, 0.025, 0.035, 0.53], bold_last=True, scale=0.84, fs=6.2)
y = below(ax)

srows = [[r["ref"], str(r["sheet"]), r["es"], bom.es_mat(r["material"]), str(r["qty"]), r["blank"].replace("(DXF)", "(desarrollo DXF)"), (f"{r['kg_total']:.2f}" if r["kg_total"] else "-"), ES_SHEET[r["ref"]]] for r in bom.sheets(caps=True)]
ax = fig.add_axes([0.02, y - 0.11, 0.96, 0.11])
table(ax, "PIEZAS DE CHAPA — corte láser y plegado (desarrollos en DXF, uno por pieza, y en la hoja 10; radio interior de plegado = espesor)",
      ["Ref.", "Hoja", "Pieza", "Material", "Cant.", "Formato", "kg", "Notas"], srows, [0.025, 0.03, 0.1, 0.12, 0.025, 0.08, 0.035, 0.585], scale=0.86, fs=6.2)
y = below(ax)

brows = [[r["ref"], r["es"], bom.ES_CODE.get(r["code"] or "", r["code"] or ""), str(r["qty"]), ES_BOUGHT[r["ref"]].replace("RIVET_NOTE", bom.RIVET_NOTE_ES)] for r in bom.bought()]
ax = fig.add_axes([0.02, y - 0.2, 0.71, 0.2])
table(ax, "PIEZAS COMPRADAS (elementos comerciales)", ["Ref.", "Artículo", "Norma / código de pedido", "Cant.", "Notas"], brows, [0.03, 0.30, 0.14, 0.03, 0.5], fs=5.8, scale=0.78)   # review 02: longer notes
y_top = y; y = below(ax)

st = [[bom.es_sec(s["section"]), str(s["pieces"]), f"{s['total_m']:.2f}", bom.es_buy(s["buy"]) + (" (si B4 no va en láser: 180x6 cortada a 175)" if s["section"] == "FB 175x6" else ""), (f"{s['kg']:.1f}" if s['kg'] >= 0.1 else f"{s['kg']:.2f}")] for s in bom.nest()]
ax = fig.add_axes([0.75, y_top - 0.2, 0.23, 0.2])
table(ax, "MATERIAL EN BARRA (barras de 6 m, corte 3, despunte 20)", ["Perfil", "Piezas", "m netos", "Comprar", "kg netos"], st, [0.27, 0.12, 0.13, 0.33, 0.15], fs=6.0, scale=1.08)
_sb = below(ax, 0.0)
_wt = fig.text(0.75, _sb - 0.006, f"Pesos: acero {S['steel_kg']:.2f} kg + aluminio {S['alu_kg']:.2f}\n+ ruedas {S['casters_kg']:.2f} + tornillería {S['fasteners_kg']:.2f} + pintura {S['powder_kg']:.2f}\n"
         f"≈ {S['rolling_kg']:.1f} kg en vacío, con ruedas.  Carga de cálculo {S['payload_rated']} kg.", fontsize=6.4, va="top", linespacing=1.4)
import textwrap as _tw
_foot = ("Ruedas: neumáticas de 260, las cuatro de la misma serie, 294 de alto, placa 175 x 140, taladros 140 x 105 Ø10 (tornillo M8); no mezclar ruedas de 260 de dos fabricantes (alturas distintas: el carro cojea). Medir el espesor de la placa antes de pedir los tornillos (nota N2).||"
         "Remaches R1 y R2: ver notas de la tabla y las hojas 6 y 9.")
fig.canvas.draw(); _wb = _wt.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
fig.text(0.75, _wb.y0 - 0.012, "\n".join("\n".join(_tw.wrap(p, 72)) for p in _foot.split("||")), fontsize=6.0, va="top", linespacing=1.3)
out = "/home/claude/cart/production_rev01/sheets/cutlist_sheet_rev01"
plt.savefig(out + ".pdf"); plt.savefig(out + ".png", dpi=110)
print("ok")
