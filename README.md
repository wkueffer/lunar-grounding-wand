# Lunar grounding wand and cup

Near the Moon's poles a spacesuit may build up a large static charge. This is an open design for draining it before the astronaut touches the lander: a **resistive wand**, joined to the suit by an insulated lead, is pushed into a **foam-lined metal cup** on the lander. The spark is meant to happen deep in the cup, away from the glove, and 2.4 gigaohms lets the charge out slowly.

![The wand and the cup beside a lander ladder](entry-src/entry/fig/hero.png)

**Status: nothing has been built or measured.** Every number is calculated, simulated, assumed or taken from a published source, and the files say which. The biggest open question is the first few billionths of a second of the spark: with the spark we assumed, the current into the palm of the glove stays under the contest's limit, but a faster spark would break it, and nobody has measured this spark.

- Read about it: [centradiant.space/lunar/grounding](https://centradiant.space/lunar/grounding)
- The current contest entry: [`submission/`](submission) (what changed: [`CHANGELOG.md`](CHANGELOG.md))
- Free to copy, change, build or sell: Apache-2.0 for code, CAD and data, CC BY 4.0 for text and figures ([`NOTICE`](NOTICE))

This is Walter Kueffer's draft entry for NASA's Lunar Grounding Challenge, which closes January 15, 2027. NASA and the organizers have not reviewed or endorsed it.

## Check our numbers in a minute

You need Python 3.11 or newer.

```sh
git clone https://github.com/wkueffer/lunar-grounding-wand
cd lunar-grounding-wand
pip install numpy scipy
python3 package-src/code/reproduce.py
```

It recalculates the drain, lamp, plasma, fault and heater figures and prints each beside the value in the entry. Add `--slow` to rerun two of the first-pulse field models as well (a few minutes, needs `clang`).

## Where things are

| Folder | What it holds |
|---|---|
| [`submission/`](submission) | The current entry: PDFs, workbooks, drawings, the assembled solid model |
| [`package-src/code/`](package-src/code) | Every calculation behind the entry, with saved results. **Start here to run your own cases** |
| [`cad/`](cad) | The solid model in Python (CadQuery), drawings, parts list, test log. STEP and STL files are in `cad/out/` |
| [`entry-src/`](entry-src) | Sources of the entry's documents and figures |
| [`analysis/`](analysis) | The circuit model the documents use, and the saved field runs |
| [`package-src/`](package-src) | Builds the package: claims register, references, supplement |
| [`rev5-spec.md`](rev5-spec.md) | The current wand and crew rule: sizes, what they buy and what they cost |
| [`rev4-spec.md`](rev4-spec.md) | The version before it, 900 mm long |
| [`rev3-spec.md`](rev3-spec.md) | The rest of the design in one file: values, sources, and the claims we never make |
| [`USES.md`](USES.md) | Other jobs the wand might do |
| [`experiments/van-de-graaff/`](experiments/van-de-graaff) | A test to build and run: parts, print files, wiring, code, steps, data log. Not run yet |
| [`experiments/home-tests/`](experiments/home-tests) | Four tests with no high voltage: handling, dust, dry ice cold, radio. Parts, steps, expected readings, data log. Not run yet |

## Run more analysis

**Drain, lamp and faults.** Every input is an argument of one function:

```sh
cd package-src/code/circuit
python3 -c "from drain_split import sim; r=sim(CS=400e-12, Ip=28e-9); print(r['t100'], 's to 100 V,', r['flashes'], 'flashes')"
```

**The green light and the voltmeter.** `package-src/code/light-and-meter/` has the schematics, the parts and a simulation of both at once. `python3 sim.py normal` there runs one case in under a minute. Neither circuit is built, so a bench version would be a good project to take on.

**What plasma and sunlight do.** `zsh package-src/code/charge-balance/run.sh` works out where a suit settles in NASA's lunar plasma environments, and how much sunlit metal the lander needs. It takes about two minutes.

**The first pulse.** Two field programs, written separately, solve the same shape. Sizes and materials are environment variables. One run on the coarsest grid takes a minute or two:

```sh
cd package-src/code/first-jolt
WAND=.65 DEPTH=.37 POSTL=238 LEADR=16e3 TIPER=1.7 POSTN=74 POSTNER=1.7 RODER=20 POSTER=20 TIPLEN=200 python3 jolt_solver2.py 0.5 1 1 .1 fixed 0.5 70
```

`runs_A.sh` and `runs_B.sh` repeat every run in the entry, `runs_law.sh` repeats the runs with a gloved hand and with the published spark law (`law_table.py` prints the saved ones), and `runs_foam.sh` changes the foam (`foam_table.py`). Follow every run for at least 70 ns, because the pulse peaks near 30 ns. Better still, build the case in a field program of your own and tell us what you get.

**Tests on real parts.** The [experiments page](https://centradiant.space/lunar/grounding/experiments) has steps, pass lines and safety limits, and `cad/out/test-log.xlsx` has blank tables. The [Van de Graaff test](experiments/van-de-graaff) is written out in full, ready to build. Read the safety part of [`CONTRIBUTING.md`](CONTRIBUTING.md) first: high voltage kills.

## Change the design

1. **Sizes** are in `cad/params.py`. Then, in an environment with CadQuery:

   ```sh
   python3.12 -m venv .venv && .venv/bin/pip install -r requirements-cad.txt
   cd cad
   ../.venv/bin/python build.py        # STEP and STL files into out/
   ../.venv/bin/python mass.py         # mass
   ../.venv/bin/python check.py        # clearances, hole alignment, latch, strength
   ../.venv/bin/python drawings.py     # drawings
   ```

   Run these one at a time: each one rewrites the part files.
2. **Resistances and circuit values** are the arguments of `sim()` in `analysis/drain_split.py` and its copy in `package-src/code/circuit/`.
3. **Nothing reads the spec files by themselves.** A change there has to be made in the CAD, the circuit model, the figures (`entry-src/canvas/r3.py`, `stepsdata.py`) and the text too. `CLAUDE.md` lists which file makes what.
4. **Rebuild the whole entry** with `zsh package-src/build.sh`. It writes `submission/`. This part has only been run on a Mac: it needs Google Chrome (set `CHROME` if it is elsewhere), poppler, `rsvg-convert`, the Python packages in `requirements.txt`, and the environment above.

## Take part

Open an issue if you find a mistake, have a source we missed, or ran a test. A result that proves us wrong is as useful as one that agrees. [`CONTRIBUTING.md`](CONTRIBUTING.md) says what helps most, who can send a change under the contest's rules, and how. Every change to `main` goes through a branch, a pull request and the owner's approval.

## How this was made

The idea of a resistive wand pushed into a cup on the lander, joined to the suit by an insulated conductor, came from Walter Kueffer. An AI assistant (Claude, by Anthropic) was used for literature search, calculation and simulation code, CAD scripts, drawings, and drafting and editing. Walter is responsible for all of it. No outside engineer has checked it yet.
