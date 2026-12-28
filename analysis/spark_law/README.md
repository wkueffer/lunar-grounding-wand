# Published spark law, first trial (2026-12-28)

Trial only, not used in the entry. Program B, 0.5 mm grid (the coarsest), catalog capacitance, single runs, 70 ns.

- `runs/` holds five spark speeds (tau 0.03 to 0.33 ns) with the channel current saved. To save it, add `isp=Isp` to the `np.savez` line of `package-src/code/first-jolt/jolt_solver2.py`.
- `shortcut_check.py` predicts the current over the suit for one spark from a run of a faster one, and compares it with the direct run. It agrees within 1 percent when the time constant is 6 or 10 ns (3 ns fails).
- `law_sweep.py` puts the law (equations 4.4 and 4.5) through that shortcut. For gaps of 2 to 10 mm and a pointed cathode it reads 0.10 mA or less over 1 ns and 0.38 or less over 0.3 ns. Values under 0.02 mA are not reliable: the two reference runs disagree there.
