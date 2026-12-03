"""
Steel 4x4 flag cart — parametric model, rev B (updated after industry research, 20 Oct 2026).
Based on Backstage G-01 MINI (8" caster version). All dimensions in mm.
Origin: x = length (push/handle end at x=0), y = width, z = up,
z = 0 at the underside of the base frame. Casters hang below z = 0.

Rev AD (3 Nov 2026, review of the mid bars, box and wheels; supervisor + 4 agents): under-floor box rebuilt as a folded U in 1.5 mm, open on
  both long sides (the 165 half crate enters sideways under the long tube: no lip), end walls lapped on the inner faces of 25x5 bars 1 and 3
  (now 343 / 1057; inside 706 = 2 x 345 bays + guide 16), then simplified (Edo): 20 lips both open sides, 192 deep, 16x16 guide across the floor,
  20x3 strap to bar 2, bolt-on. Casters 250 x 50-60 rubber class (295 tall, same 140x110 / 105x80 plate as the 200): box floor 103 AGL,
  break-over ~22° (on 200 mm the floor would be 43 AGL). Handles dropped 45 (grip ~1088-1255 AGL), gate 5 lower. Gel shelf: bed bars 20x5 on edge
  let in between the cage longs (10 lip), tie 30x3 flush with the bed on the divider heads (bars 1259), far plate L 1.5, open mouth (no gate, no cord:
  Edo runs his own cord). Pan 1315 x 527 x 50 lip, alu 2.0 riveted. Steel 62.3 + alu 4.7 + casters ~16 = ~83 kg rolling.

Rev AA (2 Nov 2026): back to the production cart + the gel shelf only. Dividers = 3 bars at the mouth + floor rods
  + top rods (no mid rods, no posts); all uprights 1.5; rim all round (push end rail 50x25 on edge too), no HDPE.
  The flag gate stays (Edo's request). About 64 kg rolling.
Rev Z (2 Nov 2026, weight): gel deck is an open shelf: rolls lie on the two bed bars and the far plate foot, kept
  apart by 5 elastic cords (Ø4 shock cord from Ø5 holes in the top end push down to Ø5 holes in the far plate);
  no PVC (-7.6 kg). Dividers in Ø8 round rod with a post at mid-length (as the production cart), bays 193.
  Top frame 1.5 wall, pan 1.5 mm, floor 1.0, caster bars 8 mm, far plate 1.5 mm. Light crates only on top.
Rev Y (1 Nov 2026, second review): divider uprights moved over the push end rail (x 9-25, plug-welded through the
  floor; they stood on bare 1.2 mm sheet), push uprights 25x25x2.0, handle reach 75 (62 mm finger clearance), gel gate
  bar 526 in 29-wide cups (3 mm play; was 0), gate tabs 44 apart with Ø11 / Ø9 holes (was 42, Ø10.5 / Ø8.2: paint
  closes it), PVC wall 3.0 (EN 1329 series B), tubes fixed with one blind rivet each.
Rev X (1 Nov 2026, production review): a 16x16 MID RAIL in every divider plane at the upper side-rail height
  (the top rails sat 36 mm above the flags, so nothing held the flags or mirrors sideways above the 16 mm floor rails);
  Ø12 clearance holes in the long sides over the outer caster-bolt row (that row sits under the tube: bolts could not
  protrude); floor + far-plate drain holes and the M5 rivnut holes modelled; HDPE strips in two pieces per bay.
Rev W (1 Nov 2026): pan supports equally spaced (x 445 / 875, three 410 clear spans) instead of under the
  middle crate's seams. Gel gate cups moved onto the push faces of the uprights so every tube mouth is clear
  and the PVC tubes can slide in from the push end after powder coating (captive, 1 screw each at the mouth bar).
Rev V (1 Nov 2026): top structure simplified from 12 crosswise members to 7. Pan supports 2 (the
  middle crate's seams) under a 2.5 mm aluminium pan. Gel bed 2 flat bars + the far plate: 3 mm, full height to the
  pan, with a 30 mm folded foot that carries the tube ends and the divider top-rail ends (replaces the deck-level
  far tube, the far bed bar and the divider top tie).
Rev U (1 Nov 2026): far-end floor lip. Far end rail is now 50x25x1.5 on edge like the long sides, so the floor has
  a 24 mm lip on three sides (open at the push end for loading); the floor and the divider floor rails stop
  against it. Short flags and cutters can no longer slide out under the lower far crossbar.
Rev T (1 Nov 2026): caster bar measured from the Backstage photo against the 8 in tyre: ~10 mm tall, a heavy
  flat bar, not a tube. Now flat bar 120x10 under the frame per axle, tapped M10 x4 per caster (bolts from below,
  no inserts). Base underside back to 256 AGL, overall 1704.
Rev S (1 Nov 2026): caster bars as on the Backstage G-01 MINI (photo): one RHS 120x40x2.5 laid flat UNDER the
  frame at each pair of wheels, full width, welded to both long sides; casters bolt straight to its underside
  with 4 x M10 into weld-in threaded bosses (no nuts, no sleeves, serviceable from below). Pads and the 50x25
  caster beams removed; the floor plane keeps the end rails + one 25x25 cross-member in the middle.
  Base underside now 286 AGL (+34), track 436 so the caster plates stay inside the body.
Rev R (1 Nov 2026): flag gate = swing bar across the push end (40x20 RHS with round knuckles), hinged on a
  permanent Ø10 pin on upright A, latched on upright B with an Ø8 ball-lock pin; band 992-1032 AGL clears
  mid-side and corner flag pins and the D-handles. Base back to 3 cross-members: two caster beams in 50x25x2
  laid flat on the caster lines (pad welded to the long side AND the beam, caster load straight into the beam)
  + one 25x25 in the middle. Divider floor rails stitch-welded to the floor as stiffeners.
Rev Q (1 Nov 2026): clean cart. Retention rod and its sleeves removed (nothing across the open end, as
  the production cart; strap for transport). Catch tabs removed: accessory stations become Ø9 holes drilled
  in the upper rails when an accessory is fitted; hooks pin into the rail wall. Gel gate is a lift-off bar
  that drops into two welded U-pockets (no pins, no bosses). Base: 5 cross-members, two of them on the
  caster lines, so each caster pad is welded to the long side AND a cross-member.
Rev P (1 Nov 2026, design review): deck-frame long members cut between uprights (were modelled through
  them, cut list said 1320 -> 1270); gel gate modelled as a tube (was a solid bar, +1.1 kg on paper);
  caster plate turned 4 in across so it sits inside the body, pad 125x110x6, 2 bolts per caster through
  the base rail in welded sleeves + 2 on weld nuts; retention rod runs in welded Ø21x2 sleeves through the
  uprights. Weight: floor 1.2 mm, top pan 2.0 mm aluminium (riveted), gel bed bars 30x3.
Rev O (1 Nov 2026): accessories moved to their own document; load plan (28 flags + 2 mirrors).
Rev N (31 Oct 2026): accessory system rebuilt to industry practice. Hang stations = catch tabs on the
  upper rails (far F1-F2, sides S1-S4); accessories saddle-hook over the rail, bear on the lower rail, locked
  by Ø8 ball-lock pins. Combo rack = one rigid far-end module (foot tray + 3-slot bar + locking bar).
  24x36 side basket replaced by a slim side flag box (7x 24x36 + 7x 18x24, 120 deep). Horizontal baby
  pins removed; 4 vertical 5/8 pins at top corners. Bumpers 20 mm steel-insert on weld-through M8 bosses.
Rev M (26 Oct 2026, design freeze for quotes): raised top frame 25x25x2.0; caster pads 130x125x6
  for 4 x 4 1/2 in plates; 8 in 4-ply 2.80/2.50-4 pneumatic casters ~113 kg each (payload label ~270 kg);
  removable Ø16 flag-retention rod at the open end; 30 mm gussets at open-end top corners.
Rev L (21 Oct 2026): accessories re-based on the Backstage 2023 catalogue: 24x36 net basket = B-02D
  (267 x 705 x 781, double, 17 flags) and a MINI CS-3-style notched combo holder; both drop onto a universal
  2-pin mount (5/8 in baby pins, 515 spacing, same height on far end and both long sides).
Rev K (21 Oct 2026): accessories - hang-on combo-stand rack (far end, 3 stands), hang-on 24x36
  flag basket (side A), 8 bolt-on rubber corner bumpers on M8 rivnuts. Racks use J-hooks over the
  existing rails + M8 T-knob, no permanent brackets.
Rev J (21 Oct 2026): gel deck under the crates: 6 PVC tubes (1x OD90 + 5x OD75, 1288 long) on a
  flat-bar bed at the old top-frame level, loading from the open push end behind a flip-down gate;
  top frame + pan raised 98 mm (overall ~1700); flags keep 1273 clear.
Rev I (21 Oct 2026): D-rings removed.
Rev H (21 Oct 2026): top pan sides 25 mm (1 in, Backstage spec); top frame raised 25 mm so overall
  height stays 1602 and floor -> underside of top frame = 1273 (drawing 50 1/8 in).
Rev G (21 Oct 2026): top pan carries 3 milk crates (1.2 mm pan + 4 cross-members at crate seams);
  4 weld-on lashing D-rings on the top-frame outer faces that flip up above the pan lip.
Rev F (21 Oct 2026): checked vs drawing pixels: handle outer 168 tall x 71 reach, bottom level
  with upper side rail, full-round D (R58); floor on top of 1 in end rails/cross-members (27 mm up,
  flush at the open end, as photo + 50 1/8 in dim); long sides 50x25 rise ~23 mm above floor.
Rev E (21 Oct 2026): weight matched to Backstage (~62 kg with casters): rim wall 1.5,
  floor 1.5, top pan 1.0, HDPE 3.
Rev D (21 Oct 2026): measured from the Backstage studio photo (scale from 1594 mm height,
  checked against the 8" tyre): uprights 1" (24 mm) sq, dividers 5/8" (16 mm) sq at ~57 c/c,
  bays 182/41/40/176, tray rim ~2", top pan side ~2", rails ~900 / ~1105 mm AGL, solid tray floor.
Rev C (20 Oct 2026): push/divider end OPEN for loading, far end closed by crossbars;
  dividers = bars at push end + lengthwise top & floor rails; 180/35/35/180 bays; asymmetric casters;
  rails re-scaled from drawings.

Rev B changes vs rev A:
  - width 533 -> 540 (catalogue 21 1/4"); 4 bays, 3 dividers (as original)
  - base 30x30x2 sq tube perimeter + cross-members at ~330 pitch, 1.5 mm floor on top
  - HDPE wear strips in flag bays; 40 mm tray lip on sides + push end
  - far end OPEN (no crossbars) so flag pins can stick out / flags load from that end
  - divider fences (2 uprights + floor rail + top rail), bolt-in
  - full-size top gel pan 1315 x 527 with 25 mm lip, sitting on the top frame
  - bolt-on caster pads 125 x 110 x 6, flush with the sides; 8" casters 254 mm overall

Run:  python3 cart_model.py   -> writes cart_steel.step, cart_steel.stl, parts.json
"""
import json
import cadquery as cq

