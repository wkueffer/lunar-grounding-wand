# The design in one file

> **Revision 5 (2026-12-29) makes the wand 850 mm long with a 200 mm tip and replaces the crew steps. `rev5-spec.md` lists what that changes, and `rev4-spec.md` what changed before it. The rest of this page still holds.**

> **Corrected since this was frozen on 2026-12-27. Where the two differ, `submission/` is right.**
>
> | | Below | Now |
> |---|---|---|
> | Declared first pulse | 0.43 mA over the suit | 0.24 mA into the palm of the glove, under the 1.0 mA limit for our assumed spark only: the highest of 8 runs with a hand on the grip. Over the suit, at most 0.16 mA |
> | Same, 0.17 ns spark | 1.1 mA | 0.32 to 0.56 mA into the palm, 0.16 to 0.63 over the suit |
> | Same, 0.3 ns, hand on the grip | not computed | 0.07 to 0.16 mA over the suit, 0.12 to 0.24 mA into the palm |
> | Published spark law, 1 mm gap | not run | at most 0.06 mA over the suit, 0.10 mA into the palm |
> | First pulse table in section 3 | runs stopped at 25 ns | read low, because the pulse peaks near 30 ns. Use `submission/09-electrical-data.xlsx` |
> | Foam lowers the pulse | about 14 times | 37 to 59 times |
> | Crew steps and count | hold for green, or count 15 from the last blink | count six, then green and a meter that says LOW |
> | Latch, click and release | about 15 N and 33 N | about 24 N and 24 N |
> | Clean mouth margin | 2.5 | 2.5 to 1.0 |
> | Faults walked | 21 single, 196 pairs | 30 single, 408 pairs, 3,328 triples, with the meter |

This was the only source of numbers for the entry, drawings, parts list and plates.

Nothing has been built or measured. Every number is calculated, simulated, read from a source, or assumed; the tag says which. If a document needs a number that is not here, compute it, tag it, and report it. Do not change a number here.

