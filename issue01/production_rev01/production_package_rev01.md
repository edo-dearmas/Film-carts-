# Production package, Issue 01 (Rev. 01) — 4x4 flag cart (4 Nov 2026; Review 02 fixes 5 Nov; pneumatic casters 7 Nov; mouth bar 8 Nov; flush mouth 11 Nov; Review 03 12 Nov 2026)

Status: **PARA PRESUPUESTO** (issued for quotation). The Issue 01 design is the rev AD design (gel shelf base plate included). The documents were brought up to professional practice (see `fabrication-docs-pro-practice`) and are now in Spanish only. Our internal history (AA–AD) stays internal. Files are in `production_rev01/`; the shop zip is `carro_4x4_paquete_produccion_rev01.zip`. **Not sent yet.**

## Document register (what goes to the shops)
| No. | Document | File |
|---|---|---|
| CB4-001 to 010 | Drawings, 10 A3 sheets: 1 general arrangement, 2 base, 3 frame and rails, 4 dividers, 5 gel shelf, 6 top frame and pan, 7 handles, 8 cut list and bought parts, 9 crate box, holes, bends and vents, 10 sheet-metal developments | carro_4x4_planos_rev01.pdf |
| CB4-011 | Fabrication notes (2 pages) | carro_4x4_notas_fabricacion_rev01.pdf |
| CB4-012 | Inspection record, filled in and signed by the shop (2 pages, 38 checks) | carro_4x4_registro_control_rev01.pdf |
| CB4-013 | Cut list, sheet metal, bought parts, stock, weights + register tab | carro_4x4_lista_corte_rev01.xlsx |
| CB4-014 | 3D model (70 named parts, 88 solids, the 13 tube-end caps included; Spanish part names with refs) | carro_4x4_rev01.step |
| CB4-015 | DXF flats, one per laser part (S1, S2, S3, A1, A2, K1, K2; B4 and B6 optional) | carro_4x4_dxf_rev01.zip |

Kept internal: `carro_4x4_coste_interno_rev01.xlsx` (cost tab), renders, check reports, translation files (`tr/`, `es_dict.json`).

## What Issue 01 adds over rev AD
- **Title strip on every sheet** (ISO 7200 fields): legal owner, title, drawing no. CB4-00n, rev 01, date, sheet n/10, scale S/E, A3, first-angle symbol (method E), author/approver, status. Inside a 5 mm frame; sheets at 93 %.
- **Balloons = cut-list refs** on every sheet. Member tables have a "Ref." column. On the base sheet, numbered notes use square flags.
- **DXF flats + sheet 10:** developed with inside R = t and K = 0.44 (90° bend deduction 1.74 t; closed hem = hem − 0.5 t). Layers CORTE / PLIEGUE_ARRIBA / PLIEGUE_ABAJO, mm, 1:1, no text. The shop adjusts them to its own tooling; the formed sizes govern. Blanks in the BOM are now the developed sizes.
- **Standards:**
  - ISO 8015; ISO 2768-mK; ISO 13920-BF; ISO 9013-341 (laser parts).
  - ISO 5817 level C (D on hidden joints); welders to ISO 9606-1 or equivalent.
  - EN 10204 2.2 certificates.
  - Corrosivity C3 (ISO 12944-2); film thickness per the ISO 19840 method; cross-cut ISO 2409 class 0–1.
- **Inspection record CB4-012:** 28 checks at first issue (38 now) in five phases:
  - documents and material (R)
  - before welding (H)
  - before coating (H + W)
  - coating (R)
  - final assembly and delivery (H + W)

  H = hold, W = the client may attend with 24 h notice, R = review.
- **Register:** on sheet 1 (drawing nos.), in the Excel "Documentos" tab and in the emails.
- **Spanish only:** drawings translated with a fixed glossary. The fab notes, Excel and emails were already Spanish. Decimal commas throughout, except the bolt grade 8.8.
- The owner use limits (ex sheet 1 note 9) are not on the shop drawings; they stay in the design record.

## Key numbers
- Frame 1320 x 540; 1401 over the handles, 1403 with a swivel trailed back (far tyres 5 past the far face since 7 Nov); pan lip 1733 above the ground. 260 mm pneumatic casters, 294 tall, track 406.
- Weight ≈ **86.2 kg** rolling (86.4 before the mouth lip went, 11 Nov). Steel 62.7 (EN 10219 tube sections; retaining bar, keeper and stop 1.30), aluminium 6.35, casters 15.4 (rigid est.), fasteners 0.6, powder 1.2. No set B (dropped 6 Nov).
- Cost ≈ €967 incl. VAT (material, bought parts, powder; labour excluded; casters estimated; €972 before Review 03, €973 with the mouth lip, €934 before the mouth bar, €853 before the pneumatics). Labour: 38.5 h for one cart per the Review 02 foreman, 53 h plus about 5 h of coating per the Review 03 foreman (€1,850–3,200 at €35–60/h for 53 h); 26–30 h each in a batch of three.
- Model: 0 overlaps; 0 clashes with the full load.

