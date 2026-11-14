---
name: "film-cart-design"
description: "Use whenever designing, modelling, reviewing, drawing, specifying, pricing, testing or discussing film, TV or photo-studio equipment carts or their accessories (4x4 flag carts, grip, C-stand, taco, crate and set-box carts, head, cable and LED carts, camera, DIT, sound and video carts, Magliner conversions, the Backstage G-01 MINI and Edo's replica of it), or the gear they carry when sizing, loading or transporting a cart. Holds the industry's history and every maker's lines model by model (what each cart carries and why, its design system, its flaws and what crews say and modify), engineering rules for casters, stability, structure, thin-wall joints, fatigue, ergonomics and transport, how carts fail, are tested and maintained, industrial-design language and fabrication techniques, gear sizes and weights, and Edo's project rules."
---

# Film cart design

This skill is the working knowledge of a film-cart engineer with 25 years in the trade: where these carts came from, what the market builds, the gear they carry, the engineering and design craft that make a good one, how carts fail, get tested and get lifted in service (section 10), the rules of Edo's own cart (section 9), and how to design new carts that keep US function at European size and weight (section 11).

Read sections 1 and 9 every time, section 10 before any structural, caster, test or shop decision, and section 11 for any new cart or innovation. Read the rest as the task needs. The deep references, with sources, are FILM CARTS project docs; read them with the Projects tool when you need detail or a citation.

| Doc | Holds | Read it when |
|---|---|---|
| `claude/film-cart-heritage.md` | History, makers' origins, department workflow, Europe and Spain, glossary | Explaining why, naming things |
| `claude/film-cart-market.md` | ~25 makers, 90+ products with sizes, wheels, brakes, prices; crew praise and complaints | Benchmarking a feature, size or price |
| `claude/film-cart-maker-encyclopedia.md` | Maker by maker, model by model: company history, design system, part-number grammar, what each cart carries and why, flaws, dated timeline, department-to-load map, European makers | Naming, comparing or tracing any cart or maker; "who does this and why" |
| `claude/backstage-catalog-digest.md` | The whole Backstage 2023 catalogue | Anything Backstage |
| `claude/film-gear-reference.md` | Sizes, weights and storage of grip, electric, gel, photo and camera gear; rental package lists | Sizing any bay, slot, shelf or deck |
| `claude/cart-engineering-basics.md` | Casters, rolling, obstacles, stability, frames, ergonomics, materials, transport, noise, standards, with worked examples | Any engineering decision or check |
| `claude/cart-design-craft.md` | Industrial design language, DFM tables, welding, tolerancing, fasteners, mock-ups, decision tools | Form, detailing, finish, buildability |
| `claude/film-cart-design-language.md` | What each maker does part by part, the photo pass, the 10-line design-language check | Before adding any feature |
| `claude/cart-accessory-design-language.md` | How accessories mount: hang-over rails, 1/2 in bars, vertical baby pins | Any accessory |
| `claude/film-cart-construction-knowledge.md` | The G-01 MINI measured from Backstage's drawings, and construction practice | Edo's replica; any 4x4 cart. Its project rules are the 2 Nov version; section 9 supersedes them. |
| `claude/film-cart-skill-knowledge-gaps.md` | European casters, Spanish steel stock and prices, vans, lifts, doors, norms | Sourcing in Spain; van, lift and door checks. Its caster and label decisions were superseded; section 9 has the current set. |
| `claude/fabrication-docs-pro-practice.md` | How professionals issue drawing packages | Preparing documents for a shop |
| `claude/cart-field-knowledge.md` | Thin-wall joint capacity, fatigue and repair, casters in service, first-article tests (ISO 22915-16), lifting (NIOSH, INSST), weld shrinkage, torque, corrosion, selling rules | Any joint, caster, test, maintenance, lifting or shop question |
| `claude/cart-photo-analysis.md` | Construction read from the makers' own product photos (Grip House, Set Carts Industry, Hippo, VMEP, Cine Factory), the 12-line photo-reading protocol, 17 photo-derived rules, LED and fixture carts, Hippo's full range, live Nov 2026 prices | When reading any new cart photo; a maker's construction in detail |
| `claude/cart-design-patterns.md` | The pattern library: every design problem (wheels, brakes, dividers, retention, handles, under-deck, gel, stand holders, modules, shelves, cladding, finish, small parts, reach, folding) with its variants, who uses each and why; the 8-module design grammar and recipes per cart type; proportions measured across 4x4 carts; the visual reference library (links to the photos for each pattern) and Edo's field shot list | Before drawing any feature: find its pattern ID, pick a variant, open its reference images |
| `claude/euro-american-cart-brief.md` | What to keep from US carts, Europe's hard limits (vans, lifts, doors, weight, modules, frames, ground, law), the seven US–Europe collisions and how to resolve them, the invention method, six concept seeds, open questions | Any new cart, range or innovation; any European envelope question |

## 1. How a senior cart designer works
1. **Gear first.** List the payload with real sizes and weights (section 4) and model it as blocks. Write a clearance budget beside every fit (gear variation + fabrication tolerance + powder on both faces + glove and dirt margin), and define the interfaces: hands (grip Ø25–35, ≥50 behind for gloves), stands, pins, baskets, van floor, doors.
2. **Precedent second.**
   - Find the problem in `claude/cart-design-patterns.md`, pick a variant and write its pattern ID on the sheet.
   - Name the maker that does it, how, and with what hardware (sections 3 and 6).
   - Before drawing, open that pattern's reference images: at most four per decision, cropped to the detail. Makers' photos open from their links in the desktop app's browser; Edo's photos come from the project files via `project_read`.
   - The written rule is the summary; the picture settles the detail.
   - If nobody does it, mark it GAP and justify it from a crew complaint, never from taste.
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
8. **Think in years of service.** Ask what wears, loosens, cracks or rusts first, who fixes it on location, and which limit the user must see on the cart (section 10).
9. **Learn from every picture.** Read each new cart photo, the makers' or Edo's, with the 12-line protocol (`claude/cart-photo-analysis.md` §1). Then file it twice:
   - the cart in `cart-photo-analysis.md`;
   - each detail in `cart-design-patterns.md`: the maker under its variant, the image under the visual references, any dimension in the proportions table.

   When a variant gains or loses makers, or a range moves, propose the skill change. Keep makers' photos as links, never as copies, and draw our own line diagrams of a pattern rather than tracing a photo. A photo Edo sends only in chat stays in that chat; to keep it, he adds it to the project files as `photo_<maker>_<model>_<view>_<yyyymmdd>.jpg`.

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
- **Dated milestones** (detail in `claude/film-cart-maker-encyclopedia.md`):
  - 1947 Magline founded by Don Law to build magnesium hand trucks; the Gemini, designed for a beverage company, ships in 1971 as the first convertible hand truck.
  - 1970s Cary Griffith designs Backstage's grip truck and its grip, electric and 4x4 carts; Backstage dates its carts from 1979 and incorporated in 1992.
  - Sound carts: Sears TV stand (1970), golf trolley (1974), welded-cage hand truck (1976), Wheelit AV cart, ASC SC-4 (1984), PSC (1986; Ron Meyer from 1996, backward-compatible ever since), Backstage Magliner and 80/20 builds (2000s), PSC EuroCart (2014), boutique builders (2013–17).
  - Inovativ 2010–11 (Pat Blewett), Apollo 2018, Voyager 2019, acquired by ProClip USA Jan 2026.
  - Europe: Doughty/Cinelease knock-down trolleys (2015); Lomart's own Euro-crate range (2024).
  - MP&E Austin standardised on Studio Carts in 2013; Studio Carts (owner Robert Guzman) has an unconfirmed founding date.
  - Mole-Richardson: Hollywood 1927; Mole-Richardson England 1936 to supply the new Pinewood Studios; stock auctioned 9 Dec 2025 and the company closed at the end of 2025.
  - Backstage's site footer now reads "a Magnasync/Moviola Company" (as does Studio Depot's); when that link began is undocumented.
  - Matthews' only cart, the Kerri Kart, was designed by Montreal DP Bill Kerrigan with two veteran grips (prototypes 2013, NAB 2015–16).
  - 2024–26: Chinese folding aluminium carts (Tilta Boulder, SmallRig) undercut Inovativ 2–4x; motorised carts arrive (Motorized Apollo, Boulder motor kit, ZILR ZIPR).
  - "Taco cart" is also industrial-trade slang for multi-shelf tool carts worked from several sides; that grips borrowed it is inference, not sourced.

