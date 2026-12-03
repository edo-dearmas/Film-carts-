"""Spanish shop drawings (Issue 01). Hooks matplotlib text after the shop-hygiene filter (shopclean):
- ES_MODE=extract : log every drawn string (whitespace-normalised) with the sheet it came from; nothing translated.
- ES_MODE=apply   : replace each string by its Spanish version from es_dict.json (exact match on the normalised
                    English); long paragraphs are re-wrapped to the original line width; decimal points become commas
                    (bolt grade 8.8 kept); anything with English words and no translation is logged to es_missing.jsonl.
- ES_MODE=off     : English, as rev AD.
"""
import json, os, re, textwrap
import matplotlib.text as mtext
import shopclean

HERE = os.path.dirname(os.path.abspath(__file__))
MODE = os.environ.get("ES_MODE", "apply")
DICT_PATH = os.path.join(HERE, "es_dict.json")
LOG = os.path.join(HERE, "es_strings.jsonl")
MISS = os.path.join(HERE, "es_missing.jsonl")
DICT = json.load(open(DICT_PATH)) if os.path.exists(DICT_PATH) else {}


def norm(s):
    return " ".join(s.split())


_DEC = re.compile(r"(?<![\d.,_])(\d+)\.(\d+)(?!\d)(?!\.\d)")   # after Ø, x, R, a= too; a sentence full stop may follow; not inside file names (_)


def comma(s):
    """decimal point -> comma, except the bolt grade 8.8 and the EN 10204 certificate type (2.2 / 3.1)."""
    def f(m):
        pre = s[max(0, m.start() - 14):m.start()]
        if (m.group(0) == "8.8" and re.search(r"(M\d+x\d+|clase|grade|calidad)\s*$", pre)) or "10204" in pre:   # bolt grade 8.8, not a number
            return m.group(0)
        return f"{m.group(1)},{m.group(2)}"
    s = re.sub(r"(\d(?:/\d+)?) in\b", "\\1″", s)      # review 02: inches as ″, never "in"
    return _DEC.sub(f, s)


# review 03: cross-references by sheet number (the nicknames were not sheet titles); radii never written "R1" (R1/R2 are rivets)
POST = [
    (re.compile(r"hoja\s+de\s+(?:barras\s+)?divisor(?:es|ias)"), "hoja 4"),
    (re.compile(r"hoja\s+de\s+(?:la\s+)?estructura"), "hoja 3"),
    (re.compile(r"hoja\s+de\s+la\s+bandeja\s+superior"), "hoja 6"),
    (re.compile(r"hoja\s+de\s+la\s+base"), "hoja 2"),
    (re.compile(r"hoja\s+de\s+geles"), "hoja 5"),
    (re.compile(r"\b([Cc])antos R1\b"), r"\1antos matados a radio 1"),
    (re.compile(r"cantos sin rebabas, R1\b"), "cantos sin rebabas y matados (radio 1)"),
    (re.compile(r"\(base, nota (\d+)\)"), r"(hoja 2, nota \1)"),
]


def post(s):
    for a, b in POST:
        s = a.sub(b, s)
    return s


VALUES_C = {norm(comma(v)) for v in DICT.values()}


def clean(s):
    for a, b in shopclean.CLEAN:
        s = re.sub(a, b, s)
    return s


def _is_paragraph(orig):
    lines = orig.split("\n")
    return len(lines) >= 3 or max(len(l) for l in lines) >= 110


SHRINK_MIN = float(os.environ.get("ES_SHRINK_MIN", "0.88"))
LAST_SHRINK = [1.0]
FLOOR_PT = 5.6


def translate(s):
    LAST_SHRINK[0] = 1.0
    c = clean(s)
    if os.environ.get("ES_NATIVE") == "1":          # sheets written in Spanish at the source: decimal commas only
        return post(comma(c)) if MODE == "apply" else c
    k = norm(c)
    if not re.search(r"[A-Za-z]{2,}", k):
        if MODE == "apply":
            m_ = re.fullmatch(r"([\d.]+) c/l", k)
            if m_:                                   # dimension labels: "63.5 c/l" (to a centre line), "355 c/l" (between centre lines)
                c = f"{m_.group(1)} {'entre ejes' if float(m_.group(1)) >= 100 else 'a eje'}"
            c = c.replace(" c/c", " entre ejes")
            return comma(c)
        return c
    if MODE == "extract":
        with open(LOG, "a") as f:
            f.write(json.dumps({"sheet": os.environ.get("ES_SHEET", "?"), "en": k, "raw": c}, ensure_ascii=False) + "\n")
        return c
    if MODE != "apply":
        return c
    if k in DICT:
        es = post(DICT[k])
        r = len(norm(es)) / max(1, len(k))
        shrink = max(SHRINK_MIN, min(1.0, (1.0 / r) ** 0.5)) if r > 1.04 else 1.0     # Spanish runs ~15-25 % longer: keep the block size
        LAST_SHRINK[0] = shrink
        if "\n" in c:                        # keep the original's width: wrap every long line, with a hanging indent
            w = int(max(len(l) for l in c.split("\n")) / shrink)
            out = []
            for line in es.split("\n"):
                if len(line) <= w * 1.02:
                    out.append(line); continue
                lead = re.match(r"\s*(•\s|\d+\.\s|\d+\)\s)?", line).group(0)
                ind = " " * min(len(lead), 6) if lead.strip() else ("    " if line.startswith("    ") else "")
                out.extend(textwrap.wrap(line, w, subsequent_indent=ind or ("    " if _is_paragraph(c) and any(l.startswith("    ") for l in c.split("\n")[1:]) else "")))
            es = "\n".join(out)
        return comma(es)
    if norm(comma(k)) in VALUES_C:
        return c
    with open(MISS, "a") as f:
        f.write(json.dumps({"sheet": os.environ.get("ES_SHEET", "?"), "en": k}, ensure_ascii=False) + "\n")
    return c


_prev = mtext.Text.set_text


_FNAME = re.compile(r"\w*\dx\d[\w\-,]*\.(?:pdf|xlsx|step|zip|dxf)\b|carro_4x4|_rev\d\d\.dxf")


def _set_text(self, s):
    if isinstance(s, str) and s:
        s = translate(s)
        if _FNAME.search(s):
            self.set_fontfeatures(["-calt"])     # review 03: no contextual "×" inside a file name
            self._es_nocalt = True
        if LAST_SHRINK[0] < 1.0 and not getattr(self, "_es_done", False):
            self._es_shrink = LAST_SHRINK[0]
    return _prev(self, s)


_draw = mtext.Text.draw


def _text_draw(self, renderer):
    if getattr(self, "_es_nocalt", False):
        self.set_fontfeatures(["-calt"])         # cold check 12: a Text built by fig.text resets its features after set_text
    k = getattr(self, "_es_shrink", None)
    if k and not getattr(self, "_es_done", False):
        self._es_done = True
        fs_ = self.get_fontsize()
        self.set_fontsize(max(min(fs_, FLOOR_PT), fs_ * k))          # never shrink below FLOOR_PT (5.2 pt printed at 93 %)
    return _draw(self, renderer)


mtext.Text.set_text = _set_text
mtext.Text.draw = _text_draw
