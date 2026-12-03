"""Cut list + BOM workbook, rev 01. make(path, internal) -> shop workbook (no prices) or internal one (adds 'Coste').
All totals are formulas; inputs (model weights, nesting result, prices) are blue with a note on their source."""
import re, sys
sys.path.insert(0, "/home/claude/cart/production_rev01")
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter
import bom

AR = "Arial"
F_T = Font(name=AR, size=13, bold=True)
F_S = Font(name=AR, size=9, color="555555")
F_H = Font(name=AR, size=9, bold=True)
F_N = Font(name=AR, size=9)
F_IN = Font(name=AR, size=9, color="0000FF")
F_LINK = Font(name=AR, size=9, color="008000")
F_B = Font(name=AR, size=9, bold=True)
FILL_H = PatternFill("solid", fgColor="E9E9E9")
FILL_TOT = PatternFill("solid", fgColor="F4F4F4")
THIN = Side(style="thin", color="BBBBBB")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
FOOT = "Planos y listas propiedad de Edoardo de Armas © 2026 — uso exclusivo para el presupuesto y la fabricación de este encargo."

ES_CUT = {
    "B1": f"cortar 1317 (1,5 menos en cada extremo para el tapón); 2 escotes de {2 * bom._hw:g} (0,5 de holgura por lado; sin cara inferior y laterales cortados 6) para las pletinas portarruedas en x {bom._NX[0]:g}-{bom._NX[1]:g} y {bom._NX[2]:g}-{bom._NX[3]:g} (plano 2), es decir, a {bom._NX[0] - 1.5:g}-{bom._NX[1] - 1.5:g} y {bom._NX[2] - 1.5:g}-{bom._NX[3] - 1.5:g} del extremo cortado; purga Ø5 por debajo en x 1300 (1298.5 del extremo cortado)".replace(".", ","),
    "B2": "corte recto, entre los largueros; purga Ø5 oculta",
    "B3": "de canto entre los largueros; taladros Ø8,1 a z 9 (9 sobre el canto inferior) para tuercas soldables M6: 2 en las pletinas 1 y 3 (y 100/440), 1 en la 2 (fleje)",
    "B4": "corte láser desde el DXF (recomendado: taladros incluidos) o pletina 180x6 cortada a 175 y taladrada; encastrada en los largueros, enrasada por debajo; 8 taladros Ø10,6 para las tuercas soldables M8 N1 (patrón 140 x 105 por rueda, comprobar con las ruedas compradas); nada sobresaliente en los asientos de 175 x 140",
    "B5": "transversal sobre el fondo de la caja, a 3 de los dobladillos en cada extremo; cortar 525 + 2 tapones K2 = 528; soldada al fondo por los dos lados; purga Ø5 en la cara del lado trasero",
    "B6": "Ø4 a z -15 (para colgarla al pintar); el Ø6,6 del pomo se marca en la prueba de montaje con un tornillo trazador M6 en la tuerca de la pletina 2 (z 9) y se taladra con la caja fuera, nunca a través de la tuerca; soldado a la guía; extremo superior a z 20",
    "F1": "juego igualado +0/-0,5; purga Ø5 bajo el larguero superior; el montante A, además, en la cara de empuje: Ø9 a z 583 (558 desde el pie; tuerca remachable N8, eje de la barra: marcarlo en el eje real de la barandilla inferior) y Ø10,2 a z 200 (175 desde el pie; imán de reposo M1), taladrados antes de pintar",
    "F2": "entre montantes, luz libre 1270 +2/-0; purga Ø5 oculta",
    "F3": "cortar 1317 (1,5 menos en cada extremo para el tapón); sobre las cabezas de los montantes; purga Ø5 oculta",
    "F4": "cortar 1270 +1/-0, como juego con F2; a tope contra las caras de los montantes, enrasada por dentro y por fuera; soldar en la mesa; repasar solo la cara interior (calle), la exterior tal cual; purga Ø5 por debajo",
    "F5": "de canto, cara trasera enrasada",
    "F6": "de canto, cara trasera enrasada",
    "D1": f"cortar {bom.BYNAME['Divider 1 upright push']['length'] - 1.5:g} + tapón de 1,5 = cabeza a z {bom.BYNAME['Divider 1 upright push']['bbox'][5]:g}; purga Ø5".replace(".", ","),
    "D2": "a la altura de la barandilla superior, de la barra de boca al travesaño trasero; purga Ø5",
    "G1": "de canto, encastrada entre los largueros de jaula; las soldaduras paran 2 por debajo de la cara superior",
    "G2": "plana sobre las cabezas de las barras divisorias, cortar a medida entre montantes, soldada por debajo (nada en la cara superior), cantos matados",
    "T1": "entre los largueros superiores, caras superiores enrasadas; purga Ø5",
    "H2": "de canto a lo ancho de la boca, delante de los montantes de empuje (a 1 de sus caras); extremo del montante A redondo R12,5 con taladro de giro Ø10,3 a través de los 12, en el eje de la barra, a 12,5 del extremo; extremo libre con esquinas R3 vistas de frente, cantos matados; pintada suelta, con el Ø10,3 enmascarado; gira sobre el casquillo N10, el tornillo N9 y la tuerca remachable N8",
    "H4": "plana sobre la cara exterior (lado A) del montante A, z 175-225, solapando 19 sobre el montante, con su extremo libre 13 por delante de la cara de empuje, esquinas delanteras R3: la barra colgada se para en él en vertical; cordones a=1,5 por tres lados sobre el montante: cantos superior e inferior (19 cada uno) y extremo trasero (50), que cae en la parte plana de la cara",
    "H1": "asa alta 380 x 76 exterior; desarrollo 443 en eje; curvar R45 (R40-50 vale); curvar desde 600 y recortar; patas a escuadra contra la cara del montante, soldaduras según hoja 7; purga Ø5 bajo la pata inferior",
}
CUT_LEN = {"H1": 600}
ES_SHEET = {
    "S1": "fondo 1320 x 540 (bastidor 1320 +2/-0); alas de 52 exterior (50 sobre el fondo) en los dos lados (1266) y el extremo trasero (486); abierta y a ras en el extremo de empuje (sin ala); esquinas escotadas 27 x 27 en los montantes" + bom.DRAIN_ES + "; desarrollo de referencia en DXF (hoja 10), a ajustar a la deducción de plegado del taller",
    "S2": "707 x 540 x 192 exterior (1 de holgura a cada pletina); lados largos abiertos con pestaña de 20 y dobladillo de 8; lengüetas de 18 x 480 en las paredes extremas; escotes de alivio de las esquinas 4,5 dentro del fondo, con fondo redondo" + bom.BOX_ES + "; 4 taladros Ø6,6 en las lengüetas (pomos) y 4 Ø4 en las paredes extremas (para colgar la caja al pintar)",
    "S3": "Z plegada de 488 de ancho, entre los montantes traseros: cara desde la cama hasta la cabeza de los montantes, pie de 30 exterior hacia la boca, retorno de 11,5 exterior (10 por detrás de la cara) hacia atrás; sin taladros; cortar a medida",
    "K1": "tapón soldado enrasado sobre los extremos de B1 (4) y F3 (4); los tubos se cortan 1,5 más cortos en cada extremo; de retales",
    "K2": "tapón soldado enrasado en las cabezas de D1 (3) y en los extremos de B5 (2); de retales",
    "A1": "1315 x 527, ala de 50 exterior, escotes de alivio de 5 x 5, esquinas sin soldar (selladas con polímero MS después de pintar); 18 taladros de remache en láser (Ø5,1; Ø6 en las 4 posiciones extremas de cada lado); se pinta aparte, colgada de x 60 / 1260",
    "H3": "perfil en J (hoja 7) cortado por láser o chorro de agua de chapa de 15 (S275JR, EN 10025-2), sin plegar; brazos de 5 ±0,2, cantos a escuadra ±0,3 (el taller lo confirma al presupuestar); rincón del labio R0,5; rosca M2,5 a través del techo, a 7 de la cara del montante; se suelda INVERTIDO en el montante B, por tres lados, presentado con la barra H2 cerrada",
    "A2": "chapa perforada de aluminio Ø5 al tresbolillo a 8 (~35 % abierto), cortada a 1290 x 488 a medida después de soldar, esquinas escotadas 5 x 5, cantos repasados, sin plegar; se presenta antes de pintar para taladrar el acero por sus perforaciones; se pinta con la bandeja superior; se monta ANTES que la bandeja superior, asentada sobre sellador MS, con 7 remaches de cabeza ancha por las perforaciones (R2)",
}
ES_BOUGHT = {
    "C1": "extremo de empuje; 294 de alto; placa 175 x 140; taladros 140 x 105 Ø10; 200 kg; neumático 260 x 85, 4 lonas, llanta metálica, rodamiento de bolas",
    "C2": "extremo trasero; 294 de alto; placa 175 x 140; taladros 140 x 105 Ø10; 200 kg; mismo neumático, llanta y rodamiento que C1. No mezclar con ruedas de 260 de otro fabricante (alturas distintas)",
    "N1": "8 por pletina portarruedas, en taladros Ø10,6 (collarín 10,5); caras planas paralelas a las paredes del larguero; un cordón de ~5 en las cuatro caras junto a las esquinas que miran a ±x (hojas 2 y 9); punto de espera: cada tuerca aguanta 30 N·m antes de montar la pletina; proteger la rosca",
    "N2": "par 22 N·m con N3, sin fijador de roscas; M8x25 vale para placas de rueda de 1 a 7 (la ficha no da el espesor: medirlo): la punta acaba entre z 14 y 22, fuera de la tuerca y sin tocar la pared superior del larguero",
    "N3": "un par bajo la cabeza de cada tornillo de rueda, levas enfrentadas; se reutiliza al cambiar una rueda",
    "N4": "en taladros Ø8,1 (collarín de centrado 8): 2 en la pletina 1, 2 en la pletina 3, 1 en la pletina 2",
    "N5": "caja inferior a las pletinas, sin herramientas, desde dentro de la caja; retenido por la junta N11",
    "N6": "bajo cada pomo (evita que se afloje), pegada al pomo con X4",
    "N11": "una por pomo, tras pintar, en el espárrago detrás de la lengüeta o del fleje: retiene el pomo en la caja (Ø7: pasa el Ø8,1 de la pletina, no el Ø6,6)",
    "R1": "RIVET_NOTE",
    "R2": "pedir 6 de la longitud larga y 4 de la corta; 7 necesarios (hoja 5), antes de la bandeja superior: 4 a la pletina de boca (~6,8 con pintura) y 3 al pie de la chapa tope (~3,3; perforaciones abiertas a Ø6,5); acero taladrado Ø5,1 por las perforaciones antes de pintar",
    "X1": "tornillos N7 y N9, de fuerza baja para poder desmontarlos (no en N2: esos van en seco)",
    "X2": "cordón entre la bandeja de aluminio y los largueros de acero, por dentro de la línea de remaches (nunca debajo); cordón fino sobre cada pletina de cama bajo la base del estante (evita vibraciones); las 4 esquinas de la bandeja superior",
    "X3": "asientos de las ruedas antes de montarlas; cara superior de B4 y bandeja sobre ellas, antes de montar la bandeja",
    "M1": "imán de reposo: tras pintar, pegado con X4 en el Ø10,2 del montante A (z 200), con la barra colgada delante y una galga de 0,2 entre ambos",
    "M2": "imán de cierre: en el techo de H3 con N7; sostiene el extremo libre de la barra (unos 0,64 kg); tras pintar; prueba sobre un retal pintado: 2 kg mín.",
    "N7": "sujeta el imán de cierre M2: roscado hacia arriba en el techo de H3 (M2,5), sin tuerca, con fijador X1; la cara del imán plana",
    "N8": "eje: en un Ø9 (según el fabricante) en la cara de empuje del montante A, z 583; se coloca tras soldar la estructura y las asas, antes de H3 y H4 y de pintar, con la rosca tapada; su cabeza separa la barra 1",
    "N9": "eje: por la arandela y el casquillo N10 hasta N8, apretado contra el casquillo a 5 N·m (la barra gira sobre el casquillo); con fijador X1",
    "N10": "eje: por el Ø10,3 de la barra, entre la arandela de N9 y la cabeza de N8; cortado tras pintar al grueso de la barra pintada + 0,3; la barra gira libre, juego 0,2-0,5",
    "X4": "pega M1 en el montante A tras pintar (imprimar antes el canto del taladro) y cada arandela N6 a su pomo",
}
SUP_SHOP = {"C1": "almacén de ruedas industriales", "C2": "almacén de ruedas industriales", "N1": "almacén de tornillería", "N2": "almacén de tornillería",
            "N3": "almacén de tornillería", "N4": "almacén de tornillería", "N5": "almacén de tornillería", "N6": "almacén de tornillería",
            "R1": "almacén de remaches", "R2": "almacén de remaches", "X1": "ferretería", "X2": "ferretería", "X3": "ferretería", "N11": "almacén de tornillería",
            "M1": "tienda de imanes", "M2": "tienda de imanes", "N7": "almacén de tornillería", "N8": "almacén de tornillería", "N9": "almacén de tornillería", "N10": "almacén de tornillería", "X4": "ferretería"}