## 3. The market: families, makers, signatures
Sources: `claude/film-cart-market.md`; Backstage in `claude/backstage-catalog-digest.md`; every line model by model in `claude/film-cart-maker-encyclopedia.md`. Dealer pages contradict each other (EuroCart weight, Kerri Kart and G-04 prices, Shape wheel size); the 2023 Backstage catalogue settles Backstage specs. Quote the maker's catalogue and flag the conflict, never pick one silently. Every price is a dated dealer snapshot: give the dealer and the date.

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
| Backstage (North Hollywood, family-run; carts since 1979, incorporated 1992; Cary Griffith) | Welded steel, black hammertone | Widest range (150+ types). Mini family 21 1/4 in [540] overall. Loop handles. Baskets hung over the far crossbar. Magliner kits. Every spare sold. |
| Studio Carts (Sun Valley CA; lifetime warranty; loads from either side; also van and trailer racking) | Welded steel, grey hammertone | Codes like CSD-101. 10–12 in pneumatics. Foot brake that presses an anti-skid plate on the floor. Folding V pull bar with a 6 in ring. Six-wheel heavy carts. Centre-wheel Easy Duz-all that turns on the spot. Top and side gel holders. |
| Modern Studio Equipment (1980) | Heavy-duty steel | Carts inside a grip-hardware catalogue; 8 in pneumatics |
| Inovativ (2010–11, Pat Blewett; under ProClip USA, Madison WI, since Jan 2026) | 5052/6061 aluminium, textured black + anodised | Folds into its own case. Cam locks, cheese plates, hydraulic disc brake, own 10 in wheels. Apollo 40 $3,960 (CA$3,957–6,127 across the range). |
| Magline (1947, Don Law; Gemini 1971) | Aluminium, die-cast nose, "no welds to break" | Converts between hand truck and platform; the base of most camera and sound carts |
| Proaim, Kupo, Tilta | Steel (Vanguard, Kupo) or aluminium (Victor, Tilta) | Budget versions of US feature sets. Kupo: two-wheel tilt C-stand carts with welded baby pins. |
| Adicam, Soundcart, Bolt | Folding, or pipe-and-fitting | Tool-free folding; travels upright; ships flat, 16 in wide |
| Doughty with Cinelease (UK) | Modular standard parts | Trolleys reconfigured per job, sized for doorways and truck fastening |
| Modern Studio Equipment (USA) | Steel | 8 in foam ("carefree") tyres as standard; welded 5/8 in pins; numeric codes (064-1301 C-stand, 064-1410 milk crate, 064-1305 sandbag/cable) |
| PSC (1986, from ASC 1984) | TIG-welded aircraft aluminium, textured powder | Sound carts on 16 in rear pneumatics and small braked casters; SC-4; EuroCart splits in two; backward-compatible parts since 1984 |
| Lomart (London) | Steel, black epoxy; UK-made | Backstage, Magliner and Inovativ distributor that now builds its own carts on 600x400 Euro boxes; 225/260 mm pneumatics; welded 25 mm strap channels |
| AFZK (Germany) | Polished stainless | Euro-box carts and hand trucks; listings also in Spanish |

**Line by line** (sizes, prices and sources in `claude/film-cart-maker-encyclopedia.md`)
- **Backstage part grammar** (read from the codes, not a published rule): G- grip, E- electric, GE- grip/electric stand carts, MAG- Magliner conversions, B- baskets and crates, W-/WA- wheels and tyres. Suffixes: MINI, 10 (10 in wheels), SHELF, MOB, UK, AL.
- **Backstage 4x4 family.** It shows the two ways Backstage shrinks a 4x4 cart: make it narrower (MINI), or lower the frame and let the flags stand proud of it (Coasters).
  - G-01 Grande, 60 x 28 x 67 in, 100 kg, 1,000 lb, 10 in: 42+ flags, 2 boards, 10 cutters, 5 combos; pan 50 x 28 x 2 in; jockey box for 2 half crates.
  - G-01 MINI (section 9): 28 flags + 2 boards on 8 in. G-01 MINI 10 ("Plus"): 55¾ x 21¼ x 65⅜ in, wheelbase 40 7/16 in, 1,000 lb; the catalogue's "10 / Plus" pattern swaps 8 in for 10 in wheels and adds a foot brake and a jockey box.
  - G-11 Coaster Junior, 52¼ x 22½ x 39¾ in, 27 kg, 700 lb: 24 flags standing on edge and rising above the low frame (catalogue drawing), 5 in thermal swivels + 10 in offset wheels. Its door-swing bracket is a top end bar that pivots on one corner-post cap and latches on the other, so flags load from the front. Fits vans.
  - G-12 Coaster Senior, 52⅜ x 21¼ x 42⅞ in, 41 kg, 800 lb: 3 drawers, 4 sliding crate bays, pan for 2 crates, 2 side gel racks.
  - Hang-ons: gel rack GEL G-01 (16 gels, 1207 x 121 x 699, 9 kg) fits the Grande, MINI and Coaster. Net baskets: B-01D 18x24 double, B-02D 24x36 double, B-02T 24x36 triple, B-02T MOB on wheels.
- **Backstage one-cart and taco carts.**
  - G-02 Super Duz-All: 18 C-stands, 2 ladders, triple basket, 15+ flags, crates; 1,000 lb; 138.6 kg, $3,595 (2023 catalogue; dealers also say 102 and 147 kg).
  - G-02 MINI (AL), 48 x 21¼ x 64½ in, 97 kg: 7 C-stands, 8 flags, 3 crate bays.
  - G-05 Grip Junior, 45½ x 28 x 67 in, 68 kg: 9 C-stands, 5 babies, 4 apple boxes or 3 crates, drawer, triple basket; 20 in foam rear wheels + 5 in swivels; hand brake.
  - G-04 Grip Senior "Taco", 68 x 29 x 65½ in, 123 kg: 22 C-stands with heads, 6 combos, 14 apple boxes or 9 crates, drawers. Wheels: 10 in foam swivels + 16 in foam "cable crawlers" (2023 catalogue; $4,325).
  - The taco cart is the key grip's shop at the edge of set: stands built, hardware drawer, wedges, apple boxes; big offset wheels roll over cable.
