# Revision 5: an 850 mm wand, a one-rule procedure, and a way toward 30 seconds

Started 2026-12-29. **This is a drawing and a proposal, not the current entry.** The entry in `submission/` is revision 4 (900 mm). Everything in `rev3-spec.md` and `rev4-spec.md` still holds unless this page says otherwise. Nothing has been built or measured. Every number is calculated, simulated or assumed.

Three parts, and each can be taken without the others:

1. **The wand**: 850 mm long with a 200 mm tip. Drawn and checked in CAD.
2. **The crew rule**: one rule on the cup, and a table read out over the radio as the backup.
3. **The time**: two hardware changes that bring the average under 30 s on the ground. With a Moon factor it is still over. Not drawn.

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
| latch ridge, from the tip face | 223.5 | 213.5 | |
| black band, from the tip face | 446 to 476 | 396 to 426 | |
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
| Press left on the pad with the wand at 55 K, of 3 | 0.8 to 1.1 | **0.4 to 0.8** | `cad/check.py` |
| 10 N sideways at the tip | bends 36 | bends 31 | `cad/check.py` |
| Force couple on the 25 mm tip stem from that | 96 N | 120 N | `cad/check.py` |
| Whole system with 20 percent growth | 17.8 kg | 17.7 kg | `cad/mass.py` |
| Parts with a long lead time (SM108032006FE) | 14 | 18 | `cad/partslist.py` |

The press figure for revision 4 was first written as 1.8. That counted only the tip. The figures here count every part between the latch and the pad, with the cup at 55 K or heated to 233 K, and the shrinkage values are assumed. **0.4 mm is thin**: it is about one part tolerance. A deeper press or a glass-epoxy guide would win it back.

### A choice: the sleeve, or a shorter cup

The pad comes 50 mm toward the mouth, so 50 mm of post has to be made up somehow.

| | With the pad sleeve (drawn) | Cut the cup tube 50 mm shorter |
|---|---|---|
| New part | yes | no |
| Post, one 53 mm length | 46 to 71 kV, margin 2.0 at worst | 53 to 85 kV, margin 1.7 at worst |
| Rod, one 53 mm part | 23 to 31 kV, over its rating for up to 0.18 ms | 16 to 18 kV |
| Cup | same tube, foam and mounts as today | 50 mm shorter and lighter |

The sleeve shares the load more evenly, so the weakest margin goes from 1.7 to 2.0. The post is still the most stressed part, at up to 3.6 times its rating. **Every pulse run on this page has the sleeve in it.**

**Glove to spark is about 0.75 m, not 0.8.** The wand would stand about 70 mm above the backpack instead of 120.

## 2. The crew rule

**Primary, printed on the cup:**

> **Amber? Push until it clicks. Count six.** Not amber: use the other cup.
> **Green: climb.**
> **Not green by ten: other wand, other cup.**
> **Still not green: stay, touch no metal, and call.**

Green comes at 3.6 to 4.3 s, and 7.7 s in the worst drifted case, so ten covers it. **The count of six is there for one fault**: a light that turns green by itself 1 s into the drain. Leaving at once would send a person up at 13.8 kV. By six the drain is over, with 470 V left in the worst drifted case. Five is not enough there: it leaves 1.2 to 1.3 kV, over our own 1.1 kV line.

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
| All four pairings tried, no green | Stay. Keep a wand in a cup. Flight control decides. |

**No row lets anyone climb without green.** That is the change from today's nine rows, which cannot serve as the backup as written: every charged climb in the model comes from a row that says "count 15, then go" or "most likely drained, so climb".

Every combination of faults, suit returning at 110 kV (`crew_rule.py`). The first block uses the published fault list. The second adds the light that turns green by itself, which that list leaves out.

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

The price is more people told to wait. The single faults that still strand someone are an open connection at the hip eyelet, no lander power, and plasma over 200 nA. A battery in each box removes the second.

**Better than today's table, but not zero.** The zeros on the published list follow from two things: nobody climbs without green, and that list has no false green after the push. So the whole rule rests on the green light. All six pairs that still go wrong are a false green together with a broken path. Green needs two separate circuits to agree (low current, and a contact check), and neither is designed. How people behave under stress is not modeled.

