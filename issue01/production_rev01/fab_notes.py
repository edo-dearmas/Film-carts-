"""One-page fabrication notes (Spanish), rev 01. A4 portrait."""
import sys
sys.path.insert(0, "/home/claude/cart/production_rev01")
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import bom

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB")
S = bom.summary()
_SL = bom._P["bays"][1]; _BY = bom._P["bays"][0]; _PT = _SL + bom._P["div"]   # slot, bay and bar pitch from the model
_g = lambda v: f"{v:g}".replace(".", ",")
INK = HexColor("#111111"); GREY = HexColor("#555555")
T = ParagraphStyle("t", fontName="DVB", fontSize=13, leading=16, textColor=INK, spaceAfter=1)   # review 02: two pages, so a readable size
SUB = ParagraphStyle("s", fontName="DV", fontSize=8.0, leading=9.8, textColor=GREY, spaceAfter=4)
H = ParagraphStyle("h", fontName="DVB", fontSize=9.6, leading=11.5, textColor=INK, spaceBefore=4.0, spaceAfter=1.0, keepWithNext=1)
B = ParagraphStyle("b", fontName="DV", fontSize=8.3, leading=10.1, textColor=INK, leftIndent=9, bulletIndent=0, spaceAfter=1.2)
F = ParagraphStyle("f", fontName="DV", fontSize=6.2, leading=7.5, textColor=GREY)


def sec(title, items):
    out = [Paragraph(title, H)]
    for it in items:
        out.append(Paragraph(it, B, bulletText="•"))
    return out


def es(v, nd=1):
    return f"{v:.{nd}f}".replace(".", ",")


