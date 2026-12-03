"""Strings whose only change is their numbers (a model dimension changed): reuse the Spanish of the old string,
swapping the numbers in order. Reads es_missing.jsonl, writes tr/es_auto.json (merged by merge.py, before es_fix)."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..")
NUM = re.compile(r"\d+(?:\.\d+)?")
D = {}
for f in sorted(os.listdir(H)):
    if re.fullmatch(r"es_[A-Z]\.json", f):
        D.update(json.load(open(os.path.join(H, f))))
fx = os.path.join(H, "es_fix.json")
FIX = json.load(open(fx)) if os.path.exists(fx) else {}
D.update(FIX)
skel = {}
for k in D:
    skel.setdefault(NUM.sub("#", k), []).append(k)
out_p = os.path.join(H, "es_auto.json")
AUTO = json.load(open(out_p)) if os.path.exists(out_p) else {}
miss = []
if os.path.exists(os.path.join(R, "es_missing.jsonl")):
    miss = sorted({json.loads(l)["en"] for l in open(os.path.join(R, "es_missing.jsonl"))})
done, left = 0, []
for new in miss:
    cands = skel.get(NUM.sub("#", new), [])
    if not cands:
        left.append(new); continue
    old = cands[0]
    on, nn = NUM.findall(old), NUM.findall(new)
    es = D[old]
    pairs = [(a, b) for a, b in zip(on, nn) if a != b]
    ok = True
    for a, b in pairs:                       # every changed number must appear in the Spanish so it can be swapped
        if not re.search(r"(?<![\d.])" + re.escape(a) + r"(?![\d])", es):
            ok = False
    if not ok:
        left.append(new); continue
    tmp = es
    for i, (a, b) in enumerate(pairs):
        tmp = re.sub(r"(?<![\d.])" + re.escape(a) + r"(?!\d)", f"\x00{i}\x00", tmp)
    for i, (a, b) in enumerate(pairs):
        tmp = tmp.replace(f"\x00{i}\x00", b)
    AUTO[new] = tmp; done += 1
json.dump(AUTO, open(out_p, "w"), ensure_ascii=False, indent=0)
print("auto-mapped", done, "left", len(left))
for l in left:
    print("  LEFT:", l[:160])