## 3. The time

**Today's whole job averages 33 to 39 s**, or 48 to 57 s if everything takes 1.4 to 1.7 times as long on the Moon, as Apollo tasks did. Step times are our own estimates. Nobody has tried them.

Three written answers from the organizers say the 30 s covers the discharge, which takes 4 s. A webinar speaker said it probably also covers connecting and disconnecting. This part is for that second reading.

| | Average, s | Nine in ten under | Tries within 30 s | Average with the Moon factor |
|---|---|---|---|---|
| Today, grip to stowed | 33 to 39 | 38 to 46 | 3 to 25% | 48 to 57 |
| 1. Leave the wand in the cup | 27 to 31 | 31 to 35 | 40 to 82% | 38 to 44 |
| **2. And draw it through a slit, no flap** | **24 to 28** | **28 to 32** | **76 to 98%** | **34 to 39** |
| 3. Same, clock starts with the wand in the hand at the mark | 20 to 22 | 23 to 26 | about 100% | 26 to 30, with 51 to 85% within 30 s |

Each range is two shapes of curve through the same low, likely and high figures (`crew_time.py`). No step is assumed faster because the wand is shorter. The three proposals include the count of six. Halving the resistance as well saves only 1 to 2 s, because the count still holds, so it is not proposed.

**So: under 30 s on average on the ground, and not on the Moon if tasks there really take 1.4 to 1.7 times as long, unless the clock starts at the mark.**

### The two changes

1. **Slit sheath.** The flap becomes two overlapping lips. The wand pulls out through them in the same motion that brings it level.
2. **Let go at the hip, not at the cup.** After green: free hand on the rail, then the wand hand drops the grip and pulls a handle that opens the hip clip. The wand stays in the cup. No pull out, no stowing.

The crew then has five motions: draw, push, wait for green, hand on the rail, let go.

### Problems this has to answer

| Problem | Answer | Still open |
|---|---|---|
| Letting go before green would make an arc at the suit | The rule already says nothing moves before green | A guard on the handle, so it cannot be pulled by accident |
| The clip parts at the suit, and plasma can hold the suit at up to about 450 V through the wand | Rail first. With a hand on the rail the suit is held at 17 to 93 V when the clip parts | **Not modeled.** No program here has looked at a contact parting at the suit. It also needs the glove condition we already state |
| The loose metal jaw is joined to the lander through the wand. A charged partner who brushes it would take the arc at their suit | The jaw must close up inside an insulating hood when it lets go, and hang on a hook behind the cup | **Not modeled and not designed** |
| A wand left in a cup blocks it for the partner | Each person has their own cup. After a second try, the drained person pulls their wand back out | Adds a step in that case |
| The lead is 1.1 m and the cups are 1.1 m apart, so a second try cannot leave the first wand in | On a second try the first wand comes out and is stowed, as today | Slow, see below |
| On the next walk the wand must be clipped on outdoors | The walk-out check push already tests that joint. No green, no walk. The spare stays clipped on indoors, as today | Dust on the jaw |
| That wand now lives outside between walks, holding the dust petals open, and misses the indoor meter check | It sits in the heated cup with its tip covered, and the check push replaces the meter | The concept of operations promises about 2 minutes outside per walk. That line would have to go, and the dust test would have to cover it |
| Lips leave the wand less covered than a flap | Two overlapping lips | Dust through the slit |

**A failed first try does not fit in 30 s under any of these.** The second try takes 38 to 44 s by itself and 60 to 69 s with the first, on average. Its discharge is still 4 s. We found no way round this: the crew has to notice, pull out, stow, step across, draw and push again.

## To make this the entry

Not done on purpose, so the entry stays consistent with itself:

- the ten documents, the figures (`entry-src/canvas/`), `elec_work/`, `riskwork/`, the evidence register and `stale.py`
- the bill of materials: `cad/partslist.py` writes it into the entry folder. The 850 mm version is kept as `cad/out/bill-of-materials-850.xlsx`
- the website
