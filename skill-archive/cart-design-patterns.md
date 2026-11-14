# Cart design patterns: what the photos teach, organised by problem

Built 14 Nov 2026 from the photo passes (`claude/film-cart-design-language.md` §11, `claude/cart-photo-analysis.md`), the 2023 Backstage catalogue (`claude/backstage-catalog-digest.md`) and the maker encyclopedia. `cart-photo-analysis.md` is filed by maker; this doc is filed by **design problem**.

**How to use it:**
1. Before drawing a feature, find its pattern ID here and pick a variant (or mark GAP).
2. Open the variant's reference images (section 5), at most four per decision, before you draw.
3. Write the pattern ID on the sheet.

Evidence is marked: catalogue or maker page (source named), photo (read in the browser), "by scale" (measured off a photo against a known part, ±10%), or *inference*.

## 0. The learning loop (how pictures become knowledge)
1. **Capture.**
   - Makers' photos: open them in the desktop app's browser and read them at full resolution, cropped to the detail.
   - Edo's photos from sets, rental houses and trucks: sent in chat. To keep them, Edo adds them to the FILM CARTS project files, named `photo_<maker>_<model>_<view>_<yyyymmdd>.jpg`. A photo sent only in chat stays in that chat.
2. **Read** each cart with the 12-line protocol in `claude/cart-photo-analysis.md` §1.
3. **File** in two places:
   - The cart in `cart-photo-analysis.md` (by maker).
   - Each detail here (by problem): add the maker to its variant, the image reference to section 5, and any number to the proportions in section 4.
4. **Distil.** When a variant gains or loses makers, or a new number moves a range, propose the skill change.
5. **Recall.** When a design touches a pattern, open its reference images before drawing: maker links in the browser, Edo's files with `project_read`. The written rule is the summary, and the picture settles the detail.

Makers' photos stay as links, never as copies in the project. Diagrams in our documents are our own line drawings of a pattern, never traces of a maker's photo.

## 1. The design grammar: every cart is built from eight modules
| Module | What it is | Typical choices |
|---|---|---|
| M1 Chassis | base frame, deck, wheels, brakes | 2 rigid + 2 braked swivel on bolted plates; 8–12 in pneumatic |
| M2 Body | posts, rails, panels | 4 corner posts, 2 rails per long side; panels on closed carts |
| M3 Load interfaces | what locates the gear | divider bars, floor strips, bays, runners, shelves, pins, cradles, drawers |
| M4 Retention | what stops gear leaving | open, rod, pivot bar, lock bars, doors, lids |
| M5 Handling | how people move it | D-loops, pull bar, T-grips, drawbar, step |
| M6 Add-ons | hung or bolted extras | net baskets, gel racks, combo cradles, buckets, wheeled modules |
| M7 Under-deck | between the axles | jockey box, open tray, drawer, step, none |
| M8 Identity | finish and marking | hammertone, matte black, raw aluminium; colour option; badge on a rail |

**Recipes** (which modules each cart type uses; variants in section 2):
- **4x4 flag cart:**
  - M1: 2+2 wheels, 8 in on minis, 10 in on full size.
  - M2: corner posts and 2 rails per long side.
  - M3: divider bars and floor strips or channels.
  - M4: open.
  - M5: D-loops at the push end; a pull bar on full-size carts.
  - M6: net basket, gel rack, combo bracket.
  - M7: jockey box only with 10 in wheels.
  - Top pan 1–2 in deep.
- **Crate cart (4–9 crates):** solid back panel; bays with angle runners or slatted floors; lock bars or panels; jockey box; top work surface or rear gel rack.
- **Duz-All / attack cart:** crate column + apple-box shelves + upright C-stand bay + flag basket as a wheeled module; hooks and pins for arms and heads; tall push handle.
- **C-stand cart:** a two-wheel hand truck with a foot and head pins (Grip House, Kupo, Cine Factory), or four wheels with slot brackets (Studio Carts, Backstage GE-19).
- **Muscle cart:** a platform with turned-up sides, a tall back panel, and uprights ending in T-grips; four pneumatics.
- **Fixture (LED) cart:** a closed box with tread-plate panels, slide rails inside, locking bars or doors, dual-wheel casters at the heavy end, sometimes a step and a distribution panel.
- Camera, DIT and sound carts are a separate family (folding aluminium): see the encyclopedia.

## 2. Patterns: problem, variants, who, why

