# Edo flag cart Issue 01

Loaded length 1445, overall 1397 x 546 x 1733 mm; tare 87.2 kg; payload 136 kg; laden CoG 787 AGL.

| Group | Check | Value | Limit | Result | Note |
|---|---|---|---|---|---|
| van | Mercedes Sprinter (high roof) rear door, upright | 1733 high | 1927 door | PASS | +194 spare (rule: >= 50) |
| van | VW Crafter normal roof rear door, upright | 1733 high | 1605 door | **FAIL** | -128 spare (rule: >= 50) |
| van | VW Crafter high roof rear door, upright | 1733 high | 1840 door | PASS | +107 spare (rule: >= 50) |
| van | Ford Transit H2 rear door, upright | 1733 high | 1748 door | **MARGINAL** | +15 spare (rule: >= 50) |
| van | Ford Transit H3 rear door, upright | 1733 high | 1987 door | PASS | +254 spare (rule: >= 50) |
| van | Iveco Daily H1 rear door, upright | 1733 high | 1450 door | **FAIL** | -283 spare (rule: >= 50) |
| van | Iveco Daily H2 rear door, upright | 1733 high | 1800 door | PASS | +67 spare (rule: >= 50) |
| van | Iveco Daily H3 rear door, upright | 1733 high | 2000 door | PASS | +267 spare (rule: >= 50) |
| van | Renault Master 2010-24 rear door, upright | 1733 high | 1627 door | **FAIL** | -106 spare (rule: >= 50) |
| van | Renault Master 2024-on rear door, upright | 1733 high | 1755 door | **MARGINAL** | +22 spare (rule: >= 50) |
| van | Mercedes Vito rear door, upright | 1733 high | 1260 door | **FAIL** | -473 spare (rule: >= 50) |
| van | Ford Transit Custom rear door, upright | 1733 high | 1314 door | **FAIL** | -419 spare (rule: >= 50) |
| van | Opel Vivaro rear door, upright | 1733 high | 1220 door | **FAIL** | -513 spare (rule: >= 50) |
| lift | EN 81-70 Type 1 | 1445 x 546 loaded | 1300 x 1000, door 800 | **FAIL** | length -145, width +454, door +254; turning doesn't help |
| lift | EN 81-70 Type 2 | 1445 x 546 loaded | 1400 x 1100, door 900 | **FAIL** | length -45, width +554, door +354; turning doesn't help |
| lift | EN 81-70 Type 3 | 1445 x 546 loaded | 2100 x 1100, door 900 | PASS | length +655, width +554, door +354; turning doesn't help |
| lift | CTE small accessible car from 21 Feb 2025 (net of 15 mm finishes) | 1445 x 546 loaded | 1270 x 970, door 800 | **FAIL** | length -175, width +424, door +254; turning doesn't help |
| lift | CTE small accessible car before 21 Feb 2025 (net of 15 mm finishes) | 1445 x 546 loaded | 1220 x 970, door 800 | **FAIL** | length -225, width +424, door +254; turning doesn't help |
| lift | CTE large accessible car (net of 15 mm finishes) | 1445 x 546 loaded | 1370 x 1070, door 800 | **FAIL** | length -75, width +524, door +254; turning doesn't help |
| lift | Retrofit 320 kg four-person | 1445 x 546 loaded | 1050 x 840, door 700 | **FAIL** | length -395, width +294, door +154; turning doesn't help |
| lift | Existing-building smallest wheelchair-usable car (net of 15 mm finishes) | 1445 x 546 loaded | 1170 x 870, door 800 | **FAIL** | length -275, width +324, door +254; turning doesn't help |
| door | Accessible door (CTE minimum clear) | 546 wide | 800 clear | PASS | +254 spare; handles and caster swing decide the marginal cases |
| door | Spanish 825 leaf | 546 wide | 750 clear | PASS | +204 spare; handles and caster swing decide the marginal cases |
| door | Spanish 725 leaf | 546 wide | 650 clear | PASS | +104 spare; handles and caster swing decide the marginal cases |
| door | Spanish 625 leaf | 546 wide | 550 clear | **MARGINAL** | +4 spare; handles and caster swing decide the marginal cases |
| stability | lateral tip, unladen | 16.7 deg (CoG 676) | >= 13.0 deg | PASS | swivels straight |
| stability | lateral tip, unladen, swivels trailing in | 13.6 deg | >= 13.0 deg | **MARGINAL** | swivel offset 80 |
| stability | longitudinal tip, unladen | 38.6 deg | >= 19.8 deg | PASS | CoG assumed mid-wheelbase |
| stability | lateral tip, laden | 14.5 deg (CoG 787) | >= 13.0 deg | PASS | swivels straight |
| stability | lateral tip, laden, swivels trailing in | 11.7 deg | >= 13.0 deg | **FAIL** | swivel offset 80 |
| stability | longitudinal tip, laden | 34.4 deg | >= 15.1 deg | PASS | CoG assumed mid-wheelbase |
| casters | load per caster, S 1.5 (smooth floors) | 112 kg | 200 kg rated | PASS | 223 kg total over 4 casters, three-wheel rule |
| casters | load per caster, S 2.0 (seams and thresholds) | 149 kg | 200 kg rated | PASS | 223 kg total over 4 casters, three-wheel rule |
| casters | load per caster, S 2.5 (truck-deck transfers) | 186 kg | 200 kg rated | PASS | 223 kg total over 4 casters, three-wheel rule |
| rolling | 10 mm cable, front pair square-on | 456 N | momentum does most of it | INFO | F/W 0.42 at h/D 3.8 % |
| rolling | 20 mm cable, front pair square-on | 690 N | momentum does most of it | INFO | F/W 0.63 at h/D 7.7 % |
| rolling | 30 mm cable, front pair square-on | 909 N | momentum does most of it | INFO | F/W 0.83 at h/D 11.5 % |
| casters | swivel sweep radius | 214 | keep frame, box, brake, toes outside (+120 at feet) | INFO |  |
| ramp | push up a 3000 ramp to a 600 sill (11.5 deg) | 470 N | 150 N per person to start (EN 1757 at 250 kg) | INFO | about 4 people, or a winch or tail-lift; same force to hold back |
| ramp | ramp rating with one person on it | 303 kg | 408 kg | PASS | cart + load + one 80 kg person |
| proportions | height / width (mini class 2.95-3.15) | 3.17 | <= 3.15 | **MARGINAL** | benchmarks: Backstage MINI 2.95, Hippo 2.99, Grip House Mini 3.15; lower is steadier |
| weight | tare, generator estimate | 87.2 kg |  | INFO | frame 22.2, rails 6.8, dividers 4.8, sheet 18.4, casters 15.4, handles 1.5, extras 18.1 |
| weight | estimate vs known tare | +1 % | known 86.2 kg | INFO | calibration of the generator on this cart |
| weight | tare with 0 % allowance | 87.2 kg |  | INFO | unmodelled plates, strips, tabs, welds; the generator ran 1-15 % light on known carts |
| weight | payload modelled | 136 kg |  | INFO | 22 flags (11 per bay) 66; 2 boards 22; gel rolls 8; light gear on pan (use limit) 10; 2 half crates in the box 30 |
