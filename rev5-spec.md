# Revision 5: an 850 mm wand, a one-rule procedure, and a way toward 30 seconds

Started 2026-12-29. Everything in `rev3-spec.md` and `rev4-spec.md` still holds unless this page says otherwise. Nothing has been built or measured. Every number is calculated, simulated or assumed.

Three parts:

1. **The wand**: 850 mm long with a 200 mm tip.
2. **The crew rule**: one rule on the cup, a voltmeter in the wand's grip as a backup to the light, and a table read out over the radio. **The wand never stays in the cup: other astronauts need it.**
3. **The time**: with the wand taken out and stowed every time, the whole job averages over 30 s. What helps, and by how much.

## 1. The wand

### Sizes that change (mm)

| Part | Revision 4 | Revision 5 | Why |
|---|---|---|---|
| overall length | 900 | 850 | shorter to carry and to aim |
| resistive-tip | 160, 25 stem | 200, 25 stem | a longer tip lowers the first pulse, which makes up for the shorter wand |
| rod-tube | 600 | 510 | |
| rod resistors | eight 100 and two 200 megohm | six 100 and three 200 megohm, still 1.2 gigaohm | nine bodies fit behind the tip. The 200s sit second to fourth from the grip |
| pad face, inside the rim | 420 | 370 | keeps the glove 280 mm outside the rim. With the pad left at 420 the field at the glove would be 1.02 MV/m, over our 1 MV/m line. At 370 it is 0.89, the same as revision 4 |
| centering-guide | 180 to the throat | 140 to the throat | the latch ridge must sit on the rod, not on the tip. The wall leans 17 degrees from the axis (14 before) |
| latch ridge, from the tip face | 223.5 | 214.5 | |
| black band, from the tip face | 446 to 476 | 397 to 427 | |
| press on the pad when latched | 3 | **4** | cold shrinkage uses up about 2 of it, and up to 3 |
| post, pad face to board | 188 | 238 | the cup stays the same uncut 24 inch tube |
| **pad-sleeve (new, LGC-114)** | none | 50 long, hollow, resistive skin | fills the longer post and moves the first post resistor away from the pad |

Not changed: cup tube, foam, collar, petals, end plate, board, post tube, pad, aiming cone, lamp box, grip, guard, lead, clip sleeve, circuit values. The path is still 2.4 gigaohm, so the slow drain, the lamp and the green light do not move.

### What it buys

1 ns average, 110 kV, mA. The highest run counts, because neither program settles as its grid gets finer.

| | Revision 4 | Revision 5 |
|---|---|---|
| **Peak into the palm, 0.3 ns spark, highest of 8 runs** | **0.29** (0.15 to 0.29) | **0.24** (0.12 to 0.24) |
| Over the suit, same spark | 0.06 to 0.17 | 0.07 to 0.16 |
| Into the palm, 0.17 ns spark | 0.41 to 0.66 | 0.32 to 0.56 |
| Over the suit, 0.17 ns spark | 0.19 to 0.52 | 0.16 to 0.63 |
| Into the palm, 0.085 ns spark | 1.7 to 2.9: **over the limit** | 1.4 to 2.5: **over the limit** |
| Into the palm, spark 2 mm in radius, 0.3 and 0.17 ns | 0.94 and 2.2 | 0.80 and **2.0: over the limit** |
| Into the palm, tip and pad of permittivity 3 | 0.65 | 0.61 |
| Published spark law, 1 mm gap, into the palm | 0.05 to 0.10 | 0.04 to 0.10 |

**The shorter wand is about as good as the longer one, not clearly better.** The highest palm figure is a little lower in every assumed spark case, by 5 to 17 percent, but the spread between grids and programs is bigger than that. Over the suit at 0.17 ns it is a little higher. The same two spark cases still go over 1.0 mA. Runs: `runs_A.sh`, `runs_B.sh` and `runs_law.sh` in `package-src/code/first-jolt/`, saved in `package-src/code/results/`.

### What it costs

