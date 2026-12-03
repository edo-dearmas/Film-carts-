# E — Industrial-design language and craft techniques for welded-steel film carts

> Reference doc for the `film-cart-design` skill, compiled 4–5 Nov 2026 from a web research pass. Every number carries its source inline; *(inference)*, *(derived)*, *(calc)* and *(title only)* mark what is reasoning or unread. Verify before relying on a number for a drawing.

> **On Edo's cart, replica-first wins** over these general rules. Edo rejects plungers and spring latches, so the B9 line "spring plunger on every gate" does not apply to his cart; the "M8 / 13 mm wrench" suggestion is generic (his cart uses M10 caster bolts and M6 knobs). The K-factor here (~0.35 at R = t) differs from the 0.44 used in the Issue 01 DXFs, which say "formed sizes govern": agree the bend deduction with the shop.


*Research file for the film-cart design skill, compiled 2026-11-04.*
- *Web sources are cited inline as [title](url).*
- *"(inference)" marks my own reasoning.*
- *"[project data]" marks cart facts the skill already holds, not re-checked here. The running example is a G-01 MINI-class 4x4 cart: 25×25×1.5 mm tube frame, 2.0 mm folded tray and gel pan, ½ in divider bars, 8 in casters, black textured powder, clears doors under 80 in.*
- *§6 lists which sources were opened.*

---

## 1. Twenty rules

