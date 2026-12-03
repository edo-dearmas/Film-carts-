"""CB4-012 Registro de control (Issue 01): the shop fills in and signs it. A4 landscape, Spanish."""
import sys
sys.path.insert(0, "/home/claude/cart/production_rev01")
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from pypdf import PdfReader
import bom

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
registerFontFamily("DV", normal="DV", bold="DVB")
S = bom.summary()
_SL = bom._P["bays"][1]; _BY = bom._P["bays"][0]; _PT = _SL + bom._P["div"]   # slot, bay and bar pitch from the model
_g = lambda v: f"{v:g}".replace(".", ",")
INK = HexColor("#111111"); GREY = HexColor("#555555"); LINE = HexColor("#999999"); HEAD = HexColor("#eeeeee"); PH = HexColor("#f6f6f6")
T = ParagraphStyle("t", fontName="DVB", fontSize=12.5, leading=15, textColor=INK)
SUB = ParagraphStyle("s", fontName="DV", fontSize=7.0, leading=8.6, textColor=GREY)
C = ParagraphStyle("c", fontName="DV", fontSize=6.7, leading=7.9, textColor=INK)
CB = ParagraphStyle("cb", parent=C, fontName="DVB")
F = ParagraphStyle("f", fontName="DV", fontSize=6.0, leading=7.2, textColor=GREY)


def es(v, nd=0):
    return f"{v:.{nd}f}".replace(".", ",")