**P-WHL-01 Wheel layout and mounting**
- (a) 2 rigid + 2 braked swivel on plates bolted under the deck corners, bolt heads visible from above: every steel maker in the photos.
- (b) 2 big offset wheels + 2 small swivels: Backstage Coasters and Grip Junior, Grip House Old School Grip Carrier (about 16 in by scale).
- (c) Dual-wheel casters (two tyres per caster) at the heavy end: Grip House Astera, Set Carts 7 Crate Deluxe, S360 Cruiser (12 in).
- (d) Two-wheel hand truck with a foot: C-stand carts.
- (e) Six wheels: Backstage option, Studio Carts EDA-101 (discontinued).
- (f) Wagon with a steering drawbar: VMEP FC3.
- **Why:** bolted plates because tyres and casters are wear items. Big wheels for cable and rough ground. Duals spread fixture weight *(inference)*.
- **Edo:** (a), 260 mm Alex pneumatics.

**P-BRK-01 Brakes**
- (a) Side lever on the swivel fork: Grip House Mini.
- (b) Total-lock swivels: Set Carts.
- (c) Pedal box with an anti-skid plate between the push swivels: Studio Carts.
- (d) A rod linking the push-end casters ("foot-pump brake"): Grip House 9 Crate, SkyPanel, Kino.
- (e) Hand brake on big offset wheels: Backstage Grip Junior and Senior.
- (f) Drawbar pushed fully back: VMEP.
- **Why:** one-foot operation at the push end. A linkage locks both casters with one press.

**P-DIV-01 Divider layout on a 4x4 cart**
- (a) Three bars floor to top at the push end only, with floor strips running the length: Backstage MINI, Hippo 4x4.
- (b) Three bars clustered in the centre, making two narrow board slots between two wide flag bays: Grip House Mini and gel cart.
- (c) Formed channels running the full length of the floor: Set Carts 4x4.
- (d) Slots with mid posts, 4 flag + 2 reflector slots: Studio Carts MFX-101.
- **Why:** (a) keeps the cart light and open; (b) gives shiny boards and mirrors their own slot; (c) and (d) locate the flags along the whole length.
- **Edo:** (b), with three 16x16 mouth bars plus mid bars to the far crossbar.

**P-RET-01 Retention at the 4x4 mouth**
- (a) Open: Backstage MINI and Grande, Studio Carts, Grip House, Hippo, Set Carts.
- (b) A removable chrome rod with a knob, pushed through the end posts at about lower-rail height: Backstage MINI 10 (catalogue photo).
- (c) A top end bar that pivots on one corner-post cap and latches on the other: Backstage Coasters' "Door Swing Bracket" (catalogue).
- (d) A loose drop-in lock bar: Modern Studio ("no actual lock").
- **Why:** flags are held by slot fit and the side rails, and the cart is strapped in the truck. Retention costs loading speed.
- **Edo (8 Nov):** a swing-down retaining bar, close to (c). It is flat 25x12 on edge, closed at lower-rail height (543.5 above the floor), on a bolted pivot at post A with a magnet keeper at post B, and parks on a magnet when open. The Coasters' bar pivots on one post and latches on the other; the magnet keeper has no maker precedent.

**P-RET-02 Retention on crate and fixture bays**
- (a) Vertical flat-bar lock bars with a row of holes, hung on keyholes: Set Carts 9 Crate; Grip House Astera; Hippo, where they take a padlock.
- (b) Removable horizontal bars across the open face: Grip House SkyPanel 360.
- (c) Removable locking panels with side hooks to stow them: Grip House 9 Crate.
- (d) Sliding side doors: Set Carts S360 Cruiser.
- (e) A lid with a flush stainless paddle latch: Set Carts 7 Crate Deluxe.
- **Why:** expensive fixtures and small hardware leave the cart on ramps or get stolen. Locks matter when carts stay on location overnight *(inference)*.

**P-HND-01 Handles**
- (a) Short D-loops in the end plane, one on each push post: Backstage MINI, Studio Carts.
- (b) Tall round-tube D-loops in the long-side planes, sticking out about 3 in past the end: Grip House.
- (c) A rod loop at the end of a round-bar side rail: Hippo.
- (d) Uprights ending in T-grips: muscle carts.
- (e) A straight bar on stand-offs: Cine Factory.
- (f) A swing-down V pull bar with a 6 in ring: Studio Carts FXF, Backstage Grande.
- (g) A steering drawbar: VMEP.
- (h) A tall push handle rising above the frame: Grip House G-Cart.
- **Why:** loops cover a range of hand heights, about 0.9–1.3 m. A pull bar is for steering a heavy cart from the front.
- **Edo:** (b), Ø25x2, R45, 380 tall x 76 reach.

