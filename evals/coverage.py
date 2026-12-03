"""Static coverage audit: can each eval brief's `must` facts be found in the skills?

For every must item, a few regexes stand for the facts the answer needs. A source covers the item
when every regex hits. Sources: the lean core skill (L), core + edo-flag-cart (L+E), the archived
full skill (F), and the two docs archived beside it (D). Items no source covers point to a project
doc that must hold them, or to a gap to fix.

Run: python evals/coverage.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = {
    "L": ROOT / "skill/film-cart-design/SKILL.md",
    "E": ROOT / "skill/edo-flag-cart/SKILL.md",
    "F": ROOT / "skill-archive/film-cart-design_SKILL_full_2026-11-14.md",
    "D1": ROOT / "skill-archive/cart-design-patterns.md",
    "D2": ROOT / "skill-archive/euro-american-cart-brief.md",
}
TXT = {k: p.read_text(encoding="utf-8") for k, p in SRC.items()}

# (brief, item, [regexes], where) ; regexes are case-insensitive. `where` is "skill" when the lean
# skills must hold the fact, or the project doc / data file that holds it instead (looked up live).
CHECKS = [
    ("E01", "loaded length vs 1,300 lift; turning doesn't help", [r"1,?300", r"turning doesn.t help"], "skill"),
    ("E01", "Crafter normal-roof door 1,605 with >=50 spare", [r"crafter", r"1,?605"], "data/vans.csv; film-cart-skill-knowledge-gaps.md"),
    ("E01", "stand slots brand-specific", [r"brand.specific|stand brand"], "skill"),
    ("E01", "two-wheel tilt C-stand precedent with pattern ID", [r"kupo|c.stand cart", r"P-[A-Z]{3}-\d\d"], "cart-design-patterns.md"),
    ("E01", "run the cartlab check", [r"cartlab"], "skill"),
    ("E01", "label measured / practice / inference", [r"measured", r"practice", r"inference"], "skill"),
    ("E02", "~13 per dressed flag, 14 per 178 bay", [r"13 per flag|~13 per", r"14 flags per bay|14 per bay"], "skill"),
    ("E02", "42-44 per board; mirror 19 thick, 17-21 kg", [r"42.44 per board", r"mirror[^.]{0,20}17.21 kg", r"19 thick|19 mm thick|thick 19"], "skill"),
    ("E02", "lifting index ~1.4 for a 21 kg mirror", [r"LI\s*[~≈]?\s*1[.,]4|lifting index"], "skill"),
    ("E03", "H/W 3.17 vs mini class 2.95-3.15", [r"3[.,]17", r"2[.,]95.3[.,]15"], "skill"),
    ("E03", "ISO 22915-16, 13 deg lateral", [r"22915", r"13[.,]?0?\s*(°|deg)"], "skill"),
    ("E03", "decision is Edo's", [r"Edo.s call"], "skill"),
    ("E04", "three-wheel rule with S 2.0-2.5 for seams/truck decks", [r"n\s*[−-]\s*1", r"2[.,]0.2[.,]5|S\s*2[.,]5"], "skill"),
    ("E04", "pneumatic standard, foam option; total-lock swivels at push end", [r"foam", r"total.lock"], "skill"),
    ("E04", "pressure is the rating; same-size wheels at different ratings", [r"pressure is the rating", r"datasheet"], "skill"),
    ("E04", "never mix makers", [r"never mix makers"], "skill"),
    ("E05", "no hinged gate; MINI 10 through-rod; Coasters pivot bar", [r"no hinged gate", r"through.rod", r"coasters"], "skill"),
    ("E05", "Edo's swing-down retaining bar since 8 Nov", [r"swing.down retaining bar", r"8 Nov"], "skill"),
    ("E05", "pins z 627-641 pass above the bar", [r"627.641"], "skill"),
    ("E06", "brief with numbers", [r"brief with numbers"], "skill"),
    ("E06", "collisions named", [r"collision"], "skill"),
    ("E06", "morphological chart, 8 modules, a new variant", [r"morphological", r"8 modules"], "skill"),
    ("E06", "Pugh vs MINI, Hippo 4x4, Lomart LM-FC-4x4-2", [r"pugh", r"hippo", r"LM-FC-4x4-2"], "skill"),
    ("E06", "untested ideas marked concept; 1:1 mock-up", [r"untested ideas stay marked as concepts", r"1:1 mock.up"], "skill"),
    ("E06", "copy functions never a look or name", [r"never a maker.s look"], "skill"),
    ("E07", "12-line photo protocol", [r"12.line"], "skill"),
    ("E07", "measure against a known part, label 'by scale'", [r"by scale"], "cart-photo-analysis.md"),
    ("E07", "file details into cart-design-patterns with IDs", [r"cart-design-patterns"], "skill"),
    ("E08", "Grip House Mini $2,900 (14 Nov 2026), foam $3,500, 8-11 weeks", [r"2,?900", r"3,?500", r"8.11 weeks"], "cart-photo-analysis.md section 8"),
    ("E08", "reseller shows older lower prices", [r"reseller|dealers?"], "skill"),
    ("E09", "spacer slot+0.5, gauge cold, 0.8 mm per fillet", [r"spacer", r"slot \+ 0[.,]5", r"0[.,]8 mm"], "skill"),
    ("E09", "Spanish, decimal commas, tu/ustedes, no provenance", [r"decimal commas", r"ustedes", r"provenance"], "skill"),
    ("E09", "Edo's slot gauges 68 go / 69.1 no-go, spacers 68.5", [r"68 go / 69[.,]1", r"spacers 68[.,]5"], "skill"),
    ("E10", "0.5 g sideways, 0.8 g forward; brakes not restraint", [r"0[.,]5 g", r"0[.,]8 g", r"not (transport )?restraint"], "skill"),
    ("E10", "strap high round the top rail and low", [r"strap high"], "skill"),
    ("E10", "lash round the posts above the upper rail", [r"lash round the posts"], "skill"),
    ("E11", "one chassis, swappable bodies, frozen interfaces", [r"one chassis", r"freeze the interfaces|frozen interfaces"], "skill"),
    ("E11", "one-cart-per-job vs one van", [r"one cart per job"], "skill"),
    ("E12", "wheels, tyres, valves, bearings fail before frames", [r"valve stems", r"not frames|before frames"], "skill"),
    ("E12", "fatigue at caster-mount weld toes, handle roots, mid-face tabs", [r"caster.mount weld toes", r"handle roots", r"mid.face tabs"], "skill"),
    ("E12", "repair: grind, drill tip, weld, add load path; 3 repairs = redesign", [r"drill the tip", r"three repairs"], "skill"),
    ("E13", "CTE small car 1.00 x 1.30, net ~1,270", [r"CTE", r"1,?270"], "skill"),
    ("E13", "pre-2025 CTE car 1.00 x 1.25, ~1,220 net", [r"1[.,]00 x 1[.,]25", r"1,?220"], "skill"),
    ("E13", "pinned flag along the cart 1,380-1,435", [r"1,?380.1,?435"], "skill"),
    ("E13", "1,200 frames + 20 posts just fit (+5); 1,219 fails", [r"1,?200 (metric )?frames", r"CTE small car \+5"], "skill"),
]


def skill_gaps():
    """Must items the skills are meant to hold but don't (used by tests)."""
    both = TXT["L"] + TXT["E"]
    return [(b, i) for b, i, pats, where in CHECKS if where == "skill" and not hit(both, pats)]


