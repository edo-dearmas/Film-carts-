"""merge the translation batches (tr/es_*.json) + manual fixes (tr/es_fix.json) into es_dict.json"""
import json, glob, os
H = os.path.dirname(os.path.abspath(__file__))
D = {}
for f in sorted(glob.glob(os.path.join(H, "es_[A-Z].json"))):
    D.update(json.load(open(f)))
au = os.path.join(H, "es_auto.json")
if os.path.exists(au):
    D.update(json.load(open(au)))
fx = os.path.join(H, "es_fix.json")
if os.path.exists(fx):
    D.update(json.load(open(fx)))
json.dump(D, open(os.path.join(H, "..", "es_dict.json"), "w"), ensure_ascii=False, indent=0)
print("es_dict entries:", len(D))