- **Backstage stands, heads and fixtures.**
  - GE-19 MINI C-stand cart, 45 kg: 13 C-stands, or 8 combos, or 11 babies; 10 in offset + 8 in swivel wheels; hand brake.
  - E-02 Head Cart: 2 shelves, 20 stands, jockey box; dropped at B&H. E-02 MINI, 48 x 21¼ in, 70 kg: 16 stands.
  - SkyPanel 120/360 carts show that a fixture which becomes a rental standard gets its own cart.
- **Magliner and the conversion trade.** The Gemini was built for parcel delivery: no brakes, and the Senior has no push handle in 4-wheel mode. Backstage's "Modified" replaces the fold, adds braked pneumatics and push handles, and shortens the U-bar.
  - Frame lengths: Senior 55½ in, Junior 42¾ in, Backstage-only Mini 32¼ in. Overall width 21 in on a 12 in frame. Shelves 18 or 24 in.
  - The Junior serves camera, sound, stills and Steadicam; the Mini (Mac Pro shelf) serves DIT and video.
- **Studio Carts.** Owner Robert Guzman. Model codes are three letters + 101/102/103/104. Hardware: 1/2"-13 Junior receivers, stand brackets sold by slot count. Loads from either side to suit a truck; builds the truck racks too; lifetime warranty.
  - Stand slots are brand-specific: CMU-101, GUC-101 and MSC-101 take only American Grip and Norms stands; SAC-108 is for Avenger. Ask the owner's stand brand before drawing a stand slot.
  - CMU-101: 12 C-stands + 2 low C or 6 babies, rear bay 2 half + 1 full crate, 13 x 20 in pull-out board, 4 baby spuds, locking bar, anti-skid foot brake, $2,295. CSQ-104 Quad: 20 C-stands, $1,525. FNB-103W: a lockable rolling box for 24x36 flags.
  - MFX-101 Mini 4x4, 57 x 24 x 66½ in, 113 kg: 70 mm wider, 90 mm taller and ~50 kg heavier than the MINI, and adds mirror slots. A truck-pack cart where the MINI is a van cart.
  - FXF-101: 16+ flags, 10 cutters, 2 boards, pan 55 x 28 in.
  - MCD-101 Micro Duz-All (best seller): 10 C-stands, 3 crates, 4x4 area.
  - EDA-101 Easy Duz-All: six-wheel rocker (2 x 10 in centre + 4 x 6 in swivels), discontinued; likely the 6 in casters struggled outdoors (inference).
- **Inovativ.** 1/8 in 5052 sheet bent and welded, 6061 machined parts, own machined casters, threaded rail plates (1/4-20, 3/8-16), 50+ accessories, 5-year warranty, flat-packs tool-free in ~2 min.
  - Scout (early 2010s), then Voyager EVO/NXT (2019, 400–600 lb, 10 in height adjustment).
  - Apollo 40/52 (2018): internal mainframe, 1,200 lb, 26 in wide, doesn't fold. Motorized Apollo $12,495 (2024).
  - The complaint is price.
- **Adicam (Poland).** Folding aluminium "suitcase" carts. Standard: 1025 x 630 x 1045, folds to 175, 200 kg. Max: 250 kg. The + versions add a keyboard edge and threaded plates. Rented in Spain (La Cápsula); accused of copying Inovativ.
- **Sound carts.**
  - PSC SC-4: 18 x 20 x 46 in, 20 kg, 16 in rear pneumatics + 4 in braked casters, rack rails and boom mounts.
  - EuroCart: splits in two for small vehicles and insert cars, 16 in wheels, only 6.8 kg per shelf.
  - Boutique builders (Rastorder, DC Audio, Audio Department, SOUNDCART.audio, Cannibal Super Zuca) mostly work in 80/20 or welded aluminium. Their recurring flaw is no spares for older versions.
- **Europe.**
  - Lomart LM-FC-4x4-2 is a European G-01 MINI: 28 flags + 1 Euro crate, 65 kg, 364 kg rating, 9 in pneumatics at 30 psi, braked rear swivels, sold as G-01 MINI-compatible, £1,895–1,995 ex VAT. It is the closest precedent for a European MINI-class cart; Edo's US-crate decision stands (section 9).
  - AFZK stand cart for 5 Euroboxes: 110 x 62 x 166 cm, 50 kg, 225 mm pneumatics, €1,845.
  - No Spanish maker found. Spanish houses rent imports and generic carts (Camaleon rents Magliner Seniors and a Camagrip aluminium C-stand cart, 740 x 600 x 1370, for lifts and narrow doors; MTK Space a "Carro de Grip" package). Steelfingers (Germany) sells a 600 kg solid-rubber sandbag cart and a Euro-box set cart.
