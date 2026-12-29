# Revision 5: an 850 mm wand, a one-rule procedure, and a way toward 30 seconds

Started 2026-12-29. **This is a drawing and a proposal, not the current entry.** The entry in `submission/` is revision 4 (900 mm). Everything in `rev3-spec.md` and `rev4-spec.md` still holds unless this page says otherwise. Nothing has been built or measured. Every number is calculated, simulated or assumed.

Three parts, and each can be taken without the others:

1. **The wand**: 850 mm long with a 200 mm tip. Drawn and checked in CAD.
2. **The crew rule**: one rule on the cup, and a table read out over the radio as the backup.
3. **The time**: two hardware changes that bring the average under 30 s. Not drawn.

## 1. The wand

### Sizes that change (mm)

| Part | Revision 4 | Revision 5 | Why |
|---|---|---|---|
| overall length | 900 | 850 | shorter to carry and to aim |
| resistive-tip | 160, 25 stem | 200, 25 stem | a longer tip lowers the first pulse, which pays for the shorter wand |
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

PULSE_TABLE

### What it costs

| | Revision 4 | Revision 5 | Source |
|---|---|---|---|
| One 53 mm length of post at first contact | 51 to 82 kV | **46 to 71 kV** | `nose_step.py` |
| Post surface margin, clean | 2.2 (1.7 to 3.2) | **2.5 (2.0 to 3.6)** | `nose_step.py` |
| Time the post is over its 20 kV rating | 1.3 to 4.3 ms | 1.3 to 4.1 ms | `overvoltage_time.py 850` |
| One 53 mm rod part at first contact | 19 to 21 kV | **23 to 31 kV** | `nose_step.py` |
| Time a rod part is over its 15.8 kV rating | about 0.01 ms | **up to 0.18 ms** | `overvoltage_time.py 850` |
| Rod surface margin, clean | 7.8 (7.1 to 8.8) | 5.5 (4.7 to 7.1) | `nose_step.py` |
| Press on the pad at 55 K, of 3 | 1.8 | 1.5 | `cad/check.py` |
| 10 N sideways at the tip | bends 36 | bends 31 | `cad/check.py` |
| Force couple on the 25 mm tip stem from that | 96 N | 120 N | `cad/check.py` |
| Whole system with 20 percent growth | 17.8 kg | 17.7 kg | `cad/mass.py` |
| Parts with a long lead time (SM108032006FE) | 14 | 18 | `cad/partslist.py` |

**The sleeve is a trade.** Without it the post would take 53 to 85 kV and the rod 16 to 18. With it the load is shared more evenly, and the weakest margin goes from 1.7 to 2.0. The post is still the most stressed part, at up to 3.6 times its rating.

**Glove to spark is about 0.75 m, not 0.8.** The wand would stand about 70 mm above the backpack instead of 120.

## 2. The crew rule

**Primary, printed on the cup:**

> **Amber? Push until it clicks.** Not amber: use the other cup.
> **Green: climb.**
> **No green by a count of ten: other wand, other cup.**
> **Still no green: stay, touch no metal, and call.**

Green comes at 3.6 to 4.3 s, and 7.7 s in the worst drifted case, so a count of ten covers it.

**Backup, read out over the radio during that call. The crew does not memorize it.**

| What the crew sees or feels | What they are told |
|---|---|
| One box amber, the other not | Use only the amber cup, with each wand in turn. |
| Both boxes dark | Push a wand into a cup anyway and hold for ten. A cup drains without its light. Then stay until a box shows amber, push again, and wait for green. |
| Green before the push | That light is stuck. Do not trust that box. |
| No click, or the black band shows | Pull out, look at the tip and the mouth, push again straight. |
| Clicked, amber, no blink | No path, or nothing left to drain. Swap the wands between the cups. |
| Clicked, amber, the lamp blinked | Charge flowed. That does not prove the suit is safe. Swap the wands between the cups. |
| Green, but no lamp | Green is enough. Climb, and report the lamp. |
| The wand came out early | Push it back and hold for green. |
| All four pairings tried, no green | Stay. Keep a wand in a cup. Flight control decides. |

**No row lets anyone climb without green.** That is the change from today's nine rows, which cannot serve as the backup as written: every charged climb in the model comes from a row that says "count 15, then go" or "most likely drained, so climb".

Every combination of faults, suit returning at 110 kV (`crew_rule.py`):