| | Revision 4 | Revision 5 | Source |
|---|---|---|---|
| One 53 mm length of post at first contact | 51 to 82 kV | **46 to 71 kV** | `nose_step.py` |
| Post surface margin, clean | 2.2 (1.7 to 3.2) | **2.5 (2.0 to 3.6)** | `nose_step.py` |
| Time the post is over its 20 kV rating | 1.3 to 4.3 ms | 1.3 to 4.1 ms | `overvoltage_time.py` |
| One 53 mm rod part at first contact | 19 to 21 kV | **23 to 31 kV** | `nose_step.py` |
| Time a rod part is over its 15.8 kV rating | about 0.01 ms | **up to 0.18 ms** | `overvoltage_time.py` |
| Rod surface margin, clean | 7.8 (7.1 to 8.8) | 5.5 (4.7 to 7.1) | `nose_step.py` |
| Press left on the pad with the wand at 55 K | 0.8 to 1.1 of 3 | **1.4 to 1.8 of 4** | `cad/check.py` |
| 10 N sideways at the tip | bends 36 | bends 31 | `cad/check.py` |
| Force couple on the 25 mm tip stem from that | 96 N | 120 N | `cad/check.py` |
| Whole system with 20 percent growth | 17.8 kg | 17.7 kg | `cad/mass.py` |
| Parts with a long lead time (SM108032006FE) | 14 | 18 | `cad/partslist.py` |

**The cold press is fixed by pressing 4 mm instead of 3.** At 3 the 850 mm wand kept only 0.4 to 0.8 mm, and 5 percent of random draws fell under 0.5 with the cup heated (20 percent with the cup at 55 K too). At 4 almost none do (under 1 in 1,000): 2.1 in the middle and 1.3 for the worst 1 in 100 with the cup heated, 1.8 and 1.0 with it cold (`cold_press.py`, shrinkage and tolerances assumed). It needs no new part. The pad pushes back with about 9 N instead of 7 (estimate), well under the 24 N pull that opens the latch. The revision 4 figure was first written as 1.8, which counted only the tip.

### The sleeve or a shorter cup: both run, the sleeve stays

The pad comes 50 mm toward the mouth, so 50 mm of post has to be made up somehow. 24 matched pulse runs of the shorter cup are in `results/short-cup/`; the odds are in `sleeve-or-short.txt`.

| | With the pad sleeve (drawn) | Cut the cup tube 50 mm shorter |
|---|---|---|
| Palm current, same run by run | 1 | 0.97 (0.95 to 1.01) |
| Current over the suit | 1 | 1.04 (0.90 to 1.20) |
| Chance both stay under 1.0 mA: 0.3 ns, 0.17 ns, published law | 99, 69, 100% | 99, 69, 100% |
| Post, one 53 mm length | 46 to 71 kV, margin 2.0 at worst | 53 to 85 kV, margin 1.7 at worst |
| Chance the post margin stays over 1 if dust leaves 30 to 100% of the strength (a guess) | 87% | 79% |
| Rod, one 53 mm part | 23 to 31 kV, over its rating for up to 0.18 ms | 16 to 18 kV |
| Press left in the cold, pressed 4 | 2.1 (1.3 at the low end) | 2.2 (1.4) |
| New part | yes | no |
| Cup | same tube, foam and mounts as revision 4 | 50 mm shorter and lighter |

**The pulse does not decide it.** The post does: it is the most stressed part, at up to 3.6 times its rating with the sleeve and 4.2 without. If a better post part is found, the shorter cup is the simpler choice.

**Glove to spark is about 0.75 m, not 0.8.** The wand stands about 70 mm above the backpack, not 120.

## 2. The crew rule

**Primary, printed on the cup:**

> **Amber? Push until it clicks. Count six.** Not amber: use the other cup.
> **Green, and the meter says LOW: climb.**
> **Not green by ten: other wand, other cup.**
> **Still not green: stay, touch no metal, and call.**

Green comes at 3.6 to 4.3 s, and 7.7 s in the worst drifted case, so ten covers it. **The count of six is there for one fault**: a light that turns green by itself 1 s into the drain. Leaving at once would send a person up at 13.8 kV. By six the drain is over, with 470 V left in the worst drifted case. Five is not enough there: it leaves 1.2 to 1.3 kV, over our own 1.1 kV line.

### The voltmeter: in the grip, with its own contact check

The meter shows HIGH, LOW or NO PATH. It shows no kilovolts: on a drifted path they would read up to 2.3 times low. It has two jobs: it stops a climb on a green light that is wrong, and it stands in for a light that never comes. Random draws: every part fails with a chance between 1 in 10,000 and 1 in 100 per walk, and up to 20 percent of false greens also fool a meter in the same box. Those chances are guesses, so compare the rows with each other and do not quote the figures alone (`meter_backup.py`).

