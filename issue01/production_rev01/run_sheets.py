import os, sys, runpy, math, textwrap
sys.path.insert(0, "/home/claude/cart"); sys.path.insert(0, "/home/claude/cart/production_rev01")
import shopclean  # noqa: F401  (patches matplotlib text)
import es_text  # noqa: F401  (Spanish drawings, Issue 01)
import matplotlib
matplotlib.use("Agg")
import matplotlib.figure as mfig
import matplotlib.pyplot as plt


from fitting import fit_tables


_save = mfig.Figure.savefig


def _savefig(self, *a, **k):
    if not getattr(self, "_fitted", False):
        fit_tables(self); self._fitted = True
    return _save(self, *a, **k)


mfig.Figure.savefig = _savefig
os.chdir("/home/claude/cart/production_rev01/sheets")
for s in sys.argv[1:]:
    os.environ["ES_SHEET"] = s
    runpy.run_path(f"/home/claude/cart/production_rev01/{s}", run_name="__main__")
    plt.close("all")
