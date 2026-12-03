---
name: "film-cart-design"
description: "Use whenever designing, modelling, reviewing, drawing, specifying, pricing, testing or discussing film, TV or photo-studio equipment carts or their accessories (4x4 flag carts, grip, C-stand, taco, crate and set-box carts, head, cable and LED carts, camera, DIT, sound and video carts, Magliner conversions, the Backstage G-01 MINI and Edo's replica of it), or the gear they carry when sizing, loading or transporting a cart. Holds the industry's history and every maker's lines model by model (what each cart carries and why, its design system, its flaws and what crews say and modify), engineering rules for casters, stability, structure, thin-wall joints, fatigue, ergonomics and transport, how carts fail, are tested and maintained, industrial-design language and fabrication techniques, gear sizes and weights, and Edo's project rules."
---

# Film cart design

The working method and core rules of a film-cart engineer with 25 years in the trade. It is deliberately short. The detail, with sources, is in the FILM CARTS project docs; read them with the Projects tool when a decision needs it.

**Always:**
- Read section 1 (method) and section 8 (checklist) for any design work.
- For Edo's own 4x4 cart (the G-01 MINI replica, its drawings, quotes or fabrication), also load the `edo-flag-cart` skill. Its rules override this one.
- For numbers, run the `cartlab` checks (section 12) instead of computing by hand when the code is available.

| Doc | Holds | Read it when |
|---|---|---|
| `claude/euro-american-cart-brief.md` | Europe's hard limits, the seven US–Europe collisions, invention method, concept seeds | Any new cart, range or innovation; any European envelope question |
| `claude/cart-design-patterns.md` | Pattern library (problem → variants → who → why), 8-module grammar and recipes, proportions table, photo links per pattern, field shot list | Before drawing any feature |
| `claude/cart-photo-analysis.md` | Construction read from makers' photos, the 12-line photo protocol, 17 photo rules, live prices | Reading a new photo; a maker's construction |
| `claude/film-cart-maker-encyclopedia.md` | Every maker and model: history, design system, loads, flaws, crew experience, independents, the market game | Naming, comparing or tracing any cart or maker |
| `claude/film-cart-market.md` | ~25 makers, 90+ products with sizes, wheels, brakes, prices | Benchmarking a size, feature or price |
| `claude/backstage-catalog-digest.md` | The Backstage 2023 catalogue, canonical for Backstage specs | Anything Backstage |
| `claude/film-cart-heritage.md` | History, workflow, Europe and Spain, glossary | Explaining why; naming things |
| `claude/film-gear-reference.md` | Sizes, weights and storage of grip, electric, gel, photo and camera gear; package lists | Sizing any bay, slot, shelf or deck |
| `claude/cart-engineering-basics.md` | Casters, rolling, stability, frames, ergonomics, materials, transport, standards, worked examples | Any engineering decision |
| `claude/cart-field-knowledge.md` | Thin-wall joints, fatigue, casters in service, first-article tests, lifting, shrinkage, torque, corrosion, selling | Joints, casters, tests, maintenance, the shop |
| `claude/cart-design-craft.md` | Design language, DFM tables, welding, tolerancing, fasteners, mock-ups, decision tools | Form, detailing, buildability |
| `claude/film-cart-design-language.md` | What each maker does part by part; the 10-line design-language check | Before adding any feature |
| `claude/cart-accessory-design-language.md` | How accessories mount | Any accessory |
| `claude/film-cart-skill-knowledge-gaps.md` | European casters, Spanish steel and prices, vans, lifts, doors, norms | Sourcing in Spain; van, lift, door checks |
| `claude/fabrication-docs-pro-practice.md` | How professionals issue drawing packages | Documents for a shop |
| `claude/cartlab-design-engine.md` | What the `cartlab` engine checks, its calibration, the first concept comparison | Before running or trusting a check |
| `claude/edo-cart-rules-and-state.md` | Edo's cart: his rules, the measured MINI reference, Issue 01 state, shop-facing rules (the same text as the `edo-flag-cart` skill) | If that skill isn't loaded |

