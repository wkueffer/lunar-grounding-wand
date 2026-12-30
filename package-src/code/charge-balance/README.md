# Charge balance of the suit and the lander

What the suit settles at with the wand seated, how fast it charges again once the wand is out, and what the lander needs so that it can take the drained charge. Calculated, not measured.

- `model.py`: current against voltage for a suit in NASA's lunar plasma environments (DSNE table 3.4.3-1). Electrons, ions, photoelectrons in sunlight, and secondary electrons (on and off).
- `suit.py`: settled voltage and recharge. `lander.py`, `lander2.py`: sunlit metal needed, and the drain when there is too little. `drain_time.py`: time to 100 V with this current. `extra.py`: rail, drifted path and a summary for the crew.
- `check.py`: comparisons. A shaded surface in 1 AU solar wind comes out at -17 to -21 V, against -22.6 in NASA-HDBK-4002B. Against the ground potentials in the DSNE it agrees within about 2.5 times in the lobes, sheet and wake, and reads far lower at the terminator and on the day side (-18 V, listed -200 and -500). At constant current it gives the same floors as the circuit model.
- `zsh run.sh` writes `../results/charge-balance.txt`.

**Read with care.** Collecting area is 2 or 12 square meters, both assumed for our suit. Ranges cover two ways electrons can be collected and two densities in the solar wind wake. The model does not reproduce a lander at +100 V, so that value is an input. Charge on insulating fabric is not in it.
