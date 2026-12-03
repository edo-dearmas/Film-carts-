"""Shop-facing text filter: patches matplotlib so every string drawn on a sheet passes through CLEAN.
No cart makers, gel makers, van makers or caster makers appear on drawings sent to the fabricator."""
import re
import matplotlib.text as mtext

CLEAN = [
    (r"Backstage's drawings or photos", "the reference drawings or photos"),
    (r"Backstage's drawings", "the reference drawings"),
    (r"Backstage", "reference"),
    (r", after the Grip House Mini 4x4 Cart Basic", ""),
    (r", after the Grip House cart", ""),
    (r"E, after the Grip House cart", "E"),
    (r"Grip House pattern", "Edo's pattern"),
    (r"Grip House", "reference"),
    (r"Blickle VWPP 250 / Alex 10ZV250", "per BOM items C1 / C2"),
    (r"Blickle VWPP 250", "caster C1"),
    (r"Alex 10ZV250", "caster C2"),
    (r"Rosco 1 in diffusion", "1 in-core diffusion"),
    (r"Lee / e-colour 2 in-core colour", "2 in-core colour"),
    (r"Lee 216/250 2 in-core diffusion", "2 in-core heavy diffusion"),
    (r"Cinefoil 48 in in its tube", "48 in black foil in its tube"),
    (r"Roscoflex in its 89 box", "flexible reflector roll in its 89 box"),
    (r"Sprinter high roof \(1,840 / 1,927\) yes; Transit H2 \(1,748\) no; Master \(1,755\) no",
     "high-roof van rear door (1,840) yes; medium-roof vans (1,748-1,755) no"),
    (r"Sprinter", "high-roof van"),
    (r"4x4 MINI FLAG CART", "4x4 FLAG CART"),
    (r"Deviation from the replica", "Deviation from the reference cart"),
    (r"\breplica\b", "reference design"),
    (r"catalogue drawings", "reference drawings"),
    (r"\bthe catalogue's\b", "the reference"),
    (r"\bcatalogue\b", "reference"),
    (r"\bthe original's\b", "the reference cart's"),
    (r"\bThe original's\b", "The reference cart's"),
    (r"\bthe original\b", "the reference cart"),
    (r"\bThe original\b", "The reference cart"),
    (r"\bas the original\b", "as the reference cart"),
]
BANNED = re.compile(r"backstage|grip house|studio carts|modern studio|blickle|tente|ruedas alex|\balex\b|rosco|\blee\b|"
                    r"e-colour|cinefoil|sprinter|transit|\bmaster\b|waku|wakü|altec|gaffer|ganter|kipp|magliner|matthews|kupo",
                    re.I)

_orig = mtext.Text.set_text


def _set_text(self, s):
    if isinstance(s, str):
        for a, b in CLEAN:
            s = re.sub(a, b, s)
    return _orig(self, s)


mtext.Text.set_text = _set_text
