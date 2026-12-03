# How professional shops expect a fabrication package (and where rev 01 stands)

Researched 4 Nov 2026 for the 4x4 cart. Sources at the end. "Pro level" here means what a good European job shop or OEM supplier gets from a serious customer, not aerospace or structural-steel CE paperwork.

## 1. The package, file by file
| What | Pro practice | Rev AD |
|---|---|---|
| Drawing tree | GA → weldment/assembly drawings → one part drawing per made part. Every part has a number used on the drawing balloons, the BOM, the file names and the PO. | GA + 6 group sheets + cut list + details. Refs (B1, F4, S2…) are in the BOM, but the balloons on the sheets are local note numbers. |
| Title block | Per ISO 7200: legal owner, drawing number, revision, issue date, sheet n of N (mandatory: owner, ID number, date, sheet number), plus title, document type, creator and approver; projection symbol (ISO 5456-2), scale or NTS, sheet size (ISO 5457 frame). | Sheet n of 9, rev, date and owner/copyright; no drawing numbers, no drawn/checked/approved, no projection symbol, no status. |
| Sheet-metal parts | Fully dimensioned formed part (bend angles, radii, hole-to-bend), a flat pattern as reference, and a **DXF of the flat**: 1:1 in mm, cut geometry only, bend lines on their own layer with up/down, no splines, no borders or text. STEP of the formed part. Material, thickness, grain direction if it matters, finish, quantity, revision in the file name. | Formed sizes, bend list, blank sizes "approx.", STEP with sharp corners. **No DXFs.** |
| Welds | ISO 2553:2019 symbols at the joints, or a blanket note "all welds a=… unless noted" plus symbols on the special joints; weld **quality level per ISO 5817** (C typical, D for non-critical). Welders to ISO 9606-1, WPS to ISO 15609-1 where the customer asks. | Blanket a=1.5 rule, joint details in words, weld order. **No ISO 5817 level.** |
| Tolerances | ISO 8015 invoked; general tolerances ISO 2768-1 (m) for linear/angular; geometrical general tolerances now ISO 22081:2021 (ISO 2768-2 is withdrawn, though shops still read "2768-mK"); welded assemblies ISO 13920 (e.g. BF); thermal cutting quality ISO 9013 (e.g. ISO 9013-341). Critical dimensions called out individually. | ISO 2768-mK, ISO 13920-BF, criticals listed. No ISO 8015, no ISO 9013 cut quality. |
| Materials | Grade + standard per part; inspection documents per EN 10204 (2.2 for general work, 3.1 where traceability matters). | Grades and standards given. Certificates not requested. |
| Finish | Surface prep (ISO 8501-1 Sa 2½), coating system, colour standard, film thickness, corrosivity category per ISO 12944-2 (C3/C4), and how it is checked: DFT (ISO 19840 / ISO 2808), adhesion (ISO 2409 cross-cut); masking list. Aluminium: chrome-free pretreatment to a recognised scheme. | Sa 2½, exterior polyester, martelé, 70–90 µm, masking, separate Al pretreatment. No corrosivity class or checks. |
| Bought parts | Maker + order code + qty + datasheet reference; the spec the part must meet if substitution is allowed. | Order codes, quantities, key specs; datasheets not attached. |
| Inspection | An ITP: each stage with who checks, method, acceptance criterion, and Hold / Witness / Review points (contract review, material in, fit-up before welding, before coating, final), producing a record pack tied to part IDs. A dimensional report on the first article. | Acceptance gauges and checks in the fab notes (§9). **No record form for the shop to fill and sign.** |
| Document control | Drawing register/transmittal (every file, number, rev, status); status stamps "Issued for quotation" → "Issued for construction" after the shop's questions are closed; revision table with what changed; files named number_rev; PDF/DXF/STEP/PO kept in step; questions and deviations in writing (TQ log). | Rev table on sheet 1, rev in file names, written questions invited. Internal rev letters (AD) shown to the shops; no register; no status. |
| Language | Drawings in the shop's language, or bilingual. | Drawings English; notes and cut list Spanish. |

## 2. Rules that apply to this cart
- **EN 1090 / CE marking** is for construction products (structural steelwork). It does not apply to a cart; neither does ISO 3834 certification. Asking for ISO 5817-C welds and ISO 9606-1 welders is the proportionate version.
- **EN 1757:2022** (pedestrian-propelled platform trucks, rated capacity up to 500 kg; replaced EN 1757-3:2002) is the closest product standard: design forces, push handles, castors, parking brake, stability tests, edges and corners, user information and a marking plate. It excludes trucks for uneven or sloped ground and special applications, so it is guidance rather than an obligation for a film cart, but it is what a pro design review would check against.

## 3. What is worth doing for a one-off cart (recommended)
1. Title block on every sheet: drawing number (one per sheet), title, rev, date, sheet n/N, scale NTS, first-angle symbol, drawn / checked / approved, status "ISSUED FOR QUOTATION".
2. Balloons = BOM refs (B1, F4, S2…) on every sheet.
3. DXF flat patterns for every laser part (tray, crate box, far plate, pan, shelf base, caster bars, strap, caps), bend lines on a separate layer, named ref_rev_material_thickness_qty.
4. General notes: ISO 8015; ISO 5817-C (D on hidden joints); ISO 9013-341 for laser parts; EN 10204 2.2 certificates; ISO 12944 C3 with DFT and cross-cut checks.
5. One-page Spanish inspection record (ITP-lite): hold points at fit-up (before welding), before coating (gauges, diagonals, box trial fit) and final (DFT, rolling, brakes), with measured values and signature.
6. Drawing register in the workbook and the emails; issue to the shops as "Issue 01 – for quotation", keeping our AA–AD history internal.

Optional: a weld map with ISO 2553 symbols on the special joints; a rated-load plate per EN 1757 (owner's call, a few euros); Spanish or bilingual drawings.

Not worth it here: one drawing per tube, model-based definition (STEP AP242 with PMI), EN 1090 paperwork, first-article reports beyond the record above.

## Sources
- Five Flute, sheet-metal part drawings: https://fiveflute.com/guide/mastering-drawings-top-tips-for-creating-better-sheet-metal-part-drawings
- Makerverse, specifying laser-cut parts (DXF rules): https://www.makerverse.com/resources/sheet-metal/how-to-specify-laser-cutting-parts/
- Hitech Digital, types of sheet-metal drawings: https://www.hitechdigital.com/blog/types-of-sheet-metal-drawing-for-fabrication
- ISO 7200:2004 sample (title-block fields): https://cdn.standards.iteh.ai/samples/35446/ada1fb53a4c24991b955ed8061f2d394/ISO-7200-2004.pdf
- ISO 2553:2019: https://www.iso.org/standard/72740.html
- ISO 22081:2021 (life cycle shows ISO 2768-2 withdrawn): https://genorma.com/en/standards/iso-22081-2021/amp
- ISO 5817:2023: https://www.evs.ee/en/iso-5817-2023 ; ISO 9013:2017: https://www.evs.ee/en/iso-9013-2017
- TWI, CE marking, EN 1090 and ISO 3834: https://www.twi-global.com/technical-knowledge/job-knowledge/structural-steel-ce-marking-and-iso-3834-120
- SL Industries, ITPs for weldments: https://sl-industries.com/?p=1760
- EN 1757:2022 (Slovak adoption, scope and status): https://normy.normoff.gov.sk/norma/135246/nahlad
- A fabricator's production drawing (title block with ISO 5817-C and laser/welding tolerance tables): https://elaad.nl/wp-content/uploads/2024/06/VDL-leegte-Lux-abri2.pdf