story = [
    Paragraph(f"NOTAS DE FABRICACIÓN — Carro de banderas 4x4 — CB4-011 Rev. {bom.ISSUE}", T),
    Paragraph(f"{bom.ISSUE_DATE} · {bom.STATUS_ES.capitalize()} · 1 unidad (presupuestar también 3) · Acompaña a: planos CB4-001 a CB4-010 (10 hojas), registro de control CB4-012, libro de listas CB4-013 (.xlsx), "
              "modelo STEP CB4-014 y desarrollos DXF CB4-015, todos en Rev. 01. "
              "Medidas en mm; posiciones a eje salvo que diga «borde»; las medidas de plegado son exteriores salvo que diga «sobre el fondo». Mandan las cotas de los planos; el STEP sirve para comprobar y programar (chapa plegada con aristas vivas; "
              "con los tapones K1/K2 puestos en B1, B5, F3 y D1; sin los taladros de B3, los de remache de A1 ni las purgas) y los DXF son desarrollos de referencia (R = e, K = 0,44) a ajustar a la deducción de plegado del taller. No escalar los planos; imprimirlos en A3 al 100 %. "
              f"Peso en vacío con ruedas ≈ {S['rolling_kg']:.0f} kg (acero {es(S['steel_kg'])} kg).", SUB),
]
story += sec("1. Materiales", [
    "Tubo cuadrado S235JRH (EN 10219-1/-2): 25x25x1,5 y 16x16x1,5. Tubo redondo Ø25x2 E235 (EN 10305-3). Pletina S275JR (EN 10025-2): 25x5, 50x5, 15x5, 30x5, 20x3, 50x3, 25x12 y 175x6 (o 180x6). "
    "Chapa DC01 (EN 10130) de 2,0 y 1,5 (tapones K1/K2 de retales). Pletinas portarruedas B4: corte láser de chapa de 6 desde el DXF, con sus taladros (recomendado), o pletina 180x6 cortada a 175 y taladrada. Soporte H3: perfil en J de chapa S275JR de 15 desde el DXF, sin plegar, por láser o chorro de agua (brazos 5 ±0,2, cantos a escuadra ±0,3; confirmarlo al presupuestar). Bandeja superior en aluminio EN AW-5754 H22 de 2,0; base del estante de geles en chapa perforada de aluminio EN AW-5754 de 1,5 (Ø5 a 8 al tresbolillo).",
    "No cambiar perfiles ni espesores sin aprobación por escrito (un equivalente de almacén, proponerlo al presupuestar). Certificados de material EN 10204 tipo 2.2. Cantidades y longitudes: hoja 8 y libro CB4-013; taladros, plegados y purgas: hoja 9; desarrollos: hoja 10.",
])
story += sec("2. Antes de empezar", [
    "Ruedas, tornillería, juntas, imanes, remaches, sellador, adhesivo e imprimación (C1-C2, N1-N11, M1-M2, R1-R2, X1-X4) los compra el taller; presupuestar también sin ruedas (puede aportarlas el cliente) y, aparte, la opción de imprimación (§7). "
    "Tener las ruedas antes de taladrar: neumáticas de 260 mm, 294 de alto, placa 175 x 140 las cuatro, taladros 140 x 105 (Ø10, tornillo M8); comprobar el patrón y su orientación contra las ruedas reales, medir el espesor de la placa y el radio de giro de la giratoria con su pedal (≤ 225) antes de cortar la caja S2. "
    "Las cuatro de la misma serie (otra marca de 260 tiene otra altura y el carro cojea).",
    "Tuercas DIN 929 soldadas antes de montar las pletinas (luego no hay acceso). M8 en las portarruedas, en taladros Ø10,6 (o el que indique el fabricante de la tuerca): la fila exterior queda "
    "dentro del larguero (14 entre caras en un hueco de 22): caras planas paralelas a sus paredes (6,0 / 2,0 de holgura); un cordón de ~5 en cada una de las cuatro caras junto a las dos esquinas que miran a ±x, nunca en las caras que miran a las paredes. "
    "<b>Punto de espera:</b> cada tuerca aguanta 30 N·m con un tornillo antes de montar la pletina (una tuerca que gira dentro del tubo ya no se alcanza). Probar la pletina en un retal de tubo. "
    "M6 en las pletinas 1, 2 y 3 de la base, taladros Ø8,1 a z 9.",
])
story += sec("3. Tolerancias", [
    "Se aplica ISO 8015. Generales ISO 2768-mK; conjuntos soldados ISO 13920-BF; piezas de corte láser ISO 9013-341; salvo lo indicado.",
    f"<b>Críticas:</b> ranuras de paneles {_g(_SL)} +1/−0 (galga), el grupo de barras centrado en el carro ±1, las calles ({_g(_BY)} nominal) son el resto; bastidor inferior 1320 +2/−0 (largueros B1 cortados en pareja), para que la luz libre entre montantes sea 1270 +2/−0, "
    "comprobada otra vez después de soldar; diagonales ≤ 3 en cada nivel; montantes como juego igualado +0/−0,5; caras inferiores de las pletinas portarruedas coplanarias ≤ 1 antes y después de soldar (un carro que cojea se rechaza); "
    "barras divisorias a plomo ≤ 1 en sentido transversal y ≤ 3 en longitudinal; barras intermedias rectas ≤ 1 de lado y barandillas ≤ 2; asas a la misma altura ±1, a escuadra ±1° y en el eje del montante ±0,5; barra de retención cerrada: horizontal ±1 y a 1 ±0,5 de las caras de empuje.",
])
story += sec("4. Soldadura", [
    "MIG/MAG, hilo ISO 14341-A G3Si1 Ø0,8, Ar/CO2. Garganta a=1,5 en todas las uniones (siempre hay una pared de tubo de 1,5 o chapa de 2 o menos; a=3 perfora). "
    "Cordón en todos los lados accesibles (caras enrasadas: rellenar); cordones discontinuos y soldaduras de tapón en chapa según planos. Al unir tubo fino con pletina gruesa, el arco sobre la gruesa. Calidad ISO 5817 nivel C (D en uniones ocultas). Costura longitudinal de los tubos hacia dentro del carro; nunca en la cara de empuje del montante A (lleva N8 y M1).",
    "<b>Amolado, solo donde hace falta:</b> se amolan enrasadas las caras por las que deslizan banderas, paneles o rollos (dentro de calles y ranuras, largueros de jaula, soldaduras de tapón), el extremo de empuje (salvo los cordones de las asas H1, del soporte H3, del tope H4 y los tres interiores de cada pie de D1, que quedan tal cual), los asientos de las ruedas, los apoyos bajo la bandeja y bajo la pletina de boca, y todo lo que queda bajo la base perforada. No se amolan los cordones de D2 a F6 ni los de los extremos de F5 y F6: son toda la garganta. En el resto, la soldadura se deja tal cual: completa, limpia, sin proyecciones ni cantos cortantes.",
    "<b>Pie de montante:</b> soldado por sus cuatro caras: en las dos enrasadas con el bastidor (lateral exterior y testa) rellenar la esquina; en las dos interiores rellenar la holgura de 2 de la escotadura uniendo montante, tubo y chapa. Se repasa solo la cara de empuje, sin adelgazar la pared. "
    "<b>Pletinas portarruedas:</b> bordes del escote a tope con el bastidor boca abajo, amolados; pared exterior de cada larguero al canto de la pletina: costura enrasada en sus 175, repasada (lleva el par de la rueda); pared interior del larguero a la cara superior de la pletina, a=1,5, con el bastidor boca arriba y antes de la bandeja; nada sobresaliente en los asientos (175 x 140). "
    "<b>Bandeja a bastidor:</b> 4 soldaduras de tapón por extremo a B2 desde arriba (taladros Ø8, hoja 2), amoladas; desde abajo, a=1,5, 20/100 a los largueros y 15/100 a cada lado de las pletinas 25x5; "
    "nada sobre los pliegues ni en los huecos B2-B4. <b>Barras de boca D1</b> (2 por detrás de la cara de empuje): pie con cordón a=1,5 por los dos lados y por detrás, tal cual, sin amolar; delante, un cordón corto en la cara de empuje que une pie de barra, canto de la bandeja y travesaño salvando el resalte de 2, amolado a ras de la cara de empuje.",
])
story += sec("5. Orden de montaje", [
    "a) Bastidor inferior boca abajo sobre la mesa (largueros, travesaños, pletinas 25x5). Pletinas portarruedas, con sus tuercas ya probadas, encastradas en los escotes y enrasadas por debajo; puntear; coplanaridad ≤ 1; bordes del escote a tope y amolados. "
    "b) Dar la vuelta: soldar las pletinas portarruedas a los largueros desde arriba; comprobar otra vez la coplanaridad. "
    "c) Imprimación X3 en la cara superior de las pletinas B4 y en la bandeja sobre ellas (hueco de 19 que la pistola no alcanza). Bandeja base sobre el bastidor (antes que los montantes: después no entra): soldaduras de tapón a B2 desde arriba, cordones discontinuos desde abajo; canto de la boca a ras de la cara de empuje, con cordones 15/100 amolados (hoja 2). "
    "d) Barras divisorias de boca PUNTEADAS a la bandeja, con dos separadores de " + _g(_SL + 0.5) + " entre barras (no un peine a paso fijo: el tubo de 16 admite ±0,5). "
    "e) Bastidores laterales en la mesa (2 montantes + 2 barandillas + larguero de jaula): soldar las cuatro caras de cada unión y repasar enrasada la cara interior (calle), dándole la vuelta; barandillas rectas ≤ 2. Luego sobre el bastidor a escuadra y a plomo; travesaños traseros; diagonales; luz libre 1270 +2/−0. "
    "f) Soldar los pies de las barras de boca con sus cabezas sujetas a una pletina provisional entre los montantes de empuje, a la altura de las cabezas, más una diagonal embridada; el cordón delantero, amolado a ras de la cara de empuje. "
    "g) Barras intermedias; estante de geles (pletinas de cama, pletina de boca y chapa tope, todo cortado a medida; bajo la base perforada ninguna soldadura sobresale del apoyo: pletina de boca soldada por debajo). "
    "h) Largueros superiores; con la bandeja de aluminio A1 sujeta en su sitio, taladrar los largueros Ø5,1 por sus 18 taladros de láser; quitar la bandeja, soplar las virutas y soldar los tapones K1. Presentar la base perforada A2 y taladrar Ø5,1 el acero (pletina de boca y pie de la chapa tope) por sus perforaciones (hoja 9). "
    "i) Asas, con la jaula ya a escuadra. Barra de retención (hoja 7): en la cara de empuje del montante A, Ø9 en el eje real de la barandilla inferior y Ø10,2 en z 200; N8 colocada (rosca tapada); H2 en su eje con un casquillo provisional, cerrada; H3 invertido sobre ella, con un calzo de 4,7 entre la barra y su techo, soldado por tres lados; H4 punteado con la barra colgada; apartar la barra y soldarlo a=1,5 por tres lados; la barra se pinta aparte. j) Prueba de la caja inferior con dos medias cajas que presta el cliente (alto con patas ≤ 167): marcar el Ø6,6 del fleje B6 con un tornillo trazador M6 en la tuerca de la pletina 2, retirar la caja y taladrarlo (nunca a través de la tuerca); pintarla aparte.",
])
story += sec("6. Purgas, tapones y cantos", [
    "Purga Ø5 en cada tubo cerrado antes de pintar, donde indica la hoja 9 (larguero inferior: por debajo en x 1300, fuera del escote). "
    "Extremos de los largueros inferiores y superiores, de la guía B5 y cabezas de las barras de boca: tubo 1,5 más corto y tapón de chapa 1,5 soldado enrasado (K1/K2). La guía B5 queda a 3 de los dobladillos en cada extremo.",
    "Quitar rebabas y matar cantos (radio 1) en todas las piezas; los radios de esquina de la chapa ya están en los DXF; B4 en ángulo vivo (encaja en el escote); barra H2: extremo del eje redondo R12,5, extremo libre con esquinas R3; tope H4, esquinas delanteras R3.",
])
story += sec("7. Pintura", [
    "Acero granallado Sa 2½ (grano fino en las piezas de chapa); sin fosfatado acuoso: los solapes y dobladillos lo retendrían. "
    "Poliéster en polvo, negro martelé de exterior o, si no lo hay, RAL 9005 textura fina de exterior; 80 µm nominal según la ficha del polvo; corrosividad C3 (ISO 12944-2). "
    "Para granallar, tapar con cinta las purgas y los 18 taladros de F3; destaparlos antes del horno. Colgar el bastidor de los largueros superiores en x ≈ 100 y 1220 (las marcas quedan bajo la bandeja), la bandeja A1 de sus Ø6 en x 60 y 1260, la caja S2 de sus Ø4 y la barra H2 de su Ø10,3. "
    "Control: el pintor anota el espesor mínimo y máximo de la estructura y de cada pieza suelta (ISO 19840, en caras planas exteriores: ninguna lectura < 64 µm, como máximo el 20 % < 80 y ninguna > 160) y la referencia del polvo. "
    "<b>Opción (presupuestar aparte):</b> imprimación epoxi en polvo rica en zinc, 60–80 µm, bajo el mismo acabado, solo en el acero; con ella, espesor total: ninguna lectura < 120 µm ni > 250.",
    "<b>Enmascarar:</b> roscas M8, M6 y M2,5, la rosca y la cara de la cabeza de N8, el Ø10,2 del montante A, el Ø10,3 de la barra H2 y los asientos de las ruedas bajo las pletinas portarruedas; antes de montar las ruedas, imprimación rica en zinc (X3) en los asientos. "
    "Roscas con pintura: repasar con macho. Bandeja de aluminio y base perforada: se pintan aparte (desengrase + conversión sin cromo + el mismo polvo).",
])
story += sec("8. Montaje final (después de pintar; no se taladra nada: solo repasar la pintura de los taladros de remache con broca de 4,9)", [
    "<b>Primero la base perforada del estante (A2), luego la bandeja superior (A1)</b>: con la bandeja puesta no se llega al pie de la chapa tope. "
    "A2 sobre las pletinas de cama (cordón fino de sellador MS en cada una), la pletina de boca y el pie de la chapa tope; 7 remaches de cabeza ancha (R2) por las perforaciones ya taladradas: "
    "4 a la pletina de boca y 3 al pie, con esas 3 perforaciones abiertas a Ø6,5 (dilatación; hoja 9).",
    "Bandeja de aluminio (A1): esquinas sin soldar, con un cordón de sellador MS en cada una; cordón de sellador MS sobre el larguero por dentro de la línea de remaches, nunca debajo; 18 remaches ciegos Ø4,8 de aluminio con vástago inoxidable, espesor a remachar 3,5–5,0, remachadora de boquilla larga.",
    "Ruedas: tornillos M8x25 8.8 con un par de arandelas de cuña (N3) bajo la cabeza, sin fijador de roscas, 22 N·m; valen para placas de 1 a 7 (la punta acaba entre z 14 y 22). Giratorias con freno en el extremo de las asas; fijas en el trasero, con la válvula hacia fuera. Inflar a la presión que marca el neumático.",
    "Barra de retención (hoja 7): la barra gira sobre el casquillo N10 (cortado al grueso de la barra ya pintada + 0,3) con el tornillo N9 a 5 N·m y fijador X1; imán de cierre M2 en el techo de H3 con N7 y X1 (cara plana); imán de reposo M1 pegado con epoxi X4 en el Ø10,2 del montante A, con la barra pintada colgada delante y una galga de 0,2 entre ambos (la barra pasa sin golpearlo; colgada, el imán la atrae). Se baja acompañándola hasta el tope H4.",
    "Caja inferior, desmontable sin herramientas: 4 pomos de estrella M6 (Ø25), cada uno con su arandela elástica cónica pegada al pomo (X4), desde dentro a las pletinas 1 y 3 y 1 en el fleje de la pletina 2; cada pomo retenido en su lengüeta por una junta tórica N11 en el espárrago, por detrás de la lengüeta: al desenroscarlo se queda en la caja.",
])
story += sec("9. Control, entrega y alcance", [
    "Rellenar y firmar el <b>registro de control CB4-012</b>: puntos de espera antes de soldar, antes de pintar y en la entrega (el cliente puede asistir: avisar con 24 h). "
    "Galgas: listón de " + _g(_BY - 9) + " por calle (en la boca, a 10 del fondo o más, y a lo largo de la calle a la altura de la barra intermedia); " + _g(_SL) + " pasa / " + _g(_SL + 1.1) + " no pasa en cada ranura (a 10 del fondo, a la altura de la barra intermedia, en la cabeza y en x 1300); en x 660, solo " + _g(_SL - 3) + " pasa. El carro apoya en las cuatro ruedas sin cojear y los frenos bloquean.",
    "<b>Alcance:</b> fabricar solo lo que está en los planos: sin cartelas, refuerzos ni soportes que no estén dibujados. Cualquier duda o propuesta de cambio, por escrito al cliente antes de fabricar.",
])
story += [Spacer(1, 1.5), Paragraph("Planos y documentos propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo.", F)]

