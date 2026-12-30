# The green light and the voltmeter in the grip

Two circuits, designed on paper with parts chosen, and simulated together. **Neither is built.** The drain needs neither of them.

| File | What it is |
|---|---|
| `circuit1-green-light.svg`, `circuit2-grip-meter.svg` | Schematics (`python3 draw.py` redraws them) |
| `parts.csv` | Parts for two cups and four grips. "sourced" means the maker's data sheet was opened |
| `sim.py`, `common.py` | Both circuits running at once on one suit, wand and cup. `./run.sh` runs every case and writes `results.txt` (a few minutes). `python3 sim.py normal` runs one |
| `design.md` | How each circuit was worked out: errors, times, and what each part failure does |
| `loose_lead.py` | How much capacitance a broken-off lead can have (`../results/light-and-meter-loose-lead.txt`) |
| `compare.py` | The meter listening to the cup, against using only its own check (`../results/light-and-meter-listening.txt`) |
| `cap.py` | How much capacitance the meter adds near the hand (`../results/light-and-meter-capacitance.txt`) |
| `../results/light-and-meter.txt` | The saved run |

## How each one works

**Green light, on the cup, lander power.** One 100 kilohm resistor carries all the path current to the lander. When the current is under 200 nA for about 1 s, the box puts two 40 V steps on the path. A suit takes 6 to 10 nanocoulombs from each step, and the current dies away with a time constant of about half a second. A broken wand takes almost none. A plain leak takes a current that never dies away. The box turns green only if both steps fit a capacitance of 150 to 650 pF behind 1.7 to 7.5 gigaohms.

**Voltmeter, inside each grip, own cells.** The same idea at the other end of the wand, with its own 100 kilohm resistor, its own 14.4 V step and its own two lithium cells. If the cup is already sending its steps, the meter listens to those and sends none. Red is HIGH, amber is NO PATH, green is LOW. LOW needs a good path check *after* the current has fallen, because a wire that breaks in the middle of a drain also makes the current fall.

## What the simulation shows

Random draws of every part, the suit (180 to 260 pF), the start voltage (100 to 120 kV), noise and movement: 1,000 or 2,000 a case.

| Case | Green by 10 s | LOW by 10 s | Both by 10 s | Wrong: green, LOW, both together |
|---|---|---|---|---|
| Sound path, no plasma current | 100% | 99.5% | 99.5% | 0, 0, 0 |
| Sound path, 155 nA of plasma current | 100% | 94.4% | 94.4% | 0, 0, 0 |
| Sound path, 190 nA | 99.4% | 69% | 68.9% | 0, 0, 0 |
| Sound path, 210 nA | 0.3% | 0.1% | 0.1% | 0, 0, 0 |
| Path drifted to 5.5 gigaohm | 99.4% | 76.7% | 76.2% | 0, 0, 0 |
| Suit of 100 pF | 3.9% | 19.9% | 3.6% | 0, 0, 0 |
| Cup box without power | 0% | 97.9% | 0% | 0, 0, 0 |
| Meter without power | 100% | 0% | 0% | 0, 0, 0 |
| Rod open from the start | 0% | 0% | 0% | 0, 0, 0 |
| Eyelet open, 60 to 120 pF left on the wand side | 0% | 0% | 0% | 0, 0, 0 |
| Eyelet breaks during the drain, 60 to 120 pF | 0% | 0% | 0% | 0, 0, 0 |
| Wand lifted at 3 s | 0% | 0% | 0% | 0, 0, 0 |
| Contact bounces | 99.9% | 99.7% | 99.6% | 0, 0, 0 |
| Open path and a leak at the cup | 1.7% | 0% | 0% | 1.8%, 0, 0 |
| Eyelet open, 120 to 150 pF | 0.6% | 3.2% | 0.5% | 1.1%, 5.2%, 0.9% |
| Eyelet open, 150 to 200 pF | 91.5% | 94.1% | 90.8% | 93.6%, 95.4%, 92.9% |

Zero in 1,000 draws means under 0.3 percent, zero in 2,000 under 0.15.

## Limits

1. **One kind of break can fool both.** If what stays joined to the wand after a break holds 150 pF or more, it looks like a suit. Under 120 pF it never did. The lead alone stays under that by formula, 59 to 95 pF, unless its whole length is wrapped in lander metal, 95 to 134 (`loose_lead.py`). A tear that splits the suit's own conducting layer could leave a piece that large on the wand's side. Nothing here would see it.
2. A suit under about 150 pF rarely turns the light green. The crew would have to stay.
3. The meter is slower than the light: in 155 nA of plasma it is not yet LOW by ten seconds in 1 push of 18, on a drifted path in 1 of 4. The rule then sends the crew to the other wand and cup. That is safe and costs time. Waiting for twenty seconds instead would save most of those second tries. It is not part of this version.
4. Above about 200 nA of plasma current neither shows. That is safe, and it also leaves the crew waiting.
5. The two share no part and no power, but they use the same type of controller and the same arithmetic. One design mistake could be in both.
6. Open part choices: some regulators, switches, the photodiode and the cell heater. Several parts are at their cold limit at 233 K, and radiation is not studied.
7. The meter is not in the field models of the first pulse. It adds 1 to 3 pF if it sits behind the hand, and 7 to 9 pF under it, so it goes behind.