PHASES = [
    ("0. Documentos y material", "R", [
        ("Planos, notas, lista y DXF de la edición en vigor (Rev. 01) y dudas cerradas por escrito", "todos los documentos de la tabla de registro; sin dudas abiertas", "revisión"),
        ("Certificados de material EN 10204 tipo 2.2: tubo, pletina, chapa DC01, aluminio 5754", "grado y espesor según la hoja 8", "revisión"),
        ("Patrón de taladros de las pletinas portarruedas contra las ruedas compradas", "140 x 105, Ø10,6; ruedas neumáticas de 260 de una misma serie, 294 de alto; espesor de placa medido (1 a 7); radio de giro de la giratoria con su pedal ≤ 225 (antes de cortar S2)", "plantilla / ruedas"),
        ("Medias cajas que presta el cliente (antes de plegar S2)", "alto con patas ≤ 167", "cinta"),
    ]),
    ("1. Antes de soldar (punteado)", "H", [
        ("Tuercas M8 soldadas a las pletinas portarruedas B4: cada una con un tornillo, antes de montar la pletina", "aguanta 30 N·m sin girar ni agrietarse", "llave dinamométrica"),
        ("Pletinas portarruedas B4 punteadas: caras inferiores coplanarias", "≤ 1 mm", "regla + galgas"),
        ("Bastidor inferior: largo y diagonales", "1320 +2/−0; diferencia de diagonales ≤ 3 mm", "cinta"),
        ("Montantes F1 como juego igualado (cortados juntos)", "+0/−0,5 entre los cuatro", "cinta / calibre"),
        ("Bastidores laterales: montantes a plomo, barandillas rectas, luz libre entre montantes", "a plomo; rectas ≤ 2 mm; 1270 +2/−0 a cada nivel", "nivel, regla, cinta"),
        ("Barras divisorias D1 punteadas a la bandeja", "ranuras con los separadores de " + _g(_SL + 0.5) + "; grupo centrado en el carro ±1", "separadores; cinta desde los dos lados"),
    ]),
    ("2. Antes de pintar (todo soldado)", "H + W", [
        ("Pletinas portarruedas B4 después de soldar: caras inferiores coplanarias", "≤ 1 mm (se repite la nº 6)", "regla + galgas"),
        ("Luz libre entre montantes después de soldar", "1270 +2/−0 a cada nivel (se repite la nº 9)", "cinta"),
        ("Ranuras de paneles (2): galga a 10 del fondo, a la altura de la barra intermedia y en la cabeza, y entre las barras intermedias en x 1300; a media luz (x 660), solo la de " + _g(_SL - 3), _g(_SL) + " pasa / " + _g(_SL + 1.1) + " no pasa; en x 660, " + _g(_SL - 3) + " pasa", "galgas del taller"),
        ("Calles (2): listón de " + _g(_BY - 9) + " en la boca, a 10 del fondo o más, y a lo largo de toda la calle a la altura de la barra intermedia", "pasa", "listón del taller"),
        ("Diagonales: base, barandilla superior, jaula y largueros superiores", "diferencia ≤ 3 mm en cada nivel", "cinta"),
        ("Barras divisorias D1 a plomo; barras intermedias D2 rectas", "≤ 1 transversal, ≤ 3 longitudinal; D2 ≤ 1 de lado, flecha ≤ 3 y hacia arriba", "nivel, regla"),
        ("Asas H1: altura, eje, escuadra y empuñadura", "misma altura ±1; eje del montante ±0,5; a escuadra ±1°; empuñadura vertical ≤ 1", "cinta, escuadra, nivel"),
        ("Barra de retención antes de pintar: N8 colocada; H2 en su eje (casquillo provisional); H3 invertido soldado con la barra cerrada y un calzo de 4,7 entre la barra y su techo; tope H4; rosca M2,5; Ø10,2 en z 200", "cerrada: horizontal ±1, en línea con las barandillas inferiores ±1,5, a 1 ±0,5 de las caras de empuje; labio paralelo, holgura 1 ±0,5 a la barra; 4,5 a 5 bajo el techo de H3; colgada, vertical sobre H4; no roza las barras D1; rosca limpia; taladros ±1", "nivel, calibre, la barra H2, tornillo N7"),
        ("Estante de geles: apoyos de la base (pletinas de cama, de boca y pie de la chapa tope); chapa tope S3", "coplanarios ≤ 1; ninguna soldadura sobresale; S3 a plomo ≤ 2", "regla, nivel"),
        ("Largueros superiores F3: caras superiores", "coplanarias ≤ 1,5", "regla"),
        ("Bandeja superior A1 (plegada, esquinas sin soldar, sin pintar)", "plana ≤ 2; diagonales ≤ 2", "regla, cinta"),
        ("Taladros de remache hechos antes de pintar: F3 por la bandeja A1 (antes de los tapones), pletina de boca y pie por la base A2", "Ø5,1; 18 + 7; sin virutas dentro de los tubos", "visual, broca"),
        ("Soldaduras: inspección visual (ISO 17637); pies de los montantes soldados por sus cuatro caras (antes de repasar); costura exterior de cada larguero a las pletinas B4 en sus 175; soldaduras de tapón a B2 amoladas; boca: canto de la bandeja a ras, cordones amolados (también el delantero de cada pie de D1; los otros tres, tal cual); nada de D1 por delante del plano de los montantes", "ISO 5817 nivel C (D en uniones ocultas); nada sobresale de la cara de empuje", "visual, regla"),
        ("Purgas Ø5 en todos los tubos cerrados; tapones K1/K2 (también en la guía B5) soldados (repasados solo en el extremo de empuje)", "según la hoja 9", "visual"),
        ("Caja inferior S2 presentada con sus pomos y las medias cajas del cliente; Ø6,6 del fleje taladrado; retirada para pintar", "entra sin forzar; 1 mm por extremo; las cajas entran y salen por los dos lados", "montaje"),
        ("Cantos, rebabas y amolado", "sin rebabas ni proyecciones; cantos matados a radio 1, esquinas a radio 5 según hoja 1, nota 5; amolado enrasado solo donde lo piden las notas (CB4-011 §4)", "visual, tacto"),
    ]),
    ("3. Pintura", "R", [
        ("Preparación de superficie del acero y tratamiento del aluminio; aspecto del acabado", "acero granallado Sa 2½, sin fosfatado acuoso; conversión sin cromo en el aluminio; acabado uniforme, igual a la muestra aprobada por el cliente, sin descolgados ni zonas sin cubrir", "registro del pintor, visual"),
        ("Espesor de película: registro del pintor, mín. / máx. de la estructura y de cada pieza suelta (ISO 19840, caras planas exteriores); fabricante y referencia del polvo", "nominal 80 µm: ninguna < 64, como máximo el 20 % < 80, ninguna > 160 (con la opción de imprimación: total ninguna < 120 ni > 250); referencia anotada", "medidor de espesores"),
        ("Roscas M8 / M6 / M2,5 y de N8, asientos de las ruedas, Ø10,2 del montante A y Ø10,3 de H2", "roscas limpias (el tornillo entra a mano); asientos, Ø10,2 y Ø10,3 sin pintura, asientos con imprimación de zinc", "visual, tornillo"),
    ]),
    ("4. Montaje final y entrega", "H + W", [
        ("Base perforada A2 antes que la bandeja A1: 7 remaches R2 (3 del pie con perforación a Ø6,5), sobre sellador", "según las hojas 5 y 9", "visual"),
        ("Bandeja superior A1: 18 remaches R1; Ø6 en las 4 posiciones extremas por lado; sellador por dentro de la línea y en las 4 esquinas", "según la hoja 6", "visual"),
        ("Ruedas: M8x25 8.8 (C1/C2, placa de 1 a 7: punta entre z 14 y 22) con par de arandelas de cuña (N3), sin fijador; giratorias con freno en el extremo de las asas; fijas con la válvula hacia fuera; neumáticos inflados a la presión marcada", "22 N·m", "llave dinamométrica, calibre, manómetro"),
        ("Carro en suelo plano: apoya en las 4 ruedas, frenos, rodadura", "no cojea; los frenos bloquean la rueda; rueda recto", "prueba"),
        ("Caja inferior: 5 pomos con su arandela elástica pegada y su junta N11; se quita y se pone sin herramientas; desenroscados, los pomos se quedan en la caja", "sin holgura ni vibración", "prueba"),
        ("Barra de retención: eje N9-N10 (5 N·m, fijador X1), imán de cierre M2 con N7 en el techo de H3, imán de reposo M1 pegado (X4)", "gira libre con una mano; cerrada, M2 sostiene su extremo (aguanta 2 kg colgados de él) y la barra no cae al empujar las banderas; abierta, cuelga vertical contra el tope H4, sujeta por M1, sin tocar nada más; al bajar no golpea M1; al girar no roza las barras D1; la boca queda libre", "prueba"),
        (f"Peso en vacío con ruedas", f"aprox. {es(S['rolling_kg'])} kg (informativo)", "báscula"),
        ("Limpieza final y protección para el transporte", "sin virutas ni restos de sellador; esquinas, asas y ruedas protegidas; barra de retención cerrada y sujeta", "visual"),
        ("Entrega con el cliente: cargar su material (banderas, paneles, medias cajas por los dos lados)", "todo entra y sale sin forzar", "prueba"),
    ]),
]