# ---------------- PARAMETERS (edit these) ----------------
P = dict(
    rev="AD",
    top_t=1.5,         # rev Z: light crates only, 25x25x1.5 (was 2.0: a person standing on it)
    retain_rod=False,  # rev Q: no rod through the uprights
    mouth_bar=dict(sec=(25, 12), zc=583, gap=1, keeper=(15, 5), cap=15, back=25, mag=(10, 4.5), catch_mag=(13, 4.5), catch_x=-7, park_z=200, park_proud=0.8, stop=(50, 3, 200), stop_lap=19,
                   pivot=dict(hole=10.3, sleeve=(10, 7), rivnut=(9, 13, 1.0, 11), bolt=(6, 25), head=(10.5, 3.3), washer=(18, 1.6))),   # Edo (8 Nov): retaining bar across the flag mouth, flat 25x12 ON EDGE in front of the push posts; bolted at post A as a pivot (it can't get lost), swings DOWN in the push-face plane to open (up would hit handle A) and hangs on post A on a Ø10 magnet; closed, its far end tucks up under keeper B (the laser-cut J, fitted upside down) held by a Ø13 pot magnet
    flag_gate=False,   # Edo (3 Nov): gate PARKED, "forget about the hatch for now". Last design (barrier arm, M10 hinge bolt at A, gravity pawl at B, pot magnet) kept in the code: set True to bring it back
    gate_magnet=(300, 16, 5),              # Edo (round 2): pot magnet Ø16 x 5 flush in post A's push face at z 300, under the hanging arm (its back face is 1 off the post)
    gate_z=725, gate_sec=(20, 40, 2.0),    # arm bottom above the under-frame underside (centre z 735 = 1030 AGL); RHS height x depth x wall: 20 tall, 40 along x (the flag push is on the strong axis; hanging, the arm stays inside the post width)
    catch_tabs=False,  # rev Q: no welded tabs; hang stations are drilled when accessories are fitted
    far_module=None,     # far end (stations F1-F2): "combo" = E1 combo-stand rack, "basket" = E2 24x36 net basket, None
    combo_slots=3, combo_pitch=165, combo_slot_w=44,   # 3 combos, risers up to Ø40 (measure yours)
    acc_box=False,     # ACCESSORY S1: side flag box 7x 24x36 + 7x 18x24, hangs on long side A (S1 + S4)
    box_depth=120, box_h=(420, 620),     # inside depth (7 flags), wall heights 18x24 / 24x36 compartments
    top_pins=False,    # 4 vertical 5/8 in baby pins at the top-frame corners (sockets for receivers)
    far_stations=(85, 455),                # y of the far-end hang stations (catch tabs on upper crossbar)
    side_stations=(160, 530, 790, 1160),   # x of the long-side hang stations (both sides), 370 pitch pairs
    bumpers=False,     # 8 steel-insert rubber corner bumpers on M8 weld-through bosses
    bumper_t=20,
    L=1320,            # body length (52")
    W=540,             # body width (21 1/4")
    H=1299,            # under-frame underside -> top of the cage top frame = Backstage's top frame, 1247 above the floor (1274-1299); flags 1219 + 28 clear
    gel_rise=90,       # Edo 4 Nov: 34 lower (was 124): pan frame 90 above the cage frame; 100 clear from the gel base to the pan floor (thickest items: Ø64 rolls, the 89 reflector box)
    gel_tubes=(90, 75, 75, 75, 75, 75),    # (rev J-Y) PVC tubes; rev Z: gel_shelf replaces them with cord lanes
    gel_shelf=True, gel_lanes=6, cord_d=4, far_plate_t=1.5, roll_d=50,
    gel_wall=3.0, gel_len=1286,            # rev Y: EN 1329 series B wall (what the shops stock); 2.3 PN6 pressure pipe saves 1.5 kg
    gel_bed_x=(380, 685, 990),             # rev AD gel sheet: bed bars near the roll's quarter points (rolls x 74-1294); the far plate foot carries the far ends. Check 4 Nov: third bar mid-span under the base plate (605 span sagged 5-9 mm under a 1 kg short roll; now 348 max)
    gel_base=1.5,                          # Edo 4 Nov: perforated aluminium base plate on the gel shelf (rolls no longer bridge open bars over the flags); everything under it drops 1.5 so the bed level stays
    gel_bar_in=(15, 5, 11.5),              # bar tops 11.5 below the longs' tops = under the 1.5 base plate; the roll bed (plate top) stays 10 below (the 10 lip).                # recheck 4 Nov: 15 tall (was 20) so a 1219 flag crossing the stopper clears bar 1 by 8-11, not 3-6. rev AD review: bed bars 20x5 ON EDGE, LET IN between the cage longs with their tops 10 below the longs' tops, so the longs form a 10 mm side lip (rolls cannot roll off the open sides)
    far_plate_return=10,                   # rev AD review: 10 return at the top of the far plate toward the far end (stops the 1.5 panel drumming); plate = foldable L, no drains
    gel_gate=False,                        # Edo: no steel gate for the gels (rev AD; the lift-off bar and its cups are gone)
    gel_lane_cords=False,                  # Edo (rev AD): the rope was never meant as lane dividers across the shelf; no lane cords, no anchor bar
    gel_mouth_cord=None,                   # Edo (3 Nov): no cord, no rings: the mouth is open; the 13 step on the tie and the far plate hold the rolls. (Earlier: (8, 25) = Ø8 shock cord 25 above the bed on D-rings: one Ø8 shock cord with coated hooks across the mouth, 25 above the bed (catches a bare core OD >= 28), on two bought D-rings 25 x Ø5 welded to the push posts' push faces
    gel_tie=(30, 5), gel_tie_flush=True, gel_anchor=None,   # Edo (3 Nov): no roll stopper: the tie's top is flush with the bed (the divider bars stop 13 lower to make room); he adds his own cord across the mouth   # rev AD: 40x4 tie across the three divider bar heads at the mouth (z 1299, between the posts); 25x5 on edge between the push posts at the pan level = cord anchors + pan edge
    ground=294,        # Edo 6 Nov: PNEUMATIC 260 casters (Alex 4-0926 braked swivel + 4-0925 rigid, 294 tall per datasheet). Was 291 (Alex 10ZVFD250-BSR). Rev AD production (3 Nov): bought casters are Alex 10ZVFD250-BSR braked swivel + 17ZV250-BSR rigid, 291 tall (was 295 for Blickle VWPP 250, which has no braked 250); was 235 with 200 mm. The plate bolts straight to the band underside, as the original
    base_h=25, base_w=25, base_t=1.5,      # rev AC: under-frame 25x25 (posts start at z 25); legacy 50x25 rim frame when tray=False
    end_h=25,                              # end rails + cross-members: 25x25x1.5, floor sits on top
    cross_x=(343, 700, 1057),                       # 25x5 bars on edge inside the under-frame; bars 1 and 3 carry the under-floor box (inside 706 between their inner faces = 2 x 345 bays + 16 guide), bar 2 takes the box strap; spans 315.5/352/352/235.5
    caster_bar=(175, 6, 0),                # Edo 6 Nov (pneumatic): 175 = the 260 pneumatic's plate length (175 x 140, holes 140 x 105). Was 140: flat bar 140 (along the cart) x 6, LET INTO the under-frame band flush with its underside (original: plate directly on the band); 140 because the rigid caster's 105 pitch runs across the bar
    caster_plate_rigid=(175, 140),         # pneumatic rigid: same 175 x 140 plate (was 146 x 107)
    caster_bar_in=True, caster_notch_clear=0.5, caster_nut=(14, 6.5), caster_nut_hole=10.6,  # pneumatic: Ø10 caster holes = M8: DIN 929 M8 (14 AF, 6.5 tall) in Ø10.6 (pilot 10.5). Was M10 (17 AF) in Ø12.6. 8 x weld nuts on top of the bar (outer row sits inside the long tube cavity): full thread, nothing below the band
    tube=25, tube_t=1.5,                   # frame: 25x25x1.5 square tube
    div=16, div_t=1.5, div_rod=False, div_strip=None, div_style="griphouse", divider_mid=(837,),   # rev AC: three 16x16x1.5 bars at the mouth at 58 c/c (Spanish stock; 15x15 is not), same section as floor + top strips (Backstage: ~1/2 in square at 57)
    divider_post_x=(),
    hdpe=False, tray=True, tray_t=2.0, tray_rim=50, tray_push_rim=0, div_setback=2, tray_plug=dict(x=(14, 1306), y=(115, 241, 299, 425), d=8), cross_flat=True, under_box=dict(depth=192, t=1.5, lip=20, hem=8, tab=18, play=5, strap=(20, 3), bolt_y=(100, 440), tether=20, end_clear=1, guide_clear=3, drains=False, bungee=True),   # recheck 4 Nov: box 707 (1 clear each end), tabs 18 tall and 5 in from the longs (clear of the floor stitches and the bar-to-long fillets)   # rev AC: folded 2.0 tray with a 50 rim (both sides + far end), flush push end, on a 25x25 under-frame (Backstage drawings)            # rev AA: as the production cart: bare tray with a rim all round, flags tip in over the lip
    far_plate_foot=True,  # rev V: 3 mm gel-deck far plate with folded foot replaces the deck-level far tube
    divider_tie=False,    # rev V: divider top rails end under the far gel-bed bar
    far_lip=True,      # rev U: far end rail 50x25 on edge (lip on three sides of the floor)
    floor_t=1.5,                           # floor sheet on top of end rails/cross-members (flush at open end); rev P 1.5 -> 1.2
    wear_t=3,                              # HDPE wear strip thickness
    pan=(1315, 527, 50, 2.0),              # rev AD pan sheet: as measured, 1315 x 527 with a 50 lip (lip top 1588 AGL on the original's 200 casters); ALUMINIUM 5754 2.0 mm, riveted to the pan longs (4.7 kg; steel 1.2 would be 8.2). Was 25 lip alu 1.5 (rev P-Z)
    pan_alu=True,                           # False = 1.2 mm steel welded pan (+3.5 kg)
    gel_bar=(30, 3),                       # gel bed flat bar section (rev P, was 40x4)
    rod_sleeve=True,                       # Ø21x2 sleeves welded through the push uprights for the retention rod
    rod_z=760,                             # rod centre above base underside: between the rails, 120 above a mid-side flag pin (639)
    pan_supports=(),                       # recheck 4 Nov: removed (not on the reference; the 2.0 alu pan is stiffer than its 1.2 steel pan). Was (445, 875), rev W: 20x20x1.5, equally spaced: 3 clear pan spans of 410. P, not on the original (its CAD draws nothing under the pan): they keep a 1.2 floor flat; a 2.0 pan (+4.6 kg) would not need them
    cups_out=True,                         # rev W: gel gate cups on the push faces of the uprights (tube mouths clear)
    # divider_mid set above (griphouse style)                        # rev X: mid rail(s) in each divider plane, z of the underside (= upper side rail / far crossbar)
    caster_bolt_clear=12,                  # rev X: clearance holes in the long sides' bottom wall over the outer caster-bolt row
    floor_drain=None, plate_drain=8,       # Edo 5 Nov: no drain holes (was Ø8 floor drains) (review: Ø10 lets a 3/8 in flag rod catch), far plate drains
    hdpe_split=True, hdpe_gap=6,           # rev X: HDPE strips in two pieces per bay (thermal movement)
    rivnut_x=(60, 330, 600, 690, 960, 1230),  # rev X: M5 rivnut positions per bay (Ø7 in the floor, Ø8 in the HDPE)
    crate=(483, 330, 280), n_crates=3,     # milk crate outer (across, along, tall); 19x13x11 in, worst case
    dring_x=(),                            # D-rings removed in rev I (were at x=100, 1220 on both long sides)
    dring=(10, 50, 60),                    # rod dia, inside width, straight leg height
    rail_z=(570.5, 837),                   # rail bottoms. Upper: 810 above the floor (z 27), as measured on the original. Lower: Edo (11 Nov) dropped it 64.5 to the closed retaining bar's height (z 570.5-595.5, 543.5 above the floor) so one line runs right round the cart; was 635 (608 above the floor, the original's)
    rail_rhs=(25, 25, 1.5),                # Edo 4 Nov (recheck): side rails in the frame's own 25x25x1.5 tube, flush inside and out (flat 25x5 bent for good at ~18 kg sideways); far crossbars stay flat
    rail_flat=(25, 5),                     # rails and far crossbars as flat bar 25x5 on edge, flush with the outer faces (original: flat bar, 24 tall)
    far_upper_h=50,                        # the upper far crossbar is 50 tall on the original (two 25 bands, 813-863 above the floor): flat 50x5 on edge
    far_upper_dz=-12.5,                    # Edo (11 Nov): keep it 50, centred on the 25 upper side rail (12.5 above and below its line) so the levels read as in line; was bottom-aligned (0)
    far_tabs=None,                         # Edo: no hook-keeper tabs (the original has three on the upper far crossbar; nothing will hang there)
    top_longs_only=True,                   # original: the top is two longs on the posts, no end members; the pan spans between them
    show_load=False,   # drawing only: 4x4 flags + mirrors as fit-check ghosts
    flag_t=12.5, flag_clear=4,             # 4x4 flag on a 3/8 in frame incl. sewn fabric; slide clearance per bay
    mirror=(1067, 32),                     # 42x42 in mirror board face, thickness incl. folded yoke (assumed)
    mirror_lining=2,                       # felt/rubber tape on the mirror-slot rails, each side
    bays=(153, 68, 68, 153),               # 13 Nov (Edo): both board slots 68 for the C-100 frame (60 measured, pads and yoke included, + 2 x 2 felt + 4 play); bays 153 = 11 flags each. Was 163 / 58 / 58 / 163 (11 Nov), 179 / 42 / 42 / 179 (Backstage drawing: bay 178 / bar 12 / slot 44)
    far_end_rails=True,                    # far end closed by 2 crossbars (flag stop)
    push_end_rails=False,                  # push/divider end OPEN: flags slide in between divider bars
    wheelbase=1078, track=406,             # Edo 6 Nov (pneumatic): track 406 = kingpins 67 in from the sides so the 140-wide plate stays inside the 540 body (3 out, as before); was 436.
                # Edo 5 Nov: far caster bar 12 inboard so the 250 tyre ends flush with the far face (the original's 8 in wheel sits ~11 inside; 23 inboard would leave 5 to the crate box). Was 1090: kingpin to kingpin 1090 (the catalogue's 1024 is wheel to wheel with the swivel trailed inward); track measured 438-445, 436 keeps the outer bolt row mid-tube
    caster_x_push=117,                     # swivel KINGPIN from the push face (drawing: 117; the wheel trails to 183 or 52); far plate 113 from the far face
    wheel_d=260, wheel_w=85,               # Edo 6 Nov: 260 x 85 pneumatic (3.00-4 class), 4-ply, metal rim, ball bearing. Was 250 x 60 rubber.
                  # rev AD: 250 x 50-60 rubber-class caster, same 140x110 / 105x80 plate as the 200 (true 260 pneumatics move to 175x140 plates: not this)
    caster_plate=(175, 140, 5),            # pneumatic: 175 x 140 per datasheet; thickness NOT on the datasheet, 5 assumed (bolt length works for 1-7). Was 140 x 110 x 4 (BSR)
    caster_holes=(140, 105),               # pneumatic: 140 along the cart x 105 across, Ø10 on the caster (M8). Was 105 x 80.
                   # bolt pattern: 105 along the cart x 80 across (Blickle slots 105 x 75-80, LAG / Alex PU 105 x 80), Ø11 on the caster, M10 tapped in the bar
    pad=(125, 110, 6),                     # welded pad under base corners (rev P: 2 bolts through the rail, 2 on weld nuts)
    handle_z=(688.5, 1043.5),              # Edo (4 Nov): Grip House-style tall loop. Leg centrelines; outer 676-1056 = 967-1347 AGL, centred on the original's handle (1157 AGL) so the push height stays and taller crew get more grip
    handle_out=63.5, handle_d=25, handle_r=45,   # GH read off its side photo (its 25 frame tubes / 608 half-flag rail as scale): ~350-383 x 71-78 outer, tube ~Ø25 (the grip only looks thin from glare), bends ~R40-45 c/l. Ours: Ø25x2, R45 c/l (R40-50 ok), 380 x 76 outer, 51 finger clearance. Was rev AD: original loop 168 x 71, Ø25 R58
    push_upright_t=1.5,                    # 1.5 wall as the original (16 ga); rev Y had 2.0, reverted with the weight pass
)
STEEL = 7.85e-6   # kg/mm^3
ALU = 2.70e-6
HDPE = 0.95e-6
PVC = 1.40e-6
RUBBER = 1.20e-6


def _cyl(r, h, pnt, dirv):
    return cq.Workplane().add(cq.Solid.makeCylinder(r, h, cq.Vector(*pnt), cq.Vector(*dirv)))


def box(x0, y0, z0, dx, dy, dz):
    return cq.Workplane("XY").box(dx, dy, dz, centered=False).translate((x0, y0, z0))


def tube(x0, y0, z0, dx, dy, dz, t):
    """Hollow rectangular tube; hollow along its longest axis."""
    outer = box(x0, y0, z0, dx, dy, dz)
    dims = [dx, dy, dz]
    ax = dims.index(max(dims))
    inner = [d - 2 * t for d in dims]
    inner[ax] = dims[ax] + 2
    off = [t, t, t]
    off[ax] = -1
    return outer.cut(box(x0 + off[0], y0 + off[1], z0 + off[2], *inner))


parts = []