## Change after the first issue: gel shelf 34 lower (4 Nov, Edo: "Don't you think the gels cage is too tall?" → "Yeah")
- Pan frame now 90 above the gel-cage frame (was 124): 100 clear from the gel base to the pan floor (was 134). The thickest things on the shelf are Ø64 heavy-diffusion rolls and an 89 reflector box; rolls up to Ø90 now.
- Follows from it: posts F1 1339 (was 1373); far plate S3 face 78 (blank 114.3 x 488); pan longs z 1364–1389; pan lip 1730 AGL (was 1764), 1962 with three crates; set-up B lip 1674.
- High-roof van door 1840: about 100 clear while tilting. Medium-roof doors (1748–1755): 18–25 upright in set-up A, too tight to tilt in; set-up B about 64.
- −0.35 kg; cost about the same (−€2). Still Issue 01: the package has not gone out yet, so no revision was raised.
- Texts that carried the old height are now computed from the model (frame sheet header and F1/F3 notes, GA van block, far plate in the DXF). The pan sheet van note was corrected.
- Cold check: no stale number left. Fixed: the sheet 1 loaded render (pre-change), sheet 3 gap label and the 1270 dimension, label collisions on sheets 5 and 6, reflector box ≤ 1290 long (sheets 1 and 5), far plate weld "one 20 stitch at each end".

## Independent check (4 Nov)
No blockers. Fixed: decimal commas, English leftovers (c/l, SHS/FB/CHS), cross-references, balloon size, text collisions and minimum text size (5.2 pt printed), consistent sheet titles and terms, the A1 and S2 corner reliefs in the DXFs and a separate hem layer, title strip (document type; author and approver split; ISO date), two more inspection checks and the coating test details, STEP header.

## Review 02 (5 Nov): four independent reviewers, fixes applied
No blockers. About 30 routine fixes went in; the detail is in the design record, "Review 02".
- Caster weld nuts: four fillets each, plus a 50 N·m hold point.
- Wedge-lock washers instead of threadlocker.
- Base build order and plug welds; B1 notch 141.
- Tolerances: slots 58 +1/−0 (42 until 11 Nov) with the group centred; 1270 governs.
- Flange wording outside / above the floor; blanks from the DXFs.
- Deeper S2 and A1 reliefs.
- Blast-only prep, an agreed DFT acceptance, hanging points.
- Fluid traps sealed.
- Every rivet hole made before coating.
- Dividers welded after the ladders, in a jig.
- G2 30x5.
- Coated wire-rope lanyards; B6 plain hole.
- Paperwork and Spanish-term fixes; push-end views mirrored (side A right).
- Use notes moved to `owner_card_rev01.md`.
- Inspection record grown to 37 checks.

Then an independent cold check of the fixes found no blockers and eight misses, all fixed:
- plug-weld holes in S1;
- caster bolts M10x30 for 6–8 mm plates (wedge-lock stack);
- under-frame 1320 +2/−0;
- B5 cut 525;
- X3 note;
- the S3 return on sheet 5;
- the sheet 1 note wrap;
- "cables".

Label collisions and dates were fixed too.

Still Issue 01: nothing has been sent.

## Edo's decisions (5 Nov)
- Tyres: black rubber BSR kept; the grey non-marking DEB option is noted.
- No far-end loops. Far wheels left as drawn; the 12 mm inboard idea is judged a wash.
- No badge.
- **Primer added as a priced option:** zinc-rich epoxy powder 60–80 µm under the topcoat, steel only; est. +€40–80, +0.6 kg.
- **All savings taken:**
  - grind only the functional faces and the push end;
  - pan corners not welded (MS-polymer sealed);
  - no welder certificates and no cross-cut coupon;
  - B4 laser-cut.
- **No drain holes** (tray and box); the bungee holes stay.
- **Quote 1 cart.** The emails also ask the 3-off unit price ("if it drops considerably, we'd make 3") and the primer option price. Still unsent.
- A second independent check of these changes found no blockers; its 12 small findings are fixed.
- **Later on 5 Nov:**
  - Far caster bar moved 12 inboard (wheelbase 1078), so the tyres are flush with the far end. That's the closest to Backstage's inset (~11 mm) that the crate box allows.
  - Caster bolts back to **M10x25**: the Alex datasheets give plates up to 4 mm.
  - Ramp checked against its 400 daN label: one person on the ramp at a time. The angle still depends on the unmeasured sill.