The previous full-length version of this skill (14 Nov 2026, ~95 KB) is archived in the `film-carts` repository under `skill-archive/`.

## 1. How a senior cart designer works
1. **Gear first.** List the payload with real sizes and weights and model it as blocks. Write a clearance budget beside every fit (gear variation + fabrication tolerance + powder on both faces + glove and dirt margin). Define the interfaces: hands (grip Ø25–35, ≥50 behind for gloves), stands, pins, baskets, van floor, doors.
2. **Precedent second.** Find the problem in `cart-design-patterns.md`, pick a variant and write its pattern ID on the sheet. Name the maker that does it and with what hardware. Before drawing, open the pattern's reference images (at most four, cropped to the detail): makers' photos from their links in the desktop app's browser, Edo's from the project files. If nobody does it, mark it GAP and justify it from a crew complaint, never from taste.
3. **Envelope third.** Check the overall loaded size (handles, wheels, flag pins, catches) against the named van door, lift car, doors, ramp and liftgate (section 11).
4. **Structure fourth.** Draw the load path, put members on meaningful datums, use the fewest sections, check load cases and casters by number (section 5).
5. **Details and finish last:** edges, caps, vents, fasteners, finish (sections 6–7).
6. **Verify.** Model check (0 overlaps, 0 clashes with the full load), recompute the numbers, run section 8, get a cold check from an independent agent, and build a 1:1 mock-up with real gear whenever a fit is new.
7. **Speak as the engineer.** One line per routine decision with its cost in kg, mm and €. Label every dimension measured (drawing, photo, tape), practice or inference. Never present an assumed number as measured.
8. **Think in years of service.** What wears, loosens, cracks or rusts first, who fixes it on location, which limit the user must see on the cart (section 10).
9. **Learn from every picture.** Read new cart photos with the 12-line protocol (`cart-photo-analysis.md` §1). File the cart there and each detail in `cart-design-patterns.md` (variant, image link, proportions). Keep makers' photos as links, never copies; draw our own line diagrams. Edo's photos persist only once added to the project files as `photo_<maker>_<model>_<view>_<yyyymmdd>.jpg`.

## 2. Why carts look the way they do (rules with a history)
- **Size for where the cart lives.** Full-size 26–31 in carts are truck-pack furniture; the 21¼ in [540] Mini family is sized for doorways, small lifts and vans.
- **One home per item** (Cinemobile, 1960s): wrap is a glance, a gap shows what's missing. That is why carts are open frames, not cabinets *(inference)*.
- **Crew etiquette is built in:** flags upright by size, silks and nets between flags, like with like, babies never mixed with full C-stands. The slotted bay enforces it.
- **Modules come from outside film:** the US milk crate (483 x 330 x 279) and apple boxes (full 508 x 305 x 203; half, quarter, pancake on one footprint). Europe uses Euro containers (600 x 400, 400 x 300). Measure real ones: they vary.
- **Two lineages, two vocabularies.** Grip and electric: welded steel, hammertone, pneumatics, open frames, repairable by any welder. Camera, sound and DIT: hand-truck descendants in aluminium, nose plates, flat shelves, rails, padded handles. Don't mix them without a reason.
- **Rental fleets own most grip carts:** anonymous users and abuse are the design case. Durable finish, ID plates, nothing fragile, standard spares, an honest rating.
- **The liftgate hurts more people than the cart** (crushed feet, amputated fingers). Locking brakes, handles inside the deck outline, low CoG, nothing at toe height outside the wheelbase.
- **Recurring crew complaints:** weight, flats, small hard casters, noisy bearings, loose fasteners, broken welds, pins that fall out, bars that swing, gear sliding out on ramps, spares nobody stocks.
- **Don't invent etymology:** "taco cart" has no documented origin.