**P-JKB-01 Under-deck storage**
- (a) A closed box between the axles: Backstage Grande.
- (b) A box with one long side open and a low tube lip, half crates sliding out sideways: Studio Carts MFX.
- (c) As (b), plus a short centre stop splitting two half-crate bays: Grip House Mini.
- (d) An open tray: Grip House G-Cart and Old School.
- (e) A drawer with a tread-plate front: Set Carts ("jockey drawer", extra cost).
- (f) None, on 8 in minis: Backstage MINI, Hippo.
- **Why:** half crates of hardware travel with the cart. The box needs 10 in wheels for ground clearance.
- **Edo:** a removable under-floor box for two US half crates on 5 lanyarded star knobs, with a centre guide (precedent (c)).

**P-GEL-01 Gel storage**
- (a) Top pan 1–2 in deep: everyone.
- (b) A tier directly under the top pan, rolls visible and pulled from the side, the pan acting as lid: Grip House gel cart.
- (c) A welded top tier with pickets and two layers loaded from above: Studio Carts FXF.
- (d) A side holder with rolls standing on end behind one rail: Studio Carts.
- (e) A hang-on rack: Backstage GEL G-01 (16 gels).
- (f) A rear rack on crate carts: Grip House 7 Crate.
- **Edo:** close to (b): one layer of rolls lying lengthwise under the top pan on a perforated 5754 base, loaded through an open mouth at the push end, with his own cord across it.