## 1. The idea in four sentences
A charged suit (110 kV, 200 pF, 1.21 J) must be drained before the astronaut touches the lander. The astronaut pushes a 0.7 m resistive wand, joined to the suit by an insulated lead, into a metal cup on the lander until it clicks. The spark happens 42 cm deep inside a foam-lined metal cup, about 0.8 m from the glove (the glove itself stays about 0.35 m outside the cup's metal rim), and 2.4 gigaohms holds the current to 0.046 mA while the suit drains to 100 V in about 4 s (about 180 V at 4 s with average shadow plasma). A neon lamp powered only by the discharge shows that charge is flowing; a green light and tone say it is done.

Title: Resistive Wand and Shielded Cup: Draining a Charged Spacesuit Before the Ladder. Short name in text: "the wand" and "the cup".

## 2. Parts and sizes (mm)
Use these part names everywhere. Same design for bench and flight; only materials differ.

**Cup assembly (2 per lander, one each side of the ladder foot, installed before launch)**
| Part | Size | Bench | Flight |
|---|---|---|---|
| cup-shell | 127 OD x 120.65 ID x 609.6 long. UNCUT 24 in stock tube, ends deburred | 6061-T6 tube, McMaster 9056K97 | same, 6061-T6 |
| angle-clip, 3 | 20 x 20 x 3 x 25 long, one M4 through the tube wall, one M4 to the end plate | aluminum angle | 6061-T6 |
| end-plate | 127 disc (bench may be 152 square), 3.175 thick | 6061 plate | 6061-T651 |
| base-board | 98 disc, 1.6, copper on the front face | FR4 copper clad | G-10CR |
| post-tube | 15.875 OD x 12.7 ID x 164 | FR4 | G-10CR |
| post resistors | 0.6 G, three 200 megohm in series | 3 x Ohmite SM104032006FE (10 kV, bench 5 kV only) | 3 x Ohmite SM108032006FE (20 kV), 12 week lead time |
| contact-pad | HOLLOW cap 16 dia x 24, side wall 1, face 2, rear web 1.5; it is its own spring (3 travel, about 7 N, estimate); 1e5 to 1e7 ohm end to end; NO metal, no copper disc, no spring | thin flexible print with a brushed carbon coat, checked with an ohmmeter | molded resistive silicone, kept at 233 K by the cup |
| aiming-cone | 50 dia x 38 (0.5 clear of the pad, bonded on the post tube) | print | PEEK |
| post-socket | 40 dia base | print | PEEK |
| foam-lining | one 19.1 thick sheet rolled into the tube, free bore 82.4, from 90 behind the metal rim to the base board (518 long) | Eccosorb LS-18 carbon-loaded polyurethane foam, one 24 x 24 in sheet, 3/4 in thick | same class; vacuum outgassing and a polyimide-foam substitute to be tested |
| collar (flare) | 180 ID mouth, 60 overlap on the shell, 60 forward, 3.5 wall, bore 127.9 | print | PEEK |
| centering-guide | cone, 118 at the mouth to a 24 throat at 180 deep, 3 wall; outside no larger than 80 where it enters the lining | print | PEEK |
| dust-petals, 2 layers | 187.4 dia x 0.5, 12 slits, 8 center hole, at the flare lip | PTFE sheet | polyimide film (PTFE is brittle at 77 K) |
| petal-keeper | ring | print | PEEK |
| latch fingers | the last 40 mm of the centering guide is thinned to 2 and slit into 6 spring fingers with an inward bump (17 bore), ringing the rod at 200 deep. A ridge on the rod snaps past them: a straight push of about 15 N clicks, a straight pull of about 33 N (26 to 44 for friction 0.2 to 0.4) releases, calculated at room temperature, not cold. They surround and center the rod (0.56 of play against 1.00 of catch), so an off-center wand still clicks | print | PEEK, part of the guide |
| seat mark | no moving part: a 30 wide black band painted on the white-painted wand, 446 to 476 behind the tip face, so that when seated it sits just behind the petals. Band hidden = seated. Any black showing = not seated or slipping out (final place set on the mock-up) | paint | ceramic-filled paint, to select |
| mount standoffs, 4 | G10, 30 long, about 1 cm2; plus a wide thin bond foil, shell to lander | plywood V blocks | G-10CR, copper foil |
| heater, blanket, thermostat | two 20 W strips per cup, 8 W per lamp box, set to 233 K, one controller caps everything at 40 W; blanket on the shell only, never on collar or mouth | none | film heaters, multilayer blanket |

Geometry: metal rim z = 0; pad face at 420 deep; post 188 (pad face to base board: pad cap 24 + tube 164); board 1.6; total 609.6. Surface path from rod to metal rim over petals and flare 147. The mouth points 10 to 20 degrees down.

**At the base board**, from the board copper to the shell: pad capacitor 0.94 nF (five 4.7 nF in series), one 2 gigaohm bleed, one 1000 V gas tube. Then 10 megohm to the lamp box wire. **Lamp box (1 per cup)** 110 x 70 x 45 with black hood 40 deep: neon lamp (4.7 kilohm in series) across 4.7 nF, a second 2 gigaohm bleed, 300 V gas tube as clamp. Splitting the bleed and adding the 1000 V tube means no open part or wire in the lamp circuit can stop the drain.
Green light, suit-audio tone, a steady amber light (box has power, still waiting) and a 40 V contact check run from lander power: 0.5 W idle, 3 W active (estimate); only one cup is active at a time. The circuit is not designed. Its logic is fixed: all of the path current returns to the shell through one 100 kilohm sense resistor on the base board, with a diode pair across it so an open sense resistor cannot stop the drain. Green only when (1) that current has stayed under 0.2 microamp for 1 s and (2) a 40 V test pulse in that second pushes about 8 nanocoulombs into the path, the charge a 200 pF suit takes. The pulse source sits in series with the sense resistor and the pulse is read through that same resistor, so a shorted sense resistor or dead amplifier reads as no suit and the light stays amber. A broken lead or open resistor takes almost none, so green should stay off. The pulse is a 17 nA step (1.7 mV on 100 kilohm) against 28 to 155 nA of plasma current; telling them apart is not shown. Above 0.2 microamp of plasma current (about 2.6 m2 in the worst design plasma) green can never come. The light must be amber BEFORE the push: green before the push means a faulty light, use the other cup. The base board has two return points: the sense point (0.94 nF, bleed, 1000 V tube, and the return wire from the lamp box) and the shell; the 100 kilohm with its diode pair joins them. (An earlier rule used the board node voltage under 29 V. It was wrong: the lamp capacitor lags the suit, so green would have come at 9 s, at 28 s in average plasma and never in the worst.)
**When green comes on, and the suit voltage then** (analysis/green3.py): normal 3.6 s, 135 V; average shadow plasma 28 nA 3.7 s, about 200 V; worst design plasma 155 nA 4.3 s, about 460 V; suit 400 pF with 28 nA 6.4 s, 290 V; path at 5.5 G 6.1 s, about 520 V; 5.5 G with 155 nA 7.7 s, about 1,030 V; dead lamp 3.6 s, 290 V; lamp box cut off with 28 nA 3.7 s, 660 V.
**What done means**: the suit is under about 500 V with no part failed and the path at its design value: 25 microjoules, about 1/48,000 of the start. With a failed part or a drifted path, up to about 1,000 V. The next contact is the resistive rail, through which 500 V drives 0.001 mA, and which then brings the suit to 17 V (28 nA) or 93 V (155 nA) if the glove conducts.
Contact check on the way out: push the wand in once while the suit is uncharged; the same 40 V step confirms the whole path. Indoor check: 1000 V insulation tester, wand tip to clip jaw, 1.8 G expected.

**Wand set (4: two identical per crew member, both clipped to the same hip eyelet indoors)**
| Part | Size | Bench | Flight |
|---|---|---|---|
| rod-tube | 15.875 OD x 12.7 ID; 700 exposed ahead of the grip (including the tip) + 60 inside the grip | FR4 tube or CTS CPVC | G-10CR |
| rod resistors | 1.2 G, twelve 100 megohm in series, 52.8 long bodies, 634 total | 12 x Ohmite SM108031006FE (15.8 kV) | same part, crimped joints |
| resistive-tip | HOLLOW cap 40 long, 1 wall, 1.5 face, rounded, 15.875 dia, 1e5 to 1e7 ohm end to end, no metal. Hollow because plastic beside the spark stores charge that feeds the first jolt: averaged over the 15.9 circle its dielectric constant should be 2 or less | thin print with a brushed carbon coat, checked with an ohmmeter | thin PEEK cap with a carbon-loaded skin, coating to select |
| guard-disc | 100 dia x 8, front of the grip | print | PEEK |
| grip | 38.1 OD x 200 long, insulating | FR4 or CPVC | G-10CR |
| latch ridge | ring on the rod, 19.0 across (1.56 high), 217.5 to 223.5 behind the tip face, positioned so the fingers snap in behind it when the tip has pressed the pad 3 mm; it passes the petals and the 24 throat on the way in | print | PEEK |
| lead | 1.1 m (rear of the grip to the suit clip, clip sleeve included), CARBON CORE 10 to 20 kilohm per meter (not copper: the resistance damps the first jolt), insulated for 110 kV, 17.5 OD | 8 mm carbon-core spark plug wire, 3,500 ohm per foot = 11.5 kilohm per meter | thick silicone over a carbon-loaded core, maker to select; similar silicone leads are rated to 208 K; cold bend unproven |
| clip-sleeve | 19.05 OD x 15.875 ID x 350, six 100 megohm parts = 0.6 G | 6 x SM108031006FE | same, crimped, filled cryogenic epoxy |
| suit clip | metal jaw on a bare hip eyelet joined to the suit's inner conductor | alligator clip | to design |
| carry clips and flap | open snap clips on the side of the backpack, grip at the hip, one flap over the wand | mock-up | to design; carry position is a mock-up gate |
Overall 900 long, no joint, slide or lock. Drawn to scale it stands about 120 above the top of the backpack. Fallback if the mock-up fails: a grip that slides forward over the rod, about 790 stowed, level with the backpack; it needs one latch.

**Rail and rung covers**: resistive in bulk, 0.55 to 0.65 G to the lander, handhold at least 150 long beside each cup, covers up to the hatch. 2.0 kg allowance. Never a backup for a charged suit. The handhold stands 230 ahead of the standing mark and 250 inboard of the cup axis, 1260 to 1830 high, so the free hand can hold it both at the mark and 0.3 m back (shoulder to rail about 0.4 and 0.7 m, geometry only, a mock-up gate). The rail and ladder are not in the field models.

Dropped since revision 2: folding and roll-out wands, sliding grip, guard oval, screw ring, 108 kilohm post, soft tip, tin solder, indoor spare.

## 3. Electrical (110 kV, 200 pF unless stated)
| Item | Value | Tag |
|---|---|---|
| Path | clip 0.6 + rod 1.2 + post 0.6 = 2.4 G | design |
| Steady current at contact | 0.046 mA at 110 kV; 0.042 at 100 kV; 0.063 at 150 kV. Limit 1.0, target 0.2 | calc |
| Peak power, energy | 5.0 W; 1.21 J | calc |
| Time constant | 0.48 s | calc |
| Time to 100 V, no plasma current | 4.0 s (lamp lights 90, goes out 60 V); 3.8 to 5.3 s for lamps that light at 65 to 150 V; 4.0 at 100 kV, 4.3 at 150 kV; 8.8 s if the path drifts to 5.5 G; 8.7 s if the lamp never lights; 8.5 s if the 10 megohm or the lamp wire opens; 12.6 s dead lamp plus drift; 18.6 s with those two and one bleed open | circuit model (analysis/drain_split.py) |
| Suit capacitance 100 / 400 pF | 2.0 / 8.0 s | circuit model |
| Lamp | about 150 flashes; steady glow about 2 s, then blinks; last blink at 2.4 s with about 820 V left. It proves charge flowed, not that the suit is safe | circuit model |
| Contact lost at 1 / 2 / 3 s | 13.9 kV / 1.8 kV / 290 V kept | circuit model |
| Voltage split at the first instant after settling | clip 27.5, rod 55, post 27.5 kV: 4.6 kV per rod or clip part (rating 15.8), 9.2 kV per post part (rating 20) | calc |
| Single faults, steady | rod bridged 0.092 mA; clip or post bridged 0.061 mA. At 110 kV no single fault exceeds 0.1 mA (a bridged rod at 150 kV gives 0.125) | calc |
| Opens in the lamp circuit | 10 megohm, lamp wire, either bleed, lamp: all still drain, 4 to 9 s. The 1000 V tube holds the board at 1 kV; normal peak there is 0.49 kV | circuit model |
| Double fault, rod and post both bridged | 0.18 mA; each clip part sees 18.3 kV against 15.8 | calc |
| Plasma current while seated | the 4.0 s excludes it. With average shadow plasma (28 nA) the suit passes 100 V at about 19 s and settles at 95 V. With the worst design plasma (155 nA) it settles at about 450 V and never reaches 100 | circuit model |
| Rail 0.6 G | 17 V at 28 nA, 93 V at 155 nA; 0.18 mA if grabbed at 110 kV | calc |
| Rail condition | glove palm to suit conductor 1e5 to 4e7 ohm (stated requirement on the suit). With a 1 gigaohm glove about 250 V. With an insulating glove the rail does nothing | calc |
| Contact bounce | wand opening for 1 to 300 ms at any time: suit current never above the peak of an unbroken contact (about 0.046 mA) | circuit model |
| Bounce, new sparks | each re-closing can make a new spark. The gap can hold no more than the suit still holds, so by linear scaling its jolt is at most that share of the first (same spark speed assumed); no bounce run in the field models | hand bound |

**First jolt** (110 kV; hand and arm included; two separately written field models, A = analysis/jolt_solver1.py, B = analysis/solver2/jolt_solver2.py; B usually gives the higher figure). mA, through the lead / over the outside of the suit.
| Spark, 10 to 90 percent rise | A, 1 ns average | B at 0.25 mm cells, 1 ns average | same, 0.3 ns average | same, cup without foam, 1 ns |
|---|---|---|---|---|
| 0.6 ns | 0.0001/0.037 | 0.0001/0.031 | 0.0003/0.14 | not run |
| 0.3 ns | 0.007/0.14 | 0.007/0.31 | 0.040/1.2 | 0.039/4.5 |
| 0.17 ns | 0.054/0.37 | 0.054/1.03 | 0.18/4.3 | 0.21/14 |
| 0.085 ns | not run | 0.27/3.4 | 0.68/14 | not run |
| Instant step (1.7 A) | 0.010/0.045 | 0.010/0.070 | 0.018/0.29 | 0.026/0.99 |
Grid in B, over the suit, cells 0.5 / 0.35 / 0.25 / 0.18 / 0.125 mm: 0.3 ns 0.21, 0.21, 0.31, 0.20, 0.13; 0.17 ns 0.50, 0.87, 1.03, 0.88, 0.54. So the figure is good to about a factor of two. The finest grid agrees with A within 1.5 times. The table and the what-moves-it list use 0.25 mm cells, which gave the highest values. At middle capacitance the spread over both models and all grids is 0.13 to 0.31 (0.3 ns) and 0.37 to 1.03 (0.17 ns).
What moves it (B, over the suit, 0.3 ns / 0.17 ns): spark channel radius 0.15 mm 0.18/0.44, 0.5 mm 0.31/1.03, 2 mm 0.97/4.3; capacitance along the resistors low 0.11/0.55, high (the catalog 0.7 pF) 0.43/1.09; both worst together 1.6/4.7; plain copper lead 0.41 (all of it through the lead); lead core 1 instead of 16 kilohm per meter 0.26; solid instead of hollow tip and pad (permittivity 3) 0.74. Without hand and arm 0.22/0.73. 3 ns average 0.10/0.36, 10 ns average 0.023/0.092.
How to say it. DECLARED PEAK: 0.43 mA over the outside of the suit, 1 ns average, with 0.005 mA through the lead at the clip: 0.3 ns spark (assumed), resistors at their catalog capacitance (both programs give 0.43). Other grids and capacitances give 0.1 to 0.4. If the spark builds in 0.17 ns the same case gives 1.1 mA, just over the limit (0.4 to 1.1 over programs, grids and capacitance). With a 2 mm wide spark as well it is 1.6 and 4.7 mA, over the limit. Through the lead: 0.06 mA or less for these two sparks, 0.12 with the wide spark, and no run of any kind, faults included, passes 0.5 mA. Scaled to 100 / 150 kV: 0.3 ns 0.39 / 0.59, 0.17 ns 1.0 / 1.5. The peak comes about 23 ns after the spark starts, so call it the first jolt, not the first nanosecond. Do not use the earlier 0.13 to 0.31 and 0.4 to 1.0: they left out the catalog capacitance. The foam lowers it about 14 times. The fastest near-voltage spark found in the literature (81 kV surface flashover on plastic) formed its channel within 0.2 ns, so the limit is not shown to hold; spark speed and width are the first thing a vacuum test must measure.
Why a 1 ns average: light needs about 6 ns to cross a 1.9 m suit, so shorter averages describe local field motion, not current through the wearer. The 0.3 ns figures are printed beside it so nobody has to accept that choice.
Limits of the models: axisymmetric, straight lead, no dust, no flare, guide, cone or petals, foam properties constant with frequency, lead core resistance taken as its DC value.

Early spark to the side of the cup instead of the pad (model A, tip 200 or 300 mm deep, spark straight to metal, post bypassed), over the suit: 0.3 ns 1.9 and 1.2; 0.17 ns 4.9 and 2.8; instant step 0.27 and 0.14. Over the limit for fast sparks. Steady current still held by rod and clip (0.061 mA).
Whole-wand flashover (fault, model A): steady 0.092 mA, but the first nanosecond is 1,400 to 3,500 mA over the suit surface for sparks of 1.6 to 0.34 ns; the foam does not help. This is the worst fault.

**Voltage along the rod and post at contact** (field solver, nose_step.py): worst 27 mm of rod 30 kV, one 53 mm part 41 kV, for nanoseconds to microseconds; post peak 66 kV, one 53 mm length 53 kV. Clean surface margin 3.9 on the rod and 3.0 on the post (scaled from 125 kV over 30 mm of PEEK in vacuum as the square root of length). The parts' own ratings are exceeded for that instant: only suggestive evidence: in a published test of 100 Slim-Mox parts rated 10 kV the weakest held 3.2 times its rating and the mean 6.8 times (3 s pulses in liquid argon); ours would see 2.6 (rod) and 2.7 (post) times their rating. Must be tested. Mitigation if it fails: a high-dielectric sleeve on the first 200 mm (margin 4.2 with the earlier short tip).

**Electric field, wand going in** (static field model): suit 0.28 to 0.30 MV/m; glove 0.72 to 0.89; outside of the flare 0.36 to 0.41; metal rim 2.8 to 2.9; lining 1.8 to 2.4; rod in the cup 6.5 to 8.4; tip 16 to 19 (that is where the spark is wanted). So the field at the suit and glove stays under 1 MV/m, the screening figure a webinar expert gave (a screening line, not a breakdown value; the surface margins are the real test); inside the cup it does not and is not meant to.

**Surfaces**: mouth 147 mm at 110 kV averages 0.75 MV/m: margin 2.5 clean, 1.3 to 0.8 with an assumed dust derating of 0.5 to 0.33. Post 188 mm at 65 kV peak: 0.35 MV/m. No measured flashover data for silicate dust on an insulator in vacuum was found.

**Current accounting**: three paths stated separately: through the lead, over the outside of the suit, through the glove (grip wall sees at most 27.5 kV steady). The scored peak is the normal sequence including the first jolt; faults are reported separately.

**Assumptions to state**: one conductive suit layer joined to the hip eyelet; charge held on insulating outer fabric is not drained by any bond wire; lander about +100 V, capacitance 0.46 to 1.2 nF if isolated (which would shift by tens of kilovolts) but a sunlit lander with a few square meters of bare metal sheds the 22 microcoulombs as fast as it arrives; cups at the ladder foot at least 2 m from the hatch, used with the hatch closed; suit ends at the hip eyelet, the device begins at the clip jaw.

## 4. Crew sequence and times (estimates, nobody has tried it)
Indoors: clip both jaws to the hip eyelet, meter each wand from eyelet to tip, lay the wands in the clips, close the flaps. Heaters on at least 12 h before first use.
1. Stand 0.3 m back from the mark, where the box light is amber. Open the flap, take the grip, peel the wand out sideways. (The tip travels 483 mm from flare mouth to pad. With 0.3 m of step the hand moves only about 0.17 m along the body, from beside the chest to just ahead of it.)
2. Aim at the white flare, step up to the mark as the wand goes in, push until it clicks. Free hand down. The black band disappears.
3. Hold until the green light and tone (about 4 s). Lights dark at both cups mean no lander power: push anyway and count 15 from the last blink. Do not count if no lamp has blinked at all.
4. Put the free hand on the rail.
5. Step back 0.3 m and pull straight out, free hand still on the rail.
6. Lay the wand and lead back in their clips, close the flap.
7. Climb, one hand on the rail.
Each crew member uses the cup on their own side, one at a time, and they do not touch until both have drained. Wand in the outer hand, rail in the inner hand; at the other cup the wand changes hands. ONE RULE: push once more, then a second try, meaning the SECOND WAND AT THE OTHER CUP (about 45 s in all). It bypasses any fault in the wand, lead, cup, lamp or light at once. Light dark or green before the push: other cup; both like that, push anyway and count 15 from the last blink. Light goes dark after the push, or green while the lamp is lit: ignore it, count 15 from the last blink. No click or band showing: the rule. No lamp has blinked yet and no green: no connection, do not count, the rule. Blinked but still amber after 15 s: second try and count 15 there; no new blink means drained (a drained suit gives no new blink), climb, report; a new blink that stays amber is a failed try. Checked by analysis/procedure_check.py: 21 single faults, none climbs charged; 196 pairs, 6 do (a part breaks mid-drain plus an open second path or no lander power); 14 pairs hold a drained suit back, the safe side. Green but no lamp on return: count 15 from the click, then go, report the lamp (green can then mean up to about 1,000 V). With no lander power a suit under about 2.6 kV cannot light the lamp, so it looks undrained. Both tries fail: treat the suit as charged. Charged and out of options: keep off all metal, call the lander team. There is no approved fallback after that: an open point to settle with the lander team. The rail is NEVER used on a charged suit. (Dropped 2026-12-27: a last resort of a deliberate rail grab, 0.18 mA steady with an uncontained first spark at the glove that has not been calculated. It contradicted every other page.)
| Step | Low | Likely | High |
|---|---|---|---|
| Open flap, grip, release | 2 | 4 | 10 |
| Bring level | 1 | 3 | 6 |
| Aim, step, enter | 2 | 4 | 12 |
| Push to click | 1 | 2 | 4 |
| Hold and verify | 4 | 5 | 11 |
| Free hand to rail | 1 | 1 | 3 |
| Withdraw | 1 | 2 | 4 |
| Restow in open clips | 2 | 4 | 20 |
| Margin | 1 | 2 | 5 |
| Total | 15 | 27 | 75 |
Backups: second cup or a second push, same path, discharge 4 s. Second wand, 4 s discharge, about 18 s from drawing it. From the start of a failed first try to drained on the second wand at the other cup about 45 s (40 s plus an assumed 5 s to step across). Shared single points: the eyelet and the suit's own conductor.
Uses: 8 drains for two crew in 4 EVAs, 16 insertions with a check push, 32 with margin. No consumables. Mouth 176 clear; that allows about 5 degrees of aim either way.

## 5. Physical
Mass: read cad/out/mass.txt, rolled up from the solid models plus stated allowances (14.88 kg, 17.86 with 20 percent growth, limit 20, margin 2.14). Strength from the CAD report: tip sag 0.3 mm on the Moon and 2.0 on Earth; 10 N sideways bends the tip 33 mm at one eighth of breaking stress; buckling 172 N with the tip free, 1,400 N with it held; first bending frequency about 14 Hz (assumed G-10 properties).
Power 0 W for the discharge; 0.5 W idle, 3 W active for the light, tone and contact check. Those two figures are for the whole system. Lander heaters: 33 W average for both cups and boxes at 233 K with 55 K surroundings (37 W if the petals are torn away). Everything together 33.5 W idle, 36 W active, capped at 40 W by one controller (96 W of strips installed). The organizers ruled that lander heaters are separate from the 40 W (Challenge Q&A), so this meets the limit on either reading. Warm-up from 55 K under the cap takes about 11 h: heaters on at least 12 h before first use. (analysis/evidence/heater_cap.py)

## 6. Environment
- Range 55 to 238 K. Slim-Mox family: +6.9 percent at 87 K (measured, published); other thick-film +38 to +54 percent at 12 K. The path may drift by 130 percent (to 5.5 G) and still drain in 8.8 s.
- Worn parts, cold: G-10CR and PEEK pass on data to 20 K or below; the lead (thick silicone) is unproven below 208 K; the tip's resistive skin has no cold data; joints crimped because tin-rich solder turns brittle.
- Lander parts are heated to 233 K, inside the ratings of the foam (-70 C), the pad and the lamp guidance (-51 C).
- Gravity: nothing relies on weight. Dust: petals, down-tilt, flap, contact check before the drain; exposure about 2 minutes of an assumed 6 hour EVA. No dust adhesion percentage is claimed; the plan is a measured comparison against bare 6061 with LHS-1D simulant.
- Foam: polyurethane with carbon, no vacuum data found; sheds carbon unless coated. It sits behind the guide. Outgassing test (ASTM E595) and a coated or polyimide version are in the plan.

## 7. Rules the documents must obey
Claims never made: no arc on the suit; arc-free; meets 1.0 mA in all cases; the whole job always under 30 s; the lamp, band or click proves the suit is safe; stays bonded to the hatch without the glove condition; dust-tolerant or any dust percentage; qualified or rated at 55 K; under 1 MV/m everywhere; anything measured by us.
Say plainly once per document that nothing has been built or tested yet and all figures are calculated.
Style: plain English, short sentences, no em dashes or en dashes, no emoji, no semicolon chains, no marketing words, no revision history or internal words (revision, panel, advisor, agent, spec, freeze, tau). The use of AI is disclosed on the entry form (`submission/form-text.md`) and in the README, not repeated in each PDF. No personal details beyond a placeholder for the team name. "Astronaut" or "crew member", they/them.
TRL now: 2. Plan: TRL 3 with the 5 kV bench set (January), TRL 4 with cold and dusty parts and a 100 kV vacuum shot at an outside laboratory (Phase 2), TRL 5 to 6 with a full-size unit in thermal vacuum with dust, with suited operators.

## 8. Evidence that may be cited (all opened by us unless marked abstract)
- Contest rules and rulings: "Challenge Q&A" and Webinars 1 and 2.
- LLNL, DC characterization of high gradient multilayer insulators, 2005: https://www.osti.gov/servlets/purl/877897 (PEEK 30 mm, 125 kV)
- NASA CR-175375, 1984: https://ntrs.nasa.gov/api/citations/19840009410/downloads/19840009410.pdf (81 kV flashover channel formed within 0.2 ns; scratch halves the voltage)
- Breakdown voltage of metal-oxide resistors in liquid argon: https://arxiv.org/pdf/1408.4013 (Slim-Mox +6.9 percent at 87 K; first breakdown 32 kV and mean 67.5 kV for a 10 kV part)
- Thick-film chips at 12 K: https://arxiv.org/pdf/2506.12268
- PEEK and PTFE at 77 and 20 K: https://arxiv.org/pdf/2406.01165
- Solder at low temperature, NASA/JPL: https://ntrs.nasa.gov/api/citations/20000056903/downloads/20000056903.pdf
- Wires bent at about 75 K, NASA: https://ntrs.nasa.gov/api/citations/20100008936/downloads/20100008936.pdf
- Chou, A. Wang, Yu, J. Wang, Laboratory experiments on dusty spacesuit charging and arcing in plasma, IEEE Trans. Plasma Sci. 47(8), 3898, 2019: https://doi.org/10.1109/tps.2019.2922243 (abstract)
- Gleizer, Krasik, Dai, Leopold, Vacuum surface flashover, IEEE TDEI 21(5), 2394, 2014: https://doi.org/10.1109/tdei.2014.004628 (abstract)
- NASA-HDBK-4002B: https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/2022-06-07-NASA-HDBK-4002B-Approved.pdf
- NASA-STD-4003A bonding: https://standards.nasa.gov/system/files/tmp/NASA-STD-4003A_w-Change%201%20-%20Revalidated%2003-13-2026.pdf
- EVA-EXP-0070 Rev D (one-hand use, forces, cues): https://ntrs.nasa.gov/api/citations/20230004284/downloads/EVA-EXP-0070_Rev%20D_Chg%201_Final_20230004284.pdf
- Apollo timing: https://ntrs.nasa.gov/api/citations/19730008096/downloads/19730008096.pdf
- Eccosorb LS datasheet, https://www.rf-microwave.com/resources/products_attachments/5a4387325f6e1.pdf : LS-18, dielectric constant 1.6 at 3 GHz and 1.4 at 10 GHz, loss part 1.15 and 0.5 (read off the maker's plot, about 0.19 and 0.28 S/m; the model uses 1.55 and 0.2 S/m), attenuation 3.2 and 4.7 dB/cm, electrically conductive, 24 x 24 in sheets, 3.2 to 19.1 mm thick, service -70 to 93 C
- Ohmite Slim-Mox datasheet (0.7 pF per part, -55 to 110 C)
