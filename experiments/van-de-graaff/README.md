# Van de Graaff wand test: procedure

A Van de Graaff generator charges a foil "dummy suit" to at most 24,000 volts. A bench copy of the wand then drains it through 2.4 gigaohms, a lamp and a charge meter. The tests measure how fast it drains, what the lamp and the light show, and what is left.

| File | What it is |
|---|---|
| [`van-de-graaff-procedure.pdf`](van-de-graaff-procedure.pdf) | This page to print, with blank data sheets at the end |
| [`data-log.xlsx`](data-log.xlsx) | Type readings in. It works out kilovolts, charge, volts left and pass or fail |
| [`print/`](print) | STL files for the printed parts |
| [`light-box/`](light-box) | Code for the light box |
| [`predictions.txt`](predictions.txt) | Expected readings |

**Contents:** [1 Tests](#1-the-tests) · [2 Safety](#2-safety) · [3 Source](#3-parts-to-source) · [4 Print](#4-parts-to-print) · [5 Instruments](#5-instruments-and-the-sensitivity-each-needs) · [6 Build](#6-build) · [7 Wire](#7-wiring-list) · [8 Lay out](#8-layout) · [9 Order of work](#9-order-of-work) · [10 Power-off checks](#10-power-off-checks) · [11 Run cards](#11-run-cards) · [12 Test steps](#12-test-steps) · [13 Conversions](#13-turning-readings-into-answers) · [14 Send back](#14-what-to-send-back)

![The rig](fig/rig.svg)

*Not to scale. The holding string sets the voltage. Lift the link and the dummy is on its own. Then the wand slides in.*

## 1. The tests

| Test | Measures | Powered runs |
|---|---|---|
| 1 | Generator current, and the voltage each holding string gives | 4 |
| 2 | How well the dummy holds its charge | 15 |
| 3 | Current through the wand, and the charge in one lamp flash | 3 |
| 4 | Charge drained in 5 seconds, flashes, volts left | 13 |
| 5 | Volts left after a contact cut short, and whether the lamp shows it | 16 |
| 6 | Charge shared by two dummies that touch | 4 |
| 7 | Charge that stays on cloth | 0, no generator |
| 8 | When the light box turns green, what is left then, and whether a fault can fool it | 12 |

These tests are in air, at 24,000 volts or less, on a flat dummy. They do not measure the first billionths of a second of the spark, or anything in vacuum, dust or cold.

## 2. Safety

**This rig runs at up to 24,000 volts.** It needs a person who works with high voltage: the high-voltage lead. That person reads this page, checks the wiring, and is in the room for every powered run.

### Sign before the first powered run

- [ ] High-voltage lead has read this whole page, agrees with it, and will be in the room. Name and signature: ______________________
- [ ] The generator's owner and the owner of the room agree to this use. Signature: ______________________
- [ ] Generator model ______________ Dome diameter ________
- [ ] Anyone under 18 who will be in the room has a waiver signed by a parent or guardian. Names: ______________________
- [ ] Room dry, humidity under 50 percent. No fuel, solvent, pool chemicals or gas lines. Room for the 4 foot line on every side.
- [ ] Outlet ground tested. Switched power strip outside the line.
- [ ] Every row of the wiring list ticked by the high-voltage lead.

### Rules

- **Nobody stands in for the suit, holds the wand or touches the dome.** No exceptions, however small the voltage.
- **24,000 volts is the most to plan for. At 26,000 the switch goes off.** The rig then holds up to 0.075 joule, enough for a hard, painful jolt.
- **A meter that reads zero does not mean zero volts.** If the holding string falls off the dome, the meter reads zero while the dome climbs until safety gap 1 sparks, near 30,000 volts and 0.1 joule. Without the gaps it could store well over 1 joule.
- Adults do every job. Nobody under 18 is in the room while the generator is plugged in, unless a parent or guardian has signed a waiver. With a waiver they watch from behind the line: they take none of the four roles and touch nothing on the rig.
- Anyone with a pacemaker or other implant stays out of the room.
- Tape a line on the floor 4 feet from anything that can be charged. Nobody crosses it until the rig person says "safe".
- Work everything from behind the line, with dry nylon cord and dry 8 foot PVC pipes. Hold only the last 18 inches of a pipe. Never an aluminum pole.
- The motor plugs into the switched strip outside the line.
- Battery meters only. Film from outside the line. A laptop goes on the light box only with the motor unplugged, the rig safe, and the laptop on its own battery with its charger unplugged.
- Let rubbing alcohol dry, and take it out of the room before the motor is plugged in.

### What holds the voltage down

1. **The holding string.** At 10 microamps, four modules hold the dome at 24,000 volts. It also drains the dome within about 3 seconds after the motor stops.
2. **Safety gap 1:** a 2 inch ball 10 mm from the dome, wired straight to ground. It should spark near 30,000 volts.
3. **Safety gap 2:** the same at 15 mm, near 45,000 volts.

The gap voltages are approximate. Dust makes a gap spark early, which is the safe direction. Never use a gap to measure voltage.

### Stop for the day if

- a gap sparks when it should not
- the voltage meter passes its stop reading, or reads zero with the motor on and you cannot find why
- you hear steady hissing or see a glow
- a guard lamp on a meter lights
- the counting lamp stays dark after contact (except in the wand runs of test 6 and the broken path runs of test 8, where it should stay dark)
- a resistor module changes by more than 5 percent
- anyone is unsure

### Who does what

Two people at least, three is better. The high-voltage lead may also hold one of the other roles.

| Role | Does |
|---|---|
| Switch | Stands at the switched strip. Turns the motor on and off only when the rig person says so. Turns it off if anyone says "stop". Does nothing else while the motor is on |
| Rig | Sets up each run, works cords and hooks from behind the line, reads the run card aloud. The only person who crosses the line, and only when the rig is safe |
| Record | Films the lamp, the light box and all meters in one shot. Writes the data sheet, bad runs included |
| High-voltage lead | Ticks the wiring list by hand and signs. Can stop the work at any time without giving a reason |

## 3. Parts to source

Part numbers are examples that meet the need. Check stock and price before you order. Tests 1 to 5 and 7 need groups A to D. Test 6 adds E. Test 8 adds F. The meters are in [section 5](#5-instruments-and-the-sensitivity-each-needs).

**Generator, supplied by its owner:** Fisher Scientific S90534 or similar. The maker lists 110 volts, 10 microamps and up to 400,000 volts. Test 1 measures the current.

### A. Electrical, high voltage

| Part | Qty | What to buy |
|---|---|---|
| Resistor, 200 megohm, 1%, 10 kV | 30 | Ohmite SM104032006FE. 27 used, 3 spare |
| Neon lamp, NE-2 type | 20 | VCC A1A. You sort them and keep the best |
| Capacitor, 4.7 nF, 2 kV film | 2 | TDK B32642H8472J000. 1 used, 1 spare |
| Capacitor, 50 microfarad motor run, 370 volt or more | 1 | Any brand. Charge meter 1 |
| Capacitor, 4.7 microfarad film, 100 volt or more | 1 | WIMA MKP4F044706F00KSSD. Charge meter 2 |
| Resistor, 1/4 watt, 1% | | 100 kilohm (2), 10 megohm (1), 4.7 kilohm (2) |
| Potentiometer, 1 megohm | 1 | For the lamp check |
| 9 volt batteries and snaps | 12 | For the lamp check |
| AA battery | 1 | For power-off check 1 |
| Spark plug wire, 8 mm, carbon core | 20 ft | Any auto parts store |
| Screw terminals | 2 | On the lamp box |

### B. Metal

| Part | Qty | What to buy |
|---|---|---|
| Ball, 2 inch, smooth, with a 3/8-16 hole | 2 | Wagner 4110H, hollow steel. Safety gaps |
| Threaded rod 3/8-16, with 2 nuts and 2 wide washers each | 2 | Posts for the gap balls, long enough to reach the middle of the dome |
| Ball knob, 1 inch, solid brass, 10-32 hole | 7 | Monroe BKB-04. Tip, pad, link (2), landing knob (2), dump hook |
| Threaded rod 10-32, 3 ft | 2 | Inside the link and the landing posts, and for the pad |
| Aluminum tube, 3/8 inch outside, smooth | 5 ft | Slides over the 10-32 rod, so no thread is exposed |
| Machine screws 10-32 x 1 in, nuts, washers | 20 screws, 50 nuts | Module ends |
| Fender washers, 1 1/2 inch, 3/16 hole | 4 | Feet of the landing posts |
| Ring terminals, #10 | 40 | One inside each module cap, one more for each wire that joins outside |
| Compression spring, light, about 1/4 in inside x 1 in | 1 | Behind the pad |
| Bare metal chain, 1 ft lengths | 2 | Ground chains |
| Heavy bare copper wire, 12 AWG or thicker | 40 ft | All ground wires, and the ground hook |
| Grounding plug: only the ground pin connected, no resistor inside | 1 | Joins the ground plate to the outlet ground |
| Heavy-duty aluminum foil, 24 in wide | 50 ft | Dummy and ground plates. About 70 square feet with test 6. An 18 inch roll is too narrow for the dummy |
| Foil tape | 1 roll | |

### C. Plastic, wood, foam

| Part | Qty | What to buy |
|---|---|---|
| CPVC pipe, 1/2 inch copper tube size (5/8 in outside) | 10 ft | Resistor modules and the wand |
| CPVC slip caps, 1/2 inch | 16 | Module ends |
| PVC pipe, 1 inch, 8 ft, dry | 2 | Dump hook and ground hook |
| Foam insulation board, 1 inch, plain pink or blue, no foil face | 2 sheets, 2 x 4 ft | One for the dummy, one to cut into blocks |
| Plywood, 4 x 8 ft and 2 x 2 ft | 1 each | Ground plates, covered in foil |
| Wooden sawhorses, or a table with a nonmetal top | 1 set | Under the 4 x 8 sheet |
| Solid wooden box | 1 | Raises the generator |
| Dry nylon cord, 1/8 inch | 100 ft | Link and wand |
| Ceiling hook, or a wooden stand | 1 | Holds up the link cord |
| Scrap wood, about 8 x 8 in | 2 | Bases for the gap posts |
| Small dark plastic project box, about 4 x 2 x 1 in | 1 | Lamp box |
| Dry nylon sheet, about 20 x 40 in, and a piece of wool | 1 each | Test 7 |

### D. Shop supplies

Solder, electrical tape, floor tape, hot glue, spray glue, 90 percent rubbing alcohol, clean gloves, 8 insulated clip leads, a switched power strip, a tape measure, a 3/16 inch drill bit. Tools: soldering iron, drill, pipe cutter, wire stripper, hot glue gun, wrench.

### E. Test 6 only

A second 2 x 4 ft foam sheet, a 2 x 4 ft plywood sheet with foil on a stand of the same height, a third 8 ft PVC pipe, a 4 ft wood dowel, 4 ft of bare 12 AWG wire, a third ground chain.

### F. Test 8 only: the light box

| Part | Qty | What to buy |
|---|---|---|
| Arduino Uno R3, or any board with an ATmega328P | 1 | |
| ADS1115 converter board | 1 | Adafruit 1085 |
| Display, 0.96 in, 128 x 64, I2C, SSD1306 | 1 | |
| Relay module, 5 volt, one changeover contact | 1 | |
| Resistors, 1/4 watt | | 100 kilohm 1% (2), 10 kilohm (3), 1 kilohm (1), 330 ohm (2) |
| Capacitors | | 10 microfarad 16 volt (1), 10 nF (1) |
| LEDs | | red (2), amber (1), green (1) |
| 9 volt batteries and snaps | 5 | The 45 volt source |
| Battery holder for 6 AA, with a plug for the Arduino, and 6 AA batteries | 1 | |
| Metal box with a lid, such as a cookie tin | 1 | The shield |
| USB cable, and a laptop that runs on its battery, with the free Arduino program | 1 | To load the code and for the bench checks |

## 4. Parts to print

Four files, five pieces. PLA or PETG with **no carbon or metal fill**. Three walls or more, 20 percent fill, flat side down, no supports except under the trough of the pad stand. Keep them dry and wipe them with alcohol before use.

| File | Print | Size, mm | Job |
|---|---|---|---|
| [`wand-stand.stl`](print/wand-stand.stl) | 2 | 90 x 80 x 177 | Holds the wand 6 1/2 inches above the ground plate and lets it slide |
| [`pad-stand.stl`](print/pad-stand.stl) | 1 | 110 x 80 x 185 | The mock cup: guides the tip onto the pad |
| [`gap-gauge-10mm.stl`](print/gap-gauge-10mm.stl) | 1 | 175 x 40 x 10 | Sets safety gap 1 |
| [`gap-gauge-15mm.stl`](print/gap-gauge-15mm.stl) | 1 | 175 x 40 x 15 | Sets safety gap 2 |

Measure both gauges with a caliper. They must be within 0.3 mm. No printer: cut the stands from stacked foam board with a V notch 6 1/2 inches up, and use wood blocks planed to 10 and 15 mm.

## 5. Instruments, and the sensitivity each needs

| Instrument | Reads | Expected | Needs |
|---|---|---|---|
| Multimeter 1, across the 100 kilohm resistor | Dome voltage | 0.25 to 1.07 V DC | 0.001 V steps, range fixed by hand (6 V) |
| Multimeter 2, on charge meter 1 | Charge through the wand | 24 to 99 mV in test 4, up to 1 V in test 3 | 0.1 mV steps on a 600 mV range, 0.001 V on 6 V |
| Multimeter 3, on charge meter 2 | Charge left on the dummy | 2.6 to 3.9 mV after a full drain, up to 1.05 V in test 2 | **0.1 mV steps on a 600 mV range.** This is the finest reading of all |
| Any of the three | Resistor modules, 9 volts through each | 0.141 to 0.155 V. Wand pipe: 0.071 to 0.078 V | 0.001 V steps, about 10 megohm input |
| Any of the three | Lamp voltages | 50 to 95 V | 0.1 V steps on 600 V |
| Capacitance meter | Dummy | 180 to 250 pF | 5 pF steps or finer |
| Same | Charge meter capacitors | 4.7 and 50 microfarads | 2 percent |
| Camera | Lamp flashes | Up to 71 a second with a 90 volt lamp, 142 with a 65 volt lamp | 240 frames a second |
| Same | Contact time | 0.5 to 6 s | 240 frames a second |
| Light box (test 8) | Path current | 15 nA to 10 microamps | 1 nA steps. The parts in group F give 0.1 |
| Humidity meter | Room | Under 50 percent | 5 percent |
| Any multimeter, on ohms | Grounds | Under 1 ohm more than the leads | 0.1 ohm |
| Outlet tester | Outlet ground | "Correct" | |
| Caliper | Gap gauges | 10 and 15 mm | 0.1 mm |

**To buy or borrow:** three multimeters, one capacitance meter that reads both ranges, a camera or phone that films 240 frames a second and a stand for it, a humidity meter, an outlet tester, a caliper.

- **All three multimeters:** battery powered, with a RANGE button that locks the range. On automatic, a range change can change the input resistance.
- Use the 6 volt range for everything except: 60 volts to read a 9 volt battery by itself, 600 volts for the lamp check, and 600 millivolts on the charge meters where the test says so.

## 6. Build

Everything here is done with the generator unplugged.

![Resistor module, wand and pad stand](fig/wand.svg)

### A. Resistor modules

Seven short modules and one long one, the wand. Each short module is 600 megohms.

1. Wipe the resistors with rubbing alcohol, let them dry fully, and handle them with clean gloves. Fingerprints leak.
2. Drill a 3/16 inch hole in the center of each cap. Put a 10-32 screw through from the inside with a ring terminal under its head, and a nut outside. A wire that joins from outside gets its own ring terminal under a second nut.
3. Solder three resistors in a row with about 1 inch of wire between them. Make each joint a smooth round blob.
4. Solder the row to the ring terminal in one cap. Slide it through an 8 inch piece of CPVC pipe. Solder the far end to the other cap, with 1 inch of slack wire.
5. Press the caps on. Do not glue them.
6. Label them. **1** is the clip, **4** is the post, **5 to 8** are the holding string, **9** is the dump string.

### B. Mock wand (modules 2 and 3)

1. Cut a 26 inch piece of the same pipe. Put six resistors in it in one row, 1,200 megohms, with the same caps and screws.
2. Screw a 1 inch knob onto the front screw. This is the tip.
3. Join the rear screw to the outside of module 1 with 2 feet of spark plug wire.
4. Tie one nylon cord behind the front cap and one ahead of the rear cap.

### C. Mock cup (pad stand)

1. Cut 3 inches of 10-32 rod and screw a knob onto it. Slide the spring on.
2. Push the rod through the hole in the back wall of the pad stand, so the spring sits in its pocket and the knob lies in the trough. Hold it from behind with two nuts and a ring terminal. The knob must spring back when pushed.
3. Run a wire from the ring terminal to module 4, and from module 4 to the lamp box. Lay module 4 and both its wires on foam blocks 6 inches high.

### D. Dummy suit

1. Cut foil 20 by 44 inches for each face of the foam board, corners rounded to about 2 inches. Glue one to each face, centered, with no wrinkles.
2. Cover every foil edge with three layers of electrical tape, half on the foil and half on the foam.
3. Fold the bare end of a wire flat and hold it on the bottom foil with foil tape. Do the same with a 3 inch wire on the top foil, at the end away from the dome. That one goes to module 1.
4. Landing post: 10-32 rod inside a 5 inch piece of aluminum tube. At the foot, a nut with a fender washer under it, the rod ending flush with the underside of the washer. Slide a 4 inch square of foam board with a snug hole down over the tube, then screw the knob on top, 6 inches high in all. Stand it on the top foil near the corner closest to both the dome and the rig person, washer flat on bare foil, and hot-glue the square to the foil. It holds the post up and the washer down. The link and both hooks touch the dummy only here.
5. **Never put a screw through the foam.** It would reach the bottom foil.
6. For test 6 only, build a second one.

### E. Holding string and voltage reading

1. Bolt modules 5 to 8 in a row. Tape the top wire to the dome with a smooth patch of foil over the end, tie the wire to the generator's column so its weight does not pull on the tape, and tug it to be sure it holds. Let the string slope away from the dummy.
2. Put a 100 kilohm resistor between the bottom module and the ground plate. Connect multimeter 1 across it, red lead on the module side, and a neon lamp across it too.
3. For fewer than four modules, use 5, or 5 and 6, or 5 to 7. Move the resistor, meter and lamp to the lower end of the last one in use and take the others away. Change the string only when the rig is safe.

### F. Safety gaps

1. Stand each 3/8-16 rod in a hole through its own 8 x 8 inch wood base, with a nut and a washer above and below the wood. Cut it so the ball on top is level with the middle of the dome. Screw the base down or weigh it. Run a bare wire from each rod straight to the ground plate, with no resistor.
2. Set ball 1 at 10 mm from the dome and ball 2 at 15 mm with the gauges. Take the gauges out.

### G. Lamp box

![Lamp box and light box circuits](fig/circuits.svg)

1. Join a 4.7 kilohm resistor and the counting lamp in a row, between the two terminals of the dark box. One terminal is "in", the other "out". The lamp faces the camera through a hole.
2. Close the box, darken the room, and do the lamp check (power-off check 5), watching through the hole. A neon lamp can need more voltage in the dark. Keep a lamp that lights between 65 and 95 volts.
3. Then connect the 4.7 nF capacitor from "in" to "out", and two more neon lamps in a row, also from "in" to "out". These are the guard. Cover them with black tape. Without them, a dead counting lamp could take the capacitor past its rating. Leave the head of the "out" screw bare and facing up: the ground hook touches it.

### H. Charge meters

1. Meter 1 is the 50 microfarad capacitor with multimeter 2 and a neon lamp across it. Meter 2 is the 4.7 microfarad one with multimeter 3 and a neon lamp across it.
2. Tie one clip lead to each and one to the lamp box. These three are the shorts.
3. Tape over the 108 volt battery row of the lamp check, every snap of it. Pull one snap in the middle of the row whenever you are not using it. It can give a real shock.

### I. Link, hooks, chains

- **Link:** 10-32 rod inside aluminum tube, a knob at each end. Measure from the top of the dome to the landing knob once the rig stands in place, and cut the tube 4 inches longer, 34 inches at most. It lies across both with 2 inches to spare at each end. Hang it level from a nylon cord that runs over a hook in the ceiling or a wooden stand and out past the line. One pull lifts it clear.
- **Dump hook, pipe 1:** screw a knob onto one end of module 9. Tape the module along the far end of the pipe so that the knob end sticks out 4 inches past it. Spark plug wire from the other end of the module to charge meter 2.
- **Ground hook, pipe 2:** a bare hook of heavy wire at the far end, wired to the ground plate.
- **Pipe 3, test 6 only:** tie the 4 ft dowel across the far end to make a T. Tape the bare wire along its underside, clear of the pipe, with each end bent into a small closed loop.
- On all of them, let the wire hang from the far end. Never run it back along the pipe toward your hands.
- **Two ground chains:** a foot of bare chain on a heavy wire to the ground plate. Pipe 2 drapes one over the dome and one over the landing knob. They must stay there by their own weight.

### J. Light box (test 8)

The light has two rules. **Green** needs both: the path current has stayed under 0.2 microamp for 1 second, and a 45 volt step shows, twice in a row, that an unbroken path to the dummy is there. Otherwise it is **amber**. The display shows the volts on the dummy, worked out as path current times path resistance, or NO PATH.

1. Wire it as in the drawing above:

| From | To |
|---|---|
| IN (from charge meter 1) | One end of the 100 kilohm sense resistor |
| Other end of the sense resistor | REF |
| Two red LEDs, one each way round, covered with black tape | Across the sense resistor |
| IN | 10 kilohm, then ADS1115 A0. 10 nF from A0 to REF |
| REF | ADS1115 A1 |
| REF | Middle of two 10 kilohm resistors between 5 V and GND. 10 microfarads from REF to GND |
| REF | Relay COM |
| Relay NC | PLATE (to the ground plate) |
| Relay NO | 1 kilohm, then plus of the 45 volt battery row. Minus to PLATE |
| Second 100 kilohm resistor | From REF to PLATE |
| Arduino 5V, GND, A4, A5 | VDD, GND, SDA, SCL of the ADS1115 and the display. ADS1115 ADDR to GND |
| Arduino 5V, GND, pin 7 | VCC, GND and signal of the relay module |
| Arduino pins 5 and 6 | 330 ohm each, then the amber and the green LED to GND |

2. Mount it inside the metal box on cardboard, with nothing touching the metal. Wire the metal box to PLATE. Cut holes for the display and the two lights.
3. Load [`light-box.ino`](light-box/light-box/light-box.ino) from the Arduino program. It needs the U8g2 library. Set `R_PATH_G` to your own total for modules 1 to 4, in gigaohms. If the relay clicks on when the board starts, set `RELAY_ON` to `LOW`.
4. Run it from the six AA cells, never from a wall supply. Tape over the snaps of the 45 volt row. Connect that row last, and take one snap off when the box is not in use.

This code has run only in a computer model so far, never on a real board. Power-off checks 10 to 12 are its first real test. Do not skip them.

## 7. Wiring list

The high-voltage lead checks each row by hand and ticks it. Rows 12 to 14 are for test 6 only, row 15 for test 8 only.

| No. | From | Through | To | Tick |
|---|---|---|---|---|
| 1 | Ground plates, joined to each other | Heavy bare wire | The ground pin of the tested outlet, through the grounding plug | |
| 2 | Generator ground terminal | Heavy bare wire | Ground plate | |
| 3 | Dome | Modules 5 to 8, then 100 kilohm with multimeter 1 and a neon lamp across it | Ground plate | |
| 4 | Safety balls 1 and 2 | A bare wire each, no resistor | Ground plate | |
| 5 | Dummy, bottom foil | Wire | Ground plate | |
| 6 | Dome | Link, lifts away | Landing knob on the top foil | |
| 7 | Dummy, top foil | Its 3 inch wire, module 1, spark plug wire, wand pipe (modules 2 and 3) | Tip | |
| 8 | Pad | Module 4 | Lamp box, in | |
| 9 | Lamp box, out | Charge meter 1, with multimeter 2 and a neon lamp across it | Ground plate | |
| 10 | Dump hook | Module 9, then charge meter 2, with multimeter 3 and a neon lamp across it | Ground plate | |
| 11 | Ground hook and two ground chains | Heavy wire each, no resistor | Ground plate | |
| 12 | Second dummy, bottom foil | Wire | Ground plate | |
| 13 | Third ground chain | Heavy wire, no resistor | Ground plate | |
| 14 | Far side of module 4, moved off the lamp box | Spark plug wire. Last two runs of test 6 only, then back to row 8 | Second dummy, top foil | |
| 15 | Charge meter 1, the side that went to the ground plate | Light box, IN to PLATE | Ground plate | |

## 8. Layout

![Floor plan](fig/floor.svg)

*Seen from above, not to scale. The holding string hangs from the side of the dome away from the dummy.*

1. Cover the 2 x 2 ft and the 4 x 8 ft plywood with foil, strips overlapped and joined with foil tape. The small one goes under the generator. The large one is the table for the dummy, the wand and the meters. Its near edge is at least 12 inches from the dome. Join them with heavy wire.
2. Measure the height of the top of the dome. Raise the generator on the wooden box, or lower the table, until the top of the dummy is about 8 inches below the top of the dome. The landing knob is then about 2 inches lower than the dome, and the link rests on both by its own weight.
3. Lean module 1 on foam blocks at the end of the dummy away from the dome: inner end low, next to the top foil and joined to its 3 inch wire, outer end 6 inches above the ground plate. Hold it with string. The spark plug wire leaves from the outer end and runs to the wand on foam blocks 6 inches high.
4. Set the pad stand in line with the wand. Put the two wand stands 12 and 23 inches behind the pad knob. Weigh them down or screw them to the plywood.
5. Lead the front cord forward past the pad stand and round a stub of leftover CPVC pipe fixed to the table, then out past the line. Lead the rear cord back round another stub. Pull one to go in, the other to come out.

| Between | Distance, measured before every session |
|---|---|
| Dome and dummy | At least 12 inches. The link bridges it |
| Link, once lifted, and anything else | At least 12 inches |
| Tip, when parked, and the pad | At least 8 inches |
| Any charged wire or module and anything grounded | At least 6 inches. Four exceptions: the two safety gaps; the two ends of one resistor module; the pipe 3 wire once it lies on the ground plate; and the top of a dummy, with the inner end of module 1, over its own bottom foil |
| Safety balls and dome | 10 mm and 15 mm |
| Mains cords and the wand, pad, lamp box and light box | At least 3 feet |

## 9. Order of work

| Session | Do | Go on only if |
|---|---|---|
| 1. No power | Build. Power-off checks. Rehearse the run card three times with the generator unplugged, every line aloud, and a "stop" once. Test 7 | Every check is in range, every wire is ticked, and three rehearsals in a row go through without a mistake |
| 2. Learn the rig | Tests 1, 2, 3 | Test 2 passes, and every flash in test 3 can be counted on the video. Then put your own values in `data-log.xlsx`: it works out your predictions |
| 3. Drain | Tests 4 and 5 | Modules unchanged within 5 percent |
| 4. Light and two dummies | Tests 8 and 6. Then all power-off checks again | |

## 10. Power-off checks

Generator unplugged, nothing charged. Write every value down.

| No. | Check | How | Good |
|---|---|---|---|
| 1 | Input of each multimeter | On the 6 volt range, read an AA battery directly. Put the 10 megohm resistor in series and read again. Input megohms = 10 x second / (first - second) | 9 to 12 megohms. Write it down: the workbook uses it |
| 2 | Each module | Read a 9 volt battery on the 60 volt range. Then battery, module and meter in a loop, meter on 6 volts. Megohms = input megohms x (battery volts / meter volts - 1) | 570 to 630 megohms. Wand pipe: 1,140 to 1,260 |
| 3 | Dummy | Disconnect it. Read it on the capacitance meter, then read the leads alone and subtract | 180 to 250 picofarads. We calculate 206 |
| 4 | Charge meter capacitors | Read each out of the circuit | Within 10 percent of the label. Use the reading, not the label |
| 5 | Counting lamp, both voltages | Dark room. Twelve 9 volt batteries in a row, joined last, about 108 volts, with 100 kilohms on the plus end. Potentiometer across the row and that resistor. Lamp box, before its capacitor goes in, from the middle pin to the minus end, meter on 600 volts across it. Hands off the metal. Turn up slowly until the lamp lights and note the highest reading. Turn down until it goes out and note the last reading before that. Three times each | Lights between 65 and 95 volts. Goes out 10 to 40 volts lower |
| 6 | Link | Lay it down by its cord. Ohms from the bare dome to the landing knob. Lift it and lay it back five times. Then from the landing knob to the top foil, and from the inner screw of module 1 to the top foil | Under 1 ohm more than the leads, every time |
| 7 | Grounds | Ohms from the ground plate to every one of these: the screw in the middle of the outlet's cover (row 1), the generator's ground terminal (2), the grounded end of the 100 kilohm resistor (3), both safety balls (4), the bottom foil (5), the grounded side of both charge meters (9, 10), the far end of the ground hook and of each chain (11). Test 6: rows 12 and 13. Test 8: the PLATE terminal and the metal box (15). **Do this at the start of every session.** An open ground here can put a meter or a box at high voltage | Under 1 ohm more than the leads |
| 8 | Both gaps | Slide in the gauges, then take them out | 10 mm and 15 mm |
| 9 | Wand slide | Pull it in and out by its cords ten times | The tip lands on the pad every time, and the pad springs |
| 10 | Light box, current | Motor unplugged, nothing charged. **Laptop on its own battery, charger and everything else unplugged from it:** a grounded laptop would ruin the converter. USB in, serial monitor at 115200. The second number on each line is nanoamps. 9 volt battery and the 10 megohm resistor in a row from IN to PLATE. Then the same with module 1 in place of the 10 megohms | About 890 and 15 nanoamps, either sign, with the relay at rest. Set `CAL` so the first one is right. The second is then within 2 |
| 11 | Light box, good path | Rig wired for test 8, dummy not charged, chains off, link lifted. Wand in | Green within 4 seconds, five times out of five. The step on the serial monitor is 13 to 18 nanoamps |
| 12 | Light box, no path | Wand parked for 30 seconds. Then wand in, with a clip lead across the sense resistor. **Then take the clip lead off, unplug the USB cable, and only after that plug the motor back in** | Amber and NO PATH both times, never green |

## 11. Run cards

Print these and tape them up at the line. The rig person reads each line aloud and the others answer "yes".

### Run card

1. **Clear.** Motor off. Ground chains on the landing knob and the dome, link resting on both. Wand parked, at least 8 inches back. Check both gaps, then gauges out. String tight on the dome. Laptop and USB cable gone.
2. **Zero.** Short both charge meters and the lamp box for 10 seconds, then take all three shorts off. Both meters read zero, give or take 1 in the last digit.
3. **Camera on.** Say the test, the number of modules in the string, and the run number.
4. **Chains off,** both, with pipe 2. Look: the link still rests on the dome and the landing knob. Everyone behind the line. Everyone says "clear".
5. **Motor on.** Wait until the voltage meter holds steady and read it aloud. At or above the stop reading for today's string, say "stop". **If it still reads zero, or less than half of what test 1 gave, after 5 seconds, say "stop": the string may be off the dome.**
6. **Link up. Motor off.** In that order, with no pause.
7. **Wand in,** within 3 seconds. Say "contact". Leave it for the time the test asks.
8. **Wand out,** all the way back.
9. **Dump hook** on the landing knob for 2 seconds. Read meter 1 and meter 2 aloud.
10. **Ground hook** on the landing knob, on the dome, on the knob of the dump hook, then on the "out" screw of the lamp box, 2 seconds each.
11. **Ground chains** on the landing knob and on the dome. Then link down. It was still charged, so expect a small snap. Look: it rests on the dome and on the landing knob. If it does not, touch it with the ground hook before you go on.
12. **Say "safe".** Only now may the rig person cross the line. First job there: clip the short across the lamp box, holding the clips by their insulation.

**If anyone says "stop", at any line: motor off at once. Wait 10 seconds. Then do lines 8 to 12, every one of them, even if the wand never went in.**

These lines empty the dummy, the dome, the lifted link, the dump hook and charge meter 1. All of them can hold a charge after the motor is off. The lamp box keeps a small charge of its own until the clip in line 12 goes on. After a stop for a meter that read zero, treat the dome as fully charged until line 10 is done.

| Test | Change to the run card |
|---|---|
| 1 | Uses the test 1 card |
| 2 | Skip lines 7 and 8. The wait goes between lines 6 and 9 |
| 3 | Skip line 6: the link stays down and the motor stays on. After line 5, wand in. The voltage meter then falls to about half, as it should. If the lamp is not flashing within 1 second, say "stop". Film for 10 seconds, motor off, wait 10 seconds, then line 8 onward |
| 4, 5, 8 | Only the time in contact changes. Tests 4 and 8 need both charge meters on 600 millivolts |
| 6 | Uses the test 6 card |
| 7 | No generator. Follow the steps in the test |

### Test 1 card: no dummy, no wand

1. Motor off. Chains on the landing knob and the dome, link resting on both. Fit the string to test. Check both gaps, gauges out.
2. Link up, and tie its cord off. The chain on the landing knob stays on for the whole test.
3. Chain off the dome, with pipe 2. Everyone behind the line. Everyone says "clear".
4. Motor on. Read the voltage meter when it holds steady. At or above the stop reading, say "stop". If it reads zero, say "stop" and look for a chain left on the dome or a short left on the meter. If you find neither, stop for the day.
5. Motor off. Wait 10 seconds.
6. Ground hook on the dome for 2 seconds, chain on the dome, link down. Look: it rests on the dome and on the landing knob.
7. Say "safe". Only now cross the line and change the string.

**If anyone says "stop": go to line 5 and do every line from there.**

### Test 6 card: two dummies, three chains

1. Lines 1 and 2 of the run card, with the third chain on the second landing knob as well.
2. Camera on. All three chains off. Look: the link still rests on the dome and the first landing knob. Everyone behind the line. Everyone says "clear".
3. Motor on. Wait until the voltage meter holds steady and read it aloud. At or above the stop reading, or if it still reads zero, or less than half of what test 1 gave, after 5 seconds, say "stop".
4. Link up. Motor off.
5. Join them. *Wire runs:* lay the wire on pipe 3 across both landing knobs for 1 second. Lift it off, set the wire down on bare ground plate at least 12 inches from both dummies, and leave it there until line 10. It comes away charged, and this empties it. *Wand runs:* wand in for 3 seconds, then wand out, all the way back.
6. Dump hook on the first landing knob for 2 seconds. Read meter 2 aloud.
7. Read meter 2 aloud once more, then dump hook on the second landing knob for 2 seconds. Read it again. The rise between these two readings is the second dummy.
8. Ground hook on both landing knobs, on the dome, on the knob of the dump hook, then on the "out" screw of the lamp box, 2 seconds each.
9. All three chains on. Link down. Look: it rests on the first landing knob and on the dome. If it does not, touch it with the ground hook before you go on.
10. Say "safe".

Stand at the line near the dome end, so that no pipe or wire passes over the second dummy.

**If anyone says "stop": motor off, wait 10 seconds. Set the pipe 3 wire down on bare ground plate, or pull the wand out. Then lines 6 to 10.**

## 12. Test steps

Expected values are for a generator that gives 10 microamps, a 206 picofarad dummy, a 2.4 gigaohm wand path and a lamp that lights at 90 volts. The wand lead can add up to 12 percent to charge and flashes.

### Test 1. Generator current

1. Use the test 1 card. Start with one module in the string. Read the meter and work out the current and the voltage.
2. Work out the next voltage before you fit the next module. If it would pass 25 kilovolts, stop there. Otherwise go on to 2, 3 and 4 modules.
3. Write down the **most modules** you may use, the **middle setting** (closest to 12 kilovolts) and the **stop reading** for each. They hold for every later test.

- **Expect:** up to 10 microamps, negative. Then 6, 12, 18 and 24 kV, and 0.99 volt on the meter every time.
- **Pass:** the current stays within 10 percent of the first reading.

| Belt current | Meter reads | 1 module | 2 modules | 3 modules | 4 modules |
|---|---|---|---|---|---|
| 5 microamps | 0.50 V | 3 kV | 6 | 9 | 12, middle |
| 10 microamps | 0.99 V | 6 | 12, middle | 18 | 24 |
| 13 microamps | 1.29 V | 7.8 | 15.6, middle | 23.4 | Not allowed |
| 20 microamps | 1.98 V | 12, middle | 24 | Not allowed | Not allowed |
| **Stop reading, 26 kV** | | **4.29 V** | **2.14 V** | **1.43 V** | **1.07 V** |

For other values: kilovolts = microamps x 0.6 x modules. Stop volts = 2,574 / measured megohms in the string. Never more than four modules, never over 25 kilovolts planned. If one module alone goes over 25 kilovolts, stop: this rig cannot hold that generator.

### Test 2. Holding charge

1. The wand stays bolted to the dummy and parked. Middle setting. Link up, motor off, then dump at once, or after 5 seconds, or after 20. Three runs of each.
2. Repeat the first two, three runs each, with the most modules. Meter 2 on 6 volts for all of test 2.

- **Expect:** no wait, about 530 millivolts from 12 kV and 1,050 from 24 kV.
- **Pass:** at least 80 percent is left after 5 seconds. If not, round and tape the foil edges and try again. Do not go on until it passes.

### Test 3. Wand current and flash size

1. Most modules. Link down, motor on, wand in, and leave it. Three runs.
2. Film the lamp at 240 frames a second, with the voltage meter and meter 1, for 10 seconds.
3. Current = rise on meter 1: 0.1 volt per second is 5 microamps. Charge per flash = rise in charge divided by the flashes counted in the same seconds. Tests 4 and 5 use it.

- **Expect:** the dome drops from 24 to 12 kV, the wand carries 5 microamps, about 35 flashes a second, 0.14 microcoulomb each.
- **Pass:** wand current in microamps = dome kilovolts / megohms of modules 1 to 4 x 1,000, within 5 percent.

### Test 4. Drain

1. Five seconds in contact. Three runs with each number of modules test 1 allows, from one up.
2. Then one more with the most modules, sliding out the moment the lamp goes dark.

| Start | First current | Charge, on meter 1 | Lamp flashes | After 1 s | After 2 s | After 5 s |
|---|---|---|---|---|---|---|
| 6 kV | 2.5 µA | 1.2 µC, 24 mV | 6 (6 to 13) | 860 V | 180 V | 55 to 91 V |
| 12 kV | 5.0 µA | 2.5 µC, 49 mV | 15 (15 to 31) | 1,650 V | 290 V | 55 to 91 V |
| 18 kV | 7.5 µA | 3.7 µC, 74 mV | 24 (23 to 48) | 2,450 V | 390 V | 55 to 91 V |
| 24 kV | 10 µA | 4.9 µC, 99 mV | 32 (32 to 65) | 3,240 V | 500 V | 55 to 91 V |

The brackets cover lamps that light at 65 to 95 volts. The last column is the charge the lamp's capacitor holds once the lamp is dark.

- **Pass, charge:** meter 1 is within 10 percent of the no-wait charge from test 2, scaled to this start voltage and to the share kept while waiting.
- **Pass, flashes:** within 10 percent, or 2 flashes, of the formula in section 13.
- **Pass, volts left:** between 0.8 times the voltage where your lamp goes out and 1.2 times the voltage where it lights. For a 60 and 90 volt lamp that is 2.1 to 4.7 millivolts on meter 2.
- **Record** the volts left on the extra run: 100 to 700 expected.

### Test 5. Contact cut short

1. Most modules. Slide the wand out after about 0.5, 1 and 1.5 seconds, two runs each. A phone metronome at 120 beats a minute helps: pull on the first, second or third beat after contact. Take the real time from the video.
2. Blind trial, ten runs. Before each one the rig person flips a coin for "full 5 seconds" or "cut off at 1 second" and writes it down. Afterward, someone who was not in the room watches the ten videos with the sound off and everything but the lamp covered on the screen, and says which each one was.

- **Expect** from 24 kV: 8,800, 3,200 and 1,200 volts left.
- **Pass, rate:** volts left match the measured resistance and capacitance, with the rate within 10 percent.
- **Pass, blind trial:** 9 of 10 right.

### Test 6. Two dummies touch

1. Bring in the second dummy only now. Lay it on its own ground plate on the rig person's side, 12 inches from the first, landing knob facing the first one. Ground its bottom foil and put the third chain on its knob. Leave a bare patch of ground plate for the pipe 3 wire. Move the floor line so it is 4 feet from this dummy too.
2. Middle setting, test 6 card. Two runs with the wire.
3. With the rig safe, move the wire on the far side of module 4 from the lamp box to the second dummy's top foil (row 14). That wire will be charged: carry it on foam blocks at least 6 inches above the ground plate. Hold it on the second top foil with foil tape. The lamp stays dark in these runs. Two runs with the wand.
4. With the rig safe, move that wire back and tick row 8 again.

- **Expect:** each ends at half, 6 kV from 12. Each dump adds about 260 millivolts to meter 2.
- **Pass:** both dumps agree within 10 percent, and add up to the starting charge within 10 percent.

### Test 7. Cloth (no generator)

1. Generator unplugged. Chain on the landing knob. Lift the link and tie it off. Wand parked. Meter 2 on 600 millivolts. Short it for 10 seconds, then take the short off.
2. Lay the dry nylon sheet on the foil, tie on a nylon cord long enough to reach past the line, and rub the sheet with wool.
3. Everyone behind the line. Chain off with pipe 2. Dump hook on the landing knob: meter 2 should read about zero.
4. Read meter 2 again. Pull the cloth off by its cord. Dump hook again, and read the rise.
5. Ground hook on the landing knob and on the knob of the dump hook, then chain on the landing knob, before anyone comes near. With the chain off, treat the foil as high voltage: cloth can charge it to thousands of volts. If anyone says "stop", go straight to this step. Three runs.

- **Expect:** a reading that is not zero after the cloth is lifted. No pass line.

### Test 8. Light box

1. Tick wiring row 15. Pass power-off checks 10 to 12. Both charge meters on 600 millivolts. Film the light, the display and the lamp in one shot.
2. **Good path.** Middle setting, three runs, then most modules, three runs. Wand in and hold. Wand out the moment green shows, then dump.
3. **Pulled early.** Middle setting, three runs. Wand out after 1 second. Watch the light for 15 seconds, then dump.
4. **Broken path.** With the rig safe, take the 3 inch wire off the inner screw of module 1 and tape it flat on the foil. Move module 1, on its foam blocks, at least 8 inches from the dummy. Middle setting, three runs. Wand in for 15 seconds, wand out, dump. Join module 1 again and tick row 7 again.

| Run | Expect | Pass |
|---|---|---|
| Good path | Green 5.4 to 6.2 seconds after contact, under 100 volts left | Green every time within 7 seconds. Meter 2 under 9 millivolts (200 volts) |
| Pulled early | About 1,650 volts left from 12 kV. NO PATH | Never green. The volts left, from meter 2, lie between the last two voltages the display showed on the video, give or take 5 percent of the start voltage (600 volts from 12 kV) |
| Broken path | Lamp dark, NO PATH, charge still on the dummy | **Never green, not once** |

The display goes blank as soon as the current stops, so take its voltages from the video.

**If green ever shows with more than 1,000 volts left on the dummy (44 millivolts on meter 2), stop test 8 and send that video first.**

## 13. Turning readings into answers

`data-log.xlsx` does all of this with your own measured values.

| To get | Do this | Example |
|---|---|---|
| Dome voltage | Voltage meter volts x megohms in the string / 99.0, in kilovolts | 0.50 volt with 2,400 megohms is 12.1 kV |
| Belt current | Voltage meter volts x 10.1, in microamps | 0.99 volt is 10 microamps |
| Charge through the wand | Meter 1 millivolts x 0.050, in microcoulombs | 49 millivolts is 2.5 microcoulombs |
| Charge through the dump hook | Meter 2 millivolts, highest reading, x 0.0047, in microcoulombs | 520 millivolts is 2.4 microcoulombs |
| Share kept while waiting | (Share test 2 found after 5 seconds) to the power of (seconds from link up to contact + 0.5) / 5 | Test 2 keeps 0.90, contact at 2 seconds: 0.95 |
| Flashes to expect | (Charge through the wand - 0.0047 x volts that light the lamp) / charge per flash from test 3, + 1. Drop the fraction | 2.45 microcoulombs, 90 volts, 0.141 per flash: 15 |
| Volts left on the dummy | Meter 2 millivolts x 4,700 / picofarads of the dummy | 10 millivolts is 228 volts |
| Time constant | Gigaohms of modules 1 to 4 x picofarads of the dummy / 1,000 | 2.4 x 206 / 1,000 is 0.49 second |

These use meters with a 10 megohm input, and 50 and 4.7 microfarads. Meter 2 loses 10 percent in 5 seconds, so film it and take the highest reading.

## 14. What to send back

- `data-log.xlsx`, filled in, and photos of the paper sheets with the signatures
- All video, uncut, one file per run, named by test, voltage and run, such as `T4-12kV-2`
- Photos: the whole layout, both gaps with their gauges in, the wand, the lamp box, the light box, all meters
- Generator model number, make and model of each meter, and its stated accuracy
- Anything done differently from this page
- The bad runs too, with a note on what went wrong
