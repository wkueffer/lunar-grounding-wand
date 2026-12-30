#!/bin/sh
# every case, both circuits together, about 3 minutes on 10 cores. One case alone: python3 sim.py normal
cd "$(dirname "$0")" && OMP_NUM_THREADS=1 python3 sim.py > ${OUT:-../results/light-and-meter-rerun.txt}