def add(name, group, wp, section=None, length=None):
    parts.append(dict(name=name, group=group, wp=wp, section=section,
                      length=round(length, 1) if length else None))


def build(p=P):
    parts.clear()
    L, W, H = p["L"], p["W"], p["H"]
    bh, bw, bt = p["base_h"], p["base_w"], p["base_t"]
    a, t = p["tube"], p["tube_t"]
    d, dt = p["div"], p["div_t"]
    ft = p["floor_t"]
    sec_base = f"Rect tube {bh}x{bw}x{bt}"
    sec_tube = f"Sq tube {a}x{a}x{t}"
    sec_div = f"Sq tube {d}x{d}x{dt}"
    eh = p["end_h"]
    sec_end = f"Sq tube {eh}x{eh}x{bt}"
    low = p.get("floor_low", False)
    zf = (a + p["tray_t"]) if p.get("tray") else (ft if low else eh + ft)   # top of the floor

    # --- Base ---
    if p.get("tray"):
        # rev AC, as the production cart (Backstage G-01 MINI drawings): a 2.0 mm folded tray with a 50 mm rim on both
        # long sides and the far end, flush at the push end, sitting on a 25x25 tube under-frame; flat caster bars under it.
        tt, rim = p["tray_t"], p["tray_rim"]
        ufA, ufB = tube(0, 0, 0, L, a, a, t), tube(0, W - a, 0, L, a, a, t)
        sec_uf = sec_tube
        if p.get("caster_bar_in"):
            cbx_, cbh_ = p["caster_bar"][0], p["caster_bar"][1]
            for xc_ in (p["caster_x_push"], p["caster_x_push"] + p["wheelbase"]):
                nw_ = cbx_ + 2 * p.get("caster_notch_clear", 0)                       # review 02 (foreman): notch 141 for a 140 bar, 0.5 each side for the butt weld
                ufA = ufA.cut(box(xc_ - nw_ / 2, -1, -1, nw_, a + 2, cbh_ + 1))   # slot through the bottom of the tube: the caster bar passes through, flush underneath
                ufB = ufB.cut(box(xc_ - nw_ / 2, W - a - 1, -1, nw_, a + 2, cbh_ + 1))
            sec_uf = sec_tube + f", slotted {cbx_} x {cbh_} at each axle for the let-in caster bar"
        elif p.get("caster_bolt_clear"):
            cy0_ = (W - p["track"]) / 2
            for xc_ in (p["caster_x_push"], p["caster_x_push"] + p["wheelbase"]):
                for dx_ in (-p["caster_holes"][0] / 2, p["caster_holes"][0] / 2):
                    ufA = ufA.cut(_cyl(p["caster_bolt_clear"] / 2, t + 2, (xc_ + dx_, cy0_ - p["caster_holes"][1] / 2, -1), (0, 0, 1)))
                    ufB = ufB.cut(_cyl(p["caster_bolt_clear"] / 2, t + 2, (xc_ + dx_, W - cy0_ + p["caster_holes"][1] / 2, -1), (0, 0, 1)))
            sec_uf = sec_tube + f", 4 x Ø{p['caster_bolt_clear']} in the bottom wall over the outer caster bolts"
        add("Under-frame long A", "base", ufA, sec_uf, L)
        add("Under-frame long B", "base", ufB, sec_uf, L)
        add("Under-frame end push", "base", tube(0, a, 0, a, W - 2 * a, a, t), sec_tube, W - 2 * a)
        add("Under-frame end far", "base", tube(L - a, a, 0, a, W - 2 * a, a, t), sec_tube, W - 2 * a)
        for i, xc in enumerate(p["cross_x"], 1):
            if p.get("cross_flat"):
                add(f"Under-frame cross bar {i}", "base", box(xc - 2.5, a, 0, 5, W - 2 * a, a), "Flat bar 25x5 on edge (practice, not on the original)", W - 2 * a)
            else:
                add(f"Under-frame cross {i}", "base", tube(xc - a / 2, a, 0, a, W - 2 * a, a, t), sec_tube, W - 2 * a)
        # tray: floor on top of the under-frame, corners notched for the posts, walls 50 up on three sides
        fl = box(0, 0, a, L, W, tt)
        for cx_, cy_ in ((0, 0), (0, W - a), (L - a, 0), (L - a, W - a)):
            fl = fl.cut(box(cx_ - 2, cy_ - 2, a - 1, a + 4, a + 4, tt + 2))   # 27x27 notch: 2 mm clearance round the post (review: tray goes on before the posts)
        fl = fl.union(box(a + 2, 0, a + tt, L - 2 * a - 4, tt, rim)).union(box(a + 2, W - tt, a + tt, L - 2 * a - 4, tt, rim))   # side walls, 2 clear of the posts (recheck: 1266)
        fl = fl.union(box(L - tt, a + 2, a + tt, tt, W - 2 * a - 4, rim))                                                  # far wall (486)
        if p.get("tray_push_rim"):   # Edo (3 Nov, Grip House): a stopper at the mouth, 25 tall. Edo (11 Nov): removed again (tray_push_rim=0): the mouth is flush, as the original; the retaining bar holds the load
            fl = fl.union(box(0, a + 2, a + tt, tt, W - 2 * a - 4, p["tray_push_rim"]))
        _bays = list(p["bays"]); _d = p["div"]; _by = []; _y = a
        for _bw in _bays:
            _by.append((_y, _bw)); _y += _bw + _d
        if p.get("floor_drain"):
            for _y0, _bw in _by:
                for _x in (35, L - 34):   # clear of the end tubes (x 0-25, L-25..L), the caster bars (x 47-187, 1137-1277) and the 25x5 bars
                    fl = fl.cut(_cyl(p["floor_drain"] / 2, tt + 2, (_x, _y0 + _bw / 2, a - 1), (0, 0, 1)))
        if p.get("tray_plug"):   # review 02 (foreman): plug-weld holes, tray to the end tubes B2, from above
            for _x in p["tray_plug"]["x"]:
                for _y in p["tray_plug"]["y"]:
                    fl = fl.cut(_cyl(p["tray_plug"]["d"] / 2, tt + 2, (_x, _y, a - 1), (0, 0, 1)))
        if p.get("under_box"):   # Edo (3 Nov, Grip House): a box slung under the floor between the wheels for two US half milk crates, a small guide in the middle, a small lip on both sides
            # Rev AD (review, then Edo): folded tray in 1.5, OPEN on both long sides with a 20 lip (hemmed) along each open edge: the 165 crate enters sideways under the long tube
            # over the lip, so the clear depth is 165 + lip + play. End walls lapped on the inner faces of 25x5 bars 1 and 3 (tabs, M6 into weld nuts: the box lifts off).
            # Guide = 16x16 across the floor between the lips; the lips make the floor a channel, a 20x3 strap from the guide up to bar 2 takes the mid-span (no inverted U).
            ub_ = p["under_box"]; bd, bt_, lip_, hem_, tab_, pl_ = ub_["depth"], ub_["t"], ub_["lip"], ub_["hem"], ub_["tab"], ub_["play"]
            ec_ = ub_.get("end_clear", 0)
            xb0 = p["cross_x"][0] + 2.5 + ec_             # inner face of bar 1 (+ clearance)
            xb1 = p["cross_x"][2] - 2.5 - ec_             # inner face of bar 3 (- clearance)
            bl = xb1 - xb0                                 # outside length (707)
            zfl = -bd + bt_                                # floor top
            ub = box(xb0, 0, -bd, bl, W, bt_)                                                  # floor
            ub = ub.union(box(xb0, 0, -bd, bt_, W, bd)).union(box(xb1 - bt_, 0, -bd, bt_, W, bd))   # end walls, full width, up to z 0
            ub = ub.union(box(xb0, a + pl_, 0, bt_, W - 2 * a - 2 * pl_, tab_)).union(box(xb1 - bt_, a + pl_, 0, bt_, W - 2 * a - 2 * pl_, tab_))   # tabs lapped on the bars
            for _y in (0, W - bt_):                                                            # lips along both open edges, hemmed at the top (the hem doubles the inside face)
                ub = ub.union(box(xb0 + bt_, _y, -bd, bl - 2 * bt_, bt_, lip_))
                ub = ub.union(box(xb0 + bt_, _y + (bt_ if _y == 0 else -bt_), -bd + lip_ - hem_, bl - 2 * bt_, bt_, hem_))
            gx = p["cross_x"][1] - d / 2
            for _x in ((xb0 + 30, xb1 - 30) if ub_.get("drains", True) else ()):
                for _y in (30, W - 30):
                    ub = ub.cut(_cyl(5, bt_ + 2, (_x, _y, -bd - 1), (0, 0, 1)))                  # 4 corner drains Ø10 (shot-bag sand plugs Ø8)
            for _x in ((gx - 14, gx + d + 14) if ub_.get("drains", True) else ()):
                for _y in (50, W - 50):
                    ub = ub.cut(_cyl(5, bt_ + 2, (_x, _y, -bd - 1), (0, 0, 1)))                  # the guide dams the floor: one each side, both halves
            for _x in (xb0 - 1, xb1 - bt_ - 1):
                for _y in ((40, W - 40) if ub_.get("bungee", True) else ()):
                    ub = ub.cut(_cyl(4, bt_ + 2, (_x, _y, zfl + 100), (1, 0, 0)))                 # bungee holes Ø8 in the end walls, 100 above the floor
                for _y in ub_["bolt_y"]:
                    ub = ub.cut(_cyl(3.3, bt_ + 2, (_x, _y, tab_ / 2), (1, 0, 0)))               # Ø6.6 holes for the M6 star-knob screws (Edo 4 Nov: tool-free removable box)
                    if ub_.get("tether"):
                        _yt = _y + ub_["tether"] if _y < W / 2 else _y - ub_["tether"]
                        ub = ub.cut(_cyl(2, bt_ + 2, (_x, _yt, -12), (1, 0, 0)))                 # Ø4 lanyard anchor in the end wall, just below the bar (recheck: not in the tab, it would sit in the joint)
            add("Under-floor box", "plate", ub, f"Sheet {bt_} mm folded tray, open on both long sides with a {lip_} lip (hemmed {hem_}) each side: {bl:g} x {W} x {bd} outside, {bl - 2 * bt_:g} x {W - 2 * bt_:g} x {bd - bt_:g} clear; end-wall tabs {tab_} tall bolted M6 to bars 1 and 3" + ("; 8 x Ø10 drains" if ub_.get("drains", True) else "") + (", 4 x Ø8 bungee holes" if ub_.get("bungee", True) else ""), None)
            gcl_ = ub_.get("guide_clear", 0)                                                   # review 02 (foreman): ends capped and stopped short of the hems (no 1.5 gap to trap pretreatment)
            add("Under-floor box guide", "base", tube(gx, 2 * bt_ + gcl_, zfl, d, W - 4 * bt_ - 2 * gcl_, d, dt), sec_div + (f", across the box floor, {gcl_:g} clear of the hems at each end, ends capped, stitched to the floor" if gcl_ else ", across the box floor between the hemmed lips, welded to both lips"), W - 4 * bt_ - 2 * gcl_)
            sw, st = ub_["strap"]
            xs = p["cross_x"][1] - 2.5 - st                                                    # on the push-side face of bar 2
            strap = box(xs, W / 2 - sw / 2, zfl + d, st, sw, -(zfl + d) + 20).cut(_cyl(3.3, st + 2, (xs - 1, W / 2, tab_ / 2), (1, 0, 0))).cut(_cyl(2, st + 2, (xs - 1, W / 2, -15), (1, 0, 0)))   # + Ø4 lanyard anchor below bar 2   # top at z 20 (5 under the floor stitches), hole at the tabs' height
            add("Under-floor box strap", "base", strap, f"Flat {sw}x{st}, from the guide up the push face of bar 2, welded to the guide, M6 to the bar: takes the floor's mid-span", -(zfl + d) + 20)
            nuts = None
            for _x, _ys in ((p["cross_x"][0] - 2.5 - 5, ub_["bolt_y"]), (p["cross_x"][2] + 2.5, ub_["bolt_y"]), (p["cross_x"][1] + 2.5, (W / 2,))):
                for _y in _ys:
                    n_ = _cyl(5, 5, (_x, _y, tab_ / 2), (1, 0, 0)).cut(_cyl(2.5, 7, (_x - 1, _y, tab_ / 2), (1, 0, 0)))
                    nuts = n_ if nuts is None else nuts.union(n_)
            add(f"Under-floor box weld nuts ({2 * len(ub_['bolt_y']) + 1})", "base", nuts, f"M6 weld nuts on the outer faces of bars 1 and 3 ({len(ub_['bolt_y'])} each) and the far face of bar 2 (1), tacked before the tray goes on", None)
            if p.get("show_load"):   # two US half milk crates in the box, crosswise (483 across, 330 along, 165 tall): fit-check ghosts
                for i, cx0_ in enumerate((xb0 + bt_ + (gx - xb0 - bt_ - 330) / 2, gx + d + (xb1 - bt_ - gx - d - 330) / 2)):
                    add(f"Half crate {i + 1} in the box (fit check)", "crate", box(cx0_, (W - 483) / 2, zfl, 330, 483, 165))
        add("Tray (floor + rim)", "plate", fl, f"Sheet {tt} mm folded: floor {L} x {W}, {rim} mm walls on both sides + the far end, " + (f"{p['tray_push_rim']} mm stopper at the push end" if p.get('tray_push_rim') else "open at the push end") + f", " + (f"Ø{p['floor_drain']} drains" if p.get('floor_drain') else "no holes"), None)
    else:
        lsA, lsB = tube(0, 0, 0, L, bw, bh, bt), tube(0, W - bw, 0, L, bw, bh, bt)
        if p.get("caster_bolt_clear"):
            cy0_ = (W - p["track"]) / 2
            for xc_ in (p["caster_x_push"], p["caster_x_push"] + p["wheelbase"]):
                for dx_ in (-46, 46):
                    lsA = lsA.cut(_cyl(p["caster_bolt_clear"] / 2, bt + 2, (xc_ + dx_, cy0_ - 33.3, -1), (0, 0, 1)))
                    lsB = lsB.cut(_cyl(p["caster_bolt_clear"] / 2, bt + 2, (xc_ + dx_, W - cy0_ + 33.3, -1), (0, 0, 1)))
            sec_ls = sec_base + ", 4 x Ø12 in the bottom wall (outer caster bolts)"
        else:
            sec_ls = sec_base
        add("Base long side A", "base", lsA, sec_ls, L)
        add("Base long side B", "base", lsB, sec_ls, L)
        if p.get("push_lip"):
            add("Base end push (lip)", "base", tube(0, bw, 0, bw, W - 2 * bw, bh, bt), sec_base, W - 2 * bw)
        elif low:
            add("Base end push (flat bar under the floor)", "base", box(0, bw, -5, 25, W - 2 * bw, 5), "Flat bar 25x5", W - 2 * bw)
        else:
            add("Base end push", "base", tube(0, bw, 0, eh, W - 2 * bw, eh, bt), sec_end, W - 2 * bw)
        if p.get("far_lip"):
            add("Base end far (lip)", "base", tube(L - bw, bw, 0, bw, W - 2 * bw, bh, bt), sec_base, W - 2 * bw)
            if p.get("far_stop"):
                add("Far end stopper plate", "plate", box(L - bw - 1.5, bw, bh, 1.5, W - 2 * bw, zf + p["far_stop"] - bh),
                    f"Sheet 1.5 mm, {p['far_stop']} above the floor, welded to the lip rail + both far uprights", None)
        else:
            add("Base end far", "base", tube(L - eh, bw, 0, eh, W - 2 * bw, eh, bt), sec_end, W - 2 * bw)
        for i, xc in enumerate(p["cross_x"], 1):
            if low:
                add(f"Base cross-member {i}", "base", box(xc - 12.5, bw, -5, 25, W - 2 * bw, 5), "Flat bar 25x5 under the floor", W - 2 * bw)
            else:
                add(f"Base cross-member {i}", "base", tube(xc - eh / 2, bw, 0, eh, W - 2 * bw, eh, bt), sec_end, W - 2 * bw)
        fx0 = bw if p.get("push_lip") else 0
        floor_l = (L - bw if p.get("far_lip") else L) - fx0
        fl = box(fx0, bw, 0 if low else eh, floor_l, W - 2 * bw, ft)
        _bays = list(p["bays"]); _d = p["div"]; _by = []; _y = p["tube"]
        for _bw in _bays:
            _by.append((_y, _bw)); _y += _bw + _d
        fl_sec = f"Sheet {ft} mm"
        if p.get("floor_drain"):
            for _y0, _bw in _by:
                for _x in (fx0 + 22, fx0 + floor_l - 22):
                    fl = fl.cut(_cyl(p["floor_drain"] / 2, ft + 2, (_x, _y0 + _bw / 2, (0 if low else eh) - 1), (0, 0, 1)))
            fl_sec += f", Ø{p['floor_drain']} drains"
        add("Floor sheet", "plate", fl, fl_sec, None)

    rise = p.get("gel_rise", 0)
    HT = H + rise                    # top of the (raised) top frame; pan sits here
    # --- Corner uprights (sit on base, run up to the top frame) ---
    up_len = HT - a - bh
    tp_ = p.get("push_upright_t", t)
    for nm, x, y in [("Upright push A", 0, 0), ("Upright push B", 0, W - a),
                     ("Upright far A", L - a, 0), ("Upright far B", L - a, W - a)]:
        tt = tp_ if "push" in nm else t
        add(nm, "frame", tube(x, y, bh, a, a, up_len, tt), f"Sq tube {a}x{a}x{tt}", up_len)

    # --- Deck frame (the original top frame level): flags stop under it ---
    zt = H - a
    nm0 = "Gel deck frame" if rise else "Top"
    add(f"{nm0} long A", "frame", tube(a, 0, zt, L - 2 * a, a, a, t), sec_tube, L - 2 * a)
    add(f"{nm0} long B", "frame", tube(a, W - a, zt, L - 2 * a, a, a, t), sec_tube, L - 2 * a)
    # Original (CAD elevations): the top is TWO longs only, lying on the post tops under the pan; no end cross-members anywhere at the top.
    # With the gel-shelf layer (E) the posts continue up, so the cage-level longs sit between the posts; still no end tubes.
    if not p.get("far_plate_foot") and not p.get("top_longs_only"):
        add(f"{nm0} end far", "frame", tube(L - a, a, zt, a, W - 2 * a, a, t), sec_tube, W - 2 * a)
    if not rise:
        add("Top end push", "frame", tube(0, a, zt, a, W - 2 * a, a, t), sec_tube, W - 2 * a)
    else:
        # --- Raised top frame ---
        zt2 = HT - a
        t2 = p.get("top_t", t)
        sec_top = f"Sq tube {a}x{a}x{t2}"
        add("Top long A", "frame", tube(0, 0, zt2, L, a, a, t2), sec_top, L)
        add("Top long B", "frame", tube(0, W - a, zt2, L, a, a, t2), sec_top, L)
        if not p.get("top_longs_only"):   # original: no end members at the top; the pan spans between the longs (cords re-anchored on the gel sheet)
            tep = tube(0, a, zt2, a, W - 2 * a, a, t2)
            if p.get("gel_shelf"):
                nl = p["gel_lanes"]; lane = (W - 2 * a) / nl
                for i in range(1, nl):
                    tep = tep.cut(_cyl(2.5, a + 2, (a / 2, a + i * lane, zt2 - 1), (0, 0, 1)))
                add("Top end push", "frame", tep, sec_top + f", {nl - 1} x Ø5 through (cord anchors)", W - 2 * a)
            else:
                add("Top end push", "frame", tep, sec_top, W - 2 * a)
            add("Top end far", "frame", tube(L - a, a, zt2, a, W - 2 * a, a, t2), sec_top, W - 2 * a)
        # 30 mm corner gussets (3 mm) at the open push end, upright to top end tube, clear of gel mouths
        for side, yc_, sg in ((("A", a, 1), ("B", W - a, -1)) if p.get("gussets", False) else ()):
            g_ = (cq.Workplane("YZ").polyline([(0, 0), (30 * sg, 0), (0, -30)]).close().extrude(3)
                  .translate((0, yc_, zt2)))
            add(f"Gusset push-top {side}", "frame", g_, "Plate 3 mm, 30x30 gusset", None)
        # --- Gel deck: tube bed (flat bars resting on the deck frame + divider top rails) ---
        fb_w, fb_t = p.get("gel_bar", (40, 4))
        zbed = H if p.get("top_longs_only") else H - a   # bed bars lie ON the cage longs (and the divider top strips) when the top is two longs
        if p.get("gel_bar_in"):   # rev AD review: bars on edge, let in between the longs, tops `lip` below the longs' tops
            bh_, bt2_, lip_ = p["gel_bar_in"]
            zbed = H - lip_ - fb_t   # so that zb = zbed + fb_t = H - lip_ (roll bottoms)
            for i, xs in enumerate(p["gel_bed_x"], 1):
                add(f"Gel bed flat bar {i}", "frame", box(xs, a, H - lip_ - bh_, bt2_, W - 2 * a, bh_),
                    f"Flat bar {bh_}x{bt2_} on edge, let in between the cage longs, top {lip_} below the longs' tops (the longs are the side lip)", W - 2 * a)
        else:
            for i, xs in enumerate(p["gel_bed_x"], 1):
                add(f"Gel bed flat bar {i}", "frame", box(xs, 0 if p.get("top_longs_only") else a, zbed, fb_w, W if p.get("top_longs_only") else W - 2 * a, fb_t),
                    f"Flat bar {fb_w}x{fb_t}, lying on the cage longs", W if p.get("top_longs_only") else W - 2 * a)
        _xm = (p["tray_t"] if p.get("tray_push_rim") else p.get("div_setback", 0))   # push edge of the tie and of the base plate: in line with the divider bars' push faces
        if p.get("gel_tie") and p.get("top_longs_only"):   # rev AD: the divider bar heads (z 1299) are tied by a flat bar lying on them, welded to the posts' inner faces
            tw, tt_ = p["gel_tie"]
            ztie = (H - p["gel_bar_in"][2] - tt_) if (p.get("gel_tie_flush") and p.get("gel_bar_in")) else H   # flush with the bed: top = bar tops
            add("Gel bed mouth tie", "frame", box(_xm, a, ztie, tw, W - 2 * a, tt_),   # its push edge in line with the divider bars' push faces
                f"Flat bar {tw}x{tt_}, lying on the three divider bar heads, top flush with the bed, welded to both push posts; edges eased", W - 2 * a)
        if p.get("gel_anchor") and p.get("top_longs_only"):   # rev AD: cord anchors + pan push edge, where the deleted top end push was
            aw, at_ = p["gel_anchor"]
            anc = box(0, a, HT - aw, at_, W - 2 * a, aw)
            nl_ = p["gel_lanes"]; lane_ = (W - 2 * a) / nl_
            for i in range(1, nl_):
                anc = anc.cut(_cyl(2.5, at_ + 2, (-1, a + i * lane_, HT - aw / 2), (1, 0, 0)))
            add("Gel cord anchor bar", "frame", anc, f"Flat bar {aw}x{at_} on edge, flush with the push face between the push posts under the pan edge, {nl_ - 1} x Ø5 cord holes", W - 2 * a)
        zb = zbed + fb_t                          # support level: bar tops, tie top, far-plate foot top
        if p.get("gel_base") and p.get("gel_bar_in"):
            gbt = p["gel_base"]
            add("Gel shelf base plate", "alu", box(_xm, a + 1, zb, (L - a - 3) - _xm, W - 2 * a - 2, gbt),   # check 4 Nov: ends 3 short of the far plate (clear of the foot fold radius)
                f"Perforated aluminium sheet {gbt} mm (round holes Ø5 at 8 staggered, ~35 % open), on the bars, tie and far-plate foot, riveted to the tie and the foot", None)
        zr = zb + (p.get("gel_base") or 0) if p.get("gel_bar_in") else zb      # roll bottoms (on the base plate)
        ods = list(p["gel_tubes"]); gw = p["gel_wall"]; gl = p["gel_len"]
        gap = (W - 2 * a - sum(ods)) / (len(ods) + 1)
        if p.get("gel_shelf"):
            # rev Z: open shelf; rolls in lanes between elastic cords anchored high at the mouth (top end push) and low at the far plate
            nl = p["gel_lanes"]; lane = (W - 2 * a) / nl; cd = p["cord_d"]
            z_push, z_far = (HT - p["gel_anchor"][0] / 2 if p.get("gel_anchor") else HT - a - 2), zb + 35
            x_push, x_far = (p["gel_anchor"][1] / 2 if p.get("gel_anchor") else a / 2), L - a - p["far_plate_t"]
            ods = []
            for i in (range(1, nl) if p.get("gel_lane_cords", True) else ()):
                yc_ = a + i * lane
                v = cq.Vector(x_far - x_push, 0, z_far - z_push)
                cord = cq.Workplane().add(cq.Solid.makeCylinder(cd / 2, v.Length, cq.Vector(x_push, yc_, z_push), v.normalized()))
                add(f"Gel lane cord {i}", "rope", cord, f"Ø{cd} elastic shock cord, Ø5 holes in the anchor bar at the mouth + the far plate, knotted", round(v.Length))
            if p.get("gel_mouth_cord"):   # the gel gate: one shock cord across the mouth, hooked on two bought D-rings welded to the PUSH faces of the posts (Edo: nothing inside the opening)
                mcd, mz = p["gel_mouth_cord"]
                zc_ = zb + mz; xo_ = -2.5 - 20                                                  # D-ring: straight bar against the face, the D standing 20 forward in the horizontal plane
                for side, yc_ in (("A", a / 2), ("B", W - a / 2)):
                    lp = _cyl(2.5, 25, (-2.5, yc_ - 12.5, zc_), (0, 1, 0))                        # straight bar, welded along the push face
                    lp = lp.union(_cyl(2.5, 20, (xo_, yc_ - 10, zc_), (1, 0, 0))).union(_cyl(2.5, 20, (xo_, yc_ + 10, zc_), (1, 0, 0))) \
                           .union(_cyl(2.5, 20, (xo_, yc_ - 10, zc_), (0, 1, 0)))                 # the D (modelled square)
                    add(f"Gel cord D-ring {side}", "frame", lp, "Welded D-ring 25 x Ø5 (bought), straight bar welded a=2 along the post's push face, D standing 20 forward; nothing inside the opening", None)
                cord = _cyl(mcd / 2, W - a - 26, (xo_, a / 2 + 13, zc_), (0, 1, 0))          # hook to hook, between the rings' D bars
                add("Gel mouth cord (the gate)", "rope", cord, f"Ø{mcd} elastic shock cord, coated hook each end, free length 440-450 (~12 % stretch on the rings), across the mouth in front of the push face, {mz} above the bed; unhook one end to take rolls out", W - a - 26)
            if p.get("show_load"):
                rd = p["roll_d"]
                for i in range(nl):
                    yc_ = a + (i + 0.5) * lane
                    roll = cq.Workplane("YZ").circle(rd / 2).extrude(1220).translate((x_far - 1220, yc_, zr + rd / 2))
                    add(f"Gel roll {i + 1} (fit check)", "ghost", roll)
        else:
            assert gap > 2, f"gel tubes too wide: gap {gap:.1f}"
            assert zb + max(ods) < HT - a - 2, "gel tubes hit the raised top frame"
            y = a + gap
            x0 = 5
            for i, od in enumerate(ods, 1):
                r = od / 2
                tb = (cq.Workplane("YZ").circle(r).circle(r - gw).extrude(gl)
                      .translate((x0, y + r, zb + r)))
                add(f"Gel tube {i} OD{od}", "gel", tb, f"PVC pipe OD{od}x{gw}", gl)
                y += od + gap
        # far-end closure plate behind the tubes, push-end flip-down gate across the mouths
        if p.get("far_plate_foot"):
            fpt = p.get("far_plate_t", 3)
            zfoot = (zb - fpt) if p.get("top_longs_only") else H - a      # rev AD review: foot top AT the bed level: the roll ends rest on it
            if p.get("gel_bar_in"):   # foldable L: face from the foot fold to the post tops, 30 foot toward the mouth, return at the top toward the far end
                ret_ = p.get("far_plate_return", 0)
                xf0 = L - a                                 # recheck 4 Nov: the plate stands between the far posts, in their plane, 1 clear each side (square T-joints to the posts' inner faces)
                fp = box(xf0, a + 1, zfoot, fpt, W - 2 * a - 2, (HT - a) - zfoot).union(box(xf0 + fpt - 30, a + 1, zfoot, 30, W - 2 * a - 2, fpt))
                if ret_:
                    fp = fp.union(box(xf0, a + 1, HT - a - fpt, fpt + ret_, W - 2 * a - 2, fpt))
            else:
                fp = box(L - a - fpt, a, H - a, fpt, W - 2 * a, HT - (H - a)).union(box(L - a - 30, a, zfoot, 30, W - 2 * a, fpt))
            if p.get("plate_drain") and ods:
                _yy = a + gap
                for od in ods:
                    fp = fp.cut(_cyl(p["plate_drain"] / 2, 10, (L - a - 5, _yy + od / 2, zb + gw + p["plate_drain"] / 2 + 0.5), (1, 0, 0)))
                    _yy += od + gap
            if p.get("gel_shelf"):
                nl = p["gel_lanes"]; lane = (W - 2 * a) / nl
                for i in (range(1, nl) if p.get("gel_lane_cords", True) else ()):
                    fp = fp.cut(_cyl(2.5, 10, (L - a - 5, a + i * lane, zb + 35), (1, 0, 0)))
                if not p.get("gel_bar_in"):
                    for i in range(nl):
                        fp = fp.cut(_cyl(4, 10, (L - a - 5, a + (i + 0.5) * lane, zb + fpt + 4.5), (1, 0, 0)))
                    desc = f"Plate {fpt} mm, 30 mm folded foot at the bed level (roll ends rest on it), {nl} x Ø8 drains, welded to the far posts" + (f", {nl - 1} x Ø5 cord holes" if p.get("gel_lane_cords", True) else "")
                else:
                    desc = f"Plate {fpt} mm folded Z: face from the bed level to the post tops, between the far posts in their plane (488 wide), 30 foot toward the mouth (top at the bed level: the roll ends rest on it), {p.get('far_plate_return', 0)} return at the top toward the far end; no holes; fillet both sides to the posts' inner faces" 
            else:
                desc = f"Plate {fpt} mm, 30 mm folded foot (tube + divider-rail support), {len(ods)} x Ø{p.get('plate_drain', 8)} drains, welded to uprights + top end far"
            add("Gel deck far plate", "plate", fp, desc, None)
        else:
            add("Gel deck far plate", "plate", box(x0 + gl, a, H - a, 2, W - 2 * a, HT - 5 - (H - a)),
                "Plate 2 mm, welded to both end tubes", None)
        zg = zb + 30
        if not p.get("gel_gate", True):
            cups = ()
        elif p.get("cups_out"):
            gate = tube(-23, 7, zg, 20, W - 14, 20, 1.5)             # rev Y: 526 long, 3 mm play each end
            add("Gel gate (lift-off bar)", "frame", gate, "Sq tube 20x20x1.5, Ø4 hole each end for the R-clip", W - 14)
            cups = (("A", 0, 0, 25), ("B", W - a, W - 4, 25))
        else:
            gate = tube(-23, a + 4, zg, 20, W - 2 * a - 8, 20, 1.5)
            add("Gel gate (lift-off bar)", "frame", gate, "Sq tube 20x20x1.5", W - 2 * a - 8)
            cups = (("A", a, a, 20), ("B", W - a - 20, W - a - 4, 20))
        for side, ya_, yc_, cw in cups:
            # 3 mm cup on the push face of each upright: floor + outer wall + end cheek; the bar drops in from above
            pocket = box(-29, ya_, zg - 3, 29, cw, 3).union(box(-29, ya_, zg - 3, 3, cw, 35)) \
                .union(box(-29, yc_, zg - 3, 29, 4, 35))               # rev Y: 29 deep, 3 mm play in front of the bar
            add(f"Gel gate pocket {side}", "frame", pocket, "Plate 3 mm, folded U-cup 29x35, Ø4 hole in the cheek (R-clip)", None)

    # --- Top gel pan (sits on top frame, 25 mm lip) ---
    pl, pw, ph, pt = p["pan"]
    d2 = 20
    px, py = (L - pl) / 2, (W - pw) / 2
    pan = box(px, py, HT, pl, pw, ph).cut(box(px + pt, py + pt, HT + pt, pl - 2 * pt, pw - 2 * pt, ph))
    add("Top gel pan", "alu" if p.get("pan_alu") else "plate", pan,
        f"Aluminium 5754 sheet {pt} mm, folded, riveted" if p.get("pan_alu") else f"Sheet {pt} mm, folded", None)
    for i, xc in enumerate(p["pan_supports"], 1):
        add(f"Pan support {i}", "frame", tube(xc - d2 / 2, a, HT - d2, d2, W - 2 * a, d2, 1.5),
            f"Sq tube {d2}x{d2}x1.5", W - 2 * a)

    # --- Milk crates on the top pan (fit check only, not part of the cart) ---
    ca, cl, ch = p["crate"]
    n = p["n_crates"]
    x0c = (L - n * cl) / 2
    for i in range(n):
        add(f"Milk crate {i + 1} (fit check)", "crate",
            box(x0c + i * cl + 2, (W - ca) / 2, HT + pt, cl - 4, ca, ch))

    # --- Weld-on lashing D-rings: clip on top-frame outer face, ring flips up above the pan lip ---
    rd, rw, rl = p["dring"]
    zc = HT - a / 2
    for side, yface, sgn in [("A", 0, -1), ("B", W, 1)]:
        for k, xc in enumerate(p["dring_x"], 1):
            clip = box(xc - 18, yface if sgn > 0 else yface - 8, zc - 11, 36, 8, 22)
            yr = yface + sgn * (8 + rd / 2)
            path = (cq.Workplane("XZ").moveTo(xc - rw / 2 - rd / 2, zc)
                    .lineTo(xc + rw / 2 + rd / 2, zc)
                    .lineTo(xc + rw / 2 + rd / 2, zc + rl)
                    .radiusArc((xc - rw / 2 - rd / 2, zc + rl), -(rw / 2 + rd / 2))
                    .close())
            wire = path.wire().val().translate(cq.Vector(0, yr, 0))
            ring = (cq.Workplane("YZ", origin=(xc - rw / 2 - rd / 2, yr, zc)).circle(rd / 2)
                    .sweep(cq.Workplane().add(wire), transition="round"))
            add(f"D-ring {side}{k}", "ring", clip.union(ring), "Weld-on D-ring with clip", None)

    # --- Side rails + push-end crossbars (far end open) ---
    rf = p.get("rail_flat")
    for i, z in enumerate(p["rail_z"], 1):
        if rf:
            rh, rt = rf
            sec_rail = f"Flat bar {rh}x{rt} on edge"
            if p.get("rail_rhs"):   # option (recheck 4 Nov): side rails in RHS rh tall x rd deep x rw wall, outer face flush with the posts
                _rh, _rd, _rw = p["rail_rhs"]
                if i == len(p["rail_z"]) and p.get("rail_rhs_upper"):   # option (11 Nov): a taller upper side rail, to match the upper far crossbar
                    _rh, _rd, _rw = p["rail_rhs_upper"]
                add(f"Side rail A{i}", "frame", tube(a, 0, z, L - 2 * a, _rd, _rh, _rw), f"{'SHS' if _rh == _rd else 'RHS'} {_rh}x{_rd}x{_rw:g}, flush inside and out", L - 2 * a)
                add(f"Side rail B{i}", "frame", tube(a, W - _rd, z, L - 2 * a, _rd, _rh, _rw), f"{'SHS' if _rh == _rd else 'RHS'} {_rh}x{_rd}x{_rw:g}, flush inside and out", L - 2 * a)
            else:
                add(f"Side rail A{i}", "frame", box(a, 0, z, L - 2 * a, rt, rh), sec_rail, L - 2 * a)
                add(f"Side rail B{i}", "frame", box(a, W - rt, z, L - 2 * a, rt, rh), sec_rail, L - 2 * a)
            if p["far_end_rails"]:
                fh = p.get("far_upper_h", rh) if i == len(p["rail_z"]) else rh
                zf_ = z + (p.get("far_upper_dz", 0) if i == len(p["rail_z"]) else 0)   # option (11 Nov): the 50 upper far crossbar shifted against the rail (-12.5 = centred on a 25 rail)
                fc = box(L - rt, a, zf_, rt, W - 2 * a, fh)
                if i == len(p["rail_z"]) and p.get("far_tabs"):
                    ys_, tw, th = p["far_tabs"]
                    for yk in ys_:   # tabs lapped on the inner face of the bar (22 down, th proud): a real weld, not a butt on a 5 mm edge
                        fc = fc.union(box(L - 2 * rt, yk - tw / 2, zf_ + fh - 22, rt, tw, 22 + th))
                    sec_fc = f"Flat bar {fh}x{rt} on edge, {len(ys_)} hook-keeper tabs {tw}x{rt}x{22 + th} lapped inside, {th} proud"
                else:
                    sec_fc = f"Flat bar {fh}x{rt} on edge"
                add(f"End crossbar far {i}", "frame", fc, sec_fc, W - 2 * a)
            continue
        add(f"Side rail A{i}", "frame", tube(a, 0, z, L - 2 * a, a, a, t), sec_tube, L - 2 * a)
        add(f"Side rail B{i}", "frame", tube(a, W - a, z, L - 2 * a, a, a, t), sec_tube, L - 2 * a)
        if p["push_end_rails"]:
            add(f"End crossbar push {i}", "frame", tube(0, a, z, a, W - 2 * a, a, t), sec_tube, W - 2 * a)
        if p["far_end_rails"]:
            add(f"End crossbar far {i}", "frame", tube(L - a, a, z, a, W - 2 * a, a, t), sec_tube, W - 2 * a)

    # --- Divider fences: upright at each end + floor rail + top rail ---
    inner = W - 2 * a
    bays = list(p["bays"])
    n_div = len(bays) - 1
    assert abs(sum(bays) + n_div * d - inner) < 1, \
        f"bays + dividers = {sum(bays) + n_div * d}, must equal inner width {inner}"
    y = a
    div_y = []
    for bw_ in bays[:-1]:
        y += bw_
        div_y.append(y)
        y += d
    z0, z1 = zf, (H if p.get("top_longs_only") else zt)   # floor top -> top of the cage longs (original: bars run to the pan underside)
    if p.get("gel_tie_flush") and p.get("gel_bar_in") and p.get("gel_tie"):
        z1 = H - p["gel_bar_in"][2] - p["gel_tie"][1]         # rev AD: bars stop under the flush tie (bed level 1289 - tie 3 = 1286)
    v_len = z1 - z0
    h_len = L - 2 * a - d                     # rev Y: top rail from the corner-upright plane (x = a) to under the far plate foot
    if p.get("divider_tie", True):
        add("Divider top tie (far end)", "divider", tube(L - a - d, a, z1 - d, d, W - 2 * a, d, dt), sec_div, W - 2 * a)
    rod = p.get("div_rod")
    if rod:
        sec_div = f"Round bar Ø{d}"
        def member(x0, y0, z0_, dx, dy, dz):
            if dx >= dy and dx >= dz:
                return _cyl(d / 2, dx, (x0, y0 + d / 2, z0_ + d / 2), (1, 0, 0))
            return _cyl(d / 2, dz, (x0 + d / 2, y0 + d / 2, z0_), (0, 0, 1))
    else:
        member = lambda x0, y0, z0_, dx, dy, dz: tube(x0, y0, z0_, dx, dy, dz, dt)
    for i, yy in enumerate(div_y, 1):
        # rev Y: the upright stands over the push end rail (x 9-25), plug-welded through the floor into it
        if p.get("push_lip"):   # stands on top of the 50-tall push end rail
            add(f"Divider {i} upright push", "divider", member(a - d, yy, bh, d, d, z1 - bh), sec_div, z1 - bh)
        else:
            x_up = (p["tray_t"] if p.get("tray_push_rim") else p.get("div_setback", 0)) if p.get("tray") else a - d   # behind the 2 mm stopper wall when there is one; else div_setback back from the push face (11 Nov, cold check 9: the swing-down retaining bar runs 1 in front of the posts, so 2 back gives it 3 of clearance to the bars)
            add(f"Divider {i} upright push", "divider", member(x_up, yy, z0, d, d, v_len), sec_div, v_len)
        fl_len = L - 2 * a if p.get("far_lip") else h_len          # floor strips: upright to the far end
        fx0 = a
        if p.get("tray"):                                           # strips from the flush bar to the far wall of the tray, as the original
            fx0, fl_len = d, L - p["tray_t"] - d
            tx0, h_len = d, (L - a - p["far_plate_t"]) - d           # top strips: from the bar to the gel far plate (E) at the far end
        else:
            tx0 = a
        if p.get("div_style") == "griphouse":   # Edo (3 Nov): no floor or top strips; one horizontal bar per divider line at the upper-rail level,
            pass                                 # from the mouth bar to the upper far crossbar (Grip House Mini 4x4 Cart Basic)
        elif p.get("div_strip"):   # flat strips lying flat, centred on the divider plane
            sw, st_ = p["div_strip"]
            add(f"Divider {i} floor rail", "divider", box(a, yy + d / 2 - sw / 2, z0, fl_len, sw, st_), f"Flat bar {sw}x{st_} laid flat", fl_len)
            add(f"Divider {i} top rail", "divider", box(a, yy + d / 2 - sw / 2, z1 - st_, h_len, sw, st_), f"Flat bar {sw}x{st_} laid flat", h_len)
        else:
            add(f"Divider {i} floor rail", "divider", member(fx0, yy, z0, fl_len, d, d), sec_div, fl_len)
            add(f"Divider {i} top rail", "divider", member(tx0, yy, z1 - d, h_len, d, d), sec_div, h_len)
        for k, zm in enumerate(p.get("divider_mid", ()), 1):
            if p.get("div_style") == "griphouse":
                mx0 = x_up + d; ml = (L - p["rail_flat"][1]) - mx0   # from the mouth bar's inner face to the inner face of the far crossbar
            else:
                mx0 = a; ml = L - 2 * a                               # from the divider upright to the far crossbar
            add(f"Divider {i} mid rail {k}", "divider", member(mx0, yy, zm, ml, d, d), sec_div, ml)
        for k, xp in enumerate(p.get("divider_post_x", ()), 1):   # rev Z: post from the floor rod to the top rod, in pieces between the rails
            levels = [z0 + d] + sorted(zm for zm in p.get("divider_mid", ())) + [z1 - d]
            for j in range(len(levels) - 1):
                za = levels[j] + (d if j > 0 else 0); zb_ = levels[j + 1]
                add(f"Divider {i} post {k}{'abc'[j]}", "divider", member(xp - d / 2, yy, za, d, d, zb_ - za), sec_div, zb_ - za)

    # --- HDPE wear strips: flag bays and mirror slots (rev AA: none, bare tray as the production cart) ---
    y = a
    bay_y = []
    for i, bw_ in enumerate(bays):
        bay_y.append(y)
        kind = "flag bay" if bw_ >= 150 else "mirror slot"
        if not p.get("hdpe", True):
            y += bw_ + d
            continue
        yc_s = y + bw_ / 2
        if p.get("hdpe_split"):
            gp = p.get("hdpe_gap", 6); xm = 640
            pieces = ((5, xm - gp / 2), (xm + gp / 2, L - bw - 5))
        else:
            pieces = ((5, L - bw - 5),)
        for j, (xa_, xb_) in enumerate(pieces, 1):
            st = box(xa_, y + 5, zf, xb_ - xa_, bw_ - 10, p["wear_t"])
            for _x in p.get("rivnut_x", ()):
                if xa_ < _x < xb_:
                    st = st.cut(_cyl(4.0, p["wear_t"] + 2, (_x, yc_s, zf - 1), (0, 0, 1)))
            if p.get("floor_drain"):
                for _x in (22, L - bw - 22):
                    if xa_ < _x < xb_:
                        st = st.cut(_cyl(p["floor_drain"] / 2 + 1, p["wear_t"] + 2, (_x, yc_s, zf - 1), (0, 0, 1)))
            tag = f" ({'push' if j == 1 else 'far'} half)" if len(pieces) > 1 else ""
            add(f"HDPE wear strip {kind} {i + 1}{tag}", "plastic", st,
                f"HDPE {p['wear_t']} mm, Ø8 holes for M5 csk (oversize: thermal movement)", None)
        y += bw_ + d

    # --- Load fit check (drawings only): 4x4 flags in the outer bays, 4x4 mirrors in the middle slots ---
    if p.get("show_load"):
        zl0 = zf + (p["wear_t"] if p.get("hdpe", True) else 0)
        x_stop = L - a - (1.5 if p.get("far_stop") else 0)   # flags slide in until they touch the stopper plate / far crossbars
        ft, fc = p["flag_t"], p["flag_clear"]
        for i, (y0_, bw_) in enumerate(zip(bay_y, bays)):
            if bw_ >= 150:
                n = int((bw_ - fc) // ft)
                for k in range(n):
                    yk = y0_ + fc / 2 + k * ft
                    fl = box(x_stop - 1219, yk + 1.5, zl0, 1219, ft - 3, 1219).union(      # 11 Nov: the pin is at mid-side (was drawn near the top corner), 197 long (3/8 in; makers 180-215)
                        cq.Workplane().add(cq.Solid.makeCylinder(4.75, 197, cq.Vector(x_stop - 1219, yk + ft / 2, zl0 + 1219 / 2),
                                                                 cq.Vector(-1, 0, 0))))
                    add(f"4x4 flag bay {i + 1} #{k + 1} (fit check)", "ghost", fl)
            else:
                mf, mt = p["mirror"]
                yc = y0_ + bw_ / 2
                arm, yk_w = 30, 25
                xb1 = x_stop - 5
                xb0 = xb1 - mf
                mb = box(xb0, yc - mt / 2, zl0 + arm, mf, mt, mf)               # board
                yoke = box(xb0 - arm, yc - yk_w / 2, zl0, mf + arm, yk_w, arm).union(   # lower arm
                    box(xb0 - arm, yc - yk_w / 2, zl0 + arm + mf, mf + arm, yk_w, arm)).union(  # upper arm
                    box(xb0 - arm, yc - yk_w / 2, zl0, arm, yk_w, mf + 2 * arm))  # U base at the push end
                pin = cq.Workplane().add(cq.Solid.makeCylinder(14.3, 110, cq.Vector(xb0 - arm, yc, zl0 + arm + mf / 2),
                                                               cq.Vector(-1, 0, 0)))
                add(f"4x4 mirror slot {i + 1} (fit check)", "ghost", mb.union(yoke).union(pin))

    # --- D-handles on push-end corner uprights ---
    hz0, hz1 = p["handle_z"]
    hd, ho = p["handle_d"], p["handle_out"]
    R = p["handle_r"]
    for side, yc in [("A", a / 2), ("B", W - a / 2)]:
        # bent-tube D handle: centreline in the XZ plane, tangent bends of radius R
        path = cq.Workplane("XZ").moveTo(0, hz0)
        if ho - R > 0.5:
            path = path.lineTo(-(ho - R), hz0)
        path = path.radiusArc((-ho, hz0 + R), R)
        if hz1 - hz0 - 2 * R > 0.5:
            path = path.lineTo(-ho, hz1 - R)
        path = path.radiusArc((-(ho - R), hz1), R)
        if ho - R > 0.5:
            path = path.lineTo(0, hz1)
        wire = path.wire().val().translate(cq.Vector(0, yc, 0))
        prof = (cq.Workplane("YZ", origin=(0, yc, hz0))
                .circle(hd / 2).circle(hd / 2 - 2))
        h = prof.sweep(cq.Workplane().add(wire), transition="round")
        length = 2 * (ho - R) + 2 * (3.14159 * R / 2) + (hz1 - hz0 - 2 * R)
        add(f"D-handle {side}", "handle", h, f"Round tube Ø{hd}x2, bent R{R}", length)

    # --- Flag gate: barrier arm across the open push end, in front of the uprights (Edo, round 2; design-language pass 2) ---
    #     Industry language: a bar that DROPS INTO A HOOK (Backstage hook tabs, truck-shelving drop bars). Hinge on post A: a permanent M10 shoulder
    #     bolt (axis along x) through a bushing in the arm end and both walls of the post; the arm swings in the plane of the mouth. Keeper on post B:
    #     an L-hook of 25x5 flat bar welded to the push face under the arm's free end: shelf under the arm, lip in front of it; the arm drops in,
    #     gravity holds it, a pot magnet in the hook's shelf stops it bouncing out. Open: lift the end out of the hook, let the arm down to hang
    #     alongside post A on the second magnet. Nothing loose, no springs, one hand.
    if p.get("flag_gate"):
        gz = p["gate_z"]; gh, gd, gtk = p["gate_sec"]
        bb_od, bb_bore = 16, 10.5                   # hinge bushing in the arm end: Ø16 x gd, bore 10.5 (M10 shoulder bolt)
        xb1 = -1; xb0 = xb1 - gd                     # arm x -41..-1 (1 mm nylon washer to the push face)
        y_h, y_l = a / 2, W - a / 2                  # hinge on post A's centre line; hook centred on post B
        by0, by1 = y_h - a / 2, y_l + 2.5            # arm from side A's face to 530 (the pawl's hook sits under its last 4 mm, the stop lug beside it)
        zc_ = gz + gh / 2
        bar = tube(xb0, by0, gz, gd, by1 - by0, gh, gtk)
        bar = bar.cut(_cyl(bb_od / 2 + 0.1, gd + 2, (xb0 - 1, y_h, zc_), (1, 0, 0)))
        bar = bar.union(_cyl(bb_od / 2, gd, (xb0, y_h, zc_), (1, 0, 0)).cut(_cyl(bb_bore / 2, gd + 2, (xb0 - 1, y_h, zc_), (1, 0, 0))))
        add("Flag gate (barrier arm)", "frame", bar, f"RHS {gd}x{gh}x{gtk} ({gd} along the cart), {by1 - by0:g} long; hinge bushing Ø{bb_od}x{(bb_od - bb_bore) / 2:g} through the A end (bore {bb_bore}); the B end is plain: the gravity pawl on post B carries it", by1 - by0)
        # keeper: GRAVITY PAWL at post B, swinging in the SAME plane as the arm (pivot axis along x), like a field-gate latch.
        # One welded part on a Ø10 shoulder bolt through post B: an 8 mm guard plate in front of the arm's end (takes the flags' outward push),
        # a hook block under the arm's end (51° ramp + flat), a hub over the arm, and a stop lug resting on post B's outer face.
        # Close: lift the arm; it rides up the ramp, swings the pawl out, and the pawl drops back under it. Open: push the pawl's guard outward, lower the arm.
        PY_, PZ_ = 526.0, 771.0
        def _yz(poly, x0, x1):
            return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(poly).close().extrude(x1 - x0)
        guard = box(-50, 515, 700, 8, 31, 82)
        hookb = _yz([(533, 700), (516, 721), (516, 723), (526, 724), (533, 724)], -42, -11)
        hub = _cyl(8, 48, (-50, PY_, PZ_), (1, 0, 0))
        lug = box(-42, 540, 736, 50, 6, 12)
        pawl = guard.union(hookb).union(hub).union(lug).cut(_cyl(5.25, 60, (-55, PY_, PZ_), (1, 0, 0)))
        add("Gate pawl (gravity latch on post B)", "frame", pawl, "Weldment: plate 8 mm 82x31 (guard, in front of the arm's end) + hook block cut from 25 sq bar (51° ramp, flat 7 at z 724) + Ø16 tube hub 48 bored 10.5 + stop lug 12x6x50; swings on a Ø10 shoulder bolt through post B", None)
        for q in parts:   # Ø10.5 through both walls of post B for the pawl bolt
            if q["name"] == "Upright push B":
                q["wp"] = q["wp"].cut(_cyl(5.25, a + 2, (-1, PY_, PZ_), (1, 0, 0)))
                q["section"] = (q["section"] or "") + f", Ø10.5 through both walls at y {PY_:g} z {PZ_:g} (gate pawl bolt)"
        pbolt = _cyl(5, 56 + a + 8, (-56, PY_, PZ_), (1, 0, 0)).union(_cyl(8, 6, (-56, PY_, PZ_), (1, 0, 0))).union(_cyl(7.5, 8, (a, PY_, PZ_), (1, 0, 0)))
        add("Gate pawl bolt (M10 shoulder)", "ring", pbolt, "Shoulder bolt Ø10 x 80 / M8, zinc, through the pawl hub and both walls of post B, nyloc + threadlocker behind; 2 mm nylon washer hub-to-post", None)
        for q in parts:   # Ø10.5 through both walls of post A for the hinge bolt
            if q["name"] == "Upright push A":
                q["wp"] = q["wp"].cut(_cyl(5.25, a + 2, (-1, y_h, zc_), (1, 0, 0)))
                q["section"] = (q["section"] or "") + f", Ø10.5 through both walls at z {zc_:g} (gate hinge bolt)"
        bolt = _cyl(5, gd + 1 + a + 8, (xb0 - 1, y_h, zc_), (1, 0, 0)).union(_cyl(8, 6, (xb0 - 7, y_h, zc_), (1, 0, 0))).union(_cyl(7.5, 8, (a, y_h, zc_), (1, 0, 0)))
        add("Gate hinge bolt (M10 shoulder, permanent)", "ring", bolt, "Shoulder bolt Ø10 x 70 / M8, zinc, through the arm bushing and both post walls, nyloc + threadlocker behind the back wall; 1 mm nylon washer arm-to-post", None)
        if p.get("gate_magnet"):   # Edo: a magnet keeps the hanging arm against post A when open
            mz, md, mt = p["gate_magnet"]
            for q in parts:
                if q["name"] == "Upright push A":
                    q["wp"] = q["wp"].cut(_cyl(md / 2 + 0.1, t + 2, (-1, y_h, mz), (1, 0, 0)))
                    q["section"] += f", Ø{md + 0.2:g} in the push face at z {mz} (pot magnet)"
            mag = _cyl(md / 2, mt, (0, y_h, mz), (1, 0, 0)).cut(_cyl(2.2, mt + 2, (-1, y_h, mz), (1, 0, 0)))
            add("Gate magnet (pot, in post A)", "ring", mag, f"Neodymium pot magnet Ø{md} x {mt} with countersunk hole, ~5 kg, flush in post A's push face, M4 countersunk screw into an M4 rivnut in the post's back wall; holds the hanging arm", None)

    # --- Removable flag-retention rod across the open push end (through both corner uprights) ---
    if p.get("retain_rod"):
        zr = p.get("rod_z", p["rail_z"][0] + a / 2)
        rod = (cq.Workplane("XZ").circle(8).extrude(-(W + 45)).translate((a / 2, -15, zr)))
        knob = (cq.Workplane("XZ").circle(17.5).extrude(25).translate((a / 2, -15, zr)))
        rclip = cq.Workplane().add(cq.Solid.makeCylinder(2, 30, cq.Vector(a / 2, W + 20, zr - 15), cq.Vector(0, 0, 1)))
        add("Flag retention rod (removable)", "handle", rod.union(knob).union(rclip),
            "Round bar Ø16 + Ø35 knob, Ø4 cross-hole + R-clip, zinc/chrome", W + 70)
        if p.get("rod_sleeve"):
            for side, y0s in (("A", -3), ("B", W - a - 3)):
                sl = (cq.Workplane("XZ").circle(10.5).circle(8.5).extrude(-(a + 6)).translate((a / 2, y0s, zr)))
                add(f"Rod sleeve {side}", "frame", sl, "Tube Ø21x2, welded through the upright", a + 6)

    # --- Mouth bar (Edo, 8 Nov): retaining bar across the flag mouth, flat bar on edge, pivoting at post A ---
    #     Bar 25x12 on edge, 1 mm off the push faces, z 570.5-595.5 (877 AGL); flag pins sit at the top corners (z ~1241).
    #     Post A end: full round R12.5 with a Ø10.3 pivot hole; it turns on a steel sleeve clamped by an M6 button-head bolt + washer
    #     into a steel rivet nut in post A's push face (the nut's 1 mm head is the 1 mm stand-off). Opens by swinging DOWN in the
    #     push-face plane and hangs on post A on a Ø10 magnet set 1.0 proud at z 200. Closed, the far end tucks up under keeper B:
    #     the same laser-cut J (15 plate) welded upside down, lip in front of the bar end, a Ø13 pot magnet in its ceiling holding the end up.
    mb_ = p.get("mouth_bar")
    if mb_:
        bh_, bt_ = mb_["sec"]; zc_ = mb_["zc"]; gp_ = mb_["gap"]
        kw_, kt_ = mb_["keeper"]; cap_ = mb_["cap"]
        md_, mh_ = mb_["mag"]; cd_, ch_ = mb_["catch_mag"]; pv_ = mb_["pivot"]
        bx1_ = -gp_; bx0_ = bx1_ - bt_                    # bar x -13..-1
        bz0_ = zc_ - bh_ / 2; bz1_ = zc_ + bh_ / 2        # 570.5 .. 595.5
        py_ = a / 2                                       # pivot axis (along x) at y 12.5, z 583
        bar = box(bx0_, py_, bz0_, bt_, W - py_, bh_).edges("|X and >Y").fillet(3)
        bar = bar.union(_cyl(bh_ / 2, bt_, (bx0_, py_, zc_), (1, 0, 0)))        # full-round end at the pivot
        bar = bar.cut(_cyl(pv_["hole"] / 2, bt_ + 4, (bx0_ - 2, py_, zc_), (1, 0, 0)))
        add("Mouth bar (swing)", "frame", bar, f"Flat bar {bh_}x{bt_} on edge, pivot end full round R{bh_ / 2:g} with Ø{pv_['hole']:g}, far end R3 corners", W)
        # keeper B: the J profile mirrored about the bar's centre line (ceiling above the bar end, lip hanging in front of it)
        ce_ = bz1_ + ch_                                  # ceiling underside 600 (the catch magnet's seat)
        zl_ = bz1_ - cap_                                 # lip bottom 580.5
        lx0_ = bx0_ - gp_ - kt_                           # lip outer face -19
        y0c = W - a / 2; y0k = y0c - kw_ / 2
        prof = [(0, ce_ + mb_["back"]), (0, ce_), (lx0_ + kt_, ce_), (lx0_ + kt_, zl_ + 3), (lx0_ + kt_ - 3, zl_),
                (lx0_, zl_), (lx0_, ce_ + kt_), (-kt_, ce_ + kt_), (-kt_, ce_ + mb_["back"])]
        k = cq.Workplane("XZ", origin=(0, y0k + kw_, 0)).polyline(prof).close().extrude(kw_)
        cx_ = mb_["catch_x"]
        k = k.cut(_cyl(1.05, kt_ + 2, (cx_, y0c, ce_ - 1), (0, 0, 1)))       # M2.5 tapped up through the ceiling for the magnet screw
        add("Mouth bar keeper B", "frame", k, f"Laser-cut J, plate {kw_} S275JR, legs {kt_}, fitted upside down, welded to push post B on three sides", None)
        add("Mouth bar catch magnet (keeper B)", "ring", _cyl(cd_ / 2, ch_, (cx_, y0c, bz1_), (0, 0, 1)),
            f"Pot magnet Ø{cd_} x {ch_}, countersunk for M2.5, ~3 kg, M2.5x8 csk screw up into the tapped ceiling; fitted after powder", None)
        # pivot at post A: rivet nut in the push face, sleeve through the bar, washer + button-head bolt
        rd_, rhd_, rht_, rl_ = pv_["rivnut"]
        rn = _cyl(rhd_ / 2, rht_, (-rht_, py_, zc_), (1, 0, 0)).union(_cyl(rd_ / 2, rl_, (0, py_, zc_), (1, 0, 0)))
        rn = rn.cut(_cyl(pv_["bolt"][0] / 2, rl_ + rht_ + 2, (-rht_ - 1, py_, zc_), (1, 0, 0)))
        add("Mouth bar pivot rivet nut", "ring", rn, f"Steel rivet nut M6, reduced head Ø{rhd_:g} x {rht_:g}, in a Ø{rd_:g} hole in post A's push face; set before coating (thread plugged)", None)
        sl_o, sl_i = pv_["sleeve"]; sl_l = bt_ + 0.3
        sv = _cyl(sl_o / 2, sl_l, (-rht_ - sl_l, py_, zc_), (1, 0, 0)).cut(_cyl(sl_i / 2, sl_l + 2, (-rht_ - sl_l - 1, py_, zc_), (1, 0, 0)))
        add("Mouth bar pivot sleeve", "ring", sv, f"Precision tube Ø{sl_o:g}x{(sl_o - sl_i) / 2:g}, {sl_l:g} long (bar + 0.3)", None)
        xw_ = -rht_ - sl_l                                # sleeve front end, -13.3
        wd_, wt_ = pv_["washer"]; hd_, hk_ = pv_["head"]; bd_, bl_ = pv_["bolt"]
        bo = _cyl(wd_ / 2, wt_, (xw_ - wt_, py_, zc_), (1, 0, 0)).cut(_cyl(3.2, wt_ + 2, (xw_ - wt_ - 1, py_, zc_), (1, 0, 0)))
        bo = bo.union(_cyl(hd_ / 2, hk_, (xw_ - wt_ - hk_, py_, zc_), (1, 0, 0))).union(_cyl(bd_ / 2 - 0.01, bl_, (xw_ - wt_, py_, zc_), (1, 0, 0)))
        add("Mouth bar pivot bolt", "ring", bo, f"Button-head bolt M{bd_}x{bl_} A2 + washer Ø{wd_:g} x {wt_:g}, thread-locker", None)
        sh_, st_, sz_ = mb_["stop"]                       # 16 Nov (Edo): 50x3 lapping 19 of the post (the back weld on the flat, clear of the tube's corner radius), welded on three sides (was 20x3 lapping 12, two welds). cold check 7: stop H4 on post A's side-A face, so the hanging bar can't swing past vertical
        stp = box(bx0_, -st_, sz_ - sh_ / 2, -bx0_ + mb_['stop_lap'], st_, sh_).edges("|Y and <X").fillet(3)
        add("Mouth bar stop (post A)", "frame", stp, f"Flat {sh_}x{st_}, on post A's side-A face, z {sz_ - sh_ / 2:g}-{sz_ + sh_ / 2:g}, its end {-bx0_:g} in front of the push face", -bx0_ + mb_['stop_lap'])
        pz_ = mb_["park_z"]
        pm = _cyl(md_ / 2, mh_, (mh_ - mb_["park_proud"], a / 2, pz_), (-1, 0, 0))
        add("Mouth bar parking magnet (post A)", "ring", pm, f"Pot magnet Ø{md_} x {mh_} bonded (2-part epoxy) into a Ø10.2 hole in post A's push face, {mb_['park_proud']:g} proud; fitted after powder", None)
        for q in parts:
            if q["name"] == "Upright push A":
                q["wp"] = q["wp"].cut(_cyl(md_ / 2 + 0.1, 3, (-1, a / 2, pz_), (1, 0, 0)))   # Ø10.2 in the push face only
                q["wp"] = q["wp"].cut(_cyl(rd_ / 2, 3, (-1, py_, zc_), (1, 0, 0)))          # Ø9 for the rivet nut, push face only

    # --- Caster bars (one per axle, under the frame) + casters ---
    cx0 = p["caster_x_push"]
    cy0 = (W - p["track"]) / 2
    cpx, cpy, cpt = p["caster_plate"]
    g, wd, ww = p["ground"], p["wheel_d"], p["wheel_w"]
    cbx, cbh, cbt = p["caster_bar"]
    hx, hy = p["caster_holes"][0] / 2, p["caster_holes"][1] / 2   # European 105 x 80 pattern (half pitches)
    for nm, xc in [("push end (swivel+brake)", cx0), ("far end (rigid)", cx0 + p["wheelbase"])]:
        zb0 = 0 if p.get("caster_bar_in") else -cbh                 # let into the band (flush underside) or under it
        cb = tube(xc - cbx / 2, 0, zb0, cbx, W, cbh, cbt) if cbt else box(xc - cbx / 2, 0, zb0, cbx, W, cbh)   # full frame width
        nuts_cb = None
        for yc in (cy0, W - cy0):
            for dx_ in (-hx, hx):
                for dy_ in (-hy, hy):
                    if cbt:
                        cb = cb.union(_cyl(8, 20, (xc + dx_, yc + dy_, zb0), (0, 0, 1)))
                    if p.get("caster_bar_in"):
                        nd, nh = p["caster_nut"]
                        n_ = _cyl(nd / 2, nh, (xc + dx_, yc + dy_, zb0 + cbh), (0, 0, 1)).cut(_cyl(5, nh + 2, (xc + dx_, yc + dy_, zb0 + cbh - 1), (0, 0, 1)))   # M10 weld nut on top (separate solid)
                        nuts_cb = n_ if nuts_cb is None else nuts_cb.union(n_)
                    cb = cb.cut(_cyl(4.25 if (not cbt and not p.get("caster_bar_in")) else p.get("caster_nut_hole", 12.6) / 2, cbh + 2,
                                     (xc + dx_, yc + dy_, zb0 - 1), (0, 0, 1)))
        add(f"Caster bar {nm.split(' (')[0]}", "base", cb,
            (f"Rect tube {cbx}x{cbh}x{cbt} laid flat, under the frame, 8 weld-in bosses" if cbt
             else (f"Flat bar {cbx}x{cbh} let into the under-frame flush with its underside, 8 x M8 weld nuts on top" if p.get("caster_bar_in")
                   else f"Flat bar {cbx}x{cbh}, under the frame, 8 x M8 tapped through")), W)
        if nuts_cb is not None:
            add(f"Caster bar weld nuts {nm.split(' (')[0]} (8)", "base", nuts_cb, "DIN 929 M8 weld nuts on top of the caster bar, flats parallel to the long", None)
        for yc in (cy0, W - cy0):
            zp = 0 if p.get("caster_bar_in") else -cbh                # caster plate sits on the band underside (let-in bar) or under the bar
            _px, _py = (cpx, cpy) if "push" in nm else p.get("caster_plate_rigid", (cpx, cpy))   # rigid C2: 146 x 107 (datasheet)
            top = box(xc - _px / 2, yc - _py / 2, zp - cpt, _px, _py, cpt)
            z_ax = -g + wd / 2                                    # axle height
            z_top = zp - cpt                                      # underside of the caster top plate
            swivel = "swivel" in nm
            head = _cyl(45, 18, (xc, yc, z_top - 18), (0, 0, 1)) if swivel else box(xc - 30, yc - 30, z_top - 8, 60, 60, 8)
            z_yoke = z_top - (18 if swivel else 8)
            yoke = box(xc - 35, yc - ww / 2 - 14, z_yoke - 6, 70, ww + 28, 6)          # formed fork crown
            legs = None
            for sgn in (-1, 1):
                y_leg = yc + sgn * (ww / 2 + 8) - 3
                leg = box(xc - 25, y_leg, z_ax - 22, 50, 6, z_yoke - 6 - (z_ax - 22))
                legs = leg if legs is None else legs.union(leg)
            axle = _cyl(8, ww + 40, (xc, yc - ww / 2 - 20, z_ax), (0, 1, 0))
            tyre = (cq.Workplane("XZ").circle(wd / 2).circle(wd / 2 - 38).extrude(ww)
                    .translate((xc, yc + ww / 2, z_ax)))
            hub = (cq.Workplane("XZ").circle(wd / 2 - 38).circle(10).extrude(ww + 10)
                   .translate((xc, yc + ww / 2 + 5, z_ax)))
            wheel = tyre.union(hub)
            f1, f2 = head.union(yoke), legs.union(axle)
            add(f"Caster {wd}mm {nm}", "caster", top.union(f1).union(f2).union(wheel))

    # ======================= ACCESSORY SYSTEM (rev N) =======================
    # Industry practice (see claude/cart-accessory-design-language.md):
    #  H  hang stations: 6 mm catch tab welded on top of the UPPER rail. The accessory's 5 mm saddle hook
    #     sits over the rail, the tab pokes up through a slot in the hook (locates it sideways and against
    #     outward pull) and an Ø8 lanyard ball-lock pin goes through the tab above the hook (no lift-off).
    #     Rubber pads on the accessory bear on the LOWER rail. Far end F1-F2, each long side S1-S4.
    #     Nothing reaches inside the cart, so the flag bays stay clear.
    #  P  4 vertical 5/8" baby pins (5/16-18) at the top-frame corners: sockets that receivers drop onto
    #     (grip head + arm, cup holder, work light). Pins are sockets, never hangers.
    def cyl(r, h, pnt, dirv):
        return cq.Workplane().add(cq.Solid.makeCylinder(r, h, cq.Vector(*pnt), cq.Vector(*dirv)))

    up_rail, lo_rail = p["rail_z"][1], p["rail_z"][0]
    zr = up_rail + a                    # top face of the upper rails
    tab_w, tab_t, tab_h, hole_z = 16, 6, 35, 22
    far_st, side_st = p["far_stations"], p["side_stations"]
    if p.get("catch_tabs"):
        for k, yy in enumerate(far_st, 1):
            tb_ = box(L - a / 2 - tab_w / 2, yy - tab_t / 2, zr, tab_w, tab_t, tab_h).cut(
                cyl(4.5, 20, (L - a / 2, yy - 10, zr + hole_z), (0, 1, 0)))
            add(f"Catch tab far F{k}", "frame", tb_, "Plate 6 mm, catch tab 16x35, Ø9 hole", None)
        for side, yc in (("A", a / 2), ("B", W - a / 2)):
            for k, xx in enumerate(side_st, 1):
                tb_ = box(xx - tab_t / 2, yc - tab_w / 2, zr, tab_t, tab_w, tab_h).cut(
                    cyl(4.5, 20, (xx - 10, yc, zr + hole_z), (1, 0, 0)))
                add(f"Catch tab side {side}{k}", "frame", tb_, "Plate 6 mm, catch tab 16x35, Ø9 hole", None)

    if p.get("top_pins"):
        pt_ = p["pan"][3]
        for k, (xx, yy) in enumerate(((16.5, 16.5), (16.5, W - 16.5), (L - 16.5, 16.5), (L - 16.5, W - 16.5)), 1):
            add(f"Baby pin P{k} (vertical)", "ring", cyl(7.95, 76, (xx, yy, HT + pt_), (0, 0, 1)),
                '5/8" baby pin, female 5/16-18, on weld stud', None)

    def saddle_hook(face, pos, drop=60):
        """Accessory side: 5 mm saddle hook = web over the upper rail + outer leg/strap `drop` mm down,
        slot for the catch tab. The leg stands 6 mm off the rail on a rubber pad (no paint-on-paint)."""
        if face == "far":
            web = box(L - a, pos - 20, zr, a + 12, 40, 5)
            leg = box(L + 6, pos - 20, zr + 5 - drop, 6, 40, drop).cut(cyl(4.5, 10, (L + 4, pos, zr - a / 2), (1, 0, 0)))
        else:                                       # long side A (outside is y < 0)
            web = box(pos - 20, -12, zr, 40, a + 12, 5)
            leg = box(pos - 20, -12, zr + 5 - drop, 40, 6, drop).cut(cyl(4.5, 10, (pos, -4, zr - a / 2), (0, -1, 0)))
        return web.union(leg)

    def pads(face, pos, nm):
        for z_, lv in ((zr - a, "upper"), (lo_rail, "lower")):
            pb = box(L, pos - 20, z_, 6, 40, a) if face == "far" else box(pos - 20, -6, z_, 40, 6, a)
            add(f"ACC {nm} pad {lv}", "rubber", pb, "Rubber pad 6 mm, bonded", None)

    def lock_pin(face, pos, nm):
        # Ø8 quick-release pin through the hook leg, the rubber pad and the rail's outer wall (Ø9 hole drilled at fitting)
        if face == "far":
            pin = cyl(4, 30, (L + 16, pos, zr - a / 2), (-1, 0, 0))
        else:
            pin = cyl(4, 30, (pos, -16, zr - a / 2), (0, 1, 0))
        add(f"Lock pin {nm} (Ø8 ball-lock + lanyard)", "ring", pin, "Ball-lock pin Ø8, grip 14 + lanyard", None)

    # ---- E1: COMBO-STAND RACK on the far end (one rigid module: tray + slotted bar + 2 posts) ----
    if p.get("far_module") == "combo":
        n_sl, pitch, slot_w = p["combo_slots"], p["combo_pitch"], p["combo_slot_w"]
        zt0 = 85                                     # tray underside: clears the 75 mm base bumpers
        xs = L + 12                                  # posts sit on the hook legs (6 pad + 6 leg)
        sc_x = xs + 95                               # stand centre line
        for k, yy in enumerate(far_st, 1):
            add(f"ACC combo hook F{k}", "acc", saddle_hook("far", yy, drop=zr + 5 - lo_rail + 15),
                "Plate 5 mm hook + flat bar 40x6 strap", zr + 5 - lo_rail + 15)
            add(f"ACC combo post {k}", "acc", tube(xs, yy - a / 2, zt0 + 3, a, a, zr + 5 - zt0 - 3, 2),
                "Sq tube 25x25x2", zr + 5 - zt0 - 3)
            pads("far", yy, f"combo F{k}")
            lock_pin("far", yy, f"F{k}")
        tray = box(xs, 20, zt0, 164, W - 40, 3).union(box(xs + 161, 20, zt0, 3, W - 40, 33)) \
            .union(box(xs, 20, zt0, 164, 3, 33)).union(box(xs, W - 23, zt0, 164, 3, 33))
        add("ACC combo foot tray", "acc", tray, "Plate 3 mm, folded, 30 lip, drain holes", None)
        add("ACC combo tray mat", "rubber", box(xs + a, 23, zt0 + 3, 161 - a, W - 46, 5), "Rubber mat 5 mm", None)
        zb_ = up_rail                                # slotted bar level with the upper rail
        bar = box(xs + a, 20, zb_, 164 - a, W - 40, 5).union(box(xs + a, 20, zb_ - 35, 5, W - 40, 40))
        ys = [W / 2 + (i - (n_sl - 1) / 2) * pitch for i in range(n_sl)]
        for c in ys:
            bar = bar.cut(box(sc_x, c - slot_w / 2, zb_ - 1, 200, slot_w, 7)).cut(
                cyl(slot_w / 2, 7, (sc_x, c, zb_ - 1), (0, 0, 1)))
        add(f"ACC combo slotted bar ({n_sl} slots {slot_w} wide)", "acc", bar,
            f"Plate 5 mm + 40 back flange, {n_sl} slots, rubber edge", None)
        lb = tube(xs + 164, 20, zb_ - 8, 20, W - 40, 20, 1.5)
        add("ACC combo locking bar (hinged, pinned)", "acc", lb, "Sq tube 20x20x1.5", W - 40)
        for k, c in enumerate(ys, 1):
            st = cyl(19, 1300, (sc_x, c, zt0 + 8), (0, 0, 1)).union(cyl(58, 560, (sc_x, c, zt0 + 8), (0, 0, 1)))
            add(f"Combo stand {k} (fit check)", "ghost", st)

    # ---- E2 (alternative to E1 on the same stations): END NET BASKET 24x36 double, Backstage B-02D style ----
    if p.get("far_module") == "basket":
        sh = 1.5
        bD, bW, bH = 280, 705, 780                   # 2 x 119 compartments, ~16 flags of 24x36 on the 24 in edge
        y0b = W / 2 - bW / 2
        xb0 = L + 12                                 # back of basket on the hook straps
        zbt = zr + 5
        zb0 = zbt - bH
        for k, yy in enumerate(far_st, 1):
            add(f"ACC basket hook + strap F{k}", "acc", saddle_hook("far", yy, drop=bH),
                "Plate 5 mm hook + flat bar 40x6 strap", bH)
            pads("far", yy, f"basket F{k}")
            lock_pin("far", yy, f"F{k}")
        pan_ = box(xb0, y0b, zb0, bD, bW, 40).cut(box(xb0 + sh, y0b + sh, zb0 + sh, bD - 2 * sh, bW - 2 * sh, 40))
        add("ACC basket bottom pan", "acc", pan_, f"Sheet {sh} mm, 40 lip, drained", None)
        add("ACC basket end 1", "acc", box(xb0, y0b, zb0, bD, 1.2, bH), "Sheet 1.2 mm", None)
        add("ACC basket end 2", "acc", box(xb0, y0b + bW - 1.2, zb0, bD, 1.2, bH), "Sheet 1.2 mm", None)
        comp = (bD - 60) / 2                         # each compartment between back / middle / front rail rows
        x_mid = xb0 + 20 + comp
        for nm_, xx in (("back", xb0), ("middle", x_mid), ("front", xb0 + bD - 20)):
            add(f"ACC basket top rail {nm_}", "acc", tube(xx, y0b + sh, zbt - 20, 20, bW - 2 * sh, 20, 1.5),
                "Sq tube 20x20x1.5", bW - 2 * sh)
            for j in range(1, 7):
                yr_ = y0b + j * bW / 7
                add(f"ACC basket rod {nm_} {j}", "acc", cyl(3, bH - 60, (xx + 10, yr_, zb0 + 40), (0, 0, 1)), "Rod Ø6", bH - 60)
        for j, xx in enumerate((xb0 + 24, x_mid + 24), 1):
            add(f"24x36 flags x8 compartment {j} (fit check)", "ghost", box(xx, W / 2 - 305, zb0 + sh, comp - 8, 610, 914))

    # ---- S1: SIDE FLAG BOX on long side A (Studio Carts style: 7 x 24x36 + 7 x 18x24, 120 deep) ----
    if p.get("acc_box"):
        sh = 1.2
        dep = p["box_depth"]
        x0b, x1b = 110, 1210                         # clear of the corner bumpers (end at 100 / 1220)
        zb0 = 30                                     # box underside, 282 AGL
        y_bk = -12                                   # box back sits on the hook straps
        y_f = y_bk - sh - dep                        # inside face of the front
        c18 = 472                                    # 18x24 compartment (457 flag + 15)
        xd = x0b + sh + c18                          # divider
        h18, h24 = p["box_h"]
        s0, s1 = side_st[0], side_st[-1]
        for k, xx in enumerate((s0, s1), 1):
            add(f"ACC box hook + strap S{k}", "acc", saddle_hook("side", xx, drop=zr + 5 - zb0),
                "Plate 5 mm hook + flat bar 40x6 strap", zr + 5 - zb0)
            pads("side", xx, f"box S{k}")
            lock_pin("side", xx, f"A{1 if k == 1 else len(side_st)}")
        add("ACC box floor", "acc", box(x0b, y_f - sh, zb0, x1b - x0b, dep + 2 * sh, sh), f"Sheet {sh} mm folded", None)
        add("ACC box back 18x24", "acc", box(x0b, y_bk - sh, zb0, xd + sh - x0b, sh, h18), f"Sheet {sh} mm", None)
        add("ACC box back 24x36", "acc", box(xd + sh, y_bk - sh, zb0, x1b - xd - sh, sh, h24), f"Sheet {sh} mm", None)
        add("ACC box end push", "acc", box(x0b, y_f - sh, zb0, sh, dep + 2 * sh, h18), f"Sheet {sh} mm", None)
        add("ACC box divider", "acc", box(xd, y_f - sh, zb0, sh, dep + 2 * sh, h24), f"Sheet {sh} mm", None)
        add("ACC box end far", "acc", box(x1b - sh, y_f - sh, zb0, sh, dep + 2 * sh, h24), f"Sheet {sh} mm", None)
        add("ACC box front lip", "acc", box(x0b, y_f - sh, zb0, x1b - x0b, sh, 30), f"Sheet {sh} mm (floor fold)", None)
        for nm_, xa_, xb_, hh in (("18x24", x0b, xd, h18), ("24x36", xd, x1b, h24)):
            add(f"ACC box front rail {nm_}", "acc", box(xa_, y_f - sh - 5, zb0 + hh - 30, xb_ - xa_, 5, 30),
                "Flat bar 30x5", xb_ - xa_)
            n_r = max(2, round((xb_ - xa_) / 110))
            for j in range(1, n_r):
                xr_ = xa_ + j * (xb_ - xa_) / n_r
                add(f"ACC box front rod {nm_} {j}", "acc", cyl(4, hh - 30, (xr_, y_f - sh - 4, zb0), (0, 0, 1)),
                    "Rod Ø8", hh - 30)
        add("18x24 flags x7 (fit check)", "ghost", box(x0b + 8, y_f + 8, zb0 + sh, 457, 105, 610))
        add("24x36 flags x7 (fit check)", "ghost", box(xd + 8, y_f + 8, zb0 + sh, 610, 105, 914))

    # ---- Corner bumpers: steel-insert rubber L, bolted to weld-through M8 bosses (no rivnuts) ----
    if p.get("bumpers"):
        bt_, leg = p["bumper_t"], 100
        for xe, sx in ((0, -1), (L, 1)):           # push end, far end
            for ye, sy in ((0, -1), (W, 1)):       # side A, side B
                for zb_, lvl, hh in ((0, "base", 75), (HT - 55, "top", 55)):
                    xa = xe - bt_ if sx < 0 else xe
                    ya = ye - bt_ if sy < 0 else ye
                    end_leg = box(xa, (ye - bt_) if sy < 0 else (ye - leg), zb_, bt_, leg + bt_, hh)
                    side_leg = box((xe - bt_) if sx < 0 else (xe - leg), ya, zb_, leg + bt_, bt_, hh)
                    add(f"Corner bumper {lvl} {'push' if sx < 0 else 'far'}-{'A' if sy < 0 else 'B'}", "rubber",
                        end_leg.union(side_leg),
                        f"Corner bumper L100x100x{hh}, {bt_} thick, steel insert, 2x M8", None)
    return parts


COLORS = dict(rope=(0.1, 0.1, 0.1), base=(0.12, 0.12, 0.12), frame=(0.16, 0.16, 0.16), divider=(0.25, 0.25, 0.25), alu=(0.72, 0.74, 0.78),
              plate=(0.35, 0.35, 0.37), handle=(0.08, 0.08, 0.08), caster=(0.6, 0.6, 0.6),
              plastic=(0.85, 0.85, 0.8), gel=(0.62, 0.64, 0.68), crate=(0.55, 0.7, 0.85), ring=(0.7, 0.7, 0.72),
              acc=(0.22, 0.22, 0.24), rubber=(0.05, 0.05, 0.05), ghost=(0.8, 0.75, 0.55))


CONFIGS = {
    "cart": dict(far_module=None, acc_box=False, top_pins=False, bumpers=False),
    "acc": dict(far_module="combo", acc_box=True, top_pins=True, bumpers=True),
}


def configure(name, **extra):
    P.update(CONFIGS[name]); P.update(extra)


def export(out, tag):
    """tag 'cart' -> cart_steel.step/.stl + parts.json; tag 'acc' -> cart_accessories.step + parts_acc.json"""
    configure(tag, show_load=False)
    build()
    assy = cq.Assembly(name="steel_flag_cart_4x4" if tag == "cart" else "steel_flag_cart_4x4_accessories")
    total = 0.0
    acc_kg = {}
    rows = []
    for i, pt in enumerate(parts):
        solid = pt["wp"].val()
        vol = solid.Volume()
        dens = {"caster": 0, "crate": 0, "ghost": 0, "rope": 0.5e-6, "plastic": HDPE, "gel": PVC, "rubber": RUBBER, "alu": ALU}.get(pt["group"], STEEL)
        m = vol * dens
        if pt["group"] not in ("caster", "plastic", "crate", "gel", "acc", "ghost", "rubber", "alu"):
            total += m
        acc_kg[pt["group"]] = acc_kg.get(pt["group"], 0) + m
        bb = solid.BoundingBox()
        rows.append(dict(name=pt["name"], group=pt["group"], section=pt["section"],
                         length=pt["length"], mass=round(m, 4),
                         bbox=[bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax]))
        assy.add(pt["wp"], name=f"{i:02d}_{pt['name'].replace(' ', '_')}",
                 color=cq.Color(*COLORS[pt["group"]]))
    if tag == "cart":
        assy.export(f"{out}/cart_steel.step")
        cq.exporters.export(assy.toCompound(), f"{out}/cart_steel.stl", tolerance=0.5)
    else:
        assy.export(f"{out}/cart_accessories.step")
    json.dump(dict(params=P, parts=rows, steel_kg=round(total, 1),
                   group_kg={k: round(v, 1) for k, v in acc_kg.items()}),
              open(f"{out}/{'parts.json' if tag == 'cart' else 'parts_acc.json'}", "w"), indent=1)
    print(tag, "steel mass kg:", round(total, 1), "parts:", len(parts),
          {k: round(v, 1) for k, v in acc_kg.items() if k in ("acc", "rubber", "gel")})


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    export(out, "acc")
    export(out, "cart")