doc = SimpleDocTemplate("/home/claude/cart/production_rev01/carro_4x4_notas_fabricacion_rev01.pdf", pagesize=A4,
                        leftMargin=11 * mm, rightMargin=11 * mm, topMargin=8 * mm, bottomMargin=7 * mm,
                        title="Notas de fabricación — carro 4x4 rev 01", author="Edoardo de Armas")
from pypdf import PdfReader
import copy as _copy
OUT = "/home/claude/cart/production_rev01/carro_4x4_notas_fabricacion_rev01.pdf"
NP = [2]


def _pg(c, d):   # review 02: the notes run to two pages; each page numbered
    c.saveState(); c.setFont("DV", 6.3); c.setFillColor(GREY)
    c.drawRightString(A4[0] - 11 * mm, 4 * mm, f"CB4-011 Rev. {bom.ISSUE} — hoja {d.page} de {NP[0]}")
    c.restoreState()


_s0 = _copy.deepcopy(story)
doc.build(story, onFirstPage=_pg, onLaterPages=_pg)
NP[0] = len(PdfReader(OUT).pages)
doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=11 * mm, rightMargin=11 * mm, topMargin=8 * mm, bottomMargin=9 * mm,
                        title="Notas de fabricación — carro 4x4 rev 01", author="Edoardo de Armas")
doc.build(_s0, onFirstPage=_pg, onLaterPages=_pg)
print("pages", NP[0])
