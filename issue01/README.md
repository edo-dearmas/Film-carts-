# Issue 01 Rev. 01 sources (16 Nov 2026)

The sources of Edo's 4x4 flag cart, Issue 01 Rev. 01, as sent on 16 Nov 2026 in `carro_4x4_fuentes_issue01_2026-11-16.zip`.

| Path | What |
|---|---|
| `cart_model.py` | The CadQuery model |
| `production_rev01/` | The drawing pipeline (`regen01.sh`, BOM, part sheets, flats, Spanish layer, STEP export) and its outputs |
| `production_rev01/shop/` | The files that go to a shop |
| `cart_design_review.md`, `notes/` | The design record and notes |
| `viewer/` | The model viewer |
| `skill_refs/` | Dated copies of the reference docs and skill the work used (4–5 Nov 2026), kept as history |

**Internal only.** This folder is not a shop package. The internal cost workbook (`carro_4x4_coste_interno_rev01.xlsx`) is left out on purpose and `.gitignore` keeps it out. The design record, notes and pipeline scripts still hold internal costs and supplier notes: send shops only the files in `production_rev01/shop/`.

The pipeline paths still point at the original workspace (`/home/claude/cart/`); re-running it from here is a later step.