| Where the meter is | Climbs while charged, 1, 2 and 3 faults | Climbs while charged, per million walks | Held outside, per million walks | Single faults that still hold someone outside |
|---|---|---|---|---|
| No meter | 0, 6, 123 | 2 | 4,600 | hip eyelet, lander power, plasma over 200 nA |
| No meter, battery in each box | 0, 6, 141 | 2 | 2,300 | hip eyelet, plasma |
| **Cup, plain voltmeter** | **2**, 59, 771 | **1,300** | 3,300 | hip eyelet, lander power |
| Cup, with a contact check | 0, 6, 173 | 0.2 | 3,300 | hip eyelet, lander power |
| Same, battery in each box | 0, 6, 191 | 0.2 | 1,000 | hip eyelet |
| **Grip, with a contact check** | **0, 0, 16** | **under 0.1** | **1,000** | hip eyelet |
| Cup, field sensor that looks at the suit | 0, 10, 270 | 1.9 | 5,700 | hip eyelet, lander power, charged cloth |

- **A plain voltmeter makes it worse.** It works out the volts from the current through the wand. When the path breaks, the current stops and it reads zero, exactly like an empty suit. It must test the path itself and say NO PATH.
- **The grip beats the cup** because it shares nothing with the light, runs on its own battery, works at both cups and when the lander is dark, and can be checked indoors before every walk.
- **With the meter in the grip, a battery in each lamp box adds nothing.** Without a meter, it halves the number held outside.
- A field sensor is the only kind that sees an open path without touching. It also sees charge on the suit's cloth, so it holds drained people outside.
- Designed on paper since 2026-12-30 (`package-src/code/light-and-meter/`). Not yet known: its cold rating on the backpack, and what it does to the first pulse at the grip.
- **One contact check is not enough, for the light or the meter.** In the bench model of the Van de Graaff light box, a single check gave a false green in 14 of 60 broken-path runs. Two in a row gave none in 200.

**Backup, read out over the radio during that call. The crew does not memorize it.**

| What the crew sees or feels | What they are told |
|---|---|
| One box amber, the other not | Try the amber cup with each wand. Still no green: push at the other cup too and hold for ten. A cup drains without its light. |
| Both boxes dark | Push a wand into each cup anyway and hold for ten. Then stay until a box shows amber, push again, and wait for green. |
| Green before the push | That light is stuck. Do not trust that box. |
| No click, or the black band shows | Pull out, look at the tip and the mouth, push again straight. |
| Clicked, amber, no blink | No path, or nothing left to drain. Swap the wands between the cups. |
| Clicked, amber, the lamp blinked | Charge flowed. That does not prove the suit is safe. Swap the wands between the cups. |
| Green, but no lamp | Green is enough. Climb, and report the lamp. |
| The wand came out early | Push it back and hold for green. |
| **No green, but the meter fell from HIGH to LOW during a push** | The suit is drained and the light has failed. Climb, and report the light. |
| The meter was LOW from the start, or says NO PATH | That is not proof. Swap the wands between the cups. |
| Green, but the meter says HIGH or NO PATH | Do not climb. Other wand, other cup. |
| Green, and the meter is blank | Green is enough. Climb, and report the meter. |
| All four pairings tried, no green | Stay. Keep a wand in a cup. Flight control decides. |

**No row lets anyone climb without green or a meter that was seen to fall.** That is the change from the nine rows of revision 4, which cannot serve as the backup: every charged climb in the model comes from a row that says "count 15, then go" or "most likely drained, so climb".

Every combination of faults **without the meter**, suit returning at 110 kV (`crew_rule.py`). The first block uses the published fault list. The second adds the light that turns green by itself, which that list leaves out.

| Climbs while charged | 1 fault | 2 faults | 3 faults |
|---|---|---|---|
| **Published fault list**, cases | 22 | 216 | 1,248 |
| The nine rows of revision 4 | 0 | 10 | 143 |
| The rule, with or without the backup table | **0** | **0** | **0** |
| **With a light that turns green by itself**, cases | 24 | 255 | 1,582 |
| The nine rows of revision 4 | 0 | 16 | 270 |
| The rule without the count of six | **1** | 27 | 244 |
| **The rule with the count of six, with or without the backup table** | **0** | **6** | **123** |
| Same, every resistor path drifted to 5.5 gigaohm | 0 | 7 | 143 |