## Pneumatic casters (6–7 Nov, Edo: "We need pneumatic wheels for the cart")
- Every 260 mm pneumatic caster sold in Spain/EU has a 175 x 140 plate or bigger. Picked Alex 4-0926 (braked swivel) + 4-0925 (rigid): 260 x 85, 4-ply, metal rim, ball bearing, 200 kg, 294 tall, R200. The brake locks the wheel only.
- Caster bars 175 wide (notch 176); M8 weld nuts (hold point 30 N·m); M8x25 + wedge-lock, 22 N·m; holes 140 x 105; track 406 (tips sideways laden at 14.0°, was 15.0°).
- Edo: **set B dropped** (it can come back on adapter plates); **far wheel stays put** (tyre 5 past the far face, 11.5 to the crate box).
- +2 kg, about +€81. The whole package was regenerated; details in the design record, "Pneumatic casters".

## Mouth bar (8 Nov: Edo picked a slim bar on edge, flush; later the same day: "bolted on one side" so it can't get loose, hanging on a magnet when open)
- **H2:** flat 25x12 S275JR, ON EDGE in front of the push posts (1 off the faces), z 570.5-595.5 (864.5-889.5 AGL), 540 long. 1.26 kg.
  - Post A end full round R12.5 with a Ø10.3 pivot hole; far end R3 corners.
  - Swings DOWN in the push-face plane to open (up would run through handle A) and hangs on post A, z 55.5–595.5, on magnet M1 (Ø10, bonded in a Ø10.2 hole at z 200, 1.0 proud). Swing path checked on the model: no contacts.
