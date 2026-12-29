# What changed

The newest version is what `submission/` holds and what [centradiant.space/lunar/grounding](https://centradiant.space/lunar/grounding) shows. The entry closes January 15, 2027, and may change until then.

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
