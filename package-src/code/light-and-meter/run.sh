#!/bin/sh
# every case, both circuits together. Each worker process takes a quarter case, so none runs for long.
cd "$(dirname "$0")" && OMP_NUM_THREADS=1 python3 sim.py > ${OUT:-../results/light-and-meter-rerun.txt}