story = [
    Paragraph(f"REGISTRO DE CONTROL — Carro de banderas 4x4 — CB4-012, Rev. {bom.ISSUE}", T),
    Paragraph(f"{bom.ISSUE_DATE} · Lo rellena y firma el taller y lo entrega con el carro. Criterios de los planos CB4-001 a CB4-010 (Rev. {bom.ISSUE}) y de las notas CB4-011. "
              "<b>H</b> = punto de espera: no se continúa sin anotar el resultado. <b>W</b> = el cliente puede asistir: avisarle con 24 h; si no asiste, se continúa. "
              "<b>R</b> = revisión de documentos o registros. Cualquier resultado fuera de criterio: anotarlo como no conformidad (NC) abajo y consultar al cliente por escrito antes de corregir.", SUB),
    Spacer(1, 3),
    Paragraph("Taller: ______________________________   Pedido nº: ______________   Responsable de calidad: ______________________________   Fecha de inicio: ____________", SUB),
    Spacer(1, 2),
    Paragraph("Contacto del cliente para los avisos (24 h): ______________________________   Lugar y fecha de entrega: ______________________________", SUB),
    Spacer(1, 4),
]
hdr = ["Nº", "Fase", "Comprobación", "Criterio de aceptación", "Método", "Resultado / valor medido", "OK", "Firma y fecha"]
data = [[Paragraph(h, CB) for h in hdr]]
style = [("GRID", (0, 0), (-1, -1), 0.4, LINE), ("BACKGROUND", (0, 0), (-1, 0), HEAD), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
         ("LEFTPADDING", (0, 0), (-1, -1), 2.5), ("RIGHTPADDING", (0, 0), (-1, -1), 2.5), ("TOPPADDING", (0, 0), (-1, -1), 1.3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3)]
