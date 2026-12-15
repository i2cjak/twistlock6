# TwistLock 6 Rev D · fit and manufacturing review

**Prototype quotation only.** Both boards passed ERC, DRC, parity and connectivity. All 34 intended SolidCraft poses cleared. Six deliberate misuses hit the intended obstructions. No samples have been fabricated. Load capacity, mating yield, endurance and the actual pin supply remain unqualified.

[Illustrated review](TL6D-review.pdf) · [Calculations](../../mfg/revD/checks.txt) · [SolidCraft records](../../mfg/revD/clearance.json) · [CNC list](../../mfg/revD/CNC.csv) · [Parts](parts.csv) · [Stock observations](stock.json)

## What changed

D replaces the two cut guides with stock 4 mm dowels, moves the left contact triangle and large guide, and changes both CNC fixtures. Two 0.90 mm wide support rails set the nose plane. Unequal flat-bottom stops set pilot projection during bonding. No trimming, grinding or tip forming. The remaining custom parts are the FR4 guide, spindle, cam and stationary gate. The PCB layout, guide and fixture set must travel together.

| Bare pad and opening envelope | Width × height, mm | Area, mm² |
|---|---:|---:|
| D | 6.040 × 3.010 | 18.1804 |
| C | 5.880 × 2.880 | 16.9344 |
| [TC2030-IDC-NL](https://www.tag-connect.com/wp-content/uploads/bsk-pdf-manager/2019/12/TC2030-IDC-NL-Datasheet-Rev-B.pdf) | 6.071 × 3.023 | 18.3526 |
| [TC2030-IDC](https://www.tag-connect.com/wp-content/uploads/bsk-pdf-manager/2019/12/TC2030-IDC-Datasheet-Rev-B.pdf) | 6.763 × 7.455 | 50.42 |

D trades 7.36% more area than C for larger keys and lower modeled bending. The nominal 0.94% advantage over NL is only 31 µm across and 13 µm vertically. Manufacturing variation can reverse it. Component courtyard 7.50 × 5.90, nose 7.00 × 5.40 × 3.72, rear reserve 6.40 × 3.70. The adapter itself is 14.2 × 16. Allow gate reach to X +9, 18 above and 2.9 below, plus cable and finger clearance. Keep independent pads and any exposed metal out of the rear swept region. Check the rear reserve manually when integrating into another board.

## Interface and use

All dimensions are mm. Origin at spindle center on the top seating plane. X right and Y up in mechanical views. Negate Y in KiCad. P1 to P6 are VTREF sense, SWDIO, GND, SWCLK, SWO, nRESET. Six positions cover two-wire SWD plus reset and trace. Check cable continuity before energizing. The coupon is an isolated gauge.

| Feature | X | Y | Finished geometry |
|---|---:|---:|---|
| Lead | −2.680 | +1.150 | Ø0.84 NPTH |
| Follower | +2.620 | +1.120 | Ø0.64 NPTH |
| P1, P3 | −1.445 | +0.940, −0.940 | Ø1.00 ENIG |
| P2 | −2.440 | −0.060 | Ø1.00 ENIG |
| P4, P6 | +1.500 | −0.940, +0.940 | Ø1.00 ENIG |
| P5 | +2.440 | 0 | Ø1.00 ENIG |
| Blade opening | 0 | 0 | Vertical NPTH capsule 1.40 × 2.80, R0.70 |

With power off, feel for the bevel. Seat the longer, larger pilot by the angled silk, then the smaller one. Hold the carrier flat. Press the cam fully and turn counterclockwise as seen from above through 90°. Release at the stop and confirm the cam has risen. Reverse to remove. An intermediate release can hang up on the gate. Depress again before completing the turn. No loose retaining clip.

The insertion blade points along Y and the locked blade along X. In the model these correspond to −90° and 0°. At full depression sample the entire sweep in 15° steps at each thickness. The captured open and locked indices, 3° overrun at either stop, partial push and backwards approach were separately modeled. The post blocks the first five attempts. Reversal hits both pilots. A lone chamfer can enter an incorrect hole partway. The nominal large shank exceeds the small hole by 0.160. The guide span exceeds the distance available between either hole and the slot. At ≤1° approach, a ≤0.14 stock lead-in and ≤0.92 blade thickness leave ≥0.048 of straight follower ahead of the blade. Verify this on incoming parts.

## Side load and fit

The two [Ø0.80](https://business.walmart.com/ip/0-8x4mm-Dowel-Pins-20-Pack-Round-Head-Flat-Chamfered-End-Dowel-Pin/1546124346) and [Ø0.60](https://business.walmart.com/ip/0-6x4mm-Dowel-Pins-20-Pack-Round-Head-Flat-Chamfered-End-Dowel-Pin/1637168844) listings specify 304 stainless, 4 mm long. The 0.10 chamfer is a CAD assumption. Diameter tolerance, end form, temper and manufacturer part numbers remain unconfirmed. Qualify as received. Do not treat the retail codes as MPNs.

- Measure each pin and hole. For the conservative calculation require shaft diameters ≥0.796 and ≥0.596, a uniform lead-in ≤0.14, lead and follower projection 1.40 and 1.20 ±0.02, and **0.035–0.044 diametral clearance** on each pair. Match actual axis pitch within 0.008, each pattern 5.300 ±0.004, relative axis error ≤0.007 through engagement. Verify a free drop without forcing. Standard PCB tolerances alone cannot guarantee interchangeability.
- The matched pair gives 0.0175–0.022 radial float per pilot, up to 0.044 reversal travel. With 0.004 additional pattern error per end, yaw is bounded by 2 asin(0.026 / 5.292) = 0.563° one way. Maximum lateral movement from this fit at the cable is about 0.139 one way. Short, slack cable and local support are essential.
- Require ≥0.490 exposed copper radius, ≤0.525 copper radius, each land center within 0.025, tip Ø≤0.500, matched tip-to-pad registration ≤0.037 in the measured pilot frame and ≤0.017 additional lateral motion from flex, tip runout and rocking combined. Maximum offset is 0.026 × (1 + 2 × 2.083 / 5.292) + 0.037 + 0.017 = 0.1005. **Every full tip stays inside the pad by ≥0.1395**, with ≥0.4028 to adjacent copper under those limits. Verify by witness marks under load. A thicker dowel cannot eliminate clearance or overturning.
- Model a 1 N side load at Z≤8.26 and radius ≤10.23 with 0.25 N centered pull. The single-pin bound is 3.2 N. A Ø0.596 cantilever at 1.22 with E=190 GPa gives 188 MPa bending and 1.65 µm deflection, down from 347 MPa and 4.15 µm. The large pin gives 92 MPa. These values exclude stress concentrations. Maximum projected bearing at 0.72 is 7.46 MPa. Require proof of no permanent set, bond slip or splitting. Actual yield and fatigue life are unknown.
- Require a 2.55 minimum effective seating radius, ≤1.25 N mm bias and locally supported target. Moment demand is 1 × (8.26 + 1.50) + 1.25 = 11.01 N mm. Estimated strip slope uses E=16 GPa, width 5 and unsupported span 3. Limit measured tilt to 0.90°. Estimated lateral contact demand is 0.60 × (0.30 + sin 0.90°) = 0.190 N per tip. Supplier transverse rating remains unverified.

| Board | Net seating force, min | Predicted first lift with 0.25 N pull | Strip slope | Turn clearance, min |
|---|---:|---:|---:|---:|
| 0.72 | 5.10 N | 1.14 N | 0.761° | 1.50 |
| 1.20 | 6.36 N | 1.47 N | 0.164° | 1.02 |
| 1.76 | 7.84 N | 1.85 N | 0.052° | 0.46 |

These are static estimates for measured assemblies. A 2 N yank exceeds the design case. First lift is distinct from destructive pull-through. The 1.20 mm coupon order covers the middle case only. Qualify both thickness extremes on spare boards.

## Manufacturing and assembly

[PCB rules](https://jlcpcb.com/capabilities/pcb-capabilities) · [Alternate PCB rules](https://www.pcbway.com/capabilities.html) · [CNC guidance](https://jlccnc.com/help/article/cnc-machining-design-guideline) · [Alternate CNC guidance](https://www.pcbway.com/helpcenter/cnc_engineering_questions/How_to_Reduce_CNC_Machining_Costs_with_Better_Part_Design.html) · [Stored limits](../../mfg/revD/profile.json)

1. Specify 2-layer FR4, 1 oz, ENIG, 1.20 target and 1.60 carrier. The 1.40 router path exceeds 1.00 and 0.80 published minima, with a 2:1 capsule. Pad-to-slot 0.2648, pad-to-pilot 0.3136, gap 0.3283 and hole web 1.5975 nominal. Gauge finished copper-to-route clearance ≥0.20 and slot 1.40 × 2.80 ±0.04. Hold slot center within 0.020 of the measured key frame. Use just one route representation. Never combine the Excellon route and alternate GM1 set. Carrier tracks 0.20, vias 0.60/0.30 with spring keepout. Legend stroke ≥0.15. No target paste.
2. N1 is panel-supported unclad FR4. Drill Ø0.88/0.68 adhesive bores and Ø0.98 spindle passage before routing. Two-sided drilling limits approach to 2.74D. Use a Ø1.28 endmill for R0.64 galleries through 3.72, reach 2.91D. Profile last. The 0.154 enclosed ligament is an explicit process exception. Obtain fab acceptance and inspect for delamination. Standard ±0.05 or ISO 2768-m cannot establish the registration requirements.
3. D1 uses guide-bushed turning on 304 with sacrificial stock. Hold Ø0.900 ±0.010 over the 16.81 shank, mill the 2.24 × 1.00 ±0.02 head with R0.50 ends, thickness 0.90 ±0.02, turn R0.035 shoulder. Keep stock on until cutoff. The workholding blank is reference only. Turn the 304 gate from bar. Keep the Ø5 cap blocking shoulder flat. K1 uses two axial orientations, Ø4 endmill for R3 ends and R2.62 pockets, Ø1.02 ±0.02 through socket from both ends, ≤4.64D. Mask the bore for hard anodizing. Check stop edges after finishing. No threaded or trapped cuts.
4. F1 is a 304 shoulder nest. Spot-face Ø0.99 seats 1.734 deep with ≤0.010 plane spread. Back-drill Ø0.70 relief at 4.67D. Check the 0.338 drilled webs and 0.02–0.06 barrel running clearance. Seat the six barrels, solder the carrier at 0.044 nominal joint thickness and mount J1 separately. Verify free height 0.50 ±0.06 and ≤0.05 spread. Screen stroke 0.37–0.63 against 0.889 minimum available. Use ≤0.60 N per contact and ≤3.20 N combined, about 2.91 nominal.
5. F2 is a two-setup 6061 cradle. Face the two support rails at Z0. Mill the 1.04 open trench with Ø1 through the ends. The 0.91 fences locate the blade. Finish the Ø0.83 and Ø0.63 flat seats 0.50 and 0.30 below the Z−0.90 floor. Use flat-ended tools. Confirm access between raised features. Set factory lead-ins down, nominal embedment 2.60 and 2.80. Keep adhesive out of the shallow seats. Verify pin position optically while curing. Register F3 on the two bosses at 32 pitch and clamp at the ends. Inspect the seated carrier against three rests and verify the bridge underside at 17.11 ±0.025. Gauge after cure.
6. Install the spindle parallel to Y at the open detent. Fit the spring and bond the spindle to the button with ≥8.9 overlap. Screen spring ≥8.30 N at installed length 6.63, rate ≥2.63 N/mm and full push ≤14.8 N. Hold effective stroke 2.30 ±0.08 and cam sweep 90° ±1°. Require combined blade-to-slot center error ≤0.115 and angle ≤3°. Worst passage reserve 0.0215, lock projection 0.2735 before ≤0.02 deburr, capture overlap ≥0.20 and release clearance ≥0.13. Confirm spring return into both stops.
7. Proof-test ±12 N mm at both indices, the combined cable case in four directions, continuity, witness marks, seating, cycling at 100 and 1,000 operations and destructive pull-through on spares. Reject tip escape, shorts, axial hang-up, permanent deformation, lost indexing and cracked webs. The nominal STEP and CAM checks cannot establish these physical results.