| Told to stay outside (published fault list) | 1 fault | 2 faults | 3 faults |
|---|---|---|---|
| The nine rows of revision 4 | 2 | 64 | 606 |
| The rule alone | 3 | 123 | 1,037 |
| The rule, then the backup table | 3 | 99 | 929 |
| Same, with a battery in each lamp box | 2 | 80 | 812 |

The price is more people told to wait. The single faults that still strand someone are an open connection at the hip eyelet, no lander power, and plasma over 200 nA. A battery in each box removes the second, and the meter in the grip removes the second and third.

**Better than the nine rows, but not zero.** The zeros on the published list follow from two things: nobody climbs without green, and that list has no false green after the push. So the whole rule rests on the green light. All six pairs that still go wrong are a false green together with a broken path. Green needs two separate checks to agree (low current, and a contact check). They are simulated, not built (section 4). How people behave under stress is not modeled.

## 3. The time

**The whole job averages 35 to 40 s with the count of six. In revision 4 it was 33 to 39.** With the Moon factor (1.4 to 1.7 times, as Apollo tasks ran) it is 50 to 58. Step times are our own estimates. Nobody has tried them. Reading the meter happens inside the count and is given no time of its own.

Three written answers from the organizers say the 30 s covers the discharge, which takes 4 s. **By that reading the entry is inside the limit.** A webinar speaker said it probably also covers connecting and disconnecting. This part is for that second reading.

Leaving the wand in the cup would have saved the most. It is out: the next astronaut needs the cup.

| The wand is pulled out and stowed every time | Average, s | Nine in ten under | Tries within 30 s | Average with the Moon factor |
|---|---|---|---|---|
| Revision 4, grip to stowed | 33 to 39 | 38 to 46 | 3 to 25% | 48 to 57 |
| With the count of six | 35 to 40 | 40 to 47 | 1 to 12% | 50 to 58 |
| A. And drawn through a slit, no flap | 31 to 37 | 37 to 44 | 8 to 38% | 45 to 53 |
| B. A, clock starts with the wand in the hand at the mark | 27 to 32 | 32 to 38 | 40 to 81% | 37 to 45 |
| C. A, clock stops when the wand is out of the cup, stowed after | 25 to 28 | 29 to 33 | 70 to 96% | 35 to 40 |
| **D. B and C together** | **20 to 23** | **23 to 27** | **99 to 100%** | **28 to 31** |

Each range is two shapes of curve through the same low, likely and high figures (`crew_time.py`). No step is assumed faster because the wand is shorter.

**So: if the 30 s covers everything from first grip to stowed, this design does not meet it.** It does if the clock runs from the mark to the wand being out of the cup, and on the Moon only about half the time. The slit saves 3 to 4 s and is the only hardware change left. The rest is a question for the organizers: when does the clock start and stop?

**A failed first try does not fit in 30 s.** The second try takes 45 to 54 s by itself. Its discharge is still 4 s.

## 4. Corrections, 2026-12-30

No size and no crew step changes. Five statements do.

**1. The foam now has limits: 0.2 to 0.6 S/m, with a permittivity of 2 or less.** A sample outside them is rejected. Current into the palm for the declared case with only the foam changed, one grid in each program (`foam_table.py`):

| Foam, S/m (permittivity 1.55) | 0.05 | 0.1 | 0.2 (design) | 0.3 | 0.4 | 0.6 | 1.0 |
|---|---|---|---|---|---|---|---|
| 0.3 ns spark, B / A, mA | 2.4 / not run | 0.97 / 0.73 | 0.24 / 0.16 | 0.09 / 0.06 | 0.08 / 0.09 | 0.16 / 0.20 | 0.40 / 0.52 |
| 0.17 ns spark, B, mA | not run | 2.3 | 0.56 | 0.26 | 0.25 | 0.55 | 1.3 |
| 0.085 ns spark, B, mA | not run | not run | 1.8 | 1.1 | 1.1 | 1.4 | 3.1 |

The best foam is stronger than ours, 0.3 to 0.4 S/m, but a permittivity of 3 undoes the gain. So by the maker's older plots the heavier stock grades (LS-20, LS-22) are worse than LS-18 with a 0.17 ns spark: 1.8 mA. If a vacuum shot reads over 1.0 mA, foam of 0.3 to 0.4 S/m is now the first change, before a longer tip.

