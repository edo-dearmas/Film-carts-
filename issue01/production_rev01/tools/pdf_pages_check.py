"""Merged drawing set checks (cold checks 7 and 8).
1. Every page of the merged PDF carries its sheet's text (pypdf once mixed objects between readers): word count >= 95 % of the source, no pdftotext errors.
2. No sheet text lands on or under the title strip: each source word's bottom, mapped through merge_set's transform, must sit >= 1 mm above the strip."""
import re, subprocess, sys
sys.path.insert(0, "/home/claude/cart/production_rev01")
from merge_set import ORDER, D, WMM, MARGIN, STRIP
M = "/home/claude/cart/production_rev01/carro_4x4_planos_rev01.pdf"
bad = []
for n, f in enumerate(ORDER, 1):
    src = D + f"{f}_sheet_rev01.pdf"
    a = subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), M, "-"], capture_output=True, text=True)
    b = subprocess.run(["pdftotext", src, "-"], capture_output=True, text=True)
    wa, wb = len(a.stdout.split()), len(b.stdout.split())
    if wa < 0.95 * wb or "Error" in a.stderr:
        bad.append((n, f, "text", wa, wb, a.stderr.strip()[:80]))
    # strip test: same transform as merge_set
    h = subprocess.run(["pdftotext", "-bbox", src, "-"], capture_output=True, text=True).stdout
    pw, ph = map(float, re.search(r'<page width="([\d.]+)" height="([\d.]+)"', h).groups())
    mm = pw / WMM; crop = 0.010
    aw, ah = pw - 2 * MARGIN * mm, ph - (2 * MARGIN + STRIP) * mm - 1.0 * mm
    k = min(aw / pw, ah / (ph * (1 - crop)))
    ty = (MARGIN + STRIP) * mm - ph * crop * k
    top = (MARGIN + STRIP + 1.0) * mm
    low = []
    for m in re.finditer(r'<word xMin="[\d.]+" yMin="[\d.]+" xMax="[\d.]+" yMax="([\d.]+)">([^<]*)</word>', h):
        yb = (ph - float(m.group(1))) * k + ty
        if yb < top:
            low.append(m.group(2))
    if low:
        bad.append((n, f, "strip", len(low), " ".join(low[:8])))
print("merged pages check:", "OK" if not bad else bad)
sys.exit(1 if bad else 0)