- **Independent steel makers** (history and business in `claude/film-cart-maker-encyclopedia.md` §20; construction from photos in `claude/cart-photo-analysis.md`).
  - **The Grip House** (Santa Clarita, CA; owner Kevin "Chewy" Chiu; "For grips. By grips."; also rents gear, sells flags and textiles, builds trucks). Built to order in 8–11 weeks; no stated warranty.
    - Prices on thegrip.house, 14 Nov 2026: Mini 4x4 Basic $2,900; 4x4 $3,000; 4x4 with gel and combo $3,250; C-stand $1,900; Muscle $1,900 (13 colours, +$200); 7- and 9-crate, Duzzall and G-Cart $4,250–6,000; foam fill +$300–750. The Grip Store reseller still shows older, lower prices.
    - From the photos: textured black powder. Round-tube D-loops lie in the long-side planes, about 3 in past the end. Three mouth bars are clustered in the centre, giving two narrow board slots between two wide flag bays (Edo's dividers follow this).
    - Welded flat-bar combo cradles under the end rail. A jockey box with one open side and a centre stop that splits two half-crate bays. Casters on bolted corner plates.
    - Tread-plate baskets and wedge carriers ride on their own casters and hang about 1 in clear of the floor. A light-grey drawer as the contrast colour. A rectangular metal nameplate with two fasteners on the top end rail or bottom rail.
    - The Industry Standard™ G-Cart (crate tower, upright C-stands, apple-box shelves, removable flag basket) is its own "attack cart" design.
  - **Set Carts Industry** (San Fernando, CA; brothers Oscar and Jose, welders who bought Hollywood Carts and Racks; est. 2010–11; also van, trailer, coffee and electric carts).
    - Quote only, but publishes weight, size and a "Carries:" list for every cart: 4x4 55¼ x 28 x 66½ in, 105 kg, 40 flags + 2 reflectors + 5 combos; 9-crate 48 x 28 x 51 in, 122 kg; Monster Duzall 61¼ x 28 x 68½ in, 156 kg.
    - From the photos: a smooth matte "blacked-out" finish on everything, rims included, with black tread-plate cladding on ends and drawer fronts.
    - Accessory frames bolt on: a V-frame on the 4x4 end for combos, and A-frame stand holders.
    - Flat-bar lock bars with a row of holes hang across the crate bays. The Duzall has rod-slat shelves and a slatted deck. A small black badge is centred on a rail.
  - **Custom Set Carts** (Ohio, 2020): a technician who first built for his own package; quote only; 1-year structural warranty. The path closest to Edo's.
  - **Grip Carts Co.:** 25 in narrow muscle carts; foam-filled tyres a $100–300 upgrade.
  - Crews see US steel grip carts as a near-duopoly (Backstage, Studio Carts). The independents sell on identity, not price.
- **European independents.**
  - **Hippo Carts** (Derbyshire, UK: an engineering firm offering free CAD for bespoke carts; laser-welded; its own quick-release wheel plates on Blickle pneumatics).
    - 4x4 Flag Cart £2,000: 1440 x 540 x 1613 mm, 82 kg, 375 kg rating, 40+ flags, 8 in pneumatics with foot-brake plates, about 3 weeks. That is the MINI envelope, 20 kg heavier.
    - Its photos show matte black, three bars at one end only, round-bar side rails ending in rod-loop handles, a hook-on bucket for small parts, and no jockey box.
    - Folding Cart V2 £950: two flight-case trays serve as both the shelves and the travel case, with extrusion legs and quick-click wheels.
  - **VMEP** (UK flight-case shop): the FC3 wagon on 400 mm wheels, with a steering drawbar that brakes when pushed fully back and a hexaboard deck with ball corners; £1,095; bespoke in 3–14 days.
  - **Cine Factory** (Belgium, a rental group's workshop): raw welded aluminium, mixed pneumatic and industrial casters, Euro-container towers. Kino Cart €1,950, C-Stands Trolley €1,995, Flags Cart (to 90 cm) €1,895. Its carts weigh 15–51 kg against 104–156 kg for US steel crate carts.
  - **Filmcart** (Warsaw): the SMARTONE (~€1,100) is the kind of cart Spanish dealers sell.
- **The market game** (encyclopedia §20.4–20.5).
  - **Tiers:** dealer brands; LA independents at or above them, with long lead times; regional builders; imports below; used carts $1,000–2,000.
  - **Rental:** $90/day for a crate or Duz-All cart, $30 for a flag cart; a $5,250 crate cart pays back in about 58 rental days (derived).
  - **The vehicle sets the cart.**
  - **Value levers:** crew credibility, a signature finish, colour, pneumatics as standard with foam as the option, new carts for new fixtures (SkyPanel, Astera), van and truck fit-outs, published specs, and a fast lead time.
  - **Spain:** no maker. A European MINI-class steel cart can sit in the €1,500–2,150 band if its handling and finish show.
- **Matthews Kerri Kart** (PN 377778): 27 kg, 1,000 lb, 609 x 1168 x 317 mm to the bottom shelf; TIG-welded 6061-T6 with a perforated deck and four junior receivers for risers; pneumatics on Crank-O-Vator forks, crank pedal brakes, 4 baby pins. Built to carry two sizes of C-stands, bags and a slider on one cart, and to double as a pipe-dolly base. Its idea: build the cart from the grip department's own interfaces. $1,500–2,000 by dealer.
- **Kupo** (C-stand carts, black powder coat, common in Europe): KGC-012R holds 12 C-stand kits on 2 x 10 in pneumatics and a foot that swaps for a Ø100 caster, steel basket, 3 welded baby pins, 770 x 600 x 1420, 23 kg, £696 ex VAT; KGC-010 Junior (10); KGC-020 Senior (20, 67–70 kg); KGC-030 combo cart (85 kg).
- **Folding aluminium camera carts** (Adicam, Shape WAGON 40, SmallRig MD4573, Tilta Boulder, Movcam): fold to ~170–180 mm or into a case, wheels on dovetail or quick-release mounts, threaded fences (1/4-20, 3/8-16) and baby pins.
  - Tilta Boulder (2025, $1,199): 400 kg, 46 kg, 9 in pneumatics, speed rail with height marks, Steadicam dock in the Indie Kit. Boulder XL: steel chassis, 500 kg, 96 kg, six 10 in wheels.
  - SmallRig MD4573 (crowdfunded run of 50, 2025): 250 kg, 28 kg, 8 in detachable wheels, four baby pins, ~$1,700.
  - Shape WAGON 40 (Canada): 200 kg, 52.6 kg, folds to 173 with wheels inside, ARRI anti-rotation fences, sold as AC, DIT and Grip kits.
  - ZILR ZIPR (2025): powered, 2WD/4WD, 250–350 kg, 28–32 kg, $1,499–1,999.
- **Commodity-derived carts** crews buy cheap and modify: Rock-N-Roller R12 (15.4 kg, telescoping, valve stems gouged by the frame, no-flat wheels now standard; crews add eye-bolts and rafter hooks), Wesco and B&P Liberator Magliner copies (Filmtools builds its "converted carts" on Liberators and says it sells hundreds per Magliner), wardrobe Z-racks (nesting Z bases, 1¼ in rail, 227 kg on 4 in casters).
- **Crew experience** (`claude/film-cart-maker-encyclopedia.md` §19):
  - Magliner: praised brakes and a top shelf that takes huge weight; small wheels buckle on turns, Seniors go loose after ~2 years, frame burrs cut hands. Fix: solid or no-flat rear wheels, or Backstage's 8 in front conversion (wider and heavier).
  - Inovativ: "built like a tank", heavy, pricey; tie-down knobs scratch the coating.
  - Adicam: sturdy but finicky to fold.
  - Backstage and Studio Carts: no first-hand flaw reports in public forums.
  - DIY builders' rules: 28.5 in is too wide indoors; no big fixed wheels with tiny hard casters; clip stand retainers break on rentals; plan where spare arms and heads go.
- **Industry flaws and who solved them:**
  - Flats: Backstage sells tyres, tubes and foam by part number; MSE fits foam as standard.
  - Too wide for doors: Minis at 540; Studio Carts CSU-103 "fits standard doorways"; Coasters for vans.
  - Stand clips lose grip: slotted brackets with stops, welded pins.
  - Adjustable shelves nobody adjusts: fixed shelves.
  - Heavy AV-era carts: aluminium (ASC, PSC).
  - Low shelf ratings: Apollo's mainframe.
  - Boutique carts without spares: PSC compatibility, Backstage part numbers.
  - Dealer spec conflicts: one canonical spec sheet.
  - Wheels are the failure point across makers (flats, valve stems, buckling casters, bearings), not frames: judge a cart first by its wheel package (diameter, tyre type, bearings, brake), and expect crews to fit foam-filled or solid tyres.
- **Gaps crews still have:** a metric, Euro-box 4x4 cart built in southern Europe; consistent spec sheets (empty weight, tyre pressure, per-shelf ratings); flat-proof wheels that don't flat-spot; protected cradles for Steadicam and gimbal rigs; knock-down steel grip carts.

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
Sources: `claude/film-gear-reference.md` (§2.1a holds the 8 Nov 2026 detail pass on flags, frames, crates and apple boxes, with per-maker sizes, pin lengths and weights). Measure real items before freezing a fit: makers differ and dealer data is often wrong. Europe sells US frames under metric names (18x24 = "45x60", 4x4 = "120x120"), and European makers really build the 4x4 at 1200 (Kupo, Avenger), not 1219.

| Item | Size mm [in] | Weight | How it rides |
|---|---|---|---|
| 4x4 flag, net, silk, floppy | Frame 1219 sq [48] US; 1200 in Europe (Kupo, Avenger "120x120"). 3/8 in (9.5–10) pin at the **middle of one side** on 4x4s (seen on a photo of a loaded cart, 9 Nov 2026; the "corner pin" of the 8 Nov pass was wrong; smaller flags not checked) on Matthews, Kupo, Avenger; 16 mm on Doughty flat-bar aluminium. Pin adds 180–216 (Kupo 1416 overall on a 1200 frame). 10 thick bare, 12–13 dressed. | Kupo bare frame 0.73; Avenger single scrim 2.0; dressed ~3; floppy 2.8–3.2 kg (opens to 4x8) | On edge in slotted bays, pin toward the mouth, at mid-height, ~12.5–13 per piece (14 per 178 bay). Floppies take 2–3x that. |
| 24x36 "2x3" | 610 x 914; 1065–1092 with pin (pin 150–178), 12–12.7 thick. Open-end versions leave one side unframed so it casts no shadow. | 0.8–1.2 kg | Net basket, 17 per basket (~16 each) |
| 18x24 / 12x18 / 30x36 / 36x36 / 40x40 | 457 x 610 (Kupo 804 long with pin) / 305 x 457 (Avenger 638 with pin) / 762 x 914 / 914 sq floppy, opens to 914 x 1829 / 1016 sq (Matthews line made for hatchbacks) | 0.55 bare, 0.85 solid / 0.65 / ~1.3 / 3.2 floppy / — | 18x24 basket or side box. 30x36 needs a bay ≥790 tall. |
| Cutters 10x42 / 18x48 / 24x72; 4x8 floppy | 254 x 1067 / 457 x 1219 / 610 x 1829; 1219 x 2438, all plus pin | 0.9–3 kg; 4x8 ~5–6 kg | 10x42 fits a Mini bay; 18x48 is marginal. 24x72 and 4x8 need a full-length rack, a bag or the truck wall. |
| Dots and fingers | Dots Ø76 / 152 / 254 [3 / 6 / 10 in]; fingers 51 x 305 and 102 x 356 [2x12, 4x14]; spring-steel frames, each on a 3/8 in pin | Kit of 18 dots and 12 fingers: 2.7 kg in a pouch | Pouch in a crate or ditty drawer |
| Gel frames | 18x24 and 24x36 flat "knife-blade" frames (Matthews) or flat aluminium (Modern), gel taped on; open frames 18x24 / 24x36 / 4x4 double as gel frames | — | Flat frames are thinner than flags; they ride in the same baskets and bays |
| 42x42 board (reflector, mirror) | 1067 sq; yoke pin 1 1/8 in; mirror 19 thick | Honeycomb 11; mirror 17–21.4 kg | 42–44 slots, yoke off |
| Overhead frames, rags | 6x6 = four 1829 sticks of 1 in square. 8x8 and up snap apart (box 2096 x 241 x 127, 12.9 kg). 12x12 and 20x20 are built from speed rail. | 6x6 ~5; 12x12 pipe ~20 kg | Sticks in 1.9–2.1 m bags on the truck wall; rags in bags, one per rag |
| C-stand 40 in / 20 in | Collapsed 1350 [53] / 760; base ~700 across | 7.2 kg with head and arm / 6 kg | Upright in holder and guide slots, legs folded, head and arm on. Slots are brand-specific (Matthews 28 mm). |
| Combo / Mombo / overheads / baby | Collapsed 1380–1440 / 1890 / 1450–2130 / 1220 | 13–14 / 22 / 16–20 / 6 kg | The long ones lie flat, ride their own wheel sets or a stand cart; never upright on a van-height cart |
| Sandbags | 15/20/25/35 lb = 6.8/9.1/11.3/15.9 kg; EU 10/15 kg | — | Lowest, strongest deck, or saddled over a rail. A 10-ton carries 703 kg of them. |
| Apple boxes | Full 508 x 305 x 203 [20 x 12 x 8]; half / quarter / pancake 102 / 51 / 25 on the same footprint (EU 50 x 30 x 20 cm) | Full 4.3 kg (Matthews); set of four 11.3 kg | **Not crate-sized:** 25 longer, 25 narrower and 76 lower than a milk crate, so they share a bay only if it is ~515 x 340. Apple-box carts in big packages |
| Crates | Grip milk crate 483 x 330 x 279 [19 x 13 x 11], 24 qt, 2.0 kg; half ("school") crate 483 x 330 x 168 [6 5/8], 1.8 kg. Not the 330 x 330 x 279 square dairy crate. Real crates vary ±10 (Advantage 472 x 318 x 272). Euro 600x400 (594 x 396) and 400x300 (396 x 297), 147.5 / 280 / 319 tall, rated 35 kg | Loaded crate 30–45 kg | Wedges, shims, cribbing and clamps travel in crates |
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
- **Bay length** = the longest frame + ~50 for hands and wear: 1219 + 51 = the MINI's 1270 clear between posts. Pins (180–216, at mid-side on 4x4s) face the open end and stand ~80–140 out of the mouth at mid-height with the flag pushed back (the whole pin, 180–216, if the flag has slid forward to the mouth), so count them in the loaded length for lift and van checks, and keep anything across the mouth clear of that level.
- **Slot pitch:** ~13 per flag or net, 38 per floppy, 42–44 per board.
- **Rail heights:** simple fractions of the flag (1/2 and 2/3).
- **Deck rating** comes from cable and sandbags, not flags.
- **Bays and slots fit real gear:** crate bays to the real crate + 5–10; stand slots to the owner's brand.

## 5. Engineering rules of thumb
Sources and worked examples: `claude/cart-engineering-basics.md`; European casters, vans, lifts and norms: `claude/film-cart-skill-knowledge-gaps.md`. The example cart is a 4x4 cart at 220 kg loaded, centre of gravity (CoG) 0.75 m up, track 0.444, wheelbase 1.02, 250 mm wheels. Numbers marked derived are calculations, not tests. Edo's Issue 01 casters are Alex 260 x 85 pneumatics (section 9), close to the 250 mm pneumatic examples.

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
- **What makers' photos show** (`claude/cart-photo-analysis.md` §7; read a maker's photo before drawing the same feature).
  - Casters sit on plates bolted under the deck corners, with the bolt heads visible; no independent welds a caster on.
  - Round-tube D-loops are universal; only their plane changes: in the side planes past the end (Grip House), in the end plane (Backstage), or as a rod loop at the end of the side rail (Hippo).
  - Divider layouts: three bars at one end only (Backstage MINI, Hippo) or clustered in the centre to make board slots (Grip House). Say which on the sheet.
  - Tread plate is cladding for baskets, ends and drawer fronts, never structure.
  - Removable modules ride on their own casters and hang about 25 mm clear of the floor when hooked on.
  - Every maker marks the cart on a rail: a plate, a badge or a riveted roundel.
  - Finishes come in three families: textured hammertone, smooth matte black, raw aluminium. Colour is sold as an option.
  - Accessory frames are bolted on (Set Carts) or welded (Grip House cradles). On Edo's cart nothing is welded for an accessory.
  - No photographed 4x4 cart has a hinged gate across the mouth: the independents leave it open. Backstage's retention is a removable chrome rod with a knob through the end posts at about lower-rail height (MINI 10) and the Coasters' top end bar that pivots on one post cap and latches on the other. These are the nearest precedents for Edo's swing-down retaining bar (section 9); its magnet keeper has no maker precedent.
  - Fixture carts close up and lock. LED carts (Grip House Vortex, SkyPanel 360 and Astera; Set Carts S360 Cruiser) are boxes with tread-plate panels screwed to the frame, slide rails inside, and removable flat-bar locking bars on keyholes or sliding doors across the open face. Retention appears once the load is a fragile fixture.
  - Dual-wheel casters (two tyres per caster) go under the heavy end of fixture and tool-chest carts (Grip House Astera, Set Carts 7 Crate Deluxe and 12 in on the S360 Cruiser).
  - Deluxe carts borrow truck-toolbox hardware: flush stainless paddle latches, tread-plate drawer fronts, full-extension ball-bearing slides.
  - Hippo (UK) builds crate carts narrow (430 mm) and heavy (130–135 kg) on 25 L crates, with padlockable vertical lock bars on every bay.
- **Proportions across 4x4 carts** (`claude/cart-design-patterns.md` §4).
  - Two width classes: van/mini carts 540–560 wide at height/width ≈ 2.95–3.15 (Backstage MINI, Hippo, Grip House Mini), truck carts 610–711 at ≈ 2.4–2.8.
  - A 540-wide cart taller than ~1760 is outside every maker's practice: check lateral stability.
  - 8 in wheels only on 540-wide carts up to ~1615 tall; taller or wider carts run 9–10 in, and a jockey box comes with 10 in.
  - Steel 4x4 tare is 0.17–0.22 of the rating.
  - Rails sit at about ½ and ⅔ of the flag (Backstage MINI).
  - Top pans are 25–51 deep.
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
3. Every feature names its pattern ID (`claude/cart-design-patterns.md`), maker precedent and hardware, or is marked GAP with a crew complaint behind it. The reference images were opened for any new or changed detail.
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
17. Thin-wall joints checked by failure mode (section 10): no small bar loaded in bending from mid-face; caster, handle and pin loads spread into side walls.
18. Toleranced slots carry a spacer-in-the-joint welding note (~0.8 mm shrinkage per transverse fillet).
19. Service written where the user sees it: tyre pressure, torques, shelf limits; caster rig rating known; spares listed.
20. First-article test written with pass criteria: static 1.25x for 30 min, tilt, 20 mm bar at walking pace, laden roll, caster drop.

## 9. Edo's cart (FILM CARTS project): rules and current state

### Working rules (Edo's; they override everything above)
1. **Replica first.** The cart is the Backstage G-01 MINI plus only the deviations Edo chose, each marked E (client requirement) on the drawings. As of 11 Nov 2026 (still Issue 01, not sent):
   - Dividers on the Grip House pattern: three 16x16 mouth bars, plus one mid bar per divider line at upper-rail height running to the upper far crossbar; no floor or top strips.
   - No lip at the mouth (Edo, 11 Nov): the tray floor ends flush with the push face, as on the original. The 25 stopper of 3 Nov is gone.
   - A swing-down retaining bar across the mouth (Edo, 8 Nov): flat 25x12 on edge, bolted pivot at post A, keeper with a magnet at post B, parked on a magnet when open. It is the only thing that holds the load in.
   - Crossbars in line (Edo, 11 Nov, picked from pictures): lower side rails and lower back bar at the closed retaining bar's height, 543.5 above the floor (the original's are at 608); upper back bar 50 tall, centred on the upper side rails.
   - No basket-hook tabs on the upper far crossbar.
   - Side rails in 25x25x1.5 tube, flush with the posts (the original uses flat bar).
   - Grip House-style tall loop handles: Ø25x2, R45, 380 tall x 76 reach.
   - A gel shelf under the top pan: one layer of rolls lengthwise on a perforated 5754 base, open level mouth, Edo's own cord across it. The pan frame sits 90 above the cage frame.
   - An aluminium top pan (5754, 2 mm), riveted after coating.
   - A removable under-floor box for two US half milk crates, on 5 lanyarded star knobs.
   - 260 mm pneumatic casters (Edo, 6 Nov). Set-up B (200 mm, no box) is dropped.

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