**P-STD-01 Holding combo and baby stands on a 4x4**
- (a) Welded flat-bar cradles under the end rail; the stand hangs by its leg casting against a bolt stop: Grip House.
- (b) A bolt-on V-frame on the end for 5 combos: Set Carts 4x4.
- (c) A bolt-on A-frame with a U-cradle: Set Carts 9 Crate.
- (d) Vertical flat bars with long slots: Set Carts 7 Crate Deluxe.
- (e) Brackets sold by slot count (4, 7, 9): Studio Carts.
- (f) 5/8 in baby pins: everyone.
- **Rule:** stand slots are brand-specific (Studio Carts' are sized for American Grip and Norms), so ask the owner's stand brand first.

**P-MOD-01 Removable modules**
- (a) On their own casters, hanging about 25 mm clear of the floor when hooked on: Grip House flag baskets and wedge carrier, Backstage B-02T MOB.
- (b) Hung over the far crossbar with no casters: Backstage net baskets.
- **Why:** heavy modules don't load the cart end, and they work alone on set.

**P-SHF-01 Shelves, floors and decks**
- (a) A folded sheet tray with a lip: flags, gel, apple boxes.
- (b) Rod-slat shelves at about 1½ in pitch: Set Carts Monster Duzall.
- (c) Slatted bay floors: Grip House 9 Crate, Set Carts deck.
- (d) Perforated sheet with round holes for tubes standing upright: Hippo Astera charging cart.
- (e) Ply or hexaboard edged in aluminium angle: VMEP; carpeted trays: Hippo folding.
- (f) Flight-case trays that are also the travel case: Hippo Folding Cart V2.
- **Why:** slats and rods shed dirt and weight for crates and bags. Sheet suits flags and small parts.

**P-CLD-01 Cladding**
- (a) Tread plate screwed to the frame for ends, baskets, drawer fronts and fixture boxes: Grip House, Set Carts, Cine Factory.
- (b) Perforated tread plate: Grip House Vortex.
- (c) Solid sheet back walls on crate carts.
- **Rule:** cladding is never structure.

**P-FIN-01 Finish and identity**
- (a) Textured hammertone: Backstage black, Studio Carts grey, Grip House black.
- (b) Smooth matte "blacked-out" black, rims included: Set Carts; matte black: Hippo.
- (c) Raw aluminium: Cine Factory, Hippo sandbag trolley.
- (d) Colour as a paid option: Grip House, 13 colours at +$200.
- (e) A contrast part: Grip House's light-grey drawer, and the grey-frame / black-panel LED line.
- (f) A badge on a rail:
  - Backstage: round riveted roundel on the top frame.
  - Grip House: rectangular plate with 2 fasteners, on the top end rail or bottom rail.
  - Set Carts: small black or gold badge centred on a rail.
  - Hippo: small plate on the side rail.

**P-SML-01 Small-parts storage**
- (a) A hook-on bucket on a rod shelf: Hippo 4x4.
- (b) Drawers: Grip House, Set Carts, Backstage taco carts.
- (c) Wedge and cup-block holders: Backstage.
- (d) A grid of small square slots on an end panel: Grip House Vortex.

**P-ACS-01 Reach and working height**
- (a) A two-tread step under the deck: Grip House SkyPanel 360 *(inference from the photo)*.
- (b) A flip-up table: Set Carts 7 Crate Deluxe.
- (c) A pull-out wood board: Set Carts C-Stand, Speedrail and 7 Crate Deluxe.
- (d) A "Best Boy Table" with crate slots: Grip House Astera Utility.

**P-FLD-01 Fold and knock-down**
- (a) Shelves that become the two halves of a case: Hippo Folding Cart V2.
- (b) Suitcase-style fold: Adicam, Shape, SmallRig, Tilta.
- (c) Convertible hand truck: Magliner.
- (d) Tube and clamp: Doughty/Cinelease.
- No steel grip-cart maker sells a knock-down 4x4 (a gap).

## 3. Reading a pattern in a picture (the questions)
With the image open, answer:
1. Which module is this, and which variant?
2. What carries the load into the frame: weld, bolt, hook, pin?
3. How big is it against a known part (wheel, crate, flag)?
4. What happens when it is hit, dropped or loaded crooked?
5. How does a gloved hand use it?
6. What would a crew change, and is there wear or a mod in the photo?
7. Is it the maker's signature or the industry's habit?

## 4. Proportions learned so far (4x4 carts)
| Cart | L x W x H mm | H/W | Wheels | Tare kg | Rating kg | Tare / rating | Source |
|---|---|---|---|---|---|---|---|
| Backstage G-01 MINI | 1416 x 540 x 1594 | 2.95 | 8 in | 63.2 | 364 | 0.17 | catalogue |
| Backstage G-01 MINI 10 | 1416 x 540 x 1661 | 3.08 | 10 in | n/p | 454 | — | catalogue |
| Hippo 4x4 Flag Cart | 1440 x 540 x 1613 | 2.99 | 8 in | 82 | 375 | 0.22 | maker page |
| Lomart LM-FC-4x4-2 | — | — | 9 in | 65 | 364 | 0.18 | dealer |
| Grip House Mini 4x4 Basic | ~1426 x 559 x 1759 | 3.15 | ~10 in (by scale) | n/p | n/p | — | maker page + photo |
| Studio Carts MFX-101 | 1448 x 610 x 1689 | 2.77 | 10 in | 113 | n/p | — | maker page |
| Backstage G-01 Grande | 1524 x 711 x 1702 | 2.39 | 10 in | 100 | 454 | 0.22 | catalogue / dealers |
| Set Carts 4x4 | 1403 x 711 x 1689 | 2.38 | 10 in | 105 | n/p | — | maker page |
| Grip House 4x4 | 1426 x 711 x 1861 | 2.62 | 10 in | 122 | n/p | — | maker page (73¼ x 28 x 56⅛ in, read as H x W x L) |
| Backstage G-11 Coaster Jr | 1327 x 572 x 1010 | 1.77 | 10 in offset + 5 in | 27.3 | 318 | 0.09 | catalogue |

**What the numbers say:**
- **Two width classes.**
  - Van/mini carts are 540–560 wide at H/W ≈ 2.95–3.15.
  - Truck carts are 610–711 wide at H/W ≈ 2.4–2.8.
  - A 540-wide cart taller than ~1760 (H/W > 3.15) is outside every maker's practice, so check lateral stability (section 10 of the skill).
- **Wheels:** 8 in only on 540-wide carts up to ~1615 tall. Everything taller or wider runs 9–10 in, and the jockey box comes with 10 in.
- **Tare:** steel 4x4 carts weigh 0.17–0.22 of their rating. The Coaster's 0.09 is the low-frame outlier.
- **Rails:** Backstage MINI rails sit about 25½ and 34 in above the base frame, roughly ½ and ⅔ of a 48 in flag (catalogue drawing).
- **Top pans** are 25–51 mm deep: MINI 1 in, Hippo 37 mm, Grande 2 in.
- **D-loops** span about 0.9–1.3 m above the ground. The MINI's measure 1077–1244 (Edo's measurements, skill section 9).
- **Crate carts:**
  - Grip House 7 Crate: 50 x 28 x 52¾ in.
  - Set Carts 9 Crate: 48 x 28 x 51 in, 122 kg.
  - Hippo 9 Crate: 1165 x 430 x 1360 mm, 135 kg, on UK 25 L crates.

