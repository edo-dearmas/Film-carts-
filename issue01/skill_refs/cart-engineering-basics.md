# C. Engineering knowledge for manually pushed film/TV carts

> Reference doc for the `film-cart-design` skill, compiled 4–5 Nov 2026 from a web research pass. Every number carries its source inline; *(inference)*, *(derived)*, *(calc)* and *(title only)* mark what is reasoning or unread. Verify before relying on a number for a drawing.

> **On Edo's cart, replica-first wins.** The bracing results in 2.3 (diagonals, closed faces) and the slot liners in 2.7 are general engineering for new designs, not changes to make on the replica; raise them in one line only if a duty needs them. The worked examples use 220 kg, CoG 0.75 m and 250 mm pneumatics (the Issue 01 cart runs 250 mm rubber BSR casters, 291 tall).


**Scope.** These are formulas, numbers and rules that let you size and check a cart by calculation. The reference cart for every worked example is the welded-steel 4x4 flag cart:

| Parameter | Value used | Status |
|---|---|---|
| Mass empty / loaded | 65 kg / 185–250 kg; **220 kg** used in examples (W = 2,158 N) | brief |
| Footprint | 1.32 m x 0.54 m; height 1.6–1.75 m | brief |
| CoG height h | **0.75 m** | brief, estimated |
| Track t / wheelbase wb | **0.444 m / 1.02 m** (taken as between kingpin axes) | brief |
| Wheels | **250 mm pneumatic** (R = 125 mm); sourced 260 mm pneumatic datasheet: offset 85 mm, width 85 mm, height 307 mm, 150 kg ([Basics H41 datasheet](https://www.basicscastors.co.uk/wp-content/uploads/2025/04/Data-Sheet-H41-2025-Pneumatic-Tyre-Castors.-Plate-fix.-200mm-260mm.pdf)) | brief + datasheet |
| Frame | SHS 25x25x1.5 steel, E = 210 GPa, G = 81 GPa (handbook values) | brief |
| Van ramp | Wakü RRK-21: 3,000 mm long, 1,230 mm wide, 400 daN (project notes) | project notes |

Labels: **(derived)** = my own calculation from the cited inputs. **(inference)** = engineering judgement with no direct source. Numbers already known to the skill (Blickle T formula, European 200 mm plate casters, CCOHS handle 0.91–1.12 m, INSST 25/10 kg, EN 12195-1 0.8 g/0.5 g) are used but not re-sourced.

---

## 1. Rules of thumb

1. **Step climbing:** the horizontal force at the axle to roll a wheel over a step is F = W·√(h(2R−h))/(R−h) ([Feynman Lectures solution](https://www.feynmanlectures.caltech.edu/info/solutions/wheel_and_block_sol_2.pdf)). For a 250 mm wheel: 10 mm needs 0.43 W, 20 mm needs 0.65 W, 50 mm needs 1.33 W (derived).
2. **The practical push-over limit is about 5% of wheel diameter.** At h/D ≈ 0.053, F/W reaches 0.5 for any wheel size (derived). That is about 13 mm for a 250 mm wheel. Anything taller needs a ramp, momentum or a lift.
3. **Rolling force:** F = f·W/R. Doubling the wheel diameter halves the rolling force ([Hamilton white paper](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)).
4. **Starting force is about 2–2.5x the rolling force** ([Hamilton](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)).
5. **Rolling-resistance lever arm f:** 85A polyurethane is about 0.047 in (1.2 mm) and forged steel 0.019 in ([Hamilton](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)). With a 125 mm radius, PU gives about 1% of W (derived).
6. **Pneumatic-tyre rolling coefficients (car-tyre proxy):** 0.01–0.015 on concrete, 0.04–0.08 on medium soil or loose gravel, 0.2–0.4 on loose sand ([Engineering ToolBox](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html)). Grass and gravel cost 3–5x concrete, and sand 15–30x (derived).
7. **Design forces from EN 1757:2022:** a 250 kg test load allows 150 N to start, 75 N to roll and 150 N to steer. A 500 kg load allows 200, 100 and 200 N ([EN 1757:2022 sample](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf)).
8. **HSE push guideline figures:** starting 200 N for men and 150 N for women; sustained 100 N and 70 N ([HSE](https://www.hse.gov.uk/msd/pushpull/assessment.htm)).
9. **Liberty Mutual design goal (75% of women, hands about 92 cm):** 20 kgf initial and 11 kgf sustained for one push per minute over 7.6 m; 15/8 kgf over 30.5 m. Men are about 1.5x (range 1–2x) ([Liberty Mutual tables, Bernard](https://health.usf.edu/-/media/v3/usf-health/COPH/Thomas-Bernard/Ergonomics/LMDesignGoalsMKS22.ashx)).
10. **Ramps cost about 38 N per degree for 220 kg** (W·sin 1°) (derived). A 13° van ramp needs about 500 N, which is 2.5x the HSE starting figure for men. One person cannot push a laden cart up a practical van ramp within guidelines (derived).
11. **Static tip angle:** tan θ = b/h, where b is the horizontal distance from the CoG to the tipping axis (derived). For this cart: 16.5° sideways (tips at 0.30 g lateral) and 34.2° lengthwise.
12. **Swivel trail shrinks the support base.** A swivel wheel trailing inboard moves the tipping line in by up to its offset s. With 2 swivel + 2 rigid and an 85 mm offset, sideways tip falls from 16.5° to 13.5°; with 4 swivels, to 10.4° (derived).
13. **Each extra 10 mm of track** adds about 0.35° of sideways tip angle at h = 0.75 m (derived). **Each extra 100 mm of CoG height** costs about 2.5° (derived).
14. **Hard-stop tipping speed (derived):** a 220 kg cart driven sideways into an immovable obstacle tips over at about 1.0 m/s, or 0.6 m/s with its leading swivels trailing inboard. Lengthwise it needs 2.1–2.5 m/s. Measured push speeds are 0.4–1.1 m/s ([INRS/Safety 2024 citing Resnick & Chaffin](https://mdpi.com/2313-576X/10/3/69)), so **never push the cart sideways at pace**.
15. **In a van, a braked or chocked free-standing cart tips sideways at 0.30 g and forward at 0.68 g** (derived). Both are below the 0.5 g and 0.8 g EN 12195-1 design accelerations, so strap it high, not just at the wheels.
16. **Ramp-crest clearance:** ground clearance at mid-wheelbase must be at least (wb/2)·tan(Δα/2). That is 63 mm for a 14° crest with wb = 1.02 m (derived). This governs the under-floor crate box.
17. **Open welded rectangle racking stiffness:** k = 24EI/(h²(h+b)) for rigid joints and equal members (derived). A 1.5 x 1.32 m side face in SHS 25x25x1.5 gives only about 10 N/mm (100 mm sway per kN).
18. **One diagonal brace beats everything else per kilo.** An SHS 25x25x1.5 diagonal raises a side face from 10 to 6,200 N/mm (about 600x) for about 2 kg. 100 mm corner gussets give only 1.5x; 200 mm gussets give 2.6x (derived).
19. **A box frame is only as stiff in twist as its weakest face.** Open box: 40 N/mm of warp stiffness. A floor plate alone barely changes it (42). Two braced sides give 150–175, sides plus far end give 260–440, and a fully closed box gives about 16,000 (derived, 3D frame model).
20. **Flat bar 25x5 weighs about the same per metre as SHS 25x25x1.5** (0.98 vs 1.06 kg/m) but has 47x less weak-axis bending stiffness and 22x less torsion stiffness (derived). Use flat bar only in tension or in short spans.
21. **Closed vs open sections:** slitting an SHS 25x25x1.5 along one wall cuts its torsion constant 190x (derived). Keep tubes closed and avoid slots across a tube's length.
22. **Euler buckling of posts:** a 1.6 m SHS 25x25x1.5 post buckles at 9.9 kN pinned and 2.5 kN as a free-top cantilever. Flat 25x5 over 1.6 m buckles at 0.2 kN (derived). Keep KL/r below about 200 (inference).
23. **Drop impact factor:** n = 1 + √(1 + 2h/δst) (derived, spring-mass). A 50 mm drop gives about 4.7 g on a pneumatic tyre deflecting 8 mm and about 11 g on PU deflecting 1 mm. A 150 mm kerb drop gives 7–18 g.
24. **EN 12532 caster ratings** are measured at 4 km/h over obstacles 5% of the wheel diameter for soft treads (<90 Shore A) or 2.5% for hard treads, for 15,000 revolutions with at least 500 obstacle crossings ([Blickle classification](https://www.blickle.us/en-us/service/guide/classification-wheels-casters)). A 20 mm cable is 1.6x the 12.5 mm test obstacle for a 250 mm wheel (derived).
25. **The swivel envelope radius** is R_sw = √((s + D/2)² + (w/2)²): 219 mm for a 260x85 caster with an 85 mm offset (derived). Keep frame, feet and brake pedals clear of it.
26. **ISO 13854 minimum crushing gaps:** finger 25, hand/wrist/fist 100, arm 120, foot 120, toes 50, leg 180, head 300, body 500 mm ([ISO 13854 sample](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)).
27. **EN 1757 handles:** grip section between 25 and 35 mm circles, at least 200 mm of hand span per hand, vertical handles at least 300 mm long, push-bar centre at 1,100–1,300 mm, and the handle's outside at least 50 mm inside the truck's sides ([EN 1757:2022 sample](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf)).
28. **Split lock washers do not stop vibration loosening.** About 90% of tightening torque goes into friction and only about 10% into clamp load ([Machine Design](https://www.machinedesign.com/fastening-joining/article/21831938/proper-fastener-selection-and-application-are-key-to-bolted-joints-that-wont-loosen-or-lose-clamping-force)).
29. **Welded 6061-T6 is designed at 24 ksi (165 MPa) minimum tensile** whatever the filler ([The Fabricator](https://www.thefabricator.com/thewelder/article/aluminumwelding/aluminum-workshop-searching-for-4043-yield-and-tensile-strengths)). The heat-affected zone, not the parent alloy, sets the strength of welded aluminium.
30. **Steel and aluminium have nearly the same stiffness per kilo** (E/ρ about 26.8 vs 25.9 MJ/kg, handbook values). Aluminium only wins by using a bigger section: Al SHS 40x40x1.5 has 1.5x the EI of steel 25x25x1.5 at 57% of the mass (derived).

---

## 2. Topics

### 2.1 Wheels and casters

#### 2.1.1 Obstacles, thresholds and cables

**Formula.** A rigid wheel of radius R carries load W and meets a sharp step of height h. The horizontal force at the axle needed to start climbing is:

`F = W · √(h(2R − h)) / (R − h)`

This comes from virtual work ([Feynman Lectures solution](https://www.feynmanlectures.caltech.edu/info/solutions/wheel_and_block_sol_2.pdf)). F/W depends only on h/R, so a step that is x% of the diameter costs the same fraction of the load for any wheel size.

**Table: F/W for a 250 mm wheel, and the push force needed to lift the front pair of the 220 kg cart (1,079 N on the front axle) over the step at the same time (derived)**

| Step h (mm) | h/D | F/W | Force for front pair (N) | Typical case |
|---|---|---|---|---|
| 5 | 0.02 | 0.29 | 315 | floor joint, gaffer-taped cable |
| 10 | 0.04 | 0.43 | 460 | door threshold |
| 12.5 | 0.05 | 0.48 | 523 | **EN 12532 soft-tread test obstacle for D = 250** |
| 20 | 0.08 | 0.65 | 697 | single 16 A cable, Marley seam |
| 30 | 0.12 | 0.86 | 923 | stacked cables |
| 50 | 0.20 | 1.33 | 1,439 | low kerb, track |
| 100 | 0.40 | 4.9 | 5,286 | kerb, effectively impossible |

**Worked example (derived).** A 20 mm cable taken square-on needs about 700 N at the axles, which is 3.5x the HSE starting figure. Taken at an angle so that one wheel climbs at a time, it needs about 350 N. Momentum helps. At 1.0 m/s the cart carries ½·220·1² = 110 J, and lifting the front axle 20 mm takes 1,079 · 0.02 ≈ 22 J. A cart rolling at walking pace therefore climbs small obstacles on its own, but it pays with an impact load (see 2.3.6).

**Practical limits (derived).** Solving the formula for F/W = 0.2 / 0.3 / 0.5 gives h/D = 0.010 / 0.021 / 0.053 for any wheel size. For a 250 mm wheel that is 2.4 / 5.3 / 13 mm.

**Two other effects:**
- **Cable ramps.** A cable protector with a ramp angle θ needs F/W ≈ tan θ + c (derived). A 20° ramp gives 0.36 against 0.65 for a bare 20 mm cable.
- **Pneumatic tyres.** They wrap around the edge of a step, which lowers the effective h. This is why they climb better than the rigid-wheel formula predicts (inference; no measured data found).

**Tilting the cart is not an option.** "Wheelie" over a kerb by pulling down on the handle to lift the swivel end? With the CoG at mid-wheelbase, raising the front axle needs about W·(wb/2)/d_handle. That is 3.1–7.3 kN for a handle 0.35–0.15 m behind the rear axle (derived). A long four-wheel cart cannot be tipped up. **Kerbs must be ramped, bridged or lifted by two people.**

#### 2.1.2 Rolling resistance by tread and floor

**Formula.** `F = f · W / R` per wheel, where f is the rolling-resistance lever arm in the same unit as R ([Hamilton white paper](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)). Equivalently `F = c · W` with c = f/R ([Engineering ToolBox](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html)). Hamilton's worked example uses an 8 in PU wheel (f = 0.047 in) at 1,200 lb per wheel: 14.1 lb per wheel. They also give the slope correction F = Fx/cos α ([Hamilton](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)). Bearing type, grease, temperature and wheel slip are usually ignored in these figures (same source).

**Measured and tabulated values:**

| Tread / floor | Value | Source |
|---|---|---|
| PU 85A, 8 in wheel, steel floor | f = 0.047 in (1.19 mm) | [Hamilton](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf) |
| Forged steel | f = 0.019 in (0.48 mm) | [Hamilton](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf) |
| PU 85A, 200 mm, smooth floor, 4 km/h | <10 N per wheel at 500 and 1,000 N; 14 N at 1,500 N; 22 N at 2,000 N; 38 N at 3,000 N | [Elesa RE.F1](https://www.elesa.com/siteassets/PDF/PDF_US/RE.F1.pdf) |
| Same wheel, back-calculated | f ≈ 1.3–2 mm (derived) | — |
| Car tyre on concrete | c = 0.01–0.015 | [Engineering ToolBox](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html) |
| Car tyre on rolled gravel / tar | c = 0.02 | [Engineering ToolBox](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html) |
| Car tyre on solid sand, loose gravel, medium soil | c = 0.04–0.08 | [Engineering ToolBox](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html) |
| Car tyre on loose sand | c = 0.2–0.4 | [Engineering ToolBox](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html) |
| Solid rubber | highest of all treads | [Hamilton](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf), [Blickle treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads) |
| Elastic solid rubber | "extremely low starting and rolling resistance" | [Blickle treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads) |
| Pneumatic | "low ... even on poor quality surfaces" | [Blickle treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads) |

**Elesa selection rule.** For a manual four-wheel trolley, pick the diameter whose table value is below 50 N; below 30 N for frequent handling ([Elesa](https://www.elesa.com/siteassets/PDF/PDF_US/RE.F1.pdf)).

**Single-wheel tests by INRS** ([Gille & Clerc-Urmès, Safety 2024](https://mdpi.com/2313-576X/10/3/69)). Tested at 0.69 m/s, 13–62 kg per wheel, on steel and four resilient floors:
- Rolling force rose linearly with load (adj. R² > 0.92).
- Force fell as diameter rose. The big step was from 80 to 100 mm; 160 and 200 mm performed about the same.
- Solid rubber treads gave the highest forces on every floor. Elastic tyres gave the lowest on soft and medium floors.
- Tread hardness on its own was not significant (p = 0.092).
- Sleeve (plain) bearings increased force. Cone ball and precision ball bearings did not differ.
- Softer floor underlayers increased force. The worst case was 49 N per wheel: an 80 mm solid rubber wheel with a sleeve bearing on soft PVC.
- The authors note that steel-plate test methods overestimate real cart capacity.
- No data was found for carpet. Swivel resistance is higher on carpet than on tile (Fallot et al. 2021, as cited by INRS).

**Worked example (derived; 220 kg, R = 125 mm, W = 2,158 N):**

| Case | c | Rolling (N) | Starting, 2–2.5x (N) | Compared with limits |
|---|---|---|---|---|
| PU 85A on smooth concrete (f = 1.19 mm) | 0.0095 | 21 | 41–51 | well inside EN 1757 75/150 N |
| Pneumatic on concrete or stage floor | 0.015 | 32 | 65–81 | inside |
| Pneumatic on packed gravel or asphalt | 0.02 | 43 | 86–108 | inside |
| Pneumatic on grass or medium soil | 0.04–0.08 | 86–173 | 173–432 | exceeds 75 N rolling and women's sustained limits |
| Pneumatic on loose sand | 0.2–0.4 | 432–863 | 863–2,158 | impossible for one person |

**Conclusion (inference):** 250 mm pneumatic wheels make the cart effortless on hard floors. On grass, gravel or sand, wheel size and tyre width matter far more than tread choice. Plan for two people or ground boards.

#### 2.1.3 Durometer, noise, floor marking and bearings

**Blickle tread hardness** ([Blickle treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads)):

| Tread | Hardness |
|---|---|
| Pneumatic | 60 ± 5 Shore A |
| Elastic solid rubber | 65 ± 3 Shore A |
| Super-elastic | 70 ± 4 Shore A |
| Softhane PU | 75 ± 5 Shore A |
| Standard solid rubber | 80 +5/−10 Shore A |
| Extrathane / Besthane PU | 92 ± 3 Shore A |
| Nylon, PP, phenolic | 80–90 Shore D |
| Cast iron / steel | 180–230 HB |

**Floor marking.** Black standard rubber "can mark sensitive surfaces". Grey or blue compounds are non-marking. Thermoplastics are non-marking and non-staining ([Blickle treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads)).

**The usual trade-off (combining the sources above):**
- Softer treads give more floor protection, quieter running and better obstacle compliance on hard floors.
- Harder treads give lower rolling force on hard, smooth floors, but are louder over joints and debris ([Tente movement noise](https://www.tente.com/en-hk/know-how/movement-noise)).
- Elastic rubber is the exception: soft, quiet and also low rolling resistance ([Blickle treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads), [INRS](https://mdpi.com/2313-576X/10/3/69)).

**Bearings:**
- Plain or sleeve bearings measurably raise rolling force. Ball and precision ball bearings are equivalent ([INRS](https://mdpi.com/2313-576X/10/3/69)).
- Roller bearings are robust and tolerate shock and dirt, with somewhat higher friction than ball bearings (inference; no numbers found).
- For stage carts, use sealed ball or precision ball bearings in the wheel hub. They are quiet, low-effort and keep out dust and grit (inference).

#### 2.1.4 Swivel lead (offset), swivel envelope, flutter, kingpin vs kingpinless

**Offset** is the horizontal distance between the swivel axis and the wheel axle ([ICWM Guide 101](https://og.mhi.org/downloads/industrygroups/icwm/ICWM-Caster-and-Wheel-Guide-101.pdf)).
- Longer lead lowers the force to start turning, increases the turning radius and improves tracking. Lead beyond the radius of the swivel section reduces the load rating ([Caster Concepts](https://casterconcepts.com/blog/casters/swivel-lead-impact-caster-performance)).
- A larger offset means lighter load capacity and more swivel-bearing wear; a smaller one suits heavier loads but swivels less steadily ([ICWM](https://og.mhi.org/downloads/industrygroups/icwm/ICWM-Caster-and-Wheel-Guide-101.pdf)).
- Typical plate pneumatics: 200 mm has a 55 mm offset (0.28 D) and 260 mm has 85 mm (0.33 D) ([Basics H41](https://www.basicscastors.co.uk/wp-content/uploads/2025/04/Data-Sheet-H41-2025-Pneumatic-Tyre-Castors.-Plate-fix.-200mm-260mm.pdf)).

**Swivel force (derived).** To swing a caster you must overcome the tyre's scrub torque M_s at the contact patch through the lever s. The lateral push needed is roughly F ≈ M_s/s, so doubling the offset roughly halves the swivel-start force. This is why a reversed (wrong-way) caster "kicks" at start-up.

**Swivel envelope (derived).** `R_sw = √((s + D/2)² + (w/2)²)`.

| Caster | R_sw (mm) |
|---|---|
| 200/55/50 | 157 |
| 250/75/60 (assumed values) | 202 |
| 260/85/85 | 219 |

The frame, crate box, brake linkage and the operator's feet must stay outside this circle around each kingpin, plus the ISO 13854 foot gap of 120 mm where a foot can be trapped between wheel and frame (derived from [ISO 13854](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)).

**Flutter (shimmy).** It is an oscillation at certain speeds whose onset depends on the load and the trail ([Wikipedia: Caster](https://en.wikipedia.org/wiki/Caster)).
- Causes: a sloppy swivel section, misalignment to the ground (bent legs, poor mounting), high speed, and unbalanced wheels ([Caster Concepts flutter](https://configurator.casterconcepts.com/blog/casters/3-common-causes-of-caster-flutter-and-5-ways-to-correct-it/)).
- Fixes: more swivel lead, a better wheel compound, lower speed ([Caster Concepts](https://configurator.casterconcepts.com/blog/casters/3-common-causes-of-caster-flutter-and-5-ways-to-correct-it/)); dampers or added swivel friction, heavier grease, a lighter wheel ([Wikipedia](https://en.wikipedia.org/wiki/Caster)).
- For a hand cart, flutter mostly appears on runaway descents (van ramps) or with worn swivel heads. Directional locks during ramp work remove it (inference).

**Kingpinless casters** use inner and outer raceways with balls between them and no central kingpin. They are claimed to remove most swivel failure causes and resist shimmy in high-impact use ([Wikipedia](https://en.wikipedia.org/wiki/Caster); these claims are tagged "citation needed"). For carts that are dropped off kerbs and tail-lifts, choose forged or kingpinless heavy-duty swivel heads over pressed light-duty ones (inference).

#### 2.1.5 Brakes and locks

| Type | Locks | Effect |
|---|---|---|
| Wheel (tread) brake | wheel rotation only | caster can still swivel, so the cart can creep or pivot |
| Total lock | wheel rotation **and** swivel | firm, no pivoting |
| Directional lock | swivel only (at 0°/180°) | the swivel caster acts as a rigid one |
| Positional pin lock | swivel at 0°/90°/180°/270° | fixed orientation |

Sources: [Wikipedia](https://en.wikipedia.org/wiki/Caster), [ICWM](https://og.mhi.org/downloads/industrygroups/icwm/ICWM-Caster-and-Wheel-Guide-101.pdf).

**Rules (inference):**
- Put **total-lock** brakes on the swivel casters of a 2+2 cart. A wheel-only brake lets the cart pivot on a slope.
- Brake at least two wheels on the same end.
- A parking brake is not a transport restraint (see 2.6).
- A brake that locks the rigid wheels too stops the cart from being dragged sideways.

#### 2.1.6 Layouts

**Manufacturer statements:**
- **2 swivel + 2 rigid** is the most practical and inexpensive arrangement for straight or long runs ([Colson](https://www.colsongroup.com/resources/caster-college/caster-combination-trucks/)). It is acceptable "if there are no serious restrictions in the turn radius" ([ICWM](https://og.mhi.org/downloads/industrygroups/icwm/ICWM-Caster-and-Wheel-Guide-101.pdf)).
- **4 swivel** suits frequent sideways motion; with swivel locks it handles long straight runs and ramps ([Colson](https://www.colsongroup.com/resources/caster-college/caster-combination-trucks/)).
- **Diamond** (2 rigid at the sides, swivels at the ends) greatly increases manoeuvrability but is "not recommended for ramps" ([Colson](https://www.colsongroup.com/resources/caster-college/caster-combination-trucks/)).
- **Tilt / 6-wheel rocker** works best with the load wheels 1/8 in (about 3 mm) taller than the balance wheels, and is not for ramps ([Colson](https://www.colsongroup.com/resources/caster-college/caster-combination-trucks/)).
- **3 swivel** is unstable and only for small loads. **4 swivel + 2 fixed** is ideal for long, heavy loads ([Rollenbau](https://www.rollenbau.at/en/service/technischer_ratgeber.html)).

**Which end gets the swivels (inference from mechanics; no authoritative source found).** In a 2+2 cart the rigid axle is the yaw pivot.
- **Swivels at the handle end ("rear steer"):** the operator walks the handle end sideways while the rigid end runs true. You can place the far end precisely (into a truck, against a wall, into a stage corner) and turn about the far axle. It needs a light corrective touch at speed. This suits film carts that are docked mouth-first or back-first, and it is the common platform-truck layout.
- **Swivels at the far end (shopping-cart style):** the operator's hands sit over the pivot. The cart tracks very straight and the swivels trail and follow, but turning needs a yaw torque at the handle. Ohio BWC limits that torque to 73 ft·lb (99 N·m) green at 40 in hand height ([Ohio BWC](https://dam.assets.ohio.gov/image/upload/info.bwc.ohio.gov/forms/PushPullGuidelines.pdf)). The far end also swings wide in corridors.
- **Pulling:** lead with the swivel end, like a wagon. Pulling the rigid end with swivels trailing also tracks well.

**Effect of layout on the tipping axis (derived):**
- **2+2 rectangle:** the sideways tipping line runs from a swivel contact to a rigid contact. Trailing swivels move one end of that line inboard by s, which cuts the half-track at a mid-length CoG by s/2.
- **4 swivel:** the whole side can move in by s.
- **Diamond:** the support polygon is a rhombus. The CoG-to-edge distance is a·b/√(a² + b²); with a = 0.51 and b = 0.222 that is 0.204 m, a 15.2° tip on the diagonal against 16.5° sideways for the rectangle.
- **6-wheel rocker:** when rocked, the cart stands on the centre axle and one end axle. The longitudinal base halves, but the CoG stays near the centre axle. At ramp crests the cart hangs on its centre wheels, which is why rockers are "not for ramps".
- **Fifth wheel:** a sprung central rigid wheel used on 4-swivel hospital beds for tracking. It adds directional stability without changing the tipping polygon (inference).

#### 2.1.7 Sizing casters (beyond the known Blickle formula)

**EN 12532 / ISO 22883 "transport equipment" rating test** ([Blickle classification](https://www.blickle.us/en-us/service/guide/classification-wheels-casters)):
- 4 km/h at +15 to +28 °C on a hard, horizontal surface with obstacles.
- Obstacle height 5% of D for soft treads (<90 Shore A) and 2.5% of D for hard treads (≥90 Shore A).
- 15,000 revolutions with at least 500 obstacle crossings; rest no more than 1 min after every 3 min of running.
- **EN 12533 / ISO 22884:** 6, 10, 16 or 25 km/h, with obstacle crossings equal to 5 x D in mm.
- **Light-duty variant:** 3 km/h, 3% obstacles.

**ANSI/ICWM-2018** ("Vocabulary, Performance and Testing Requirements for Casters and Wheels", first issued 2004) has three sections: definitions, test equipment, and procedures with acceptance criteria ([MHI Solutions](https://www.mhisolutionsmag.com/?p=2096)). Its numeric test parameters were not found in public sources. Under it, a caster passes if it shows no cracking, swivel-head deformation or bearing failure. US industrial dynamic ratings are typically at 2–3 mph, and one distributor advises never exceeding 50% of the rated dynamic capacity ([Douglas Equipment](https://douglasequipment.com/blog/caster-load-ratings-ansi-mh283-explained)).

**Static vs dynamic.** Example: Tente's 300x55 elastic wheel (68 Shore A, precision ball bearings) is rated 600 kg at 4 km/h, 480 kg at 6 km/h and 1,200 kg static ([Tente datasheet](https://www.tente.com/media/03/19/6b/1783725399/TI_199837180_IEP300x55_25HL60_en_gb.pdf)). Static ratings run about 2x dynamic, and ratings drop about 20% from 4 to 6 km/h in this example.

**Worked example (derived).**
- 250 kg on n − 1 = 3 wheels is 83 kg per wheel. With S = 1.5–2.2 that is 125–183 kg.
- The 260 mm pneumatic at 150 kg is adequate at the low end only. 200 mm pneumatic (75 kg) and Blickle VWPP (100 kg) are not.
- The rating assumes 12.5 mm obstacles at walking speed. Repeated 20–30 mm cable crossings and kerb drops are outside the test, which is the argument for S at the top of the range.
- An elastic-rubber 250–300 mm wheel rated 300–600 kg removes the question (inference).

### 2.2 Stability

#### 2.2.1 Static tip angle

**Formula (derived).** `tan θ_tip = b / h`. Here b is the horizontal distance from the CoG to the tipping axis (the line through the outer contact points) and h is the CoG height. The same ratio b/h is the steady lateral or longitudinal acceleration in g that tips the cart.

**Worked example (220 kg, h = 0.75, t = 0.444, wb = 1.02; derived):**

| Case | b (m) | θ_tip | Tip acceleration |
|---|---|---|---|
| Sideways, wheels in neutral | 0.222 | 16.5° | 0.30 g |
| Sideways, 2+2, swivels trailing inboard 85 mm | 0.180 | 13.5° | 0.24 g |
| Sideways, 4 swivel, all trailing inboard 85 mm | 0.137 | 10.4° | 0.18 g |
| Lengthwise | 0.51 | 34.2° | 0.68 g |
| Lengthwise over the swivel end, trailing 85 mm | 0.425 | 29.5° | 0.57 g |

**CoG sensitivity (derived), sideways / lengthwise tip angle:**

| CoG height | Sideways | Lengthwise |
|---|---|---|
| 0.60 m | 20.3° | 40.4° |
| 0.75 m | 16.5° | 34.2° |
| 0.90 m | 13.9° | 29.5° |
| 1.00 m | 12.5° | 27.0° |

**Rules of thumb (inference):**
- Keep heavy items (sandbags, stands, crates) in the lowest 0.5 m.
- The flag cart's sideways tip angle is the critical number because its track is narrow (t/h = 0.59).
- Aim for a static sideways tip of at least 15° laden. That gives about 3x margin over a 1:12 (4.8°) ramp or camber, leaving room for dynamics.

**Measuring CoG height (derived).** Put one side's wheels on scales and raise the other side by e, so tan φ ≈ e/√(t² − e²). The scale reading rises by ΔR = W·h·tan φ / t, so `h = ΔR · t / (W · tan φ)`. Check the result with a tilt test: tilt until the upper wheels just unload and read θ_tip directly.

#### 2.2.2 Ramps, van ramps and tail-lifts

**Push force on a slope (derived from [Hamilton's slope note](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)).** `F = m g (sin α + c cos α)` going up and `m g (sin α − c cos α)` to hold back going down.

**Edo's 3.0 m Wakü ramp (derived; van floor height not measured, so a range is shown):**

| Van floor | Ramp angle | Up, 185 kg | Up, 220 kg | Up, 250 kg | Hold back, 220 kg |
|---|---|---|---|---|---|
| 0.55 m | 10.6° (19%) | 359 N | 427 N | 486 N | 364 N |
| 0.65 m | 12.5° (22%) | 420 N | 499 N | 567 N | 436 N |
| 0.75 m | 14.5° (26%) | 480 N | 571 N | 649 N | 508 N |

**Consequences (derived):**
- All of these forces are 2–3x the HSE men's starting figure (200 N) and 4–6x the sustained figure.
- Keeping one person under 200 N with 220 kg would need α ≈ 4.5°, which for a 0.65 m floor means an 8.3 m ramp.
- **So laden carts go up van ramps with two people, a winch, or a tail-lift.**
- The ramp is rated 400 daN. A 250 kg cart plus two 80 kg people (assumed) is 410 kg, which slightly exceeds it (derived; check whether 400 daN is the total or a distributed rating).

**Ramp crest (breakover, derived).** A cart with wheelbase wb crossing a crest where the slope changes by Δα needs ground clearance at mid-wheelbase of at least `(wb/2) · tan(Δα/2)`. For wb = 1.02 m that is 45 / 54 / 63 / 72 mm for 10° / 12° / 14° / 16°. The **under-floor crate box must clear about 70 mm** at mid-wheelbase, or sit nearer an axle.

**Tipping on ramps (derived).** Lengthwise ramp work (14.5° against 29.5–34° tip) has about 2x static margin. A cart crossing a ramp or tail-lift sideways, or slewing on it, has about 1x margin against the 13.5–16.5° sideways tip. **Never turn the cart across a van ramp.**

**EN 1757 stability test.** EN 1757:2022 contains stability tests in Annex B (B.1–B.3), but the angles and load positions were not in the readable extract ([EN 1757:2022 sample](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf)). The "10° ramp test" could not be confirmed.

#### 2.2.3 Dynamic tipping when a wheel hits a hard stop

**Model (derived).** The cart moves at v. Its leading wheels stop dead against a stop they cannot climb. Angular momentum about the stop's contact line is conserved: m·v·h = I_p·ω, where I_p = I_cg + m(h² + b²). The cart tips over if its rotational energy lifts the CoG over the axis:

`v_crit = √( 2 g Δ · I_p / (m h²) )`, where Δ = √(h² + b²) − h

I_cg was approximated as a uniform 220 kg box: 52 kg·m² in roll (0.54 x 1.6 m) and 79 kg·m² in pitch (1.32 x 1.6 m).

| Direction | b (m) | CoG rise Δ | v_crit |
|---|---|---|---|
| Sideways, neutral | 0.222 | 32 mm | **0.98 m/s** |
| Sideways, leading swivels trailing inboard 85 mm | 0.137 | 12 mm | **0.60 m/s** |
| Lengthwise, neutral | 0.51 | 157 mm | 2.54 m/s |
| Lengthwise, swivel end leading | 0.425 | 112 mm | 2.07 m/s |

A point-mass model gives 0.83 / 2.12 m/s. Measured cart-push speeds are 0.8–1.1 m/s for stronger operators and 0.4–0.5 m/s for weaker ones, at loads of 45–225 kg ([INRS citing Resnick & Chaffin 1995](https://mdpi.com/2313-576X/10/3/69)).

**Conclusion (derived):** a laden flag cart crabbed sideways at normal pace into a kerb, cable bump or rail can go over. Lengthwise it cannot. Design responses (inference):
- Wider track where possible.
- Swivel kingpins as far outboard as possible.
- Directional locks for long sideways moves.
- Low mass.
- A "stop pushing sideways" warning label.

#### 2.2.4 Stability in transport

For a free-standing cart with brakes on or wheels chocked (derived): tipping starts at 0.30 g sideways and 0.68 g forward, which is below the EN 12195-1 design values of 0.5 g and 0.8 g. Brakes or chocks alone therefore guarantee a tip-over in a hard stop or swerve. Unbraked, the cart rolls and hits the bulkhead. **Restrain it at top-rail height and at the base** (see 2.6).

### 2.3 Structure of open welded frames

#### 2.3.1 Section properties (derived)

Computed by raster integration with EN 10219 corner radii (r_o = 2t, r_i = t), steel at 7,850 kg/m³. I = second moment of area, W_el / W_pl = elastic / plastic section modulus, i = radius of gyration, I_t = torsion constant.

| Section | A (mm²) | kg/m | I (mm⁴) | W_el (mm³) | W_pl (mm³) | i (mm) | I_t (mm⁴) |
|---|---|---|---|---|---|---|---|
| **SHS 25x25x1.5** | 135 | 1.06 | 12,170 | 973 | 1,174 | 9.5 | 20,080 |
| SHS 20x20x1.5 | 105 | 0.83 | 5,830 | 583 | 715 | 7.4 | 9,850 |
| SHS 25x25x2.0 | 174 | 1.36 | 14,840 | 1,187 | 1,466 | 9.2 | 25,260 |
| SHS 30x30x1.5 | 165 | 1.30 | 21,960 | 1,464 | 1,744 | 11.5 | 35,680 |
| RHS 40x20x1.5 (strong / weak) | 165 | 1.30 | 32,660 / 10,970 | — / 1,097 | — | — | 27,420 |
| SHS 40x40x1.5 | 225 | 1.77 | 54,900 | 2,745 | 3,223 | 15.6 | 87,460 |
| CHS 25x1.5 | 111 | 0.87 | 7,680 | 614 | 830 | 8.3 | 15,350 |
| CHS 26.9x2.0 | 157 | 1.23 | 12,200 | 907 | 1,243 | 8.8 | 24,410 |
| **Flat 25x5** (strong / weak) | 125 | 0.98 | 6,510 / 260 | 521 / 104 | 781 / 156 | 7.2 / 1.44 | 910 |
| Flat 30x5 | 150 | 1.18 | 11,250 / 312 | 750 / 125 | — | — / 1.44 | 1,120 |

**Readings (derived):**
- Square vs round at the same 25 mm size: the square tube has 1.6x the bending I for 1.22x the mass. Torsion per kilo is equal.
- Square tube butts and mitres easily. Round needs a cope (fishmouth) at every joint.
- Rectangular tube puts the stiffness where the load is, e.g. 40x20 on edge for a shelf rail.
- Wall thickness is a poor lever: going from 1.5 to 2.0 mm on a 25 mm tube adds 22% stiffness for 29% more mass. Going up 5 mm in outer size (30x30x1.5) adds 80% for 22% more mass.

#### 2.3.2 Why open frames rack, and what fixes it

**Racking of a rigid-jointed rectangle (derived, portal method).** Take a closed ring of four equal members, height h and width b, loaded in shear by P. Inflection points sit at the member mid-lengths, and:

`δ = P h² (h + b) / (24 E I)` → `k = 24 E I / (h² (h + b))`

The 3D frame model below reproduces this within 1%.

**Brace:** `k = E A cos²θ / L_d` per effective diagonal.
**Sheet panel:** `k = G t a / b` before buckling. After shear buckling, a full diagonal-tension field gives roughly an effective G of E/4, about 65% of G (handbook Wagner result; inference).

**Side face 1.5 m x 1.32 m in SHS 25x25x1.5 (derived):**

| Configuration | k (N/mm) | Sway per 1 kN | Added mass |
|---|---|---|---|
| Open rectangle | 9.7 | 103 mm | — |
| + 100 mm corner gussets (rigid end zones) | 15 | 67 mm | about 0.3 kg |
| + 200 mm corner gussets | 25 | 40 mm | about 1 kg |
| + mid-height rail (two 0.75 m bays) | about 26 | 38 mm | 1.4 kg |
| + 1 SHS diagonal | 6,200 | 0.16 mm | 2.1 kg |
| + flat 25x5 X-brace (one tie always in tension) | 5,730 | 0.17 mm | 3.9 kg |
| + 1.0 mm sheet, fully connected | 71,000 unbuckled; about 46,000 tension field | <0.03 mm | 15.5 kg |

**Readings (derived):**
- A single flat-bar diagonal buckles in compression at 135 N, so flat-bar bracing must be an X with tension-only ties.
- 1.0 mm sheet in 500 mm bays does not even buckle until the shear stress reaches about 4 MPa, which is about 5 kN on this panel.
- **Triangulate first, gusset second, sheet only where you need a surface anyway.**

#### 2.3.3 Twist (warp) of the whole cart

This is the case of one wheel on a cable. **3D frame model (derived):**
- Box 1.32 x 0.54 x 1.5 m, twelve SHS 25x25x1.5 members with rigid joints.
- Sheets modelled as equivalent X-braces with A_d = G t L_d³ / (2 E a b).
- Warp: three corners supported, the fourth lifted by 1 kN.
- Sway: bottom pinned, 1 kN shared across the top.

| Variant | Warp k (N/mm) | Lateral sway at mouth (mm/kN) | Longitudinal sway k (N/mm) |
|---|---|---|---|
| V0 open box | 40 | 37.5 | 19 |
| + 1.5 mm floor plate only | 42 | 37.5 | 19 |
| + top pan + far end closed, sides open | 47–50 | 29.8 | 19 |
| + one SHS diagonal per long side | 147 | 34.5 | 8,310 |
| + floor + 1 mm sheet both sides | 175 | 37.5 | 41,550 |
| + floor + both sides + far end, mouth open | 261 | 15.6 | 68,220 |
| **+ top pan + floor + far end + one SHS diagonal per side** | **444** | **2.2** | 11,430 |
| All faces closed except the mouth | 428 | 0.8 | 70,430 |
| Fully closed box (reference) | 16,215 | 0.1 | 102,500 |

**What the model shows (derived):**

1. **Closing one face does nothing on its own.** Twisting a box shears all four faces of the "tube" around the twist axis, in series, so the weakest face governs (the Bredt closed-section principle). A floor plate alone adds 3%.
2. **For a cart with an open mouth and open sides,** the efficient recipe is:
   - one diagonal per side face, about 4 kg;
   - a stiff top pan acting as a diaphragm;
   - a braced or closed far end.

   Together these make the mouth 17x stiffer laterally and the twist 11x stiffer. Sheet sides do the same job for about 31 kg, against about 4 kg of diagonals.
3. **Some twist compliance is useful.** With the open box, a 20 mm bump under one wheel needs about 810 N to twist the frame, more than the 540 N static wheel load. The cart partly rocks onto three wheels, which is why casters are sized on n − 1. A very stiff frame (more than 260 N/mm) always goes to three wheels on uneven floors. A flexible one keeps four wheels down but cycles its welds in bending; that is the fatigue path. Pneumatic tyres add vertical compliance and are the better place for it (inference).

#### 2.3.4 Buckling of slender posts and dividers (derived)

**Euler:** `P_cr = π² E I / (K L)²`, with K = 1 for pinned ends and K = 2 for a free-top cantilever.

| Member | L | P_cr, K = 1 | P_cr, K = 2 | Slenderness KL/i |
|---|---|---|---|---|
| SHS 25x25x1.5 | 1.6 m | 9.9 kN | 2.5 kN | 169 / 337 |
| SHS 25x25x1.5 | 1.0 m | 25 kN | 6.3 kN | 105 / 211 |
| CHS 25x1.5 | 1.6 m | 6.2 kN | 1.6 kN | 192 / 384 |
| Flat 25x5 (weak axis) | 1.6 m | 0.21 kN | 0.05 kN | 1,109 |
| Flat 25x5 (weak axis) | 0.5 m | 2.2 kN | 0.54 kN | 346 |

**Readings:**
- Corner posts carry little axial load (about 0.5 kN static, 3–4 kN at a 7 g drop; derived), so 25x25x1.5 posts with rails every 0.5–0.75 m are safe in buckling.
- Free-standing tall dividers and handle uprights should be tied at their tops.
- Flat bar is a tension member or a short stiffener, never a strut.
- Keep KL/i below about 200 for compression members (inference; the common structural-code limit).

#### 2.3.5 Joints in tube frames

**Joint types (inference; standard fabrication practice):**

| Joint | Fit-up | Strength and fatigue | Use |
|---|---|---|---|
| Cope / fishmouth (round on round) | full contact, needs notcher or laser | best load path and fatigue | round-tube frames |
| Butt / notch (square on square) | saw-cut square, weld all round | good if welded all round | default for SHS carts |
| 45° mitre | needs accurate cuts, weld all round | good, but welded on the corner where the stress peaks | visible corners |
| Overlap / lap or bolted plate | easy | eccentric and slip-prone | removable modules |

**Welded vs bolted (inference).** Welded joints are rigid and give the racking stiffness computed above. Bolted joints in thin tube crush the wall unless sleeved or plated, and they slip.

**Fatigue (sourced points):**
- Steel's smooth-specimen endurance limit is about 0.5 x UTS, up to 290 MPa, and is much lower for notched details. Recent research suggests no true endurance limit exists ([Wikipedia: Fatigue limit](https://en.wikipedia.org/wiki/Fatigue_limit)).
- Welded details are designed on stress range with S-N slope k = 3 in the IIW method. Eurocode 9 gives ground aluminium butt welds Δσ = 55 MPa at 2x10⁶ cycles with k = 4.5 ([White Rose aluminium fatigue review](https://eprints.whiterose.ac.uk/id/eprint/106901/1/Al_Fatigue_Review_Paper.pdf)).

**Design rules for van-vibration fatigue (inference):**
- Weld all round with no open crevices; end welds away from tube corners.
- Avoid stitch welds on vibrating members.
- Keep attachments (brackets, pins, hooks) off the mid-span of members in bending.
- Add 45° fillets or small gussets where a member is cantilevered from a thin wall.
- Inspect welds at heavy-use corners after the first months of trucking.

#### 2.3.6 Sheet stiffening, impact factors, safety factors

**Flanges (derived).** A 100 mm strip of 1.5 mm sheet has I ≈ 28 mm⁴. Folding one 15 mm flange raises it to about 1,340 mm⁴ (48x) for 13% more steel. Two flanges forming a U do much more.
- **Beads** add local depth along their length; use them on unflanged spans of shelves and crate trays (inference).
- **Hems** mainly remove the sharp cut edge (better for coating and hands) and add a little edge stiffness (inference).

**Impact factor (derived, spring-mass).** A mass falling h onto a support with static deflection δst sees `n = 1 + √(1 + 2h/δst)`.

| Drop | δst = 1 mm (PU) | 3 mm | 8 mm (pneumatic, assumed) | 15 mm |
|---|---|---|---|---|
| 20 mm | 7.4 | 4.8 | 3.4 | 2.9 |
| 50 mm | 11.0 | 6.9 | 4.7 | 3.8 |
| 100 mm | 15.2 | 9.2 | 6.1 | 4.8 |
| 150 mm | 18.3 | 11.0 | 7.2 | 5.6 |

These are upper bounds. A real kerb drop lowers one axle at a time, and the frame flexes too. Even so, **kerb and tail-lift drops are the governing structural load**, and pneumatic tyres roughly halve them compared with PU.

**Safety factors:**
- Casters: Blickle S = 1.5–2.2 on n − 1 wheels (known), or 50% of the dynamic rating ([Douglas](https://douglasequipment.com/blog/caster-load-ratings-ansi-mh283-explained)).
- Static ratings are about 2x dynamic ([Tente example](https://www.tente.com/media/03/19/6b/1783725399/TI_199837180_IEP300x55_25HL60_en_gb.pdf)).
- Structure (inference; no cart-specific standard found):
  - at least 2.0 on yield for the static rated load;
  - yield not exceeded for a 3 g vertical case;
  - no collapse for a 6–8 g drop case with pneumatic tyres;
  - welded joints checked for fatigue on stress range.

### 2.4 Ergonomics

#### 2.4.1 Push and pull force limits

| Source | Initial / starting | Sustained | Conditions |
|---|---|---|---|
| [HSE](https://www.hse.gov.uk/msd/pushpull/assessment.htm) | 200 N men / 150 N women | 100 N / 70 N | guideline figures, not limits; measure the force that just starts the load |
| [EN 1757:2022 Table 1](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf) | 150 N start, 150 N steer (250 kg) | 75 N roll | design verification for platform trucks |
| [Ohio BWC / Weston et al.](https://dam.assets.ohio.gov/image/upload/info.bwc.ohio.gov/forms/PushPullGuidelines.pdf), green band (at least 80% safe) | 2-hand push: ≤48 lbf (214 N) at 32 in, ≤54 lbf (240 N) at 40 in, ≤68 lbf (302 N) at 48 in | — | initial; no difference by gender; 2-hand turn ≤73 ft·lb (99 N·m) at 40 in |

**Liberty Mutual / Snook design goal** ([Bernard adaptation](https://health.usf.edu/-/media/v3/usf-health/COPH/Thomas-Bernard/Ergonomics/LMDesignGoalsMKS22.ashx)), 75% of women, hands about 92 cm, kgf initial / sustained:

| Frequency | 7.6 m | 15.2 m | 30.5 m |
|---|---|---|---|
| 1 per 8 h | 25 / 17 | 21 / 14 | 21 / 13 |
| 1 per 30 min | 23 / 13 | 20 / 11 | 19 / 10 |
| 1 per 5 min | 22 / 13 | 19 / 11 | 18 / 9 |
| 1 per min | 20 / 11 | 17 / 9 | 15 / 8 |

Men may be 1.5x (range 1–2x). In newtons, 20 kgf = 196 N, 11 = 108 N, 9 = 88 N.
- Garg et al. (2014) confirm Snook & Ciriello (1991) "are still valid". They give 75th-percentile regression equations in handle height, frequency and distance ([Garg et al., CDC](https://stacks.cdc.gov/view/cdc/194194)).
- ISO 11228-2/Amd.1:2022 Annex D measures at 0.33 m/s ([INRS](https://mdpi.com/2313-576X/10/3/69)).

**Cart check (derived, 220 kg, 250 mm pneumatic):**
- Concrete or stage: 32 N rolling and 65–81 N starting. This passes every criterion.
- Grass: 86–173 N rolling exceeds the women's sustained limits of 88–167 N, and starting at up to 430 N exceeds everything.
- Van ramp: 430–570 N exceeds everything.
- **Design consequence:** low rolling force on hard floors is already solved. The real risks are ramps, soft ground and kerbs, and those are operational (two people, boards, ramps), not wheel choices.

#### 2.4.2 Handle height, diameter and orientation

**What the sources say:**
- EN 1757: push or pull bar centre at 1,100–1,300 mm; vertical handles at least 300 mm long; grip section between 25 and 35 mm circles; at least 200 mm hand span per hand; handle outside at least 50 mm inside the truck's lateral extremities; closed-loop tillers. Tiller handles sit at 700–1,000 mm, with more than 500 mm from the tiller end to the wheel front when pulling ([EN 1757:2022 sample](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf)).
- Ohio BWC: higher hand heights up to 48 in (1.22 m) are generally preferable. Hands should sit about shoulder width apart, 12–36 in, for two-handed turns ([Ohio BWC](https://dam.assets.ohio.gov/image/upload/info.bwc.ohio.gov/forms/PushPullGuidelines.pdf)).
- The known CCOHS range is 0.91–1.12 m.

**Reconciled rule (derived).** Use **vertical loop handles at least 300 mm long covering about 0.90–1.30 m**, Ø 25–35 mm (for example 25–32 mm tube with grip), about 0.45–0.5 m apart, set at least 50 mm inside the cart's side line. Every operator height then finds a neutral grip, and the 50 mm inset protects knuckles in doorways. Horizontal bars suit fixed-height pushing and one-hand steering. Vertical loops suit mixed crews and pulling (inference).

**Visibility (inference).** A 1.6–1.75 m cart is at or above most operators' eye height, so the operator cannot see over it. Provide see-through upper structure or a sight gap at the mouth end. On crowded stages, plan for a spotter or for pulling with the swivel end leading. Anthropometric eye heights were not sourced.

#### 2.4.3 Feet, pinch and crush points

**ISO 13854 minimum gaps (mm)** ([ISO 13854 sample](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)): body 500, head 300, leg 180, foot 120, arm 120, hand/wrist/fist 100, toes 50, finger 25. Use the gap for the largest body part that can enter. Allow for thick-soled boots and gloves. If the gap cannot be met, use other measures.

**Applied to a cart (derived):**
- **Wheel and swivel envelope:** at least 120 mm between tyre and the nearest fixed frame member at foot level, or full guarding. EN 1757 asks for a foot-protecting chassis profile per EN ISO 3691-1 ([EN 1757](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf)).
- **Handle to load or wall:** keep at least 100 mm of hand clearance behind the grip. The EN 1757 50 mm inset from the sides is a minimum.
- **Flag slots, divider rails, folding parts:** at least 25 mm finger gap. Alternatively make the gap too small for a fingertip to enter; the exact maximum is in ISO 13857 and is not verified here.
- **Brake pedals:** on the swivel end, outside the swivel envelope, operable by a booted toe.

### 2.5 Materials

**Steel vs aluminium (handbook E and ρ; derived ratios):**

| Property | Steel (S235) | Aluminium 6061/6063 | Consequence |
|---|---|---|---|
| E / ρ | 210 GPa / 7,850 | 70 GPa / 2,700 | specific stiffness 26.8 vs 25.9 MJ/kg, about equal |
| Same outer size, same mass (Al wall 2.9x thicker) | SHS 25x25x1.5 | 25x25x4.4 | Al EI = 0.55x steel |
| Bigger Al section | — | 40x40x1.5: 0.61 kg/m; 40x40x2: 0.79 kg/m | 1.5x / 1.9x the steel EI at 57% / 75% of the mass |
| Local stiffness and dents at equal mass per area | t | 2.9 t | plate stiffness ∝ E t³ gives about 8x stiffer walls in Al (derived) |
| Fatigue | endurance limit about 0.5 UTS for smooth specimens | no distinct limit; quoted at 5x10⁸ cycles | aluminium must be designed for a finite life ([Wikipedia](https://en.wikipedia.org/wiki/Fatigue_limit)) |
| Weld strength | parent strength kept with matching filler (inference) | 6061-T6 welds min 24 ksi (165 MPa) tensile, set by the heat-affected zone ([Fabricator](https://www.thefabricator.com/thewelder/article/aluminumwelding/aluminum-workshop-searching-for-4043-yield-and-tensile-strengths)) | Al welded frames lose a large share of T6 strength at every joint |
| Repair on location | any MIG or stick welder, tolerant of dirty prep (inference) | clean TIG/MIG, softened HAZ, rarely available on set (inference) | steel is field-repairable |
| Cost per kg (inference) | low | about 3–5x | — |

**Stainless 304/316 (inference).** About as heavy as carbon steel with similar E. No paint to chip. Galling of threads. Weld heat tint must be pickled. Higher cost. Worth it only for wet, salt or food environments.

**Extrusion systems (80/20, Item):**
- Anchor fasteners are the strongest internal joint but "do not brace external faces against torsional movement". Gusset brackets resist twisting and dynamic loads better and can be repositioned. For high loads 80/20 recommends both ([80/20](https://8020.net/fasteningmethods.html?cat=1321)).
- No slip ratings were published there.
- T-nut joints rely on friction and can creep under repeated impacts (inference). Add pinned or drilled positive stops at load-bearing joints, use triangulation (section 2.3), and re-torque after transport.
- Extrusion is excellent for adjustable fixtures and poor for frames that are dropped off kerbs (inference).

**Finishes:**
- Powder coat thins over sharp edges. Edge-retention powders reach about 2.5 mils (63.5 µm) on sharp edges. Oxides on laser-cut edges interfere with pretreatment. Rounding edges works but adds cost ([Coatings World](https://www.coatingsworld.com/issues/2019-05-01/view_technical-papers/powder-coating-advances-for-edge-corrosion-protection)).
- Edge radius: 0.5 mm is a reliable practical minimum for paint adhesion. Some steel-construction standards require 2.0 mm. Rounding of 0.1 mm is enough to prevent cuts ([ARKU](https://www.arku.com/en/blog/edgerounding-sheetmetal)).
- **Rule:** break all laser and saw edges to R0.5–2 mm and remove laser oxide before coating.
- Galvanising (inference): hot-dip galvanising of 1.5 mm closed tubes needs vent and drain holes at every closed section and can distort thin frames. A duplex finish (galvanise plus powder) gives the best chip-and-rust tolerance. Zinc-rich primer under powder is the cheaper option.
- Texture (inference): fine texture and hammertone powders hide weld ripples and impact chips better than gloss. Chips show steel only at sharp edges and corners, so radius them.

### 2.6 Transport

**Liftgate types** ([Liftgate Guide 101](https://liftgateme.com/blogs/liftgate-talk/liftgate-guide-101)):

| Type | Notes |
|---|---|
| Tuck-under | folds under the bed; frequent rear access |
| Rail | vertical lift; mid-size box trucks |
| Cantilever | stays level on sloped ground; can double as the door |
| Column | heaviest loads, high cycles |
| Pickup | compact |
| Side-loader | niche |

Platforms are steel or aluminium. Rated capacities and platform depths were not given in the sources read.

**Cart-side rules (inference):**
- The platform depth must exceed the cart length (1.32 m) plus the operator, about 1.8 m, or the operator stands beside the cart.
- Total-lock the casters before the lift moves, and use the platform's roll stops.
- The cart rides lengthwise.
- The sideways tip limit (13.5–16.5°) is the binding case when the lift platform is tilted.
- EN 1756-1 governs tail-lift design but was not read.

**Load securing:**
- US 49 CFR 393: tie-downs must withstand 0.8 g forward, 0.5 g rearward and 0.5 g lateral against breaking strength; and 0.435 g / 0.5 g / 0.25 g against WLL.
- Aggregate WLL must be at least 50% of the article weight. A direct tie-down counts at ½ of its WLL; one passing over the top to the opposite side counts at full WLL.
- Unmarked 2 in webbing has a WLL of 2,000 lb (910 kg).
- Articles likely to roll "must be restrained by chocks, wedges, a cradle or other equivalent means" ([eCFR 49 CFR 393 Subpart I](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-I)).

**Worked example (derived).** 250 kg at 0.8 g forward needs 1,962 N of restraint, and 1,226 N at 0.5 g sideways. Because the cart tips at 0.30 g sideways, use:
- two straps from the wall E-track over or around the **top rail**, pulling the cart against the van wall or a padded bulkhead;
- plus wheel chocks or a floor strap at the base;
- plus total-lock brakes.

The aggregate rule (at least 125 kg WLL) is easily met with two 2 in straps. The binding issue is where the straps attach, not their strength. **Design consequence:** provide strong, smooth lashing points or rails near the top rail (about 1.4–1.6 m) and near the base.

**Vibration and fasteners:**
- Localised slip at the bolt or nut contact surfaces lets a nut rotate in its preferred direction. In the Junker test (DIN 65151) most fasteners lose significant or complete clamp load "within a few seconds" ([Machine Design](https://www.machinedesign.com/fastening-joining/article/21831938/proper-fastener-selection-and-application-are-key-to-bolted-joints-that-wont-loosen-or-lose-clamping-force); test described by [Bolt Science](https://www.boltscience.com/pages/junkerstest.htm)).
- Spring and split washers are ineffective. Nylon inserts degrade at high temperature. Wedge-locking washer pairs keep the bolt in tension ([Machine Design](https://www.machinedesign.com/fastening-joining/article/21831938/proper-fastener-selection-and-application-are-key-to-bolted-joints-that-wont-loosen-or-lose-clamping-force)).

**Fastener rules for caster plates (M10 on 200 mm, M12 on 260 mm per [Basics H41](https://www.basicscastors.co.uk/wp-content/uploads/2025/04/Data-Sheet-H41-2025-Pneumatic-Tyre-Castors.-Plate-fix.-200mm-260mm.pdf)) and accessories (inference):**
- Class 8.8 bolts torqued to spec.
- Wedge-lock washers or all-metal prevailing-torque nuts.
- Weld nuts or thick (at least 5 mm) mounting plates. Never bolt through 1.5 mm tube walls unsleeved.
- Witness-mark the nuts.

### 2.7 Noise on sound stages

**Sourced:**
- Soft treads run more smoothly and quietly on hard floors. Hard wheels are louder, especially over uneven ground, and are quiet only on soft floors or at low loads. Tente offers a hard polyamide tread on a soft core as a quiet hard wheel ([Tente movement noise](https://www.tente.com/en-hk/know-how/movement-noise)).
- Plain bearings add rolling resistance ([INRS](https://mdpi.com/2313-576X/10/3/69)).
- No dB comparisons were found.

**Noise sources and fixes (inference):**

| Source | Fix |
|---|---|
| Hard treads over seams and grit | pneumatic, elastic rubber or soft PU at 60–75 Shore A; bigger diameter rides over seams |
| Worn or loose swivel heads (clack, flutter) | preloaded or kingpinless swivels; replace when play appears |
| Dry or plain bearings (squeal) | sealed precision ball bearings |
| Flags and frames rattling in steel slots | line slots and divider rails with UHMW-PE, rubber or felt; size slot widths so flags can't rattle |
| Loose accessories, chains, pins, hooks | rubber-sleeved pins, bungee pre-load, no free-hanging chains |
| Brake pedals | spring-loaded pedals that don't rattle |
| Thin sheet panels drumming | flanges and beads (section 2.3.6), or constrained-layer damping pads |

---

## 3. Standards list

| Number | Title (short) | What it covers | Binding for a one-off cart? |
|---|---|---|---|
| EN 1757:2022 | Industrial trucks, safety: pedestrian-propelled platform trucks | Platform trucks up to 500 kg: design forces (Table 1), handles and tillers, wheels to EN 12532, foot protection, brake, stability (Annex B), crushing points, marking | No (voluntary). Best benchmark for a cart; a maker selling carts would use it (inference). |
| EN 12527 / ISO 22878 | Castors and wheels: test methods and apparatus | Test rigs and procedures | No; caster supplier's matter |
| EN 12532 / ISO 22883 | Castors and wheels up to 1.1 m/s (4 km/h) | Load-rating test conditions (above) | No; buy casters rated to it |
| EN 12533 / ISO 22884 | Castors and wheels 1.1–4.4 m/s | Faster or towed use | No |
| EN 12528–12531 / ISO 22879–22882 | Furniture, swivel chairs, institutional, hospital-bed castors (mapping inferred) | Other applications | No |
| ANSI/ICWM-2018 | Vocabulary, performance and testing for casters and wheels | US caster ratings | No |
| ISO 11228-2:2007 + Amd 1:2022 | Ergonomics, manual handling: pushing and pulling | Risk assessment, force limits | No; employer risk-assessment tool |
| EN 1005-3 | Human physical performance: force limits for machinery operation | Operating-force limits | No; machinery only (inference) |
| EN ISO 13854 | Minimum gaps to avoid crushing | Gap table | No (machinery); good practice |
| EN ISO 13857 | Safety distances against reaching danger zones | Openings and reach | No |
| EN ISO 3691-1 | Industrial trucks: self-propelled trucks | Referenced by EN 1757 for the foot-protection profile | No |
| EN 1756-1 | Tail lifts for goods | Tail-lift design | Binds the tail-lift maker, not the cart (inference) |
| EN 12195-1 | Load restraint on road vehicles: securing forces | Lashing calculation | Not directly for N1 vans. National traffic law requires secured loads (Spain: Reglamento General de Circulación art. 14; inference) |
| 49 CFR 393 Subpart I | US cargo securement | g-levels, WLL rules, rolling cargo | Binding for US commercial motor vehicles only |
| ISO 12944-3 / ISO 8501-3 | Corrosion-protection design / edge and weld prep grades | Edge radii, weld prep | No; specify on drawings if wanted |
| ISO 1461 | Hot-dip galvanized coatings | Galvanising spec | No; cite if galvanising |
| EN 1090-2 | Execution of steel structures | Fabrication of CE-marked construction products | No; a cart is not a construction product (inference) |
| EN 1993-1-9 / EN 1999-1-3 / IIW | Fatigue design, steel and aluminium | Detail categories, S-N curves | No; design reference |
| DIN 65151 / ISO 16130 | Junker transverse vibration test | Fastener self-loosening | No |
| Reg. (EU) 2023/1230 (Machinery) | Machinery | Products with a drive other than direct human effort | Not applicable to a hand-pushed cart without powered lifting (inference) |
| Dir. 2009/104/EC (Spain RD 1215/1997); Dir. 90/269/EEC (Spain RD 487/1997) | Use of work equipment; manual handling | Employer duties | Binding where workers use the cart (inference on scope for an autónomo) |

---

## 4. Still unknown

- **EN 1757:2022 details:** Annex B stability angles and load positions, strength and overload test factors, parking-brake slope, crushing-gap clause. The "10° ramp test" is unconfirmed.
- **ANSI/ICWM-2018 numeric test parameters** (speed, obstacle height, cycles, impact test).
- **US liftgate capacities and platform depths by type; EN 1756-1 content** (roll stops, platform tilt, rated load centre).
- **E-track and logistic-strap WLLs**; quantitative Junker comparisons of locking methods.
- **Real rolling coefficients for caster-size pneumatic tyres** on concrete, plywood stage, carpet, grass and gravel, including tyre-pressure effects. Car-tyre values were used as a proxy. No carpet data at all.
- **Swivel start forces and torques; tyre vertical stiffness** (δst = 1–15 mm was assumed for the impact factors).
- **Measured CoG height and inertia of the loaded cart** (uniform-box assumption); **Sprinter load-floor height** (0.55–0.75 m range assumed; measure it).
- **Van-transport vibration spectrum** (e.g. ASTM D4169 / ISTA truck PSD) and a fatigue check of 1.5 mm SHS welded joints against it.
- **ISO 13857 small-opening dimensions** (finger exclusion) and **EN 1005-3 force values**.
- **Noise:** dB data by tread and floor; also confirm the Tente/Blickle "running noise" scales.
- **80/20 and Item joint slip loads**; aluminium 6061/6063 HAZ yield (only the 24 ksi weld tensile was verified).
- **HSE RR9 roll-container numbers** (closest analogue for tall carts; the report PDF was not read).
- **Which end the swivels go:** no authoritative source found; section 2.1.6 is reasoned.
- **The flange I, gusset and tension-field figures** are hand models; validate in FEA or by a racking test of the first frame (inference).

---

## 5. Sources

1. [Hamilton Caster: White Paper, Rolling Resistance](https://www.hamiltoncaster.com/Portals/0/blog/White%20Paper%20Rolling%20Resistance.pdf)
2. [Elesa: RE.F1 wheel datasheet with rolling-resistance table](https://www.elesa.com/siteassets/PDF/PDF_US/RE.F1.pdf)
3. [Gille & Clerc-Urmès (INRS), Safety 2024, 10(3), 69: wheel resistive force on floors](https://mdpi.com/2313-576X/10/3/69)
4. [Engineering ToolBox: Rolling resistance](https://engineeringtoolbox.com/rolling-friction-resistance-d_1303.html)
5. [Feynman Lectures: wheel-and-block solution](https://www.feynmanlectures.caltech.edu/info/solutions/wheel_and_block_sol_2.pdf)
6. [Blickle: Material description for wheel treads](https://www.blickle.us/en-us/service/guide/material-description-wheel-treads)
7. [Blickle: Classification of wheels and casters (EN 12532/12533 test conditions)](https://www.blickle.us/en-us/service/guide/classification-wheels-casters)
8. [Tente: IEP 300x55 technical information](https://www.tente.com/media/03/19/6b/1783725399/TI_199837180_IEP300x55_25HL60_en_gb.pdf)
9. [Tente: Movement noise know-how](https://www.tente.com/en-hk/know-how/movement-noise)
10. [Basics Castors: Data Sheet H41, pneumatic castors 200/260 mm](https://www.basicscastors.co.uk/wp-content/uploads/2025/04/Data-Sheet-H41-2025-Pneumatic-Tyre-Castors.-Plate-fix.-200mm-260mm.pdf)
11. [Caster Concepts: Swivel lead and caster performance](https://casterconcepts.com/blog/casters/swivel-lead-impact-caster-performance)
12. [Caster Concepts: 3 causes of caster flutter](https://configurator.casterconcepts.com/blog/casters/3-common-causes-of-caster-flutter-and-5-ways-to-correct-it/)
13. [Wikipedia: Caster](https://en.wikipedia.org/wiki/Caster)
14. [MHI/ICWM: Casters, Wheels and Accessories Guide 101](https://og.mhi.org/downloads/industrygroups/icwm/ICWM-Caster-and-Wheel-Guide-101.pdf)
15. [MHI Solutions: ICWM-2018 standard update](https://www.mhisolutionsmag.com/?p=2096)
16. [Douglas Equipment: Caster load ratings (ANSI MH28.3) explained](https://douglasequipment.com/blog/caster-load-ratings-ansi-mh283-explained)
17. [Colson: Caster combination trucks](https://www.colsongroup.com/resources/caster-college/caster-combination-trucks/)
18. [Rollenbau: Technical guide / selection criteria](https://www.rollenbau.at/en/service/technischer_ratgeber.html)
19. [SIST EN 1757:2022 sample (iTeh)](https://cdn.standards.iteh.ai/samples/71103/c160e48356b2402090c545a3e8fabdea/SIST-EN-1757-2022.pdf)
20. [ISO 13854:1996 sample (iTeh)](https://cdn.standards.iteh.ai/samples/22598/44d1054ccf4f41e1adefb8020dbaaa13/ISO-13854-1996.pdf)
21. [HSE: Doing a push/pull risk assessment](https://www.hse.gov.uk/msd/pushpull/assessment.htm)
22. [Ohio BWC: Push/pull guidelines (Weston et al.)](https://dam.assets.ohio.gov/image/upload/info.bwc.ohio.gov/forms/PushPullGuidelines.pdf)
23. [Liberty Mutual tables, design goals (T. Bernard, USF)](https://health.usf.edu/-/media/v3/usf-health/COPH/Thomas-Bernard/Ergonomics/LMDesignGoalsMKS22.ashx)
24. [Garg et al. 2014: Psychophysical basis for max push/pull forces (CDC Stacks)](https://stacks.cdc.gov/view/cdc/194194)
25. [eCFR: 49 CFR 393 Subpart I, cargo securement](https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-I)
26. [LiftgateMe: Liftgate guide 101](https://liftgateme.com/blogs/liftgate-talk/liftgate-guide-101)
27. [Machine Design: fastener selection against loosening](https://www.machinedesign.com/fastening-joining/article/21831938/proper-fastener-selection-and-application-are-key-to-bolted-joints-that-wont-loosen-or-lose-clamping-force)
28. [Bolt Science: Junker vibration test](https://www.boltscience.com/pages/junkerstest.htm)
29. [Coatings World: Powder coating advances for edge corrosion protection](https://www.coatingsworld.com/issues/2019-05-01/view_technical-papers/powder-coating-advances-for-edge-corrosion-protection)
30. [ARKU: How much edge rounding does sheet metal need?](https://www.arku.com/en/blog/edgerounding-sheetmetal)
31. [The Fabricator: 4043 yield and tensile strengths (6061-T6 weld 24 ksi)](https://www.thefabricator.com/thewelder/article/aluminumwelding/aluminum-workshop-searching-for-4043-yield-and-tensile-strengths)
32. [Wikipedia: Fatigue limit](https://en.wikipedia.org/wiki/Fatigue_limit)
33. [White Rose: Fatigue of welded aluminium joints, review](https://eprints.whiterose.ac.uk/id/eprint/106901/1/Al_Fatigue_Review_Paper.pdf)
34. [80/20: Aluminum extrusion fastening methods](https://8020.net/fasteningmethods.html?cat=1321)
35. [HSE RR9: Safety of roll containers (summary only)](https://hse.gov.uk/Research/rrhtm/rr009.htm)

Calculation script (section properties, 3D frame model, stability, ramps): `/tmp/claude-0/-home-claude/9602ccc1-3395-5d39-a159-ad44ecd0fde2/scratchpad/calc/cart_calcs.py`
