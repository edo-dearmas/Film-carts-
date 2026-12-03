"""Review 02: the model draws square tube with sharp corners (25x25x1.5 = 141 mm2, 1.107 kg/m). Real EN 10219-2 cold-formed
tube has outside corner radius 2t and inside t: A = 2t(B+H-2t) - (4-pi)(ro^2-ri^2) = 135.2 mm2 (1.061 kg/m). factor(name) scales a
part's model mass to the EN 10219 section; 1.0 for everything that is not square tube."""
import math

T = 1.5


def en_area(b, t=T):
    ro, ri = 2 * t, t
    return 2 * t * (2 * b - 2 * t) - (4 - math.pi) * (ro ** 2 - ri ** 2)


def sharp_area(b, t=T):
    return b * b - (b - 2 * t) ** 2


_F = {}


def _load():
    import bom
    for ref, sh, en, es, sec, names, note in bom.CUT:
        if sec.startswith("SHS"):
            b = float(sec.split()[1].split("x")[0])
            for n in names:
                _F[n] = en_area(b) / sharp_area(b)


def factor(name):
    if not _F:
        _load()
    return _F.get(name, 1.0)
