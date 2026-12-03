"""review 03: the shop files' properties carry the author and the language and no tool names.
Run after the workbooks are recalculated and the PDFs are built, before the files are copied to shop/."""
import os, re, sys, zipfile, shutil
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject
D = "/home/claude/cart/production_rev01"
sys.path.insert(0, D)
import bom
AUTH = "Edoardo de Armas"
ISO = bom.ISSUE_DATE                                   # every file dated with the issue, like the documents
PDFDATE = "D:" + ISO.replace("-", "") + "000000"


def pdf(name, title, subject):
    p = os.path.join(D, name); r = PdfReader(p); w = PdfWriter(); w.append(r)
    w.add_metadata({"/Title": title, "/Author": AUTH, "/Subject": subject, "/Creator": AUTH, "/Producer": AUTH, "/Keywords": "",
                    "/CreationDate": PDFDATE, "/ModDate": PDFDATE})
    w._root_object.update({NameObject("/Lang"): TextStringObject("es-ES")})
    tmp = p + ".tmp"
    with open(tmp, "wb") as f:
        w.write(f)
    assert len(PdfReader(tmp).pages) == len(r.pages)
    os.replace(tmp, p)


def xlsx(name, title):
    p = os.path.join(D, name); tmp = p + ".tmp"
    zin = zipfile.ZipFile(p); zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data = zin.read(it.filename)
        if it.filename == "docProps/core.xml":          # written from scratch: the source may be LibreOffice or openpyxl style
            from xml.sax.saxutils import escape as _esc
            data = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                    '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                    'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
                    'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                    f'<dc:title>{_esc(title)}</dc:title><dc:creator>{AUTH}</dc:creator><cp:lastModifiedBy>{AUTH}</cp:lastModifiedBy>'
                    '<dc:language>es-ES</dc:language>'
                    f'<dcterms:created xsi:type="dcterms:W3CDTF">{ISO}T00:00:00Z</dcterms:created>'
                    f'<dcterms:modified xsi:type="dcterms:W3CDTF">{ISO}T00:00:00Z</dcterms:modified>'
                    '</cp:coreProperties>').encode("utf8")
        elif it.filename == "docProps/app.xml":
            t = data.decode("utf8")
            t = re.sub(r"<Application>[^<]*</Application>", "<Application></Application>", t)
            t = re.sub(r"<AppVersion>[^<]*</AppVersion>", "", t)
            data = t.encode("utf8")
        elif it.filename == "xl/workbook.xml":           # cold check 12: no spreadsheet-program traces
            t = data.decode("utf8")
            t = re.sub(r"<fileVersion[^>]*/>", "", t)
            t = re.sub(r"<extLst>.*?</extLst>", "", t, flags=re.S)
            data = t.encode("utf8")
        elif re.match(r"xl/comments\d*\.xml", it.filename):
            data = re.sub(r"<author>[^<]*</author>", f"<author>{AUTH}</author>", data.decode("utf8")).encode("utf8")
        it.date_time = tuple(int(v) for v in ISO.split("-")) + (0, 0, 0)     # re-check 12b: parts dated with the issue
        zout.writestr(it, data)
    zout.close(); zin.close(); os.replace(tmp, p)


R = bom.ISSUE
pdf("carro_4x4_planos_rev01.pdf", f"Carro de banderas 4x4 — planos CB4-001 a CB4-010, Rev. {R}", f"Planos de fabricación, {bom.STATUS_ES.lower()}")
pdf("carro_4x4_notas_fabricacion_rev01.pdf", f"Carro de banderas 4x4 — notas de fabricación CB4-011, Rev. {R}", f"Notas de fabricación, {bom.STATUS_ES.lower()}")
pdf("carro_4x4_registro_control_rev01.pdf", f"Carro de banderas 4x4 — registro de control CB4-012, Rev. {R}", "Registro de control")
xlsx("carro_4x4_lista_corte_rev01.xlsx", f"Carro de banderas 4x4 — CB4-013, Rev. {R}")
xlsx("carro_4x4_coste_interno_rev01.xlsx", "Carro de banderas 4x4 — coste interno")
print("meta ok")
