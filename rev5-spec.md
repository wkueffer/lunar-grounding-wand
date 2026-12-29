# Revision 5: an 850 mm wand, a one-rule procedure, and a way toward 30 seconds

Started 2026-12-29. **This is a drawing and a proposal, not the current entry.** The entry in `submission/` is revision 4 (900 mm). Everything in `rev3-spec.md` and `rev4-spec.md` still holds unless this page says otherwise. Nothing has been built or measured. Every number is calculated, simulated or assumed.

Walter Kueffer decided on 2026-12-29 that the 850 mm wand becomes the entry, and that **the wand never stays in the cup: other astronauts need it.** The entry documents are not changed yet.

Three parts, and each can be taken without the others:

1. **The wand**: 850 mm long with a 200 mm tip. Drawn and checked in CAD.
2. **The crew rule**: one rule on the cup, a voltmeter in the wand's grip as a backup to the light, and a table read out over the radio.
3. **The time**: with the wand taken out and stowed every time, the whole job is still over 30 s. What helps, and by how much.

**Do not run `package-src/build.sh` on this branch.** It would mix the 850 mm drawings into the 900 mm entry.

## 1. The wand

### Sizes that change (mm)

| Part | Revision 4 | Revision 5 | Why |
|---|---|---|---|
| overall length | 900 | 850 | shorter to carry and to aim |
| resistive-tip | 160, 25 stem | 200, 25 stem | a longer tip lowers the first pulse, which makes up for the shorter wand |
| rod-tube | 600 | 510 | |
| rod resistors | eight 100 and two 200 megohm | six 100 and three 200 megohm, still 1.2 gigaohm | nine bodies fit behind the tip. The 200s sit second to fourth from the grip |
| pad face, inside the rim | 420 | 370 | keeps the glove 280 mm outside the rim. With the pad left at 420 the field at the glove would be 1.02 MV/m, over our 1 MV/m line. At 370 it is 0.89, the same as today |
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
| Over the suit, 0.17 ns spark | 0.19 to 0.52 | 0.18 to 0.63 |
| Into the palm, 0.085 ns spark | 1.7 to 2.9: **over the limit** | 1.4 to 2.5: **over the limit** |
| Into the palm, spark 2 mm in radius, 0.3 and 0.17 ns | 0.94 and 2.2 | 0.80 and **2.0: over the limit** |
| Into the palm, tip and pad of permittivity 3 | 0.65 | 0.61 |
| Published spark law, 1 mm gap, into the palm | 0.05 to 0.10 | 0.05 to 0.10 |

**The shorter wand is about as good as the longer one, not clearly better.** The highest palm figure is a little lower in every assumed spark case, by 5 to 17 percent, but the spread between grids and programs is bigger than that. Over the suit at 0.17 ns it is a little higher. The same two spark cases still go over 1.0 mA. Runs: `runs_850.sh`, 31 runs, saved in `package-src/code/results/wand-850/`.

### What it costs

| | Revision 4 | Revision 5 | Source |
|---|---|---|---|
| One 53 mm length of post at first contact | 51 to 82 kV | **46 to 71 kV** | `nose_step.py` |
| Post surface margin, clean | 2.2 (1.7 to 3.2) | **2.5 (2.0 to 3.6)** | `nose_step.py` |
| Time the post is over its 20 kV rating | 1.3 to 4.3 ms | 1.3 to 4.1 ms | `overvoltage_time.py 850` |
| One 53 mm rod part at first contact | 19 to 21 kV | **23 to 31 kV** | `nose_step.py` |
| Time a rod part is over its 15.8 kV rating | about 0.01 ms | **up to 0.18 ms** | `overvoltage_time.py 850` |
| Rod surface margin, clean | 7.8 (7.1 to 8.8) | 5.5 (4.7 to 7.1) | `nose_step.py` |
| Press left on the pad with the wand at 55 K | 0.8 to 1.1 of 3 | **1.4 to 1.8 of 4** | `cad/check.py` |
| 10 N sideways at the tip | bends 36 | bends 31 | `cad/check.py` |
| Force couple on the 25 mm tip stem from that | 96 N | 120 N | `cad/check.py` |
| Whole system with 20 percent growth | 17.8 kg | 17.7 kg | `cad/mass.py` |
| Parts with a long lead time (SM108032006FE) | 14 | 18 | `cad/partslist.py` |

**The cold press is fixed by pressing 4 mm instead of 3.** At 3 the 850 mm wand kept only 0.4 to 0.8 mm, and 5 percent of random draws fell under 0.5 with the cup heated (20 percent with the cup at 55 K too). At 4 almost none do (under 1 in 1,000): 2.1 in the middle and 1.3 for the worst 1 in 100 with the cup heated, 1.8 and 1.0 with it cold (`cold_press.py`, shrinkage and tolerances assumed). It needs no new part. The pad pushes back with about 9 N instead of 7 (estimate), still well under the 26 N that opens the latch. The revision 4 figure was first written as 1.8, which counted only the tip.

### The sleeve or a shorter cup: both run, the sleeve stays

The pad comes 50 mm toward the mouth, so 50 mm of post has to be made up somehow. 24 matched pulse runs of the shorter cup are in `results/wand-850/first-pulse-short-cup/`; the odds are in `sleeve-or-short.txt`.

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
| Cup | same tube, foam and mounts as today | 50 mm shorter and lighter |

**The pulse does not decide it.** The post does: it is the most stressed part, at up to 3.6 times its rating with the sleeve and 4.2 without. If a better post part is found, the shorter cup is the simpler choice.

