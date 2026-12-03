# Backstage G-01 MINI (reference)

Loaded length 1431, overall 1388 x 540 x 1588 mm; tare 53.6 kg; payload 106 kg; laden CoG 829 AGL.

| Group | Check | Value | Limit | Result | Note |
|---|---|---|---|---|---|
| van | Mercedes Sprinter (high roof) rear door, upright | 1588 high | 1927 door | PASS | +339 spare (rule: >= 50) |
| van | VW Crafter normal roof rear door, upright | 1588 high | 1605 door | **MARGINAL** | +17 spare (rule: >= 50) |
| van | VW Crafter high roof rear door, upright | 1588 high | 1840 door | PASS | +252 spare (rule: >= 50) |
| van | Ford Transit H2 rear door, upright | 1588 high | 1748 door | PASS | +160 spare (rule: >= 50) |
| van | Ford Transit H3 rear door, upright | 1588 high | 1987 door | PASS | +399 spare (rule: >= 50) |
| van | Iveco Daily H1 rear door, upright | 1588 high | 1450 door | **FAIL** | -138 spare (rule: >= 50) |
| van | Iveco Daily H2 rear door, upright | 1588 high | 1800 door | PASS | +212 spare (rule: >= 50) |
| van | Iveco Daily H3 rear door, upright | 1588 high | 2000 door | PASS | +412 spare (rule: >= 50) |
| van | Renault Master 2010-24 rear door, upright | 1588 high | 1627 door | **MARGINAL** | +39 spare (rule: >= 50) |
| van | Renault Master 2024-on rear door, upright | 1588 high | 1755 door | PASS | +167 spare (rule: >= 50) |
| van | Mercedes Vito rear door, upright | 1588 high | 1260 door | **FAIL** | -328 spare (rule: >= 50) |
| van | Ford Transit Custom rear door, upright | 1588 high | 1314 door | **FAIL** | -274 spare (rule: >= 50) |
| van | Opel Vivaro rear door, upright | 1588 high | 1220 door | **FAIL** | -368 spare (rule: >= 50) |
| lift | EN 81-70 Type 1 | 1431 x 540 loaded | 1300 x 1000, door 800 | **FAIL** | length -131, width +460, door +260; turning doesn't help |
| lift | EN 81-70 Type 2 | 1431 x 540 loaded | 1400 x 1100, door 900 | **FAIL** | length -31, width +560, door +360; turning doesn't help |
| lift | EN 81-70 Type 3 | 1431 x 540 loaded | 2100 x 1100, door 900 | PASS | length +669, width +560, door +360; turning doesn't help |
| lift | CTE small accessible car from 21 Feb 2025 (net of 15 mm finishes) | 1431 x 540 loaded | 1270 x 970, door 800 | **FAIL** | length -161, width +430, door +260; turning doesn't help |
| lift | CTE small accessible car before 21 Feb 2025 (net of 15 mm finishes) | 1431 x 540 loaded | 1220 x 970, door 800 | **FAIL** | length -211, width +430, door +260; turning doesn't help |
| lift | CTE large accessible car (net of 15 mm finishes) | 1431 x 540 loaded | 1370 x 1070, door 800 | **FAIL** | length -61, width +530, door +260; turning doesn't help |
| lift | Retrofit 320 kg four-person | 1431 x 540 loaded | 1050 x 840, door 700 | **FAIL** | length -381, width +300, door +160; turning doesn't help |
| lift | Existing-building smallest wheelchair-usable car (net of 15 mm finishes) | 1431 x 540 loaded | 1170 x 870, door 800 | **FAIL** | length -261, width +330, door +260; turning doesn't help |
| door | Accessible door (CTE minimum clear) | 540 wide | 800 clear | PASS | +260 spare; handles and caster swing decide the marginal cases |
| door | Spanish 825 leaf | 540 wide | 750 clear | PASS | +210 spare; handles and caster swing decide the marginal cases |
| door | Spanish 725 leaf | 540 wide | 650 clear | PASS | +110 spare; handles and caster swing decide the marginal cases |
| door | Spanish 625 leaf | 540 wide | 550 clear | **MARGINAL** | +10 spare; handles and caster swing decide the marginal cases |
| stability | lateral tip, unladen | 16.2 deg (CoG 765) | >= 13.0 deg | PASS | swivels straight |
| stability | lateral tip, unladen, swivels trailing in | 14.1 deg | >= 13.0 deg | PASS | swivel offset 60 |
| stability | longitudinal tip, unladen | 33.8 deg | >= 19.8 deg | PASS | CoG assumed mid-wheelbase |
| stability | lateral tip, laden | 15.0 deg (CoG 829) | >= 13.0 deg | PASS | swivels straight |
| stability | lateral tip, laden, swivels trailing in | 13.0 deg | >= 13.0 deg | **MARGINAL** | swivel offset 60 |
| stability | longitudinal tip, laden | 31.7 deg | >= 15.1 deg | PASS | CoG assumed mid-wheelbase |
| casters | load per caster, S 1.5 (smooth floors) | 80 kg | 136 kg rated | PASS | 160 kg total over 4 casters, three-wheel rule |
| casters | load per caster, S 2.0 (seams and thresholds) | 106 kg | 136 kg rated | PASS | 160 kg total over 4 casters, three-wheel rule |
| casters | load per caster, S 2.5 (truck-deck transfers) | 133 kg | 136 kg rated | PASS | 160 kg total over 4 casters, three-wheel rule |
| rolling | 10 mm cable, front pair square-on | 376 N | momentum does most of it | INFO | F/W 0.48 at h/D 4.9 % |
| rolling | 20 mm cable, front pair square-on | 581 N | momentum does most of it | INFO | F/W 0.74 at h/D 9.9 % |
| rolling | 30 mm cable, front pair square-on | 789 N | momentum does most of it | INFO | F/W 1.01 at h/D 14.8 % |
| casters | swivel sweep radius | 166 | keep frame, box, brake, toes outside (+120 at feet) | INFO |  |
| ramp | push up a 3000 ramp to a 600 sill (11.5 deg) | 336 N | 150 N per person to start (EN 1757 at 250 kg) | INFO | about 3 people, or a winch or tail-lift; same force to hold back |
| ramp | ramp rating with one person on it | 240 kg | 408 kg | PASS | cart + load + one 80 kg person |
| proportions | height / width (mini class 2.95-3.15) | 2.94 | <= 3.15 | PASS | benchmarks: Backstage MINI 2.95, Hippo 2.99, Grip House Mini 3.15; lower is steadier |
| weight | tare, generator estimate | 53.6 kg |  | INFO | frame 14.4, rails 6.0, dividers 2.8, sheet 20.6, casters 8.8, handles 1.0 |
| weight | estimate vs known tare | -15 % | known 63.2 kg | INFO | calibration of the generator on this cart |
| weight | tare with 10 % allowance | 59.0 kg |  | INFO | unmodelled plates, strips, tabs, welds; the generator ran 1-15 % light on known carts |
| weight | payload modelled | 106 kg |  | INFO | 28 flags 84; 2 boards 22 |