- **Pivot (post A):** rivet nut N8 (M6 steel, flat head ~1 = the 1 mm stand-off) in a Ø9 hole in the push face at z 583; sleeve N10 (precision tube Ø10x1.5, cut to the bar's measured thickness + 0.3); button-head M6x25 + washer N9, thread-locker. The flags' shove pulls ~375 N on N8.
- **H3 keeper (one, at post B):** the laser/waterjet-cut J from 15 plate (DXF 19 x 44.5, legs 5 ±0.2), welded UPSIDE DOWN: back leg above the bar (z 600–625), ceiling underside z 600, lip hanging in front of the bar end down to z 580.5 (15 over the bar). R0.5 at the lip root.
  - Magnet M2 (Ø13 x 4.5, ~3 kg, countersunk M2.5) in the ceiling with N7 holds the free end up (~0.64 kg of the bar's weight).
  - Welded a=1.5 on both vertical edges and the top edge; nothing below (magnet and bar). Weld group ~26 MPa, lip root 63 MPa at the 750 N case.
  - To open: pull the free end down 15 and let it swing; to close: swing it up until M2 takes it.
- **Gone:** keeper A, the tether L2, the bar's tether hole, the second floor magnet.
- **Cold check 7 fixes (8 Nov):**
  - stop H4 (FB 20x3, 25 long) on post A's outer side face at z 190–210, 13 in front of the push face: the hanging bar can't swing past vertical (it would have swung out 0.5 m beyond side A);
  - sequence: N8 is set after welding and before coating (thread plugged), so the bar can sit on its pivot while H3 and H4 are welded; the bar is coated loose with its Ø10.3 masked, and N10 is cut to the painted bar + 0.3;
  - N8 is the reduced-head type (~1 mm head); X1 thread-locker added (N7, N9);
  - a merge bug blanked most of sheet 10's text in the PDF (pypdf reused freed readers); fixed, and the regen now checks every merged page's text against its sheet;
  - honest limit: only the catch magnet holds the closed bar up (~3× its share of the weight), so a hard kerb or sill drop can shake it open; the owner card says to glance at it after a big bump.
- **Cold check 8 (8 Nov):** sheet 1 notes, sheet 7 notes and sheet 8's last bought row were running under the title strip; fixed, and the regen now fails if any sheet text lands on the title strip. N8 is set after the frame and handles, before H3/H4 and coating. X1 thread-locker priced as an estimate.
- **Load:** a 750 N shove at mid-span gives 161 MPa and 2.8 deflection in the bar.
- **Package changes:**
  - Sheet 7 "Asas y barra de retención": push-end elevation from z 20 with the open position dashed and the swing arc; side elevation with the pivot stack; a pivot + keeper section detail; table rows H2/H3; notes.
  - Sheet 9 hole schedule: post A Ø9 (z 583) and Ø10.2 (z 200); H2 Ø10.3; H3 M2.5.
  - Cut list H2; H3 (1) in the sheet/laser table with its DXF and a sheet 10 panel; bought M1, M2, N7, N8, N9, N10, X4.
  - Fab notes §1, §3, §4, §5i, §6, §7, §8; inspection rows; Excel; STEP names; quote draft; owner card.

## Flush mouth, crossbars in line, caps in the 3D, flag pins (11 Nov, Edo after seeing the 3D explorer)
- **Edo: "I don't think we should have a lip on the bottom of the mouth."** The 25 mm stopper he asked for on 3 Nov is gone (`tray_push_rim=0`). The tray floor ends flush with the push face of the end tube, as on the original.
  - In use: flags and boards slide straight in. A 4x4 frame passes 26.5 under the first gel bed bar (it was 1.5 when lifted over the stopper).
  - S1 flat loses its push flange: 3 bends, blank 1368.5 x 637 (was 1392 x 637). Tray push edge flush 0/−1, deburred, seams 15 at 100 c/c to B2, ground flush.
  - The divider bars D1 stay 2 back from the push face (x 2–18, `div_setback=2`), with the tie G2 and base plate A2 in line with them, exactly as before. I first moved them flush; cold check 9 showed the swinging retaining bar (1 in front of the posts) would rub them, so they went back. The bar clears them by 3.
  - D1 foot: fillets on the two sides and the back, left as welded; in front one short bead on the push face joining bar foot, floor edge and end tube across the 2 mm ledge, ground flush. The slot gauge and the bay batten are tried 10 above the floor, clear of the foot fillets.
  - What it costs in use (on the owner card):
    - the retaining bar is now the only thing that holds the load: with it down, flags and boards can slide out along the floor on a slope;
    - gear shorter than a 4x4 can slip out under the bar;
    - the bar holds a load that leans on it (750 N design shove against 280 N static on a 13° ramp). It is not an impact stop: it yields after about 3 J, and a full load running its 97 mm of free play into it brings 4–27 J. Seat the load against the bar before a mouth-down ramp or before pulling the cart backwards.
- **Edo: "Better at 50, no? Just make all crossbars look pretty and in line with each other."** He picked from pictures (crossbar_options.png, lower_rails_option_c.png):
  - **Upper level, option A:** the upper back bar F6 stays flat 50x5 and is centred on the 25 upper side rails: z 824.5–874.5 (was 837–887, bottoms level). The mid bars D2 (z 837–853) now land 12.5 above its bottom edge and are welded all round. `far_upper_dz=-12.5`.
  - **Lower level, option C:** the lower side rails F4 and the lower back bar F5 drop 64.5 to the closed retaining bar's height, z 570.5–595.5 (543.5 above the floor; they were at 608, the original's height). One line runs right round the cart when the bar is closed. "Opción c looks better right, more balance." `rail_z=(570.5, 837)`. Sheet 7 and the record ask for the closed bar's edges in line with the lower rails ±1.5.
  - No weight change. The upper rails stay at the original's 810.
- **Edo: "I see the end holes of the tubes of the frame. Those should be closed off."** The package always closed them (K1 x 8, K2 x 5); the model draws those tubes open.
  - The STEP now carries the 13 caps as solids on tubes cut 1.5 short (`caps.py`; 70 named parts, 88 solids). Sheet 1 note 1 and CB4-011 no longer say the STEP shows the tubes without caps.
  - A sweep of the model found no other open end: every other hollow end is closed by the part it is welded to.
- **Edo: "the 3d renders of the 4x4 flags are not correct."** The fit-check flag had its pin 30 below the top corner and 90 long. It is now at mid-side and 197 long.
  - The corner pin came from my 8 Nov detail pass (an inference from Matthews' "three square corners"). It was wrong for 4x4s: Edo's photo of a loaded Mini 4x4 cart (9 Nov) shows every pin welded square to the middle of the frame's side, with rod above and below it. Gear reference §2.1a corrected.
  - Pins at z 627–641 (1200–1219 frames) pass 26–36 above the retaining bar (top 595.5). Sheet 7 said "top corners": fixed.
- **Cold check 9 (11 Nov): no blockers.** Fixed: D1 2 back for the bar's swing; Excel tab dates from the issue date; sheet 7 pin sentence; sheet 1 load envelope without the pins; D1 foot fillets exempt from grinding, gauge 10 above the floor; owner card ramp advice.
- **Cold check 10 (11 Nov), after the crossbar change: no blockers.** Fixed:
  - text clipped at the right on sheet 7 (intro) and sheet 1 (notes 5–6): the notes are now wrapped at the source;
  - sheet 4: the "16" dimension drawn on the bars' real position (x 2–18), a label that crossed its frame, the long section's back bar drawn centred;
  - sheet 5: the base plate runs "to 2 from the push face", and the plan caption inside its frame;
  - one wording for the D1 foot everywhere (sheets 1 and 4, CB4-011, CB4-012): fillets on the two sides and the back left as welded; in front one short bead on the push face joining bar foot, floor edge and end tube, ground flush;
  - the bay batten (177 then; 155 since the slots went to 58) is tried 10 or more above the floor, clear of the unground foot fillets;
  - CB4-012: the bar 1 ±0.5 off the push faces of the posts;
  - frame weight 18.02 on sheets 1 and 3 and in the Excel (sheet 3 counted four posts like post B; post A has the pivot holes);
  - owner card: loaded length for lifts given for both flag positions (below).
- **Re-check 10b (11 Nov): all eight fixes hold; no blockers.** Its own small findings are in too: the stop H4 joins the grinding exemption (sheet 1, CB4-011); CB4-012 asks that nothing is proud of the push face (not "nothing proud at the mouth"); the slot gauge heights are worded alike in the three documents; sheet 2 note 2 says "no lip"; four label and leader clean-ups on sheets 2, 4 and 9.
- **Loaded length (estimate, catalogue pin lengths 178–216):** about 1410–1445 with the flags pushed back against the back bars (the figure the owner card already had), about 1505–1545 with them forward against the retaining bar (97 of free run on a 1219 frame). The owner card now gives both and says to push the flags back before a lift. The fit-check flags in the model sit 20 forward of the back bars (x 1295), inside that free run; nothing they pass depends on x.
- Documents dated 11 Nov. Totals: steel 62.66 kg, rolling 86.2 kg, cost ≈ €972.

## Board slots 58 (11 Nov, Edo: "Widen both we can still use it with mirrors anyway")

- **Why:** a Lightbridge C-100 frame is about 50 thick (the maker's published 1.97 in, not measured) and did not fit the 42 slots (38 between the felt strips).
- **What changed:** bays 163 / 58 / 58 / 163 (were 179 / 42 / 42 / 179). The centre divider bar stays at y 262; the outer two move 16 outward (y 188 and 336). Bar centres 74 apart. The mid bars, the gel tie's perforation positions (y 100 / 233 / 307 / 440) and the comb follow.
- **Capacity:** 24 flags (12 per bay, 13 of play) instead of 28. Each slot takes a bare C-100 frame (yoke off, out of its bag: 4 of play between 2 mm felt strips) or a mirror board (22 of play: it leans a little). A bagged C-100 (90 thick) does not fit a slot.
- **Shop documents:** slots 58 +1/−0, gauge 58 go / 59.1 no-go, bay batten 155, comb 74 c/c; sheet 1 says boards up to 50 thick. No brand named. Sheets 1, 2, 4, 5, 7 and 9, CB4-011 and CB4-012 now read these numbers from the model.
- **Unchanged:** weight (steel 62.66, rolling 86.2 kg), cost (≈ €972), DXFs, the retaining bar and every other part.
- **Felt:** 2 mm felt or rubber tape on the slot faces of the bars is the owner's to fit; it is not in the shop package. The owner card now says so.
- **Laden weight:** about 235–263 kg (was 247–277 with 28 flags); one person on the ramp still.
- **No free margin left:** 12 flags need 150, 154 with their 4 of play. The worst-case bay is the nominal 163 less 8.5 (slots at 59, group 1 off centre, the 490 at −3, plumb, rail and mid-bar straightness) = 154.5. So 58 is the widest slot that keeps 12 flags a bay. If the measured frame is thicker than 50, the choice is tighter flags (a 62 slot leaves them 0.5 in the worst-case cart) or 11 flags a bay.
- **3D explorer:** load presets now 24 flags + 2 mirrors and 24 flags + 2 C-100 frames; the page carries its own rule for hidden elements.
- **Cold check 11 (11 Nov): no blockers.** Applied:
  - bay go-batten 155, not 161: "bay − 2" left no margin once the 490, plumb and straightness tolerances stack (12 flags need 150); it is tried at the mouth and, at mid-bar height, along the bay;
  - sheet 4 draws the board as labelled, 32 x 1067 on the floor, in both views; the two label leaders pass under the dimension texts;
  - the note about a slim nozzle is gone (a standard one reaches between bars 58 apart);
  - sheet 1 calls the bays A and B, as sheets 2 and 4 do;
  - owner card: keep boards forward against the retaining bar when the cart moves (pushed back, only the mid bars hold them and the foot can skate up to about 27 cm across an empty bay); laden weight 235–263.
- Re-check 11b: the fixes hold. Sheets 2 and 5: dimension figures and label boxes are now opaque and drawn above every leader, so no leader strikes through a number or another label.
- The retaining bar's static load on a 13° ramp is now about 250 N (24 flags and two mirrors; it was 280 N with 28). The 750 N design shove stands.

## Review 03: production readiness (12 Nov, Edo: "lets just keep it the way things are, can we do a pass to confirm that everything is ready for production?")

- **Design frozen:** slots 58, 12 flags a bay, 86 kg. Five independent reviewers looked at the package cold: a numbers checker, a document controller, a fabrication foreman, a structural and transport engineer, and a key grip / design-language reviewer. Reports in the session scratchpad, `review03/*/report.md`.
- **Verdict:** all five said "ready after fixes". None found a part that would be made wrong or can't be built. The one hygiene blocker was in file properties, not on any printed page: tool names in the PDF, workbook and DXF metadata.
- **Fixed (routine, no change to looks, weight or cost beyond the lines below):**
  - File properties: author Edoardo de Armas, language es-ES, no tool or library names (PDFs, workbook and its comment authors, DXF headers). `tools/meta_clean.py` runs on every rebuild, and the hygiene scan now checks properties too.
  - Hints at a baseline design removed: sheet 3 "el único añadido de esta hoja", "+90 … (E)", "sin lengüetas/pestañas"; sheet 5 "Descartado…".
  - Sheet 2 no longer draws the crate-box drains that were dropped on 5 Nov. All its parts carry balloons (B1, B2, K1, S2, B5, B6, C1, C2 added), and sheet 4 adds K2.
  - Cross-references by sheet number, not by nickname. R1/R2 mean rivets only: radii are now written "radio 1", and the bend list has an "inside radius" column with plain numbers. File names printed with a plain x.
  - Welds: the push-post feet are welded on four faces, with only the push face dressed. The long's outer wall to each caster bar gets a flush seam along the full 175: it carries the caster's couple (engineer: 11 against 74 MPa at 2 g). The D2-to-F6 fillets and the back bars' end fillets are not ground. Tube seams face inward, never on post A's push face.
  - Slots and bays: a 74 pitch comb could leave a slot at 57.5 (tube 16 ±0.5), so the jig is now two 58.5 spacers. The bay go-batten is 154 (the tolerance stack gives 154.25). At mid-span (x 660) the mid bars are free, so only a 56 go-gauge is tried there.
  - Retaining bar: a 4.7 shim between bar and H3's ceiling when H3 is set (the magnet's seat). Ø9 marked on the lower rail's real centre line. N9 at 5 N·m with low-strength thread-locker. M1 set 0.2 off the hanging painted bar with a feeler, so the swinging bar can't strike it. The record asks that M2 holds 2 kg.
  - **Crate-box knobs captive (foreman's catch):** each knob needs about five turns to come out, and the 80 mm lanyard wound round it and bound after about one. The lanyards L1 are gone. An O-ring N11 (5 x 1, outside Ø7) on each stud behind the tab keeps the unscrewed knob in the box, and the conical washers are bonded to the knobs. −€7, the same function, nothing visible. The Ø4 holes stay as hanging points for coating.
  - DXFs: R5 on the free corners of the tray wings (6) and the pan lips (8), R3 on the caps, R2 on H3's three exposed corners. These were asked for in the notes but missing from the flats. A1: matrix V12 max (holes 6 from the bend).
  - Coating: thickness read on flat outer faces, none over 160 µm (120 was unachievable on a tube weldment); powder reference recorded; vents and F3 holes taped for blasting; zinc primer on the caster-bar tops and the tray above them before the tray goes on; H2 hung by its Ø10.3; rivet holes may be cleared with a 4.9 drill.
  - Paperwork: print at A3 100 %; workbook tabs set to A4 landscape, fit to width, with a CB4-013 header; CB4-012 adds the swivel's pedal sweep (≤ 225, before S2 is cut), finish appearance against an approved sample, packing, the rigid casters' valves outboard, and a line for the client's contact and the delivery place; the B6 knob hole is marked with a transfer screw and drilled with the box off (not through the nut); Pesos D13 names the rigid as the estimated caster; payload wording: "250 kg on a smooth floor, set by the casters" (it said "set by the frame": the engineer shows the casters govern, S = 1.78 at 250 kg on three wheels).
  - Sheet 3 gives the ladder jig from the post foot (545.5 / 812 / 1249 / 1339). Sheet 8 gives B1's notches from the cut end and F1's holes from the post foot. Small stale values corrected: mid bars 437 lower, pins z 622–641, rolls x 75–1295.
  - Stock: a 100 mm margin on cut lengths (15x5 now 2 m, 25x5 2.5 m). R2 is ordered as 6 long + 4 short.
- **Emails** rewritten shorter (about 300 words each, ustedes). They now give the print scale, the half crates lent for the trial fit, the finish question, transport to Sabadell, and that the inspection record is part of the order. `[fecha]` and `[teléfono]` are left for Edo. Still unsent.
- **Owner card:** ratings, load both bays (one bay alone tips at 11.5°), keep flags as well as boards forward when rolling, never drop the bar, half crates ≤ 18 kg, bungee across the box, captive knobs, ramp force 450–700 N (360–450 with crates and boards off), pull by a far post (not the 25x5 bar), liftgate rule, mouth strap hand-tight, water in the box and pan, end play 0.2–0.5, spares list.
- **Labour:** the Review 03 foreman estimates 53 h for one cart plus about 5 h of coating, against 38.5 h at Review 02. The internal workbook now carries the range: €1,850–3,200 at €35–60/h for 53 h.
- **Left for Edo (before fabrication, not before quoting):** the retaining bar's stop H4. A free drop of the bar (3.3 J) can hit H4 with an estimated 2–5 kN; H4 (flat 20 x 3, welded top and bottom) bends at about 1.8 kN. Option A: flat 50 x 3, the full post depth, welded top, bottom and back end. It bends at about 4.4 kN, keeps the 546 width, and costs +0.03 kg and €0. The stop sits near the bar's centre of percussion, so the pivot and its rivet nut see little of the blow either way.
- **Marginal, no change:** the lower back bar F5 (flat 25x5) under a 0.8 g van stop if the flags bear on it alone (about 185 MPa once their feet reach the tray wall 3 mm behind); nothing escapes.
- **Cold check 12 (12 Nov), on the Review 03 fixes: no blockers.** Its 8 fixes and 4 nits are applied:
  - lanyard wording left on sheet 8 and in the workbook;
  - M1 "about 0.8 proud" on sheet 9;
  - the sheet 8 file name, now a plain x: a two-line text ignores the font fix, so the intro is now two one-line texts;
  - Documentos tab page setup;
  - sheet 2 note 13 overran into the section below, so notes 11 and 13 are trimmed;
  - sheet 6 "radio 1";
  - spreadsheet-program traces removed from workbook.xml;
  - CB4-011 washer "pegada al pomo";
  - sheet 3 "(hoja 2, nota 11)";
  - every file dated 2026-11-11 (PDF, workbook and DXF properties);
  - the emails point at the Documentos tab.
- **Re-check 12b (12 Nov): the cold-check-12 fixes hold.** Its findings are applied and verified by script:
  - DXF dates were half a day early (2461356.0 = 11 Nov 00:00 in DXF's day count);
  - every zip entry (package, DXF zip and the workbook's parts) is dated 2026-11-11;
  - "Excel", a brand, is replaced by the file format (.xlsx) on sheet 1, in CB4-011 and on the Documentos tab; the hygiene scan now flags it.
- Every rebuild now checks: 0 missing translations, hygiene 0 hits (file properties included), CB4-011 2 pages, CB4-012 2 pages and 38 checks, 0 overlaps, 0 clashes, STEP 70 parts, no text on the title strip.
- Totals after Review 03: steel 62.66 kg, aluminium 6.35, fasteners 0.59 (lanyards out), rolling 86.2 kg, cost ≈ €967.
- **Stage 2 (status → PARA FABRICACIÓN, Rev. 02):** status box on all 10 sheets and every document, new revision row and dates, file names; take out the quoting text (sheet 1 notes 6–7, "el taller lo confirma al presupuestar", the "presupuestar también 3" header); state the decisions instead (primer, who supplies the casters, martelé or RAL 9005, B4 by laser or bar, quantity); close every "(confirmar)" with the real values (caster plate thickness and N2 length, hole pattern, rivet lengths, N8 and weld-nut holes); fill in the order number, delivery date and place, and the client contact.

## Board slots 68 (13 Nov, Edo)
- **The measurement:** Edo taped his C-100 frame at 60 mm at its thickest, pads and yoke included ("the pads don't go over the yoke, 6 cm is the thickness of it all"). The maker's 50 was nominal. The 58 slots (54 clear with felt) do not take it.
- **The choice:** Edo picked wider slots over carrying the frames in the flag bays (12 flags in all) or off the cart.
- **Model:** `bays=(153, 68, 68, 153)`.
  - D1 at y 178–194 / 262–278 / 346–362; the centre bar does not move. Bar centres 84.
  - 11 flags per bay, 22 in all (137.5 in 153, 15.5 play).
  - Slot 68 +1/−0: 64 clear with felt, so a 60 frame has 4 play and a 32 board 32.
  - Sheet 1 says boards "up to 60 thick".
- **Gauges, from the model:**
  - slot gauge 68 go / 69.1 no-go;
  - bay go-batten 144 (the stack gives about 144.25 for 141.5 needed);
  - spacers 68.5;
  - mid-span go-gauge 65 (66 until re-check 13b).
- **Follow from the model:**
  - A2 rivets at y ≈ 100 / 228 / 312 / 440;
  - the long section on sheet 4 at y 228;
  - G2 spans 153 / 68 / 68 / 153.
- **Unchanged:** every part, the cut list, weights (steel 62.66, rolling 86.2), cost ≈ €967, the DXF outlines, dates.
- **68 is the widest slot that still holds 11 flags a bay with margin** (70.5 at zero margin). Wider means 10 a bay.
- **Owner card:** 22 flags; laden 229–256 kg (24 flags were 235–263); one person on the ramp (314–341 kg); the yoke rides on the frame and should clear the gel shelf (bed bars about 1245 above the floor; the yoke top is a photo estimate, about 1065–1185, so 60–180 to spare).
- **Explorer:** the C-100 scenario is drawn 60 thick and labelled as measured, pads and yoke included; the yoke is not drawn.
- **Translations:** 23 number-only changes were carried by `tr/automap.py`. Two wrong swaps were fixed by hand: sheet 1's "12-13 rollos finos … 8 Ø58" and sheet 7's "primera bandera en y 28.5". Every Spanish line was then checked to carry exactly its English numbers.
- **meta_clean** now writes the workbook's core properties from scratch: an openpyxl-style source broke the earlier regex.
- **Cold check 13** (independent agent): READY AFTER FIXES. The shop package was right as it stood: no stale 58/163/154/24-flag values, drawings match the model, tolerance chain closes. Four findings, all fixed:
  1. Owner card clear height: measured to the gel shelf's bed bars (about 1245 above the floor), not the tie (1255).
  2. Explorer: "pads on, yoke off" changed to "pads and yoke included; yoke not drawn".
  3. DXF files: the CREADO / GUARDADO dictionary values carried the library version and the real save time; `_scrub` now writes the issue date.
  4. Mid bars D2 straight within 1 sideways (was 2): the 66 mid-span gauge in a 68 slot assumes no more than 1 bow per bar. Sheet 4, CB4-011 and CB4-012 now agree; the side rails stay at 2.
- **Re-check 13b** (independent agent): READY. All four fixes confirmed; every other page pixel-identical; DXF geometry unchanged. One nit taken: with every tolerance at its limit (D2 tubes 16.5 on 15.5 D1 bars, each bowing 1 inward) the mid-span gap can be 65.5, so a 66 go-gauge could reject a cart built in tolerance. The mid-span go-gauge is now 65 (61 between the felt, still clear of a 60 frame) on sheet 4, CB4-011 and CB4-012.

## Final pass before quoting (16 Nov, Edo: "tripple check that everyting is good since i want to start sending emails for quote this week")
- **Edo's decisions:** stop H4 in 50 x 3; quote from Metalcar and Curvat only; no reply-by date and no phone in the emails.
- **Stop H4:** flat 50x3 S275JR, 32 long, x −13 to 19 (lapping 19 of post A), z 175–225, on post A's outer side face; a=1.5 on three sides (top and bottom 19 each, back end 50). The lap is 19, not 22, so the back weld sits on the flat of the post face and not on the tube's corner radius (check A). Tacked with the bar hanging, welded with the bar moved aside. About 2.5 times the old stop's bending strength (yield load ≈ 2.9 kN against ≈ 1.2 kN; weld group ≈ 3.6 against ≈ 1.1 kN). It still does not survive a free drop of the bar from horizontal: "lower it by hand" stays the rule.
- **Totals now:** steel 62.68 kg, aluminium 6.35, rolling 86.2 kg; bar + keeper + stop 1.33 kg; internal cost ≈ €968.
- **Three independent checks** (stop change; whole-package sweep; emails read as the fabricator) plus a re-check of their fixes. Fixed from them:
  - sheet 1's top dimension: the 1403 is with a swivel swung out toward the handle end ("girada hacia fuera (lado de las asas)");
  - CB4-012 check 26 points to sheet 1, note 5 for the radius 5 (was CB4-011 §6);
  - sheet 8 shows 0,04 kg for the 50x3 row (was 0,0);
  - CB4-011 §5 i): H4 tacked with the bar hanging, then welded on three sides with the bar aside;
  - emails: Metalcar's opening no longer states in-house coating as fact; "los dos brazos del perfil en 5 ±0,2 de grueso; si no, díganme qué tolerancia garantizan"; the inspection record explained as a tape-rule-and-gauge checklist, "si no puedo ir, siguen adelante"; shop makes the simple gauges and templates; "R45 en el eje".
- **Not a defect, noted:** the package gives powder as 80 µm nominal (none under 64, none over 160), not "70–90".

## Open items
- Decided 5 Nov (see above).
- Still to measure or confirm:
  - caster plate thickness of the bought pneumatic casters (M8x25 suits 1–7 mm) and the rigid's weight and both prices;
  - Edo's half crates ≤ 167 tall;
  - his van sill height;
  - the ramp's 400 daN rating against the loaded cart plus two people.
- Board slots: settled 13 Nov at 68 (section "Board slots 68"), from Edo's tape measurement of his C-100 (60 with pads and yoke).
- The quote emails (Metalcar, Curvat; Spanish, ustedes) are final as of 16 Nov and not sent: no reply-by date and no phone (Edo's choice). Send the six loose files, not the package zip (a zip inside a zip can be filtered).
- Retaining-bar stop H4: decided 16 Nov, 50 x 3 (section "Final pass before quoting").

