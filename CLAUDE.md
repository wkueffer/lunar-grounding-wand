# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

The paper entry for NASA's Lunar Grounding Challenge: a resistive wand pushed into a foam-lined metal cup to drain a spacesuit charged to 110 kV before the astronaut touches the lander. The repo holds the simulations, the CAD, and the source of the submitted documents. Nothing has been built or measured, so every number is calculated, simulated, cited or assumed.

This repo is public (github.com/wkueffer/lunar-grounding-wand). `.gitignore` lists what stays on the owner's computer: older studies, review notes, and the contest's own text, which holds private meeting links. Paths marked (local) below are not in the public copy.

## Where numbers come from

`rev3-spec.md` is the frozen design: part names, sizes, circuit values, crew steps, allowed claims. Its own rule: do not change a number there; compute a missing one, tag it, and report it.

Nothing reads the spec automatically. Its values are copied by hand into `cad/params.py` (all CAD dimensions), `entry-src/canvas/r3.py` and `stepsdata.py` (figures), the defaults of `sim()` in `analysis/drain_split.py`, the environment variables in the solver run scripts, and the document text. A design change has to be made in each.

The entry was corrected after the freeze and differs from the spec in places. The corrections are also listed at the top of the spec. The differences include:

| | Spec | Entry (newer) |
|---|---|---|
| Declared first-jolt peak | 0.43 mA, over the suit | 0.24 mA into the palm, the highest of 8 runs with a hand (revision 5, 850 mm wand, 200 mm tip) |
| Wand, tip and rod | 900 mm, 40 mm tip, 720 mm rod, twelve resistors | 850 mm, 200 mm tip, 510 mm rod, nine resistors, pad 370 mm deep: `rev5-spec.md` |
| Crew rule | hold for green, or count 15 from the last blink | count six, then green and a meter in the grip that says LOW: `rev5-spec.md` section 2 |
| Latch, click and release force | about 15 N and 33 N | about 24 N and 24 N |
| Foam | LS-18, no limits | accepted only at 0.2 to 0.6 S/m and a permittivity of 2 or less: `rev5-spec.md` section 4 |
| Plasma | a floor of 95 to 450 V | up to 420 V for 2 square meters of shaded suit, 1,550 V for 12: `charge-balance/` |
| Fault walk | 21 single faults, 196 pairs (`procedure_check.py`) | 30 single faults, 408 pairs, 3,328 triples, with the meter (`meter_backup.py`) |

Section 7 of the spec has the writing rules and the list of claims never to make. Read it before editing any entry text.

## Commands

Two interpreters. `cad/build.py` and everything that loads it need the venv (Python 3.12, cadquery). The rest runs on Homebrew `python3` with numpy, scipy, matplotlib, openpyxl and Pillow. Also needed: Google Chrome, poppler, `rsvg-convert`, and `clang` (the field solvers compile their own C kernels).

There is no test framework or linter. The checks are scripts that print results; `check.py` and `reload_check.py` exit 1 on failure.

CAD, run from `cad/` (`check.py` and `drawings.py` use relative paths):

```sh
../.venv/bin/python build.py            # STEP, STL, volumes.json into out/ (16 s)
../.venv/bin/python mass.py             # out/mass.txt, from volumes.json
../.venv/bin/python check.py            # clearances, hole alignment, latch, strength (1 min)
../.venv/bin/python reload_check.py     # re-reads every exported file (9 s)
../.venv/bin/python drawings.py 3       # out/drawings.pdf, plus sheet3.png ("all" for every sheet)
../.venv/bin/python partslist.py        # parts list, order CSVs, and the entry's bill of materials
../.venv/bin/python testlog.py          # bench test log workbook
../.venv/bin/python check_workbooks.py  # recalculates all three workbooks; read only
```

Loading `build.py` re-exports every part file, and `check.py` and `drawings.py` both load it. Do not run these at the same time in one folder.

Analysis, run from `analysis/` (scripts import each other by name and use relative `out/` paths):

```sh
python3 procedure_check.py              # (local, copy in package-src/code/circuit) walks the earlier nine-row failure table through every fault pair (instant). crew_rule.py and meter_backup.py there walk the current rule
python3 green3.py                       # (local, copy in package-src/code/circuit) when the green light comes on, per case (15 s)
python3 -c "from drain_split import sim; r=sim(); print(r['t100'], r['flashes'])"   # 4.0 s, 149 flashes
```

Entry documents:

```sh
zsh entry-src/build.sh                          # full rebuild, overwrites entry-src/entry/
python3 entry_pdf.py entry-src/entry conops:2   # one HTML to PDF, then the contest format checks
```

`entry_pdf.py` takes `name:maxpages`. `concept` and `electrical` are built with a limit of 6 because the contest allows 5 pages plus references, and page 6 is references only.

## How the pieces connect

**First jolt (`analysis/`).** The key open question is the current in the first nanoseconds, so two separately written field solvers check each other. A is `jolt_solver1.py` (on `blind_rebuild.py` and `shielded_cup.py`). B is `solver2/jolt_solver2.py` (on `cup_rebuild.py`). Geometry and materials are mostly set through environment variables, not arguments; `jolt_final.sh` and `solver2/fin.sh` are examples. A full set of runs takes an hour or more.

The entry reads the final runs from `analysis/out/run3A/` and `run3B/`, one `<tag>_<spark>.txt` per run (B also saves `.npz` waveforms). `collect_jolt.py` parses them, with an identical copy at `entry-src/collect.py`. `elec_work/data.py` asserts that the runs present match `elec_work/jolt_order.txt` exactly, so a missing or extra run stops the entry build.

