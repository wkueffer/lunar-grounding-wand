# What changed

The newest version is what `submission/` holds and what [centradiant.space/lunar/grounding](https://centradiant.space/lunar/grounding) shows. The entry closes January 15, 2027, and may change until then.

## 2026-12-31, revision 5, second correction

No size, no part and no crew step changes. A line by line check of the entry against its own programs and sources found statements that were wrong, too strong or incomplete.

- **The declared 0.24 mA is now called over the 0.2 mA target everywhere, as well as under the 1.0 mA limit.**
- **What a 2 GHz instrument would read is now stated: 1.3 to 2.3 mA into the palm, over the limit.** A test standard for equipment (IEC 61000-4-2) asks for at least that bandwidth. The declared figure is still the 1 ns average.
- **The fault claim now carries both of its conditions wherever it appears:** the light and the meter share no parts, and a break leaves under 120 pF on the wand. Past 150 pF, such as a torn suit conductor, both can read safe on a charged suit.
- The last blink of the lamp is a range, 2 to 3 s after contact with roughly 0.4 to 1.4 kV left, not one figure.
- With the rail in hand, 93 V in the strongest plasma sheet is for 2 square meters of suit. At 12 it is about 500 V, and the green light may never come.
- The electrical page now says that a green light and a meter reading LOW both come by ten seconds in 69 to 99 percent of tries, depending on plasma and drift, that suits under about 150 pF rarely get it, and that interference with the electronics is not analyzed.
- The insulator sources are described as they are: a conditioned sample and a slow test. A scratch halved the voltage that acrylic held.
- The first risk now quotes both of its figures: 2.5 mA for a fast spark, 8.6 for one that is also wide.
- The solid model in the entry was one step old: its tip ended 1 mm short of the drawings. It is exported again. The physical page says which parts are not modeled.
- Parts list and drawings: latch forces with the pad, the petal material, the guide's length, and notes that the lamp box circuit is not built and that the voltmeter is not drawn.
- `instrument_reading.py` prints the 2 GHz reading.

## 2026-12-30, revision 5, corrected

No size and no crew step changes. We found errors in our own text and one property that decides the result. [`rev5-spec.md`](rev5-spec.md) section 4 has the tables.

- **The foam now has limits: 0.2 to 0.6 S/m, with a permittivity of 2 or less.** Both field programs agree that the lining's conductivity sets the margin. The declared 0.24 mA into the palm becomes 0.7 to 1.0 at half our conductivity and under 0.1 at 0.3 to 0.4 S/m. The nearest lighter stock grade gives 1.1 mA, over the limit.
- **The maker's two data sheets disagree about its foams.** The older plots rule out the next heavier grade, LS-20. The newer printed table, as we read it (`first-jolt/foam_maker.py`), would make it better than ours: 0.08 mA into the palm, not 0.24. We keep the grade and the worse reading until a sheet is measured.
- **If a vacuum spark reads over the limit, stronger foam is now the first change, not a longer tip.** Squeezing the same foam by a quarter should be enough to cut the palm current to less than half for our assumed spark. It is an option, not part of this version, and nobody has measured it.
- **The peak with no averaging is now stated: 2.6 to 3.8 mA into the palm, over 1 mA for about 1 ns in all.** The declared 0.24 mA is still the 1 ns average.
- **Plasma figures corrected.** We had held the plasma current constant. A suit that goes negative repels electrons. In shade a 2 square meter suit settles at up to 420 V, not 450, and at 100 to 210 V in average conditions, not 95 to 410. With 12 square meters it can be 1,550 V. "19 s in wake plasma" is now up to 13 s, and "4 to 23 kV back in 30 s" is 0.6 to 10 kV.
- **New risk, R23: the lander has to shed the drained charge.** It needs 2 to 11 square meters of bare metal facing the Sun. In full shade it would swing 16 to 33 kV negative, a danger to a second person who touches it.
- Wear is now estimated: under 0.06 mm at the latch and petal edges after 32 insertions. We looked for published dust adhesion figures for our materials and found none.
- **The green light and the voltmeter in the grip now exist on paper**: schematics, parts and a simulation of both at once. Neither is built. Neither gave a wrong signal in any simulated break or early lift, as long as what stays on the wand holds under 120 pF. At 150 pF or more, one break fools both. A torn suit conductor could do that, and it is now listed under R21. The voltmeter shows HIGH, LOW or NO PATH, not kilovolts.
- Each astronaut wears about 2.1 kg, not 1.9: the voltmeters were left out of that figure. They were already in the total.
- New programs and saved runs: `code/charge-balance/`, `code/light-and-meter/`, `first-jolt/runs_foam.sh`, `results/foam/`. The electrical workbook has two new sheets, foam and charge balance.

## 2026-12-29, revision 5

A shorter wand, a simpler rule for the crew, and a second way to know the suit is drained. [`rev5-spec.md`](rev5-spec.md) lists every size.

- **The wand is 850 mm long, not 900, and its hollow tip is 200 mm, not 160.** The rod is 510 mm and holds nine resistors, with the same total resistance. The contact pad sits 370 mm inside the rim, not 420. The slow drain does not change: about 4 s.
- **Declared peak: 0.24 mA into the palm of the glove, under the 1.0 mA limit.** It was 0.29. The case is the same: our assumed 0.3 ns spark, averaged over 1 ns, the highest of 8 runs (0.12 to 0.24). A 0.17 ns spark gives up to 0.56.
- **It is still not shown for every spark.** A 0.085 ns spark gives up to 2.5 mA into the palm, and a 0.17 ns spark 2 mm in radius 2.0. The spark is assumed, so only a vacuum test can settle it.
- **One figure got worse.** With a 0.17 ns spark the current over the suit reads up to 0.63 mA. It was 0.52.
- **The crew rule is now: push until it clicks, count six, then climb only with a green light and a meter that says LOW.** It replaces "hold for green, or count 15 from the last blink". In our fault program, two faults together could make the old nine-row table send a charged person up the ladder. A new table replaces it, read out over the radio when the light never comes.
- **A voltmeter in the wand's grip backs up the green light,** with its own battery and its own check that the path is whole. In our fault program no single fault (of 30) and no pair (of 408) ends in a charged climb; 16 of 3,328 triples do. That holds only if light and meter share no part. **Neither is designed yet, and the meter is not in the first-pulse models.**
- **The press on the pad is now 4 mm, not 3.** Counting every part that shrinks in the cold, the old press kept only 0.8 to 1.1 mm at 55 K. The new one keeps 1.4 to 1.8.
- **The price is time.** The whole job averages 35 to 40 s, or 50 to 58 s at the pace of Apollo tasks on the Moon. It was 33 to 39 s. If the 30 s limit covers the whole job, this version misses it. The discharge itself takes about 4 s.
- The wand always comes out of the cup, so the next astronaut can use it.
- The post's resistors still run over their rating at contact: 2.3 to 3.6 times, for up to about 4 ms (it was 2.5 to 4).
- 58 lines of parts, 351 claims, 34 sources, 89 saved runs with the hand or the spark law.

## 2026-12-29, revision 4

The first design change since the entry went public: a longer tip on the same 900 mm wand.

- **The hollow resistive tip grows from 40 to 160 mm.** The rod is 120 mm shorter and holds ten resistors, not twelve, with the same total resistance. The cup, the crew steps and the slow drain do not change. [`rev4-spec.md`](rev4-spec.md) lists every size.
- **Declared peak: 0.29 mA into the palm of the glove, under the 1.0 mA limit.** It was 1.5. The case is the same: our assumed 0.3 ns spark, averaged over 1 ns, the highest of 8 runs (0.15 to 0.29). A 0.17 ns spark gives up to 0.66.
- **It is still not shown for every spark.** A 0.085 ns spark gives up to 2.9 mA into the palm, and a 0.17 ns spark 2 mm in radius 2.2. The spark is assumed, so only a vacuum test can settle it.
- **The price is the post.** The charge on the long tip lands on it at contact. One 53 mm resistor there sees 51 to 82 kV, 2.5 to 4 times its rating, for up to about 4 ms (it was 38 to 59 kV), and its surface margin falls from 3.0 to 2.2.
- The first pulse drops from a risk score of 16 to 12. The overload of the post's resistors rises to 12.
- **The whole job now reads 33 to 39 s on average, not "likely 27 s".** 27 s was the sum of the most likely time for each step, but slow steps lose more than fast ones save. The discharge itself still takes about 4 s. If the 30 s limit covers the whole job, this version misses it.
- Every first-pulse case was run again with the new tip. The field program B now checks its energy balance every fourth step, not every step. That does not touch the currents: test runs gave identical ones.
- 56 lines of parts, 351 claims, 34 sources, 87 saved runs with the hand or the spark law.

## 2026-12-28, third version

The declared peak goes up, because the organizers count current through the glove.

- **Declared peak: 1.5 mA into the palm of the glove, over the 1.0 mA limit.** It was 0.75 mA over the suit, without a hand on the grip. The case is the same: our assumed 0.3 ns spark, averaged over 1 ns, the highest of 8 runs (0.86 to 1.53). A published spark law for bare metal still gives at most 0.46 mA there. Only a spark measured in vacuum can show which is right.
- **A tip twice as long would help.** Six new runs with our assumed spark give 0.66 to 1.03 mA into the palm and 0.20 to 0.42 mA over the suit. The design has not changed yet.
- The first pulse is now the top risk (score 16). A new risk covers two crew who touch before both have drained: about 0.6 J at 110,000 volts, and only procedure prevents it.
- Documents 01, 08, 09, 10 and 11 and the form text say all this. 351 claims, 34 sources, 75 saved runs with the hand or the spark law.

## 2026-12-28, second version

The first pulse with a gloved hand on the grip, and with a published spark law in place of our assumed spark. Both field programs, 69 runs, all figures averaged over 1 ns.

- **The current into the palm goes over the 1.0 mA limit with our assumed 0.3 ns spark:** 0.86 to 1.5 mA, in 7 of 8 runs. Over the suit the same runs read 0.50 to 0.84 mA.
- **With the published law it stays under:** at most 0.27 mA over the suit and 0.46 mA into the palm, for a 1 mm gap at the top plasma speed. The two programs agree within about 20 percent over the suit. The law is for bare metal, and over 0.3 ns it still reads up to 1.2 and 2.5 mA.
- The declared peak stays at 0.75 mA. The law is supporting evidence, not a replacement.
- A tip twice as long cuts the suit current by 58 to 62 percent with the published law. It is the first change to make if a real spark is too fast. The design has not changed.
- Documents 01, 08, 09, 10 and 11 and the form text say all this. The dot chart in 08 made room for the new table. 348 claims, 34 sources.

## 2026-12-28

First public version.

- Declared first pulse: 0.75 mA, the highest of 10 runs, for an assumed 0.3 ns spark. A 0.17 ns spark reads 0.8 to 2.1 mA, over the 1.0 mA limit in 8 of 10 runs.
- 55 lines of parts, 10 drawing sheets, 342 claims with their evidence and weak points.

Known problem at that time: the 0.75 mA is the pulse over the whole suit, without a hand on the grip. The version above adds the hand.