| | Climbs while charged: 1 fault | 2 faults | 3 faults | Told to stay: 1 fault | 2 faults | 3 faults |
|---|---|---|---|---|---|---|
| Cases | 22 | 216 | 1,248 | 22 | 216 | 1,248 |
| Today's nine rows | 0 | **10** | **143** | 2 | 64 | 606 |
| The rule alone | 0 | 0 | 0 | 3 | 123 | 1,037 |
| **The rule, then the backup table** | **0** | **0** | **0** | 3 | 99 | 929 |
| Same, with a battery in each lamp box | 0 | 0 | 0 | 2 | 80 | 812 |

The price is more people told to wait. The single faults that still strand someone are an open connection at the hip eyelet, no lander power, and plasma over 200 nA. A battery in each box removes the second.

**What the zeros mean.** They follow from two things: nobody climbs without green, and the model takes green as a true reading. So the whole rule rests on the green light. If the light turned green by itself after the amber look, it would send a charged person up, under today's table too. Green needs two separate circuits to agree (low current, and a contact check), and neither is designed. How people behave under stress is not modeled.

## 3. The time

**Today's whole job averages 33 to 39 s**, or 48 to 57 s if everything takes 1.4 to 1.7 times as long on the Moon, as Apollo tasks did. Step times are our own estimates. Nobody has tried them.

Three written answers from the organizers say the 30 s covers the discharge, which takes 4 s. A webinar speaker said it probably also covers connecting and disconnecting. This part is for that second reading.

| | Average, s | Nine in ten under | Tries within 30 s | Average with the Moon factor |
|---|---|---|---|---|
| Today, grip to stowed | 33 to 39 | 38 to 46 | 3 to 25% | 48 to 57 |
| 1. Leave the wand in the cup | 26 to 30 | 30 to 34 | 55 to 92% | 37 to 42 |
| **2. And draw it through a slit, no flap** | **23 to 26** | **26 to 31** | **85 to 99%** | **32 to 37** |
| 3. Same, clock starts with the wand in the hand at the mark | 18 to 21 | 21 to 25 | about 100% | 25 to 29 |

Each range is two shapes of curve through the same low, likely and high figures (`crew_time.py`). No step is assumed faster because the wand is shorter. Halving the resistance as well saves only 1 to 2 s, so it is not proposed.

### The two changes

1. **Slit sheath.** The flap becomes two overlapping lips. The wand pulls out through them in the same motion that brings it level.
2. **Let go at the hip, not at the cup.** After green: free hand on the rail, then the wand hand drops the grip and pulls a handle that opens the hip clip. The wand stays in the cup. No pull out, no stowing.

The crew then has five motions: draw, push, wait for green, hand on the rail, let go.

### Problems this has to answer

| Problem | Answer | Still open |
|---|---|---|
| Letting go before green would make an arc at the suit | The rule already says nothing moves before green | A guard on the handle, so it cannot be pulled by accident |
| The clip parts at the suit, and plasma can hold the suit at up to about 450 V through the wand | Rail first. With a hand on the rail the suit is held at 17 to 93 V when the clip parts | Needs the glove condition we already state |
| The loose metal jaw is joined to the lander through the wand. A charged partner who brushes it would take the arc at their suit | The jaw must close up inside an insulating hood when it lets go, and hang on a hook behind the cup | Not designed |
| A wand left in a cup blocks it for the partner | Each person has their own cup. After a second try, the drained person pulls their wand back out | Adds a step in that case |
| The lead is 1.1 m and the cups are 1.1 m apart, so a second try cannot leave the first wand in | On a second try the first wand comes out and is stowed, as today | Slow, see below |
| On the next walk the wand must be clipped on outdoors | The walk-out check push already tests that joint. No green, no walk. The spare stays clipped on indoors, as today | Dust on the jaw |

**A failed first try does not fit in 30 s under any of these.** The second try takes 36 to 43 s by itself and 59 to 67 s with the first, on average. Its discharge is still 4 s. We found no way round this: the crew has to notice, pull out, stow, step across, draw and push again.

## To make this the entry

Not done on purpose, so the entry stays consistent with itself:

- the ten documents, the figures (`entry-src/canvas/`), `elec_work/`, `riskwork/`, the evidence register and `stale.py`
- the bill of materials: `cad/partslist.py` writes it into the entry folder. The 850 mm version is kept as `cad/out/bill-of-materials-850.xlsx`
- the website