**Glove to spark is about 0.75 m, not 0.8.** The wand would stand about 70 mm above the backpack instead of 120.

## 2. The crew rule

**Primary, printed on the cup:**

> **Amber? Push until it clicks. Count six.** Not amber: use the other cup.
> **Green, and the meter says LOW: climb.**
> **Not green by ten: other wand, other cup.**
> **Still not green: stay, touch no metal, and call.**

Green comes at 3.6 to 4.3 s, and 7.7 s in the worst drifted case, so ten covers it. **The count of six is there for one fault**: a light that turns green by itself 1 s into the drain. Leaving at once would send a person up at 13.8 kV. By six the drain is over, with 470 V left in the worst drifted case. Five is not enough there: it leaves 1.2 to 1.3 kV, over our own 1.1 kV line.

### The voltmeter: in the grip, with its own contact check

The meter shows HIGH (over 1.1 kV) or LOW and the kilovolts, or NO PATH. It has two jobs: it stops a climb on a green light that is wrong, and it stands in for a light that never comes. Random draws: every part fails with a chance between 1 in 10,000 and 1 in 100 per walk, and up to 20 percent of false greens also fool a meter in the same box. Those chances are guesses, so compare the rows with each other and do not quote the figures alone (`meter_backup.py`).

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
- Not designed: the meter, its cold rating on the backpack, and what it does to the first pulse at the grip.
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

**No row lets anyone climb without green or a meter that was seen to fall.** That is the change from today's nine rows, which cannot serve as the backup as written: every charged climb in the model comes from a row that says "count 15, then go" or "most likely drained, so climb".

Every combination of faults **without the meter**, suit returning at 110 kV (`crew_rule.py`). The first block uses the published fault list. The second adds the light that turns green by itself, which that list leaves out.

| Climbs while charged | 1 fault | 2 faults | 3 faults |
|---|---|---|---|
| **Published fault list**, cases | 22 | 216 | 1,248 |
| Today's nine rows | 0 | 10 | 143 |
| The rule, with or without the backup table | **0** | **0** | **0** |
| **With a light that turns green by itself**, cases | 24 | 255 | 1,582 |
| Today's nine rows | 0 | 16 | 270 |
| The rule without the count of six | **1** | 27 | 244 |
| **The rule with the count of six, with or without the backup table** | **0** | **6** | **123** |
| Same, every resistor path drifted to 5.5 gigaohm | 0 | 7 | 143 |

| Told to stay outside (published fault list) | 1 fault | 2 faults | 3 faults |
|---|---|---|---|
| Today's nine rows | 2 | 64 | 606 |
| The rule alone | 3 | 123 | 1,037 |
| The rule, then the backup table | 3 | 99 | 929 |
| Same, with a battery in each lamp box | 2 | 80 | 812 |

The price is more people told to wait. The single faults that still strand someone are an open connection at the hip eyelet, no lander power, and plasma over 200 nA. A battery in each box removes the second, and the meter in the grip removes the second and third.

**Better than today's table, but not zero.** The zeros on the published list follow from two things: nobody climbs without green, and that list has no false green after the push. So the whole rule rests on the green light. All six pairs that still go wrong are a false green together with a broken path. Green needs two separate circuits to agree (low current, and a contact check), and neither is designed. How people behave under stress is not modeled.

## 3. The time

**The whole job averages 33 to 39 s today, and 35 to 40 s with the count of six.** With the Moon factor (1.4 to 1.7 times, as Apollo tasks ran) it is 50 to 58. Step times are our own estimates. Nobody has tried them. Reading the meter happens inside the count and is given no time of its own.

Three written answers from the organizers say the 30 s covers the discharge, which takes 4 s. **By that reading the entry is inside the limit.** A webinar speaker said it probably also covers connecting and disconnecting. This part is for that second reading.

Leaving the wand in the cup would have saved the most. It is out: the next astronaut needs the cup.

| The wand is pulled out and stowed every time | Average, s | Nine in ten under | Tries within 30 s | Average with the Moon factor |
|---|---|---|---|---|
| Today, grip to stowed | 33 to 39 | 38 to 46 | 3 to 25% | 48 to 57 |
| With the count of six | 35 to 40 | 40 to 47 | 1 to 12% | 50 to 58 |
| A. And drawn through a slit, no flap | 31 to 37 | 37 to 44 | 8 to 38% | 45 to 53 |
| B. A, clock starts with the wand in the hand at the mark | 27 to 32 | 32 to 38 | 40 to 81% | 37 to 45 |
| C. A, clock stops when the wand is out of the cup, stowed after | 25 to 28 | 29 to 33 | 70 to 96% | 35 to 40 |
| **D. B and C together** | **20 to 23** | **23 to 27** | **99 to 100%** | **28 to 31** |

Each range is two shapes of curve through the same low, likely and high figures (`crew_time.py`). No step is assumed faster because the wand is shorter.

**So: if the 30 s covers everything from first grip to stowed, this design does not meet it.** It does if the clock runs from the mark to the wand being out of the cup, and on the Moon only about half the time. The slit saves 3 to 4 s and is the only hardware change left. The rest is a question for the organizers: when does the clock start and stop?

**A failed first try does not fit in 30 s.** The second try takes 45 to 54 s by itself. Its discharge is still 4 s.

## To make this the entry

Not done on purpose, so the entry stays consistent with itself:

- the ten documents, the figures (`entry-src/canvas/`), `elec_work/`, `riskwork/`, the evidence register and `stale.py`
- the bill of materials: `cad/partslist.py` writes it into the entry folder. The 850 mm version is kept as `cad/out/bill-of-materials-850.xlsx`
- the website
