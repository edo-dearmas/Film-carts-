---
name: film-cart-design
description: Use whenever designing, modelling, reviewing, drawing, specifying, pricing or discussing film, TV or photo-studio equipment carts or their accessories (4x4 flag carts, grip, C-stand, taco, crate and set-box carts, head, cable and LED carts, camera, DIT, sound and video carts, Magliner conversions, the Backstage G-01 MINI and Edo's replica of it), or the gear they carry when sizing, loading or transporting a cart. Holds the industry's heritage and makers, why carts are built the way they are, engineering rules for casters, stability, structure, ergonomics and transport, industrial-design language and fabrication techniques, gear sizes and weights, and Edo's project rules.
---

# Film cart design

This skill is the working knowledge of a senior film-cart designer: where these carts came from, what the market builds, the gear they carry, the engineering and design craft that make a good one, and the rules of Edo's own cart (section 9).

Read sections 1 and 9 every time. Read the rest as the task needs. The deep references, with sources, are FILM CARTS project docs; read them with the Projects tool when you need detail or a citation.

| Doc | Holds | Read it when |
|---|---|---|
| `claude/film-cart-heritage.md` | History, makers' origins, department workflow, Europe and Spain, glossary | Explaining why, naming things |
| `claude/film-cart-market.md` | ~25 makers, 90+ products with sizes, wheels, brakes, prices; crew praise and complaints | Benchmarking a feature, size or price |
| `claude/backstage-catalog-digest.md` | The whole Backstage 2023 catalogue | Anything Backstage |
| `claude/film-gear-reference.md` | Sizes, weights and storage of grip, electric, gel, photo and camera gear; rental package lists | Sizing any bay, slot, shelf or deck |
| `claude/cart-engineering-basics.md` | Casters, rolling, obstacles, stability, frames, ergonomics, materials, transport, noise, standards, with worked examples | Any engineering decision or check |
| `claude/cart-design-craft.md` | Industrial design language, DFM tables, welding, tolerancing, fasteners, mock-ups, decision tools | Form, detailing, finish, buildability |
| `claude/film-cart-design-language.md` | What each maker does part by part, the photo pass, the 10-line design-language check | Before adding any feature |
| `claude/cart-accessory-design-language.md` | How accessories mount: hang-over rails, 1/2 in bars, vertical baby pins | Any accessory |
| `claude/film-cart-construction-knowledge.md` | The G-01 MINI measured from Backstage's drawings, and construction practice | Edo's replica; any 4x4 cart. Its project rules are the 2 Nov version; section 9 supersedes them. |
| `claude/film-cart-skill-knowledge-gaps.md` | European casters, Spanish steel stock and prices, vans, lifts, doors, norms | Sourcing in Spain; van, lift and door checks. Its caster and label decisions were superseded; section 9 has the current set. |
| `claude/fabrication-docs-pro-practice.md` | How professionals issue drawing packages | Preparing documents for a shop |

## 1. How a senior cart designer works
1. **Gear first.** List the payload with real sizes and weights (section 4) and model it as blocks. Write a clearance budget beside every fit (gear variation + fabrication tolerance + powder on both faces + glove and dirt margin), and define the interfaces: hands (grip Ø25–35, ≥50 behind for gloves), stands, pins, baskets, van floor, doors.
2. **Precedent second.** Name the maker that does this, how, and with what hardware (sections 3 and 6). Look at the makers' photos first: the desktop app's browser opens full-size dealer images (Markertek, Filmtools, studiocarts.com). If nobody does it, mark it GAP and justify it from a crew complaint, never from taste.
3. **Envelope third.** Check doors, lift cars, van openings and sills, ramps and liftgates against the overall size: handles, wheels, anything on the push face.
4. **Structure fourth.**
   - Draw the load path.
   - Put members on meaningful datums.
   - Use the fewest section sizes.
   - Check the load cases and the casters by number (section 5).
5. **Details and finish last:** edges, caps, vents, fasteners, colour/material/finish (sections 6–7).
6. **Verify.**
   - Model check: 0 overlaps, and 0 clashes with the full load.
   - Recompute the numbers.
   - Run the section 8 checklist.
   - Get a cold check from an independent agent.
   - Build a 1:1 mock-up with real gear whenever a fit is new.
7. **Speak as the engineer.** State each routine decision in one line with its cost in kg, mm and €. Label every dimension measured (drawing, photo, tape), practice (standard fabrication) or inference. Never present an assumed number as measured.

## 2. Why film carts look the way they do
Sources: `claude/film-cart-heritage.md`. Each point is a design rule with a history.
- **Truck furniture first.** In the 1970s Backstage's Cary Griffith designed a grip truck and its grip, electric and 4x4 carts together. Size a cart for where it lives and what it passes: full-size 26–31 in carts are truck-pack furniture; the 21 1/4 in Mini family is sized for doorways, small lifts and vans. A typical US 3–5 ton grip-truck liftgate is rated 1,500 kg [3,300 lb], at 7 x 7 ft or 5 ft 10 in x 8 ft 3 in.
- **A rolling niche.** Fouad Said's Cinemobile (1964–69, Academy technical award 1969) replaced caravans of 8–10 trucks by giving every item its own compartment. One obvious home per item makes wrap a glance: a gap shows what's missing. That is why carts are open frames, not cabinets (inference).
- **Light gear made carts necessary.** Matthews was founded in 1968 and built the first folding-leg C-stand in 1974. The baby (5/8 in, 16 mm) and junior (1 1/8 in, 28.6 mm) pins became the universal sockets. Grip carts carry many light, awkward pieces, so separation and no rattle matter more than tonnage.
- **Crew etiquette is built in.**
  - Flags are stored upright by size, never stacked loose; silks and nets are sandwiched between flags.
  - Like items stay together.
  - Cable stays in separate piles by type.
  - Baby C-stands never mix with full ones.

  The slotted bay enforces all of this.
- **Modules come from outside film.** The US dairy milk crate (483 x 330 x 279 [19 x 13 x 11 in]) stacks without sliding, takes liners, can be seen into, and doubles as a step, so every set-box cart is sized around it. Apple boxes nest as fractions (full 20 x 12 x 8 in; half, quarter and pancake 4/2/1 in), so a bay for a full box takes all of them. Measure real crates: they vary.
- **Two lineages, two vocabularies.**
  - Grip and electric carts descend from welded-steel truck furniture: cheap tube, repairable by any welder, tolerant of liftgates, black hammertone, pneumatic casters, open frames.
  - Camera, sound and DIT carts descend from the hand truck: the Magline Gemini (c. 1971), Backstage's "modified Magliner", then 80/20 extrusion and purpose-built aluminium (Inovativ). Their vocabulary is aluminium, nose plates, convertible wheels, flat shelves, accessory rails, padded handles.
  - Don't mix the vocabularies without a reason.
- **Sound carts show the maturation path.** TV stand (1970), golf trolley, hand truck with welded cages (1976), Magliner, dedicated cart (ASC SC-4, 1984), modular 80/20, then knock-down carts that split for car transport (PSC EuroCart, 2014). Owner-built kit carts get customised; rental-fleet grip and electric carts get standardised.
- **Carts work in the staging area.** Staging sits close to set, with carts parked side by side, the entrance clear, and gear pulled from one face. That calls for a compact footprint, a clear working face, brakes that hold on a slope, and stability when parked full and brushed past.
- **Recurring crew complaints:**
  - weight: the Wheelit AV cart lost 9 kg just from aluminium shelves, and decks and shelves are the cheapest saving;
  - flats;
  - small hard casters and noisy bearings;
  - loose fasteners and broken welds;
  - pins that fall out and bars that swing;
  - gear sliding out on ramps;
  - spares nobody stocks.
- **Rental houses own most grip and electric carts**, so anonymous users and abuse are the design case. That means a durable finish, ID plates, nothing fragile, standard spares and a rating people can trust.
- **The liftgate hurts more people than the cart does.** The injuries are amputated fingers and toes and crushed feet (CSATF). One person calls each load, chock wheels where there are no cart stops, strap top-heavy loads, and never try to stop a runaway. The cart's answer:
  - locking brakes;
  - handles inside the deck outline;
  - a low centre of gravity;
  - nothing at toe height outside the wheelbase.
- **Europe splits the jobs differently.** Under the British system (UK, most of Europe) grips do camera support, and flags and frames fall largely to the lighting department. In Spain the trade word is just "carro". Rental houses there rent Magliner camera carts ("Magees"), and steel grip carts are imports. No Spanish cart builder was found.
- **Names:** "grip" comes from US theatre stagehands; C-stand = Century stand (Century Lighting is the best-supported origin); "taco cart" (a big grip cart) has no documented origin, so don't invent one.

## 3. The market: families, makers, signatures
Sources: `claude/film-cart-market.md`; Backstage in `claude/backstage-catalog-digest.md`.

**Families**
- **Grip.**
  - 4x4 flag carts: 24–42+ flags on edge plus 2 boards, a gel pan on top, 8–10 in wheels. Only Backstage (G-01 Grande, MINI, Coasters) and Studio Carts (FXF-101, MFX-101) make them. Elsewhere flags ride in a rack, e.g. Proaim's 56 x 7 in [1422 x 178] rack for 15 flags, ~12 mm each.
  - C-stand carts: 12–20 stands upright, with heads in a bin. Either two-wheel tilt carts on 10 in wheels, or four-wheel quads and diagonals.
  - Taco/grip carts (Grip Junior/Senior): C-stands at the front, shelves, a 24x36 net basket at the rear, a half-crate jockey box, often six 12 in wheels (4 rigid + 2 swivel).
  - Crate and set-box carts: 4–9 milk crates in locking bays, drawers and a work board. Panther's German cart uses 600x400 Euro boxes instead.
  - Apple-box carts, sandbag carts (hand-truck style on offset wheels), plywood/track carts and speed-rail carts.
- **Electric:** head carts (shelves, stand holders on the sides), HMI carts, LED-panel carts with fixture bays (Studio Carts' 10 x S60 cart is aluminium), cable, stinger and distro carts (shelves, or offset-wheel hand trucks), stand carts, generator armour carts.
- **Camera, DIT, sound.**
  - Magliner conversions.
  - Purpose-built aluminium: Inovativ Voyager/Scout/Apollo, Tilta Boulder (packs into a rolling case), Proaim Victor (budget). Tool-free folding: Adicam.
  - Sound carts with 16 in rear wheels.
- **Props and wardrobe:** retail Z-racks and garment carts, plus chair carts.
- **Generic carts crews adopt:** Rock-N-Roller multi-carts, Rubbermaid utility carts refitted with 10 in no-flats.

**Makers and their signatures**
| Maker | Build and finish | Signature |
|---|---|---|
| Backstage (North Hollywood, family-run) | Welded steel, black hammertone | Widest range (150+ types). Mini family 21 1/4 in [540] overall. Loop handles. Baskets hung over the far crossbar. Magliner kits. Every spare sold. |
| Studio Carts (Sun Valley CA) | Welded steel, grey hammertone | Codes like CSD-101. 10–12 in pneumatics. Foot brake that presses an anti-skid plate on the floor. Folding V pull bar with a 6 in ring. Six-wheel heavy carts. Centre-wheel Easy Duz-all that turns on the spot. Top and side gel holders. |
| Modern Studio Equipment (1980) | Heavy-duty steel | Carts inside a grip-hardware catalogue; 8 in pneumatics |
| Inovativ (California) | 5052/6061 aluminium, textured black + anodised | Folds into its own case. Cam locks, cheese plates, hydraulic disc brake, own 10 in wheels. Apollo 40 $3,960 (CA$3,957–6,127 across the range). |
| Magline (1947) | Aluminium, die-cast nose, "no welds to break" | Converts between hand truck and platform; the base of most camera and sound carts |
| Proaim, Kupo, Tilta | Steel (Vanguard, Kupo) or aluminium (Victor, Tilta) | Budget versions of US feature sets. Kupo: two-wheel tilt C-stand carts with welded baby pins. |
| Adicam, Soundcart, Bolt | Folding, or pipe-and-fitting | Tool-free folding; travels upright; ships flat, 16 in wide |
| Doughty with Cinelease (UK) | Modular standard parts | Trolleys reconfigured per job, sized for doorways and truck fastening |

**Where the market converges**
- **Width:**
  - Backstage Mini: 540 [21 1/4 in] overall, the narrowest full grip cart.
  - Other compact carts: 600–635 overall, with shelves 514–589 inside.
  - Full size: 660–790 [26–31 in].
  - Sized for doorways (Mini) or truck packs (full size).
- **Length:**
  - Compact grip and electric: 1226–1448.
  - Camera carts: ~1016–1040; the model number is the shelf length in inches.
  - Magliner on 4 wheels: 1232–1416.
- **Height:**
  - Flag and grip carts: 1676–1778 [66–70 in]. The G-01 MINI is lower at 1594, for vans.
  - Stand carts: 1321–1473.
  - Magliner platform: ~1140 (top shelf ~933).
  - Camera carts: ~1016.
  - Sound carts: 1150–1240.
- **Wheels:**
  - 10 in pneumatic is the default.
  - 12 in on heavy six-wheel carts.
  - 8 in on Minis and trailing ends.
  - Sound carts: 16 in rear with 6–8 in front.
  - Foam-filled or solid tyres are the paid upgrade everywhere.
  - Jockey box: hung between the axles, open on the long side with a low lip, half crates slide in sideways; never without 10 in wheels (Backstage).
- **Layouts:**
  - 2 rigid + 2 swivel (default).
  - Two-wheel tilt.
  - 4 rigid + 2 swivel on six wheels.
  - Two centre wheels + four small swivels.
  - Offset hand-truck wheels.
- **Brakes:**
  - Floor plate under the foot: holds whatever the tyre pressure.
  - Caster total-lock.
  - Hand brake.
  - Hydraulic disc.
- **Ratings:** round marketing numbers (700/800/1,000/1,200 lb), often confused with tare on dealer pages and set by casters, not tested frames. Publish tare and rated load separately, and derive the rating (section 5).
- **Prices (Nov 2026):** generic $160–505; entry steel C-stand carts $714–899; mid $1,199–2,595; premium $3,195–3,960; LED fixture carts $7,100–7,500; G-01 Grande $2,828–3,088 street; Cinetools (Madrid) Magliner Junior 24 €2,762 ex VAT. Price tracks wheels, locking bays and drawers, aluminium and folding, and fixture bays.
- **Supply:** US makers are widely backordered; EU dealers stock Adicam, Magliner conversions and Kupo; in Spain a welded-steel 4x4 cart competes only with imported Backstage stock.
- **Live arguments:**
  - Welded and kit-specific (strong, simple, bulky to store) vs modular or folding (adaptable, pricier). Crews resent paying for folding mechanisms; the middle way is a welded frame with bolt-on holders.
  - Pneumatic (rolls best, goes flat, bearings get noisy after sand) vs foam or solid (no flats, harder).
- **Crew praise:** rolls easily loaded; one trip; survives location; easy to customise (flat lands, holes, cheese plates). **Complaints:** price, weight and bulk, nowhere to mount things, flats and noisy bearings, no rain cover or drains, accessories that stop it folding, delivery delays.

## 4. The gear: what sets the dimensions
Sources: `claude/film-gear-reference.md`. Measure real items before freezing a fit: makers differ and dealer data is often wrong. Europe sells US frames under metric names (18x24 = "45x60", 4x4 = "120x120").

| Item | Size mm [in] | Weight | How it rides |
|---|---|---|---|
| 4x4 flag, net, silk, floppy | Frame 1219 sq [48]. Rod and mid-side pin 3/8 in (9.5–10) on Avenger, Kupo, Matthews; 16 mm only on Doughty and American Grip aluminium frames. Pin adds 180–215 (Kupo 1416 overall). | Bare 1.8, dressed 3, floppy 3.4 kg (boxed 1422 x 1219 x 38) | On edge in slotted bays, pins to the open end, ~12.7 per flag (14 per 178 bay). Floppies take 2–3x that. |
| 24x36 "2x3" | 610 x 914, 1092 with pin (~178), 12.7 thick | ~1.2 kg | Net basket, 17 per basket (~16 each) |
| 18x24 / 12x18 / 30x36 | 457 x 610 / 305 x 457 / 762 x 914 | 0.85 / ~0.5 / ~1.3 kg | 18x24 basket or side box. 30x36 needs a bay ≥790 tall. |
| Cutters 10x42 / 18x48 / 24x72; 4x8 floppy | 254 x 1067 / 457 x 1219 / 610 x 1829; 1219 x 2438, all plus pin | 0.9–3 kg; 4x8 ~5–6 kg | 10x42 fits a Mini bay; 18x48 is marginal. 24x72 and 4x8 need a full-length rack, a bag or the truck wall. |
| 42x42 board (reflector, mirror) | 1067 sq; yoke pin 1 1/8 in; mirror 19 thick | Honeycomb 11; mirror 17–21.4 kg | 42–44 slots, yoke off |
| Overhead frames, rags | 6x6 = four 1829 sticks of 1 in square. 8x8 and up snap apart (box 2096 x 241 x 127, 12.9 kg). 12x12 and 20x20 are built from speed rail. | 6x6 ~5; 12x12 pipe ~20 kg | Sticks in 1.9–2.1 m bags on the truck wall; rags in bags, one per rag |
| C-stand 40 in / 20 in | Collapsed 1350 [53] / 760; base ~700 across | 7.2 kg with head and arm / 6 kg | Upright in holder and guide slots, legs folded, head and arm on. Slots are brand-specific (Matthews 28 mm). |
| Combo / Mombo / overheads / baby | Collapsed 1380–1440 / 1890 / 1450–2130 / 1220 | 13–14 / 22 / 16–20 / 6 kg | The long ones lie flat, ride their own wheel sets or a stand cart; never upright on a van-height cart |
| Sandbags | 15/20/25/35 lb = 6.8/9.1/11.3/15.9 kg; EU 10/15 kg | — | Lowest, strongest deck, or saddled over a rail. A 10-ton carries 703 kg of them. |
| Apple boxes | Full 508 x 305 x 203; half/quarter/pancake 102/51/25 (EU 50 x 30 x 20 cm) | Set of four 11.3 kg | Crate bays (footprint close to a milk crate) or an apple-box cart |
| Crates | US milk crate 483 x 330 x 279, half 165 (some say 13.5 x 18 x 12 in); Euro 600x400 (594 x 396) and 400x300 (396 x 297), 147.5/280/319 tall, rated 35 kg | Loaded crate 30–45 kg | Wedges, shims, cribbing and clamps travel in crates |
| Speed rail | 1 1/4 in Sch 40, OD 42.16; 1 1/2 in, OD 48.26 | Aluminium 1.17 kg/m (1 1/4 in) | Truck-wall racks; short pieces in a bin |
| Dollies | Fisher 10 ~190 kg; Fisher 11 139 kg, 1016 x 518–654, folds to 587 tall | — | They set ramp and liftgate ratings; never on carts |
| Tungsten heads, packed | ARRI T1 390 cube, 5.5 kg; T2 460 x 400 x 400, 7 kg; T5 550 x 510 x 510, 11.5 kg | — | Head-cart shelves need 450–550 clear for T1/T2/M18-class heads |
| HMI heads | M18 543 x 388 x 412, 11.5 kg; M40 724 x 505 x 524, 20 kg; M90 40 kg; ARRIMAX 70 kg | — | The big ones ride their own wheeled cases |
| LED | SkyPanel S30-C 426 x 507 x 133, 7.7 kg; S120-C 1467 wide, 16.5 kg; S360-C 1594 x 1122, 45 kg; PSUs 2/4/11 kg; Astera 8-tube case 1140 x 443 x 150, 35 kg | — | Panels travel in cases; carts carry PSUs, cable and accessories, or have fixture bays |
| Cable | EU H07RN-F: 3G2.5 (16 A) 0.235 kg/m; 5G6 (32 A) 0.63; 5G16 (63 A) 1.54; 5G35 (125 A) 2.7 kg/m. US 4/0: 1.57 kg/m per conductor (100 ft 5-wire set ≈ 240 kg). Bend radius 15 x OD. | 25 m of 63 A = 38.5 kg | Crates for stingers; cable carts for feeder. A small EU electric kit's cable is ~117 kg, as heavy as a full 4x4 Mini in a fraction of the volume. |
| Gels and bounce | Roll 1220 x 7620, 1.33 kg (colour). Diameters: slim 1 in-core Ø34–38 (12–13 across a 490 shelf), 2 in-core colour Ø58 (8), heavy diffusion Ø60–64 (7), boxed reflector rolls Ø89. Boxed 48 in rolls are 1308–1321 long. Lee Wide 1520; Cinefoil 1219 x 7.6 m. Bead board and foam core 1220 x 2440. | — | Rolls lengthwise on a pan or shelf, or on end in a side holder; sheets flat; boards on edge |
| Photo | Broncolor Para 88/133 closed Ø320 x 1070/1120 (2.8/3.3 kg); Para 177/222 Ø400 x 950/1150 (9.4/10 kg). Profoto Pro-11 210 x 290 x 300, 13.2 kg (taller than a crate). Background paper 2.72 x 11 m. | — | Paras upright in tall racks; packs on decks; paper needs racks over 2.8 m |

**Typical loads** (US rental packages): a 1-ton van carries 7 C-stands, 2 combos, 17 framed pieces, a 6x6 frame and rags, 10 bags, 8 apple boxes, 90 m of stingers and one "Mini Duz All" cart. A 10-ton carries 32 C-stands, 26 combos and rollers, 90 framed pieces, 703 kg of bags, 40 apple boxes, 1.2–1.5 t of cable and 12 carts (4x4 flag, 2x3 flag, 2 nine-crate, C-stand, 4 muscle, combo stand, expendables/gel, apple box). A full G-01 MINI (28 4x4s + 2 boards) is about 106–138 kg.

**Rules this gives**
- **Bay length** = the longest frame + ~50 for hands and wear: 1219 + 51 = the MINI's 1270 clear between posts. Pins (180–215) face the open end and stand ~130–165 out of the mouth, so count them in the loaded length for lift and van checks.
- **Slot pitch:** ~13 per flag or net, 38 per floppy, 42–44 per board.
- **Rail heights:** simple fractions of the flag (1/2 and 2/3).
- **Deck rating** comes from cable and sandbags, not flags.
- **Bays and slots fit real gear:** crate bays to the real crate + 5–10; stand slots to the owner's brand.

## 5. Engineering rules of thumb
Sources and worked examples: `claude/cart-engineering-basics.md`; European casters, vans, lifts and norms: `claude/film-cart-skill-knowledge-gaps.md`. The example cart is a 4x4 cart at 220 kg loaded, centre of gravity (CoG) 0.75 m up, track 0.444, wheelbase 1.02, 250 mm wheels. Numbers marked derived are calculations, not tests. Edo's Issue 01 casters are solid rubber (Alex BSR): they roll harder and take harder impacts than the pneumatic examples.

**Wheels and casters**
- **Step climbing:** F = W·√(h(2R−h))/(R−h), which depends only on h/D.
  - F/W is 0.2 / 0.3 / 0.5 at h/D = 1 / 2 / 5.3 %. On a 250 wheel that's 2.4 / 5.3 / 13 mm.
  - A 20 mm cable taken square-on needs ~700 N on the loaded front pair, ~350 N if one wheel climbs at a time; momentum at walking pace does most of the work.
  - Kerbs need a ramp or two people: a long four-wheel cart can't be wheelied.
- **Rolling:** F = f·W/R, so double the diameter and you halve it. Starting force is 2–2.5x rolling force.
  - Coefficient c: ~0.01–0.015 for pneumatic or polyurethane on concrete or a stage floor; 0.02–0.08 on gravel or soil; 0.2–0.4 on loose sand (car-tyre proxy values; no caster data for carpet or stage ply).
  - The example cart rolls at ~32 N on a stage and 86–173 N on grass; on sand it's beyond one person.
  - Plain bearings add force; sealed ball bearings don't.
- **Treads (Shore A):** pneumatic 60, elastic rubber 65, soft polyurethane 75, standard rubber 80, hard polyurethane 92.
  - Soft treads are quiet and climb better.
  - Hard treads roll easier on smooth floors but are loud over seams.
  - Elastic rubber is soft, quiet and still easy-rolling.
  - Black rubber marks floors; grey or blue doesn't.
- **Swivels:**
  - Offset (lead) is ~0.28–0.33 D on plate pneumatics; more lead turns easier but rates lower.
  - Swivel envelope R_sw = √((s+D/2)² + (w/2)²): ~157 for a 200 wheel, 200–220 for 250–260. Keep frame, box, brake and toes outside it, plus 120 wherever a foot can be trapped.
  - Flutter comes from worn heads, misalignment and speed on ramps. Fix it with better or kingpinless heads, more lead, or directional locks.
- **Brakes:**
  - Total-lock (wheel and swivel) on the swivels. A wheel-only brake lets the cart pivot on a slope.
  - Brake two wheels on the same end.
  - Swivel brakes lose grip on soft tyres.
  - Brakes are not transport restraint.
- **Layouts:**
  - 2 swivel + 2 rigid is the default, with swivels at the handle end to place the far end precisely (Backstage).
  - 4 swivel for sideways work, with directional locks for ramps.
  - Diamond and six-wheel rocker layouts are agile but not for ramps.
  - Offset hand-truck wheels for cable and bags.
- **Sizing:** load per caster = (cart + load)/(n−1) x S, with S 1.0–1.5 indoors and 1.5–2.2 outdoors over obstacles above 5 % of D.
  - EN 12532 tests at 4 km/h over 5 % of D (soft treads) or 2.5 % (hard); repeated 20–30 mm cables and kerb drops are outside that test, so use the top of the S range.
  - Static rating ≈ 2x dynamic.
  - Never mix makers or series: heights differ by up to 7 mm and the cart rocks.
  - Have the casters, or the confirmed datasheet, before the bar is drilled or the floor height is drawn.

**Stability**
- **Static tip:** tan θ = b/h, where b is the horizontal distance from the CoG to the tipping line. b/h is also the steady acceleration in g that tips the cart.
  - Example cart: 16.5° sideways (0.30 g), 13.5° with swivels trailing inboard, 10.4° with four swivels; 34° lengthwise.
  - Each 10 mm of track adds ~0.35°; each 100 mm of CoG height costs ~2°.
  - Keep heavy gear in the lowest 0.5 m. Aim for ≥15° sideways laden where the width allows. A 21 in Mini sits near the limit: Edo's cart computes 12.7° with 30 kg on the pan (the drawings say ~11°), so it is managed by use limits (pan ≤10 kg, both bays loaded), not by widening.
- **Dynamic:**
  - Crabbed sideways into a hard stop, the laden flag cart tips at ~1.0 m/s, or 0.6 m/s with the swivels trailing. Pushing pace is 0.4–1.1 m/s.
  - Never push a tall cart sideways at pace, and never turn across a van ramp or a tilted liftgate.
- **Ramps:** F = mg(sin α + c·cos α), about 38 N per degree at 220 kg.
  - A 3 m ramp to a 0.55–0.75 m sill (10.6–14.5°; Edo's Sprinter ~0.57–0.63 m) takes ~360–650 N up for 185–250 kg, and about the same to hold back: 2–3x the HSE starting figure. Laden carts go up with two people, a winch or a tail-lift.
  - Check the ramp's rating against cart plus people.
  - Crest clearance at mid-wheelbase ≥ (wb/2)·tan(Δα/2): 63 mm for a 14° crest at a 1.02 wheelbase. This governs anything under the floor.
- **In the van:**
  - A braked cart tips at 0.30 g sideways, but the design accelerations are 0.5 g sideways and 0.8 g forward (EN 12195-1, 49 CFR 393).
  - Strap it high, round the top rail, to the wall track, and low (chocks or a floor strap), brakes on.
  - Total strap rating ≥ half the cart's weight is easy. Where the straps attach is the real question.

**Structure of open welded frames**
- **SHS 25x25x1.5:** 1.06 kg/m, I 12,170 mm⁴.
  - Flat 25x5 weighs about the same but has 47x less weak-axis stiffness and 22x less torsional stiffness. Use flat bar only in tension or short spans, never as a strut or as a rail that takes side shoves (that's why Edo's rails became tube).
  - A bigger section beats a thicker wall: 30x30x1.5 gives +80 % stiffness for +22 % mass; 25x25x2 gives +22 % for +29 %.
  - Never slit a tube lengthwise: that cuts its torsional stiffness ~190x.
- **Racking:** an open rigid rectangle has k = 24EI/(h²(h+b)). A 1.5 x 1.32 m side face in 25 tube gives ~10 N/mm (100 mm of sway per kN).
  - One tube diagonal raises that to ~6,200 N/mm for 2 kg.
  - Gussets add only 1.5–2.6x.
  - Flat-bar bracing must be an X of tension ties: a single flat diagonal buckles at ~135 N.
- **Twist (one wheel on a cable):** the weakest face governs, so a floor plate alone adds ~3 %.
  - For an open-mouth cart, one diagonal per side, the top pan as a diaphragm and a braced far end give ~11x for ~4 kg.
  - Some compliance keeps four wheels down. 4x4 carts stay open by necessity and decades of use say it's enough: propose diagonals only where the duty needs them, never on a replica.
- **Buckling:** P_cr = π²EI/(KL)².
  - A 1.6 m 25 tube post: 9.9 kN pinned, 2.5 kN as a free cantilever.
  - Flat 25x5 over 1.6 m: 0.2 kN.
  - Keep KL/i below ~200 and tie the tops of tall free bars.
- **Impact:** drop factor n = 1 + √(1 + 2h/δst). A 50 mm drop gives ~4.7 g on pneumatic tyres (δ ≈ 8 mm) and ~11 g on hard polyurethane. Kerb and liftgate drops govern the structure, and pneumatics roughly halve them. Targets (inference):
  - ≥2 on yield at the rated static load;
  - no yield at 3 g;
  - no collapse at 6–8 g;
  - welds checked on stress range.
- **Joints:**
  - Square butt joints welded all round are the default; mitres only where the line matters; copes for round tube.
  - No crevices, and weld ends away from tube corners.
  - No stitch welds on vibrating members and no attachments mid-span of members in bending.
  - Inspect busy corners after the first months of trucking.
- **Sheet:** one 15 mm flange on a 100 mm strip of 1.5 sheet makes it ~48x stiffer for +13 % steel. Flange or bead before going thicker.

**Ergonomics**
- **Push forces:**
  - HSE: 200 N (men) / 150 N (women) to start, 100 / 70 N to keep rolling.
  - EN 1757:2022 design forces at 250 kg: 150 N start, 75 N roll, 150 N steer; at 500 kg, 200 / 100 / 200.
  - Liberty Mutual (75 % of women, hands ~92 cm): ~20 kgf initial, ~11 kgf sustained.
  - INSST (Spain): 25 kg start or stop, 10 kg sustained.
  - Big pneumatic wheels solve hard floors. Ramps, soft ground and kerbs are operational problems: two people, boards, ramps.
- **Handles:**
  - Grip Ø25–35 with ≥200 mm of span per hand.
  - Vertical loops ≥300 long covering ~0.9–1.3 m suit every height; a push-bar centre sits at 1.1–1.3 m.
  - Hands 0.45–0.5 apart. Leave ≥50 behind the grip for gloves (Edo's loops: 51), and ≥100 where a load or wall can close the gap.
  - EN 1757 wants the handles ≥50 inside the cart's side line, which saves knuckles in doorways. Backstage's loops sit on the post line; on the replica, keep the original.
- **Visibility:** a 1.6–1.75 m cart is at or above many people's eye height. Use a spotter in crowds, or pull with the swivel end leading.
- **Crush gaps (ISO 13854):** finger 25, toes 50, hand 100, foot and arm 120, leg 180. Make gaps bigger than these, or too small for a fingertip.

**Materials, finish, fasteners**
- **Steel vs aluminium:**
  - Same specific stiffness (E/ρ 26.8 vs 25.9 MJ/kg). Aluminium only wins with bigger sections (40x40x1.5 Al: 1.5x the EI of 25x25x1.5 steel at 57 % of the mass).
  - Aluminium has no fatigue endurance limit, and welded 6061-T6 keeps only ~165 MPa (24 ksi) minimum tensile in the heat-affected zone, about half of T6.
  - Any location welder can repair steel. So grip and electric workhorses stay steel, and camera, DIT and folding carts go aluminium.
- **Extrusion (80/20, Item):** adjustable, but T-nut joints creep under impact. Add gusset brackets and positive stops and re-torque after transport. It's poor for frames that get dropped.
- **Powder:**
  - It thins at sharp edges: break laser and saw edges R0.5–2 and remove laser oxide before pretreatment.
  - Vent and drain closed tubes.
  - Use zinc-rich primer or duplex galvanising where chips will rust.
- **Vibration loosens bolts:**
  - Split washers don't stop it and nylon inserts soften with heat. Conical (DIN 6796) washers keep preload on hand-tight joints but don't lock them.
  - Use threadlocker, wedge-lock washers or all-metal locknuts, with 8.8 bolts torqued and witness-marked.
  - Never bolt through 1.5 tube unsleeved: use weld nuts or ≥5 mm plate.

**Transport, liftgates, noise, standards**
- **Liftgates:** EU van tail-lifts are 500–750 kg, 1,400–1,600 wide; specify a platform deeper than the cart's loaded length (handles and flag pins included), ~1.8 m if the operator rides with it. The cart rides lengthwise, total-locked, against the roll stops, with one person calling the moves.
- **Noise on stage:**
  - Soft treads, sealed ball bearings, tight swivel heads.
  - No dangling chains or loose pins.
  - Right-sized slots so flags can't rattle.
  - Flanges or beads where thin panels would drum.
- **Standards** (benchmarks, none binding on a one-off cart): EN 1757:2022 platform trucks ≤500 kg; EN 12532 / ISO 22883 casters ≤4 km/h; ISO 11228-2 push and pull; ISO 13854 crush gaps; EN 1756-1 tail lifts; EN 12195-1 and Spain's RGC art. 14 load securing.

## 6. Industrial design language for carts
Sources: `claude/cart-design-craft.md`; what each maker does part by part: `claude/film-cart-design-language.md`. On Edo's replica, the original wins over these principles. Apply them to his chosen additions and to new carts.

- **Less, but better (Rams).**
  - Every bar carries, guards or attaches.
  - No decorative gussets, logo cut-outs, lightening holes or fake rivets.
  - The G-01 MINI (no mid posts, no bracing) is the model.
- **Honest structure.**
  - Every line traces to a flag, crate, caster or hand.
  - The load path reads as one chain: caster, plate, deck, posts, rails, top. No member ends in mid-air.
  - A fold shows its radius, a weld looks like a weld, a bolted wear part shows its bolts.
- **Signifiers (Norman).**
  - The push end gathers handles, brake and swivels.
  - The mouth is open, with lead-ins on divider tops and lips.
  - Hook points sit at one height; tie-downs are where straps naturally go.
  - Lift points are where two people grab at a liftgate.
  - If a zone needs a text label, the form has failed.
- **Accessories hang; they are never built in.**
  - Baskets hook over the far crossbar.
  - Gel racks hang on the side.
  - 5/8 in baby pins are vertical sockets that receivers drop onto.
  - Holders bolt on.
  - Heavy modules go on the end with their own casters; side storage stays slim (150–180).
  - Nothing is welded on for an accessory.
- **Visual weight and stance.**
  - Keep the heavy-looking parts (casters, deck, jockey box) low and the top light.
  - A 50 lip reads as a line; a 150 lip reads as a box on stilts.
  - Casters set slightly in from the corners look planted and spare toes.
- **Datums, not round numbers.** Put members at the deck, the crate top, 1/2 and 2/3 of the flag, the top frame, the door height. "About 600" is a warning sign; "crate top + 25" is a design.
- **Rhythm and consistency.**
  - Equal pitches (the divider at 57 c/c).
  - Identical posts, caster plates and hook tabs.
  - One handle radius, one edge break, one sheet-corner radius, one bolt-head style.
- **Hierarchy.**
  - Primary members read clearly heavier than secondary ones. A step of 2x or more looks intended; under 1.5x looks like a mistake (heuristic).
  - Faces are flush or clearly offset (≥3), never nearly flush.
  - The primary member runs through; the secondary stops against it.
- **Restraint.**
  - At most 2 tube sections, 2 sheet gauges and 1–2 fastener sizes, counted on the BOM.
  - Treat the open mouth and even gaps as part of the form.
- **Detailing.**
  - Cap every visible tube end with a welded cap plate; plastic plugs fall out on rentals.
  - Mitre only where a continuous line matters (handle loops, top-frame corners).
  - Leave even MIG fillets visible; never grind fillets flush, because that removes throat. No spatter, no porosity.
  - Turn tube seams inward or down.
  - Deburr every laser edge and break it ~0.5. Hem or flange edges that hands or flags drag across. Sheet corners R5–R10.
  - Nothing sharp at shin or head height.
  - Bolt heads on the visible side, 1–3 threads past the nut, no bolt tips where gear slides.
- **Colour, material, finish.**
  - Black or grey texture, because:
    - black doesn't reflect on set, where chrome reflects in every direction;
    - texture hides grind marks, dings and tape residue;
    - crews read it as their family of gear.
  - The cost: black chips on edges. Protect wear edges with bolt-on rub strips and keep a touch-up can.
  - Primer under texture, never under wrinkle. Film build per the powder's data sheet (textured powders run ~70–100 µm), with peak and valley build agreed with the coater. Hammertone, fine or rough texture resist chips; wrinkle doesn't.
  - Contrast on dark stages: removable glow-tape lands at the low corners and handle ends. Safety colour only on true protrusions. No permanent retroreflective tape: it flares under film lights.
- **Graphics.**
  - One badge, on a datum (Backstage: a round badge on the push-end top frame).
  - A capacity plate with a rating derived from casters and structure, plus the serial number and date, stamped before coating (Edo's cart: no label plate).
- **Families.** Freeze the interfaces and let the modules vary, as Vitsoe 606 and Festool Systainer do.
  - Interfaces to freeze: crate module, hook-bar height and diameter, 5/8 in pins (5/16-18 thread), hole grid, caster pattern.
  - Use industry interfaces before inventing new ones.
  - Part numbers follow Backstage: department letter, number, size word, option (G-01 MINI 10).
- **Visual checks before showing a design.**
  - Squint or blur: the three-view should read as one box on wheels with an obvious push end.
  - Silhouette: fill the views black. The push end should still read, with no spikes.
  - Three-view at one scale: shared ratios, symmetric plan.
  - "Made by one hand": count unique radii, sections, fasteners, edge breaks and weld sizes, and justify every outlier.
  - Mirror test: asymmetry with no function is a warning.
  - Overlays: doors (80 in [2032] and the real building's), lift car, van opening, ramp or liftgate.
  - When looks are the question, show Edo renders or a side-by-side.

## 7. Simple, powerful techniques
- **Boothroyd's three questions** for every part: does it move relative to its neighbour, must it be a different material, must it come apart for assembly or service? Three "no"s mean merge it.
  - Identical parts beat mirrored parts, which beat unique ones.
  - Drill one caster-plate design for both swivel and rigid.
- **Structure tricks.**
  - Closed tube over flat bar.
  - Tray and pan stiffen the frame in plan only; side racking and twist depend on the side faces (section 5), which stay open on the replica.
  - Material at the extremes: a 50 rim on 2.0 sheet beats going to 3.0.
  - Write the load cases down: cable hit at walking speed, one caster dropping 150 off a liftgate, two people lifting by the top frame, a grip standing on the rim, a door-frame shove, a 250 N yank on a free bar end.
- **Bend, don't weld** (TWI's first distortion rule).
  - Flange any free edge longer than ~300.
  - Open or teardrop hems on coated parts; a closed hem traps pretreatment fluid.
  - U-channel bases at least 2x the flange.
- **Sheet DFM** (mild steel, air bent; confirm with the shop's dies and a test bend):
  | Item | 1.5 mm | 2.0 mm |
  |---|---|---|
  | V-die (6–8 t) | 9–12 | 12–16 |
  | Inside radius to specify | 1.5 (= t) | 2.0 (= t) |
  | K-factor | 0.33–0.44 by tooling. The Fabricator's air-bend fit gives ~0.35 at R = t; our Issue 01 DXFs use 0.44 with "formed sizes govern". Get the shop's bend deduction. | same |
  | Minimum flange: rule / design / preferred | 6 / 10 / ≥15 | 8 / 12 / ≥20 |
  | Hole edge to the inside face of a flange | ≥8 | ≥11 |
  | Bend relief (width ≥ t, depth t + R, round-ended) | 1.5 x 4 | 2 x 5 |
  | Smallest practical hole after powder | 4 | 4 |
  | Bend angle tolerance | ±1° to 610 long, ±2° beyond | same |
  | Bend-to-edge tolerance | ±0.38 per bend, adding up | same |

  Long tray rims come in at ±2°; let the frame pull them true. Never chain a critical fit through three bends.
- **Tube.**
  - Dimension from the centreline; tube-laser tolerances are no tighter than ±0.25.
  - Tab-and-slot clearance 0.08–0.13 per side, plus 0.05–0.08 for powder. Make one tab different so a part fits only one way.
  - A frame can be notched and folded from one tube.
  - Ask for normalised (perpendicular) cuts on copes.
- **Welds.**
  - Size to the throat: an 8 leg where 6 will do adds 57 % weld metal.
  - Stitch where strength allows; one pass on thin wall; a ≈ 1.5–2 on 1.5 wall (a = 3 burns through).
  - Tack everything first, then weld in a balanced, back-stepping sequence toward free ends.
  - Weld toes ≥3t from bend tangents.
  - Leave torch access: ~45°, inside corners open ≥30.
  - Check diagonals (within 2–3 over 1.3 m) and caster faces (coplanar within 1) before the next stage.
- **Tolerancing.**
  - Tolerance only functional fits: slots or bays (one of the pair; the other takes the remainder), hook and lip heights, caster coplanarity. Let the overall length float.
  - One datum scheme on every sheet: caster faces, centreline, push face.
  - Fasteners: floating T = H − F per part; fixed T1 + T2 = H − F.
  - Welded frames hold about ±1 over 1.3 m, so joints between weldments use slots: fix one end, float the other.
  - Aluminium on steel grows ~0.5 mm per metre more over a 45 K swing; open the far holes.
- **Fasteners.**
  - Never tap 1.5 wall (M8 gets about one thread).
  - Casters on DIN 929 weld nuts or tapped thick bar.
  - Accessory threads: hex rivnuts after coating.
  - Mask threads and seats.
  - Captive hardware only (lanyards, ball chain, knobs, straps); nothing relies on gravity. On Edo's cart, no plungers or spring latches.
- **Service and abuse.**
  - Wear parts bolted, standard and on a spares list.
  - Vent and drain every closed section (Ø4–5, hidden, at the low point).
  - Hanging holes for the coater.
- **Mock-ups.**
  - A 1:1 cardboard or plywood bay and mouth with real flags.
  - The footprint taped on the van floor and at the building's doors and lift.
  - Foam core for lip height and reach, with a short and a tall person.
  - Hand it to a grip with no explanation: wherever they hesitate, a signifier is missing.
  - First article: datums, diagonals, every accessory fitted, then roll, brake and rated-load tests.
- **Decision tools:** a requirements list of demands and wishes, quantified ("D: 28 flags; D: ≤1,600 to the highest point; W: ≤70 kg"); a function structure (store flags, store boards, carry crates, roll, brake, take accessories, survive transport) and a morphological chart; a Pugh matrix with the original as the datum column, then weighted scoring; a light FMEA (severity x occurrence x detection) acting on the top five; five whys on every failure; a DFMA pass on the BOM; a cold check by someone who didn't design it.

## 8. Review checklist (the Checker runs it on every sheet)
1. Payload modelled from real gear, with a clearance budget per fit. Full load: 0 clashes, 0 overlaps.
2. Envelope checked against the named van, its door and ramp, and the target doors and lift, using the overall size (handles, wheels, push-face parts).
3. Every feature names its maker precedent and hardware, or is marked GAP with a crew complaint behind it.
4. Load path traced. Racking and twist checked face by face (open side faces are the weak ones). Load cases checked: cable hit, liftgate drop, rim stand, door shove, free-bar yank.
5. Casters sized by the three-wheel rule with the right S. Rating label follows casters and structure. Total-lock swivels at the push end. Stability on the steepest ramp the cart will meet.
6. Push forces against HSE and EN 1757 (≤150–200 N start, ≤75–100 N rolling). Handles Ø25–35, vertical loops covering ~0.9–1.3 m, gloved clearance.
7. One datum scheme. Only functional fits toleranced. No chains. One end fixed, the other floating.
8. Sheet parts meet the DFM table, with the bend deduction agreed with the shop. Welds sized, reachable, ≥3t from bends. Sequence noted.
9. Every closed section vented and drained. Hanging points known. Threads and seats masked. No tapped thin wall.
10. Unique sections, radii and fasteners counted and justified. Hierarchy visible. Flush or clearly offset. Even pitches.
11. Edges broken, contact edges hemmed or flanged, tube ends capped. Nothing sharp at shin or head height. No bolt tips where gear slides.
12. Loose parts on lanyards or nonexistent. Wear parts bolted and standard. Spares list exists.
13. Finish spec complete: pretreatment, primer, texture, colour, film build, masking list, touch-up.
14. Weight and cost stated with their deltas. Measured, practice and inferred dimensions labelled.
15. Squint, silhouette, three-view and one-hand checks passed. Renders shown when looks are the question.
16. Shop documents pass the section 9 rules when they're for Edo's shops.

## 9. Edo's cart (FILM CARTS project): rules and current state

### Working rules (Edo's; they override everything above)
1. **Replica first.** The cart is the Backstage G-01 MINI plus only the deviations Edo chose, each marked E (client requirement) on the drawings. As of Issue 01 (4 Nov 2026):
   - Dividers on the Grip House pattern: three 16x16 mouth bars, plus one mid bar per divider line at upper-rail height running to the upper far crossbar; no floor or top strips.
   - A 25 stopper folded up from the tray at the mouth.
   - No basket-hook tabs on the upper far crossbar.
   - Side rails in 25x25x1.5 tube, flush with the posts (the original uses flat bar).
   - Grip House-style tall loop handles: Ø25x2, R45, 380 tall x 76 reach.
   - A gel shelf under the top pan: one layer of rolls lengthwise on a perforated 5754 base, open level mouth, Edo's own cord across it. The pan frame sits 90 above the cage frame.
   - An aluminium top pan (5754, 2 mm), riveted after coating.
   - A removable under-floor box for two US half milk crates, on 5 lanyarded star knobs.
   - Two caster set-ups: A, 250 mm with the box; B, 200 mm without it.
   - The flag gate is parked.

   Add no gussets, mid posts, braces, liners or "improvements" on your own. If something needs engineering, say so in one line and leave the decision to Edo.
2. **Measure, don't guess.** Reference dimensions come from Backstage's catalogue CAD drawings, measured against the printed dimensions, and from the product photos. Where those are silent, use practice and label it "practice, not measured". Never ask Edo for something the drawings answer.
3. **Chief-architect mode.**
   - One part at a time.
   - Each round produces a dimensioned sheet, a render, what changed, the kg delta and the cold Checker's findings, fixed or flagged.
   - Routine engineering calls in one line each.
   - Ask Edo only about changes to function or looks, or anything adding more than €50 or 1 kg.
   - Regenerate the full package only when a part is signed off.
4. **Verify with the model before showing anything:** 0 overlaps; full load (28 flags, 2 boards, gel rolls, 3 crates on the pan, 2 half crates in the box) with 0 clashes.
5. **Design language before engineering.**
   - Name the maker and the hardware; anything without precedent is GAP plus a crew complaint.
   - Loose parts are on a lanyard or don't exist.
   - Edo rejects plungers, spring latches and other machine-shop hardware.
   - None of the photographed 4x4 carts has a gate across the mouth.
6. **Pictures for looks.** Edo decides looks from renders and side-by-sides; send them with the question.

### The G-01 MINI as measured (the reference; mm, AGL = above ground)
- **Frame:** 1321 x 540; 1388 over the loops. Wheelbase 1024, track 444. Frame bottom ~245 AGL on 8 in casters.
- **Base:** folded tray on a 25x25 under-frame, floor ~267 AGL.
  - 50 rim on both long sides and the far end; push end flush.
  - Three ~12 floor strips on the divider lines.
  - A bar across under the tray at each axle carries the caster plates.
- **Posts:** 25x25.
- **Rails:** 24-tall flat bar on edge, two per side, at 608–632 and 810–835 above the floor (1/2 and 2/3 of a 48 in flag).
  - Far end: two crossbars at the same heights; the upper one is 50 tall with basket-hook tabs.
  - Push end open. No gussets, mid rails, mid posts or bracing.
- **Centre divider:** three 12–14 square bars at the push end only, 57 c/c, with full-length strips on the floor and under the top frame.
  - Inside the 490 clear: bay 178 / bar / slot 44 / bar / slot 44 / bar / bay 178.
  - That gives 2 board slots and 14 flags per bay.
- **Top:** top frame at 1247–1271 above the floor. Pan 1315 x 527 with a 50 lip; lip top 1588 AGL.
- **Handles:** D-loops at 1077–1242 AGL, 68 reach.
- **Casters:** 2 x 8 in swivel with brake at the push end, 2 x 8 in rigid at the far end.
- **Finish:** black hammertone; round badge on the push-end top frame.
- **Catalogue:** 55 3/4 x 21 1/4 x 62 3/4 in, 63.2 kg, "800 lb".
- Detail: `claude/film-cart-construction-knowledge.md`. Nobody publishes the original's underside, gauges, rail joint or divider fixing; those stay "practice".

### Our cart at Issue 01 (4 Nov 2026)
- **Size, weight, cost:**
  - Overall 1408 x 546 x 1730 to the pan lip; 1962 with three crates on top.
  - ≈84.0 kg rolling in set-up A, ≈71.1 kg in B. Steel 60.8, aluminium 6.35, casters 14.9, fasteners 0.85, powder 1.2.
  - ≈€847 incl. VAT for material, bought parts and powder; labour excluded.
- **Sections:**
  - 25x25x1.5 S235JRH for frame, under-frame, rails, cage and pan longs.
  - 16x16x1.5 dividers: bays 179, slots 42 +2/−0 (the slot is toleranced; the bays are the remainder).
  - Far crossbars 25x5 and 50x5.
  - Caster bars 140x6, let into the under-frame flush underneath, with DIN 929 M10 weld nuts on top (Ø12.6 pilots).
  - DC01 sheet: tray 2.0, crate box 1.5, gel far plate 1.5 Z-folded.
  - Gel base: perforated EN AW-5754 1.5 on three 15x5 bed bars.
- **Gel shelf:** bed 1580 AGL, pan floor 1682, 100 clear: rolls to Ø90. The thickest real items are Ø64 rolls and an 89 box ≤1290 long.
- **Casters:**
  - Set A: Ruedas Alex BSR, 291 tall, 250 kg each. Swivel 10ZVFD250-BSR (ref 2-4686, total-lock brake, plate 140x110); rigid 17ZV250-BSR (ref 2-0248, plate 146x107).
  - Set B: Blickle POEV 200, 235 tall.
  - Both on 105x80 holes, M10x25 8.8.
  - Never mix makers within a set.
- **Build practice:**
  - Welding: MIG 0.8 G3Si1, Ar/CO2, a = 1.5 throughout (a = 3 burns through 1.5).
  - Build order:
    1. Under-frame, upside down on the table.
    2. Caster bars.
    3. Tray, before the posts: it won't pass the cage later.
    4. Divider bars to the tray.
    5. Side ladders: posts, rails, cage long, no pan long.
    6. Far crossbars.
    7. Divider mid bars.
    8. Gel shelf.
    9. Top longs.
    10. Handles.

    After coating: rivet the gel base A2, then the pan A1 (A2's foot rivets can't be reached once the pan is on); fit the crate box on its knobs.
  - Tolerances:
    - Slots 42 by gauge.
    - Clear length between posts 1270 +2/−0.
    - Diagonals ≤3.
    - Caster faces coplanar ≤1: a rocking cart is the classic fault.
  - Powder (as issued in CB4-011): blast Sa 2½ or phosphate; exterior polyester, black hammertone, or RAL 9005 exterior fine texture if that's unavailable; 70–90 µm (nominal 80) per the powder's data sheet; C3. Vent every closed tube; mask threads and caster seats.
- **Van:** Edo's Sprinter (high roof, rear door 1840) with a 3.0 m Wakü ramp rated 400 daN. About 100 to spare while tilting over the sill, with the crates off the pan first. Two people on the ramp. Laden, cart plus two people reaches the ramp's 400 daN, so confirm what the rating covers.
- **Rating and use:** rated payload 250 kg (frame-limited) on the drawings; no label plate. Weight reference: Backstage's 63 kg plus the additions; state every delta. Owner use limits (kept in the design record, off the shop drawings since Issue 01): pan ≤10 kg of light gear, both bays loaded, lash round the posts above the upper rail, two people on the ramp.
- **Open items (Edo's call):** drains (tray 8, box 8) and bungee holes (box 4), currently kept. Quieter casters: the Alex DEB elastic set (10ZVFD250-DEB, ref 2-4684) once its rigid is confirmed. The crate box's closed 180° hems can trap pretreatment fluid; an open (teardrop) hem is the usual fix, to raise at the next box round. The flag-gate study is kept in the model behind `flag_gate=False`.
- **Quality notes on the drawings:**
  - ISO 8015; ISO 2768-mK; ISO 13920-BF; ISO 9013-341.
  - ISO 5817 C (D on hidden joints); ISO 9606-1; ISO 17637.
  - EN 10204 2.2.
  - C3 coating, nominal 80 µm with the 80/20 rule; cross-cut ISO 2409 class 0–1.
  - Background: `claude/fabrication-docs-pro-practice.md`.

### Shop-facing rules (everything the fabricators see)
- Drawings in Spanish only, with decimal commas (except bolt grade 8.8 and EN 10204 2.2). Use tú/ustedes, never vosotros.
- No brand names, except caster order codes on the bought-parts list (sheet 8 and the Excel "Comprados" tab).
- Never "gaffer". Nothing about where Edo is from.
- No provenance words: original, réplica, catálogo, foto, reference cart, Edo, distributor names, URLs. "Edoardo de Armas" appears only as owner and author. No NDA (Edo's decision).
- Prices only in the internal cost workbook, which never goes to the shops or into the zip.
- Never create or send emails without Edo's explicit approval. The Metalcar and Curvat quote requests are drafted, not sent.
- Document register:
  - CB4-001…010 sheets.
  - CB4-011 fabrication notes.
  - CB4-012 inspection record (H/W/R points).
  - CB4-013 workbook.
  - CB4-014 STEP.
  - CB4-015 DXF flats (K 0.44, inside R = t).

### Model and files
- **Model:** `/home/claude/cart/cart_model.py` (CadQuery).
  - `configure(name, **params)` persists keys, so use a fresh process per configuration.
  - `build()`; `export(dir, "cart")` writes `parts.json`, with bbox = [xmin, ymin, zmin, xmax, ymax, zmax].
  - Model z 0 is the under-frame underside; ground is 291 below in set-up A.
- **Package pipeline:** `/home/claude/cart/production_rev01/`.
  - `bom.py`: single source for the cut list, sheet parts, bought parts, weights and document register.
  - Part sheets, `ga_sheet.py`, `cutlist_sheet.py`, `details_sheet.py`.
  - `flats.py` (DXF) and `flats_sheet.py`.
  - `merge_set.py`: title strip and frame.
  - `fab_notes.py`, `inspection.py`, `make_xlsx.py`, `export_step.py`.
  - `renders.py`: runs on every build, so the sheet 1 picture is never stale.
  - `es_text.py`: the Spanish layer. It looks up exact English strings in `es_dict.json`, logs misses to `es_missing.jsonl`, and `tr/automap.py` reuses translations whose only change is a number.
  - `regen01.sh`: the full rebuild, with the overlap and clash audits and the shop-file hygiene scan in `tools/`. It must end with "missing translations: 0", "HITS 0", 0 overlaps and 0 clashes.
- **If the workspace is gone:** the design record is project doc `claude/cart-design-review-revP.md` (the name is historical; it holds the whole record), and the package summary is `claude/production-package-rev01.md`.
- **Cold checks.** Every change gets a cold check by an independent agent. Typical catches:
  - hand-written numbers left stale (compute them from the model instead);
  - pictures older than the model;
  - labels colliding after a dimension shrinks;
  - welds that can't be reached;
  - tolerance chains toleranced twice;
  - shop text that reveals provenance.
