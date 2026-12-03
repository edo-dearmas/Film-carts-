import re, subprocess, openpyxl, zipfile, json
D = "/home/claude/cart/production_rev01/"
PROV = re.compile(r"\boriginal\b|r[ée]plica|cat[áa]log|\bfotos?\b|\bphotos?\b|carro de referencia|reference cart|\bEdo\b|gaffer|measured from|"
                  r"backstage|grip house|studio carts|matthews|kupo|rosco|\blee\b|cinefoil|sprinter|transit|\bmaster\b|anserjo|obramat|w[üu]rth|rodavigo|bralo|https?://|"
                  r"\bexcel\b|vosotros|\b\w+(áis|éis)\b|\bos\b", re.I)
BRAND = re.compile(r"\bAlex\b|Blickle", re.I)
ENG = re.compile(r"\b(the|and|with|from|between|under|above|which|should|must|each|both)\b", re.I)
hits, eng = [], []
pdf = subprocess.run(["pdftotext", "-layout", D + "shop/carro_4x4_planos_rev01.pdf", "-"], capture_output=True, text=True).stdout
for i, pg in enumerate(pdf.split("\f"), 1):
    for m in PROV.finditer(pg): hits.append((f"planos p{i}", m.group(0)))
    for m in BRAND.finditer(pg):
        if i != 8: hits.append((f"planos p{i} brand", m.group(0)))
    e = [m.group(0) for m in ENG.finditer(pg)]
    if e: eng.append((i, len(e), sorted(set(x.lower() for x in e))[:8]))
for f in ("carro_4x4_notas_fabricacion_rev01.pdf", "carro_4x4_registro_control_rev01.pdf"):
    t = subprocess.run(["pdftotext", "-layout", D + "shop/" + f, "-"], capture_output=True, text=True).stdout
    for m in list(PROV.finditer(t)) + list(BRAND.finditer(t)): hits.append((f, m.group(0)))
wb = openpyxl.load_workbook(D + "shop/carro_4x4_lista_corte_rev01.xlsx")
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            for t in (str(c.value) if c.value is not None else "", c.comment.text if c.comment else ""):
                for m in PROV.finditer(t): hits.append((f"xlsx {ws.title}!{c.coordinate}", m.group(0)))
                if ws.title != "Comprados":
                    for m in BRAND.finditer(t): hits.append((f"xlsx brand {ws.title}!{c.coordinate}", m.group(0)))
st = open(D + "shop/carro_4x4_rev01.step", errors="ignore").read()
for m in list(PROV.finditer(st)) + list(BRAND.finditer(st)): hits.append(("step", m.group(0)))
with zipfile.ZipFile(D + "shop/carro_4x4_dxf_rev01.zip") as z:
    for n in z.namelist():
        t = z.read(n).decode("latin-1")
        for m in list(PROV.finditer(n + t)) + list(BRAND.finditer(n + t)): hits.append(("dxf " + n, m.group(0)))
em = open(D + "solicitud_presupuesto_rev01.md").read()
for m in list(PROV.finditer(em)) + list(BRAND.finditer(em)): hits.append(("emails", m.group(0)))
# review 03: file properties carry the author and no tool names
TOOLS = re.compile(r"openpyxl|libreoffice|appName=|ezdxf|reportlab|pypdf|matplotlib|cadquery|python|unknown author|\(unspecified\)|en-US", re.I)
for f in ("carro_4x4_planos_rev01.pdf", "carro_4x4_notas_fabricacion_rev01.pdf", "carro_4x4_registro_control_rev01.pdf"):
    info = subprocess.run(["pdfinfo", D + "shop/" + f], capture_output=True, text=True).stdout
    for m in TOOLS.finditer(info): hits.append((f + " properties", m.group(0)))
with zipfile.ZipFile(D + "shop/carro_4x4_lista_corte_rev01.xlsx") as z:
    for n in z.namelist():
        if n.endswith(".xml") or n.endswith(".rels"):
            for m in TOOLS.finditer(z.read(n).decode("utf8", "ignore")): hits.append(("xlsx " + n, m.group(0)))
with zipfile.ZipFile(D + "shop/carro_4x4_dxf_rev01.zip") as z:
    for n in z.namelist():
        for m in TOOLS.finditer(z.read(n).decode("latin-1")): hits.append(("dxf properties " + n, m.group(0)))
for m in TOOLS.finditer(open(D + "shop/carro_4x4_rev01.step", errors="ignore").read(4000)): hits.append(("step header", m.group(0)))
print("HITS", len(hits)); [print(h) for h in hits[:40]]
print("English-word pages:", eng)