**The maker's two data sheets disagree about LS-20.** The 2002 plots put it near 0.23 S/m with a permittivity of 3, outside our limits. The printed table in the newer sheet, worked back at 3 GHz, puts it at 0.37 S/m and 1.5, which would beat LS-18. The working is in `package-src/code/first-jolt/foam_maker.py`. It is our reading of two printed columns, and it is not safe: the same sum gives LS-22 a permittivity below zero, which is impossible.

| Foam at 3 GHz, by the printed table | S/m | Permittivity | Palm, 0.3 ns, mA | Palm, 0.17 ns | Palm, 0.085 ns |
|---|---|---|---|---|---|
| LS-18 | 0.26 | 1.41 | 0.15 | 0.38 | not run |
| LS-20 | 0.37 | 1.50 | 0.08 | 0.23 | 1.09 |

Program B, 0.5 mm grid. The declared figures keep the plots' LS-18, which is the worse of the two readings. Only a measured sheet settles it, so ask for samples of both grades.

A thin, strong sheet is no substitute. A 3.2 mm layer of LS-24 (about 2.3 S/m, permittivity 7.9) gives 4.9 mA lying on the cup wall and 0.9 held 16 mm off it. The home radio test looks for that difference.

**An option, not adopted: squeeze the same foam.** Press a 1 inch LS-18 sheet into the 3/4 inch space and its density rises by a third. If conductivity follows density, that gives about 0.27 S/m at a permittivity of about 1.73. The wand, the cup and the crew steps stay as they are; the cup gains a thin plastic sleeve that holds the foam. Into the palm, same grids in both columns (`results/foam/squeezed/`):

| Spark | Program, grids | LS-18 as designed, mA | Squeezed, mA |
|---|---|---|---|
| 0.3 ns | B, 0.5 to 0.18 mm | 0.19 to 0.24 | 0.09 to 0.11 |
| 0.3 ns | A, 0.25 and 0.18 | 0.12 to 0.16 | 0.05 to 0.06 |
| 0.17 ns | B, 0.5 to 0.18 mm | 0.46 to 0.56 | 0.25 to 0.29 |
| 0.17 ns | A, 0.25 and 0.18 | 0.32 to 0.49 | 0.23 to 0.29 |
| 0.085 ns | B, 0.5 mm | 1.83 | 1.41, still over the limit |

Nobody has measured what squeezing does to this foam. The radio test in the home tests is set up to show it. The sleeve is not in the field models.

**2. The peak with no averaging is stated: 2.6 to 3.8 mA into the palm.** It is over 1 mA for about 1 ns in all (`results/instrument-readings.txt`). The 1 ns average is unchanged at 0.24.

**3. Plasma figures are lower for a 2 square meter suit and now cover 12.** The old ones held the plasma current constant. A suit that goes negative repels electrons, so the current falls. In shade: under 100 V in average solar wind wake, up to 130 V in the lobes, 210 V in the average plasma sheet and 420 V in the worst; at 12 square meters up to 165, 180, 360 and 1,550 V. "19 s in wake plasma" becomes up to 13 s. "4 to 23 kV back in 30 s" with an insulating glove becomes 0.6 kV in average plasma and 10 kV in the worst (`results/charge-balance.txt`).

**4. A new risk, R23: the lander may not be able to shed the drained charge.** It needs 2.1 square meters of bare metal facing the Sun at 20 microamps per square meter, or 11 at 4. With a tenth of that the drain takes 7 to 8 s, with a hundredth over 30 s. In full shade the drain still takes 3 to 4 s, but suit and lander are both left 16 to 33 kV from their surroundings, a danger to anyone not joined to them.

**5. The green light and the voltmeter in the grip are designed on paper and simulated together, not built** (`package-src/code/light-and-meter/`). With a sound path and up to 190 nA of plasma current, green came by ten seconds in at least 99 percent of 1,000 draws a case (half of them by 4.1 to 5.9 s). The meter is slower: LOW by ten seconds in 99.5 percent with no plasma, 94 at 155 nA, 77 on a drifted path. From about 170 to 200 nA the light can be green while the meter still says HIGH: the rule is not to climb. Neither was wrong in any break or early lift if what stayed on the wand held under 120 pF. **At 150 pF or more a break fools both together, in more than nine draws in ten.** A broken-off lead stays under that by formula. A tear in the suit's own conducting layer might not. A suit under 150 pF seldom gets a green light.