SUP_ES = {"C1": "Ruedas Alex, vía Anserjo o distribuidor Alex", "C2": "Ruedas Alex, vía Anserjo o distribuidor Alex",
          "N1": "almacén de tornillería", "N2": "almacén de tornillería", "N3": "almacén de tornillería",
          "N4": "almacén de tornillería", "N5": "almacén de tornillería", "N6": "almacén de tornillería",
          "R1": "Anserjo (Bralo 01019004808 / 01019004810); solo si no hay otro: RS 351-3559 (vástago de acero, apriete 3,2-4,8)",
          "R2": "almacén de remaches (cabeza ancha 4,8 x 14, aluminio/inox)",
          "X1": "ferretería", "X2": "ferretería", "X3": "ferretería", "N11": "almacén de tornillería",
          "M1": "tienda de imanes (imán de cazoleta Ø10 avellanado, ~1,3 kg; supermagnete CSN-10, 5 por 6,40 €)", "M2": "tienda de imanes (imán de cazoleta Ø13 avellanado M2,5, ~3 kg; supermagnete CSN-13, 5 por 7,00 €)",
          "N7": "almacén de tornillería", "N8": "almacén de tornillería", "N9": "almacén de tornillería", "N10": "almacén de tornillería (o retal de tubo de precisión del taller)", "X4": "ferretería"}
