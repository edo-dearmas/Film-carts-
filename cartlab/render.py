"""Three-view drawing of a generated cart (side, end, plan) with the European envelope lines."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

COLOURS = {"frame": "#333333", "rails": "#555555", "dividers": "#777777", "sheet": "#9aa5b1",
           "casters": "#111111", "handles": "#444444", "extras": "#c08a3e"}


def three_view(cart, path: str):
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.5), gridspec_kw={"width_ratios": [1.5, 0.75, 1.5]})
    views = [("Side (x, z)", 0, 2), ("End (y, z)", 1, 2), ("Plan (x, y)", 0, 1)]
    for ax, (title, i, j) in zip(axes, views):
        for m in cart.members:
            if m.group in ("extras", "handles"):
                continue  # mass-only items; their boxes are placeholders
            b = m.box
            ax.add_patch(Rectangle((b[i], b[j]), b[i + 3] - b[i], b[j + 3] - b[j],
                                   facecolor=COLOURS.get(m.group, "#888"), edgecolor="none", alpha=0.85))
        ax.set_title(title, fontsize=10)
        ax.set_aspect("equal")
        ax.autoscale_view()
        if j == 2:
            ax.axhline(0, color="#000", lw=1)
            ax.axhline(1600, color="#c0392b", lw=0.8, ls="--")
            ax.text(ax.get_xlim()[0], 1610, "1,600 any 3.5 t van", color="#c0392b", fontsize=7)
        ax.tick_params(labelsize=7)
    d = cart.dims
    fig.suptitle(f"{cart.name}: {d['length_loaded']:.0f} loaded x {d['width_overall']:.0f} x {d['height_overall']:.0f} mm, "
                 f"tare {cart.tare:.1f} kg (design-stage boxes)", fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path
