# Supplement: evidence behind the entry

Everything the entry needs is in its main files. This folder lets a reader check them.

| File | What it is |
|---|---|
| `evidence-register.xlsx` | Each main claim, how we know it, where the evidence is, and its weak point |
| `references.md` | 33 sources: what each one says, where, and what it does not show |
| `bench-test-log.xlsx` | Test steps with pass limits. **Blank: nothing has been tested** |
| `code/` | The calculations, with saved results in `code/results/` |

## Rerun the numbers

`python3 code/reproduce.py` rechecks the drain, lamp, plasma, fault and heater figures and some simple sums in a few seconds, and prints each beside the value in the entry. It needs numpy and scipy.

It does not rerun the first pulse. Add `--slow` to repeat two of those runs (a few minutes, needs `clang`). The script `code/first-jolt/runs_B.sh` repeats every program B case, the declared one included, and `runs_A.sh` every program A case. `averaging_window.py` needs the waveform files that `runs_B.sh` writes: run that first, then `python3 averaging_window.py ../results/first-jolt-B-rerun` from `code/first-jolt/`.

| Folder in `code/` | What it calculates |
|---|---|
| `circuit/` | The drain, lamp, green light, plasma, contact bounce, slow glove current, a spark speed estimate, and the crew's failure table |
| `first-jolt/` | The brief first pulse over the suit: two field programs, A and B |
| `fields/` | Electric fields, voltage along the resistors, surface margins |
| `thermal/` | Heater power |
| `mechanical/` | Solid model, clearances, mass, rod strength. The model needs cadquery |

## Three limits to know first

1. Nothing has been built or measured. Every result here is a calculation.
2. The two field programs share one simplified shape and one spark law. They check each other's code, not the model. Neither settles as its grid is refined.
3. The spark's speed is assumed. A published law for bare metal gives 0.26 to 1.2 ns by hand estimate (`circuit/spark_rise.py`). No source measures it for this gap.