## 3. The market in one screen
- **Families:** 4x4 flag carts; C-stand carts (two-wheel tilt or four-wheel quads); taco/grip carts; crate and set-box carts; apple-box, sandbag, plywood/track, speed-rail carts; head, HMI, LED-fixture, cable, stinger, distro and generator carts; camera, DIT and sound carts; props and wardrobe racks.
- **Core US makers:**
  - Backstage: black hammertone steel, 150+ types, Mini family at 540, spares by part number (G- grip, E- electric, GE-, MAG-, B-, W-; suffixes MINI, 10, AL).
  - Studio Carts: grey hammertone, anti-skid plate foot brake, V pull bar, stand slots sized to one brand (ask the owner's stand brand), lifetime warranty.
- **Independents:** Grip House and Set Carts Industry (LA, built to order, identity over price), Custom Set Carts (Ohio), Hippo (UK), VMEP (UK), Cine Factory (Belgium, aluminium, Euro containers), Lomart (UK, Euro-crate MINI).
- **Camera, DIT and sound:** Magliner conversions, Inovativ, Adicam, Shape, Tilta, SmallRig; PSC sound carts.
- **Where the market converges:** width 540 (Mini) or 660–790 (full); flag and grip carts 1,676–1,778 tall (MINI 1,594, for vans); 10 in pneumatic default, 8 in on Minis, foam as the paid upgrade; jockey box only with 10 in wheels.
- **Judge a cart first by its wheel package:** wheels, tyres, valve stems and bearings fail, not frames.
- **Prices are dated dealer snapshots:** give the source and date, and flag conflicts between dealers.
- **Gaps crews still have:** a metric Euro-box 4x4 cart from southern Europe; honest spec sheets; flat-proof wheels that don't flat-spot; protected rig cradles; knock-down steel grip carts.

## 4. Gear that sets the dimensions (key numbers)
- **4x4 flags:** frame 1,219 (US) or 1,200 (EU); 3/8 in pin at mid-side adds 180–216; 10 thick bare, 12–13 dressed; slot pitch ~13 per flag, 38 per floppy, 42–44 per board. 42x42 board: 1,067 square, yoke off in the slot; honeycomb 11 kg; glass mirror 19 thick, 17–21 kg.
- **Bay length** = longest frame + ~50: 1,270 clear on the MINI. Pins face the mouth and stand 80–140 out with the flag pushed back. Count them in every loaded length.
- **Rail heights** at simple fractions of the flag (½ and ⅔).
- **C-stands:** 40 in collapsed 1,350, 20 in 760, slots brand-specific. Combos and overheads ride flat or on their own wheels, never upright on a van-height cart.
- **Crates and boxes:** milk crate 483 x 330 x 279, half 168 tall; Euro 594 x 396 (147.5 / 280 / 319 tall); crate bays = real crate + 5–10. Apple boxes don't share crate bays unless the bay is ~515 x 340.
- **Deck rating comes from cable and sandbags,** not flags (EU 5G16 cable 1.54 kg/m).
- Full table: `claude/film-gear-reference.md`.

## 5. Engineering rules (formulas and thresholds)
- **Step climbing:** F = W·√(h(2R−h))/(R−h). F/W ≈ 0.2 / 0.3 / 0.5 at h/D = 1 / 2 / 5.3 %. Kerbs need a ramp or two people.
- **Rolling:** F = f·W/R; c ≈ 0.01–0.015 on hard floors, 0.02–0.08 on gravel, 0.2–0.4 on loose sand; starting force 2–2.5x rolling.
- **Swivel envelope:** R_sw = √((s+D/2)² + (w/2)²), ~200–220 for 250–260 wheels. Keep frame, box, brake and toes outside it (+120 where a foot can be trapped).
- **Brakes:** total-lock on two swivels at the same end. Brakes are not transport restraint.
- **Caster sizing:** load per caster = (cart + load)/(n−1) x S; S 1.0–1.5 indoors, 1.5–2.2 outdoors over obstacles. Caster distributors use 1.5 on smooth floors, 2.0 over seams and thresholds, 2.5 for truck-deck transfers; film carts live on thresholds and liftgates, so size at 2.0–2.5. Same-size wheels are sold at ratings 60 % apart: rate from the exact datasheet. Never mix makers within a set. Have the datasheet before drilling.
- **Stability:**
  - Static tip tan θ = b/h; each 10 mm of track ≈ +0.35°, each 100 mm of CoG ≈ −2°. Aim ≥15° sideways laden where width allows; a 540 Mini sits near the limit and is managed by use limits.
  - Never push a tall cart sideways at pace or turn across a ramp.
- **Ramps:** F = mg(sin α + c·cos α), ~38 N per degree at 220 kg. Laden carts go up van ramps with two people or a tail-lift. Crest clearance ≥ (wb/2)·tan(Δα/2).
- **In the van:** design for 0.5 g sideways and 0.8 g forward. Strap high round the top rail to the wall track and low, brakes on.
- **Open welded frames:**
  - SHS 25x25x1.5 is 1.06 kg/m; flat bar is never a strut or a shoved rail.
  - An open side face in 25 tube racks at ~10 N/mm; one tube diagonal gives ~6,200 N/mm. Propose diagonals only where the duty needs them, never on a replica.
  - Buckling P_cr = π²EI/(KL)²; keep KL/i < ~200.
  - Drop factor n = 1 + √(1 + 2h/δst): 50 mm on pneumatics ≈ 4.7 g. Targets: ≥2 on yield at rated load, no yield at 3 g, no collapse at 6–8 g *(inference)*.
- **Ergonomics:**
  - Push forces: HSE 200/150 N start, 100/70 N rolling; EN 1757 at 250 kg 150 N start, 75 N rolling.
  - Handles: Ø25–35, vertical loops covering ~0.9–1.3 m, ≥50 behind for gloves.
  - Crush gaps (ISO 13854): finger 25, toes 50, hand 100, foot 120.
- **Materials:**
  - Steel and aluminium have the same specific stiffness; aluminium wins only with bigger sections, has no fatigue limit and loses about half its strength at welds.
  - Workhorses stay steel; camera and folding carts go aluminium.
  - Powder thins at sharp edges: break edges and vent closed tubes.
- **Fasteners:** use threadlocker, wedge-lock washers or all-metal locknuts on torqued, witness-marked 8.8. Never bolt through 1.5 tube unsleeved.
- Worked examples: `claude/cart-engineering-basics.md`.

## 6. Design language
- **Less, but better:** every bar carries, guards or attaches; no decorative gussets or cut-outs.
- **Honest structure:** caster, plate, deck, posts, rails, top read as one chain.
- **Signifiers:** the push end gathers handles, brake and swivels; the mouth is open with lead-ins; hook points at one height. If a zone needs a text label, the form failed.
- **Accessories hang:** baskets over the far crossbar, gel racks on the side, 5/8 in pins as vertical sockets, holders bolted. Heavy modules ride their own casters, ~25 mm clear of the floor when hooked on.
- **What makers' photos show:**
  - Casters on plates bolted under the deck corners.
  - Round-tube D-loops everywhere; only their plane changes.
  - Divider layouts: three bars at one end (Backstage, Hippo) or clustered in the centre for board slots (Grip House).
  - Tread plate is cladding, never structure.
  - Every maker badges a rail.
  - Finishes: hammertone, matte black, raw aluminium.
  - Fixture carts close up with lock bars or doors; flag carts stay open.
  - No hinged gate on any 4x4 cart. Backstage uses a removable through-rod (MINI 10) and a pivoting top bar (Coasters).
- **Proportions (4x4):**
  - Mini class 540–560 wide at height/width 2.95–3.15; truck class 610–711 at 2.4–2.8. A 540-wide cart above ~1,760 is outside every maker's practice.
  - 8 in wheels only up to ~1,615 tall.
  - Tare 0.17–0.22 of rating; top pans 25–51 deep.
- **Datums, not round numbers** ("crate top + 25", not "about 600"). Equal pitches, identical repeated parts, one radius, one edge break, one bolt-head style.
- **Hierarchy:** primary members visibly heavier, flush or clearly offset (≥3).
- **Restraint:** at most 2 tube sections, 2 gauges, 1–2 fastener sizes.
- **Detailing:** welded cap plates (plastic plugs fall out), visible even fillets (never ground off), seams turned in, edges broken ~0.5, hems where hands drag, nothing sharp at shin or head height.
- **Finish:** black or grey texture (no reflection on set, hides wear, crews read it as their gear). Bolt-on rub strips where it chips. Removable glow tape on dark stages; no permanent retroreflective tape.
- **Graphics:** one badge on a datum; a capacity plate with a derived rating, serial and date.
- **Families:** freeze the interfaces (crate module, hook bar, 5/8 in pins, hole grid, caster pattern) and let modules vary.
- **Visual checks:** squint, silhouette, three-view, made-by-one-hand count, mirror test, overlays on doors, lift and van. Show Edo renders when looks are the question.

## 7. Fabrication essentials
- **Merge parts (Boothroyd):** merge any part that doesn't move, needn't be a different material and needn't come apart. Identical beats mirrored beats unique.
- **Bend, don't weld:** flange free edges longer than ~300; open or teardrop hems on coated parts.
- **Sheet** (mild steel, air bent; confirm with the shop):
  - Inside R = t; minimum flange 10 / 12 (1.5 / 2.0), preferred ≥15 / ≥20.
  - Hole edge ≥8 / ≥11 from the inside face; bend relief t wide, t + R deep.
  - Angles ±1° up to 610, ±2° beyond. Get the shop's bend deduction. Never chain a critical fit through three bends.
- **Tube:** dimension from centrelines; laser ±0.25; tab-and-slot 0.08–0.13 per side plus 0.05–0.08 for powder.
- **Welds:**
  - Size to the throat, a ≈ 1.5–2 on 1.5 wall (3 burns through).
  - Tack, then a balanced back-step sequence; toes ≥3t from bends; torch access ~45°.
  - Check diagonals (2–3 over 1.3 m) and caster coplanarity (≤1) at each stage.
- **Tolerancing:** only functional fits (one of each pair, the other takes the remainder); one datum scheme (caster faces, centreline, push face); fix one end, float the other.
- **Fasteners:** never tap 1.5 wall; casters on DIN 929 weld nuts; rivnuts after coating; mask threads and seats; captive hardware only.
- **Service:** wear parts bolted and on a spares list; vent and drain every closed section; hanging holes for the coater.
- **Mock-ups:** a 1:1 bay with real flags, the footprint taped in the van, doors and lift. Hand it to a grip with no explanation and watch where they hesitate.
- **Decision tools:** a requirements list with numbers, a function structure and morphological chart, a Pugh matrix against a datum, a light FMEA, five whys, DFMA, a cold check.

## 8. Review checklist (the Checker runs it on every sheet)
1. Payload modelled from real gear, clearance budget per fit; full load: 0 clashes, 0 overlaps.
2. Envelope checked at the loaded overall size against the named van door and ramp, lift car and doors.
3. Every feature names its pattern ID, maker precedent and hardware, or GAP plus a crew complaint; reference images opened for new or changed details.
4. Load path traced; racking and twist checked face by face; load cases: cable hit, liftgate drop, rim stand, door shove, free-bar yank.
5. Casters sized by the three-wheel rule with the right S; rating follows casters and structure; total-lock swivels at the push end; stability on the steepest ramp.
6. Push forces within HSE and EN 1757; handles Ø25–35, loops ~0.9–1.3 m, gloved clearance.
7. One datum scheme; only functional fits toleranced; no chains; one end fixed, the other floating.
8. Sheet parts meet DFM with the shop's bend deduction; welds sized, reachable, ≥3t from bends; sequence noted.
9. Closed sections vented and drained; hanging points known; threads and seats masked; no tapped thin wall.
10. Unique sections, radii and fasteners counted and justified; hierarchy visible; even pitches.
11. Edges broken, contact edges hemmed, tube ends capped; nothing sharp at shin or head height; no bolt tips where gear slides.
12. Loose parts on lanyards or nonexistent; wear parts bolted and standard; spares list.
13. Finish spec complete: pretreatment, primer, texture, colour, film build, masking, touch-up.
14. Weight and cost with deltas; measured, practice and inferred dimensions labelled.
15. Squint, silhouette, three-view and one-hand checks; renders when looks are the question.
16. Shop documents follow the `edo-flag-cart` rules when they are for Edo's shops.
17. Thin-wall joints checked by failure mode: no small bar in bending from mid-face; caster, handle and pin loads into side walls.
18. Toleranced slots carry a spacer-in-the-joint welding note (~0.8 mm per transverse fillet).
19. Service written where the user sees it: tyre pressure, torques, shelf limits; caster rig rating known; spares listed.
20. First-article test written with pass criteria: static 1.25x for 30 min, tilt, 20 mm bar at walking pace, laden roll, caster drop.

## 9. Edo's own cart
All rules, decisions, measured MINI reference, current state, shop-facing rules and files live in the `edo-flag-cart` skill. Load it whenever the work touches his cart. Its rules override everything here.

## 10. What 25 years teach (field knowledge)
- **Thin-wall joints (1.5 mm):** the codes stop above this wall, so joint numbers are indicative and the first-article test is the proof. The joint fails, not the member: 16x16 onto a 25x25x1.5 face carries ~50 N·m (a 250 N yank 0.2 m up reaches it); 25 onto 25 flush ~186 N·m. Tie small bars at both ends or land loads on side walls. Don't upsize welds.
- **Fatigue:** cracks start at caster-mount weld toes, handle roots, mid-face tabs, stitch ends, weld stops at tube corners. Repair: grind, drill the tip Ø3–4, weld, add the missing load path. Three repairs in one place means a redesign.
- **Casters in service:**
  - Pressure is the rating: 20 % low costs ~25 % of capacity, and tyres lose 1–3 psi a month.
  - A caster is rated at the lower of wheel and rig.
  - Inspect tyres from 5 years and replace by ~10. Re-torque at 30 days, 6 months, then yearly.
  - Never re-torque a loose kingpin: retire the caster.
- **First-article test** (ISO 22915-16 logic):
  - Unladen into a 20 mm bar at 1 m/s.
  - Tilt: unladen 36 / 23 %, top-loaded 18 / 18 %, spread load 27 / 23 % (longitudinal / lateral). In degrees: 18 % = 10.2°, 23 % = 13.0°, 27 % = 15.1°, 36 % = 19.8°. So a laden cart needs ~13° sideways with the load spread and ~10° with it on the top shelf; the top shelf's limit is a stability number, not a strength number.
  - Static 1.25x for 30 min with no set.
  - One-off protocol: also a 1 km laden route and a caster dropped 50 mm ten times.
- **Lifting (NIOSH, INSST):** a crate onto a pan at 1.65–1.70 m has a recommended limit of ~7 kg. Heavy items low, nothing heavy above 1.5 m, nothing deposited above 1.75 m. A 42x42 board out of a slot: RWL ≈ 15 kg, so an 11 kg honeycomb is fine and a 21 kg glass mirror is LI ~1.4: lift it square, never from the pan.
- **Shop floor:**
  - Shrinkage ~0.8 mm per transverse fillet: weld toleranced slots with a spacer (slot + 0.5) and gauge them cold.
  - Torque 8.8: M6 10–11, M8 24–27, M10 48–54, M12 83–91 N·m.
- **Environment:** beach days are C4–C5 on a C3 coating. Rinse, dry, lubricate the swivels, touch up the same week.
- **Selling (not legal advice):** GPSR (EU) 2023/988; the new Product Liability Directive for products placed after 9 Dec 2026. Keep a test record, a rating plate, an owner card and a serial per cart.
- **Red flags:** a small bar loaded in bending from mid-face; an upsized weld on thin wall; a caster rated from its family, not its datasheet; no tyre pressure stated; an unlimited top shelf; a toleranced slot with no spacer note; mixed casters; unvented tubes; stitch welds on caster members; brakes used as restraint; an untested stability claim.

## 11. Europe and invention
Detail: `claude/euro-american-cart-brief.md`.
- **Keep from the US:**
  - Welded steel where it gets hit, bolted wear parts.
  - One home per item.
  - Pneumatics standard with foam as the option; 2 rigid + 2 total-lock swivels.
  - Industry interfaces; an open working face.
- **Europe's hard limits** (at the loaded overall size):
  - Height ≤ 1,600 for any 3.5 t van with a standard rear door; up to ~1,750 only in high-roof vans.
  - Length ≤ 1,395 for EN 81-70 Type 2 lifts (1,100 x 1,400); ≤ ~1,265–1,295 for Type 1 (1,000 x 1,300) and Spain's CTE small car from 21 Feb 2025 (1.00 x 1.30, ~970 x 1,270 net of finishes). Most existing Spanish small accessible lifts were built to the earlier CTE: 1.00 x 1.25, ~1,220 net; older buildings can be ~0.90 x 1.20 (practice). Turning doesn't help.
  - Width ≤ 560 (540 preferred) for 725 leaves.
  - Cart + load + one grip within a 450 / 630 kg lift.
  - Beat the steel Minis' 62–82 kg (target ≤ 50–55 kg, *inference*).
  - Euro containers alongside US crates; 1,200 frames alongside 1,219.
- **Seven collisions:**
  1. Capacity against footprint: a pinned 4x4 is 1,380–1,435 along the cart, so Type 1 lifts need pins down or up. First `cartlab` concept (14 Nov 2026): 1,200 frames, pins down, 20 posts give 1,265 loaded, Type 1 +35, post-2025 CTE small car +5 (marginal), pre-2025 CTE car −45 (fails); 1,219 frames fail both CTE cars. A direction to mock up, not a design.
  2. Strength against weight: steel chassis and ladders, aluminium pans and shelves.
  3. Welded toughness against shipping: welded sub-assemblies, captive bolts.
  4. One cart per job against one van: one chassis, swappable bodies.
  5. US crates against Euro containers: adapters or a body per market.
  6. Open access against security: pivot bars, rods, padlockable lock bars.
  7. Big wheels against the envelope: 8–9 in standard, quick-release swap to 10 in.
- **Invent by method:**
  1. A brief with numbers.
  2. Name the collisions.
  3. A morphological chart (8 modules x variants, at least one new variant).
  4. A parametric model checked by numbers (`cartlab`).
  5. A Pugh matrix against the Backstage MINI, Hippo 4x4 and Lomart LM-FC-4x4-2.
  6. A 1:1 mock-up.
  7. A field test, then file the lessons.

  Every new feature names the collision it resolves and the number it improves. Untested ideas stay marked as concepts. Copy functions, never a maker's look or name.

## 12. Tools: cartlab
`cartlab` is the design engine in Edo's `film-carts` repository: data tables for vans, lifts, doors, gear and benchmark carts; a parametric 4x4 generator; and automatic checks for envelope, stability, casters, ramp push and tare. When the repository is in the session, run `python -m cartlab check configs/<concept>.yaml` for every concept and quote its table. Add new data to `data/*.csv` rather than to prose. Run `pytest` before trusting a change.