Those runs come from `package-src/code/first-jolt/runs_A.sh` and `runs_B.sh` (`OUT=<folder> JOBS=<n>`; copy the results into the two folders by hand). Use the solver copies beside them: the ones in `analysis/` lack options the final runs used (`AFTER` in A; `WX`, `CLIPER` and `SNAPR0` in B). Follow every run for at least 70 ns: the pulse peaks near 30 ns, and runs stopped at 25 ns read low.

**Hand and spark law runs.** `package-src/code/first-jolt/runs_law.sh` puts a gloved hand on the grip and swaps the assumed spark for a published law. The results the entry uses are the `.txt` files in `package-src/code/results/spark-law/`; `law_table.py` reads them, and `elec_work/data.py` and `reproduce.py` import it. Program A's spark is three grid cells wide, so its two coarsest `s3` runs model a wider spark and are reported apart.

**Light and meter.** `package-src/code/light-and-meter/` holds both circuits: schematics (`draw.py`), parts, and `sim.py`, which runs the two together (`run.sh`, about 3 minutes). Its figures are copied by hand into `elec_work/body.html` and `rev5-spec.md` section 4.

**Foam and charge balance.** `runs_foam.sh` changes the foam (`FOAMSIG` and `FOAMER` in B, `LOSSY` in A); the saved runs are in `package-src/code/results/foam/`, read by `foam_table.py` for the workbook's `foam` sheet. `package-src/code/charge-balance/` solves the suit and the lander in plasma and writes `results/charge-balance.txt` (2 minutes); its figures are copied by hand into `elec_work/data.py` and the entry text.

**Review package (`package-src/`).** `zsh package-src/build.sh` rebuilds the entry and writes the package (submission, supplement, review) to `package-src/pkg/`. The README, review files, evidence register and shipped code have their sources in that folder. It also copies the entry to `submission/`, the public current version. Add an entry to `CHANGELOG.md` for every new version: its newest heading dates the package and the website.

**Slow drain (`analysis/drain_split.py`).** The circuit model behind drain time, lamp flashes, plasma and fault cases. `green2.py`, `green3.py`, `entry_figs5.py` and `elec_work/data.py` import it. `data.py` patches the source text of `sim()` before running it, so edits to those lines can break the entry build. `cad/testlog.py` uses the separate `bench_checks.py` model.

**Most other files in `analysis/` are earlier studies** kept as evidence, some for older designs (`frozen.sh` uses a 160 mm post, `review_numbers.py` is revision 2). Check the docstring and date before quoting an output.

**Entry (`entry-src/`).** Edit the source, not the output:

| Output in `entry-src/entry/` | Source |
|---|---|
| `concept.html`, `conops.html`, `physical.html`, `form.md` | edited by hand |
| `electrical.html` | `elec_work/body.html` with the schematic from `elec_work/sch.py` |
| `electrical-data.xlsx` | `elec_work/data.py` |
| `risk.html`, `risk-matrix.xlsx` | `riskwork/gen.py` |
| `bill-of-materials.xlsx`, `drawings.pdf` | `cad/partslist.py`, `cad/drawings.py` |
| `fig/hero`, `fig/section`, `fig/steps` | `canvas/print.py` |
| `fig/curve`, `fig/jolt` | `analysis/entry_figs5.py ../entry-src/entry/fig`, not run by `build.sh` |
| `ENTRY-wand-in-cup.step` | copied by hand from `cad/out/` |

`requirements.txt` and `criteria.txt` in that folder (local) are the contest's text. The Python lists are at the top of the repo.

**Design plates (`entry-src/canvas/`).** Each of `hero.py`, `section.py`, `steps.py`, `length.py`, `lamp.py`, `options.py` and `specs.py` writes one board to `project/*.dc.html` and `*.preview.html`; `./shot2.sh Main 1800 1240` renders a PNG. The top-level `drawing/` folder (local) is an older copy of these scripts.

**Van de Graaff test (`experiments/van-de-graaff/`).** `README.md` is the source. After an edit run `python3 make_log.py` (writes `data-log.xlsx` and checks it with made-up good and bad readings), then `python3 make_pdf.py`. The figures come from `fig/make.py`, the print files from `print/build.py` (needs the venv), the expected readings from `predict.py`. `zsh light-box/sim/run.sh` runs the Arduino code against a model of the rig (40 s, needs `clang++`).

**Home tests (`experiments/home-tests/`).** Same pattern: `README.md` is the source, then `python3 make_log.py`, then `python3 make_pdf.py`. `radio_model.py` works out one radio case (2 to 5 minutes). `predict.py` runs all eight and writes `predictions.txt`, which the log and the README table quote.

## Branch policy

`main` is protected on GitHub: a pull request, the owner's approval and two checks (`contest-rules`, `reproduce`), with no force push and no deletion. The owner can bypass it, because GitHub does not let anyone approve their own pull request. An agent using the owner's account can bypass it too, so push to `main` only when the owner has asked for that change to be public. `CONTRIBUTING.md` says who may send a change under the contest's rules. The check in `.github/workflows/rules.yml` counts the seven boxes in `.github/pull_request_template.md`: change both together.

## Traps

- The older studies in `analysis/` (local) still hold fixed paths. Everything in the public copy finds its files from its own location.
- Do not run scripts in `attic/` (local). Its `partslist.py` and `testlog.py` copies write into the live `cad/out/`.
- `.venv/` is 1.3 GB and ignored. Before a commit, look at `git status` and keep private paths, email addresses and contest text out.
