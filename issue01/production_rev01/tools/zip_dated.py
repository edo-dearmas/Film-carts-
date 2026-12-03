"""re-check 12b: the package zip, its entries dated with the issue (not the build time)."""
import os, sys, zipfile
sys.path.insert(0, "/home/claude/cart/production_rev01")
import bom
D = "/home/claude/cart/production_rev01/"
dt = tuple(int(v) for v in bom.ISSUE_DATE.split("-")) + (0, 0, 0)
out = D + "carro_4x4_paquete_produccion_rev01.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(D + "shop")):
        zi = zipfile.ZipInfo(f, date_time=dt); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
        z.writestr(zi, open(D + "shop/" + f, "rb").read())
print("zip", len(zipfile.ZipFile(out).namelist()), "files")
