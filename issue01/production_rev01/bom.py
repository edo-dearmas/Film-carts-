"""Single source for the rev 01 production package: cut list (from parts.json), sheet-metal parts,
bought parts, raw-stock nesting, cost and weight roll-up. Used by ga_sheet.py, cutlist_sheet.py and make_xlsx.py."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "parts.json")))
PARTS = [r for r in D["parts"] if r["group"] not in ("caster", "crate", "ghost")]
BYNAME = {r["name"]: r for r in PARTS}
STEEL = 7.85e-6

import sys as _s0; _s0.path.insert(0, "/home/claude/cart")
import cart_model as _cm0
_k0 = _cm0.P["caster_x_push"]; _k1 = _k0 + _cm0.P["wheelbase"]; _hw = (_cm0.P["caster_bar"][0] + 2 * _cm0.P.get("caster_notch_clear", 0)) / 2
_NX = (_k0 - _hw, _k0 + _hw, _k1 - _hw, _k1 + _hw)   # caster-bar notches in B1 (computed: Edo moved the far bar 12 inboard, 5 Nov)
# ---------------------------------------------------------------- cut list (bar and tube, cut to length)
# (ref, sheet, EN description, ES description, section key, member names, end prep / note)
CUT = [
    ("B1", 2, "Under-frame long", "Larguero bastidor inferior", "SHS 25x25x1.5", ["Under-frame long A", "Under-frame long B"],
     f"cut 1317 (1.5 short each end for the caps); 2 notches {_hw * 2:g} wide (0.5 clear each side; bottom wall removed, side walls cut 6 deep) for the caster bars at x {_NX[0]:g}-{_NX[1]:g} and {_NX[2]:g}-{_NX[3]:g} (sheet 2); Ø5 vent underside at x 1300"),
    ("B2", 2, "Under-frame end", "Travesaño extremo bastidor", "SHS 25x25x1.5", ["Under-frame end push", "Under-frame end far"], "square cut, between the longs; Ø5 vent (hidden)"),
    ("B3", 2, "Under-frame cross bar", "Pletina transversal bajo bandeja", "FB 25x5", ["Under-frame cross bar 1", "Under-frame cross bar 2", "Under-frame cross bar 3"],
     "on edge between the longs; Ø8.1 holes at z 9 for M6 weld nuts: 2 in bars 1 and 3 (y 100/440), 1 in bar 2 (strap)"),
    ("B4", 2, "Caster bar", "Pletina portarruedas", "FB 175x6", ["Caster bar push end", "Caster bar far end"],
     "laser-cut from the DXF (preferred: holes in place) or flat bar 180x6 cut to 175 and drilled; let into the longs flush underneath; 8 x Ø10.6 for the M8 weld nuts N1 (pattern 140 x 105 per caster, check against the bought casters)"),
    ("B5", 2, "Crate-box guide", "Guía central caja inferior", "SHS 16x16x1.5", ["Under-floor box guide"], "across the box floor, 3 clear of the hems at each end; cut 525 + 2 caps K2 = 528; stitched to the floor both sides; Ø5 vent in the far-side face"),
    ("B6", 2, "Crate-box strap", "Fleje caja inferior", "FB 20x3", ["Under-floor box strap"], "Ø4 at z -15 (spare hanging point); Ø6.6 for the knob marked at the trial fit with an M6 transfer screw in bar 2's weld nut (z 9) and drilled with the box off; welded to the guide; top end at z 20"),
    ("F1", 3, "Post (upright)", "Montante", "SHS 25x25x1.5", ["Upright push A", "Upright push B", "Upright far A", "Upright far B"],
     "matched set +0/-0.5; Ø5 vent below the top long; post A also, in the push face: Ø9 at z 583 (rivet nut N8, the bar's pivot) and Ø10.2 at z 200 (parking magnet M1), drilled before coating"),
    ("F2", 3, "Cage long (gel shelf side)", "Larguero jaula (lateral estante geles)", "SHS 25x25x1.5", ["Gel deck frame long A", "Gel deck frame long B"], "between the posts, 1270 +2/-0 clear; Ø5 vent (hidden)"),
    ("F3", 3, "Top long", "Larguero superior", "SHS 25x25x1.5", ["Top long A", "Top long B"], "cut 1317 (1.5 short each end for the caps); over the post tops; Ø5 vent (hidden)"),
    ("F4", 3, "Side rail", "Barandilla lateral", "SHS 25x25x1.5", ["Side rail A1", "Side rail B1", "Side rail A2", "Side rail B2"], "cut 1270 +1/-0, as a set with F2; butt to the post faces, flush inside and out; welded on the bench, the inner (bay) face dressed, the outer as welded; Ø5 vent underside"),
    ("F5", 3, "Far crossbar, lower", "Travesaño trasero inferior", "FB 25x5", ["End crossbar far 1"], "on edge, far face flush"),
    ("F6", 3, "Far crossbar, upper", "Travesaño trasero superior", "FB 50x5", ["End crossbar far 2"], "on edge, far face flush"),
    ("D1", 4, "Divider bar (mouth)", "Barra divisoria (boca)", "SHS 16x16x1.5", ["Divider 1 upright push", "Divider 2 upright push", "Divider 3 upright push"],
     f"cut {BYNAME['Divider 1 upright push']['length'] - 1.5:g} + 1.5 cap = head at z {BYNAME['Divider 1 upright push']['bbox'][5]:g}; Ø5 vent"),
    ("D2", 4, "Divider mid bar", "Barra divisoria intermedia", "SHS 16x16x1.5", ["Divider 1 mid rail 1", "Divider 2 mid rail 1", "Divider 3 mid rail 1"],
     "at upper-rail height, mouth bar to far crossbar; Ø5 vent"),
    ("G1", 5, "Gel bed bar", "Pletina cama de geles", "FB 15x5", ["Gel bed flat bar 1", "Gel bed flat bar 2", "Gel bed flat bar 3"], "on edge, let in between the cage longs; welds stop 2 below the top"),
    ("G2", 5, "Gel mouth tie", "Pletina de boca, estante geles", "FB 30x5", ["Gel bed mouth tie"], "flat on the divider heads, cut to fit between the posts, welded from below (nothing on its top face), edges eased"),
    ("H1", 7, "Loop handle", "Asa de empuje", "CHS 25x2", ["D-handle A", "D-handle B"], "tall loop 380 x 76 outer, developed 443 c/l, bent R45 (R40-50 ok), bend from 600 and trim; legs cut square to the post face, welds per sheet 7; Ø5 vent under the lower leg"),
    ("H2", 7, "Retaining bar (swings on a pivot at post A)", "Barra de retención (abatible)", "FB 25x12", ["Mouth bar (swing)"],
     "on edge across the mouth, in front of the push posts (1 off their faces); post A end full round R12.5 with a Ø10.3 pivot hole through the 12, on the bar's centre line, 12.5 from the end; far end corners R3 seen from the front, edges eased; powder-coated loose, its Ø10.3 masked; turns on sleeve N10, bolt N9, rivet nut N8"),
    ("H4", 7, "Retaining bar stop", "Tope de la barra de retención", "FB 50x3", ["Mouth bar stop (post A)"],
     "flat on post A's outer side face (side A), z 175-225, lapping 19 of the post, its free end 13 in front of the push face, front corners R3: the hanging bar stops on it at vertical; fillets a=1.5 on three sides on the post: top and bottom edges (19 each) and the back end (50), which lands on the flat of the post face"),
]
def _en_shs(b, t=1.5):   # review 02: EN 10219-2 cold-formed tube, outside radius 2t, inside t (the model draws sharp corners)
    return 2 * t * (2 * b - 2 * t) - (4 - math.pi) * ((2 * t) ** 2 - t ** 2)


SECTION = {  # kg/m from the section (steel 7.85)
    "SHS 25x25x1.5": _en_shs(25) * STEEL * 1000, "SHS 20x20x1.5": _en_shs(20) * STEEL * 1000,
    "SHS 16x16x1.5": _en_shs(16) * STEEL * 1000, "FB 30x5": 150 * STEEL * 1000, "FB 25x5": 125 * STEEL * 1000, "FB 50x5": 250 * STEEL * 1000,
    "FB 20x5": 100 * STEEL * 1000, "FB 15x5": 75 * STEEL * 1000, "FB 25x12": 300 * STEEL * 1000, "FB 30x3": 90 * STEEL * 1000, "FB 20x3": 60 * STEEL * 1000, "FB 50x3": 150 * STEEL * 1000, "FB 175x6": 1050 * STEEL * 1000,
    "CHS 25x2": math.pi * (25 ** 2 - 21 ** 2) / 4 * STEEL * 1000,
}
GRADE = {"SHS": "S235JRH EN 10219-1", "FB": "S275JR EN 10025-2", "CHS": "E235 EN 10305-3"}

import sys as _sys
_sys.path.insert(0, "/home/claude/cart"); _sys.path.insert(0, HERE)
import massfix
import cart_model as _cm
_P = _cm.P
DRAIN_EN = (f", {_P['floor_drain']} mm drains (8)" if _P.get("floor_drain") else "") + ", 8 x Ø8 plug-weld holes (x 14 / 1306)"
DRAIN_ES = (f", desagües Ø{_P['floor_drain']} (8)" if _P.get("floor_drain") else "") + ", 8 taladros Ø8 para soldadura de tapón (x 14 / 1306)"
_UB = _P["under_box"]
BOX_EN = (", 8 x Ø10 drains" if _UB.get("drains", True) else "") + (", 4 x Ø8 bungee holes" if _UB.get("bungee", True) else "")
BOX_ES = ("; 8 desagües Ø10" if _UB.get("drains", True) else "") + ("; 4 taladros Ø8 para pulpo" if _UB.get("bungee", True) else "")
RIVET_NOTE_ES = "18 necesarios: 9 por lado, x 60 a 1260 cada 150, y 17 / 523; taladros de la bandeja en láser, largueros taladrados Ø5,1 a través de ellos antes de los tapones y de pintar (hojas 6 y 9); remachadora de boquilla larga; espesor a remachar según la tabla del fabricante (confirmar)"
# tube-end caps: not modelled as separate solids (the tubes are drawn full length); cut from 1.5 sheet offcuts
CAPS = [("K1", "Tube-end cap 25x25", "Tapón de chapa 25x25", "DC01 1.5", 8, "welded flush over the ends of B1 (4) and F3 (4); the tubes are cut 1.5 short each end", 0.0074),
        ("K2", "Tube-end cap 16x16", "Tapón de chapa 16x16", "DC01 1.5", 5, "welded flush on the D1 heads (3) and the B5 ends (2); the bars are cut 1.5 short", 0.003)]

# ---------------------------------------------------------------- sheet-metal parts (laser + press brake)
SHEETS = [
    ("S1", 2, "Base tray", "Bandeja base", "DC01 2.0", "Tray (floor + rim)",
     "floor 1320 x 540; walls 52 outside (50 above the floor) both sides (1266) + far end (486); open and flush at the push end (no wall); corners notched 27 x 27 round the posts" + DRAIN_EN + "; flat from the drawn sizes with the shop's bend deduction", "S1"),
    ("S2", 2, "Crate box", "Caja inferior para medias cajas", "DC01 1.5", "Under-floor box",
     "707 x 540 x 192 outside, open long sides with 20 lips hemmed 8, end-wall tabs 18 x 480, corner reliefs 4.5 into the floor with a round end" + BOX_EN + ", 4 x Ø6.6 in the tabs (knobs), 4 x Ø4 in the end walls (hanyards)", "S2"),
    ("S3", 5, "Gel shelf far plate", "Chapa tope estante geles", "DC01 1.5", "Gel deck far plate",
     "folded Z, 488 wide, between the far posts: face bed-to-post-tops, foot 30 outside toward the mouth, return 11.5 outside (10 behind the face) toward the far end; no holes; cut to fit", "S3"),
    ("A1", 6, "Top pan", "Bandeja superior (aluminio)", "EN AW-5754 H22 2.0", "Top gel pan",
     "1315 x 527 x 50 lip, corner reliefs 5 x 5, corners not welded (sealed with MS polymer after coating); 18 rivet holes laser-cut in the flat (Ø5.1; Ø6 at the 4 outer positions each side); coated separately, hung from the x 60 / 1260 holes", "A1"),
    ("A2", 5, "Gel shelf base plate", "Base perforada del estante de geles (aluminio)", "EN AW-5754 perforated Rv5-8 1.5", "Gel shelf base plate",
     "perforated aluminium Ø5 at 8 staggered (~35 % open), cut 1290 x 488 to fit after welding, corners notched 5 x 5, cut edges dressed, no folds; trial-fitted before coating (the steel is drilled through it); coated with the top pan; fitted BEFORE the pan, bedded on MS polymer, 7 large-flange rivets through perforations (R2)", "A2"),
    ("H3", 7, "Retaining bar keeper (J profile, upside down)", "Soporte de la barra de retención (perfil en J, invertido)", "S275JR 15", ["Mouth bar keeper B"],
     "J profile cut by laser or waterjet from 15 plate (S275JR, EN 10025-2), legs 5 ±0.2, edges square within 0.3 (the shop confirms when quoting), no bends; welded UPSIDE DOWN on post B's push face, centred on the post: back leg 25 lapped on the face above the bar, ceiling over the bar end (the magnet M2 seat, underside z 600), lip hanging in front of the bar end down to 15 below its top, 3x45 chamfer on the lip's inner lower edge; lip-root inside corner R0.5; M2.5 tapped through the ceiling on the plate's mid-plane, 7 from the post face (magnet screw N7); welded on three sides (both vertical edges + top edge), set with the bar H2 closed on its pivot", "H3"),
]
PERF = 0.65   # mass factor of the perforated sheet (Rv5-8: ~35 % open); the model carries it solid

# ---------------------------------------------------------------- bought parts (filled from the sourcing pass, see bom_sourcing.md)
CASTER = dict(  # Edo 6 Nov: PNEUMATIC 260 (was Alex 10ZVFD250-BSR / 17ZV250-BSR solid rubber). Alex datasheets via anserjo.com and stockist pages; prices on request
    swivel_code="Alex ref. 4-0926", rigid_code="Alex ref. 4-0925",
    rating=200, height=294, plate="175 x 140 (both)", holes="140 x 105, Ø10",
    swivel_kg=4.10, rigid_kg=3.6, swivel_eur=95.0, rigid_eur=80.0, supplier="industrial caster stockist",   # rigid kg and both prices are ESTIMATES (datasheet: swivel 4.10 kg; a stockist lists the polyamide-rim rigid 4-0923 at 76.36 incl. VAT)
    supplier_int="Ruedas Alex, via Anserjo or an Alex distributor",
    url="https://www.anserjo.com/pdf/3443490/4-0926")
PAYLOAD_RATED = 250   # design payload on a smooth floor. Review 03 (engineer): it is set by the casters (200 kg each: three-wheel S = 1.78 at 250), not by the frame (long at 84 MPa). No label part: marking is left to the owner
BOUGHT = [
    # ref, EN, ES, standard / code, qty, unit kg, unit € (incl. VAT; est. = estimate), supplier, note
    ("C1", "Caster 260 pneumatic, swivel, wheel brake", "Rueda giratoria 260 mm neumática con freno de rueda", None, 2, None, None, None,
     "push end; 294 tall; plate 175 x 140; holes 140 x 105 Ø10; 200 kg; 260 x 85 tyre, 4-ply, metal rim, ball bearing"),
    ("C2", "Caster 260 pneumatic, rigid, same series", "Rueda fija 260 mm neumática, misma serie", None, 2, None, None, None,
     "far end; 294 tall; plate 175 x 140; holes 140 x 105 Ø10; 200 kg; same tyre, rim and bearing as C1"),
    ("N1", "Hex weld nut M8, steel, plain", "Tuerca hexagonal para soldar M8, acero, sin tratar", "DIN 929", 16, 0.007, 0.25, "fastener stockist", "8 per caster bar in Ø10.6 holes (pilot 10.5), welded before the bar goes in: flats parallel to the long's walls, a fillet ~5 long on each of the four flats beside the two corners pointing ±x; threads protected; each nut torque-tested to 30 N m before the bar goes in (hold point)"),
    ("N2", "Hex bolt M8x25 8.8 zinc", "Tornillo hexagonal M8x25 8.8 cincado", "ISO 4017", 16, 0.014, 0.15, "fastener stockist", "22 N m, with N3; no threadlocker; M8x25 suits caster plates 1-7 thick (thickness not on the datasheet: measure): tip between z 14 and 22, past the nut and clear of the long's top wall"),
    ("N3", "Wedge-lock washer pair M8, steel, zinc flake", "Arandela de seguridad de cuña M8 (par), acero, laminillas de zinc", "DIN 25201", 16, 0.004, 1.10, "fastener stockist", "one pair under each caster bolt head, cams facing each other; reusable when a caster is changed"),
    ("N4", "Hex weld nut M6, steel, plain", "Tuerca hexagonal para soldar M6, acero, sin tratar", "DIN 929", 5, 0.004, 0.20, "fastener stockist", "in Ø8.1 holes (pilot 8): 2 on bar 1, 2 on bar 3, 1 on bar 2"),
    ("N5", "Star knob screw, M6x15-16 steel stud, knob Ø25 max (Ø32 does not fit)", "Pomo de estrella con espárrago M6x15-16 de acero, pomo Ø25 como máximo (el de Ø32 no cabe)", "similar to DIN 6336, Ø25", 5, 0.02, 2.50, "fastener stockist", "crate box to the bars, tool-free, from inside the box; held captive in its tab by O-ring N11 (no lanyard: a lanyard winds round the knob and binds after one turn of the five)"),
    ("N6", "Conical spring washer M6", "Arandela elástica cónica M6", "DIN 6796", 5, 0.001, 0.10, "fastener stockist", "under each knob (keeps it from unwinding); bonded by its inner rim to the knob's base with X4, so it cannot drop when the knob is out"),
    ("N11", "O-ring NBR 5 x 1 (outside Ø7)", "Junta tórica NBR 5 x 1 (Ø exterior 7)", "ISO 3601", 5, 0.0001, 0.10, "fastener stockist", "one per knob, rolled onto the stud behind the tab (or strap) after coating: it keeps the unscrewed knob in the box; outside Ø7 passes the bar's Ø8.1 hole, not the tab's Ø6.6"),
    ("R1", "Blind rivet Ø4.8 dome, Al body, STAINLESS mandrel, material thickness range covering 3.5-5.0",
     "Remache ciego Ø4,8 cabeza alomada, cuerpo aluminio, vástago inox, espesor a remachar que cubra 3,5-5,0", "Al/inox 4.8x8 or 4.8x10 per the maker's grip table (confirm)", 24, 0.001, 0.22,
     "rivet stockist", "18 used: 9 per side into the longs, x 60 to 1260 at 150 c/c, y 17 / 523; pan holes laser-cut (Ø6 at the 4 outer positions each side), longs drilled Ø5.1 through them before the caps and the coating; long-nose riveter"),
    ("R2", "Blind rivet Ø4.8 large flange (Ø14), Al body, stainless mandrel, material thickness ~3.3 and ~6.8",
     "Remache ciego Ø4,8 de cabeza ancha (Ø14), cuerpo aluminio, vástago inox, espesores a remachar ~3,3 y ~6,8", "Al/inox 4.8, large flange 14, two lengths per the maker's grip table (confirm)", 10, 0.0015, 0.35,
     "rivet stockist", "7 used, gel shelf base plate (sheet 5), before the pan: 4 into the mouth tie (~6.8 with coating), 3 into the far-plate foot (~3.3; those perforations opened to Ø6.5), each through a perforation; the steel drilled Ø5.1 through them at the trial fit, before coating"),
    ("M1", "Pot magnet Ø10 x 4.5, countersunk for M2.5, ~1.3 kg pull", "Imán de cazoleta Ø10 x 4,5, avellanado para M2,5, adherencia ~1,3 kg", "", 1, 0.003, 1.30, "magnet stockist",
     "parking magnet: bonded with epoxy X4 into the Ø10.2 hole in post A's push face at z 200, about 0.8 proud: set with the painted bar hanging in front of it and a 0.2 feeler between them (the bar swings past without touching it); fitted after powder"),
    ("M2", "Pot magnet Ø13 x 4.5, countersunk for M2.5, ~3 kg pull", "Imán de cazoleta Ø13 x 4,5, avellanado para M2,5, adherencia ~3 kg", "", 1, 0.005, 1.40, "magnet stockist",
     "catch: in the ceiling of keeper H3 with screw N7, holds the bar's far end up when closed (about 0.64 kg); fitted after powder; buy a pack (spares); pull test on a powder-coated offcut: at least 2 kg"),
    ("N7", "Countersunk screw M2.5x8 stainless A2 (cross recess)", "Tornillo avellanado M2,5x8 inox A2 (cabeza en cruz)", "ISO 7046-1", 1, 0.001, 0.20, "fastener stockist",
     "holds magnet M2: head in its countersink, threaded up into the ceiling of H3 (tapped M2.5), no nut; snug: the magnet face must sit flat; thread-locker"),
    ("N8", "Rivet nut M6, steel zinc-plated, reduced flat head (about 1 thick), knurled body, grip 0.5-3", "Tuerca remachable M6 de acero cincado, cabeza reducida (unos 1 de grueso), cuerpo moleteado, agarre 0,5-3", "", 1, 0.003, 0.40, "fastener stockist",
     "pivot: in a Ø9 hole (to the nut's maker) in post A's push face at z 583, on the post's centre line; set after the frame and handles are welded, before H3/H4 and before coating (the bar's trial fit needs it), its thread plugged for blasting and coating; its head is the bar's 1 mm stand-off"),
    ("N9", "Button-head screw M6x25 stainless A2 + washer 6.4x18x1.6 stainless A2", "Tornillo de cabeza abombada M6x25 inox A2 + arandela 6,4x18x1,6 inox A2", "ISO 7380-1 / ISO 7093-1", 1, 0.008, 0.60, "fastener stockist",
     "pivot: through the washer and the sleeve N10 into the rivet nut N8, tight on the sleeve at 5 N m (the bar turns on the sleeve, not on the screw); low-strength thread-locker"),
    ("N10", "Pivot sleeve: precision tube Ø10x1.5, zinc-plated, cut to the painted bar's thickness + 0.3", "Casquillo de giro: tubo de precisión Ø10x1,5 cincado, cortado al grueso de la barra ya pintada + 0,3", "EN 10305-1 E235", 1, 0.004, 1.00, "fastener stockist",
     "pivot: through the bar's Ø10.3, clamped between the washer of N9 and the head of N8; cut after coating to the painted bar's thickness + 0.3; ends square and deburred; the bar swings freely with 0.2-0.5 end play"),
    ("X1", "Thread-locker, low strength, 10 ml", "Fijador de roscas de fuerza baja, 10 ml", "", 1, 0.0, 6.0, "", "screws N7 and N9 (not on N2: those go dry)"),
    ("X2", "Sealant, MS polymer, 290 ml", "Sellador MS polímero 290 ml", "", 1, 0.0, 9.0, "", "bead between the aluminium pan and the steel longs; thin bead on each gel bed-bar top under the shelf base (anti-rattle); the pan's 4 corners"),
    ("X3", "Zinc-rich primer, spray 400 ml", "Imprimación rica en zinc, spray 400 ml", "", 1, 0.0, 12.0, "", "the masked caster seats before the casters go on; the caster bars' top faces and the tray above them before the tray goes on (a pocket no powder gun reaches)"),
    ("X4", "Two-part epoxy adhesive, 25 ml", "Adhesivo epoxi bicomponente, 25 ml", "", 1, 0.0, 6.0, "", "bonds the parking magnet M1 into post A, after powder, with the painted bar hanging in front of it and a 0.2 feeler between magnet and bar; the hole's bare edge primed first; also bonds each washer N6 to its knob"),
]
BOUGHT_OPTION = []   # Edo 6 Nov: set B (200 mm casters, box off) DROPPED with the pneumatic casters: its 140 x 110 / 105 x 80 plates do not fit the new 140 x 105 pattern. Can come back later on bolt-on adapter plates.
SET_B_HEIGHT = None

PRICE_M = {  # € per m incl. VAT, Spain. Obramat confirmed 3 Nov 2026 for 25x25, 20x20 and 25x5; the rest are stockist estimates (est.)
    "SHS 25x25x1.5": 2.45, "SHS 20x20x1.5": 1.97, "SHS 16x16x1.5": 1.70, "FB 25x5": 2.28, "FB 50x5": 4.60, "FB 20x5": 1.90, "FB 15x5": 1.60,
    "FB 30x3": 1.80, "FB 30x5": 2.60, "FB 20x3": 1.40, "FB 50x3": 2.90, "FB 175x6": 17.50, "CHS 25x2": 4.10, "FB 25x12": 6.50,
}
PRICE_CONFIRMED = {"SHS 25x25x1.5", "SHS 20x20x1.5", "FB 25x5"}
SHEET_EUR_FIXED = {"H3": 15.0}   # one 34 g profile from 15 plate: the cutting shop's minimum charge (est.), not a rate per kg
SHEET_EUR_KG = {"DC01": 4.5, "5754": 12.0, "perf": 36.0}   # laser + fold, € per kg of finished part (est.; no Barcelona rate published); perf: a 1000 x 2000 perforated sheet ~€100 gives two plates, plus cutting (est.)


def sheet_rate(mat):
    return SHEET_EUR_KG["perf" if "perforated" in mat else "5754" if "5754" in mat else "DC01"]
POWDER_EUR_M2 = 18.0                           # applied, incl. blast/pretreatment (est.)
BAR = 6000; KERF = 3; TRIM = 20   # 20 mm end trim per bar (mill ends are rarely square)


CAP_DED = {"B1": 3.0, "F3": 3.0, "D1": 1.5, "B5": 3.0}   # review 02: B5 capped both ends


def cutlist():
    rows = []
    for ref, sh, en, es, sec, names, note in CUT:
        lens = sorted({round(BYNAME[n]["length"], 1) for n in names})
        assert len(lens) == 1, (ref, lens)
        ln = round(lens[0] - CAP_DED.get(ref, 0.0), 1)     # cut length: capped ends are cut 1.5 short (the cap closes the length)
        kgm = SECTION[sec]
        rows.append(dict(ref=ref, sheet=sh, en=en, es=es, section=sec, grade=GRADE[sec.split()[0]], length=ln, qty=len(names),
                         unit_kg=round(kgm * ln / 1000, 3), total_kg=round(kgm * ln / 1000 * len(names), 2),
                         model_kg=round(sum(BYNAME[n]["mass"] * massfix.factor(n) for n in names), 4),
                         model_kg_raw=sum(BYNAME[n]["mass"] * massfix.factor(n) for n in names), note=note))
    return rows


def nest():
    """first-fit decreasing into 6 m bars; returns per-section stock."""
    out = {}
    for r in cutlist():
        out.setdefault(r["section"], []).extend([600 if r["ref"] == "H1" else r["length"]] * r["qty"])
    stock = []
    for sec, lens in out.items():
        bars = []
        for ln in sorted(lens, reverse=True):
            for b in bars:
                if sum(b) + len(b) * KERF + ln + TRIM <= BAR:
                    b.append(ln); break
            else:
                bars.append([ln])
        tot = sum(lens)
        need = sum(lens) + len(lens) * KERF + TRIM
        if need < 2000 and len(bars) == 1:      # small use: ask for a cut length (multiple of 0.5 m) instead of a whole bar
            buy_m = math.ceil((need + 100) / 500) * 0.5; buy = f"cut length {buy_m:g} m"      # review 03: 100 of margin (15x5 needed 1499 of 1500)
        else:
            buy_m = len(bars) * BAR / 1000; buy = f"{len(bars)} x 6 m"
        stock.append(dict(section=sec, pieces=len(lens), total_m=round(tot / 1000, 2), bars6m=len(bars), buy_m=buy_m, buy=buy,
                          kg=round(SECTION[sec] * tot / 1000, 2), eur_m=PRICE_M[sec], eur=round(PRICE_M[sec] * buy_m, 2),
                          layout=[sorted(b, reverse=True) for b in bars]))
    return stock


def _blank(ref):
    """review 02: blank sizes read from the DXF developments (flats.py writes flat_blanks.json), never typed"""
    B = json.load(open(os.path.join(HERE, "flat_blanks.json")))
    x, y = B[ref]
    return f"{round(x, 1):g} x {round(y, 1):g} (DXF)"


def sheets(caps=False):
    rows = []
    for ref, sh, en, es, mat, name, note, blank in SHEETS:
        names = name if isinstance(name, list) else [name]          # H3: two identical parts in one row
        kg = round(BYNAME[names[0]]["mass"] * (PERF if "perforated" in mat else 1.0), 4)   # per part
        rate = sheet_rate(mat)
        rows.append(dict(ref=ref, sheet=sh, en=en, es=es, material=mat, qty=len(names), kg=kg, kg_total=round(kg * len(names), 4), blank=_blank(blank), note=note,
                         eur=SHEET_EUR_FIXED.get(ref, round(kg * len(names) * rate, 2))))
    if caps:
        for ref, en, es, mat, qty, note, ukg in CAPS:
            rows.append(dict(ref=ref, sheet="2-4", en=en, es=es, material=mat, qty=qty, kg=0.0, kg_total=0.0, blank="25 x 25" if ref == "K1" else "16 x 16",
                             note=note + f" (about {ukg * 1000:.0f} g each, not counted)", eur=0.0))
    return rows


def bought(option=False):
    c = CASTER
    rows = []
    for ref, en, es, std, qty, ukg, ueur, sup, note in BOUGHT + (BOUGHT_OPTION if option else []):
        if ref == "C1":
            std, ukg, ueur, sup = c["swivel_code"], c["swivel_kg"], c["swivel_eur"], c["supplier"]
        if ref == "C2":
            std, ukg, ueur, sup = c["rigid_code"], c["rigid_kg"], c["rigid_eur"], c["supplier"]
        rows.append(dict(ref=ref, en=en, es=es, code=std, qty=qty, unit_kg=ukg, kg=round(ukg * qty, 3), unit_eur=ueur,
                         eur=round(ueur * qty, 2), supplier=sup, note=note))
    return rows


def powder_area():
    a = 0.0
    for r in cutlist():
        s = r["section"]; ln = r["length"] * r["qty"]
        if s.startswith("SHS"):
            w = float(s.split()[1].split("x")[0]); a += 4 * w * ln
        elif s.startswith("FB"):
            b, t = (float(v) for v in s.split()[1].split("x")); a += 2 * (b + t) * ln
        elif s.startswith("CHS"):
            a += math.pi * 25 * ln
    for r in sheets():
        if "5754" not in r["material"]:
            t = float(r["material"].split()[-1]); a += 2 * r["kg_total"] / (t * STEEL)
    return a / 1e6


def pan_area(net=False):
    """both faces of the aluminium parts (top pan, perforated shelf base), m2, coated separately. The coater charges a perforated sheet by its outline (net=False);
    the powder actually on it (weight) follows the net area (net=True)."""
    return sum(2 * r["kg"] / ((1.0 if (net or "perforated" not in r["material"]) else PERF) * float(r["material"].split()[-1]) * 2.70e-6) / 1e6
               for r in sheets() if "5754" in r["material"])


def summary():
    cl = cutlist(); sh = sheets(); bo = bought()
    steel = sum(r["mass"] * massfix.factor(r["name"]) for r in PARTS if r["group"] in ("base", "plate", "frame", "divider", "handle") and "weld nuts" not in r["name"]); alu = sum(r["kg"] for r in sh if "5754" in r["material"])
    casters = sum(r["kg"] for r in bo if r["ref"] in ("C1", "C2"))
    fast = sum(r["kg"] for r in bo if r["ref"] not in ("C1", "C2"))
    m2 = powder_area(); alu_m2 = pan_area(net=True); powder = (m2 + alu_m2) * 0.135   # check 4 Nov: powder on the aluminium counted too
    rolling = steel + alu + casters + fast + powder
    box_kg = sum(r["mass"] * massfix.factor(r["name"]) for r in PARTS if r["name"].startswith("Under-floor box") and "nuts" not in r["name"])
    knobs_kg = sum(r["kg"] for r in bo if r["ref"] in ("N5", "N6", "N11"))
    set_b_casters = 0.0
    rolling_b = None   # set B dropped (Edo 6 Nov)
    rating = CASTER["rating"]
    label = PAYLOAD_RATED
    by_sheet = {}
    for r in cl:
        by_sheet[r["sheet"]] = by_sheet.get(r["sheet"], 0) + r.get("model_kg_raw", r["model_kg"])   # unrounded: the sheet totals agree with each sheet's own header
    for r in sh:
        by_sheet[r["sheet"]] = by_sheet.get(r["sheet"], 0) + r["kg_total"]
    titles = {2: ("Base", "under-frame, caster bars, tray, crate box (removable)"), 3: ("Frame", "posts, side rails, far crossbars, cage and top longs"),
              4: ("Dividers", "3 mouth bars + 3 mid bars"), 5: ("Gel shelf", f"{len([c for c in CUT if c[0] == 'G1'][0][5])} bed bars, mouth tie, far plate, perforated base plate"),
              6: ("Top frame + pan", "aluminium pan (top longs on sheet 3)"), 7: ("Handles + retaining bar", "2 loop handles, swing-down retaining bar on a pivot, 1 J keeper cut from plate")}
    sheets_ = [dict(sheet=1, title="General arrangement", content="this sheet", kg=0.0)]
    sheets_ += [dict(sheet=k, title=titles[k][0], content=titles[k][1], kg=by_sheet[k]) for k in sorted(titles)]
    sheets_ += [dict(sheet=8, title="Cut list, bought parts", content="cut list, sheet-metal parts, bought parts, stock", kg=0.0)]
    mat = sum(s["eur"] for s in nest()); sm = sum(r["eur"] for r in sh); bp = sum(r["eur"] for r in bo); pw = (m2 + pan_area()) * POWDER_EUR_M2
    return dict(steel_kg=steel, alu_kg=alu, casters_kg=casters, fasteners_kg=fast, powder_m2=m2, alu_m2=alu_m2, powder_kg=powder,
                rolling_kg=rolling, rolling_b_kg=rolling_b, box_kg=box_kg, set_b_casters_kg=set_b_casters, caster_rating=rating, payload_rated=label, sheets=sheets_,
                eur_bar=mat, eur_sheet=sm, eur_bought=bp, eur_powder=pw)


if __name__ == "__main__":
    for r in cutlist():
        print(r["ref"], r["section"], r["length"], r["qty"], r["total_kg"], r["model_kg"])
    for s in nest():
        print(s)
    for r in sheets():
        print(r["ref"], r["kg"], r["eur"])
    S = summary()
    print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in S.items() if k != "sheets"})
    for s in S["sheets"]:
        print(s)


# ---------------------------------------------------------------- Issue 01 document register (one number per drawing / document)
ISSUE = "01"; ISSUE_DATE = "2026-11-11"; STATUS_ES = "PARA PRESUPUESTO"
DRAWINGS = {1: "CB4-001", 2: "CB4-002", 3: "CB4-003", 4: "CB4-004", 5: "CB4-005", 6: "CB4-006", 7: "CB4-007", 8: "CB4-008", 9: "CB4-009", 10: "CB4-010"}
SHEET_TITLES_ES = {1: "Conjunto general", 2: "Base", 3: "Estructura y barandillas", 4: "Barras divisorias", 5: "Estante de geles", 6: "Largueros superiores y bandeja",
                   7: "Asas y barra de retención", 8: "Lista de corte y compras", 9: "Caja inferior, taladros, plegados y purgas", 10: "Desarrollos de chapa (referencia)"}
N_SHEETS = len(DRAWINGS)
DOCS = [  # number, document, file, format
    ("CB4-001 a CB4-010", "Planos (10 hojas A3)", "carro_4x4_planos_rev01.pdf", "PDF"),
    ("CB4-011", "Notas de fabricación (2 páginas)", "carro_4x4_notas_fabricacion_rev01.pdf", "PDF"),
    ("CB4-012", "Registro de control (rellenar y firmar)", "carro_4x4_registro_control_rev01.pdf", "PDF"),
    ("CB4-013", "Lista de corte, chapa, compras y material", "carro_4x4_lista_corte_rev01.xlsx", "XLSX"),
    ("CB4-014", "Modelo 3D del conjunto", "carro_4x4_rev01.step", "STEP"),
    ("CB4-015", "Desarrollos de chapa para corte láser (1 archivo por pieza)", "carro_4x4_dxf_rev01.zip", "DXF (zip)"),
]

ES_CODE = {  # Spanish for the English parts of order codes / standards (shop documents are Spanish from Issue 01)
    "similar to DIN 6336, Ø25": "similar a DIN 6336, Ø25",
    "Al/inox 4.8x8 or 4.8x10 per the maker's grip table (confirm)": "Al/inox 4,8x8 o 4,8x10 según la tabla de espesores a remachar del fabricante (confirmar)",
    "Al/inox 4.8, large flange 14, two lengths per the maker's grip table (confirm)": "Al/inox 4,8, cabeza ancha Ø14, dos longitudes según la tabla de espesores a remachar del fabricante (confirmar)",
    "anaerobic, medium strength": "anaeróbico, resistencia media",
}


def es_mat(m):
    import re as _re
    return _re.sub(r"(\d)\.(\d)", r"\1,\2", m.replace("perforated", "perforada"))


def es_sec(sec):
    """section in Spanish, as on the drawings: SHS 25x25x1.5 -> tubo 25x25x1,5; FB 25x5 -> pletina 25x5; CHS 25x2 -> tubo Ø25x2"""
    import re as _re
    k, dims = sec.split(" ", 1)
    out = {"SHS": "tubo ", "FB": "pletina ", "CHS": "tubo Ø"}[k] + dims
    return _re.sub(r"(\d)\.(\d)", r"\1,\2", out)


def es_buy(b):
    import re as _re
    m = _re.match(r"(\d+) x 6 m", b)
    if m:
        return f"{m.group(1)} barra{'s' if m.group(1) != '1' else ''} de 6 m"
    return b.replace("cut length", "recorte de")
