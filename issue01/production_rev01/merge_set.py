"""Issue 01 drawing set: 10 A3 sheets, each placed inside a 5 mm frame above an ISO 7200-style title strip (Spanish)."""
import io, sys
sys.path.insert(0, "/home/claude/cart/production_rev01")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
_KEEP = []
import bom

D = "/home/claude/cart/production_rev01/sheets/"
ORDER = ["ga", "base", "frame", "divider", "gel", "pan", "handles", "cutlist", "details", "flats"]
WMM, HMM = 420.0, 297.0
MARGIN, STRIP = 5.0, 13.0
INK = "#111"; GREY = "#666"


def fx(mm):
    return mm / WMM


def fy(mm):
    return mm / HMM


def projection_symbol(fig, x, y, s):
    """first-angle (method E) symbol, ISO 5456-2: truncated cone, its wide end toward the end view on the right. x, y = lower-left in mm; s = height in mm."""
    ax = fig.add_axes([fx(x), fy(y), fx(2.6 * s), fy(s)]); ax.set_xlim(0, 2.6 * s); ax.set_ylim(0, s); ax.axis("off")
    h = s * 0.8; y0 = (s - h) / 2; l = h * 1.1
    ax.add_patch(Polygon([(0.05 * s, y0 + h * 0.25), (0.05 * s + l, y0), (0.05 * s + l, y0 + h), (0.05 * s, y0 + h * 0.75)], closed=True, fc="none", ec=INK, lw=0.6))
    ax.plot([0, 0.15 * s + l], [y0 + h / 2] * 2, color=INK, lw=0.3, ls=(0, (6, 2, 1, 2)))
    cx = 0.05 * s + l + 0.35 * s + h / 2
    ax.add_patch(Circle((cx, y0 + h / 2), h / 2, fc="none", ec=INK, lw=0.6))
    ax.add_patch(Circle((cx, y0 + h / 2), h / 4, fc="none", ec=INK, lw=0.6))
    ax.plot([cx - h / 2 - 0.1 * s, cx + h / 2 + 0.1 * s], [y0 + h / 2] * 2, color=INK, lw=0.3, ls=(0, (6, 2, 1, 2)))
    ax.plot([cx] * 2, [y0 - 0.05 * s, y0 + h + 0.05 * s], color=INK, lw=0.3, ls=(0, (6, 2, 1, 2)))


def overlay(n):
    fig = plt.figure(figsize=(WMM / 25.4, HMM / 25.4))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, WMM); ax.set_ylim(0, HMM); ax.axis("off")
    ax.add_patch(Rectangle((MARGIN, MARGIN), WMM - 2 * MARGIN, HMM - 2 * MARGIN, fc="none", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((MARGIN, MARGIN), WMM - 2 * MARGIN, STRIP, fc="white", ec=INK, lw=0.9))
    title = f"Carro de banderas 4x4 — {bom.SHEET_TITLES_ES[n]}"
    tipo = {1: "Plano de conjunto", 8: "Lista de piezas", 10: "Desarrollos (ref.)"}.get(n, "Plano de fabricación")
    fields = [  # label, value, width mm, value font size  (ISO 7200: owner, title, document type, number, rev, date, sheet, creator, approver)
        ("PROPIEDAD", "Edoardo de Armas © 2026 — uso exclusivo para\nel presupuesto y la fabricación de este encargo", 70, 5.2),
        ("TÍTULO", title, 84, 7.2 if len(title) <= 60 else 6.4),   # review 02: the sheet 9 title ran past its cell
        ("TIPO DE DOCUMENTO", tipo, 30, 6.6),
        ("PLANO Nº", bom.DRAWINGS[n], 24, 8.8),
        ("REV.", bom.ISSUE, 11, 8.8),
        ("FECHA", bom.ISSUE_DATE, 20, 7.2),
        ("HOJA", f"{n} / {bom.N_SHEETS}", 14, 8.2),
        ("ESCALA", "S/E", 12, 8.2),
        ("FORMATO", "A3", 13, 8.2),
        ("PROYECCIÓN", "", 23, 7),
        ("AUTOR", "E. de Armas", 23, 7.0),
        ("APROBADO", "E. de Armas", 23, 7.0),
        ("ESTADO", bom.STATUS_ES, 0, 7.8),
    ]
    x = MARGIN
    total = WMM - 2 * MARGIN
    fixed = sum(f[2] for f in fields)
    for i, (lab, val, wd, fs) in enumerate(fields):
        wd = wd or (total - fixed)
        if i:
            ax.plot([x, x], [MARGIN, MARGIN + STRIP], color=INK, lw=0.6)
        ax.text(x + 1.2, MARGIN + STRIP - 1.2, lab, fontsize=5.0, color=GREY, va="top", ha="left")
        ax.text(x + 1.2, MARGIN + 4.6 if "\n" not in val else MARGIN + 5.2, val, fontsize=fs, color=INK, va="center", ha="left",
                fontweight="bold" if lab in ("PLANO Nº", "REV.", "ESTADO", "TÍTULO", "HOJA") else "normal", linespacing=1.15)
        if lab == "PROYECCIÓN":
            projection_symbol(fig, x + 1.5, MARGIN + 1.0, 7.0)
            ax.text(x + 20.5, MARGIN + 4.5, "E", fontsize=6.5, color=INK, va="center", ha="center")
        if lab == "ESTADO":
            ax.add_patch(Rectangle((x + 0.6, MARGIN + 0.6), wd - 1.2, STRIP - 1.2, fc="none", ec="#c0392b", lw=0.8))
        x += wd
    buf = io.BytesIO(); fig.savefig(buf, format="pdf", transparent=True); plt.close(fig); buf.seek(0)
    r_ = PdfReader(buf); _KEEP.append(r_)
    return r_.pages[0]


if __name__ == "__main__":
    w = PdfWriter()
    for n, f in enumerate(ORDER, 1):
        r_ = PdfReader(D + f"{f}_sheet_rev01.pdf"); _KEEP.append(r_)   # cold check 7: keep every reader alive until w.write(); pypdf keys copies by id(reader)
        src = r_.pages[0]
        pw, ph = float(src.mediabox.width), float(src.mediabox.height)
        mm = pw / WMM
        crop = 0.010                                   # the sheets' own bottom 1 % is empty (the footer moved into the title strip)
        ax0, ay0 = MARGIN * mm, (MARGIN + STRIP) * mm
        aw, ah = pw - 2 * MARGIN * mm, ph - (2 * MARGIN + STRIP) * mm - 1.0 * mm
        k = min(aw / pw, ah / (ph * (1 - crop)))
        tx = ax0 + (aw - pw * k) / 2
        ty = ay0 - ph * crop * k
        out = PageObject.create_blank_page(width=pw, height=ph)
        out.merge_transformed_page(src, Transformation().scale(k, k).translate(tx, ty))
        out.merge_page(overlay(n))
        w.add_page(out)
    w.add_metadata({"/Title": "Carro de banderas 4x4 - planos, edición 01 (para presupuesto)", "/Author": "Edoardo de Armas"})
    w.write("/home/claude/cart/production_rev01/carro_4x4_planos_rev01.pdf")
    print("ok", len(w.pages), round(k, 3))
