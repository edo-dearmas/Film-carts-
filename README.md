# film-carts

Edo de Armas's design engine for film, TV and photo carts: US function at European size and weight.

## What is here
| Path | What |
|---|---|
| `cartlab/` | Python engine: reference data, a parametric 4x4 flag-cart generator, automatic checks, three-view render |
| `data/*.csv` | Vans (rear doors, sills), lifts (EN 81-70, Spanish CTE before and from 21 Feb 2025, existing-building practice, retrofit), doors, gear sizes, benchmark carts |
| `configs/*.yaml` | Cart concepts: the Backstage MINI reference, Edo's Issue 01, the lift-sized 4x4 concept |
| `tests/` | Formula checks against the skill's worked numbers, and config sanity checks |
| `evals/briefs.yaml` | Test briefs to score the `film-cart-design` skill before and after every change |
| `evals/coverage.py` | Static audit: is every fact the briefs need in the lean skills, or in the project doc they point to? `tests/test_skill_coverage.py` fails if a trim drops one |
| `skill/` | The current skills: `film-cart-design` (lean core) and `edo-flag-cart` (Edo's own cart) |
| `skill-archive/` | The previous full-length skill (14 Nov 2026) and the two docs it leaned on |
| `issue01/` | Sources of Edo's Issue 01 Rev. 01 cart (16 Nov 2026): the CadQuery model `cart_model.py`, the drawing pipeline in `production_rev01/`, the design record, the model viewer and dated reference copies. The internal cost workbook is not in the repository |

The knowledge itself (makers, history, patterns, photos, field rules) lives in the FILM CARTS project docs on claude.ai; the skills point there.

## Use
```bash
pip install pyyaml matplotlib pytest
python -m cartlab check configs/lift_4x4_concept.yaml --render concept.png --md concept.md
python -m cartlab compare configs/*.yaml
pytest -q
```

`check` prints every result: vans (upright roll-in with >= 50 spare), lifts (loaded length incl. handles and flag pins; turning doesn't help), doors, lateral and longitudinal tip against ISO 22915-16 slopes (with swivels straight and trailing in), caster load by the three-wheel rule at S 1.5 / 2.0 / 2.5, cable-step forces, van-ramp push and ramp rating, height/width class, tare with an allowance.

## Calibration (14 Nov 2026)
- Edo Issue 01: tare 87.2 kg against 86.2 in the design record (+1 %); laden lateral tip 14.3 deg against "about 14 deg".
- Backstage MINI: 53.6 kg against 63.2 (-15 %): its gauges, caster masses and hidden plates are practice, not measured. Concepts carry a 10 % allowance.
- It is a box model for concept decisions. Shop drawings come from the full CAD model: Issue 01's is in `issue01/` (its pipeline still has to be re-run from this repository).

## New concept
Copy a config, change it, run `check`. Every new feature should name the collision it resolves (`claude/euro-american-cart-brief.md`) and the number it improves.
