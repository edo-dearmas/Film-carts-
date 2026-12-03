# 4x4 flag cart: design review and weight pass (rev O → rev P)

1 Nov 2026. Two independent checks: a geometry audit (every part against every part, clearances, structural checks) and a fresh-eyes review by a second agent that had not seen the design being built.

## Mistakes found and fixed in rev P

| # | Problem | Fix |
|---|---|---|
| 1 | **Caster bolts had nowhere to go.** The caster plate was centred 50 mm in from the side, so one row of bolts fell under the 50x25 base rail and the other under the floor with 25 mm of headroom. The plate also overhung the side by 7 mm. | Plate turned so the 4 in side runs across the width (inside the body). Per caster: 2 bolts through the pad and the base rail in welded Ø12 sleeves (nuts on top of the rail, which is exposed above the floor), 2 bolts into M10 weld nuts on the pad top, fitted before the floor sheet. Pad 125x110x6. |
| 2 | **Retention rod at flag-pin height.** The rod sat at the lower-rail height, about 900 mm AGL, which is exactly where a mid-side pin on a 4x4 frame sits when the flag stands on edge. Most 4x4 frames have the pin mid-side. The rod could not be fitted with flags loaded. | Rod raised to 1012 mm AGL (between the rails), 120 mm above the pins. Still well inside the flag edge. |
| 3 | Retention rod had a knob on one end and nothing on the other; it could walk out. | Ø4 cross-hole and lanyarded R-clip on side B. Rod runs in Ø21x2 sleeves welded through both uprights, so the Ø17 hole no longer weakens the 25 mm tube. |
| 4 | Gel-deck long tubes were modelled passing through the four uprights; the cut list said 2 x 1320. | Cut between the uprights, 2 x 1270. |
| 5 | Gel gate modelled as a solid bar (1.6 kg on paper, 0.5 kg real); no hinge or latch defined. | Tube. Pivots on M8 shoulder bolts in welded bosses, held up by a lanyarded Ø6 pin. |
| 6 | Gel-deck closure plate only touched one tube along a 21 mm strip. | Plate now spans both end tubes, welded top and bottom. |
| 7 | Divider top rails ended in mid-air at the far end. | 16x16 tie across the far end. |
| 8 | HDPE strips started 30 mm in from the mouth: flags climbed a 3 mm step. | Strips run from the mouth with a 45° lead-in; fixed with M5 screws in rivnuts. |
| 9 | Stock list under-counted 16x16 tube (9 pieces of ~1.25 m need 3 bars, not 2). | First-fit packing with a kerf allowance. |
| 10 | Cut list dropped a dimension on vertical plates and gave the pan's folded size, not the blank. | Fixed. Weld-on hardware (sleeves, weld nuts, bosses, rivets, straps, studs) now listed on sheet 2. |
| 11 | Payload label 270 kg was marginal on the three-wheel rule (3 x 113 kg casters minus the cart). | Label 250 kg. |
| 12 | Drawing note promised gussets at the caster corners that don't exist; PVC tubes, HDPE strips and the pan had no stated fixing. | Notes corrected and completed. |

## Weight pass

Every change is backed by a calculation (S235, yield 235 MPa).

| Change | Saving | Check |
|---|---|---|
| Floor 1.5 → 1.2 mm | 1.5 kg | Panels are 206 x 330 between the divider rails and cross-members: 0.7 mm sag under 145 kg/m². |
| Top pan steel 1.2 → aluminium 5754 2.0 mm, riveted | 3.2 kg | Stiffer than the steel pan (1.5 vs 2.5 mm sag under 3 full crates). Needs rivets and paint/nylon isolation; Metalcar works 5754. |
| Gel bed bars 40x4 → 30x3 | 1.1 kg | 11 MPa, spans ~200 mm. |
| Caster pads 130x125 → 125x110 | 0.5 kg | 92 MPa at 6 mm under a doubled dynamic load. |
| Deck longs 1320 → 1270, gate as tube | 1.2 kg (paper only) | — |

Rev O: 62.6 kg steel, about 81 kg with casters. Rev P: 51.5 kg steel + 4.2 kg aluminium, about 74 kg with casters. Backstage's G-01 MINI is 63 kg but has no gel deck (ours is about 13 kg: 6 PVC tubes, bars, raised frame, gate, plate) and no crate-rated pan.

### Checked and kept as they are
- Base long sides 50x25x1.5: 74 MPa and 1.6 mm sag at full payload.
- Uprights 25x25x1.5: buckling factor 36.
- Top frame 25x25x2.0: 107 MPa with a 90 kg person standing mid-span; 1.5 mm wall would be 134 MPa. Kept at 2.0 because people stand on carts.
- Retention rod Ø16 solid: 67 MPa on a 200 N flag surge; a tube would save 0.5 kg but needs a plugged end for the knob. Not worth it.
- Dividers 16x16x1.5: a thinner wall saves under 1 kg and dents.

### Further options, not applied
- Lighter casters: 8 in semi-pneumatic save about 3 kg over 4-ply pneumatics. A buying choice.
- Aluminium floor: saves 4 kg but the floor takes dropped gear and sliding frames, and it is the base frame's diaphragm. Not recommended.
- Dropping the gel deck saves about 13 kg and brings the cart to about 60 kg.

### To verify on your own gear before cutting
- Where the pin is on your 4x4 frames, and how long it is (the rod height assumes mid-side pins, which also clears corner pins).
- Flag thickness (14 per bay assumes 12.5 mm).
- Mirror board thickness including the folded yoke (slots take 34 mm).

## Rev Q (1 Nov 2026): clean cart, stronger base

Edo's call after seeing rev P: no rod across the front, no welded tabs on the rails, and the base needed a proper look.

- **Retention rod removed** (with its sleeves and R-clip). The production cart it is based on has nothing across the open end either: flags are held by the bays and the pusher stands at the open end. Strap the load for truck transport.
- **Catch tabs removed.** Nothing is welded on the cart for accessories. If an accessory is ever fitted, a Ø9 hole is drilled through the outer wall of the upper rail at the station and the hook pins into it (accessory document rev B). Baby pins would go on bolt-on corner brackets, bumpers on through-bolts with sleeves.
- **Gel gate** is now a lift-off 20x20 bar whose ends drop into two 3 mm folded cups on the push faces of the uprights. No pins, no bosses.
- **Base:** 5 cross-members instead of 3, with two of them on the caster lines (x 185 and 1205). Each caster pad is now welded to the long side and to a cross-member, and the floor panels shrink to 255 mm. Sheet 2 shows the base from below with the caster bolt pattern. +1.1 kg.

Cart: 51.2 kg steel + 4.2 kg aluminium pan, about 73.5 kg with casters.

## Rev R (1 Nov 2026): flag gate and caster beams

- **Flag gate.** Edo wants something across the open end after all, the type he has used: a slim bar pinned on one side that swings across and locks on the other. Backstage does both a removable rod (MINI 10) and a "Door Swing Bracket" that pivots on one corner post and latches on the other (Coaster carts). Ours: 40x20x2 RHS with Ø20 round-bar knuckles, in front of the push face at 992–1032 mm AGL. Hinge on a permanent Ø10 pin through two 6 mm tabs on upright A; latch with an Ø8 ball-lock pin through the same tabs on upright B. That band misses mid-side flag pins (~890 AGL), corner pins (near the floor or the top) and the D-handles (from 1089 AGL). It closes the mirror slots too. 54 MPa with 60 kg of flags thrown against it. +1.3 kg.
- **Base back to 3 cross-members**, but two of them are now caster beams: 50x25x2 RHS laid flat on the caster lines (x 185 / 1205), so each caster pad is welded under the long side AND the beam and the caster centre sits directly under the beam (23 MPa in the beam under a doubled caster load). One 25x25 cross-member at x 660. The divider floor rails are stitch-welded to the floor as stiffeners, so the 1.2 mm floor holds over the ~500 mm spans (about 0.6 mm sag with flags and mirrors). Same weight as rev Q.
- Casters re-drawn as real 8 in casters (swivel head, formed fork, axle, hub) so the renders don't make the base look flimsy.

Cart: 52.5 kg steel + 4.2 kg aluminium pan, about 75 kg rolling.

## Rev S (1 Nov 2026): caster bars, as on the Backstage

Edo didn't think the wheel support looked right and asked how it's supposed to look. The Backstage G-01 MINI product photo answers it: under the deep base tray, at each pair of wheels, there is a separate black bar running across under the frame, and the caster's galvanised plate bolts to the underside of that bar.

- **Caster bars:** RHS 120x40x2.5 laid flat **under** the frame at x 185 and 1205, 530 long (5 mm in from each side), welded all round to the underside of both long sides. Each caster bolts straight to the bar with 4 x M10 into weld-in threaded bosses (Ø16 x 20), so there are no nuts or sleeves to reach and the casters come off from below. 5 MPa in the bar under a doubled caster load; the tyres clear the bar by 43 mm.
- **Removed:** the caster pads and the two 50x25 in-plane caster beams. The floor plane keeps just the end rails and one 25x25 cross-member in the middle.
- **Track 436** (was 440) so the 4 x 4 1/2 in caster plates stay inside the 540 body.
- **Height:** base underside 286 mm off the ground (+34), floor 312, overall 1734 mm. Internal dimensions unchanged.

Cart: 54.4 kg steel + 4.2 kg aluminium pan, about 77 kg rolling.

## Rev T (1 Nov 2026): caster bar height

Edo: the height of the caster bars didn't look right. Measured on the Backstage product photo against the 8 in tyre, their bar under the tray is about 10 mm tall: a heavy flat bar, not a tube. The 40 mm tube in rev S was four times too tall and lifted the whole cart.

- Caster bars are now **flat bar 120x10** under the frame at x 185 / 1205, 530 long, welded all round to both long sides. Casters bolt from below with 4 x M10x16 into holes tapped through the bar (tap before welding). No inserts, no nuts. 30 MPa under a doubled caster load.
- Base underside back to 256 mm off the ground, floor 282, overall 1704.
- An 8 mm bar would save 2 kg and still hold the thread; kept at 10 mm to match the photo and give a full-diameter thread.

Cart: 57.6 kg steel + 4.2 kg aluminium pan, about 80 kg rolling.

### Base decision (1 Nov 2026)
Edo reviewed the base in section (floor flat at one level on the 2 end rails + middle bar; wheel bars 10 mm under the frame) and decided to keep the 5 crossbars for now. Options left open: A) wheel bars built into the frame as folded 4 mm channels, no middle bar (4 bars, flat underneath, ~3 mm floor sag fully loaded); B) folded 2 mm floor tray instead of the end rails (3 bars, +3 kg).

## Rev U (1 Nov 2026): far-end floor lip

Edo asked for a lip at the far end to stop the flags. The far crossbars stop full 4x4 frames, but the first 600 mm above the floor was open at the far end, so cutters, 24x36s or a floppy's folded leaf could slide out underneath. The Backstage tray's rim also runs round the far end.

- Far end rail is now 50x25x1.5 on edge, the same as the long sides: a 24 mm lip on three sides of the floor (21 mm above the HDPE), open at the push end for loading. Flags, lip and crossbars all stop at the same plane.
- Floor sheet (1295 long) and the divider floor rails butt against the lip and are welded to it. Ø10 drain holes at the far end of every bay and slot matter more now.
- +0.2 kg. Cart: 57.8 kg steel + 4.2 kg aluminium pan, about 80 kg rolling.

## Rev V (1 Nov 2026): simpler top structure, detailed design set

Edo: the top over the gels and crates had too many crossbars. It had 12 crosswise members; it now has 7.

| Kept | What it does |
|---|---|
| Top ends (2), 25x25x2.0 | Close the top frame that carries the pan; 2 mm wall because people stand on carts |
| Pan supports (2), 20x20x1.5 at x 495 / 825 | Under the middle crate's seams, take the pan rivets |
| Gel bed bars (2), flat 30x3 at the mouth and mid-length | The gel tubes rest on them |
| Far plate, 3 mm, full height from the deck to the pan | Closes the gel deck, stiffens the far top corners; its 30 mm folded foot is the third tube support and carries the divider top rails |

- **Removed:** 2 of the 4 pan supports, the far gel bed bar, the deck-level far end tube, the divider top tie.
- **Pan** 2.0 → 2.5 mm aluminium 5754 to span the wider gaps: about 2.6 mm sag under a full crate (conservative).
- Gel tubes 1286 long (were 1288); 10 mm clear under the pan supports, 30 under the pan. One stainless strap at the middle bar.
- Flag gate band corrected to 996–1036 mm AGL in the notes (the drawings said 992–1032, a leftover from before the caster-bar change); mid-side flag pins ~895 AGL.
- Clash audit: 0 overlaps with 28 flags + 2 mirrors loaded.
- Cart: 56.2 kg steel + 5.2 kg aluminium pan, about 80 kg rolling (rev U 57.8 + 4.2).

**Design review set** (cart_4x4_design_set_revV.pdf, 9 sheets): sections cut from the 3D model, every member labelled in words with an ID (B base, F frame, D dividers, G gel deck, P pan, H handles/gate, C casters), heights table, base and top-structure sections, load cross-section and plan section, push-end and far-end details, member schedule. For design review; the 3-sheet quote set stays the one for Metalcar.

## Rev W (1 Nov 2026): equal pan supports, how the floor, gel deck and pan go on