RIVET_NOTE = bom.RIVET_NOTE_ES
MAT_ES = {"SHS": "S235JRH (EN 10219-1)", "FB": "S275JR (EN 10025-2)", "CHS": "E235 (EN 10305-3)"}


def hdr(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = F_H; cell.fill = FILL_H; cell.border = BOX; cell.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w


def title(ws, t, sub):
    ws["A1"] = t; ws["A1"].font = F_T
    ws["A2"] = sub; ws["A2"].font = F_S


def put(ws, r, c, v, font=F_N, fmt=None, note=None, fill=None):
    cell = ws.cell(row=r, column=c, value=v)
    cell.font = font; cell.border = BOX; cell.alignment = WRAP
    if fmt:
        cell.number_format = fmt
    if note:
        cell.comment = Comment(note, "E. de Armas")
    if fill:
        cell.fill = fill
    return cell


def make(path, internal):
    wb = Workbook()
    S = bom.summary()
    _y, _m, _d = bom.ISSUE_DATE.split("-")
    _mes = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"][int(_m) - 1]
    sub = f"Carro de banderas 4x4, rev 01, {int(_d)} {_mes} {_y}. Medidas en mm. Azul = dato de entrada (fuente en el comentario); negro = fórmula."

    # ---------------- Lista de corte
    ws = wb.active; ws.title = "Lista de corte"
    title(ws, "LISTA DE CORTE — barra y tubo (rev 01)", sub)
    cols = ["Ref.", "Hoja", "Pieza", "Plano nº", "Perfil", "Material", "Longitud de corte (mm)", "Cant.", "kg/ud", "kg total", "Notas"]
    hdr(ws, 4, cols, [6, 6, 30, 26, 15, 18, 12, 6, 8, 9, 70])
    r0 = 5
    rows = bom.cutlist()
    for k, rr in enumerate(rows):
        r = r0 + k
        ln = CUT_LEN.get(rr["ref"], rr["length"])
        put(ws, r, 1, rr["ref"]); put(ws, r, 2, rr["sheet"]); put(ws, r, 3, rr["es"]); put(ws, r, 4, bom.DRAWINGS[rr["sheet"]])
        put(ws, r, 5, bom.es_sec(rr["section"])); put(ws, r, 6, MAT_ES[rr["section"].split()[0]])
        put(ws, r, 7, ln, F_IN, "0.0", note="Del modelo 3D (STEP rev 01)" + ("; H1: desarrollo 443; se corta 600 para poder curvar y se recorta" if rr["ref"] == "H1" else ""))
        put(ws, r, 8, rr["qty"], F_IN, "0")
        put(ws, r, 9, round(rr.get("model_kg_raw", rr["model_kg"]) / rr["qty"], 6), F_IN, "0.000", note="Masa del modelo 3D por pieza (descontadas ranuras y taladros)")
        put(ws, r, 10, f"=H{r}*I{r}", F_N, "0.00")
        put(ws, r, 11, ES_CUT[rr["ref"]])
    rl = r0 + len(rows) - 1
    rt = rl + 1
    put(ws, rt, 1, "TOTAL barra y tubo", F_B, fill=FILL_TOT)
    for c in range(2, 12):
        put(ws, rt, c, None, fill=FILL_TOT)
    put(ws, rt, 8, f"=SUM(H{r0}:H{rl})", F_B, "0", fill=FILL_TOT)
    put(ws, rt, 10, f"=SUM(J{r0}:J{rl})", F_B, "0.00", fill=FILL_TOT)
    ws.cell(row=rt + 2, column=1, value="Cortes rectos salvo indicación. Tolerancias, soldaduras y orden de montaje: ver planos y notas de fabricación.").font = F_S
    ws.cell(row=rt + 3, column=1, value=FOOT).font = F_S
    ws.freeze_panes = "A5"
    CUT_FIRST, CUT_LAST = r0, rl

    # ---------------- Chapa
    ws2 = wb.create_sheet("Chapa")
    title(ws2, "PIEZAS DE CHAPA — corte láser y plegado (rev 01)", sub)
    hdr(ws2, 4, ["Ref.", "Hoja", "Pieza", "Plano nº", "Material", "Grupo", "Cant.", "Formato (mm)", "kg/ud", "kg total", "Notas"],
        [6, 6, 30, 22, 18, 10, 6, 18, 8, 9, 80])
    srows = bom.sheets(caps=True)
    for k, rr in enumerate(srows):
        r = 5 + k
        put(ws2, r, 1, rr["ref"]); put(ws2, r, 2, rr["sheet"]); put(ws2, r, 3, rr["es"]); put(ws2, r, 4, bom.DRAWINGS.get(rr["sheet"], "CB4-002 a 004") if isinstance(rr["sheet"], int) else "CB4-002 a 004")
        put(ws2, r, 5, bom.es_mat(rr["material"])); put(ws2, r, 6, "aluminio" if "5754" in rr["material"] else "acero")
        put(ws2, r, 7, rr["qty"], F_IN, "0"); put(ws2, r, 8, re.sub(r"(\d)\.(\d)", r"\1,\2", rr["blank"]).replace("(DXF)", "(desarrollo DXF)"), note=("Perfil del DXF (hoja 10), sin plegar" if rr["ref"] == "H3" else "Desarrollo de referencia con radio interior = espesor y K = 0,44 (DXF por pieza, hoja 10); el taller lo ajusta a su deducción de plegado (el STEP muestra las piezas plegadas, con aristas vivas)"))
        put(ws2, r, 9, rr["kg"], F_IN, "0.00", note=("Unos gramos: no se suma" if str(rr["ref"]).startswith("K") else "Masa del modelo 3D x 0,65 (chapa perforada)" if "perforated" in rr["material"] else "Masa del modelo 3D")); put(ws2, r, 10, f"=G{r}*I{r}", F_N, "0.00")
        put(ws2, r, 11, ES_SHEET[rr["ref"]])
    SL = 5 + len(srows) - 1
    ws2.cell(row=SL + 2, column=1, value="Chapa de acero DC01 (EN 10130); H3 de chapa S275JR (EN 10025-2) de 15, perfil cortado sin plegar. Aluminio EN AW-5754 H22; base del estante en chapa perforada de aluminio Rv5-8 de 1,5. Quitar rebabas; radio interior de plegado = espesor.").font = F_S
    ws2.freeze_panes = "A5"

    # ---------------- Comprados
    ws3 = wb.create_sheet("Comprados")
    title(ws3, "PIEZAS COMPRADAS (rev 01)", sub + " Comprar las ruedas antes de taladrar las pletinas portarruedas.")
    hdr(ws3, 4, ["Ref.", "Artículo", "Plano nº", "Norma / código de pedido", "Cant.", "kg/ud", "kg total", "Proveedor", "Notas"],
        [6, 42, 38, 34, 6, 8, 9, 38, 60])
    brows = bom.bought()
    for k, rr in enumerate(brows):
        r = 5 + k
        put(ws3, r, 1, rr["ref"]); put(ws3, r, 2, rr["es"]); put(ws3, r, 3, "CB4-008"); put(ws3, r, 4, bom.ES_CODE.get(rr["code"] or "", rr["code"] or ""))
        put(ws3, r, 5, rr["qty"], F_IN, "0")
        est = rr["ref"] in ("C1", "C2")
        put(ws3, r, 6, rr["unit_kg"], F_IN, "0.000",
            note=("Ficha del fabricante: giratoria con freno 4,10 kg; fija estimada 3,6 (sin ficha de peso)" if est else "Estimado"))
        put(ws3, r, 7, f"=E{r}*F{r}", F_N, "0.000")
        put(ws3, r, 8, (SUP_ES if internal else SUP_SHOP).get(rr["ref"], "")); put(ws3, r, 9, ES_BOUGHT[rr["ref"]].replace("RIVET_NOTE", RIVET_NOTE))
    BL = 5 + len(brows) - 1
    if internal:
        ws3.cell(row=BL + 2, column=1, value="Fichas: rueda giratoria con freno " + bom.CASTER["url"] + "  — rueda fija 4-0925: ficha en el distribuidor (placa 175 x 140, taladros 140 x 105 Ø10, 294 de alto, 200 kg)").font = F_S
    ws3.freeze_panes = "A5"

    # ---------------- Material en barra
    ws4 = wb.create_sheet("Material en barra")
    title(ws4, "MATERIAL EN BARRA — pedido en barras de 6 m (rev 01)", sub)
    hdr(ws4, 4, ["Perfil", "Material", "Piezas", "Metros netos", "Barras de 6 m", "kg/m", "kg netos", "Compra sugerida"], [16, 20, 8, 12, 12, 8, 10, 24])
    stock = bom.nest()
    cl = "'Lista de corte'"
    for k, st in enumerate(stock):
        r = 5 + k
        put(ws4, r, 1, bom.es_sec(st["section"])); put(ws4, r, 2, MAT_ES[st["section"].split()[0]])
        put(ws4, r, 3, f"=SUMIF({cl}!$E${CUT_FIRST}:$E${CUT_LAST},A{r},{cl}!$H${CUT_FIRST}:$H${CUT_LAST})", F_LINK, "0")
        put(ws4, r, 4, f"=SUMPRODUCT(({cl}!$E${CUT_FIRST}:$E${CUT_LAST}=A{r})*{cl}!$G${CUT_FIRST}:$G${CUT_LAST}*{cl}!$H${CUT_FIRST}:$H${CUT_LAST})/1000", F_LINK, "0.00")
        put(ws4, r, 5, st["bars6m"], F_IN, "0", note="Anidado por orden de longitud (de la más larga a la más corta) en barras de 6.000, con 3 mm de corte y 20 mm de recorte de punta por barra")
        put(ws4, r, 6, round(bom.SECTION[st["section"]], 3), F_IN, "0.000", note="Peso teórico del perfil, acero 7,85")
        put(ws4, r, 7, f"=D{r}*F{r}", F_N, "0.00")
        put(ws4, r, 8, st["buy"].replace("cut length", "recorte de").replace(" m", " m").replace("x 6 m", "barra(s) de 6 m").replace(".", ",") + (" (solo si B4 no se corta en láser: 180x6 cortada a 175)" if st["section"] == "FB 175x6" else ""))
    STL = 5 + len(stock) - 1
    ws4.cell(row=STL + 2, column=1, value="Metros netos sin recortes. Perfiles de poco uso: pedir un recorte (o usar retales del taller) en vez de una barra entera.").font = F_S

    # ---------------- Pesos
    ws5 = wb.create_sheet("Pesos")
    title(ws5, "PESOS (rev 01)", sub)
    hdr(ws5, 4, ["Concepto", "Hoja", "kg", "Nota"], [34, 8, 10, 70])
    names = {2: "Base", 3: "Estructura y barandillas", 4: "Barras divisorias", 5: "Estante de geles", 6: "Largueros superiores y bandeja (sin acero; largueros en la hoja 3)", 7: "Asas y barra de retención"}
    r = 5
    for n, t in names.items():
        put(ws5, r, 1, t); put(ws5, r, 2, n)
        put(ws5, r, 3, f"=SUMIF({cl}!$B${CUT_FIRST}:$B${CUT_LAST},B{r},{cl}!$J${CUT_FIRST}:$J${CUT_LAST})+SUMIFS(Chapa!$J$5:$J${SL},Chapa!$B$5:$B${SL},B{r},Chapa!$F$5:$F${SL},\"acero\")", F_LINK, "0.00")
        put(ws5, r, 4, "barra y tubo + chapa de acero")
        r += 1
    steel_end = r - 1
    put(ws5, r, 1, "Acero, total", F_B); put(ws5, r, 2, None); put(ws5, r, 3, f"=SUM(C5:C{steel_end})", F_B, "0.00"); put(ws5, r, 4, "")
    R_ST = r; r += 1
    put(ws5, r, 1, "Aluminio (bandeja superior + base del estante)"); put(ws5, r, 2, "5-6")
    put(ws5, r, 3, f"=SUMIFS(Chapa!$J$5:$J${SL},Chapa!$F$5:$F${SL},\"aluminio\")", F_LINK, "0.00"); put(ws5, r, 4, ""); R_AL = r; r += 1
    put(ws5, r, 1, "Ruedas (4)"); put(ws5, r, 2, None)
    put(ws5, r, 3, "=SUMIF(Comprados!$A$5:$A$%d,\"C*\",Comprados!$G$5:$G$%d)" % (BL, BL), F_LINK, "0.00"); put(ws5, r, 4, "giratoria con freno: ficha del fabricante; fija: estimada"); R_C = r; r += 1
    put(ws5, r, 1, "Tornillería, remaches"); put(ws5, r, 2, None)
    put(ws5, r, 3, f"=SUM(Comprados!$G$5:$G${BL})-C{R_C}", F_LINK, "0.00"); put(ws5, r, 4, ""); R_F = r; r += 1
    put(ws5, r, 1, "Superficie a pintar (m²)"); put(ws5, r, 2, None); put(ws5, r, 3, round(S["powder_m2"], 2), F_IN, "0.00", note="Calculada de los perfiles y la chapa (caras exteriores)")
    put(ws5, r, 4, "acero, caras exteriores"); R_M2 = r; r += 1
    put(ws5, r, 1, "Superficie a pintar, aluminio (m²)"); put(ws5, r, 2, None); put(ws5, r, 3, round(S["alu_m2"], 2), F_IN, "0.00", note="Las dos caras de la bandeja superior y de la base perforada (superficie neta)")
    put(ws5, r, 4, "aluminio, dos caras"); R_AM2 = r; r += 1
    put(ws5, r, 1, "Pintura en polvo (kg en pieza)"); put(ws5, r, 2, None); put(ws5, r, 3, 0.135, F_IN, "0.000", note="80 µm nominal (≈ 90 de media en pieza) x 1,5 g/cm³ = 0,135 kg/m²")
    put(ws5, r, 4, "kg por m² de película"); R_PK = r; r += 1
    put(ws5, r, 1, "Pintura en polvo, total"); put(ws5, r, 2, None); put(ws5, r, 3, f"=(C{R_M2}+C{R_AM2})*C{R_PK}", F_N, "0.00"); put(ws5, r, 4, ""); R_P = r; r += 1
    put(ws5, r, 1, "PESO EN VACÍO, CON RUEDAS", F_B, fill=FILL_TOT); put(ws5, r, 2, None, fill=FILL_TOT)
    put(ws5, r, 3, f"=C{R_ST}+C{R_AL}+C{R_C}+C{R_F}+C{R_P}", F_B, "0.0", fill=FILL_TOT); put(ws5, r, 4, "", fill=FILL_TOT)
    r += 2
    ws5.cell(row=r, column=1, value=f"Carga de cálculo {bom.PAYLOAD_RATED} kg en suelo liso (la limitan las ruedas, de {bom.summary()['caster_rating']} kg cada una).").font = F_S

    # ---------------- Coste (internal only)
    if internal:
        ws6 = wb.create_sheet("Coste")
        title(ws6, "COSTE DE MATERIAL Y COMPRAS — interno, NO enviar al taller", "Precios con IVA, 8 nov 2026. Azul = precio de entrada; 'est.' = estimado sin fuente publicada. Soldadura, montaje y mano de obra: los presupuesta el taller (el corte láser y el plegado de chapa están estimados aquí).")
        hdr(ws6, 4, ["Concepto", "Cantidad", "Unidad", "€/unidad", "€", "Fuente"], [40, 10, 8, 10, 11, 70])
        r = 5
        for k, st in enumerate(stock):
            put(ws6, r, 1, f"Barra {st['section']} ({st['buy']})"); put(ws6, r, 2, st["buy_m"], F_IN, "0.00", note="Metros comprados (barras enteras o recorte), no netos"); put(ws6, r, 3, "m")
            conf = st["section"] in bom.PRICE_CONFIRMED
            put(ws6, r, 4, bom.PRICE_M[st["section"]], F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00")
            put(ws6, r, 6, "Obramat, leído 3 nov 2026" if conf else "est. (almacén de hierros; sin precio publicado)")
            r += 1
        for k, rr in enumerate(srows):
            if rr["ref"] in bom.SHEET_EUR_FIXED:     # cold check 5: a tiny thick part is a minimum charge, not a rate per kg
                put(ws6, r, 1, f"Chapa {rr['ref']} {rr['es']}"); put(ws6, r, 2, 1, F_IN, "0"); put(ws6, r, 3, "lote")
                put(ws6, r, 4, bom.SHEET_EUR_FIXED[rr["ref"]], F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00")
                put(ws6, r, 6, "est. cargo mínimo del corte (1 pieza, chapa de 15)")
                r += 1; continue
            put(ws6, r, 1, f"Chapa {rr['ref']} {rr['es']}"); put(ws6, r, 2, f"=Chapa!J{5 + k}", F_LINK, "0.00"); put(ws6, r, 3, "kg")
            put(ws6, r, 4, bom.sheet_rate(rr["material"]), F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00")
            put(ws6, r, 6, "est. chapa perforada 1000 x 2000 (~100 €, da dos bases) + corte" if "perforated" in rr["material"] else "est. corte láser + plegado por kg de pieza (sin tarifa publicada en Barcelona)")
            r += 1
        for k, rr in enumerate(brows):
            put(ws6, r, 1, f"{rr['ref']} {rr['es']}"); put(ws6, r, 2, f"=Comprados!E{5 + k}", F_LINK, "0"); put(ws6, r, 3, "ud")
            put(ws6, r, 4, rr["unit_eur"], F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00")
            src = {"C1": "est.: Alex 4-0926 sin precio en línea (pedir a Anserjo); referencia: giratoria neumática 260 sin freno de otra marca 59,40 € con IVA",
                   "C2": "est.: Alex 4-0925 sin precio en línea; referencia: la fija 4-0923 (llanta de poliamida) 76,36 € con IVA en un distribuidor",
                   "R1": "RS 351-3559: 21,89 €/100 con IVA (vástago acero); Al/inox est.", "X1": "est. (fijador de roscas de fuerza media, 10 ml, ferretería)"}.get(rr["ref"], "est. (tornillería, precio de almacén)")
            put(ws6, r, 6, src)
            r += 1
        put(ws6, r, 1, "Pintura en polvo (granallado + poliéster)"); put(ws6, r, 2, f"=Pesos!C{R_M2}", F_LINK, "0.00"); put(ws6, r, 3, "m²")
        put(ws6, r, 4, bom.POWDER_EUR_M2, F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00"); put(ws6, r, 6, "est.")
        r += 1
        put(ws6, r, 1, "Pintura piezas de aluminio (conversión + poliéster)"); put(ws6, r, 2, round(bom.pan_area(), 2), F_IN, "0.00", note="Las dos caras de la bandeja superior y de la base perforada (la perforada se cobra por su contorno)")
        put(ws6, r, 3, "m²"); put(ws6, r, 4, bom.POWDER_EUR_M2, F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00"); put(ws6, r, 6, "est.")
        last = r; r += 1
        put(ws6, r, 1, "TOTAL MATERIAL, COMPRAS Y PINTURA", F_B, fill=FILL_TOT)
        for c in (2, 3, 4, 6):
            put(ws6, r, c, None, fill=FILL_TOT)
        put(ws6, r, 5, f"=SUM(E5:E{last})", F_B, "#,##0.00", fill=FILL_TOT)
        r += 2
        # Edo 6 Nov: set B (200 mm casters) dropped with the pneumatic casters
        # Edo 5 Nov: primer wanted as a priced option
        put(ws6, r, 1, "OPCIONAL (no sumado): imprimación epoxi en polvo rica en zinc bajo el acabado (solo acero, 60-80 µm)", F_B); r += 1
        put(ws6, r, 1, "Imprimación, superficie de acero"); put(ws6, r, 2, round(S["powder_m2"], 2), F_IN, "0.00"); put(ws6, r, 3, "m²")
        put(ws6, r, 4, 9.0, F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00"); put(ws6, r, 6, "est. (+40-80 € según taller; +0,6 kg)"); r += 2
        put(ws6, r, 1, "MANO DE OBRA (no sumada; la presupuesta el taller): 38,5 h (revisión 02) a 53 h (revisión 03) para 1 carro, más ~5 h de pintura; 26-30 h cada uno en una tanda de 3 (estimaciones de encargado)", F_B); r += 1
        put(ws6, r, 1, "1 carro a 35-60 €/h (estimación alta)"); put(ws6, r, 2, 53, F_IN, "0.0"); put(ws6, r, 3, "h"); put(ws6, r, 4, 47.5, F_IN, "0.00"); put(ws6, r, 5, f"=B{r}*D{r}", F_N, "0.00"); put(ws6, r, 6, "est. (1.350-2.400 € con 38,5 h; 1.850-3.200 € con 53 h)")
    for w in wb.worksheets:
        w.sheet_view.zoomScale = 110
        w.page_setup.orientation = "landscape"; w.page_setup.paperSize = 9; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0   # review 03: A4, fit to width
        w.sheet_properties.pageSetUpPr.fitToPage = True
        w.oddHeader.center.text = f"CB4-013 Rev. {bom.ISSUE} — {bom.STATUS_ES.lower()}" if not internal else "Coste interno — no se envía"
        w.oddFooter.right.text = "Página &P de &N"
    # ---------------- Documentos (register)
    wd = wb.create_sheet("Documentos", 0)
    title(wd, f"REGISTRO DE DOCUMENTOS — Carro de banderas 4x4, Rev. {bom.ISSUE} ({bom.STATUS_ES.lower()})", f"Edición {bom.ISSUE}, {bom.ISSUE_DATE}. Trabajar siempre con la última revisión de cada documento; cualquier cambio sube la revisión y se comunica por escrito.")
    hdr(wd, 4, ["Nº", "Documento", "Archivo", "Formato", "Rev.", "Fecha", "Estado"], [18, 52, 52, 12, 6, 12, 18])
    r = 5
    for num, docn, fil, fmt in bom.DOCS:
        for c, v in enumerate([num, docn, fil, fmt, bom.ISSUE, bom.ISSUE_DATE, bom.STATUS_ES.lower()], 1):
            put(wd, r, c, v)
        r += 1
    r += 1
    hdr(wd, r, ["Hoja", "Plano nº", "Título", "", "", "", ""], None); r += 1
    for n_, d_ in bom.DRAWINGS.items():
        put(wd, r, 1, n_); put(wd, r, 2, d_); put(wd, r, 3, bom.SHEET_TITLES_ES[n_]); r += 1
    wd.cell(row=r + 1, column=1, value=FOOT).font = F_S
    wd.sheet_view.zoomScale = 110
    wd.page_setup.orientation = "landscape"; wd.page_setup.paperSize = 9; wd.page_setup.fitToWidth = 1; wd.page_setup.fitToHeight = 0
    wd.sheet_properties.pageSetUpPr.fitToPage = True
    wd.oddHeader.center.text = f"CB4-013 Rev. {bom.ISSUE} — {bom.STATUS_ES.lower()}" if not internal else "Coste interno — no se envía"
    wd.oddFooter.right.text = "Página &P de &N"
    wb.save(path)


if __name__ == "__main__":
    make("/home/claude/cart/production_rev01/carro_4x4_lista_corte_rev01.xlsx", internal=False)
    make("/home/claude/cart/production_rev01/carro_4x4_coste_interno_rev01.xlsx", internal=True)
    print("ok")