### Our cart at Issue 01 (state of 11 Nov 2026)
- **Size, weight, cost:**
  - Overall 1401 x 546 x 1733 to the pan lip (1403 long with a swivel trailed back); loaded, the flag pins are the front: about 1410–1445 long with the flags pushed back against the back bars, about 1505–1545 with them forward against the retaining bar (estimate, catalogue pins 178–216).
  - ≈86.2 kg rolling. Steel 62.7, aluminium 6.35, casters 15.4 (rigid estimated), fasteners 0.6, powder 1.2. The original is 63.2 kg; the difference is the crate box 8.0, the gel shelf ~7, the pneumatics ~6, the divider mid bars 2.5 and the retaining bar 1.3.
  - ≈€972 incl. VAT for material, bought parts and powder; labour excluded (≈38.5 h for one cart).
- **Sections:**
  - 25x25x1.5 S235JRH for frame, under-frame, rails, cage and pan longs.
  - 16x16x1.5 dividers: bays 179, slots 42 +1/−0 (the slot is toleranced; the bays are the remainder). The mouth bars D1 stand 2 behind the push face (x 2–18): the retaining bar swings 1 in front of the posts and would rub flush bars. Mid bars D2 1297 long at z 837–853.
  - Rails (model z; floor top is z 27): lower side rails and lower back bar 25x5 at z 570.5–595.5; upper side rails z 837–862; upper back bar 50x5 at z 824.5–874.5, the mid bars welded all round to it.
  - Tray: 50 walls on both long sides and the far end, flush and open at the push end (3 bends). Push edge flush 0/−1, seams 15 at 100 c/c ground flush.
  - D1 foot: fillets on the two sides and the back, left as welded; in front one short bead on the push face joining bar foot, floor edge and end tube, ground flush.
  - Retaining bar H2: flat 25x12, closed at z 570.5–595.5, 1 in front of the push posts. 4x4 pins (z 627–641) pass 26 or more above it. It is a leaning-load stop (750 N at mid-span: 161 MPa), not an impact stop: seat the load against it before a mouth-down ramp.
  - Tube ends closed with caps K1 (25x25, x 8) and K2 (16x16, x 5); they are solids in the STEP (70 named parts).
  - Caster bars 175x6, let into the under-frame flush underneath, with DIN 929 M8 weld nuts on top (Ø10.6 pilots, holes 140 x 105).
  - DC01 sheet: tray 2.0, crate box 1.5, gel far plate 1.5 Z-folded.
  - Gel base: perforated EN AW-5754 1.5 on three 15x5 bed bars.
