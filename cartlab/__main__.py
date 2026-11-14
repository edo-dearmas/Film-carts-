"""cartlab command line.

python -m cartlab check configs/<concept>.yaml [--render out.png] [--md report.md]
python -m cartlab compare configs/a.yaml configs/b.yaml ...
"""
from __future__ import annotations

import argparse
import sys

import yaml

from .checks import run_all
from .generator import build
from .render import three_view


def load(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def table_md(rows) -> str:
    out = ["| Group | Check | Value | Limit | Result | Note |", "|---|---|---|---|---|---|"]
    out += [f"| {g} | {c} | {v} | {lim} | **{r}** | {n} |" if r in ("FAIL", "MARGINAL") else f"| {g} | {c} | {v} | {lim} | {r} | {n} |"
            for g, c, v, lim, r, n in rows]
    return "\n".join(out)


def check(path, render=None, md=None):
    cfg = load(path)
    cart = build(cfg)
    rows = run_all(cart, cfg)
    d = cart.dims
    head = (f"# {cart.name}\n\nLoaded length {d['length_loaded']:.0f}, overall {d['length_overall']:.0f} x "
            f"{d['width_overall']:.0f} x {d['height_overall']:.0f} mm; tare {cart.tare:.1f} kg; "
            f"payload {cart.payload_mass:.0f} kg; laden CoG {cart.cog(True)[2]:.0f} AGL.\n")
    text = head + "\n" + table_md(rows) + "\n"
    print(text)
    if md:
        with open(md, "w", encoding="utf-8") as f:
            f.write(text)
    if render:
        three_view(cart, render)
    return cart, rows


def compare(paths):
    print("| Concept | Loaded L | W | H | H/W | Tare kg | Lateral tip laden | Fails | Marginals |")
    print("|---|---|---|---|---|---|---|---|---|")
    for p in paths:
        cfg = load(p)
        cart = build(cfg)
        rows = run_all(cart, cfg)
        d = cart.dims
        lat = next(r[2] for r in rows if r[1] == "lateral tip, laden")
        fails = sum(r[4] == "FAIL" for r in rows)
        marg = sum(r[4] == "MARGINAL" for r in rows)
        print(f"| {cart.name} | {d['length_loaded']:.0f} | {d['width_overall']:.0f} | {d['height_overall']:.0f} | "
              f"{d['height_overall'] / d['width_overall']:.2f} | {cart.tare:.1f} | {lat} | {fails} | {marg} |")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="cartlab")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("config")
    c.add_argument("--render")
    c.add_argument("--md")
    cmp_ = sub.add_parser("compare")
    cmp_.add_argument("configs", nargs="+")
    a = ap.parse_args(argv)
    if a.cmd == "check":
        check(a.config, a.render, a.md)
    else:
        compare(a.configs)


if __name__ == "__main__":
    sys.exit(main())