n = 0
for phase, kind, items in PHASES:
    r0 = len(data)
    data.append([Paragraph(f"<b>{phase}</b> — punto {kind}", CB), "", "", "", "", "", "", ""])
    style += [("SPAN", (0, r0), (-1, r0)), ("BACKGROUND", (0, r0), (-1, r0), PH)]
    for chk, crit, meth in items:
        n += 1
        data.append([Paragraph(str(n), C), Paragraph(kind, C), Paragraph(chk, C), Paragraph(crit, C), Paragraph(meth, C), "", "", ""])
cw = [8 * mm, 11 * mm, 88 * mm, 62 * mm, 27 * mm, 41 * mm, 7 * mm, 27 * mm]
tbl = Table(data, colWidths=cw, repeatRows=1)
tbl.setStyle(TableStyle(style))
story += [tbl, Spacer(1, 5),
          Paragraph("No conformidades (NC) y observaciones: ______________________________________________________________________________________________________________________________", SUB),
          Spacer(1, 3),
          Paragraph("__________________________________________________________________________________________________________________________________________________________________", SUB),
          Spacer(1, 7),
          Paragraph("Firma del taller (calidad): ______________________   Fecha: __________          Recepción del cliente: ______________________   Fecha: __________", SUB),
          Spacer(1, 4),
          Paragraph("Documento propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo.", F)]
OUT = "/home/claude/cart/production_rev01/carro_4x4_registro_control_rev01.pdf"
doc = SimpleDocTemplate(OUT, pagesize=landscape(A4), leftMargin=9 * mm, rightMargin=9 * mm, topMargin=8 * mm, bottomMargin=7 * mm,
                        title=f"CB4-012 Registro de control — carro 4x4 Rev. {bom.ISSUE}", author="Edoardo de Armas")
NPAGES = [2]


def _pg(c, d):
    c.saveState(); c.setFont("DV", 6.5); c.setFillColor(GREY)
    c.drawRightString(landscape(A4)[0] - 9 * mm, 4 * mm, f"CB4-012 Rev. {bom.ISSUE} — hoja {d.page} de {NPAGES[0]}")
    c.restoreState()


import copy as _copy
_story0 = _copy.deepcopy(story)
doc.build(story, onFirstPage=_pg, onLaterPages=_pg)
NPAGES[0] = len(PdfReader(OUT).pages)   # review 02: page count read back, then the final build
doc = SimpleDocTemplate(OUT, pagesize=landscape(A4), leftMargin=9 * mm, rightMargin=9 * mm, topMargin=8 * mm, bottomMargin=7 * mm,
                        title=f"CB4-012 Registro de control — carro 4x4 Rev. {bom.ISSUE}", author="Edoardo de Armas")
doc.build(_story0, onFirstPage=_pg, onLaterPages=_pg)
print("pages", len(PdfReader(OUT).pages), "checks", n)