- **Gel shelf:** bed 1583 AGL, pan floor 1685, 100 clear: rolls to Ø90. The thickest real items are Ø64 rolls and an 89 box ≤1290 long.
- **Casters:**
  - Ruedas Alex 260 x 85 pneumatic, 4-ply, metal rim, 200 kg each, 294 tall: braked swivel 4-0926 at the push end, rigid 4-0925 at the far end. The brake locks the wheel only.
  - Plates 175 x 140 on 140 x 105 holes, M8x25 8.8 with wedge-lock washers, 22 N·m. Track 406, 1078 between pivots; laden it tips sideways at about 14°.
  - Set B was dropped on 6 Nov; it can come back on adapter plates.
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
- **Van:** Edo's Sprinter (high roof, rear door 1840) with a 3.0 m Wakü ramp rated 400 daN. About 100 to spare while tilting over the sill, with the crates off the pan first. One person on the ramp at a time: the laden cart (247–277 kg) plus one person is inside the 400 daN, two people is over.
- **Rating and use:** rated payload 250 kg (frame-limited) on the drawings; no label plate. Weight reference: Backstage's 63 kg plus the additions; state every delta. Owner use limits (kept in the design record, off the shop drawings since Issue 01): pan ≤10 kg of light gear, both bays loaded, lash round the posts above the upper rail, one person on the ramp, retaining bar closed and the load seated against it on slopes.
- **Decided:** no drain holes; the bungee holes stay (5 Nov).
- **Open items (Edo's call):**
  - Board slots: a Lightbridge C-100 (frame ~50, 110 x 110 x 9 cm in its bag) does not fit the 42 slots. Keep 42 for mirrors and carry C-100s in the flag bays (a bagged one displaces 8 flags), or widen the slots. Asked 9 Nov.
  - Weight: leave at 86 kg or study a lighter tray and caster pads. Asked 9 Nov.
  - To measure: a C-100 in its bag; the bought casters' plate thickness, the rigid's weight and both prices; the van sill; Edo's half crates (≤167 tall).
  - The quote emails are drafted and not sent.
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
  - Model z 0 is the under-frame underside; ground is 294 below. x 0 is the push face (the mouth), y 0 is side A.
- **Package pipeline:** `/home/claude/cart/production_rev01/`.
  - `bom.py`: single source for the cut list, sheet parts, bought parts, weights and document register.
  - Part sheets, `ga_sheet.py`, `cutlist_sheet.py`, `details_sheet.py`.
  - `flats.py` (DXF) and `flats_sheet.py`.
  - `merge_set.py`: title strip and frame.
  - `fab_notes.py`, `inspection.py`, `make_xlsx.py`, `export_step.py`.
  - `renders.py`: runs on every build, so the sheet 1 picture is never stale.
  - `es_text.py`: the Spanish layer. It looks up exact English strings in `es_dict.json`, logs misses to `es_missing.jsonl`, and `tr/automap.py` reuses translations whose only change is a number.
  - `caps.py`: the 13 tube-end caps as solids, for the STEP and the explorer.
  - `regen01.sh`: the full rebuild (about 8 minutes; run it in the background), with the overlap and clash audits and the shop-file hygiene scan in `tools/`. It must end with "missing translations: 0", "HITS 0", 0 overlaps and 0 clashes.
- **3D explorer** (internal, never to the shops): `/home/claude/cart/viewer/build.sh` writes `flag-cart-explorer.html` from the current model; it is published as the artifact "4x4 Flag Cart Explorer". Rebuild and republish it after any model change.
- **If the workspace is gone:** the design record is project doc `claude/cart-design-review-revP.md` (the name is historical; it holds the whole record), and the package summary is `claude/production-package-rev01.md`.
- **Cold checks.** Every change gets a cold check by an independent agent. Typical catches:
  - hand-written numbers left stale (compute them from the model instead);
  - pictures older than the model;
  - labels colliding after a dimension shrinks;
  - welds that can't be reached;
  - tolerance chains toleranced twice;
  - shop text that reveals provenance;
  - a long line in an English source string: the Spanish block is wrapped to the longest English line, so it widens until text clips at the page edge (wrap long notes at the source);
  - one weld described three ways on three documents: fix the wording once and grep every document for the old one.

## 10. What 25 years teach: how carts fail, get tested and get lifted
Sources and derivations: `claude/cart-field-knowledge.md` (13 Nov 2026). On Edo's replica these are checks and process notes; design changes stay his call (section 9).

**Thin-wall joints (1.5 mm tube)**
- The codes stop above this wall: EN 1993-1-8 hollow-section joint rules need ≥2.5 mm (2024 edition: 3 mm), its weld rules ≥4 mm. Every joint number on a 25x25x1.5 cart is indicative; the first-article test is the proof.
- The joint fails, not the member (S235, characteristic, derived):
  - 16x16 bar onto the face of 25x25x1.5: 5.4 kN axial, 50 N·m bending, about half the bar's own ~110 N·m. A 250 N yank 0.2 m up a free bar reaches it.
  - 20x20 onto 25x25: 9.0 kN, 96 N·m.
  - 25 onto 25 flush (the side walls carry it): 22.9 kN, 186 N·m, two thirds of the tube's 276. One tube size everywhere is strong for a reason.
- The weld is rarely the weak link: a = 1.5 carries ~310 N/mm (fvw,d ≈ 208 MPa), so a 16x16 bar welded all round holds ~20 kN. Don't upsize welds. Tie the far end of small bars, or land loads on a side wall, a corner line, a sleeve or a doubler.

**Fatigue**
- Drops start cracks (4.7 g for 50 mm on pneumatics); van vibration (0.40–0.70 Grms, peaks 1.2–2.1 g) and floor joints grow them.
- The IIW and CIDECT fatigue guides stop at 4 mm. Thin tube welded to plate tests better than the code curves; thin tube to tube tests worse. Undercut costs thin walls more life.
- Cracks start at caster-mount weld toes, handle roots, mid-face tabs and pins, stitch ends, weld stops at tube corners, and undercut toes.
- Repair: grind out, drill the crack tip Ø3–4, weld, and add the missing load path. A crack that returns is a design problem; three repairs in one place is a redesign.

**Casters in service**
- Pressure is the rating: the printed capacity holds only at the sidewall pressure. 20 % low costs ~25 % of capacity and ~15–20 % more push; tyres lose 1–3 psi a month. Same-size 260 mm 3.00-4 4-ply wheels are sold at 120–200 kg: rate from the exact datasheet.
- A caster is rated at the lower of its wheel and its rig.
- Distributor factors: 1.5 on smooth floors, 2.0 over seams and thresholds, 2.5 for truck-deck transfers. Film carts sit at the top of S.
- Failures: pinch flats, sheared valve stems, rims cracking at the bead in the cold, ozone-cracked sidewalls. Inspect tyres from 5 years, replace by ~10, store out of the sun, don't park a cart for months on its tyres.
- Foam fill: ~10–15 % firmer, +1–2 kg per 10 in wheel, +30–60 % cost, no capacity loss when the air would have gone.
- Service: inspect every 6 months; re-torque at 30 days, 6 months, then yearly. A swivel must turn freely through 360°. Retire a caster at >0.8 mm raceway play, and never re-torque a loose kingpin: retire the caster. Grease open bearings and raceways (NLGI 2) every 3–6 months, monthly or after each wash in salt or dirt; never sealed bearings.
- Sand: balloon wheels at 0.14–0.28 bar (Wheeleez 49 x 23 cm, 120 kg each) on a separate dolly, or ground boards.

**Testing the first article**
- ISO 22915-16 (pedestrian-propelled trucks, platform trucks included), castors in their least stable position:
  - Dynamic: unladen, pushed at 1 m/s at the lower platform into a 20 mm bar, pushed and pulled: it must not tip.
  - Tilt table, longitudinal / lateral: unladen 36 / 23 %; rated load on the top surface 18 / 18 %; rated load spread over all surfaces 27 / 23 % (18 % = 10.2°, 23 % = 13.0°, 27 % = 15.1°, 36 % = 19.8°). The top-shelf case is why carts publish per-shelf limits.
- Static overload as practised: 1.25x rated, 30 min, measured before, during and after; no permanent set; welds inspected (tail-lift commissioning, Hamilton).
- One-off protocol: measure and weigh; static 1.25x for 30 min; tilt on blocks to the computed angle −2° with a catch strap; 20 mm bar at walking pace both ways; a 1 km laden route, then re-torque; one caster off 50 mm ten times; record everything.

**Lifting onto and off the cart**
- NIOSH RWL = 23 kg x 25/H x (1 − 0.003|V − 75|) x (0.82 + 4.5/D) x (1 − 0.0032A) x FM x CM, in cm; zero above 175. INSST (Spain): 25 kg ideal, 15 kg for most people, 7 kg above the shoulder and away from the body; a deposit height over 175 cm is excessive.
- A crate lifted onto a pan at 1.65–1.70 m: RWL ≈ 7 kg (6.4 with a twist). Top pans carry soft goods.
- A 42x42 board out of a slot: RWL ≈ 15 kg. An 11 kg honeycomb is fine; a 21 kg glass mirror is LI 1.4.
- Heavy items low and near the working face; nothing heavy above 1.5 m; nothing deposited above 1.75 m.

**Shop floor**
- Weld shrinkage (TWI): ~0.8 mm per transverse fillet (more on 1.5 wall), ~0.8 mm per 3 m along a fillet. A slot welded on both bars can lose ~1.6: weld toleranced slots with a spacer in them (slot + 0.5) and gauge them cold.
- Fixture tables: a Siegmund System 16 (Ø16 holes, 50 mm grid) clamps a cart frame square; a dedicated jig pays from about three identical carts.
- Torque, 8.8, μ 0.14: M6 10–11, M8 24–27, M10 48–54, M12 83–91 N·m. Hot-dip galvanised threads +25 %; into aluminium 50–60 %. Write torques on the drawing and the owner card, and witness-mark.

**Environment**
- ISO 12944-2, first-year loss of bare steel: C3 25–50 µm, C4 50–80, C5 80–200. Beach days are C4–C5 on a C3 coating: rinse with fresh water, dry, lubricate the swivels, touch up chips the same week.

**Selling carts (not legal advice)**
- GPSR (EU) 2023/988 covers consumer products, and professional products that migrate to consumers.
- The new Product Liability Directive (EU) 2024/2853 applies to products placed on the market after 9 Dec 2026: personal injury always; property damage except property used only professionally.
- The Machinery Regulation doesn't apply to hand-pushed carts.
- Keep a test record, a rating plate with per-shelf limits, an owner card and a serial per cart.

**Veteran red flags:** a small bar loaded in bending from mid-face; a weld upsized to fix a thin wall; a caster rated from its family, not its datasheet, or an unrated rig; no tyre pressure stated; a top shelf above the shoulders with no limit; a toleranced slot with no spacer note; mixed casters; unvented tubes; stitch welds on vibrating or caster-carrying members; a loose kingpin re-torqued; brakes as restraint; an untested stability claim; a crack welded twice; tyres over ~10 years old; stainless or galvanised hardware at the black-steel torque.

## 11. Designing for Europe and inventing new carts
Sources: `claude/euro-american-cart-brief.md` (targets, collisions, method, concept seeds), `claude/cart-design-patterns.md` (modules and variants), `claude/film-cart-skill-knowledge-gaps.md` (vans, lifts, doors). On Edo's replica, section 9 rules; this section is for new carts.

**Keep from the US carts:**
- Welded square steel where the cart gets hit; bolted wear parts on a spares list.
- One home per item: slots, crate bays, jockey box, gel pan.
- Pneumatics standard and foam as the option; 2 rigid + 2 total-lock swivels on bolted plates.
- Industry interfaces: 5/8 in pins, 1⅛ in receivers, hang-over rails, the crate module.
- An open working face; a finish and a badge crews recognise.

**Europe's hard limits** (check every concept at its loaded overall size: handles, pins and catches included):
- **Height ≤ 1,600** for any 3.5 t van with a standard-height rear door. Up to ~1,750 suits only high-roof vans (Sprinter 1,927, Crafter high 1,840, Transit H3 1,987).
- **Length ≤ 1,395** for EN 81-70 Type 2 lifts (1,100 x 1,400). **≤ ~1,265–1,295** for Type 1 (1,000 x 1,300) and Spain's CTE small accessible car (1.00 x 1.30). Turning doesn't help, and 320 kg retrofit lifts take no cart.
- **Width ≤ 560,** 540 preferred: passes 725 leaves, marginal at 625. Van doors never bind.
- **Weight:** cart + load + one grip within a 450 / 630 kg lift; EN 1757 push forces; INSST lifting limits (nothing heavy above 1.5 m). Beat the steel Minis' 62–82 kg; a 4x4 target of ≤ 50–55 kg *(inference)*.
- **Modules:** Euro containers 600 x 400 and 400 x 300 alongside US crates. 4x4 frames are 1,200 in Europe and 1,219 in the US, with pins of 180–216 at mid-side.

**The seven collisions and their resolutions:**
1. **Capacity against footprint.** A 4x4 with its pin pointing along the cart is 1,380–1,435 long, so Type 2 lifts are at the limit and Type 1 is impossible. Ways out: pins down into a floor channel, or up on a low deck; handles inside the footprint.
2. **Strength against weight.** A hybrid: steel chassis and side ladders where hits and caster loads enter; aluminium pans, shelves and top, fixed after coating.
3. **Welded toughness against shipping.** Welded sub-assemblies joined by captive bolts, shipped flat, assembled once. No maker sells a knock-down steel grip cart (a gap).
4. **One cart per job against one van.** One chassis with swappable bodies on frozen interfaces (crate module, hook bar, pins, hole grid, caster pattern).
5. **US crates against Euro containers.** Euro bays with drop-in US-crate adapters, or one body per market.
6. **Open access against security.** A pivoting bar, a removable rod or padlockable lock bars: retention that costs no loading speed.
7. **Big wheels against the height and length budget.** 8–9 in pneumatics as standard, with quick-release plates to swap to 10 in for location (Hippo precedent); a jockey box only on 10 in.

**How to invent:**
1. Write the brief with numbers: envelope (van, lift type, door), payload, tare, cost, market.
2. Name which collisions the brief hits.
3. Build a morphological chart: the 8 modules against the pattern variants plus European and new variants. Pick 3–5 concepts, at least one with a new variant.
4. Model each concept parametrically and check it by numbers: vans, lifts, doors, tilt, tare, ramp push.
5. Run a Pugh matrix against the Backstage MINI, Hippo 4x4 and Lomart LM-FC-4x4-2 (or the same-job Cine Factory cart). A concept advances only if it beats them on a stated number and loses nowhere critical.
6. Build a 1:1 mock-up first: a cardboard bay with real flags, the footprint taped in a real lift car, doors and the van.
7. Field-test with a crew, then file the photos and lessons into the pattern library.

Every new feature names the collision it resolves and the number it improves. Untested ideas stay marked as concepts. Copy functions, never a maker's look or name.

**Concept seeds** (*inference*, Edo chooses):
- A lift-sized 4x4 (≤ 1,295 x 560 x 1,600).
- One chassis with three bodies.
- Flat-pack steel.
- A dual-crate set cart.
- A light hybrid Mini at ≤ 50–55 kg.
- Quick-change 8/10 in wheels.

Open first: own use or a product line (cost, legal file, warranty); the lift and door classes at his real locations; Euro or US crates in his departments; his flag sizes and pin lengths.