- **Pan supports equally spaced** at x 445 / 875 (Edo's call). Rev V put them under the middle crate's seams, which only helps if the crates sit exactly there and left 460 mm end panels next to a 310 mm middle one. Now three equal 410 mm clear spans: pan sag about 1.9 mm under full crates (was about 3 mm in the end panels), wherever the crates sit. A third support would let the pan go back to 2.0 mm (−0.5 kg) but adds a bar.
- **Gel bed is 3 supports per tube**, all at 1559 AGL: flat bar 30x3 at the mouth (welded between the push uprights, hidden under the top end in plan), flat bar 30x3 at mid-length, the far plate's 30 mm folded foot. Spans 595 / 610. All three sit on the divider top rails.
- **Found while working out how the tubes go in:** the gel gate cups were inboard of the uprights and blocked the edges of tubes 1 and 6 (a slide-in check against the model confirmed it). Cups moved onto the push faces of the uprights; gate bar now 532 long. Every tube now slides in and out from the push end.
- **PVC tubes go in after powder coating** (PVC can't go through the oven): gel gate off, tube slides over bar 1 to the far plate, 1 x M5x12 pan screw up through bar 1. Captive between far plate, gate, deck longs and pan supports (10 above). No glue, no strap; a cracked tube unscrews and slides out.
- **Floor:** 1.2 mm sheet drops in from above between the long sides; plug welds Ø8 @ ~100 into the end rails and cross-member, stitch 25 @ 150 to the long sides and the lip; divider floor rails stitched on; after coating, rivnuts + HDPE strips (M5 csk).
- **Pan:** aluminium, laid on the coated top frame, Ø4.8 sealed blind rivets @ ~100 into the top longs, top ends and both pan supports, nylon washers.
- Order of work: base frame → floor → frame, dividers, gel bed, pan supports, tabs, cups, handles → powder coat → PVC tubes, rivnuts + HDPE → pan rivets → casters, gates.
- Clash audit: 0 overlaps empty and with 28 flags + 2 mirrors. Cart 56.3 kg steel + 5.2 kg aluminium, about 80 kg rolling.
- Design set now 11 sheets: new sheet 6 (gel deck: bed plan with tubes removed, sections through the mouth bar and along a tube) and sheet 7 (assembly order with step renders and the floor and pan joints).

## Rev X (1 Nov 2026): production review fixes

Edo asked for a production review (faults, improvements, readiness). Full review: `claude/production-review-revX.md`. Changes made:

- **Divider mid rails (D4).** The divider top rails sit at deck level, 36 mm above a 4x4 flag's top and 128 above a mirror's, so from rev J onward nothing held the flags or mirrors sideways above the 16 mm floor rails: the load could lean under the top rails, 14 flags onto each mirror. Each divider now has a 16x16x1.5 mid rail with its underside at 840 (1096 AGL, the upper side-rail / far-crossbar height), welded to the divider upright at the mouth and to the upper far crossbar. Flags held at 2/3 height, mirrors at 78%. Felt goes on the floor and mid rails of the mirror slots. +2.6 kg.
- **Caster bolts.** The outer bolt row of each caster (y 18.7 from the side) sits under the 50x25 long side, so a bolt could not protrude above the 10 mm bar: M10x16 gave only 7.5 mm of thread with a 6 mm plate and washer. Now Ø12 clearance holes in the long sides' bottom wall over that row and M10x25 bolts, full thread in the bar.
- **HDPE.** 1285 mm of HDPE moves ~6 mm over 30 K. Strips now in two pieces per bay (632 + 647, 6 mm gap at x 640), csk M5 in Ø8 oversize holes, snug.
- **Holes in the STEP.** Floor drains Ø10 (+Ø12 through the HDPE), far plate drains Ø8 per tube, 24 x Ø7 rivnut holes, the Ø12 bolt clearances. The caster bar's 8 tap-drill holes were already there.
- **Gel tube fixing** changed from a pan screw into 1.8 mm PVC to an M5x16 + nyloc inside the tube (reachable from the mouth).
- **Notes added for the shop:** tolerances (bays 181 +2/−0, slots 40 +1/−0, dividers straight within 1.5, caster bar undersides coplanar within 1), finish spec and masking (tapped holes, cups), buy the casters first and drill to them, casters rated ≥ 125 kg each (many 8 in pneumatics are 75–100), puncture-proof preferred, the pan is not a step.
- Audits: 0 overlaps empty and with 28 flags + 2 mirrors; every tube still slides in from the push end. Cart 58.8 kg steel + 5.2 kg aluminium pan, about 82 kg rolling.

Open calls left to Edo (see the review): lip at the push end (anything under 711 mm tall slides out under the gate over the flush push rail), floor 1.2 vs 1.5 mm, pan 2.5 vs 3.0 (people standing on it), crate load limit on top (tip angle 10.9° sideways with 3 x 25 kg up there, 14.6° with empty crates), caster type.

## Rev Y (1 Nov 2026): second reviewer's findings

An independent review (model and drawings only, no notes) confirmed the rev X fixes and added: zero clearances in the gel gate cups, gate tabs and latch hole (now 3 mm play, 44 between tabs, Ø11/Ø9); divider uprights stood on bare floor sheet past the end rail (now over the rail at x 9–25, plug-welded); push uprights to 2.0 wall for the handle and gate welds; handle reach 75 centreline (62 mm finger clearance); csk slots for the HDPE; tubes riveted instead of screwed; PVC wall 3.0 (EN 1329 series B); vent holes in closed tubes; pan drains at the corners; caster bar width to suit the plate; R-clip on the gel gate; lashing note. Full table in `claude/production-review-revX.md`. Cart 59.9 kg steel + 5.2 kg pan + 7.6 kg PVC, about 85 kg rolling; 0 overlaps empty and loaded.

## Rev Z (2 Nov 2026): weight

Edo: 86 kg is way too heavy; the target is Backstage's 63 kg. Breakdown showed the gel deck was 7.6 kg of PVC pipe plus steel, the dividers 10.4 kg of tube, the caster bars 10 kg, and the top frame/pan sized for a person and 25 kg crates. Decisions: crates on top will be light (fabrics, modifiers), and the gel separators can be rope.

- **Gel shelf instead of tubes.** Rolls lie on the two bed bars and the far plate foot in 6 lanes between 5 Ø4 elastic cords, each from a Ø5 hole in the top end push down to a Ø5 hole in the far plate (35 above the bed). Far plate 1.5 mm. −8.4 kg.
- **Dividers in Ø8 round bar** (as the production cart): upright, floor rod, mid rod, top rod, plus a post at x 660. Bays 193 (18 mm spare for 14 flags). −2.9 kg.
- Top frame 25x25x1.5, pan 1.5 mm aluminium, floor 1.0 mm, caster bars 120x8 (0.8 D thread, fine for the load): −5.6 kg.
- Result: 52.0 kg steel + 3.2 kg pan + 1.5 kg HDPE + casters ≈ **69 kg** (rev Y 85). Backstage 63 with no gel shelf and one centre slot. 0 overlaps empty and loaded.
- Not changed: push uprights 2.0, side rails, base 50x25, lip, gate. Options left: push uprights back to 1.5 (−0.8), drop the far crossbar pair to one (−0.5), semi-pneumatic casters (−3).

## Rev AA (2 Nov 2026): the production cart plus a gel shelf, nothing else

Edo: "Why did we deviate off the Backstage design? The only thing we wanted to add was the slots for the gels. Everything else should be the same." Fair. Every review round had added engineering to a cart that has been in production for decades. Stripped back:

- **Dividers exactly as the original:** 3 bars at the mouth (standing on the push end rail), 3 floor rods stitch-welded to the tray, 3 top rods at deck level under the gel bed bars. No mid rods, no posts, no far ties. Ø8 round bar.
- **Bare tray with a 24 mm rim all round** (both end rails 50x25 on edge). No HDPE, no rivnuts; flags tip in over the rim and slide on the paint, as on the original.
- **All uprights 25x25x1.5**, top frame 1.5, pan 1.5 aluminium, caster bars 120x8.
- Kept because Edo asked for them: the gel shelf (bars + cords + far plate + gate, about 7 kg) and the swing flag gate (1.2 kg). Backstage has neither.
- 48.3 kg steel + 3.2 kg pan + casters ≈ **64 kg**; Backstage 63. Zero overlaps empty and loaded.
- The production-review findings about the dividers (flags can lean under the top rods) and about the open push end now apply to this cart exactly as they do to the original; that is the trade the original makes and it works in the field.

## Rev AB–AC (2 Nov 2026): the base measured from Backstage's own drawings, one part at a time

Edo: work one part at a time, each with a dimensioned sheet and a sign-off; triple-check; show every measurement of the base; and stop guessing how these carts are built. The catalogue page's CAD drawings were rasterised at 600 dpi and measured against the printed 102 cm wheelbase and 21 in width; a web research pass confirmed that no maker publishes sections, gauges or weld practice. Everything is in `claude/film-cart-construction-knowledge.md`, in project memory and in the `film-cart-design` skill.

What the drawings say about the base, and what the model now is (rev AC):
- **A folded tray on a 25x25 tube under-frame**, not a frame with a floor dropped in. Tray floor 2.0 mm at 275 AGL (Backstage ~267), rim 50 mm on both long sides and the far end, **flush at the push end** (no rim: flags slide straight in). The far wall is the same 50 rim; my earlier 115 mm "stopper" was the rim plus the tube band read off a photo, now dropped.
- Posts 25x25x1.5 on the under-frame corners, outside the tray walls, flush with the frame.
- Three 15x15x1.5 divider bars at the mouth (x 10–25) at 57 c/c, floor to top frame; three 15x15 floor strips on the divider lines. Bays 180.5 / 42 / 42 / 180.5 (Backstage ~178 / 44 / 44 / 178 with 12 mm bars; 15x15 is the stock size). 14 flags per bay at 12.5 with 5 mm play.
- Under the tray, not visible on the original, standard practice labelled as such: three 25x5 flat bars on edge at x 342.5 / 660 / 977.5, equal floor spans of ~315 (rev AB had them at 420/900 when the floor sat at the frame bottom on the caster bars; with the tray on top of the under-frame the caster bars no longer touch the floor, so the bars were respaced).
- Caster bars 120x8 under the under-frame at x 185 / 1205 (wheelbase 1020, track 436), 8 x M10 tapped each, Ø12 clearances in the tube bottom wall over the outer bolt row.
- Drains Ø10 moved to x 40 / 1280 (they were over the end tubes and could not drain).
- Review against the saved skill (same day): wheelbase and track set to the measured 1024 / 444 (were 1020 / 436 from an older rev); with track 444 the outer caster-bolt row lands 14.7 in from the side, mid bottom-wall of the long tube, where at 436 the Ø12 clearance hole would have nicked the tube's inner side wall. The Ø12 clearances were on the sheet but not in the rev AC model (they were only cut in the old frame-with-floor branch); now cut in the under-frame longs. Caster bars to the full 540 width (edge distance for the outer tapped row). Added the shop note for the four open tube ends (caps) and vent holes before powder coat. Slots stay 42 (Backstage 44 with 12 mm solid bars; 12 solid for all nine divider members would add 5.7 kg, not worth it: the boards fit with 5 mm play).
- Base: 31.9 kg of steel (tray 13.5, caster bars 8.1, tube and bar 10.3) + casters ~10. Zero overlaps, zero clashes with 28 flags + 2 mirrors. Sheet: `base_sheet_revAC.pdf`.

Still to align on the next sheets (frame, dividers, gel shelf, top + pan, handles + gate): side rails and far crossbars as 25x5 flat bar on edge at 608–632 / 810–835 above the floor (ours are 25x25 tube at 635 / 840); one top frame at 1247 above the floor (ours has a deck at 1300 and a top frame at 1398 because the gel shelf sits between them, which makes the cart ~100 mm taller than the original); pan lip 50 (ours 25); handle reach 68 (ours 75). Weight check after the frame sheet: with the pan and rails matched the cart lands near 70 kg; the two levers if Edo wants Backstage's 63 are 1.5 mm tray/pan (−7) and caster pads instead of full-width bars (−5).

## Rev AC, second pass (2 Nov 2026): what the European sourcing research changed on the base

Five research passes (`claude/film-cart-skill-knowledge-gaps.md`) on what Europe changes. Base effects, all applied to the model and `base_sheet_revAC.pdf`:
- **Divider bars and strips 16x16x1.5** (15x15 is not a Spanish stock size); bays 179 / 42 / 42 / 179 at 58 c/c; 14 flags per bay with 4 mm play. +0.4 kg.
- **Caster pattern 105 x 80** (every European 200 mm caster: Blickle 140x110 with 105 x 75–80 slots, Tente 137x105, LAG, Alex PU; the US 4 x 4½ in pattern does not exist here). Rigid casters put the 105 pitch across the bar, so **caster bars 140x8** (+1.4 kg). Track 436 (Backstage 444) so the 80-pitch outer row lands mid bottom-wall of the long tube (y 12; at 444 the Ø12 clearance would nick the outer side wall); the plate sits 3 mm proud of the body.
- **Ground 243** (caster 235 + bar 8): floor 270 AGL (Backstage ~267), rim top 320.
- Caster decision: Blickle, 2 braked swivels + 2 rigids; VWPP soft puncture-proof 100 kg first choice (confirm the braked swivel is sold in Europe), P-series pneumatic 75 kg as the replica fallback, same holes. Payload label 175 kg with VWPP, 115 kg with pneumatics. No European pneumatic reaches the ≥125 kg the earlier notes asked for; solid rubber does but is harder and louder.
- Base now 33.6 kg of steel + ~10 kg casters. 0 overlaps, 0 clashes with 28 flags + 2 boards.
- Flagged for the frame sheet, Edo's call: the cart's height. The original is ~1,600 AGL and rolls upright into every high-roof 3.5 t van; the model with the gel shelf is ~1,700, which loses the Transit H2 and the 2010–24 Master. The 1,321 frame fits only an EN 81-70 Type 2 lift (by 12 mm over the handles).

## Rev AC, independent four-angle review (2 Nov 2026)

Four reviewers with no access to the designer's conclusions: a fabrication foreman, a drawing checker (every number re-derived from the model), a replica auditor (re-measured the catalogue drawings at 600 dpi, scale 1.723 mm/px from the 102 cm wheelbase, cross-checked on the 21 1/4 in width to 0.1 %), and a structural/use engineer. Reports in the scratchpad (`review_fabrication.md`, `review_checker.md`, `review_replica.md`, `review_structural.md`). No fabrication or structural blocker. Fixed in the model and `base_sheet_revAC.pdf`:
- **Build order** (foreman, the one real catch): the tray is the frame's full 1320 x 540 and cannot pass the cage once the posts are up; it goes on before the posts. Corner notches 27 x 27 (were 26, effectively zero clearance). Build order and a weld schedule are now note 11.
- **Divider bars flush with the push face** (replica: the original's bars are flush, ours were set in 9 mm): x 0–16 over the push end tube. **Floor strips run to the far wall** (x 16–1318) as the original's; they stopped 25 short.
- **Long-section span chain** printed 315 / 317.5 / 317.5 / 320 (a drawing bug: it chained bar start faces); now 315 / 312.5 / 312.5 / 315 everywhere, "four equal spans" wording removed.
- **Drains Ø8 at x 40 / 1286** (Ø10 could catch a 3/8 in flag rod; 1280 overlapped the far caster bar by 2 mm).
- Materials, datums, ISO 2768-mK, tapped-hole coordinates, bolt torque (M10x25 8.8 at 28 N m + threadlocker, 0.8 d engagement in S275 is thread-strip-limited at the catalogue torque, fine at 28), masking, R2 edges: note 12.
- Confirmed by the checker: every table row, chain, height and hole position derives from the model; Ø12 clearances lie inside the tube's bottom wall; 0 overlaps; 28 flags + 2 boards with 4 mm bay play. Replica auditor: everything else on the base faithful within ±3 mm (track 436 vs 440 ± 4, floor 270 vs 267); 16 vs 12 bars and 42 vs 44 slots are the labelled stock substitution.
- Not base changes, carried forward: (1) sideways tip angle 13° loaded, 11° with the swivels turned, 10° with 30 kg of crates on an empty cart: inherent to a 21 in cart, needs an operating rule and a label; (2) a 225 kg cart needs 50–73 kgf on a 11.5–17.5° ramp: two people or load after; (3) the flag gate must take ~1.5 kN (0.8 g van case) and holds nothing under 713 mm tall: gate sheet; (4) the structural reviewer measured the model's pan floor at 1,666 AGL (crate CG ~1,800): the top-frame height question for the frame sheet. Base 33.7 kg of steel.

## Rev AC, base third pass and frame sheet (2 Nov 2026)

The replica auditor's second run extracted the catalogue drawings as vectors (14.50 mm/pt, ±2 mm) and overturned two base items I had taken from pixel counts and a photo:
- **Kingpins at 117 / 113 from the end faces** (kingpin to kingpin 1090). The catalogue's 1024 is wheel to wheel with the swivel wheel drawn trailed inward; I had put the swivel plate where the wheel was. Fixed: `caster_x_push=117`, `wheelbase=1090`.
- **No caster bar below the band.** The original bolts its plates straight to the under-frame's underside; the cross member sits inside the 25 band. Fixed: caster bars 140x6 **let into** the under-frame through slots in the bottom of both longs, flush underneath, with 8 x M10 weld nuts on top (outer row inside the tube cavity, nuts welded before the bar goes in). −2.2 kg, −8 mm; ground 235 (= caster height), floor 262 AGL (original 267–274). Drains to x 35 / 1286.
- Left as they are, noted on the sheet: tray 2.0 (the drawing's line reads ~3.5; 2.0 keeps the weight), the auditor's moderate-confidence reading that the tray walls sit inboard of the posts (photo check later), floor strips 16x16 on the floor (the auditor reads 1/2 x 1 in flat on edge; stock substitution either way). Base 31.2 kg of steel; 0 overlaps, 0 clashes.

**Frame sheet** (`frame_sheet_revAC.pdf`): posts 25x25x1.5 z 25–1398 (1373); side rails and far crossbars **flat 25x5 on edge** flush with the outer faces at 608 / 810 above the floor (model z 635 / 837; AGL 870 / 1072 vs original 875 / 1077); three hook-keeper tabs 25x10 on the upper far crossbar at y 127 / 207 / 400 (far-end view); **cage top frame at 1247 above the floor** (z 1274–1299, four sides, AGL 1509–1534 vs 1514–1538) — the divider top rails now hang under it at 1258–1274 and the flags get the original's 28 mm; **pan frame** 25x25 at 1398–1423 over the posts, 124 above the cage frame = the gel-shelf layer (E, ~4 kg, +124 height). Frame 20.0 kg. Whole cart ~58 kg steel + pan + casters. The gel bed bar at the mouth was dropped (the cage frame's end tube takes the roll ends); the gel shelf sheet will re-set the bed, cords and gate on the new levels.

## Rev AC, frame: supervisor + four reviewers (2 Nov 2026)

Edo: "the top of the frame looks terrible, you can see a top cross support resting on the edge." Four reviewers (fabrication, checker, replica, structural) with the skill as yardstick, then a supervisor; reports in the scratchpad (`frame_review_*.md`).
- **What he saw, and what the original does.** The far-end view drew the pan-frame end tube without the long ends that close the corner, so it looked perched on the posts; and the end tube itself only met the post along an edge. The catalogue CAD (side and far-end views zoomed) settles the original's top: **two 25x25 longs lying on the post tops, full length, no end cross-members at the top at all; the pan sits on the longs and spans between them; the divider bars run up to the pan underside.** Two of the reviewers had read it as a four-sided frame between posts that run through; the drawings say otherwise.
- **Fixed:** all four end tubes deleted (pan level and cage level, −2.2 kg); pan longs 1320 on the post tops close them (Ø5 vent in each post, 1.5 caps on the four open long ends); cage level = two longs between the posts (M height, E that they are between, since the posts continue for the shelf layer). Upper far crossbar is **50 tall** on the original (two 25 bands in the CAD): flat 50x5 on edge at 837–887 (+0.5 kg), the three hook-keeper tabs now 25x5x30 lapped on its inner face, 8 proud. Far-end view redrawn with the long ends; "99 clear / 124 frame to frame" labelled; weld notes to ISO 2553 wording (a=2, flush side filled and ground), datums (push face, side A, under-frame underside), ISO 2768-mK, matched-set posts, bench-built side ladders; use notes (strap over the post lines, rails are not a step).
- **Rejected, with reasons:** posts through to the top with the frame between (not the original); mitred pan-frame corners (same); push posts 2.0 wall (original is 1.5, stress at 20 % of yield; distortion is sequencing); rails 25x6/25x8 (the only measured thickness is 5; the original's bar sees the same 13 kgf mid-span shove).
- Frame now 18.3 kg (was 20.0). 0 overlaps, 0 clashes loaded. Base sheet regenerated (divider bars now 1247 long, to the cage longs). Carried: cord anchors at the push end (were in the deleted pan end tube) → gel shelf sheet; divider top strips' 9 mm gap to their bar → dividers sheet; handle reach 68 → handles sheet; the skill's "top frame, four sides" line → correct at the next skill update.

## Rev AC, dividers sheet (2 Nov 2026)

Edo: no hook tabs (the original's three on the upper far crossbar are left off; nothing will hang there). Frame 18.2 kg.
Dividers as the original, on the new levels: three 16x16x1.5 bars flush with the push face (x 0–16, over the end tube), floor to the top of the cage longs (z 27–1299, 1272 long; the original's run to the pan underside, ours stop at the cage-long top because the pan sits 124 higher); three floor strips x 16–1318 (to the far wall); three top strips x 16–1293.5 at z 1283–1299, flush with the cage-long top, welded to the bar at the mouth, the gel bed bar at mid-length and the gel far plate (both E, gel sheet). Bays 179 / 42 / 42 / 179, bar centres 58; fit check 28 flags (4 play per bay) + 2 boards (10 play per slot), 0 clashes, 0 overlaps. Dividers 7.9 kg. The gel bed bar now lies on the cage longs and the strips (z 1299–1302); the gel shelf sheet re-sets the rolls, cords, far plate and lift-off gate on these levels.

## Rev AC, dividers: supervisor + three judges (3 Nov 2026)

Three judges (fabrication, checker, replica) and a supervisor; reports `div_review_*.md` in the scratchpad. No blocker; every number reproduces from the model; the divider is the original's geometry with the 16x16 stock substitution. Applied:
- Build order made consistent: floor strips stitched to the tray on the bench before the tray goes onto the under-frame; bars after the posts; top strips cut to fit and welded at the gel-shelf stage (base note 11 amended).
- Ø5 vent in each of the nine tubes before powder; only the three bar tops are open, capped flush; a=2 fillets at the bar foot (floor + strip) and head (top strip); the push-face seam ground flush with the post faces (gate datum).
- Tolerances the floor can hold: bays and slots +2/−0 at floor and strip level; bars plumb 3 over the height (the "slot +1/−0, plumb 1.5" were fiction).
- Relabelled: the original has no top strips (the CAD draws nothing under the pan; its bars run to the pan underside), so ours are E (they tie the bar heads and seat the gel bed). Floor strips: the CAD shows hidden lines 12 and 37 above the floor and the photos read ~12 tall; 16 is the stock, labelled; photo check logged.
- Rejected: 12 solid bars to restore the 44 slots (+3.9 kg; a board has 10 mm of play); bars stopped at 1283 with the strips lapped over (not the original's reading). Board drawn at its 1067, dims re-anchored at x 16, wording fixed.
- Carried to the gel sheet: the far-plate foot sits 7.5 below the top strips (foot up to 1283 or the strip lands on it). Dividers 7.9 kg, unchanged.
- Supervisor's second pass split from its first on one point: 12 mm solid bars and floor strips (the original's bar width is visible, 12–13, so strictly the replica choice), +3.4 kg, slots back to 46. Decision (engineer): keep 16x16x1.5 tube. The cart is already ~4 kg over the 63 + 8 target before the pan and casters, 12 solid is a distributor item not a shelf item, the boards have 10 mm of play, and the tube bar is 1.8x stiffer than the solid. Noted on the sheet as the labelled stock substitution; Edo can overrule for +3.4 kg. The lap-over strip at 1283 (same pass) stays rejected: with 16 bars the strip mouths close on the bar tops anyway. Tolerance wording adopted: bays 179 +2/−0 gauged from the post faces, slots take the remainder, never under 42.

## Rev AC, dividers re-set on the Grip House pattern (3 Nov 2026)

Edo, after the Grip House Mini 4x4 Cart Basic: no floor strips; horizontal supports tied to the back-end support hold the middle sections. Applied as E (deviation from the replica by his choice): the three 16x16 mouth bars stay (flush, floor to the cage-long top); floor and top strips deleted; one 16x16 mid bar per divider line at the upper-rail level (z 837–853, 810 above the floor), from the mouth bar to the inner face of the 50-tall upper far crossbar (x 16–1315, 1299 long). Flags held at 2/3 height, boards at 76 %, bare floor to slide on. Dividers 7.9 → 5.3 kg (−2.6). 0 overlaps, 0 clashes with 28 flags + 2 boards. The bar heads are free at 1299 until the gel-shelf sheet ties them at the mouth (that tie also anchors the cords and seats the gate). The Grip House photos could not be opened from here (computer not linked; image hosts blocked); the mid-bar height is my reading of Edo's description, to be checked against the photos.

## Rev AC, Grip House photos read, stopper added (3 Nov 2026)

Edo attached the three Grip House Mini 4x4 Cart Basic photos. What they show: three vertical bars at the mouth from the floor to the top frame's push-end member; **horizontal supports only at the upper-rail level**, one per divider line, from the mouth bars to the upper far crossbar (the side view shows them stacked behind the upper rail; nothing behind the lower rail); **bare floor**; the floor sits inside the frame so the frame's push-end member forms a **~25 mm stopper at the mouth**; rails at ~46 % and ~77 % of the cage height (ours stay at Backstage's 608 / 810); folded combo-stand hooks under the far upper crossbar; an underslung box between the wheels. The mid bars as built match. Edo's "frame stopper the same height as the frame": applied as a 25 mm wall folded up from the tray's push-end edge between the posts (E; the original is flush), +0.2 kg; the divider bars move behind it to x 2–18. Flags lift 25 over it; it stops them creeping out on a ramp. Base 28.7 kg (floor strips gone), dividers 5.3, frame 18.2: 52.2 kg before the gel shelf, pan, handles, gate and casters. 0 overlaps, 0 clashes.

## Rev AC, under-floor crate box (3 Nov 2026)

Edo: the Grip House under-floor box, for two medium milk crates, with a guide in the middle so they don't slide. Applied (E): 1.0 mm folded open-top box 800 x 540 x 125 deep slung under the under-frame between the wheels (x 290–1090: 8 mm clear of the swivel sweep at 282, 17 clear of the rigid wheels at 1107), walls welded under the longs, a 16x16 guide across the middle of the floor, 4 x Ø8 drains. Sized for two 400 x 300 Euro boxes crosswise (147.5 tall: they rise 25 into the open under-frame between the 25x5 bars, with the bar at 660 above the guide); US half milk crates (165 tall) do not fit under the floor, square US crates (279) neither. Floor at 110 above the ground: fine on floors and kerbs, will touch the crest of a ramp steeper than ~12° (a 2.5 m van ramp is 14°). +6.4 kg (a 1.0 mm sheet box; a tube cradle would be ~3 kg but open-sided). Base 35.1 kg.
- Edo: American milk crates, not Euro boxes. Only the US half crate (19 x 13 x 6.5 in = 483 x 330 x 165) can go under the floor; the full crate (279 tall) cannot. Two half crates crosswise (330 along x): box deepened to 145 (floor at 90 AGL: clears a 50 kerb, touches a ramp crest over ~10°), and the three 25x5 under-frame bars moved to x 335 / 690 / 1045 so the crates rise 20 into the open under-frame between them (floor spans 307 / 350 / 350 / 247, still fine for the 2 mm floor); the middle bar sits above the 16x16 guide. +0.9 kg over the Euro version (box 7.3 kg with guide). 0 overlaps, 0 clashes.

## Rev AD, review of the mid bars, the box and the wheels (3 Nov 2026; supervisor + 4 agents: fabrication foreman, numbers checker, structural/use, market/replica)

**Box: blocker, rebuilt.** As drawn (rev AC) the box was a closed tub under the welded floor: no way to load a crate, and even with open sides a 165 crate cannot pass under the long tube with a floor at −144. Rebuilt per the supervisor: **1.5 mm folded U, open on both long sides** (the crate slides in sideways under the tube; a lip would add to the depth 1:1, so there is none — 8 mm closed hems flat on the floor instead), floor + two end walls, **172 deep (170.5 clear)**, end walls lapped on the inner faces of 25x5 bars 1 and 3 (bars moved to **345 / 700 / 1055**; inside **702 = 2 x 330 + 16 guide + 26**), each wall with a 486 x 24 tab plug-welded (Ø8 at 100 c/c) to the bar; the guide is now an **inverted-U 16x16 hanger** under bar 2 (cross piece on the floor, two uprights to the longs' underside) because with the sides open the floor is a 343-span beam, not a four-edge panel (1.5 mm: 3.2 mm sag under a 20 kg crate; 1.2 mm 6.3, rejected). 6 x Ø8 drains, 2 x Ø8 bungee holes per end wall. Two US half crates crosswise, tops 5 below the under-frame; nothing rises between the bars any more. Box 7.1 + hanger 0.6 = **7.6 kg (+0.9 vs rev AC's 6.8)**. Welded and coated with the cart (bolt-on rejected: the hanger would have to bolt too).

**Casters: 250 mm (10 in) rubber class, decided.** With the box at 172 deep the floor would sit 63 AGL on 200 mm casters: break-over 14.2° (crest solver), so a van ramp has to be ≥ 4.1 x the sill (a Sprinter sill ~690 → ≥ 2.85 m) or the box lands on the crest at every load-in with 240 kg aboard; kerb roll-off grounds at 74. On 250 mm: floor **123 AGL, break-over 27.8°, kerbs to ~140**. The 250 x 50–60 solid/rubber casters (Blickle VWPP 250, 160 kg, 295 tall; Ruedas Alex 10ZV250) keep the **same 140 x 110 plate and 105 x 80 pattern** as the 200, so the caster bars do not change; true 260 pneumatics move to 175 x 140 plates and are not this. Rating: the three-wheel rule with 40 kg in the box needs 117 kg per caster; the 200 mm VWPP (100 kg) fails it, the 250 (160) passes. Costs: **+60 mm everywhere** (under-frame 295 AGL, floor 322, pan lip ~1,743: Sprinter high roof fine, Transit H2 1,748 lost, Master marginal), **+6 kg** (set ~16), ~+€300, swivel sweeps 85 past the push face when trailed, rigid tyre 11 proud of the far face. Replica note: the MINI has 8 in, but Backstage never fits a jockey box without 10 in (the "10 / Plus" Minis): the box makes this a Mini-Plus. Flip condition: if the Waku ramp is ≥ 2.85 m, or Transit H2 / Master vans are a regular thing, go back to 200 and save 6 kg and €300. Swivel clearance to the box wall **28.5** (Blickle radius 202) / 37.5 (Alex), rigid tyre to the far wall **29.5** — the rev AC "8 mm" was arithmetic on a zero-trail model caster.

**Handles and gate.** Dropped 45 with the taller casters so the grip stays near the original's AGL: centreline z 805–947 (outer 1,088–1,255 AGL vs the original 1,077–1,242); gate bar 5 lower (z 735) so the handle foot (792.5) clears the gate pins (to 787). Both to be settled on the handles/gate sheet.

**Mid bars: sound, details carried to the divider sheet.** Straightness 3 over 1,297 (EN 10219 stock allows 2.6), bow set upward, acceptance by gauge (14 flags per bay, 32 board per slot) at x 18 / 660 / 1,315; three-side a=2 fillet at the far crossbar (the bar bottom is flush with the crossbar's bottom edge, so "all round" was impossible); floor-to-end-tube seam continuous under the three feet; plywood comb jig 58 c/c, crossbar ends outer–middle–outer; heads tied before first use (free: 494 MPa under a 250 N sideways yank; tied: 139), sacrificial 16x16 comb between stages; "do not steer or lift by the divider". Rejected: 15x5 flat (20x floppier), gel-deck drops (+0.8 kg, adds members), lifting the bars 3 mm.

**Record corrections.** Base 35.5 double-counted the three divider bars (2.6) with the divider sheet: base 32.9 at rev AC, now **33.7** (tray 13.7, caster bars 7.2, box 7.6, tube and bar 5.2); "52.2 before the gel shelf" was 49.6. Box rev AC 6.8 kg (+0.4 over the Euro version), not 7.3 / +0.9. Break-over at 90 AGL was ~20°, not ~10°. Divider mid bars x 18–1,315 (1,297). Note 13's drop-in loading and "crates rise 20 between the bars": deleted.

Model rev AD: **0 overlaps, 0 clashes** (28 flags + 2 boards), both half crates clear of every steel part. Steel in the model 61.9 kg (base 33.7, frame 18.2, dividers 5.3, gel shelf/pan/handles/gate the rest) + casters ~16 = ~78 kg rolling; budget 71 + the jockey package (box 7.6 + 6 of caster) = 84.6.

## Rev AD, crate box simplified (3 Nov 2026; Edo: "a small guide in the middle and a small lip on both sides, no big divider"; three agents: grip use, structural, fabrication)

Applied: **folded 1.5 mm tray, open on both long sides, with a 20 mm lip (top hemmed 8) along each open edge**, a **16x16x1.5 guide across the floor at mid-length** welded to both lips, and no inverted U. Because the crate must pass under the long tube and over the lip, the clear depth is 165 + lip + 5: box **192 deep (190.5 clear), floor 103 AGL on the 250 casters, break-over ~22°, kerbs to ~110** (on 200 mm casters it would be 43 AGL: not viable, which settles the caster question). Bays **345** each (inside 706 = 2 x 345 + 16; real half crates run 330–340, so the crates are measured before the end walls are folded); 25x5 bars at **343 / 700 / 1057**. **Bolt-on** (foreman): end-wall tabs 486 x 24 lapped on the inner faces of bars 1 and 3, 3 x M6 button heads from inside the box into weld nuts on the bars' outer faces, box painted separately, comes off for a short-ramp van (+€20, +0.1 kg). Structural: with the lips the floor is a channel (I ≈ 6,900 mm⁴ at 20 lips) that sags 1.5 mm under two 25 kg crates but reaches yield at 2 g (kerb drop); the transverse guide adds nothing to the span, so a **20x3 strap from the guide up the push face of bar 2** (M6, 0.09 kg, hidden between the crates) halves the span: sag 0.1 mm, 102 MPa at 2 g. Edo may strike it. Drains **8 x Ø10** (shot-bag sand plugs Ø8): wall corners + both sides of the guide, which dams the floor; 2 x Ø8 bungee holes per end wall 100 above the floor (bungee along the outside of the crates in the van; lip + end walls hold 0.4 g on their own). Corners relief-notched, no corner welds; lip 15 was rejected (fails the sag check alone, can't be hemmed), 25 costs 5 more of clearance for nothing. Box 7.6 + guide 0.4 + strap 0.1 + nuts = **8.1 kg** (+0.5 vs the hanger version). Cost estimate for the box alone ~€100–120 ex VAT. Swivel sweep clear 26.5 (R202), rigid tyre clear 27.5. Grip's notes carried: loading is crouch, lift 20, rest the leading edge on the lip, push; pull out by the crate lattice (no room for the top rim under the tube); contents = shot bags, stingers, grip heads, clamps, one half apple flat per bay; a full apple or full crate never fits; paint will wear on the lip top and the crate tracks (hem is the mitigation). Model: 0 overlaps, 0 clashes, both crates clear. Base 34.2 kg; steel 62.3 + casters ~16.

## Rev AD, gel shelf sheet (3 Nov 2026)

`gel_sheet_revAD.pdf`: plan at the shelf level with the pan off, long section through lane 1, mouth elevation, far plate detail, member table. The shelf is Edo's addition (E): 48 in rolls lie lengthwise in **6 lanes of 81.7** between **5 Ø4 shock cords**, on **two 30x3 bed bars** lying on the cage longs at **x 380 / 990** (near the roll's quarter points; rolls x 74–1294) and the **far plate's 30 foot, now at the bed level** (z 1300.5; it used to sit at the cage-long bottom to meet the deleted top strips). Carried items from the frame and divider sheets settled here: (1) the divider bar heads are tied by a **40x4 flat lying on the three heads** at x 2–42 between the push posts, welded to both posts and to each head — the "tie before first use" the review asked for; rolls pass over it; (2) the cord anchors that lived in the deleted pan-level end tube are now a **25x5 flat on edge, flush with the push face between the pan longs** at z 1398–1423 with 5 Ø5 holes at z 1410.5; it also carries the pan's push edge. Cords run from there down to Ø5 holes in the far plate 35 above the bed (z 1337): rolls slide in under them, the cords part the lanes over the far two thirds. Far plate 1.5 mm, 490 x 149, between the far posts, 6 Ø8 drains. Gate: lift-off 20x20 bar (526) in two 3 mm cups on the posts' push faces, bottom 30 above the bed, Ø4 R-clips. 96 clear over the bed: a Ø75 roll fits a lane. Build after the frame and dividers, before the pan longs; cords and gate after powder. **Gel shelf 4.1 kg** (steel 3.5: bed bars 0.8, tie 0.6, anchor 0.5, far plate 1.0, gate + cups 0.6; cords 0.6). Model: 0 overlaps, 0 clashes (28 flags + 2 boards + 6 rolls).
- Edo: no gate for the gels (said earlier; I had carried it). Lift-off bar and both cups removed from the model and the sheet; the mouth is open, rolls go in over the tie. Gel shelf 3.5 kg (steel 2.9 + cords). The push posts' push faces carry only the handles and the flag-gate tabs now. 0 overlaps, 0 clashes.
- Edo: the rope was meant as the gel gate, not as lane dividers across the shelf. Lane cords, the anchor bar and the far plate's cord holes removed; the gate is **one Ø6 shock cord with a hook each end across the mouth, 35 above the bed (z 1337), on two Ø6 bar D-loops (24 x 15) welded to the push posts' inner faces**; unhook one end to take a roll out. Rolls lie side by side (490 takes six Ø75). Gel shelf **2.5 kg** (steel 2.4: bed bars 0.8, tie 0.6, far plate 1.0, loops; cord 0.1). 0 overlaps, 0 clashes.
- Edo: no loops on the inner faces (they would catch the gels sliding out). Loops moved to the posts' **push faces** (D-loops standing 15 in front of the cart at z 1322–1352); the cord runs across the mouth in front of the push face, 503 hook to hook. Nothing inside the opening. 0 overlaps, 0 clashes.

## Rev AD, gel shelf review (3 Nov 2026; supervisor + 4 agents: roll-size market research, structural/use, numbers checker, fabrication/replica)

**Flaws found and fixed.** (1) **No side retention** (MAJOR): the rolls' bottoms sat 3 above the cage longs' tops and the sides between the cage and the pan are open, so a cross-tilt (one wheel up a kerb ≈ 14°) rolled them off. Fix: **bed bars 20x5 on edge, let in between the cage longs** (x 380/990, z 1269–1289, a=3 x 15 both faces each end) so the longs form a **10 mm lip** — holds a packed row past 20° (the cart tips at ~16°); 5 was rejected (a packed row of 12 slim rolls climbs it at ~16°), a 20x3 lip on the longs rejected (+1.2 kg, a member on the original's top frame). Bed now 1289 (1584 AGL), **109 clear** to the pan longs, 114 under the pan supports: rolls to Ø100. (2) **Cord height** (MAJOR): at 35 a bare core (OD 28–32) slid under it; **cord 25 above the bed (z 1314), Ø8**, coated hooks, free 440–450 (~12 % stretch); the cord meets a roll's flat end face, so no roll climbs it (checker's 45 rejected: misses cores and Ø38). Loops → **bought welded D-rings 25 x Ø5** on the posts' push faces, D standing 20 forward (a bent Ø6 bar can't be made to ±1). (3) **Far plate**: the model's T (face 1274–1423 + foot) could not be folded and its top 25 had no post beside it (posts stop at 1398); the foot was 1.5 below the rolls. Now a **folded L: face z 1287.5–1398 (110.5), 30 foot with its top at the bed level 1289, 10 return at the top** toward the far end (stops drumming), welded to the far posts over the full height, foot ends tacked to the longs, **no drains** (they sat under the rolls' outer wraps and would catch gel edges; nothing to drain on an open bed). (4) **Tie 30x3** (was 40x4, 1.6 MPa under the review's 250 N yank): now a deliberate **13 mm nose step**, the first stop for a roll sliding out; the cord is the second. (5) Bed bars 30x3 flat sagged 1–5 mm; on edge 0.2 mm.

**Fit (490 wide, 109 clear, pitch Ø+2)** — roll ODs derived from film thickness x footage and cross-checked against retailers' box sizes (nobody publishes roll OD): slim 1 in-core colour/CC rolls (Rosco Cinegel, e-colour+, Lee cine-core) Ø34–38 → **12–13 across**; Rosco 1 in diffusion (3032, 255) Ø40–46 → 10–11; Lee / e-colour 2 in-core colour Ø58 → 8; Lee 216/250 2 in-core diffusion Ø60–64 → **7**; Cinefoil 48 in in its polytube Ø55–60 → 7–8; Roscoflex in its 89 box → 5 (20 spare height); part-used cores (28–32) are caught by the step and the cord. Two 24 in rolls go in line (41 spare). **Never fit:** boxed 48 in rolls (boxes 1,308–1,321 long overhang the mouth onto the cord) and 60 in widths (1,524). A second layer of slim rolls fits geometrically but one cord cannot hold it: not offered (a second ring pair + cord at 55 would, Edo's call).

**Sliding in/out.** Nose-down ramp or van brake: a roll slides at 14° (core on paint) / 19° (gel face), stops at the 13 step after 31 mm; if it bounces the step, the cord catches it (0.8 g with six rolls: ~215 of 245 mm travel, the rolls stay on both bars). Nose-up / mouth-backward stop: rolls already touch the plate (49 N, 5 MPa). Cross-tilt: the 10 lip, past 20°. Load: unhook one end, roll in over the tie (drops 13 onto the bars), hook back. Unload: unhook, lift the nose 13 onto the tie, pull by the body (a part-used roll telescopes if pulled by the nose).

**Record corrections.** Cord was weighed at steel density (0.11): 0.02. Shelf **2.0 kg** (bars 0.8, tie 0.3, plate 0.9, rings, cord). Steel in the model **62.4 kg** (checker's sum at 62.8 before the fixes; the earlier "61.9/62.3" figures predate the tie). `parts.json` is stale (rev AC): re-export at the quote stage. Frame length 1320 in the model, 1321 in the skill (record only). Shop estimate for the shelf alone €80–130 ex VAT. Model: 0 overlaps, 0 clashes (28 flags, 2 boards, 6 rolls); roll ghosts at OCC distance 0 to both bars and the foot.
- Edo (3 Nov): no cord, no rings ("we don't need it"), and no roll stopper either: he runs his own cord across the mouth, post to post. Cord and D-rings removed; the tie is now **flush with the bed** (z 1286–1289) and the **three divider bars stop at z 1286** (1259 long, 13 under the cage-long tops) so the mouth is open and level. The sheets say what the cart no longer does: on a nose-down ramp nothing on the cart stops a roll (14–19°); his cord does. Gel shelf **2.0 kg**; dividers 5.2; steel in the model 62.3. 0 overlaps, 0 clashes.

## Rev AD, top frame + pan sheet (3 Nov 2026)

`pan_sheet_revAD.pdf`: plan, cross-section through a support, end elevation, long section, table. The top frame is the original's as already built on the frame sheet: two 25x25x1.5 longs 1320 long lying on the post tops, no end members. The pan is now **as measured: 1315 x 527 with a 50 lip** (was 25). Material: I first set 1.2 mm steel (replica, one coat: 8.2 kg) and reversed it the same day — with it the cart's steel reached 70.5 kg; rule 5 wins: **2.0 mm aluminium 5754, 4.7 kg**, riveted (Ø4.8 blind rivets at 150 c/c into the longs' top walls, 3 per support, sealant bead between steel and alu), fitted after powder coat; 1.2 steel would be +3.5 kg. The two 20x20x1.5 supports between the longs (x 435/865, spans 432/410/432) stay as P: the original's CAD draws nothing under its pan, but a thin floor needs them. Pan 2.5 in from each frame end, 6.5 in from each side; floor top z 1425 (1720 AGL), lip top z 1473 (**1768 AGL**; the original's 1588 is on 200 mm casters with no gel shelf). Three 19 x 13 in crates crosswise and a 48 in roll lengthwise fit inside the lip; 0 clashes. Van: Sprinter high roof yes (72 spare), Transit H2 / Master no. Top frame + pan **5.5 kg** (pan 4.7, supports 0.9). **Cart: steel 62.3 + aluminium 4.7 + casters ~16 = ~83 kg rolling** (Backstage 63 on 200 mm casters; ours carries the box 8.1, the 250 casters +6, the gel shelf 2.0 + the taller posts, the mid bars 2.7, the flag gate 1.2 and the heavier let-in caster bars). Remaining sheets: handles + flag gate.

## Round 1 under the production brief (3 Nov 2026): stopper + dividers, cold Checker pass

Edo's brief (chief-architect mode): signed-off parts frozen, one part per round, cold Checker on each sheet, sign-off before the next. The stopper (25 wall at the push end) and the Grip House dividers were already applied at rev AD; round 1 = a cold check of `divider_sheet_revAD` and the base sheet's stopper. Findings and what was done: **BLOCKER** — the divider sheet's foot weld note (push-face seam ground flush, floor-to-end-tube seam) was written for a flush mouth and contradicted base note 11 ("nothing welded on the floor"): rewritten — foot = three-side fillet to the floor over the end tube + two 25-tall vertical fillets bar-to-stopper wall, push corner chamfered 3x45 to clear the fold radius; base note 11 now has the three bars welded to the tray BEFORE the posts (open table; torch access was the other MAJOR: bar 2's foot sits in two 42 slots behind the wall once the cage is up), mid bars after the cage and before the gel far plate and tie. **MAJOR** — the tolerance set was unsatisfiable (490 − 48 = 442 = 179+179+42+42 exactly, so "bays 179 +2/−0" and "slots never under 42" left no room; and there is no post at x 660 to gauge from): the SLOTS are now the toleranced feature (42 +2/−0 bar face to bar face at x 18/660/1315), bars positioned ±1 from the side-A datum, bays by remainder (179 at the top between bar and cage long, 202 at flag height between bar and tray wall). **MINOR** — a=2 burns 1.5 tube: a=1.5 (leg 2); mouth-bar joint = top + bottom fillets + corner seams; vent positions and cap thickness stated; "810 floor to mid bar underside"; "28 spare under the cage longs" → 23 under the gel bed bars (z 1269), lift the mouth end only (a parallel 25 lift would touch the bars by 2; tilting from the far corner clears); bars declared 2 back from the push face (E, a consequence of the wall); base §2 wording "25 tall above the floor = the frame tube's height"; stale cross-refs (bars to 1286, docstring box 192/103/22°) fixed. **Fit:** Sprinter 2018+ high roof rear opening 1,840–1,847 x 1,554–1,565: the cart (1,768 tall, 540 wide) rolls in upright with 72 spare; standard roof (1,549) no; side sliding door (1,260 wide) only sideways. **FLAG for Edo:** no "Waku" ramp maker found; at a 690 sill the crest exceeds the 21.4° break-over for ramps shorter than ~1.9 m — ≥ 2.4 m is safe; confirm the ramp's length. Loads: 0 clashes (28 flags, 2 boards), 0 overlaps. Dividers 5.2 kg, unchanged.

## Round 2 (3 Nov 2026): handles + flag gate, `handles_sheet_revAD.pdf`, cold Checker pass

Handles: as measured — loop handles Ø25x2 bent R58 on the push faces of the push posts, outer 167 x 70.5 reach (original 168 x 71), at 1087.5–1254.5 AGL (original 1077–1242; +10 for the gate tabs; tagged M*: Ø25x2 and R58 are P). Reach was 75 c/l (rev Y, for gloves): back to 58 c/l; 45.5 finger clearance takes a gloved hand. Flag gate (E): RHS 40x20x2 swing bar 535 across the mouth 22 in front of the push face, Ø20 knuckles in R10 copes, 6 mm tabs 28x25 on both posts. Checker (cold): **BLOCKER** — the ball-lock pin's head sat 5.5 under handle B's lower leg (a real T-handle is 15–25 tall), so it could not be fitted or pulled: **both pins now identical Ø8 ball-lock, grip 56, fitted from BELOW** (T-head under the lower tab, balls above the upper), lanyard to a Ø4 hole in the lower tab; pull one and the bar swings on the other, pull both and it lifts off. **MAJOR** — the handle legs' bottom fillets were unreachable 9.5 above the 28-proud tabs: **gate dropped 20 to z 715–755** (688 above the floor, 1010 AGL, 56 % of a flag's height, 29.5 under the legs), handles welded before the tabs. **MAJOR** — a=4 tab welds landed in the bar's 2 mm gaps and a=3/4 on a 1.5 post wall burns through: tabs a=2 on the outer face + both ends, handles a=2. **MAJOR** — the open bar has no park: with the pins on the post centre lines it cannot fold along side A; accepted as a loading-only position (cart stationary), with the lift-off option. **MINOR** — the plan note confused plan and vertical clearance (the bar passes 37.5 under the handles); strength restated on the weak axis (1.5 kN mid-span = 134 MPa, 87 strong); knuckle needs the R10 cope (Ø20 does not enter a 20 RHS), pilot Ø8 before welding, ream Ø8.5 after, pin axis 12 ±1 off the face; washers 2 mm (2 x 1 left 2 mm play); parts listed (2 ball-lock pins, 4 nylon washers). PASS: the bar bears on the flag's push-edge rod (4 mm gap), 78–118 above the flag CG, between the rails; mouth clear with the gate open; 500 N on a handle = 19 MPa tube / 44 MPa post face; 0 clashes (28 flags, 2 boards), 0 overlaps. Handles 0.47 + gate 1.23 = **1.7 kg**, unchanged. Over the handles the cart is 1,390.5 long.
- Edo (round 2): the swing-door gate "pivoting out is inefficient": it must be pinned on one side, swing up and down, latch on the other. Rebuilt as a **barrier arm**: RHS 40x20x2, 540 long, the 40 side along the cart, 1–41 in front of the push face at z 725–745 (698 above the floor, 1020–1040 AGL), a Ø12x2 bushing through each end; **Ø8 ball-lock pins (grip 66, 17-4PH) along x through the arm bushing and BOTH walls of each push post on the post centre lines** (Ø8.5 holes drilled through the welded cage on a template: coaxial by construction; no face bushings, no tabs). Pull pin B and the arm swings down in the plane of the mouth and hangs alongside post A, inside the post's width (y 2.5–22.5, 6 clear of the flag corners; swing checked 0–90° in the model: touches nothing); pull both to lift it off. Up is blocked by the handle legs beyond ~55°. A second cold check caught, and I fixed: the first version's hinge at y 6 hung the arm 1 mm into bay 1 and put its face bushing on the post's corner radius (unweldable) → pins on the centre lines with the RHS turned (flag push now on the strong axis, 87 MPa); a grip-30 pin could not lock through the post wall → through-post pin, grip 66; pin loaded in tension on the balls by a flag push (750 N), in bending by a kerb lift (224 MPa) → pin grade specified. Handles + gate **1.5 kg** (gate 1.05). 0 overlaps, 0 clashes.
- Edo: a magnet to hold the arm when it hangs open. Added: **neodymium pot magnet Ø16 x 5 (~5 kg) flush in post A's push face at z 300** (273 above the floor), under the hanging arm, M4 countersunk screw into an M4 rivnut set in the post's back wall through the Ø16.2 hole; fitted after powder. The arm's back face hangs 1 mm off the post (nylon washer): ~1 kg of pull, enough to stop it swinging. +0.01 kg.
- Edo: a loose pin will get lost; wants a better system from the industry's design language, and a fix so the design stops ignoring that language. Two research passes (gates/latches; the whole hardware vocabulary) → project doc `claude/film-cart-design-language.md` with a 10-line checklist the Checker now runs on every sheet, and a new skill rule: every feature first names the maker that does it and the catalogue hardware they use; features with no precedent are marked GAP and justified from a crew complaint. Findings on gates: the industry's "locking bar" is usually a loose drop-in bar (Modern: "no actual lock"); Backstage's only captive hardware is a T-pin on a lanyard; nobody documents a one-hand captive gate on a 4x4 cart. Applied the best catalogue-hardware option: **hinge = permanent M10 shoulder bolt** through the arm's Ø16 bushing and both walls of post A (nyloc behind); **latch = spring indexing plunger with rest position (Ganter GN 617.1-8-M12x1.5-AK / Kipp K0631, ~€15, Elesa+Ganter Ibérica)** in an M12x1.5 weld-in boss under the arm's free end, Ø8 pin snapping into a Ø8.5 hole in post B's push face at z 716; the boss sits under the arm so it points outboard when the arm hangs (a flag slid out passes clear; checked in the model). Pull the knob and turn to park it, let the arm down onto the pot magnet; lift the arm and it latches itself. Nothing loose, one hand. Knob 78 in front of the face (handles 70.5). Handles + gate 1.6 kg. 0 overlaps, 0 clashes.
- Edo: the plunger/spring-latch options are "too complicated, not the film-cart language". Replaced by the industry's own idiom, a drop bar caught by a hook — as a **gravity latch**: a 25x5 flat-bar finger bent to an L (leg 71 + jaw 15 x 15) hanging on an M8 shoulder bolt from a 6 mm ear (50x50) welded on post B's outer side face, flush with the push face; the finger hangs beside the arm's end (the arm now stops at y 530) with its jaw under the arm. Lift the arm: its top cams the chamfered jaw forward and the finger falls back by its own weight, the jaw carries the arm. Open: push the finger's bottom forward 15–20°, the arm swings down to hang on the pot magnet. The hinge stays a permanent M10 shoulder bolt through post A. No springs, no bought latch parts, nothing loose. Two false starts recorded: a fixed L-hook on post B (the arm's end arrives from below on the hinge's arc and could never leave a shelf downward) and a finger pivoting on a bolt through the post face (that swings sideways, not in the arm's plane; the pivot must run across the cart, hence the ear). Swing and release checked in the model (0–90° arm, 15–25° finger, no hits; a flag slid out passes). Handles + gate 1.7 kg. 0 overlaps, 0 clashes.
- Cold check of the gravity finger (r2c): **BLOCKER** — the rising arm met the finger's jaw on a flat face (the arm's end moves in the y–z plane, the finger only swung in x–z), so it could not close one-handed; **FAIL** — nothing at post B resisted the flags' outward push (the arm became a cantilever off the hinge bolt, which would yield at ~0.4 kN); **FAIL** — the ear met post B only on a corner line, nothing to weld. Replaced with the Checker's verified fix: a **gravity pawl swinging in the arm's own plane**, like a field-gate latch — one welded part (8 mm guard plate 82x31 in front of the arm's end, a hook block cut from 25 sq bar with a 51° ramp and a 7 mm flat 1 under the arm, a Ø16 tube hub, a 12x6 stop lug resting on post B's outer face) on an **M10 shoulder bolt through post B at y 526, z 771**. Lift the arm: it rides the ramp, swings the pawl out 16.5° and the pawl drops back under it. Push the guard outward 17° and the arm drops to hang on the magnet. The guard takes the flags' push at B, so the arm is supported at both ends again (87 MPa). The pawl's hub stops the arm going up at +2°. Verified in the model: closing 3.5→16.5° pawl swing over the last 4.5° of the arm, opens at 17°, no clashes with post B or the handle, 0 overlaps, 0 clashes with the load. Handles + gate **1.8 kg** (pawl 0.27 + bolt 0.07).
- Edo (3 Nov): "forget about the hatch for now, this is not what I want". **Flag gate PARKED**: `flag_gate=False`; the last design (barrier arm, M10 hinge bolt through post A, gravity pawl on post B, pot magnet) stays in the code and in `handles_gate_sheet_parked.py`, and can come back without changing anything else. With no gate tabs or pins to clear, the **handles return to the original's height**: legs at z 795 / 937 c/l, outer 1077.5–1244.5 AGL on the 250 casters (M: 1077–1242), reach 70.5 (M 71), Ø25x2 R58. `handles_sheet_revAD.pdf` is now handles only. Steel 61.0 kg + alu 4.7 + casters ~16 ≈ 82 kg rolling (−1.3 kg). 0 overlaps, 0 clashes.

## Rev AD production issue (3 Nov 2026, chief-architect round 3)

- **Photo pass** (desktop-app browser, makers' full-size photos): Backstage MINI and Grande, Studio Carts MFX-101 and FXF-101 all have an open flag mouth with no retention; jockey boxes hang between the axles, open on the long side with a low lip; Studio Carts sells a top gel holder (welded picket tier, two layers of rolls lengthwise) and a side gel holder. Recorded in `claude/film-cart-design-language.md` (section 11, checklist updated).
- **Casters bought, height changed 295 → 291** (routine call): Blickle makes no braked VWPP 250, so the set is Ruedas Alex (Rubí): 2 x 10ZVFD250-DEB (ref 2-4684, elastic rubber 70 ShA, total-lock brake, 400 kg, 291 tall, plate 140x110, holes 105x80 Ø12) + 2 x 17ZV250-DEB rigid (code to confirm with the supplier; confirmed fallback 17ZV250-BSR ref 2-0248, 291, 105x80, plate 146x107). Same pattern as before, so the caster bars don't change; all heights above ground drop 4 mm (floor 318, pan lip 1764, crate-box underside 99, handles 1073.5–1240.5). Payload label 250 kg (frame-limited).
- **Package** (`production_revAD/`): 8-sheet drawing set (new GA sheet 1 and cut-list sheet 8; part sheets regenerated through a brand filter so no cart, gel or van makers appear), STEP, shop workbook (cut list, sheet metal, bought parts, stock, weights; no prices), internal cost workbook (~€680 incl. VAT for material, bought parts and powder, labour excluded; most prices estimates, flagged), one-page Spanish fabrication notes, two Spanish quote requests (Metalcar, Curvat; not sent). Steel 61.0 + aluminium 4.7 + casters ~15.6 + fasteners 0.8 + powder 0.8 ≈ 82.9 kg rolling. 0 overlaps, 0 clashes with the full load.
- Weld-order note on the GA corrected to the part sheets' order (divider bars to the tray before the posts; gel far plate before the top longs).
- **Final cold check (two independent agents) and fixes, same day.** No blockers. Fixed: weld-nut holes sized for the DIN 929 pilots (Ø12.6 M10, Ø8.1 M6); crate-box screws M6x16; caster bolts M10x25; pan rivets 9 per side x 60–1260 (24 used, buy 30); rivet grip "to confirm"; casters locked to the fully confirmed Alex BSR set (10ZVFD250-BSR ref 2-4686 + 17ZV250-BSR ref 2-0248, 291, 250 kg; DEB elastic set only as a quieter option if the rigid is confirmed); sheet-metal blanks corrected; bays now "the remainder" (slots 42 +2/−0 are the toleranced feature); under-frame notch described as built (bottom wall removed, side walls cut 6) and "build the under-frame upside down"; tray-to-bar plug welds replaced by stitch welds from below; handle: R58 only, bend from 350 and trim, cut square, a=2 top/bottom + flare welds at the sides, "do not drill the push posts"; gel bed bars a=2 (was a=3); far plate welded from behind; side ladders without the pan long (pan longs after the gel shelf, one build order everywhere); pan supports not welded on the top face; pan coated (no anodising option), corners TIG-welded; casters/fasteners bought by the shop (quote also without casters); new **sheet 9** (crate-box views, hole schedule, bend list, vent schedule); shop STEP without load ghosts, part names = cut-list refs; "MINI", "original", "replica", "catalogue" removed from shop documents; table text auto-fitted; base and gel sheet layouts fixed. Rolling weight 82.1 kg.

## Handles, 4 Nov 2026: Grip House-style tall loop (Edo)
- Edo prefers the Grip House cart's handle shape. Read off its side photo (its 25 frame tubes and its 608 half-flag rail as scale): a tall rounded-rectangle loop, ~350–383 x 71–78 outer, tube ~Ø25 (the grip only looks thin from glare on the gloss), bends ~R40–45 c/l, straight legs into the post.
- New handles: Ø25x2, bent R45 c/l (R40–50 acceptable, keep the outer size), **380 tall x 76 reach outer**, legs c/l z 688.5 / 1043.5, grip 967–1347 AGL, centred on the original handle's height (1157 AGL) so the push height stays and taller crew get more grip (the Grip House sits ~180 higher). Finger clearance 51 (the reference ~46–50). Over the handles 1396 long (+5).
- Welds: legs cut square to the post face; fillet a=1.5–2 top and bottom, flare welds at the sides where the Ø25 sits over the post's corner radii (the flat is ~19); MIG short arc or TIG, low heat; leg c/l ±0.5. Vent Ø5 on the underside of the lower leg (drains).
- Handles 1.01 kg (+0.54). Load 500 N at mid-grip: 58 MPa grip bar (simple span), 21 MPa legs, 16 MPa welds. 0 overlaps, 0 clashes with the full load; nearest part to a handle is the side rail at 30.
- Cold check: no blockers. Fixed: weld spec (was "full fillet all round", impossible on the radii) → joint detail; height dims in the push-end view now labelled (were anchored to the view edge); vent moved to the drain point; tube back to Ø25 to match the reference (a first pass used Ø20 from a glare-thinned reading); bend radius tolerance R40–50. Flagged: the production package still shows the old handles until it is regenerated.

## Rev AD re-check, 4 Nov 2026 (chief-architect mode: four cold checkers + a fifth on the fixes)
Edo: "double check everything again". Four independent checkers (foreman/buildability, structure/load/transport, replica/design language + shop hygiene, paperwork/BOM/emails), then a fifth cold check of the fixes. Reports in the scratchpad (`recheck_*.md`).
- **Blockers fixed:** pan rivets moved to y 17 / 523 (the Ø9.5 dome head sat on the lip bend at 12.5); crate box could not be hung (709 in a 709 gap, tabs fouling the floor stitches and bar fillets) → box 707 (1 clear each end), tabs 18 tall and 480 wide, M6 holes/nuts at z 9, strap top z 20; shop drawings said the cart was a copy ("original", "reference cart", provenance legends, "Edo") → neutral wording at the source, Basis column M/P/E = fixed / shop practice / client requirement.
- **Unapproved additions:** pan supports T1 removed (not on the reference; 2.0 alu pan is ~1.5x stiffer than its 1.2 steel pan; −0.86 kg). Drains and bungee holes kept pending Edo ("not ready yet"; the structure check says a half crate escapes the box with 18 mm of lift, so the bungee holes earn their place).
- **Buildability:** tray walls 1266 / 486 (2 clear of the posts, matching the notches); gel far plate 488 wide standing between the far posts in their plane (it used to touch them only on a corner radius), a Z, back fillet + front butt; tube-end caps K1 (8) / K2 (3) with B1/F3 cut 1317 and D1 1257.5; M10 weld nuts are separate solids, flats parallel to the long's walls, tack only at the ±x corners; post-foot, tray-to-frame (from below, nothing on the folds), caster-bar-to-long and caster-seat welds specified; a=1.5 throughout; long vent at x 1300 (was inside the caster notch); flats from the drawn sizes (the STEP is folded, sharp-cornered); G2/S3 cut to fit; shop-made gauges (177 go-bar, 42 go / 44.1 no-go); handle tube E235 EN 10305-3.
- **Structure/use:** gel bed bars 15x5 (a flag crossing the stopper cleared bar 1 by 3–6 mm, now ~11); outer pan rivet holes opened to Ø6 in the pan (thermal slip), grip 3.5–5.0; use limits on sheet 1 (pan ≤10 kg, both bays, lash round the posts above the upper rail, two people on the ramp); van door clears ~66 while tilting over the sill; overall 1408 incl. the far wheels (they stand 12 past the far face); swivel radius 193 (datasheet); "rated payload" (no label part).
- **Paperwork:** rigid plate 146 x 107 everywhere; distributor names and URLs out of the shop workbook; bars costed as bought (whole bars or cut lengths, 20 mm end trim); pan included in the paint cost; weld-nut weights counted once; Metalcar email asks about any subcontracted work; drawing set printed at 95 % with a margin.
- **Open, Edo's call:** side rails 25x5 flat (reference; bend permanently at ~18 kg sideways mid-span) vs RHS 25x15x1.5 (recommended, 5x, −0.6 kg; comparison image sent); drains/bungee holes (not ready yet). Pan lip 50 confirmed by Edo.
- Steel 60.2 + alu 4.7 + casters 14.9 + fasteners 0.75 + powder 0.8 ≈ 81.3 kg rolling. Internal cost ≈ €748 incl. VAT, labour excluded. Model: 0 overlaps, 0 clashes with the full load.

## Side rails in 25x25 tube (4 Nov 2026, Edo)
- The structure re-check found the 25x5 flat-bar side rails (as the reference) bend for good under a ~18 kg sideways shove at mid-span. Shown a 25x15 tube, Edo asked for the frame's own 25x25x1.5 instead ("wouldn't it look better?"); comparison renders sent, he approved.
- Side rails now SHS 25x25x1.5, flush with the posts inside and out (inner face y 25 = posts and cage longs: the flags see one flat wall, 3.5 clear), same heights (608 / 810 above the floor). Weld: fillet a=1.5 top and bottom, both flush sides filled and dressed; Ø5 vent underside, 60 from the far end. ~9x the sideways strength (~170 kg). +0.64 kg (4 rails 5.62 kg). Cost about the same.
- Far crossbars stay flat bar (25x5 lower, 50x5 upper): they are the flag stop and set the divider mid-bar length.
- Steel 60.9 + aluminium 4.7 + casters 14.9 + fasteners 0.75 + powder 0.85 ≈ 82.0 kg rolling. Internal cost ≈ €744 incl. VAT. 0 overlaps, 0 clashes with the full load.
- Cold check of the rail change: no blockers. Fixed: leftover "was flat bar" wording; bench welding of all four seams at each rail and cage-long end and dressing both flush faces before the ladders stand up (sheet 3 notes and fab notes §5e), since the inside seam at the far posts is cramped once the crossbars are in; rail-to-post detail now shows the hollow post and says flare welds on the corner radii, filled flush, weld metal only; cage longs welded as the rails (flush inside, the gel rolls slide on it); F4 cut 1270 +1/-0 as a set with F2; sheet 7 shows the rails dashed behind the posts; weight rounding (per-piece kg unrounded, frame split to 2 decimals, rolling ≈ 82.0); sheet 3 caption and balloons tidied. 0 overlaps, 0 clashes; shop files scan clean.

## Removable crate box and two caster set-ups (4 Nov 2026, Edo: "the crate box as a modular piece that you can take off and on, and you can swap the wheels")
- Box held by 5 star-knob screws M6x16 (DIN 6336 form, knob Ø25 max): 2 per end at y 100 / 440, z 9, from inside the box into M6 weld nuts on bars 1 and 3, + 1 through the strap into bar 2. Tool-free, no threadlocker; each knob on a 150 mm stainless lanyard (Ø4 hole in the tab 20 inboard). Was 7 button-head screws with threadlocker. Knobs chosen over lanyarded ball-lock pins: clamped (no rattle) and about €15 against ~€100.
- Set-up A (as drawn): box on, 250 casters (Alex BSR, 291). Set-up B: box off, optional second set of 200 mm casters, Blickle LE-POEV 200R-FI-FA swivel (stop-fix, 235 tall, plate 140x110, holes 105 x 75-80 Ø11, 300 kg) + BE-POEV 200R rigid (plate to confirm). Same M10x25 bolts. Alex's own 200 mm BSR casters were ruled out: Ø10 holes (M8) don't take the M10 weld nuts.
- B: everything 56 lower (floor 262 ≈ the reference's 267, pan lip 1708), lowest point the caster bars at 235, ~70.5 kg vs ~82.1; medium-roof van doors (~1750) clear by ~30 tilting over the sill. Optional set ~€210 incl. VAT (estimate), quoted separately; not in the build price.
- Drawings: sheet 1 set-ups block + notes 7/9, sheet 2 note 13, sheet 8 bought parts (N4 5, N5 knobs 5, N6 5, L1 lanyards 5) + optional C3/C4 footnote, sheet 9 end-wall holes and schedule, xlsx (optional block outside the totals), fab notes, emails (ask for the optional set's price).
- Cold check of the removable box / set-ups: no blockers. Fixed: lanyard anchors moved out of the joint (Ø4 in the end walls 12 below the bars, and one in the strap below bar 2), lanyards now 80 mm stainless ball chain from a Ø3 hole in one knob lobe (nothing under the washer); knobs "similar to DIN 6336", Ø25 max (a true DIN 6336 M6 is Ø32 and touches the floor), M6x15-16; conical spring washers DIN 6796 under the knobs (the hand-tight strap knob would otherwise unwind); B6 knob hole slotted 3 mm; box hole counts on sheet 8 and the xlsx; C4 order code corrected to Blickle B-POEV 200R (art. 43174: 235, plate 140x110, holes 105 x 75-80 Ø11, 400 kg, 1.9 kg) → set-up B ≈ 69.1 kg; sheet 2 row 13 shortened; "bolt-on" wording; owner notes for fitting (box on ~95 blocks, push end, far end, strap), "never fit the box on the 200 casters", caster swap two people one end at a time, B van claim with the crates off the pan; trial fit of the box before coating. 0 overlaps, 0 clashes; shop files clean (Alex and Blickle only as order codes).

## Gel shelf base plate (4 Nov 2026, Edo: "are we missing the base for the gel cage?" → yes to the perforated aluminium base)
- The shelf had only two 15x5 bed bars on edge (x 380 / 990), the mouth tie and the far-plate foot: anything shorter than ~610 dropped onto the flags. New floor A2: perforated aluminium EN AW-5754 1.5 (Ø5 at 8 staggered, ~35 % open), 1290 x 488 (x 2–1292, y 26–514, 3 short of the far plate, clear of the foot's fold radius), corners notched 5 x 5, no folds, cut to fit after welding, coated with the top pan (chromate-free conversion + same powder).
- Support level lowered 1.5 (bar tops, tie top and far-plate foot top at z 1287.5; divider heads 1284.5, D1 cut 1256 + cap), so the bed (plate top z 1289 = 1580 AGL), the 10 side lip, the flush mouth and the 134 to the pan floor are unchanged. Bars' bottoms 1272.5 (flags stop at 1246).
- Three bed bars now (x 380 / 685 / 990): the check found the 605 span sagging 5–9 mm under a 1 kg short roll; max span now 348. Plate bedded on a thin MS-polymer bead on each bar top (no rattle). Every weld under the plate stops 2 below the support level or is dressed flush (tie welded from below, foot tacks from below, bar welds stop 2 short of the top).
- Fixing: 7 large-flange blind rivets R2 (Ø4.8, flange Ø14, Al/stainless) each through the nearest perforation (the plate is not drilled), Ø4.9 drilled in the steel after coating, zinc-rich primer: 4 into the mouth tie at x 17, y ≈ 100 / 241 / 299 / 440 (the centre 270 would land on a divider head), 3 into the foot at x 1279 (16 off the far plate for the drill and riveter; long-series bit or angle drill), y ≈ 100 / 270 / 440, those 3 perforations opened to Ø6.5 (the aluminium grows ~0.5 more than the steel over the plate on a hot day). Grips with coating ~4.8 (tie), ~3.3 (foot). **A2 goes on before the pan A1** (the foot can't be reached under the pan).
- Weight +2.1 (plate 1.66, bar 0.29, rivets, its powder) → 84.4 kg rolling, which now also counts the powder on the aluminium parts (+0.23 for the pan, missed before); set-up B ~71.4. Cost +€86 incl. VAT → ≈ €849 (plate ~€60 est. from a 1000 x 2000 sheet that yields two; coating ~€23, charged on the outline area; rivets ~€3.5). 0 overlaps, 0 clashes with the full load; a flag crossing the stopper clears the new middle bar by more than bar 1 (it is further from the mouth).
- Cold check: no blockers. Fixed: fitting order (A2 before A1) in fab notes §8 and sheets 5/9/1; plate stiffness (third bar, MS bedding, 5754 only, "1050 also fine" removed); seating at the ends and corners (1290 long, corner notches, welds under the plate flush); foot rivet access and slip (x 1279, Ø6.5); sheet 1 bed height 1580 (was the bar tops); sheet 1 loaded render was stale (showed the old D-handles) → re-rendered; sheet 4 header past the margin; sheet 6 dimension hidden under a label; labels outside panels on sheets 2 and 9; rivet marks on the sheet 5 plan; sheets 8/9 tables re-stacked and the table wrap fixed (it often wrapped one line too many); powder on aluminium counted; coating cost on the perforated sheet's outline.

## Issue 01 — production documents to professional level, Spanish only (4 Nov 2026, Edo: "learn how the industry prepares these docs at the most pro level" → "Yes, all six", drawings "Spanish only")
- Research summary in the project doc `fabrication-docs-pro-practice` (drawing tree, ISO 7200 title block, DXF flats, ISO 2553/5817 welds, ISO 8015/2768/22081/13920/9013 tolerances, EN 10204 certificates, ISO 12944 coating checks, ITP with hold/witness points, document register and issue status, EN 1757:2022 as the nearest product standard; EN 1090 does not apply).
- New workspace `production_rev01/` (rev AD kept as it was). Issue 01 = rev AD design; status PARA PRESUPUESTO; drawing numbers CB4-001…010, documents CB4-011…015.
- Done: title strip with ISO 7200 fields and a first-angle symbol on every sheet, in a 5 mm frame; balloons = cut-list refs; sheet 10 flats + 9 DXFs (K 0.44, R = t); quality notes (ISO 8015, ISO 5817 C/D, ISO 9606-1, ISO 9013-341, EN 10204 2.2, C3 + DFT + cross-cut); inspection record CB4-012 (26 checks, H/W/R); register (sheet 1, Excel tab, emails); Spanish drawings via a string dictionary (458 strings, glossary in `tr/glossary.md`), decimal commas; Spanish STEP part names; owner use limits moved off the shop drawings.
- 0 overlaps, 0 clashes; hygiene scan clean (no brand except the caster order codes on sheet 8 / Comprados; no provenance words; no English left on the drawings).
- Cold check of Issue 01: no blockers. Fixed:
  - Decimal points left at sentence ends: the comma rule now handles a following full stop and keeps EN 10204 2.2. Excel sections are now in Spanish ("tubo 25x25x1,5", "pletina 25x5").
  - English left in: "c/l" became "a eje / entre ejes"; SHS/FB/CHS translated.
  - Dangling references to the removed use note.
  - Balloons are now drawn at a fixed paper size.
  - Text collisions on sheets 2, 4, 5, 6 and 7. Text never shrinks below 5.6 pt (5.2 pt printed).
  - Sheet titles made consistent: "Barras divisorias", "Largueros superiores y bandeja", "Caja inferior, taladros, plegados y purgas". Drains are "desagües" on sheet 10.
  - Wording: listón «pasa»; martelé de exterior or RAL 9005; "M:"; "collarín de centrado" for the weld-nut pilot; "hoja" instead of "plano".
  - A1 flat now has 4 x 4 corner reliefs, with flanges stopping R + t short. S2 lip relief 3.5. Hems on their own DOBLADILLO_180 layer.
  - Title strip: TIPO DE DOCUMENTO field added; AUTOR and APROBADO split; ISO date 2026-11-04.
  - Inspection record: posts as a matched set and divider plumbness checks added; ISO 17637 cited; DFT nominal 80 µm with the 80/20 rule; cross-cut at 2 mm spacing.
  - Removed "tipo 243". STEP header now names the author and CB4-014; STEP part names in Spanish.
  - Result: 0 missing translations, no decimal points left, hygiene scan clean.

## Gel shelf 34 lower (4 Nov 2026, Edo: "Don't you think the gels cage is too tall?" → "Yeah")
- gel_rise 124 → 90: pan frame 90 above the cage frame; 100 clear from the gel base to the pan floor (was 134, sized for rolls up to Ø125). The thickest things he carries there are Ø64 heavy-diffusion rolls (36 over) and an 89 reflector box (11 over, 9 at the R2 rivet heads); rolls up to Ø90.
- Follows from it: posts F1 1339 (was 1373); far plate S3 face 78, blank 114.3 x 488 (cut list rounds to 115); pan longs z 1364–1389; pan lip 1730 AGL (1962 with crates; set-up B 1674). Sideways tip with 30 kg on the pan 12.6° → 12.7°; the drawings keep "about 11°".
- Van: high-roof door 1840 about 100 clear tilting; medium-roof doors 1748–1755 now 18–25 upright in set-up A, too tight to tilt in (set-up B 64).
- −0.35 kg → 84.0 kg rolling (B ≈ 71.1); steel 60.8; ≈ €847 incl. VAT (−€2). 0 overlaps, 0 clashes with the full load. Still Issue 01 (not yet sent).
- Texts that carried the height are computed now (frame sheet header, F1/F3 notes, GA van block, DXF far plate); translation of number-only changes is automatic (tr/automap.py); the loaded render is regenerated with every package build.
- Cold check: no stale number anywhere. Fixed: sheet 1 loaded render was from before the change; sheet 3 "65 clear for rolls" relabelled "65 between the longs (rolls: 100, sheet 5)" inside the gap, and the 1270 dimension moved down into the flag bay (it sat on F3); sheet 5 far-plate caption split in two lines (it hid the z-range dimension and crossed the posts); sheet 6 caption clear of "posts stop here"; reflector box limited to ≤ 1290 long on sheets 1 and 5 (boxed 48 in rolls at 1308–1321 never fit); far plate weld "one 20 stitch at each end" (was 20/60 on a 78 face); pan sheet van note corrected (it said medium-roof "no").

## Review 02 — chief-architect review with four independent agents (5 Nov 2026, Edo: "relook at the cart with the chief architect model of agents … see if we have any mistakes for production or any other ways of improving it")
- Reviewers: paperwork, foreman (buildability), engineer (structure, stability, transport), crew (use, design language). None found a blocker. Their reports are in the session scratchpad `review02/*/report_summary.md`; the engineer's calculations are in `review02/engineer/calc/`.
- **Routine fixes applied (replica-safe, each under €50 and 1 kg).**
  - **Caster weld nuts** (both foreman and engineer): two corner tacks let a nut spin inside the long, where it cannot be reached. Now a ~6 mm fillet on each of the four flats beside the ±x corners, plus a HOLD POINT: every nut takes 50 N·m before the bar goes in. DIN 928 square nuts were rejected: their e min is 22, the same as the 22 cavity.
  - **Caster bolts:** wedge-lock washer pairs DIN 25201 (N3) instead of a plain washer plus threadlocker. They are reusable when swapping set-ups. X1 removed; +€5 net.
  - **Base build order** (foreman): bars tacked and butt-welded with the frame upside down; the bar-to-long fillets welded with the frame upright, before the tray. The tray goes to the end tubes B2 with 4 plug welds Ø8 per end from above (x 14 / 1306, y 115 / 241 / 299 / 425), because the B2–B4 pockets (22 / 18 wide) can't take a torch. B1 notch 141 for the 140 bar (0.5 each side for the butt weld).
  - **Tolerances.**
    - Slots 42 +1/−0 with the bar group centred ±1 (no per-bar ±1). With +2 and ±1 the 177 bay gauge could fail on a legal cart. No-go gauge 43.1.
    - The 1270 clear length governs and is rechecked after welding; "1320 ±1" removed.
    - F4/D2 straightness ≤ 2: EN 10219 stock is ~1.9.
  - **Wording, model-derived throughout:**
    - S1 walls 52 outside (50 above the floor), stopper 27 (25).
    - S3 return 11.5 outside (10 behind the face).
    - Blanks read from the DXFs (S2 1121.8 x 589.3, S3 114.3 x 488).
    - Sheet 4's divider head gap is computed.
  - **Reliefs:** S2 corner reliefs run 4.5 into the floor with a round end (the bend zone reaches 3.0); A1 reliefs 4 → 5.
  - **Coating.**
    - Steel shot blast only. No aqueous phosphate: the tray laps, D1-to-stopper faces and box hems would hold it. This also closes the open "box hems trap fluid" item.
    - DFT 80 nominal with ISO 19840 acceptance (none < 64, ≤ 20 % < 80, none > 120), worded the same everywhere.
    - Hanging points: frame from F3 at x ≈ 100 / 1220 (marks under the pan); A1 from its Ø6 holes at x 60 / 1260; S2 from its Ø4 holes.
  - **Fluid traps:** a seal run across the top of each D1-to-stopper joint. Box guide B5 stopped 3 short of the hems, both ends capped (K2 now 5) and vented.
  - **Rivet holes all made before coating:**
    - A1's 18 holes laser-cut (Ø5.1; Ø6 at the 4 outer positions per side).
    - F3 drilled Ø5.1 through them before the K1 caps, swarf blown out.
    - A2 trial-fitted and the steel drilled Ø5.1 through it.
    - One drill size; nothing is drilled after powder.
  - **Dividers:** D1 tacked before the posts, welded after the side ladders with the heads clamped to a temporary flat (weld shrinkage would otherwise tilt the heads).
  - **Gel mouth tie G2 30x3 → 30x5** (engineer): it was the push end's weak link sideways, yielding at about 0.45 kN. Top still flush; D1 2 shorter (head z 1282.5, cut 1254); R2 thickness ~6.8 at the tie. +0.23 kg, €1.
  - **Lanyards:** PVC-coated stainless wire rope with crimped loops (the ball chain was Ø3.2 through a Ø3 hole, and it rattles); knob hole Ø3.5.
  - **B6 strap:** plain Ø6.6, drilled at the trial fit through bar 2's nut. The vertical slot let the strap slip under 294 N.
  - **Paperwork.**
    - Weld-symbol standard citation dropped.
    - CB4-011…015 added to the sheet 1 register.
    - "Views identified by title" note; push-end views mirrored so side A is on the right.
    - Sheet 1: handles drawn as loops; powder 8.8 m² (steel 6.2 + aluminium 2.6); "sheet 1 of 10"; A2 alloy stated.
    - Inches as ″; "1,5mm" in DXF names; first-fit and stop-fix wording gone.
    - Spanish terms: encastrada, espesor a remachar, bastidores laterales, vástago, boquilla larga, largueros superiores.
    - Fab notes now 2 numbered pages at a readable size.
    - Inspection record: 37 checks, adding repeat B4 coplanarity and 1270, F3 ≤ 1.5, A1 flat/diagonals ≤ 2, S3 plumb, slot gauge at x 660/1300, D2 bow, handles ±1° and grips, nut torque, half crates ≤ 167 and a delivery trial with the client's gear.
  - **Use notes off the shop sheets** (pan 10 kg, straps, van, ramp, set-up B): they are in the new owner card, `owner_card_rev01.md`.
  - **Weights:** EN 10219 rounded-corner tube sections instead of sharp ones (25x25x1.5 is 1.06 kg/m, not 1.107).
- **Cold check of the fixes** (an independent agent): no blockers. Eight misses were fixed:
  - plug-weld holes 8 x Ø8 added to S1 (model, DXF, STEP, sheets 8–10, Excel), called "soldaduras de tapón" so they aren't confused with the K caps;
  - caster bolts re-sized for the wedge-lock stack: M10x30 for 6–8 mm caster plates, M10x25 for 4–5.5, so the tip lands at z 15.5–22, past the nut and clear of the long's top wall;
  - under-frame 1320 +2/−0 added as the controlling length, so the 1270 clear follows, and checked in CB4-012 nº7;
  - B5 cut 525 (+ 2 caps = 528);
  - X3 note no longer mentions drilling after coating;
  - S3 return written as 11.5 outside on sheet 5;
  - sheet 1 note 2 rewrapped;
  - the last "cadenas" changed to "cables".

  The smaller items were fixed too: labels lifted above the geometry on sheets 4–7, the D1 balloon moved, the sheet 2 notes kept inside the panel, the sheet 9 title fitted, the build order aligned on sheet 1, the last two use phrases removed from sheets 4 and 5, the Excel and STEP dated 2026-11-05, and the sheet 2 stopper label measured from the floor.
- **Result:** steel 59.8 kg, rolling **83.1 kg** (set-up B 70.1), ≈ **€853** incl. VAT (labour excluded). 0 overlaps, 0 clashes with the full load. 0 missing translations; hygiene scan clean.
- **Labour:** the foreman's estimate is ≈ 38.5 h for one cart (26–30 h each in a batch of three), not the 14–20 h assumed. At €35–60/h that is €1,350–2,400.
- **Edo's decisions, open:**
  - grey non-marking DEB tyres;
  - far-end grab loops;
  - far caster bar 12 inboard;
  - badge plus stamped ID;
  - primer under the powder;
  - grinding scope;
  - TIG pan corners;
  - lighter paperwork.

  Still open from before: drains and bungee holes; the ramp's 400 daN rating against the laden cart.

## Edo's decisions on Review 02 (5 Nov 2026)
- **Tyres:** keep the black BSR casters for now. The grey non-marking DEB option is recorded in the owner card and the Excel as a possible later upgrade, if the rigid comes at the same 291 height. The engineer's figures: DEB rolls at 32–40 N against 54–81 N laden, and is 10–25 % softer over kerbs.
- **Far-end grab loops:** no.
- **Far wheels 12 inboard:** left as drawn, still open if Edo wants the 12 mm. Effect if done:
  - lengthwise tip about 0.5° lower (≈31° → 30.5°); far wheels carry +0.6 % of the load;
  - no change sideways or in push force; turns ~1 % tighter;
  - 1408 → 1396 overall (loaded 1451 → 1439, still over a 1400 lift);
  - the far tyre stops being the rubber bumper and the wall-marker.

  Judged a wash; replica-first says leave it.
- **Badge:** no.
- **Primer:** added as a priced OPTION, not in the base build: zinc-rich epoxy powder primer 60–80 µm under the same topcoat, steel only. With it, total film none under 120 µm and none over 250. Est. +€40–80 and +0.6 kg (internal cost sheet ≈ €56).
- **Savings, all taken:**
  - **Grinding:** only where it matters, i.e. faces that flags, boards and gel rolls slide on (bays, slots, cage longs, plug welds), the push end, the caster seats and under the gel base plate. Elsewhere welds stay as welded: full, clean, no spatter. The foreman's estimate is −2 h, €80–120.
  - **Pan A1 corners not TIG-welded:** the 5 x 5 corner reliefs are sealed with MS polymer after coating. This avoids subcontracting aluminium TIG.
  - **Lighter paperwork:** no ISO 9606-1 welder qualification and no cross-cut adhesion coupon; the coater records film thickness min/max. The hold points stay. About −1 h.
  - **B4 caster bars** laser-cut from the DXF by default (holes in place), or flat bar cut and drilled. The notch is already 141.
- **Drain holes:** none, in either the tray or the crate box (removed from model, DXF, sheets, Excel). The crate-box bungee holes stay. Owner card: tip the cart to empty it.
- **Quantity:** quote 1 cart for now. The emails ask for the 3-off unit price too, saying Edo would make 3 if it drops the price considerably. They also ask for the primer option price and now say "2 pages" for the fab notes. **Still not sent.**
- **Cold check 2 (independent agent) on these decisions:** no blockers. Fixed:
  - CB4-012 #20 still said the pan was welded;
  - "dress both faces" left in the sheet 3 rail detail and the F4 notes;
  - TIG mentioned on sheets 4 and 7;
  - B4 laser recommendation missing on sheet 2 and in CB4-011 §1, and the 140x6 stock row now says "only if B4 isn't laser-cut";
  - sheet 2 notes overflowing (note 11 shortened and pointed to CB4-011);
  - clipped labels on sheets 5 and 10;
  - leftover "they drain" on sheet 9;
  - K caps "dressed" only at the push end;
  - the DEB line removed from the shop documents (kept in the owner card and here);
  - label overlaps on sheets 6 and 9;
  - B5, A1 rivet holes and vents named as not in the STEP;
  - the CB4-011 heading kept with its text.

  Final: 0 missing translations, hygiene clean, 0 overlaps, 0 clashes. Rolling 83.1 kg, ≈ €853 incl. VAT, labour excluded; the primer option is ≈ €56 extra (est.).

## Far wheels flush, caster bolts, ramp (5 Nov 2026, Edo: "I like the same in space of 12mm, find the [measured] size from backstage carts"; plates "not sure yet"; "figure out the ramp from the picture")
- **Backstage reference:** the original's far kingpin is 113 from the far face (vector-measured from the catalogue drawing, rev AC). Its 8 in wheel (R101.6) therefore ends ~11 mm **inside** the far end. Our 250 mm wheel on the same kingpin stood 12 **past** it.
- **Change:** the far caster bar moves 12 inboard (wheelbase 1090 → 1078, far kingpin at 125 from the far face), so the tyre ends flush with the far face. Matching Backstage's full 11 mm inset would need 23 inboard and leave only ~5 mm between the rigid wheel and the crate-box end wall, so flush is as close as the box allows (16.5 clear).
- **Effect:**
  - overall 1408 → 1396 (loaded ~1404–1439; lift ≥ 1450);
  - lengthwise tip about −0.5°; far wheels +0.6 % of the load; no change sideways or in push force; turns ~1 % tighter;
  - 0 kg, €0.
- **Caster plate thickness:** both Alex BSR datasheets (2-4686 swivel, 2-0248 rigid) say "chapa de acero hasta 4 mm". The stack is plate 4 + wedge-lock pair 2.5 (DIN 25201 M10: 10.7 x 16.6 x 2.5) + B4 6 + nut 8. That puts an M10x25 tip at z ≈ 18.5: past the nut, 5 under the long's top wall. M10x30 would touch the wall, so N2 is back to **M10x25**, with the rule kept for other sets (tip z 15.5–22). The model's caster plate is now 4 (was a guessed 8).
- **Ramp** (label photo: 400 daN ≈ 408 kg; 3.0 m, 1230 wide):
  - Loaded cart 245–275 kg + one person (~85) = 330–360 kg, which is OK. Two people on the ramp is 415–445 kg, which is over. Rule: one person on the ramp pushing, the second pulling from inside the van.
  - The sill isn't in the photo. Angles on 3.0 m: 570 → 11°, 630 → 12°, 690 → 13.3°, 740 → 14.3°. Push about 60–70 kgf laden.
  - The owner card is updated.

## Pneumatic casters (6–7 Nov 2026, Edo: "We need pneumatic wheels for the cart")
- **Search (Spain/EU stockists):** every 260 mm (10″, 3.00-4 class) pneumatic caster found comes on a plate of 175 x 140 or bigger:
  - Alex WL260: 175 x 140, holes 140 x 105 Ø10 (M8).
  - Tente 3480 PQR 260: P65 plate.
  - Blickle L-P 26x: 175 x 175 / 220 x 120.
  - BS Rollen and Rossbach: 175 x 175, total lock.
  - Basics (UK): 200 x 160.

  The pneumatics that fit our old 140 x 110 / 105 x 80 plate are 200–220 mm and rated 75–100 kg each (Blickle L-P 200R / 220R). They fail the three-wheel rule (275/3 x 1.25 ≈ 115 kg) and would drop the cart 36–59 mm. Backstage's "never without 10 in wheels" under a jockey box points the same way.
- **Pick:** Alex ref. 4-0926 (braked swivel) + 4-0925 (rigid), same series.
  - Tyre 260 x 85, 4-ply, metal rim, ball bearing; 200 kg each; 294 tall; swivel radius 200.
  - Swivel 4.10 kg (datasheet); rigid 3.6 kg (estimate).
  - Brake on the wheel only. Every 260 pneumatic with a total lock uses a 175 x 175 plate, which would cost another ~30 mm of track.
  - Prices not online: est. €95 swivel, €80 rigid incl. VAT.
- **Model changes (routine, stated to Edo before the questions):**
  - Ground 291 → 294.
  - Wheel 250 x 60 → 260 x 85.
  - Caster bars B4 140 → 175 wide (laser-cut, or 180x6 cut to 175); B1 notches 176.
  - Weld nuts DIN 929 **M8** (14 AF) in Ø10.6 at 140 x 105 per caster; outer row y 14.5, 6.0 / 2.0 clear in the long's cavity; four ~5 fillets; hold point 30 N·m.
  - Bolts M8x25 8.8 + DIN 25201 M8 pair, 22 N·m. They suit plates 1–7 mm (tip z 14–22); the plate thickness isn't on the datasheet (model: 5, assumed).
  - **Track 436 → 406** (kingpins 67 in), so the 140-wide plate stays inside the body (3 out, as before).
  - Swivel sweep R200 clears the crate box by 29.5 (was 36.5).
- **Effects:**
  - Laden sideways tip 15.0° → 14.0° (12.8° → 11.9° with the swivels trailing in); lengthwise unchanged (~31–32°).
  - Rolling 83.1 → 85.1 kg; steel 59.8 → 61.6.
  - Cost €853 → €934 incl. VAT (+€81, casters est.).
  - Pan lip 1730 → 1733: ~97 clear of the 1840 door while tilting.
  - Box floor 102 AGL.
  - Easier rolling and softer over kerbs (estimates; the crate-box kerb rule stays).
- **Edo's decisions (6 Nov, after pictures):**
  - **Set B dropped.** Its 200 mm casters (140 x 110 / 105 x 80) don't fit the new pattern, and no 200 mm caster comes on a 175 x 140 plate. It can come back later on bolt-on adapter plates, without touching the frame.
  - **Far wheel stays put** (wheelbase 1078). The 260 tyre now stands 5 past the far face, with 11.5 to the crate box; flush would have left 6.5, where a stone can jam the rigid wheel.
  - Overall length: 1401 over the handles; 1403 with a swivel trailed back (offset + radius ≈ 195); loaded ~1409–1444; lift ≥ 1450 still holds.
- **Package:**
  - BOM C1/C2/N1/N2/N3; set B removed everywhere (sheets 1 and 8, fab notes, Excel).
  - Base sheet notes 9, 11 and 12, the from-below view and table; hole schedule; DXF B4; STEP nut names; inspection checks; quote draft (260 pneumatic, no set B).
  - Owner card rewritten for pneumatic tyres: pressure, brake, M8, no set B.
- **Cold check 3 (independent agent, 7 Nov):** no blockers. Fixed:
  - sheet 1 drew the old 140 x 110 plates;
  - STEP caster names said 250;
  - sheet 1 Spanish notes ran past the right edge (rewrapped, line spacing 1.18, four phrases shortened);
  - B4 corners square (removed from the R5 list on sheet 1 note 5, sheet 2 note 12 and fab notes §6);
  - plates 3 past each side now stated in the sheet 2 C1/C2 row;
  - Excel 180x6 stock note;
  - "N·m" throughout;
  - two sheet 2 captions moved inside their frames; B4 flat dimensions on sheet 10;
  - internal M10 labels in the model;
  - owner card (set B number dropped; straps 1131–1181).

  Also found: the hole schedule on sheet 9 had been carrying hard-coded old B4 hole positions; it now computes them from the model (x 47/187/1125/1265, y 14.5/119.5/420.5/525.5).

## Van sill and ramp angle (7 Nov 2026, Edo: "figure out the height of the van taking the ramp into consideration")
- **Ramp:** Altec RRK-21 datasheet: 3,000 long, 1,000 useful (1,230 overall), 400 kg per unit, made for a height difference of 385–775 (7.4–15°).
- **Sill** (published, empty van). Both generations have the 1,840 high-roof rear door Edo measured, so his van could be either until he gives the year.
  - Sprinter 2018-on, RWD: 617–626.
  - Sprinter 2006–2018, 3.5 t: 660–668.
- **Angle on the 3.0 m ramp:** 11.9–12.0° (2018-on) or 12.7–12.9° (2006–2018). A loaded van sits a little lower.
- **Push, laden 247–277 kg:** 500–600 N on the slope, plus ~40 N rolling (pneumatic, estimate), so 55–65 kgf. That's two people, with only one on the ramp (cart + one person 332–362 kg ≤ 400).
- **Clearances:** break-over ~20° against 12–13° (OK). Gel rolls start to slide at 14–19° nose-down, close to the ramp angle, so the cord across the mouth before the ramp stays.
- Owner card ramp section rewritten.

## Flag-mouth bracket: magnet options (7 Nov 2026, Edo: "revisit the best design for the bracket for the main cart mouth … I liked the idea of having a magnet on it so it stays put")
Concept study only; nothing changed in the model or the package. Scripts and renders: scratchpad `mouth/` (`opts.py`, `render_opts.py`, `mouth_bracket_options.png`).
- **Height for all three:** bar 865–890 AGL (centre 877; model z 570.5–595.5). That is 36 under the flags' mid-side pins (pin underside z 631.75 with flags pulled forward against the stopper) and 80 under the tall loop handles (z 676). It matches the original's lower-rail height (875–899 AGL), where the MINI 10's removable rod sits. The old gate height (z 725–745) is now inside the handle loops, so a hinged arm can only hang below them.
- **A, swing-down arm (recommended):**
  - Arm: 25x25x1.5 tube, 540 long, x −26..−1.
  - Pivot: Ø10 shoulder bolt (M8 thread, shoulder 51 so the nyloc seats on the step) along x through a Ø16 bushing (bore Ø10 H9) in the arm's A end and both walls of post A, with a 1 mm nylon washer.
  - Keeper on post B: a J of 25x5 flat.
    - Back leg lapped on the push face above the arm (z 605.5–640), welded across its top and bottom edges only (the side edges land on the corner radii).
    - Top leg carries a Ø20 pot magnet. The arm's 3 mm strike plate closes onto it.
    - Guard 5 thick, inner face x −28, with a 10 mm, 30° lead-in flare.
  - Open: the arm hangs in front of post A (y 0–25, z 55–596), held by a Ø16 pot magnet in post A's push face at z 150, face 0.5 proud.
  - 0.85 kg, ≈€15. Swing checked every 1° from 0 to −90: 0 hits.
  - **Weak point:** only the magnet holds it closed. It needs 0.31 kgf static and 1.55 at 5 g. Pull-test the magnet on a powder-coated offcut and accept ≥3 kgf. If it lets go, it drops open; the 25 stopper still holds the flags' feet.
- **B, drop-in locking bar:**
  - The same tube at x −30..−5, in two open U keepers of 4 mm strap (25 wide) on the push faces.
  - Floor z 559.5–563.5, a Ø20 pot magnet in each floor, lip with a 15° lead-in.
  - Gravity seats it; the magnets stop it hopping out. It takes ~5 kgf to lift out.
  - On a tether; parks hanging in front of post A on a surface-mounted magnet.
  - 0.83 kg, ≈€17. Lip 89 MPa, corner 98 MPa at 375 N.
  - Closest precedent: the industry's "locking bar", and Backstage's own MINI 10 removable rod at the same height.
- **C, strap with magnetic buckle:**
  - Two welded D-rings at z 583, 25 mm webbing, a magnetic auto-latching buckle (slider type, breaking strength ~25 kg, €7.90).
  - ≈0.08 kg. **Reminder only:** across a 515 span the buckle lets go at ~5–10 kg of flag push.
- **Strength (A and B):** a 750 N shove at mid-span gives 93 MPa in the 25x25x1.5 (S235). The flags' push goes into two supports in both.
- **Cold check (independent agent):**
  - BLOCKER: C can't carry the 750 N case. Kept as an option, labelled light duty.
  - FIX: A had no lead-in to the keeper → flare, inner face −28, H9 bore.
  - FIX: A's parking shoe magnet was clipped by the arm's corners at −88…−89.5° (the 8-angle check missed it) → shoe deleted, magnet moved into post A's face, sweep re-run every 1°.
  - FIX: A's keeper weld carried 8.25 N·m over a 5 mm lever → J with a lapped back leg.
  - FIX: B's 3 mm keepers ran at 157–172 MPa → 4 mm.
  - FIX: A's magnet margin → strike plate and pull test.
  - NITs: bolt naming (Ø10 shoulder / M8), weld only the top and bottom edges, B lead-in, sheet wording.
- **Waiting on Edo:** A, B, C or none. Whichever he picks becomes the next chief-architect round: dimensioned sheet, cold check, then package regen.
- **Edo (8 Nov): "I like the drop pin, but it doesn't have to be a cube bar; it can be a slim piece of metal, something sleek."** He picks B, slim. Proposal (not yet in the package; scripts `mouth/slim.py`, `render_slim.py`, sheet `mouth_bar_slim.png`):
  - **Bar:** flat 25x5 S235, lying flat. That's the cart's own F5/B3 stock, and from the front it reads as a 5 mm line.
    - 540 long, x −26..−1, z 580.5–585.5 (centre 877 AGL; 46 under the flag pins).
    - Plan corners R4; Ø5.2 tether hole at y 33.
    - 0.53 kg.
    - A 750 N shove at mid-span gives 185 MPa (yield 235) and 1.6 mm deflection. A realistic 0.5 g stop of 84 kg of flags (~410 N) gives ~100 MPa.
  - **Keepers:** two Z-bent 25x5 straps per side.
    - Back leg lapped on the post's push face below the bar (z 545.5–575.5), welded across its bottom edge and along the ledge top at the post.
    - Ledge out to x −32 (top z 575.5) carrying a Ø16x5 pot magnet (ZTN-16, ~4 kg nominal, M3, €1.68).
    - Lip x −32..−27, vertical to z 589 with a 5 mm, 15° lead-in.
    - Lift ~9 mm to free the bar. Lip 27 MPa, ledge 36 MPa at 375 N.
  - **Hold:** est. ~3 kg per end through the powder on 5 mm flat, so it lifts one end at a time and won't bounce out below ~10 g.
  - **Parked:** hangs flat on post A's push face (y 0–25, z 1–541) on a short wire tether from keeper A's back leg, held by a Ø16 magnet in the post face (0.5 proud).
  - **Totals:** ~0.70 kg; ~€15 in parts (one 5-pack of magnets gives 3 plus 2 spares).
  - **Check:** 0 clashes seated, lifted 30 and parked with all 28 pins (flags forward).
  - **Next:** Edo's go → sheet, BOM, Spanish notes, regen, cold check.
- **Edo (8 Nov): "The bar should be rotated 90 degrees so it's flush around the side, not this perpendicular format."** Proposal (scripts `mouth/edge.py`, `render_edge.py`; sheet `mouth_bar_edge.png`):
  - **Bar:** flat 25x12 S235 standing on edge in front of the push posts, x −13..−1 (1 mm off the post faces and the divider bars), z 570.5–595.5 (877 AGL; 36 under the flag pins, 80 under the handles). Ends rounded R3 seen from the front; Ø5.2 tether hole at y 34. 1.27 kg.
  - **Why 12 thick:** on edge, the flags push the bar about its weak axis.
    - A 25x5 yields at ~190 N (19 kgf), the same failure as the 4 Nov side rails.
    - 25x10: 232 MPa at 750 N, at yield.
    - 25x12: 161 MPa at 750 N, ~2.8 mm deflection; ~88 MPa at a realistic 410 N.
  - **Keepers:** two Z-bent 25x5 straps per post.
    - Back leg lapped on the push face, z 546–566, welded across its bottom edge and along the ledge top.
    - Ledge x −19..0, top z 566, carrying a Ø10x4.5 pot magnet (CSN-10, ~1.3 kg nominal, M2.5) under the bar's 12 mm bottom edge. A Ø16 doesn't fit the 12 mm pocket without opening a gap behind the bar.
    - Lip x −19..−14 covers the bottom 15 mm of the bar, with a 5 mm, 15° lead-in.
    - Lift 15 mm to free the bar. Lip/ledge ~70 MPa at 375 N.
  - **Parked:** hangs flat on post A's push face, z 5–545, on a short wire from keeper A's back leg, held by a Ø10 magnet in the post face at z 200 (Ø10.2 hole in the 1.5 wall).
  - **Totals:** ~1.39 kg (+0.7 kg on the lying-flat version); ~€15 in parts (one 5-pack of Ø10 magnets).
  - **Check:** 0 clashes seated, lifted 30 and parked (flags forward with all 28 pins).
  - **Bounce-out is the open question:** gravity plus 2 × ~1.3 kg nominal magnets, with 15 mm of lip capture. Pull-test on a painted offcut; the cold check should look at it.
- **Flag model corrected (8 Nov).** Edo said the 4x4 renders looked off.
  - The fit-check flags were filled blocks with a mid-side pin. Makers put the 3/8 in pin at one corner, continuing an edge: Matthews' new 48x48 frames have "three square corners", the fourth carrying the pin.
  - Flags load pin-first at the top corner. On this cart the pins sit at z ≈ 1241 (≈1535 AGL), sticking ~190 out of the mouth. The mouth bar (877 AGL) is ~650 below them, not 36.
  - The model's fit-check flags are now rod frames (Ø9.5, sleeved) with a skin and a corner pin. 0 clashes with the cart; the on-edge bar re-checked: 0 clashes.
  - Gear reference §2.1a (detail pass on flags, frames, crates, apple boxes) added. Skill edit proposed: pin position, 1200 European frames, half crate 168, crate ≠ apple box, gel frames, dots and fingers.
- **Edo (8 Nov): "I think this is very good"** about the on-edge 25x12 bar. Next: put it into the production package (sheet, BOM, Spanish notes, regen, cold check).
- **Into the package (8 Nov).** Sheet 7, BOM, sheet 9 holes, fab notes, inspection, Excel, STEP; regenerated clean. Cold check 4 found:
  - sheet 8's bought-parts table ran under the title strip;
  - a Z-bend can't keep a flat magnet seat on a 19 mm ledge (the bend radii eat it), so the keeper went to three welded flats;
  - the tether hole sat in the lapped back leg (a loop can't pass behind it);
  - Spanish "barra de boca" was already the dividers' D1 name;
  - stale "push end open" text.
- **Weld check on the three-flat keeper (8 Nov, supervisor).** The lip is pushed outward, so its joint to the ledge needs a weld on the inside top corner. That corner is the magnet seat (the magnet's edge is 1 mm from the lip), so only the under-ledge fillet was possible: a single fillet in bending, ~680 MPa at the 750 N case (~370 MPa at a realistic 410 N). Not acceptable.
- **Keeper reworked (routine call): one laser-cut J per post from 15 plate S275JR**, no bends and no joint at the lip root.
  - Profile 19 x 44.5 (DXF H3), centred on the post (y 5–20 / 520–535); back leg x −5..0, z 541–566; floor top z 566 (magnet seat); lip to z 585.5 with a 3x45 lead-in; R1 at the lip root.
  - Welded a=1.5 along both vertical edges and the bottom, nothing on top. Lip root ~63 MPa, weld group ~35 MPa at 375 N per keeper.
  - M2.5 tapped in the floor; N7 = M2.5x8 A2 countersunk, thread-locker, no nut.
  - 34 g each; ~€15 laser minimum charge for the pair (est.). Steel 62.88 kg, rolling 86.4 kg, ~€969 incl. VAT.
- **Tether:** L2 looped round handle A's lower leg (no hole in the keeper), ~200 between loops, cut so the parked bar's top hangs 20–40 below keeper A (bar ≈ z −29..511, clear of the swivel caster).
- **Spanish:** H2 is now "barra de retención" everywhere; L2 "cable antipérdida". Sheet 1 intro and sheet 3 F5/F6 now mention the bar. Sheet 1 note 8 now reads "that are not drawn". Sheet 8 tables re-laid (cell padding), so every bought part is visible. Sheet 10 has an H3 panel.
- **Cold check 5 (8 Nov): no blockers.** Fixed:
  - the parked bar now stands on edge (narrow face on the magnet), so the tether loop can't be trapped behind it; tether runs in front of keeper A's lip; parked top 10–25 below the keeper (bottom above the swivel tyre);
  - the internal cost sheet now carries the €15 minimum charge for H3 (total ≈ €969; the 25x5 stock also dropped from a whole bar to a 2 m cut length, about −€9);
  - sheet 1 notes: R5 corner rule excepts B4, H2 (R3 ends) and H3 (per DXF); the "grind the push end flush" rule excepts the H1/H3 fillets (also CB4-011 §4); masking now lists the M2.5 threads and post A's Ø10.2;
  - H3 may be cut by laser or waterjet, legs 5 ±0.2, edges square within 0.3 (5 mm legs in 15 plate are thin for some lasers);
  - M1 ordered "countersunk for M2.5"; sheet 10 intro cites sheet 7; sheet 7 label inside its frame and an "M:" tag on H3; owner card: the bar is not a handle.
- **Re-check of those fixes (8 Nov): no blockers.** Also done:
  - delivery test: with the bar parked, swivel caster A turns a full circle and brakes without touching it (the tyre clears on paper; the fork and pedal aren't modelled);
  - the R5 rule on sheet 1 now matches CB4-011 §6 (R5 only on the tray wing ends and the top pan), and CB4-011 §6 lists H2 and H3; the inspection row points to §6;
  - "laser or waterjet" everywhere for H3, the shop confirms the 5 mm legs when quoting (quote draft too);
  - the tether loop "wraps the front edge, never between bar and post"; decimal commas in the Excel blank sizes.
- **Edo (8 Nov): "one side of the bar should be bolted so the piece doesn't get loose", and the magnet "at the vertical side of the mouth so that it can stay upright. So it's easy to come down and up".**
  - Swinging UP from post A would run straight through handle A (loop at z 676–1056, reach 76), so I showed him the mirror: bolted at post A, it swings DOWN and hangs on post A on the existing magnet. Picture: retaining_bar_pivot.png. **Edo: "Swing down is fine."**
  - Engineering calls (routine):
    - pivot = steel rivet nut M6 in post A's push face (Ø9 hole at z 583), with a precision-tube sleeve Ø10x1.5 cut to the bar + 0.3 and a button-head M6x25 + washer. The nut's ~1 mm head is the bar's stand-off. There's no room for a welded tab: the bar is 1 mm off the face.
    - pivot end full round R12.5 (it never sticks out past side A while swinging); far end R3.
    - keeper B = the same J, welded upside down; Ø13 magnet (~3 kg) in its ceiling, because it now holds the free end up (0.64 kg). Keeper A, the tether and its hole are gone.
    - parking magnet now 1.0 proud, so it touches the hanging bar.
  - Swing path checked on the model at 10–90°: no contacts. Hanging bar z 55.5–595.5.
- **Cold check 7 (8 Nov), swing-down bar: one blocker, fixed.**
  - Blocker: sheet 10 in the merged drawing PDF had lost most of its text (pypdf mixed objects from freed readers). Fixed in merge_set.py; the regen now compares every merged page's text with its sheet.
  - Fixes:
    - stop H4 so the open bar can't swing past vertical;
    - N8 set before coating so H3/H4 can be welded with the bar on its pivot;
    - Ø10.3 bore masked; sleeve cut to the painted bar;
    - reduced-head N8; X1 thread-locker;
    - stale "desmontable"/R3/masking text on sheets 1 and 3; F1 lists the Ø9; "techo" not "suelo" on sheet 10.
  - Open point for Edo: the closed bar is held up only by the catch magnet (~3 g margin). A turn-button catch at post B would lock it positively if he wants that.
- **Cold check 8 (8 Nov): no blockers.** Fixed: text under the title strip on sheets 1, 7 and 8 (and a new automatic test for it); the stale Ø9 note on sheet 9; N8 timing (after frame and handles, before H3/H4); X1 cost marked as an estimate. Totals: steel 62.85 kg, rolling 86.4 kg, ~€973 incl. VAT.
- **11 Nov, Edo after the 3D explorer: no lip at the mouth; crossbars in line; tube ends closed in the 3D; flags drawn right.**
  - Mouth: `tray_push_rim=0`. The stopper was his own request of 3 Nov; the original is flush. Tray edge flush 0/−1 with ground seams 15/100. The D1 bars, the gel tie and the base plate stay 2 back (`div_setback=2`): flush, they would rub the swinging retaining bar (cold check 9). D1 foot: fillets on the two sides and the back, left as welded, + one short bead on the push face in front (bar foot, floor edge and end tube), ground flush.
  - Cost of the change: the retaining bar alone holds the load; with it down, things slide out on a slope; short gear slips under it. It is a leaning-load stop (750 N), not an impact stop (yields after ~3 J; 97 mm of free run brings 4–27 J): seat the load before a mouth-down ramp.
  - Crossbars, Edo's picks from pictures: upper back bar stays 50 and is centred on the upper side rails (z 824.5–874.5); lower side rails and lower back bar dropped 64.5 to the closed retaining bar's height (z 570.5–595.5, 543.5 above the floor): one line right round. No weight. The lower rail leaves the original's 608; the upper keeps 810.
  - Caps: K1 x 8 and K2 x 5 were always in the cut list; now solids in the STEP (`caps.py`) and in the explorer. No other open tube end in the model.
  - Flags: fit-check pin moved back from the top corner to mid-side, 197 long. The 8 Nov corner-pin "correction" was an inference and was wrong for 4x4s; Edo's own photo shows mid-side T-joints. Gear reference corrected.
  - Cold check 9: no blockers; six fixes applied (see the package doc).
  - Cold check 10 (after the crossbar change): no blockers; eight fixes applied (see the package doc). The ones that matter:
    - D1 foot, one wording everywhere: fillets on the two sides and the back left as welded; in front one short bead on the push face joining bar foot, floor edge and end tube, ground flush;
    - bay batten (177) tried 10 or more above the floor;
    - general notes on sheet 1 wrapped at the source (long source lines had widened the Spanish block until it clipped);
    - frame weight 18.02 everywhere (sheet 3 had counted four posts like post B).
  - Re-check 10b: the eight fixes hold; its own small findings applied (H4 in the grinding exemption, "nothing proud of the push face" in the record, gauge heights worded alike, label clean-ups on sheets 2, 4 and 9).
  - Loaded length (estimate, catalogue pins 178–216): about 1410–1445 with the flags pushed back against the back bars (x 1315; the 7 Nov figure), about 1505–1545 with them forward against the retaining bar (97 of free run). The owner card gives both. The model's fit-check flags sit at x 1295, 20 forward of the back bars.
  - Steel 62.66 kg, rolling 86.2 kg, cost ≈ €972.

- **Board slots 58 (11 Nov, Edo: "Widen both we can still use it with mirrors anyway").**
  - Bays 163 / 58 / 58 / 163 (`bays` in the model; were 179 / 42 / 42 / 179). Centre bar unchanged at y 262; outer bars at y 188 and 336; bar centres 74.
  - Sizing: C-100 frame 50 (maker's figure, not measured) + 2 x 2 felt + 4 play = 58. Each bay loses 16: 12 flags with 13 of play (13 flags would need 166.5). 24 flags + 2 boards.
  - Mirrors still go in: 22 of play between the felts, so they lean about 1.5° and can rattle. Edo accepted that.
  - Hard-coded slot, bay, pitch, gauge and flag-count texts in the sheet scripts, CB4-011 and CB4-012 now come from the model.
  - 0 overlaps, 0 clashes with 24 flags and 2 boards. Weight and cost unchanged.
  - No margin left: the worst-case bay is 163 − 8.5 = 154.5 and 12 flags need 154 with their play, so 58 is the widest slot that keeps 12 flags a bay. Bay go-batten 155 (cold check 11: 161 left nothing for the tolerance stack).
  - Use rule from cold check 11: boards ride pushed forward against the retaining bar; pushed back, only the mid bars hold them and the foot can skate sideways.

- **Review 03, production readiness (12 Nov, Edo: "lets just keep it the way things are, can we do a pass to confirm that everything is ready for production?").**
  - Design frozen. Five cold reviewers (numbers, paperwork, foreman, engineer, crew): all "ready after fixes", no part that would be made wrong. About 45 routine fixes applied. The full list is in the package summary, "Review 03".
  - Design-level calls, each routine (no function or look change, under €50 and 1 kg):
    - Crate-box knobs made captive with an O-ring N11 on each stud; the lanyards L1 are gone. A lanyard on a knob that needs five turns winds round it and binds after about one (foreman). −€7.
    - The long's outer wall gets a 175 flush seam to each caster bar: it carries the caster's couple (engineer: 74 MPa at 2 g without it, 11 MPa with it).
    - The push-post feet are welded on four faces, with only the push face dressed (engineer: 500 N sideways on a handle puts 145 MPa on these welds; grinding to a 1.0 throat would take it to 220).
    - The parking magnet M1 is set 0.2 off the hanging bar with a feeler, so the swinging bar can't strike it (0.8 proud in the model).
    - Bay go-batten 154 (the tolerance stack gives 154.25). Slot jig: 58.5 spacers, not a pitch comb. A 56 go-gauge only at mid-span.
    - DXFs carry the R5 / R3 / R2 corners the notes asked for.
  - Payload wording corrected: 250 kg is set by the casters (three-wheel S 1.78), not the frame.
  - Open for Edo, before fabrication: stop H4 (20 x 3, bends at about 1.8 kN, against an estimated 2–5 kN from a free drop of the bar) or 50 x 3 welded on three sides (about 4.4 kN; +0.03 kg, €0, the width stays 546).
  - Marginal, no change: F5 (flat 25x5) under a 0.8 g van stop if the flags bear on it alone.
  - Steel 62.66 kg, rolling 86.2 kg, cost ≈ €967. Labour estimate now 38.5–53 h for one cart.

- **Board slots 68 (13 Nov).**
  - Edo measured his C-100 frame at 60 mm at its thickest, pads and yoke included. It did not fit the 58 slots.
  - His choice: widen both slots to 68 (64 clear with felt, 4 play), with bays 153 = 11 flags each (22 in all, −2).
  - Only the divider bars move. Same parts, weight and cost.
  - 68 is the widest slot that keeps 11 flags a bay with margin.
  - Cold check 13: READY AFTER FIXES. Fixed: D2 mid bars straight within 1 sideways (the mid-span gauge assumes it); DXF meta values carry the issue date, not the library version; owner card clear height taken to the gel bed bars (about 1245); explorer says the 60 includes pads and yoke.
  - Re-check 13b: READY. Nit taken: mid-span go-gauge 66 → 65, since a cart at every tolerance limit can measure 65.5 there (65 still leaves 61 between the felt for a 60 frame).
- **Final pass before quoting (16 Nov).** Edo chose the 50x3 stop H4: 32 long, lapping 19 of post A, welded on three sides, about 2.5x the old stop in bending; still lowered by hand, never dropped. Steel 62.68 kg, rolling 86.2 kg, cost ≈ €968. Three independent checks and a re-check; small wording fixes only. Emails final: Metalcar and Curvat, no date, no phone.
