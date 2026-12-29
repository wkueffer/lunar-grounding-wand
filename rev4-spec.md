# Revision 4: the same wand with a longer tip

Started 2026-12-29. Everything in `rev3-spec.md`, with the corrections at its top, still holds unless this page says otherwise. Nothing has been built or measured. Every number is calculated, simulated or assumed.

**The change:** the hollow resistive tip grows from 40 to 160 mm. The wand stays 900 mm long, and the cup does not change.

**Why:** the first pulse is the open problem. Tip length is the strongest lever we found on it, and a longer tip costs no overall length.

## Sizes that change (mm)

| Part | Revision 3 | Revision 4 | Why |
|---|---|---|---|
| resistive-tip | 40 long, 8 stem | 160 long, 25 stem | 10 N sideways on the longer tip puts about 100 N on a 25 stem. On an 8 stem it would be 300 N |
| rod-tube | 720 long | 600 long | the tip takes the difference |
| rod resistors | twelve 100 megohm | eight 100 megohm and two 200 megohm, still 1.2 gigaohm | only ten bodies fit behind the longer tip. The 200s sit second and third from the grip |

The tip is still hollow, with 1 mm walls and no metal, and 0.1 to 10 megohm from end to end. That end to end figure is held, not scaled with length.

Not changed: overall length, grip, guard, latch ridge, black band, lead, clip sleeve, cup, foam, post, lamp, green light and crew steps. The path is still 2.4 gigaohm, so the slow drain, the lamp and the green light do not move.

## What it costs

| | Revision 3 | Revision 4 | Source |
|---|---|---|---|
| One 53 mm length of post at first contact | 38 to 59 kV | **51 to 82 kV** | `nose_step.py` |
| Same, against its 20 kV rating | 2 to 3 times | **2.5 to 4 times, for up to about 4 ms** | `overvoltage_time.py` |
| Post surface margin, clean | 3.0 (2.4 to 4.3) | **2.2 (1.7 to 3.2)** | `nose_step.py` |
| One 53 mm rod part at first contact | 31 to 43 kV | 19 to 21 kV, back under its 15.8 kV rating within about 0.01 ms | same two |
| Rod surface margin, clean | 3.9 (3.3 to 5.2) | 7.8 (7.1 to 8.8) | `nose_step.py` |
| Press on the pad at 55 K | 3 | 1.8. The longer plastic tip shrinks 1.2 more than the rod | `cad/check.py` |
| 10 N sideways at the tip | bends 33 | bends 36 | `cad/check.py` |
| Parts with a long lead time | 6 | 14 of SM108032006FE | `cad/partslist.py` |

**The post is now the most stressed part.** Before contact the whole tip is charged, and at contact that charge lands on the top of the post. In a published test of a related part the weakest failed at 3.2 times its rating. That was in liquid argon, not vacuum. More capacitance along the post would help: at the highest value tried the margin is 3.2. That is not in this revision.

Old and new ladder figures for time over rating are not like for like: the old ones left out the charge on the tip. With it, revision 3 gives 0.3 ms on the rod and 2.6 ms on the post.
