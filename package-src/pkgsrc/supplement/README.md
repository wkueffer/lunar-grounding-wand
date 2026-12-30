# Supplement: evidence behind the entry

Everything the entry needs is in its main files. This folder lets a reader check them.

| File | What it is |
|---|---|
| `evidence-register.xlsx` | Each main claim, how we know it, where the evidence is, and its weak point |
| `references.md` | 34 sources: what each one says, where, and what it does not show |
| `bench-test-log.xlsx` | Test steps with pass limits. **Blank: nothing has been tested** |
| `code/` | The calculations, with saved results in `code/results/` |

## Rerun the numbers

`python3 code/reproduce.py` rechecks the drain, lamp, plasma, fault and heater figures and some simple sums in a few seconds, and prints each beside the value in the entry. It needs numpy and scipy.

It does not rerun the first pulse. Add `--slow` to repeat two of those runs (a few minutes, needs `clang`). The script `code/first-jolt/runs_B.sh` repeats every program B case without a hand, and `runs_A.sh` every program A case. `runs_law.sh` repeats the runs with a gloved hand on the grip, the declared one included, and with the published spark law in both programs (an hour or more), and `law_table.py` prints the saved ones as a table. `runs_foam.sh` changes the foam's conductivity and permittivity (`foam_table.py` prints the saved runs). `averaging_window.py` needs the waveform files that `runs_B.sh` writes: run that first, then `python3 averaging_window.py ../results/first-jolt-B-rerun` from `code/first-jolt/`.

| Folder in `code/` | What it calculates |
|---|---|
| `circuit/` | The drain, lamp, green light, plasma, contact bounce, slow glove current, a spark speed estimate, and the crew's failure table |
| `light-and-meter/` | The green light and the voltmeter in the grip: schematics, parts, and both simulated together |
| `charge-balance/` | Where the suit settles in plasma, how fast it charges again, and the sunlit metal the lander needs |
| `first-jolt/` | The brief first pulse, over the suit and into the palm: two field programs, A and B |
| `fields/` | Electric fields, voltage along the resistors, surface margins |
| `thermal/` | Heater power |
| `mechanical/` | Solid model, clearances, mass, rod strength. The model needs cadquery |

## Three limits to know first

1. Nothing has been built or measured. Every result here is a calculation.
2. The two field programs share one simplified shape and one spark law. They check each other's code, not the model. Neither settles as its grid is refined.
3. The spark's speed is assumed. With a published law for bare metal in its place, both programs give at most 0.05 mA over the suit and 0.10 mA into the palm at a 1 mm gap. No source measures the spark for this tip.