1. **Start from the payload.** Work in this order: gear envelope (flags; 19×13×11 in crates [project data]), then clearance budget, then structure, then finish (inference; see B1).
2. **One tube, one radius, one fastener, one wrench.** [Vitsoe 606](https://vitsoe.com/606) runs a whole system on one E-Track and one pin. For this cart that means 25×25×1.5 tube, one handle bend radius, and M8 bolts on a 13 mm wrench (inference).
3. **Merge parts that fail Boothroyd's test.** If a part doesn't move, needn't be a different material and needn't come off for service, merge it ([DFMA](https://www.dfma.com/resources/part-consolidation)).
4. **Bend, don't weld.** Fold rims, flanges and hems; "eliminate welding" is TWI's first distortion rule ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)).
5. **Brace with closed tube and shear panels before gussets.** The G-01 MINI carries 800 lb with no gussets or diagonals [project data]. The tray and pan do the bracing (inference).
6. **Make the hierarchy visible.** Primary members (25 sq) should read clearly bigger than secondary ones (12 sq), and visual mass should sit low ([NN/g](https://www.nngroup.com/videos/visual-weight/); application inference).
7. **Use three datums and centreline dimensions.** The datums are the floor, the push-end plane and the centreline. Dimension tube from its centreline, never in chains ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)).
8. **Flush or clearly offset.** Faces are either in one plane or stepped at least 3 mm apart, never "nearly flush" (inference).
9. **Size welds to the throat.** An 8 mm leg where 6 mm will do adds 57% more weld metal and more distortion. Use stitch welds where strength allows ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)).
10. **Leave honest beads.** Show even fillets. Grind only butt or mitre welds on show faces, and never grind a load-bearing fillet flush (inference).
11. **Sheet basics.** Use IR ≈ t and flanges ≥ 4t (in practice ≥ 10 mm on 1.5 mm sheet and ≥ 12 mm on 2.0 mm). Keep features ≥ half the die width from a bend, and make reliefs t + R deep ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths); [SendCutSend](https://sendcutsend.com/guidelines/bending); [Protolabs](https://www.protolabs.com/resources/blog/bend-relief/)).
12. **Get the K-factor from the shop's test bend.** Start at K ≈ 0.35 for IR = t ([Fabricator K-factor](https://thefabricator.com/thefabricator/article/bending/calculating-k-factors-for-the-press-brake)).
13. **Make parts self-jigging.** Use tab-and-slot with about 0.08–0.13 mm clearance per side, plus 0.05–0.08 mm for powder ([SendCutSend](https://sendcutsend.com/blog/mastering-tab-and-slot-design-for-efficient-metal-fabrication/)). Make tabs asymmetric so parts fit only one way (inference).
14. **Never tap 1.5 mm wall.** M8 gets only about 1.2 threads there (inference). Use rivnuts after coating, welded bosses or through-bolts ([PEM](https://www.pemnet.com/eu/technical/rivet-nut-vs-weld-nut)).
15. **Bolt on every wear part.** Casters, bumpers, grips and rub strips should be bolted, standard parts stocked as spares (inference; spares culture [project data]).
16. **Vent every closed section and give the coater hanging holes.** Trapped pretreatment water boils in the cure oven and ruins the coat ([Keystone](https://www.keystonekoating.com/blog/drain-hole-for-powder-coating/)).
17. **Finish in black textured powder, and protect the edges.** Black avoids reflections on set and texture hides grind marks, but black chips on edges ([DVinfo](https://www.dvinfo.net/forum/photon-management/484990-black-vs-chrome-c-stands.html); [Tiger](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)).
18. **Let shape explain each zone.** The push end, mouth, hook points and brake should read without labels ([Norman 2008](https://www.alice.id.tue.nl/references/norman-2008.pdf)).
19. **Treat ergonomics as inputs.** Put handles near elbow height (about 89 cm) and aim for a start force ≤ 220 N and a rolling force < 180 N ([Safe at Work CA](https://www.safeatworkca.com/safety-articles/carts-push-pull-guidelines/)).
20. **Mock up 1:1, then cold-check.** Build the mock-up in cardboard and tape and try it with real gear. Then run the §4 checklist and get an independent check ([cardboard prototyping](https://thisisservicedesigndoing.com/methods/cardboard-prototyping); cold-check habit [project data]).

---

## 2. Part A — Industrial-design language for utility equipment

### A1. Rams' ten principles ([Vitsoe](https://www.vitsoe.com/gb/about/good-design))

| # | Principle (condensed) | → Cart |
|---|---|---|
| 1 | Innovative: moves with technology, not for its own sake | Use tube-laser tab-and-slot and folded trays for cheap accuracy. No gimmicks. |
| 2 | Useful: removes anything that detracts | Every bar carries, guards or attaches. No decorative gussets, logo cut-outs or "lightening" holes. |
| 3 | Aesthetic: only well-executed objects are beautiful | Even beads, aligned members, consistent reveals and crisp folds. |
| 4 | Understandable: self-explaining structure | A grip finds the push end, mouth and hooks at a glance. |
| 5 | Unobtrusive: tools are neutral | Black textured finish and one small badge. The gear is the star. |
| 6 | Honest: doesn't overstate | The capacity plate shows the tested figure. No fake rivets, no "billet" styling. |
| 7 | Long-lasting: avoids fashion | A plain orthogonal frame and bolt-on wear parts give a 20-year rental life (inference). |
| 8 | Thorough to the last detail | Tube ends, edge breaks, bolt orientation and bead finish are all drawn. Nothing is left "per shop". |
| 9 | Environmentally friendly | Right-sized tube and welds, repairable, single-material steel (inference). |
| 10 | As little design as possible, "Less, but better" | Fewest parts and sizes. The G-01 MINI frame, with no mid posts or bracing, is the model [project data]. |

### A2. Form follows function; honest construction
- **Form follows function.** Sullivan wrote "form ever follows function" in his 1896 essay *The Tall Office Building Artistically Considered* ([Wikipedia](https://en.wikipedia.org/wiki/Form_follows_function); [excerpt](https://giarts.org/node/1678)). → Cart: the form is the payload envelope plus the load path. Question any line that can't be traced to a flag, crate, caster or hand.
- **Honest construction.** This extends Rams #6, "doesn't overstate" ([Vitsoe](https://www.vitsoe.com/gb/about/good-design)), to how a thing is made (inference). → Cart: a fold shows its radius, a weld looks like a weld, and a bolted wear part shows its bolts. Never dress a weld up as a casting.
- **Readable load path** (inference). → Cart: caster → plate → tray → posts → rails → top frame should read as one chain. No member should end in mid-air.
- **The structure is the decoration** (inference). → Cart: the rhythm of dividers and posts is the identity, not stickers.

### A3. Affordances, signifiers, product semantics
- **Affordance and signifier.** An affordance is a relationship between an object and an agent. A signifier is a perceivable cue that shows where and how to act, and designers must provide signifiers ([Norman 2008](https://www.alice.id.tue.nl/references/norman-2008.pdf); [IxDF](https://ixdf.org/literature/topics/signifiers); [uxdesign.cc](https://uxdesign.cc/you-have-been-using-affordances-wrong-ac8ae92b9942)). → Cart: a round, hand-sized loop at elbow height says "push here". A flat bar at the same height says "tie off here".
- **Signifiers a cart needs** (inference). → Cart:
  - Push end: handles, brake pedal and swivel casters together.
  - Mouth: open, with lead-in chamfers on the divider tops and the tray lip.
  - Hook points: at one consistent height.
  - Tie-downs: sized for a ratchet-strap hook.
  - Lift points: where two people grab for the lift gate.

  If a zone needs a text label, its form failed.
- **Product semantics.** Krippendorff and Butter introduced product semantics in 1984 as the study of the symbolic qualities of forms in their context of use. That definition is quoted from memory; the 1984 paper was not opened. Krippendorff later argued "design is making sense (of things)" ([Krippendorff 1989](https://pervasivedesign.cmi.hro.nl/literatuur/meaning_Krippendorf_On%20the%20Essential%20Contexts%20of%20Artifacts%20or%20on%20the%20Proposition%20That%20%22Design%20Is%20Making%20Sense%20%28OfThings%29%22.pdf); [Krippendorff, "Design"](https://www.asc.upenn.edu/sites/default/files/2021-03/Design.pdf)). *The Semantic Turn* (2006) frames design around meaning in four settings: in use, in language, across the lifecycle, and among other objects ([Wikipedia](https://en.wikipedia.org/wiki/The_Semantic_Turn)). → Cart:
  - Use: loading flags in the dark.
  - Language: crew words (push end, mouth, jockey box, gel pan) map to visible parts.
  - Lifecycle: rental abuse, repair and resale.
  - Other objects: it fits the crates, stands, 5/8 in pins and baskets crews already own [project data].
- **Constraints and mapping** (inference, after Norman). → Cart: asymmetric tabs and one-way pins make wrong assembly impossible. The brake pedal sits beside the caster it brakes.

### A4. Visual weight, proportion, grid, datums
- **Visual weight.** How strongly an element draws the eye, set by its size, contrast, colour and density ([NN/g](https://www.nngroup.com/videos/visual-weight/)). → Cart: dark, dense, large and low reads as heavy. Keep casters, tray and jockey box low and the top light. A 50 mm pan lip reads as a line; a 150 mm lip reads as a box on stilts (inference).
- **Stance** (inference). → Cart: casters set slightly in from the ends look planted. Corner-mounted casters look twitchy and catch toes.
- **Simple ratios** (inference; no source opened). The eye reads 1:1, 1:2, 1:3 and 2:3; √2 and the golden ratio are optional. → Cart: set rail heights at simple fractions of the post or at payload datums, not at arbitrary round numbers.
- **Modular grid.** Systainer heights are multiples of 52.5 mm (105, 157.5, 210, 315, 420) on a 396×296 mm footprint ([Wikipedia: Systainer](https://en.wikipedia.org/wiki/Systainer)). Vitsoe 606 has two bay widths, 65 and 90 cm ([Vitsoe 606](https://vitsoe.com/606)). → Cart: use the milk crate (19×13×11 in; half crate 6½ in [project data]) as the vertical module and the 25 mm tube width as the hole pitch.
- **Meaningful datums** (inference). → Cart: tray floor, crate top, rail tops, top-frame plane and the 80 in door [project data]. "About 600 mm" is a warning sign; "crate top + 25 mm" is a datum.

### A5. Rhythm, repetition, consistency
- **Identical elements at equal pitch.** Vitsoe 606 repeats one E-Track and one pin ([Vitsoe 606](https://vitsoe.com/606)). → Cart: equal divider pitch (about 57 mm [project data]), and identical posts, caster plates and hook tabs.
- **One radius, one section, one fastener family** (inference). → Cart:
  - all handles bent to one centreline radius, so one die serves all;
  - all edge breaks 0.5 mm;
  - all sheet corners R5;
  - one bolt head throughout.
- **Consistent joints** (inference). → Cart: the same weld size on equal joints, the same end treatment on every tube, the same setback wherever a secondary member meets a primary.

### A6. Hierarchy, restraint, negative space
- **Primary, secondary, tertiary** (inference). → Cart: 25 sq frame, 12 sq dividers, 3 mm plate tabs. A step of 2× or more in section reads as hierarchy; a step under 1.5× reads as inconsistency.
- **Restraint.** Follows Rams #10 ([Vitsoe](https://www.vitsoe.com/gb/about/good-design)) and DFMA part-count reduction ([DFMA](https://www.dfma.com/resources/part-consolidation)). → Cart: at most 2 tube sections, at most 2 sheet gauges and 1 bolt size, counted on the BOM.
- **Negative space is designed** (inference). → Cart: the open push end, the bays and the gaps between rails are part of the form. Even gaps read calm; uneven gaps read accidental.

### A7. Detailing
**Tube ends** (inference unless cited). Four options:
- welded cap plate: flush or 0.5–1 mm proud, edges broken, sealed;
- plastic insert caps: cheap, but they fall out on rental carts;
- mitres: give a continuous line, but cost more weld and cutting accuracy;
- butt or coped joints with the primary running through: cheapest, and they show the hierarchy.

→ Cart: mitre only where a continuous line is the point (loop handles, top-frame corners). Use butt joints elsewhere and cap every visible open end.

**Venting and seams**
- **Vent closed sections.** Pretreatment water trapped in a closed section can boil in the cure oven and ruin the coat. Parts also need hanging holes ([Keystone](https://www.keystonekoating.com/blog/drain-hole-for-powder-coating/)). → Cart: drill one small vent per cavity on a hidden face, show it on the drawing, and let the coater set its size (inference).
- **Tube seam.** Locate the seam away from mating parts and call it out ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)). → Cart: turn the seam to the inside or underside of rails.

**Weld beads: shown or ground**
- **Throat, not bead, sets strength.** A convex bead adds no allowable strength, only distortion ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)). → Cart: specify fillet sizes and add the note "do not grind fillets".
- **What grinding does** (inference). Grinding a fillet flush removes throat. A full-penetration butt or mitre weld can be ground. → Cart: grind and blend only the show-face mitres on handles and top frame; leave clean MIG beads elsewhere.
- **What texture hides.** Textured powder hides grinding and machining marks ([Tiger](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)) but not spatter, porosity or undercut (inference). → Cart: specify "all spatter removed, no porosity".
- **Consistent beats invisible** (inference). → Cart: the same leg, length and torch angle on every equal joint reads as craft.

**Fasteners** (inference unless cited)
- **Orientation.** Heads on the visible side and nuts inside, axes parallel within a zone, one head style, 1–3 threads showing past the nyloc. → Cart: caster bolts heads down; bumper bolts heads out; no bolt tips where flags slide or hands reach.
- **Inserts after finishing.** Fitting inserts after coating avoids masking and recoating ([PEM](https://www.pemnet.com/eu/technical/rivet-nut-vs-weld-nut)). → Cart: fit rivnuts after powder.

**Edges** (inference). → Cart:
- deburr every laser edge and break exposed edges about 0.5 mm so the powder wraps them;
- hem or flange any edge a hand or flag drags across (pan lip, tray mouth);
- radius the outside corners of pans and plates R5–R10, with nothing sharp at shin height.

**How joints read** (inference)
- The primary member runs through and the secondary stops against it.
- A secondary member is flush or set back at least 3 mm, never 0.5–1 mm proud.
- Symmetric joints get symmetric beads.
- Don't butt-weld thin sheet where a fold would do.

→ Cart: set divider bars back 3 mm from the frame face, and weld rails between posts so each post line stays unbroken.

### A8. CMF (colour, material, finish)
**Why black and grey textured finishes dominate**
1. **Reflections.** Chrome reflects "literally EVERY direction", while black hides gear in night shots and near windows ([DVinfo crew thread](https://www.dvinfo.net/forum/photon-management/484990-black-vs-chrome-c-stands.html)). → Cart: carts sit at frame edge next to reflective sets.
2. **Work marks.** Textures "effectively mask small imperfections" such as grinding and machining marks ([Tiger](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)). → Cart: sanding marks and small dings are forgiven, so finishing costs less.
3. **Convention.** Backstage's default is steel in Black Hammertone, with Gray Hammertone on baskets [project data]. → Cart: matching it puts the cart in the crew's family of gear (inference).
4. **Dirt.** Grime, tape residue and fingerprints disappear (inference).
5. **The trade-off.** Black "rubs, scrapes and chips off pretty quickly", and crews see chrome as tougher ([DVinfo](https://www.dvinfo.net/forum/photon-management/484990-black-vs-chrome-c-stands.html)). → Cart: protect wear edges with rub strips, bumpers or bolt-on wear plates.

**Durability versus look**
- **Film build.** Texture goes on at a heavier film build. Gauges read the peaks, so the valleys are thinner, and a primer basecoat is "the safest method" ([Tiger](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)). → Cart: specify primer plus textured topcoat, and ask the coater for film build at peaks and valleys.
- **Texture choice.** Hammertone's leafing pigment floats to the peaks, and wrinkle finishes must not go over a primer ([Tiger](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)). → Cart: for chip resistance, choose fine, rough or hammertone texture, not wrinkle.
- **Touch-ups** (inference). Touch-ups on texture always show. → Cart: carry a matching aerosol, and make the chip-prone zones replaceable parts.

**Safety and contrast on dark stages**
- **Safety colours.** ISO 3864 uses red for prohibition and danger, yellow for caution, blue for mandatory actions and green for safe conditions, with yellow-black stripes for hazards ([Wikipedia: ISO 3864](https://en.wikipedia.org/wiki/ISO_3864)). → Cart: use yellow sparingly, and only on true protrusions such as a pull bar or an open gate.
- **Glow tape.** Film suppliers sell luminescent "glow" gaff tape ([Pro-Glow, Filmtools/Pacrad](https://www.pacrad.com/pro-tapes-pro-glow-gaff-glow-in-the-dark-tape-1-inch-x-10-yards.html)). → Cart: give flat, clean 25 mm tape lands at the lower corners and handle ends instead of painted safety colour (inference).
- **Trip risk.** Chrome is "more apparent to the peripheral vision" ([DVinfo](https://www.dvinfo.net/forum/photon-management/484990-black-vs-chrome-c-stands.html)), so low black members are a trip risk. → Cart: the glow-tape lands double as a contrast cue (inference).
- **Reflective tape** (inference). Retroreflective tape flares under film lights. → Cart: prefer removable glow tape to permanent reflective marking.

### A9. Graphics *(no designer source found; all inference)*
- **Badge.** One badge in one place, on a datum. → Cart: an engraved plate centred on the push-end crossbar, top edge level with the bar's top, two rivets on the hole grid. No stickers on wear faces.
- **Capacity plate.** It goes where the loader looks: the push end or the mouth. → Cart: show load (kg/lb), model, serial number, date and maker. The load must be the tested value (Rams #6).
- **Serial number.** Deep-stamp or laser-mark it on the frame before coating so it survives powder and repainting.
- **Alignment.** Graphics align to members and holes, never angled and never floating mid-panel.

### A10. Design families: platform plus modules
- **Fixed interface, variable modules.** Systainer keeps one footprint and one height module. T-Loc (2010) is "backwards compatible", Systainer³ (2019) is "compatible with all older Systainer models", and several brands sell compatible boxes ([Wikipedia: Systainer](https://en.wikipedia.org/wiki/Systainer); SYS 3 TL = 396×296×210 mm, [Toolstop](https://www.toolstop.co.uk/festool-497565-systainer-t-loc-sys-3-tl-396-x-296-x-210mm/)). → Cart: freeze the crate module, the hook-bar height and Ø, the 5/8 in pin pattern and the post hole grid; let the modules vary.
- **Continuity.** Vitsoe has made 606 since 1960. Parts hang on the E-Track with a pin and no tools, colours stay available, parts are repairable, and used components resell near new ([Vitsoe 606](https://vitsoe.com/606)). → Cart: publish one accessory-interface drawing and keep it stable.
- **Industry interfaces.** Backstage keeps the Mini family 21¼ in wide, its bolt-on stand holders swap between carts, and its mounting standard is the 5/8 in baby pin with a 5/16-18 female thread [project data]. → Cart: adopt these rather than inventing new ones.
- **Shared parts** (inference). → Cart: the 4x4, Mini and Coaster variants share posts, caster plates, handles and bumpers.
- **Part numbers.** Backstage's pattern is prefix, number, size word, option: G-01 MINI 10 means grip, 01, Mini width, 10 in wheels [project data]. → Cart: use FAMILY-PLATFORM-PART-REV (e.g. `GC-4X4-P01 rev C`), with drawings and etched marks sharing the root (inference).

### A11. Benchmarks
*I found no designers' write-ups for most of these within budget. The notes are inference unless cited.*

| Product | Lesson | → Cart |
|---|---|---|
| Vitsoe 606 | One interface, two module widths, tool-free hanging, decades of compatibility ([Vitsoe](https://vitsoe.com/606)) | Freeze the accessory interface |
| Festool Systainer | One footprint, a 52.5 mm height module, cross-generation and cross-brand compatibility ([Wikipedia](https://en.wikipedia.org/wiki/Systainer)) | The crate is the cart's "Systainer" |
| Magliner | A simple platform that crews rebuild into the standard "Mag" cart | Leave holes and flat lands for crew mods |
| Pelican cases | Protected corners and obviously operable latches | Corners are wear parts; pins look operable |
| Snap-on tool carts | Even drawer pitch, one handle type, caster brakes | One repeating module, one handle |
| Cambro and hospital carts | Bumpers all round, cleanable radiused corners | Corner bumpers, radiused sheet |
| Aerospace ground-support equipment | High-vis colour, tow interfaces, maintainability in the spec | Write service and spares into the requirements |
| Inovativ carts | Modular accessories on rails | The rail is the interface |
| Peak Design | Consistent chamfers, one connector across products ([story](https://ca.peakdesign.com/story)) | Consistent detailing is the brand |
| Military and industrial | Human-engineering criteria such as glove clearances and labelling ([MIL-STD-1472F](https://denix.osd.mil/soh/references/military-standards/mil-std-1472f-human-engineering)) | Size clearances for gloved hands |

### A12. Visual checks
- **Squint or blur test.** Shows what dominates, so it tests hierarchy ([Polypane](https://polypane.app/blog/debug-your-visual-hierarchy-with-the-squint-test/); [uxdesign.cc](https://bootcamp.uxdesign.cc/have-you-heard-of-the-squint-test-95f26f6e3b9)). → Cart: the 3-view should blur to one box on wheels with an obvious push end. A bracket that pops out is too heavy.
- **Silhouette test** (inference, borrowed from character and vehicle design). → Cart: fill the side and end views black. The push end should still be recognisable, with no spikes and handles still readable.
- **3-view proportion check** (inference). → Cart: views side by side at one scale. Rail spacing, post spacing and caster inset should share ratios, and the plan should be symmetric.
- **"Made by one hand" audit** (inference). → Cart: list every radius, section, fastener, edge break and weld size and count the unique values. Allow at most 2 of each, and justify any outlier in writing.
- **Door and van overlay.** → Cart: check against the 80 in door and the van opening [project data].
- **Mirror test** (inference). → Cart: flip the side view. Any asymmetry without a function behind it is a warning sign.

---

## 3. Part B — Simple but powerful techniques for welded tube and sheet

### B1. Design from the payload outward
1. **Envelope.** Model the payload as blocks: flags (count × thickness), boards, crates (19×13×11 in), half crates and gel rolls [project data].
2. **Clearance budget** (inference). Gap = gear variation + fabrication tolerance + powder on both faces + a glove and dirt margin. Write it beside each fit.
3. **Interfaces** (inference). Hands (grip Ø 25–32 mm, ≥ 50 mm clear behind it for a glove), stands, pins, baskets, van floor, doors.
4. **Structure last.** Place members to hold the envelope, at datums.

→ Cart: the G-01 MINI's 490 mm clear width splits into 178 mm bays and two 44 mm board slots [project data]. The frame follows that split.

### B2. Fewer sizes; identical and mirrored parts; symmetry
- **Boothroyd's three questions.** Does the part move? Must it be a different material? Must it be separate for assembly or service? ([DFMA](https://www.dfma.com/resources/part-consolidation); [DFMA best practices](https://pressbooks.palni.org/designmanufactureassembly/chapter/chapter-5/)). → Cart: merge the rail and end crossbar into one bent tube. Keep the basket hook bar separate, because it gets bent and must be replaceable.
- **Identical beats mirrored, and mirrored beats unique** (inference). → Cart: symmetric hole patterns make left and right posts identical. Mirrored parts double the drawings and get swapped on the floor.
- **Symmetry** (inference). → Cart: one caster-plate design for all four corners, drilled for both the swivel and the rigid patterns.
- **One tube, fastener and radius** (inference). → Cart: 25×25×1.5 tube, M8 bolts (13 mm A/F) and one handle radius. The only exception is the 5/16-18 pin thread, which is an industry interface.

### B3. Structure: close or triangulate; material where stress is
- **Neutral axis.** Welds near the neutral axis distort less, and welds should be balanced about it ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)). → Cart: alternate left and right; stitch the tray symmetrically.
- **Closed sections** (inference; standard mechanics). Closed tube is far stiffer in torsion than open sections. → Cart: rails that take hook or basket loads should be square tube. Flat bar on edge suits only loads in its own plane.
- **Shear panels** (inference). → Cart: the folded tray (floor plus 50 mm rims) and the gel pan, stitched to the frame, resist racking. That is why no diagonals are needed [project data].
- **Material at the extremes** (inference). → Cart: a 50 mm rim on 2.0 mm sheet adds far more stiffness than moving to 3.0 mm sheet.
- **Write down the load cases** (inference):
  - hitting a cable crossing at walking speed;
  - one caster dropping 150 mm off a lift gate;
  - two people lifting by the top frame;
  - a grip standing on the rim;
  - a side shove into a door frame.

### B4. Bend, don't weld; stiffen sheet
- **Form instead of weld.** TWI's first rule is to eliminate welding by forming ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)). → Cart: make the tray from one folded blank with rims on three sides and corner reliefs, closed with short stitches.
- **Flanges.** Flange ≥ 4t ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)). → Cart: any free sheet edge longer than about 300 mm gets a flange or a hem (inference).
- **Beads and swages** (inference). They stiffen big flat panels and stop oil-canning, but need tooling the shop may lack. → Cart: if the tooling isn't there, add a fold instead.
- **Hems** (inference). Hems make an edge safe and stiffer. A closed hem can trap pretreatment fluid, as with Keystone's warning above. → Cart: use an open or teardrop hem on coated parts such as the pan lip.
- **U-channel proportions.** The base should be ≥ 2× the flange length ([SendCutSend](https://sendcutsend.com/guidelines/bending)). → Cart: small U-brackets such as caster saddles need a wide base.

### B5. Sheet-metal DFM numbers: mild steel, air bent

**Table 1: Dies, radius, K-factor**

| Item | Rule and source | 1.5 mm | 2.0 mm |
|---|---|---|---|
| V-die opening | 6–8t for mild steel ([Durma](https://www.durmapress.com/how-to-select-the-correct-press-brake-v-die-opening/); [Wila](https://wilatooling.com/knowledge-innovation/knowledge-articles/v-opening)) | 9–12 mm | 12–16 mm |
| Natural inside radius | ≈ V/6 ([Durma](https://www.durmapress.com/how-to-select-the-correct-press-brake-v-die-opening/)); ≈ t at 90° ([Wila](https://wilatooling.com/knowledge-innovation/knowledge-articles/v-opening)); ≥ t, and air bending gives 1–2t ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)) | ≈ 1.5–2.0 mm | ≈ 2.0–2.7 mm |
| Radius to specify | IR = t, confirmed against the shop's dies (inference) | 1.5 mm | 2.0 mm |
| K-factor | K = 0.07558·(IR/t) + 0.27324, capped at 0.50 at IR ≥ 4t ([Fabricator K-factor](https://thefabricator.com/thefabricator/article/bending/calculating-k-factors-for-the-press-brake)) | 0.35 (IR 1.5); 0.37 (IR 2.0) | 0.35 (IR 2.0); 0.38 (IR 2.7) |
| 90° bend allowance (π/2)(IR + K·t) | computed (inference) | 3.18 mm (IR 1.5) | 4.24 mm (IR 2.0) |
| 90° bend deduction 2(IR + t) − BA | computed (inference) | 2.8–3.0 mm | 3.8–4.0 mm |
| True value | "Reverse engineering the k-factor is the only way" ([Fabricator](https://thefabricator.com/thefabricator/article/bending/calculating-k-factors-for-the-press-brake)): get the shop's test bend | — | — |

**Table 2: Minimum flange**

| Rule and source | 1.5 mm | 2.0 mm |
|---|---|---|
| ≥ 4t ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)) | 6.0 mm | 8.0 mm |
| 2.75t + R, CRS 0.060–0.090 in ([Protolabs toolkit](https://protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit)) | 5.6 mm | 7.5 mm |
| "A bit more than half the V-opening" ([Wila](https://wilatooling.com/knowledge-innovation/knowledge-articles/v-opening)) | > 6 mm (V12) | > 8 mm (V16) |
| **Design minimum**, works with any shop's dies (inference) | **10 mm** | **12 mm** |
| **Preferred** for stiffness and a safe edge (inference) | **≥ 15 mm** | **≥ 20 mm** |

**Table 3: Holes and cut-outs near bends**

| Rule and source | 1.5 mm | 2.0 mm |
|---|---|---|
| Hole edge ≥ 2t from the start of the bend radius ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)) | 3.0 mm | 4.0 mm |
| 2–3t from the bend region ([Protolabs](https://www.protolabs.com/resources/blog/bend-relief/)) | 3.0–4.5 mm | 4.0–6.0 mm |
| 2.75t + R from bend ([Protolabs toolkit](https://protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit)) | 5.6 mm | 7.5 mm |
| ≥ ½ die width from the bend centreline ([SendCutSend](https://sendcutsend.com/guidelines/bending)) | 6 mm (V12) | 8 mm (V16) |
| Window edge to bend line: 0.55 in on a 12 mm die, 0.75 in on a 16 mm die ([SendCutSend](https://sendcutsend.com/guidelines/bending)) | 14 mm | 19 mm |
| **Design value**: hole edge to the inside face of the adjacent flange (inference) | **≥ 8 mm** | **≥ 11 mm** |

**Table 4: Reliefs, hole sizes, edges**

| Item | Rule and source | 1.5 mm | 2.0 mm |
|---|---|---|---|
| Relief width | ≥ 0.76 mm ([Protolabs](https://www.protolabs.com/resources/blog/bend-relief/)); use ≥ t (inference) | 1.5 mm | 2.0 mm |
| Relief depth | t + IR ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)), and ≥ 0.38 mm past the radius ([Protolabs](https://www.protolabs.com/resources/blog/bend-relief/)) | 4 mm | 5 mm |
| Relief shape | Round-ended, to resist tearing ([Protolabs](https://www.protolabs.com/resources/blog/bend-relief/)) | — | — |
| Smallest laser hole | ≥ 0.5t ([SendCutSend](https://sendcutsend.com/guidelines/bending)) | 0.75 mm | 1.0 mm |
| Smallest punched hole | ≥ t ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)) | 1.5 mm | 2.0 mm |
| Smallest hole in tube | ≥ wall ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)) | 1.5 mm | 2.0 mm |
| Practical minimum | Powder closes small holes, and hooks need room (inference) | 4 mm | 4 mm |
| Hole edge to sheet edge | ≥ 2t cosmetic; ≥ 1.5 × hole Ø for loaded bolts (inference) | 3 mm / 1.5d | 4 mm / 1.5d |

**Table 5: Tolerances to expect**

| Feature | Value and source |
|---|---|
| Bend angle | ±1° up to 24 in (610 mm), ±2° beyond ([SendCutSend](https://sendcutsend.com/guidelines/bending)). → Cart: the 1.3 m tray rims will be ±2°, so let the frame pull them true. |
| Bend to edge | ±0.38 mm, plus at least ±0.38 mm for each extra bend ([SendCutSend](https://sendcutsend.com/guidelines/bending)). → Cart: never chain a critical fit through three bends. |
| Tube hole to feature | No tighter than ±0.25 mm; dimension from the centreline ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)) |
| Tab-and-slot clearance | Per side: 0.08 mm on 0.060 in sheet, 0.13 mm general start, plus 0.05–0.08 mm for powder ([SendCutSend](https://sendcutsend.com/blog/mastering-tab-and-slot-design-for-efficient-metal-fabrication/)) |

### B6. Tube laser cutting and tab-and-slot
- **Locating features replace jigs.** Tabs and slots speed assembly and reduce jigs ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)), and act as fixtures and locators ([SendCutSend](https://sendcutsend.com/blog/mastering-tab-and-slot-design-for-efficient-metal-fabrication/)). → Cart: slotted posts take tabbed rails and dividers, so the frame assembles square on a flat table.
- **Notch and fold.** A frame can be cut from one tube with relief cuts and indexing features, then bent by hand ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)). → Cart: fold the top frame from one notched tube, leaving one closing weld instead of four (count is inference).
- **Normalised cuts.** Keeping the laser perpendicular to the surface reduces fit-up problems ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)). → Cart: ask for normalised cuts on coped joints.
- **Thin flat parts flex too much to self-locate** ([SendCutSend](https://sendcutsend.com/blog/mastering-tab-and-slot-design-for-efficient-metal-fabrication/)). → Cart: 2.0 mm tabs into tube are fine. Loose 1.5 mm plates need a fold or a clamp.
- **Poka-yoke** (inference). Offset or resize one tab so a part fits only one way. → Cart: divider strips can't be swapped or flipped.
- **Laser marking** (inference; confirm with the shop). → Cart: etch part numbers and weld-side marks on hidden faces.

### B7. Weld design
- **Don't over-weld.** An 8 mm leg instead of a 6 mm design leg adds 57% more weld metal ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)). Plain triangle geometry gives (8/6)² − 1 ≈ 78% (inference). → Cart: specify throats sized to the 1.5 mm wall, with nothing left "to suit".
- **Stitch where strength allows** ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)). → Cart: tray to frame with 25 mm stitches on 100–150 mm centres (inference).
- **Fewer passes, balanced sequence.** Angular distortion is roughly proportional to the number of passes; alternating sides corrects it ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)). → Cart: one pass per fillet on thin wall, welded in a symmetric sequence.
- **Leave access** (inference). A MIG torch needs line of sight and roughly a 45° approach. → Cart: keep internal corners open at least about 30 mm, and weld dividers from outside the 44 mm slots.
- **Keep clear of bends and threads** (inference). → Cart: weld toes at least 3t from bend tangents.
- **Control distortion** (inference). Tack symmetrically, use a fixture or flat table, let it cool, and check the diagonals. → Cart: the 1321 mm frame's diagonals should match within about 2 mm.
- **Symbols.** Call out seams with AWS A2.4 symbols ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)); ISO 2553 is the European equivalent (inference).

### B8. Tolerancing basics
- **Functional dimensioning** (inference). → Cart: tolerance the 44 mm slots, the 178 mm bays [project data], the hook height and the lip height. Let the outside length float.
- **One datum scheme** (inference). → Cart: A = floor (caster-plate faces), B = centreline, C = push-end plane, the same on every sheet.
- **No stack-ups.** Dimension from datums, and tube from its centreline ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)). → Cart: every divider is located from B, not from its neighbour.
- **Fixed and floating fasteners.** H is the clearance-hole size and F the fastener size. Floating: T = H − F per part. Fixed: T₁ + T₂ = H − F ([Eng-Tips](https://eng-tips.com/threads/fixed-and-floating-fastener-fit-formulas.110414); [Skill-Lync](https://resources.skill-lync.com/branches/mechanical-engineering/questions/design-cad/gdt-fastener-floating-fixed)). → Cart: M8 in Ø9 (ISO 273 medium, inference) allows Ø1.0 position, or Ø0.5 per part with a rivnut. A welded frame can't hold that, so use slots.
- **Fix one end, float the other** (inference). → Cart: round holes at the push end of the gel pan and slots at the far end. Do the same on any bar spanning two posts.
- **Realistic weldment tolerance** (inference). About ±1 mm over 1.3 m is good job-shop work. ISO 13920 has general classes, but their values were not verified.

### B9. Fastener strategy

| Option | Strengths | Weaknesses | Use |
|---|---|---|---|
| Tapped 1.5 mm wall | — | M8 × 1.25 engages about 1.2 threads (inference) | Never |
| Weld nut or boss | Strong, cheap part | Heat, distortion and surface damage; strength depends on the operator ([PEM](https://www.pemnet.com/eu/technical/rivet-nut-vs-weld-nut)); threads need masking or chasing (inference) | Caster plates (or thick tapped plate), bumper bosses [project data] |
| Rivnut | Fits from one side into closed tube; goes in after finishing with no masking; PEM claims up to 55% lower installed cost ([PEM](https://www.pemnet.com/eu/technical/rivet-nut-vs-weld-nut)) | Spins in round holes (use hex or knurled bodies); limited pull-out in thin wall (inference) | Accessory mounts, nameplates |
| Self-clinching (PEM) | Flush and strong in sheet | Needs press access; sheet must be softer than the fastener ([Protolabs toolkit](https://protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit)) | Tray and pan fixings, threads masked |
| Through-bolt + nyloc | Simplest, field-replaceable | Needs access from both sides | Casters, handles, bumpers, rub strips |

- **One wrench** (inference). M8 hex-flange bolts with nylocs and a 13 mm wrench. The 5/16-18 pin thread is the accepted exception [project data].
- **Captive parts.** Gravity alone is never trusted: use lanyard T-pins, locking bars, knobs and straps [project data]. → Cart: lanyard every loose pin and put a spring plunger on every gate.
- **Thread locking** (inference). Nylocs on vibrating joints such as casters; medium threadlocker on set screws.

### B10. Design for service and abuse
- **Standard spares.** Crews expect every tyre and caster to be sold as a spare [project data]. → Cart: standard caster plates and tyres, replaceable bumpers and grips.
- **Abuse cases** (inference):
  - Stood on: rims and pan edges take 100 kg on 50 mm.
  - Dropped: caster stems survive a lift-gate drop.
  - Rammed into doors: corner bumpers, 16–30 mm steel-insert rubber at 75–80 Shore A, bolted to welded bosses [project data].
  - Dragged over cable: 8–10 in wheels.
  - Tipped: low centre of gravity, brakes at the push end.
- **Push and pull limits** ([Safe at Work CA](https://www.safeatworkca.com/safety-articles/carts-push-pull-guidelines/)):
  - handle about 35 in (89 cm), near elbow height;
  - start force ≤ 50 lbf (≈ 220 N);
  - rolling force < 40 lbf (≈ 180 N), or ≤ 25 lbf (≈ 110 N) if held for a minute or over 10 ft;
  - stopping within 3 ft ≤ 80 lbf (≈ 360 N);
  - cart under 50 in tall so the pusher can see over it;
  - no hand-cart loads over 500 lb.

  → Cart: an 800 lb cart about 63 in (159 cm) tall [project data] breaks two of these limits. Compensate with big casters, swivels and brakes at the push end, and side sightlines or a side grip (inference).

### B11. Mock-ups and prototyping
- **Cardboard.** Cardboard mock-ups are fast, cheap and full size, and they invite people to try and change them ([This is Service Design Doing](https://thisisservicedesigndoing.com/methods/cardboard-prototyping); [Core77](https://www.core77.com/posts/77607/An-Example-of-the-Industrial-Design-Process-in-the-Consumer-Product-Space)). → Cart: build one bay and the mouth, slide real flags in, and check finger room at the handles.
- **Floor tape** (inference). → Cart: tape the footprint 1:1 on the van floor and at the stage door.
- **Foam core** (inference). → Cart: check the pan-lip height, crate fit and reach with a 1.6 m and a 1.9 m person.
- **Real users** (inference). → Cart: hand a grip the mock-up with no instructions. Wherever they hesitate, a signifier is missing.
- **First-article inspection** (inference; AS9102 not opened). → Cart: check the datum scheme and diagonals, fit every accessory, and run roll, brake and rated-load tests.

### B12. Decision and review tools
- **Requirements list.** Pahl & Beitz sort requirements into demands and wishes, quantified where possible (*Engineering Design: A Systematic Approach*, Springer; not opened). → Cart: "D: holds 28 4x4 flags; D: clears an 80 in door; W: weighs no more than the G-01 MINI".
- **Function structure** (Pahl & Beitz). Break the job into sub-functions linked by flows of material, energy and signal. → Cart: store flags, store boards, carry crates, roll, brake, take accessories, survive transport.
- **Morphological chart** (inference; no source opened). Sub-functions × options, then combine. → Cart: dividers (bars, rope, plates) × gel storage (shelf, slot, hanging) × handle (loop, pull bar, side grip).
- **Pugh matrix.** Score each concept against a datum concept, criterion by criterion, as +, − or S, then refine and hybridise ([Illinois ME170](https://courses.grainger.illinois.edu/me170/fa2019/Concept%20Selection.pdf); [innovation.world](https://innovation.world/methodologies/pugh-matrix)). → Cart: the G-01 MINI is the datum column.
- **Weighted scoring** (inference). Weights sum to 100, scores run 1–5. Use it after Pugh, once concepts are close.
- **Light FMEA.** Rate severity, occurrence and detection 1–10; RPN = S × O × D ([Wikipedia](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis), not opened). → Cart: one line per part (stem shears, hook tab bends, lip cuts a hand), then act on the top five.
- **Five whys** ([Wikipedia](https://en.wikipedia.org/wiki/Five_whys), not opened). → Cart: e.g. out-of-square rails → weld sequence → no fixture.
- **Checklist plus cold check.** Run the §4 checklist, then have someone who didn't design it review it cold [project data].
- **DFMA pass** ([DFMA](https://www.dfma.com/resources/part-consolidation)). Run the three questions over the BOM before release.

### B13. Fabricators' rules of thumb, compiled
1. V-die = 6–8t ([Wila](https://wilatooling.com/knowledge-innovation/knowledge-articles/v-opening); [Durma](https://www.durmapress.com/how-to-select-the-correct-press-brake-v-die-opening/)).
2. An air-bent inside radius is about V/6, roughly t at 90° (same sources).
3. Flange ≥ 4t; hole edge ≥ 2t from the start of the bend radius; relief t + R deep ([Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)).
4. Features ≥ 2.75t + R from bends ([Protolabs](https://protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit)); use round-ended reliefs ([Protolabs](https://www.protolabs.com/resources/blog/bend-relief/)).
5. Smallest holes: laser ≥ 0.5t, punched ≥ t, tube ≥ wall ([SendCutSend](https://sendcutsend.com/guidelines/bending); [Fabricator](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths); [Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)).
6. K is 0.27–0.50, about 0.35 at R = t ([Fabricator](https://thefabricator.com/thefabricator/article/bending/calculating-k-factors-for-the-press-brake)).
7. U-channel base ≥ 2× the flange ([SendCutSend](https://sendcutsend.com/guidelines/bending)).
8. An 8 mm leg instead of 6 mm adds 57% more weld metal, and angular distortion grows with the number of passes ([TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)).
9. Tube tolerances no tighter than ±0.25 mm ([Xometry](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)).
10. Tab-and-slot clearance 0.08–0.13 mm per side plus 0.05–0.08 mm for powder ([SendCutSend](https://sendcutsend.com/blog/mastering-tab-and-slot-design-for-efficient-metal-fabrication/)).
11. Fit inserts after finishing ([PEM](https://www.pemnet.com/eu/technical/rivet-nut-vs-weld-nut)). Drain closed sections before coating ([Keystone](https://www.keystonekoating.com/blog/drain-hole-for-powder-coating/)).
12. Prime under texture, never under wrinkle ([Tiger](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)).
13. Handles about 89 cm high; start push force ≤ 220 N ([Safe at Work CA](https://www.safeatworkca.com/safety-articles/carts-push-pull-guidelines/)).

---

## 4. Design-review checklist (26 items)

**Payload and fit**

1. ☐ Payload envelope is modelled from real gear dimensions, with a written clearance budget for each fit.
2. ☐ Cart passes the 80 in door, van floor and lift-gate overlays [project data].
3. ☐ Datum scheme (A floor, B centreline, C push end) is on every sheet, with no chained critical dimensions.

**Structure and parts**

4. ☐ Every part passes the three DFMA questions; part count and unique-size count are recorded.
5. ☐ No more than 2 tube sections, 2 sheet gauges and 1 bolt size and wrench, or each exception is justified.
6. ☐ Load path traces from caster to top frame, and racking is resisted by the tray and pan or by explicit bracing.
7. ☐ Abuse cases are checked: rim stand, caster drop, door ram, cable crossing, tip.

**Fabrication**

8. ☐ Sheet parts meet Tables 1–4, and K or the bend deduction is confirmed with the shop.
9. ☐ Tube holes are at least the wall thickness and dimensioned from centrelines; seam orientation is called out.
10. ☐ Tab-and-slot clearances include the powder allowance, and parts fit only one way.
11. ☐ Weld sizes are specified, with no over-welding, stitches where possible and torch access checked.
12. ☐ Welds are at least 3t from bends and clear of threads; the sequence or fixture is noted.
13. ☐ Every closed section is vented or drained, and hanging points are defined.
14. ☐ No thin wall is tapped; rivnuts go in post-coat, and weld-nut and PEM threads are masked or chased.
15. ☐ Each bolted interface between weldments fixes one end and floats the other, with slots.

**Use and service**

16. ☐ Wear parts are bolted and standard, and a spares list exists.
17. ☐ Loose parts are captive (lanyards, spring pins), and nothing relies on gravity alone.
18. ☐ Laser edges are deburred, contact edges hemmed or broken, sheet corners radiused, and nothing is sharp at shin height.
19. ☐ Every visible tube end is capped or closed.
20. ☐ Start force is estimated at or below 220 N for the chosen casters, with brakes and swivels at the push end.

**Language and finish**

21. ☐ Push end, mouth, hooks and brake read without labels; handle Ø and height suit gloved hands.
22. ☐ The squint, silhouette, 3-view and one-hand audits pass, and the flush-or-offset rule holds everywhere.
23. ☐ Hierarchy is visible (primary at least 2× secondary), and members sit on meaningful datums.
24. ☐ Finish spec covers pretreatment, primer, texture type, colour, film build and the masking list.
25. ☐ Glow-tape lands are provided at corners and handles, and no reflective surface faces camera.
26. ☐ Badge and capacity plate show the tested value on a datum; the 1:1 mock-up, first-article plan and signed cold check are done.

---

## 5. Still unknown

- **Benchmark products.** I found no designers' write-ups for Magliner, Pelican, Snap-on, Cambro, hospital carts, aerospace ground-support equipment, Inovativ or Peak Design within budget, so the A11 rows are inference. Next step: search the design press (Core77, IDSA) and patents.
- **Hems.** No sourced numbers yet for minimum hem length, inside diameter or teardrop size on 1.5 and 2.0 mm; the Protolabs pages opened didn't give them.
- **The shop's own numbers.** The die list, real inside radius, K or bend-deduction table and minimum flange per die are unknown. The B5 design values stay deliberately conservative until the shop confirms them.
- **Powder coat.** No figures found for hammertone versus fine-texture film build, chip resistance, or powder-specific vent-hole sizes. The galvanizing venting tables are for zinc baths, not powder.
- **Rivnut strength.** Pull-out and torque-out figures in 25×25×1.5 tube are unknown; check manufacturer tables.
- **ISO values.** ISO 13920 tolerance classes and ISO 273 clearance holes were not verified.
- **Visual heuristics.** The simple ratios, the 2× hierarchy step, the 3 mm setback and the 0.5 mm edge breaks have no empirical source. Treat them as designer heuristics.
- **Push forces.** The push-force guidance is occupational guidance for hand carts. An 800 lb, 63 in film cart sits outside it, and I found no film-industry guidance.
- **Camera-facing marking.** Nothing found on what productions accept on camera-facing faces.
- **Unopened methods.** Pahl & Beitz, FMEA and five whys come from standard knowledge; their pages were not opened.

---

## 6. Sources

**Opened and read**
- [Vitsoe — Good design](https://www.vitsoe.com/gb/about/good-design)
- [Vitsoe — 606 Universal Shelving System](https://vitsoe.com/606)
- [Wikipedia — Systainer](https://en.wikipedia.org/wiki/Systainer)
- [DVinfo — Black vs chrome C-stands](https://www.dvinfo.net/forum/photon-management/484990-black-vs-chrome-c-stands.html)
- [Tiger Coatings — Textured powder coatings](https://www.tiger-coatings.com/us-en/tiger-group/tiger-blog/textured-powder-coatings)
- [Keystone Koating — Drain holes for powder coating](https://www.keystonekoating.com/blog/drain-hole-for-powder-coating/)
- [SendCutSend — Bending guidelines](https://sendcutsend.com/guidelines/bending)
- [SendCutSend — Tab and slot design](https://sendcutsend.com/blog/mastering-tab-and-slot-design-for-efficient-metal-fabrication/)
- [Protolabs — Bend relief](https://www.protolabs.com/resources/blog/bend-relief/)
- [Protolabs — Sheet metal fabrication toolkit](https://protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit)
- [The Fabricator — Bend relief, small holes, hole distortion, minimum flange widths](https://www.thefabricator.com/article/bending/design-tips-for-sheet-metal-bend-relief-small-holes-hole-distortion-near-bends-and-minimum-flange-widths)
- [The Fabricator — Calculating k-factors for the press brake](https://thefabricator.com/thefabricator/article/bending/calculating-k-factors-for-the-press-brake)
- [Durma — Press brake V-die opening (rule of 8)](https://www.durmapress.com/how-to-select-the-correct-press-brake-v-die-opening/)
- [Wila — V-opening](https://wilatooling.com/knowledge-innovation/knowledge-articles/v-opening)
- [Xometry — Laser tube cutting design tips](https://www.xometry.com/resources/tube/laser-tube-cutting-design-tips/)
- [TWI — Distortion: prevention by design](https://www.twi-global.com/technical-knowledge/job-knowledge/distortion-prevention-by-design-034)
- [PEM — Rivet nut vs weld nut](https://www.pemnet.com/eu/technical/rivet-nut-vs-weld-nut)
- [Safe at Work CA — Carts push/pull guidelines](https://www.safeatworkca.com/safety-articles/carts-push-pull-guidelines/)

**Found in search, cited for well-known content, not opened**
- [Wikipedia — Form follows function](https://en.wikipedia.org/wiki/Form_follows_function); [GIA — Sullivan excerpt](https://giarts.org/node/1678)
- [Norman — Signifiers, not affordances (2008)](https://www.alice.id.tue.nl/references/norman-2008.pdf); [IxDF — Signifiers](https://ixdf.org/literature/topics/signifiers); [uxdesign.cc — Affordances](https://uxdesign.cc/you-have-been-using-affordances-wrong-ac8ae92b9942)
- [Wikipedia — The Semantic Turn](https://en.wikipedia.org/wiki/The_Semantic_Turn); [Krippendorff 1989](https://pervasivedesign.cmi.hro.nl/literatuur/meaning_Krippendorf_On%20the%20Essential%20Contexts%20of%20Artifacts%20or%20on%20the%20Proposition%20That%20%22Design%20Is%20Making%20Sense%20%28OfThings%29%22.pdf); [Krippendorff — Design](https://www.asc.upenn.edu/sites/default/files/2021-03/Design.pdf)
- [NN/g — Visual weight](https://www.nngroup.com/videos/visual-weight/); [Polypane — Squint test](https://polypane.app/blog/debug-your-visual-hierarchy-with-the-squint-test/); [uxdesign.cc — Squint test](https://bootcamp.uxdesign.cc/have-you-heard-of-the-squint-test-95f26f6e3b9)
- [Wikipedia — ISO 3864](https://en.wikipedia.org/wiki/ISO_3864); [Pacrad/Filmtools — Pro-Glow tape](https://www.pacrad.com/pro-tapes-pro-glow-gaff-glow-in-the-dark-tape-1-inch-x-10-yards.html)
- [Toolstop — SYS 3 TL](https://www.toolstop.co.uk/festool-497565-systainer-t-loc-sys-3-tl-396-x-296-x-210mm/); [Peak Design — Story](https://ca.peakdesign.com/story); [DENIX — MIL-STD-1472F](https://denix.osd.mil/soh/references/military-standards/mil-std-1472f-human-engineering)
- [DFMA — Part consolidation](https://www.dfma.com/resources/part-consolidation); [PALNI — DFMA best practices](https://pressbooks.palni.org/designmanufactureassembly/chapter/chapter-5/)
- [Illinois ME170 — Concept selection](https://courses.grainger.illinois.edu/me170/fa2019/Concept%20Selection.pdf); [innovation.world — Pugh matrix](https://innovation.world/methodologies/pugh-matrix)
- [Eng-Tips — Fixed/floating fastener formulas](https://eng-tips.com/threads/fixed-and-floating-fastener-fit-formulas.110414); [Skill-Lync — Floating/fixed fasteners](https://resources.skill-lync.com/branches/mechanical-engineering/questions/design-cad/gdt-fastener-floating-fixed)
- [This is Service Design Doing — Cardboard prototyping](https://thisisservicedesigndoing.com/methods/cardboard-prototyping); [Core77 — ID process example](https://www.core77.com/posts/77607/An-Example-of-the-Industrial-Design-Process-in-the-Consumer-Product-Space)

**From standard knowledge (not found or opened this session)**
- [Wikipedia — FMEA](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis); [Wikipedia — Five whys](https://en.wikipedia.org/wiki/Five_whys)
- Pahl, Beitz, Feldhusen, Grote — *Engineering Design: A Systematic Approach*, Springer (book; URL not checked)