Add a row every time a cart is read with a known dimension. Mark ranges that move.

## 5. Visual reference library (where the pictures are)
Open these in the desktop app's browser and crop to the detail. Maker photos stay as links.

| Ref | Cart | Link | Patterns it shows |
|---|---|---|---|
| R1 | Grip House Mini 4x4 Basic | https://thegrip.house/products/4x4-cart-basic | DIV-01b, JKB-01c, HND-01b, STD-01a, FIN-01f, WHL-01a, BRK-01a |
| R2 | Grip House 4x4 with Gel + Combo | https://thegrip.house/products/4x4-cart-with-gel-storage-and-combo-bracket-1 | GEL-01b, STD-01a |
| R3 | Grip House G-Cart | https://thegrip.house/products/industry-standard-g-cart | MOD-01a, HND-01h, attack-cart recipe |
| R4 | Grip House Old School Grip Carrier | https://thegrip.house/products/old-school-does-all | WHL-01b, MOD-01a, FIN-01e |
| R5 | Grip House 9 Crate | https://thegrip.house/products/9-crate-cart-flash-sale | RET-02c, BRK-01d, SHF-01c |
| R6 | Grip House SkyPanel 360 | https://thegrip.house/products/skypanel-360-cart | RET-02b, ACS-01a, CLD-01a |
| R7 | Grip House Astera | https://thegrip.house/products/astera-cart | WHL-01c, RET-02a, FIN-01e |
| R8 | Grip House Vortex | https://thegrip.house/products/vortex-cart | CLD-01b, SML-01d |
| R9 | Set Carts 4x4 | https://setcartsindustry.com/product/4x4-cart/ | DIV-01c, STD-01b, FIN-01b |
| R10 | Set Carts 9 Crate | https://setcartsindustry.com/product/the-9-crate-cart/ | RET-02a, STD-01c, CLD-01a |
| R11 | Set Carts 7 Crate Deluxe | https://setcartsindustry.com/product/7-crate-deluxe-cart/ | RET-02e, WHL-01c, STD-01d |
| R12 | Set Carts Monster Duzall | https://setcartsindustry.com/product/monster-duzall-cart/ | SHF-01b |
| R13 | Hippo 4x4 Flag Cart | https://www.hippocarts.co.uk/shop/all-film-and-tv-carts-9/4x4-flag-cart-7 | DIV-01a, HND-01c, SML-01a |
| R14 | Hippo Folding Cart V2 | https://www.hippocarts.co.uk/shop/all-film-and-tv-carts-9/folding-cart-36 | FLD-01a, SHF-01f |
| R15 | VMEP FC3 | https://vmep-ltd.co.uk/products/film-cart-barrow-trolley-with-handle-brake-vme-fc3 | WHL-01f, BRK-01f, SHF-01e |
| R16 | Cine Factory gaffer carts | https://cine-factory.com/gaffer-carts/ | FIN-01c, HND-01e, Euro-container towers |
| R17 | Backstage G-01 MINI | https://www.markertek.com/product/bs-g-01-mini/backstage-equipment-g-01-mini-4-x-4-mini-cart | DIV-01a, HND-01a, RET-01a, FIN-01f |
| R18 | Studio Carts MFX-101 | https://studiocarts.com/product/mini-x-four-cart-model-mfx/ | JKB-01b, BRK-01c, DIV-01d |
| R19 | Studio Carts FXF-101 | https://studiocarts.com/product/four-x-four-cart-model-fxf-101/ | HND-01f, GEL-01c/d |

**Edo's field photos:** none filed yet. When they arrive, add rows F1, F2… with the project file name, where and when taken, and pattern IDs. They are the only source for wear, modifications, damage and truck strapping.

**Field shot list per cart** (phone):
1. Three-quarter view from the push end.
2. A square-on side view with something of known size in shot.
3. The opposite end.
4. A caster close-up: plate, bolts, brake.
5. A handle and its welds.
6. The worst wear or damage.
7. Any crew modification.
8. How it is strapped in the truck.
9. The badge or serial plate.

Note the place, the cart's age and what it carries. On a set under NDA, shoot only the cart.

**Diagrams:** draw our own line diagram of a pattern the first time it is used on one of Edo's sheets, and list it here.
