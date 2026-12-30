# Home tests: procedure

Four tests that need no high voltage. They measure how people handle the wand, how dust sticks to its parts, what cold does to them, and how well the foam lining stops radio waves. Start with test 1: it costs the least and needs the fewest parts.

| File | What it is |
|---|---|
| [`home-tests-procedure.pdf`](home-tests-procedure.pdf) | This page to print, with blank data sheets at the end |
| [`data-log.xlsx`](data-log.xlsx) | Type readings in. It works out times, percentages, resistance and pass or fail |
| [`radio_model.py`](radio_model.py) | Works out the expected radio readings |
| [`predictions.txt`](predictions.txt) | Expected radio readings, worked out before any test |

**Contents:** [1 Tests](#1-the-tests) · [2 Safety](#2-safety) · [3 Parts](#3-parts-to-source) · [4 Print](#4-parts-to-print) · [5 Instruments](#5-instruments-and-the-sensitivity-each-needs) · [6 Handling](#6-test-1-handling) · [7 Dust](#7-test-2-dust) · [8 Cold](#8-test-3-cold) · [9 Radio](#9-test-4-radio) · [10 Send back](#10-what-to-send-back)

## 1. The tests

| Test | Measures | Runs |
|---|---|---|
| 1 Handling | Seconds for each step, how often the wand seats first time, flap against slit cover, push and pull force | 60 timed, 15 failed first tries, 20 pulls |
| 2 Dust | Share of dust that stays on each material compared with bare aluminum, and how much the petals and the flap keep off | 25 squares, 10 wipes, 5 flap pairs, 10 mouth runs |
| 3 Cold | Resistance, lamp voltage and bending at dry ice temperature, 195 K | 5 resistors for 10 cycles, 5 lamps, 3 samples |
| 4 Radio | Loss from the bottom of the cup to the glove end of the wand, 2 to 5 GHz, against length, strength and place of the foam | 6 set-ups with foam that is in stock, 7 more with the design foam, 3 times each |

What they do not show: anything in vacuum, a real spark, or temperatures below 195 K.

## 2. Safety

- **The highest voltage is about 120 volts,** from the row of 9 volt batteries in test 3. It can give a dangerous shock. Someone who has worked with voltages above 50 volts builds it or stands by. Solder the 100 kilohm resistor to the end of the row first, tape over it and every snap, and connect only beyond the resistor. That keeps the current under 1.3 milliamps. Pull a snap in the middle whenever it is not in use.
- **Dust.** Moon dust simulant is fine rock powder and can scar lungs. Do all dust work inside the closed tote, through the arm holes. Wear the P100 respirator and sealed goggles whenever the tote is open. Wipe up wet. Never sweep, blow or use a household vacuum cleaner. Nobody else in the room.
- **Dry ice.** Work outdoors or in a garage with the door open. Loose insulating gloves and safety glasses. Never put it in a sealed container: it bursts. Never carry it in a closed car. Keep children and pets away.
- **Cut duct edges are sharp.** Leather gloves, and foil tape over every cut edge.
- **Test 1.** Clear floor, nothing to trip on. Stop if anyone is dizzy or too hot in the gloves.

## 3. Parts to source

Part numbers are examples that meet the need. Check stock and price before you order.

### Test 1

| Part | Qty | Note |
|---|---|---|
| Round duct, 5 inch, galvanized, 24 in long, with end cap | 1 | The mock cup |
| CPVC pipe, 1/2 inch copper tube size (5/8 in outside), 10 ft | 2 | Two wands, the samples of test 2, the wand of test 4 |
| PVC pipe, 1 inch | 2 ft | Two grips, 200 mm each, wrapped with tape to 38 mm |
| Clear vinyl tube, 3/4 inch outside | 8 ft | The two leads |
| PTFE film, 0.020 in thick, 12 in wide | 3 ft | Two petal discs, and squares for test 2 |
| Backpack, 4 broom clips, 1 cloth flap with hook-and-loop, 1 slit cover | 1 set | Carry position. The slit cover is two strips of stretch cloth that overlap 20 mm, so the wand pulls out and pushes back in without opening anything |
| Thickest insulated work gloves you can find | 1 pair | Large, so they fit everyone |
| Broom handle, tripod or post, floor tape, black tape, headlamp | 1 each | Rail, cup stand, mark, seat band, dim runs |

### Test 2

| Part | Qty | Note |
|---|---|---|
| LHS-1D lunar highlands dust simulant | 1 kg | Particles under 30 micrometers |
| Aluminum 6061 sheet, 0.032 in | Five 100 x 100 mm squares | The reference. Bare, not anodized |
| PEEK sheet, 1 mm or thinner | Five squares | Mouth, guide, latch |
| PTFE film, 0.020 in | Five squares | Petals, bench |
| Polyimide film, 0.005 in | Five squares | Petals, flight |
| Glass-epoxy sheet (FR4 or G-10), 0.031 in | Five squares | Wand rod |
| Clear plastic tote with lid, about 100 liters | 1 | Two arm holes with sleeves taped on |
| P100 half mask, sealed goggles, nitrile gloves | 1 set | |
| Fine kitchen sieve, plastic tongs, foil, small rubber bulb, silica gel | 1 each | |

### Test 3

| Part | Qty | Note |
|---|---|---|
| Resistor, 100 megohm, 1 percent, Ohmite SM108031006FE | 5 | The flight part of the wand rod and clip sleeve |
| Neon lamp, NE-2 type, VCC A1A | 10 | |
| 9 volt batteries and snaps | 14 | One for the resistors, 13 in a row for the lamps |
| Resistor 100 kilohm, potentiometer 1 megohm | 1 each | Lamps. The resistor limits the current of the row |
| Spark plug wire, 8 mm, silicone jacket, carbon core | 3 ft | Stands in for the lead |
| Dry ice, foam cooler with a loose lid, zip bags, silica gel | 10 lb | Buy the ice the same day |

### Test 4

| Part | Qty | Note |
|---|---|---|
| Round duct with end cap: 5 inch, 4 inch, 3 inch, 24 in long | 1, 2, 1 | Not the cup of test 1. One 4 inch piece is the arm |
| **Stage A.** Absorber foam, carbon-loaded, Eccosorb LS-24, 1/8 inch thick, 24 x 24 in | 1 | A strong foam, sold from stock. Too strong for the cup itself: it is here to test the calculation |
| **Stage A.** Plain upholstery foam, 16 mm (5/8 in) thick in all | 24 x 24 in | White or yellow. Not black or pink antistatic foam, which conducts |
| **Stage B.** Absorber foam, Eccosorb LS-18, 3/4 inch thick, 24 x 24 in | 1 | The design foam, enough for every set-up but number 10. On December 30, 2026 no seller we checked had any LS-18 in stock. Quotes ran from three to eight weeks |
| **Stage B.** The same foam, 1/4 inch thick, 24 x 24 in | 1 | The extra layer for set-up 10 only. Sellers asked for five to seven sheets at a time: leave out set-up 10 if that is too much |
| **Stage B.** PVC pipe, 3 inch schedule 40, solid wall (3.5 inch outside) | 1 ft | Cut 280 mm long: the sleeve that holds the squeezed foam |
| SMA jack, flange mount, female, solder pin | 5 | One in each end cap, one spare |
| Copper wire, 1.3 mm (16 AWG), bare | 1 ft | Probes, 25 mm each |
| SMA cable, good to 6 GHz | 1 m and 3 m | One each |
| Amplifier, 20 dB, 1 to 6 GHz, SMA, 5 V supply | 1 | Stage B, at the analyzer's receiving port. Stage A works without it from 2 to 3 GHz |
| Attenuator, 20 dB, SMA, to 6 GHz | 1 | With the amplifier: for calibration |
| Clip-on ferrites for thin cable | 10 | Five along each cable |
| Aluminum foil tape, pink or blue foam board | 1 each | Seams, and blocks to hold the parts up |

## 4. Parts to print

PLA, which is about as stiff as the flight plastic. Three walls, 20 percent fill. Test 1 only.

| File | Print | Size, mm |
|---|---|---|
| [`collar.stl`](../../cad/out/collar.stl) | 1 | 195 x 195 x 120 |
| [`centering-guide.stl`](../../cad/out/centering-guide.stl) | 1 | 118 x 118 x 164 |
| [`petal-keeper.stl`](../../cad/out/petal-keeper.stl) | 1 | 187 x 187 x 4 |
| [`aiming-cone.stl`](../../cad/out/aiming-cone.stl) | 1 | 50 x 50 x 38 |
| [`latch-ridge.stl`](../../cad/out/latch-ridge.stl) | 2 | 19 x 19 x 6 |
| [`guard-disc.stl`](../../cad/out/guard-disc.stl) | 2 | 100 x 100 x 62 |

## 5. Instruments, and the sensitivity each needs

| Instrument | Reads | Expected | Needs |
|---|---|---|---|
| Phone camera on a stand | Step times | 1 to 20 s | 30 frames a second |
| Luggage scale | Push and pull | 17 to 44 N (4 to 10 lb) | 0.5 N (0.1 lb) |
| Milligram scale, 50 g | Dust | 500 to 1,000 mg put on, 20 to 500 mg left | **1 mg.** The finest reading of test 2 |
| Multimeter, 10 megohm input | Resistor, 9 volts through it | 0.82 V | 0.001 V steps |
| Same | Lamp voltage | 50 to 105 V | 0.1 V steps |
| Thermometer with a wire probe | Dry ice pack | 195 K (-78 C) | Reads to -80 C or lower, 2 degrees. Many probes stop at -75 C: check the rating |
| Network analyzer, two ports, stage A | Loss | 29 to 62 dB, 2 to 3 GHz | **70 dB of range to 3 GHz** |
| Same, with a 20 dB amplifier, stage B | Loss | 29 to 80 dB, 2 to 5 GHz | 90 dB of range to 3 GHz, 70 dB to 6 GHz, amplifier included |
| Humidity meter | Room, tests 2 and 3 | Under 50 percent | 5 percent |

## 6. Test 1: handling

### Build

1. **Pad.** Cut 26 mm of CPVC pipe. Glue a soft foam ear plug in one end so that 10 mm stands out. Glue the pipe into the narrow end of the aiming cone, and the cone in the exact middle of the end cap, wide end out. The ear plug ends 2 mm short of the cone's wide end.
2. **Cup.** Cut the 5 inch duct so that the ear plug is 370 mm inside the rim, about 406 mm from cap to rim. Push the collar onto the plain end. If it is tight, sand the collar. Push the centering guide in. Lay the two petal discs in the collar seat, turned 15 degrees from each other, and press the keeper on. Each disc is 187 mm across with an 8 mm hole and 12 slits from the hole to 84 mm out. Sheet 4 of [`04-drawings.pdf`](../../submission/04-drawings.pdf) shows the order.
3. **Wand, two of them.** Cut 710 mm of CPVC pipe. Slide the guard disc and the grip on until 650 mm of pipe stands out ahead of the disc. Glue them. Glue the latch ridge on with its rear edge 214 mm from the tip and its steep side toward the grip. Put black tape from 397 to 427 mm from the tip. Fix 1.1 m of vinyl tube to the back of the grip.
4. **Stand.** Hold the cup with the middle of its mouth 1.1 m above the floor and tipped 15 degrees down. Put the broom handle upright beside it as the rail. Tape a mark on the floor where a person stands with the wand seated, and a start line 0.3 m behind it.
5. **Carry.** Fix the wands to the side of the backpack in open clips, grips at the hip. The flap closes over one, the slit cover over the other. Fasten the ends of the leads at the hip.
6. **Check.** Push a wand in slowly. The black band disappears, it clicks about 2 mm later, and the tip presses the ear plug about 4 mm. If not, move the ridge or trim the plug.

### Run

One person wears the pack and gloves. One helper films from the side and holds up an amber card. The helper turns it to green 4 seconds after the click.

Crew steps: open the flap (skip this with the slit cover), take the grip, pull the wand out sideways, level it. Step to the mark as the wand goes in, push until it clicks, other hand down. Count six. See green. Put the other hand on the rail. Pull the wand straight out. Put it back in its clips and close the flap.

1. Three adults who meet the contest rules in [`CONTRIBUTING.md`](../../CONTRIBUTING.md). Each does 3 practice runs, not counted.
2. Each does 10 runs in normal light, then 10 in the dark with the headlamp only. Odd runs use the wand under the flap, even runs the one under the slit cover.
3. Failed first try: the card stays amber. At a count of ten the person pulls out, stows, takes the second wand and does it all again. Each person does 5.
4. Force: hook the scale to the grip. Pull the seated wand straight out 10 times. Then push it in 10 times with the scale between hand and grip. Write the highest reading.
5. From the video, write the second at which each of these happens: hand on flap or grip, wand level, tip at mouth, click, hand on rail, wand out, wand covered again. Write every miss, every touch of bare metal before the click, and every time the person thought it had clicked and it had not.

### Expected

| Step | Low | Likely | High |
|---|---|---|---|
| Hand on flap or grip to wand level | 3 | 7 | 16 |
| Level to tip at mouth | 2 | 4 | 12 |
| Mouth to click | 1 | 2 | 4 |
| Click to hand on rail | 7 | 8 | 14 |
| Rail to wand out | 1 | 2 | 4 |
| Wand out to covered again | 2 | 4 | 20 |
| Slips and pauses | 1 | 2 | 5 |
| Whole job | 17 | 29 | 75 |

The average should be 35 to 40 seconds with the flap, and 3 to 4 seconds less with the slit cover.

**Pass:** it seats on the first try in at least 57 of 60 runs. Nobody touches bare metal before the click. The pull is 17 to 44 N. The whole job has no pass line: write what it is.

## 7. Test 2: dust

### Get ready

1. Dry the simulant for a day in a closed box with silica gel. Write down the humidity.
2. Wash every sample with soap and water, rinse, wipe with alcohol, let it dry. From then on use tongs.
3. Scale: let it warm up for 10 minutes. Weigh the same clean aluminum square before every fifth reading. If it has moved by more than 2 mg, zero the scale and repeat the last five.
4. Plastic holds static, which pulls on the scale. Lay each sample on grounded foil for a minute, then weigh. Repeat until two readings agree within 2 mg.

### A. Squares: what sticks

1. Weigh the clean square.
2. Lay it flat in the tote. Sieve simulant over it from 200 mm up until the face is evenly covered, 500 to 1,000 mg. Weigh.
3. In the tote, stand the square on edge in a slotted wood block. Lift the block 25 mm and let it drop, three times. Weigh.
4. Five squares of each of the five materials. Take the materials in turn, not all of one kind together.

Share kept = (after the drops - clean) / (loaded - clean). **Reduction against bare aluminum = 1 - share kept / share kept by aluminum.**

### B. Petals: what a wipe removes

1. Cut ten 200 mm pieces of CPVC pipe. Weigh one. Roll it in simulant, tap it once, weigh it.
2. Push it once through the petals, straight, with a clean rod behind it. Catch it on foil. Weigh it.

Share removed = (loaded - after) / (loaded - clean).

### C. Flap: what a cover keeps off

1. Weigh two clean 200 mm pipes. Lay them side by side in the tote, one under a cloth flap closed as on the backpack.
2. Sieve about 20 g of simulant over both from 300 mm up. Wait 2 minutes. Open the flap carefully. Weigh both. Five pairs, swapping sides each time.

### D. Mouth: what gets into the cup

1. Set the collar with its petals in the tote, tipped 15 degrees down. Tape a weighed sheet of foil 140 mm behind them.
2. Puff 5 g of simulant at the mouth from 300 mm with the rubber bulb. Weigh the foil. Five times with the petals, five times without.

**Pass:** there is no pass line. Report each figure as a percentage with the lowest and highest of the runs, the simulant, the particle size, "in air", and the humidity. NASA found that PTFE cleaned in vacuum held charged glass far more strongly than aluminum did, so a good result for PTFE in air does not carry over to the Moon ([NASA/TM-2012-217723](https://ntrs.nasa.gov/api/citations/20120014578/downloads/20120014578.pdf), Table 2).

## 8. Test 3: cold

### A. Resistors

1. Put each resistor in its own zip bag with silica gel, its two leads through the seal. Put one bag with two bare leads and no resistor in as a check on leakage.
2. Join a 9 volt battery, the resistor and the multimeter in a loop, the meter on its 6 volt range. Read the battery by itself, then the loop.
   Resistance in megohms = 10 x (battery volts / reading - 1), for a meter with 10 megohms input. Expect 0.82 V with a fresh battery.
3. Read all five at room temperature. The bag with no resistor must read under 0.002 V.
4. Pack the bags in crushed dry ice in the cooler, lid loose, probe beside them. Wait 20 minutes after the probe reads under 200 K. Read all five in the cold.
5. Take them out, let them warm for 40 minutes in their bags, read again. Do 10 cycles. Read cold in cycles 1, 5 and 10.
6. Look at the soldered ends with a magnifier or phone. Photograph any crack.

**Pass:** the cold reading is within 7 percent of the warm one, and the warm reading is within 1 percent of the first after 10 cycles.

### B. Lamps

1. Put 13 batteries in series with the 100 kilohm resistor on one end, all taped. Connect the potentiometer across the row and resistor, and the lamp between its wiper and the other end of the row. Put the multimeter across the lamp.
2. Turn the voltage up slowly until the lamp lights: write the strike voltage. Turn it down until it goes out: write that.
3. Do it at room temperature in light, then after 10 minutes in the dark, then in dry ice after 10 minutes in the dark. Five lamps, three readings each.

**Pass:** every lamp lights under 105 volts, cold and dark. The flight lamp has far more voltage behind it, so this only shows how far the strike voltage moves.

### C. Bending

1. Cool a strip of PTFE film, a strip of polyimide film and the spark plug wire in dry ice for 20 minutes.
2. In the cold box, bend each 32 times round a 50 mm pipe. Measure the resistance of the wire warm, cold and after.

**Pass:** no crack under a magnifier, and the wire's resistance within 10 percent of the first reading.

## 9. Test 4: radio

The spark sends out radio waves, mostly between 2 and 6 GHz. This test sends a weak signal of the same kind from the bottom of the cup and measures how much reaches the glove end of the wand.

It checks how a conducting foam lining takes energy out of these waves. The design rests on that, and both of its pulse programs work it out the same way. `radio_model.py` is a separate program for this rig, with the same physics. It does not test a spark. **Stage A** uses a thin, strong foam that is sold from stock. The model says that one sheet of it does almost nothing when it lies on the metal, and takes away 20 dB more, ten times in current, when plain foam holds it 16 mm off the metal. **Stage B** repeats the test with the design foam when it arrives.

![Radio test](fig/radio.svg)

### Build

1. **Probes.** Drill a 5/32 inch hole in the exact middle of each end cap and bolt a jack over it, so the wire comes out on the inside of a cup cap and on the outside of the arm cap. Solder straight bare wire to the pin and cut it so that 25 mm stands clear of the metal.
2. **Cups.** Cut the 5, 4 and 3 inch ducts so that each is 370 mm from the inside of the cap to the rim. Tape every seam and the edge of every cap with foil tape. A gap in the tape leaks more signal than the foam lets through.
3. **Arm.** The second piece of 4 inch duct, 600 mm long, capped at the end that faces the cup.
4. **Wand.** 648 mm of CPVC pipe. It slides over both probe wires.
5. **Stage A foam.** Cut four strips of the thin absorber 70 mm wide and 399 mm long, and line the 5 inch duct with them, from the cap to 90 mm behind the rim, ends meeting. Then line the inside of that with the 16 mm plain foam. Cut the plain foam 399 mm long too and squeeze it in. That is set-up 11: run it first. For set-up 12 swap them: plain foam on the metal, then the absorber inside it, trimmed to about 300 mm so that its ends just meet. Set-up 1 has the plain foam alone, which should change nothing.
6. **Stage B foam.** Cut four strips 70 mm wide from the 3/4 inch sheet and roll each into the 5 inch duct, cut so that its ends meet: that is one ring, 70 mm long and 19 mm thick. Three layers of 1/4 inch do as well. The free bore is 89 mm, so the 3 inch pipe should just slide through.
7. Lay cup and arm on foam blocks on a wooden table, in one straight line, 280 mm from rim to arm. Keep metal, walls and people 1 m away. Put the analyzer behind the arm. The short cable runs through the arm duct to its jack. The long one runs to the cup along the floor. Clip five ferrites on each cable.

### Run

1. Set the analyzer to 1 to 6.3 GHz, 401 points or more, narrowest filter, 10 sweeps averaged. The cup's cable goes to the sending port. The arm's cable goes through the amplifier to the receiving port. Calibrate at the ends of the cables. With the amplifier in line, for the through step, join them with the 20 dB attenuator, and subtract 20 from every reading afterwards: a reading of -40 dB means -60 dB.
2. **Floor.** Take the cable off the cup jack, cap the jack, leave the cable end screwed to a 50 ohm load. Save the trace. This is the least you can read.
3. Save three traces of each set-up. Between traces take the wand out and put it back.

| Stage | Set-up | Cup | Foam |
|---|---|---|---|
| A | 1 | 5 inch | plain foam only |
| A | 6 | 4 inch | none |
| A | 7 | 3 inch | none |
| A | 11 | 5 inch | thin absorber on the metal, plain foam inside it |
| A | 12 | 5 inch | plain foam on the metal, thin absorber inside it |
| A | 13 | 5 inch, no wand | as 12 |
| B | 2 | 5 inch | 1 ring, against the cap |
| B | 3 | 5 inch | 2 rings |
| B | 4 | 5 inch | 3 rings |
| B | 5 | 5 inch | 4 rings, 90 mm left bare at the rim, as in the design |
| B | 8 | 5 inch, no wand | 4 rings |
| B | 9 | 5 inch | 4 rings, with the PVC sleeve inside them |
| B | 10 | 5 inch | the same, with a fourth layer squeezed in |

For set-up 10, wrap the 1/4 inch layer and then the four rings around the sleeve, wrap a sheet of thin plastic film tightly around them, push the roll into the duct, and pull the film out. The foam is now pressed to three quarters of its thickness.

4. Measure the foam: two strips 50 mm wide, 100 and 50 mm long, foil clamped on each end, resistance of each end to end. Stage A: one layer thick. Stage B: the 3/4 inch foam, then the same with the 1/4 inch layer added and pressed between two boards to 19 mm. Conductivity in siemens per meter = 0.05 / (width x thickness x (R of the long one - R of the short one)), in meters and ohms. This is the value for steady current. At radio frequencies it can be different, so use it to compare sheets and to see what squeezing does. What the foam does to the waves is decided by the set-ups.

### Expected

Loss in dB, average over each band. A bigger number means less gets through. All are calculated, in [`predictions.txt`](predictions.txt).

| Set-up | 2 to 2.5 GHz | 2.5 to 3 GHz | 3 to 4 GHz | 4 to 5 GHz |
|---|---|---|---|---|
| 1. 5 inch, plain foam or none | 33 | 30 | 35 | 39 |
| 2. 5 inch, 1 ring | 41 | 40 | 46 | 49 |
| 3. 5 inch, 2 rings | 49 | 49 | 60 | 58 |
| 4. 5 inch, 3 rings | 58 | 58 | 69 | 68 |
| 5. 5 inch, 4 rings | 66 | 66 | 76 | 73 |
| 6. 4 inch, no foam | 38 | 31 | 32 | 47 |
| 7. 3 inch, no foam | 72 | 46 | 35 | 39 |
| 8. 5 inch, 4 rings, no wand | 71 | 69 | 76 | 80 |
| 9. Set-up 5 with the sleeve | 70 | 69 | 75 | 61 |
| 10. Set-up 9, foam squeezed | 75 | 72 | 79 | 66 |
| **11. Thin sheet on the metal** | **36** | **33** | 41 | 51 |
| **12. Same sheet, 16 mm off the metal** | **60** | **55** | 52 | 57 |
| 13. Set-up 12, no wand | 61 | 57 | 54 | 58 |

For the thin sheet we took 2.3 S/m and a permittivity of 7.9, worked back from the maker's printed table: 11 dB/cm and a relative impedance of 0.25 at 3 GHz ([Laird, RFP-DS-LS 070116](https://www.laird.com/sites/default/files/2021-01/RFP-DS-LS%2018062020.pdf), page 1). With 1.2 S/m and 5, or 3.5 and 10, the difference between set-ups 12 and 11 is still 15 to 25 dB from 2 to 3 GHz.

The design foam's conductivity matters most. Set-up 5 with foam of another strength:

| Foam | 2 to 2.5 GHz | 2.5 to 3 GHz | 3 to 4 GHz | 4 to 5 GHz |
|---|---|---|---|---|
| 0.1 S/m | 52 | 50 | 61 | 59 |
| 0.2 S/m, the design | 66 | 66 | 76 | 73 |
| 0.4 S/m | 78 | 76 | 79 | 77 |

The maker's two sets of figures disagree. Its printed table, worked back the same way, gives about 0.26 S/m for LS-18 and 0.37 for LS-20, and an impossible value for LS-22. Its older curves give about 0.2 for LS-18, and a permittivity near 3 for LS-20, which would rule LS-20 out. That is why the foam has to be measured.

Set-up 5 is also the test of the design foam: it must lose at least 60 dB from 2 to 3 GHz. Less means foam under about 0.15 S/m, too weak for the cup.

A reading within 6 dB of the floor counts as "at least". With 70 dB of range to 3 GHz, every stage A set-up but number 7 can be read from 2 to 3 GHz, and number 7 from 2.5. With 90 dB below 3 GHz and 70 dB above it, every set-up can be read from 2 to 3 GHz, and set-ups 1, 2, 3, 6 and 7 from 3 to 5 GHz.

**Pass**

- **Stage A: set-up 12 loses at least 12 dB more than set-up 11 from 2 to 3 GHz.** If it is less, look for a leak first: tape every seam again, repeat the floor and set-up 13. If the result stands, we have the lining wrong, and every first-pulse figure in the entry is in doubt.
- Every reading that is not "at least" is within 6 dB, a factor of 2 in current, of the expected one. For set-ups 11 to 13, within 10 dB, because the sheet's own properties are less well known.
- Set-up 10 loses at least 2 dB more than set-up 9 in three of the four bands (3 to 5 dB expected). Less than that means squeezing did not raise the conductivity. If it passes, squeezed foam is worth a design change: in the field models it cuts the pulse into the palm to less than half.
- The lined cup lets through less than the bare 4 inch cup from 2 to 3 GHz, and less than the bare 3 inch cup from 2.5 to 4 GHz. If it does not, a narrow cup does the job without foam.

## 10. What to send back

The filled `data-log.xlsx`, the videos of test 1, photographs of every set-up, the traces of test 4 as `.s2p` files with the set-up number and run in the name, and a list of anything done differently.