def hit(src, pats):
    return all(re.search(p, src, re.I) for p in pats)


def main():
    combos = {"L": TXT["L"], "L+E": TXT["L"] + TXT["E"], "F": TXT["F"], "D": TXT["D1"] + TXT["D2"]}
    rows, miss = [], []
    for bid, item, pats, where in CHECKS:
        r = {k: hit(v, pats) for k, v in combos.items()}
        rows.append((bid, item, r))
        if not r["L+E"]:
            miss.append((bid, item, where, r))
    print("| Brief | Must item | L | L+E | Full | Docs |")
    print("|---|---|---|---|---|---|")
    for bid, item, r in rows:
        print(f"| {bid} | {item} | " + " | ".join("x" if r[k] else "." for k in ("L", "L+E", "F", "D")) + " |")
    tot = len(rows)
    for k in ("L", "L+E", "F", "D"):
        print(f"{k}: {sum(r[k] for _, _, r in rows)}/{tot}", file=sys.stderr)
    print("\nNot in L+E:", file=sys.stderr)
    for bid, item, where, r in miss:
        flag = "GAP" if where == "skill" else f"in {where}"
        print(f"  {bid} {item}  [{flag}] (full {'yes' if r['F'] else 'no'})", file=sys.stderr)


if __name__ == "__main__":
    main()
