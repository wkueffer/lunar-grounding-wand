#!/bin/zsh
# How strong must the foam be? Same case as the declared run (850 mm wand, 200 mm tip, gloved hand on the grip), foam conductivity and permittivity changed.
# Output: OUT folder, B_<spark>_<S/m>_<permittivity>.txt (program B, grid 0.5 mm) and A_... (program A, grid setting .25). About 90 s a run for B, longer for A. JOBS=4 runs four at once.
# Sparks: .1 = 0.3 ns rise, .06 = 0.17 ns, .03 = 0.085 ns. Stock grades, read by eye off the maker's plots at 2 to 3 GHz: LS-16 0.095 and 1.45, LS-18 0.2 and 1.55 (3 GHz) or 0.22 and 1.85 (2 GHz), LS-20 0.23 and 3, LS-22 1.0 and 4.5.
cd ${0:a:h}; O=${OUT:-../results/foam-rerun}; mkdir -p $O; O=${O:a}; export OMP_NUM_THREADS=1; J=$(mktemp)
b(){ echo "env HAND=1 WAND=.65 DEPTH=.37 POSTL=238 LEADR=16e3 TIPER=1.7 POSTN=74 POSTNER=1.7 RODER=20 POSTER=20 TIPLEN=200 FOAMSIG=$2 FOAMER=$3 python3 jolt_solver2.py 0.5 1 1 $1 fixed 0.5 70 > $O/B_$1_$2_$3.txt 2>/dev/null" >> $J }
a(){ echo "env HAND=1 WAND=0.65 LEAD=1.1 TIPR=1e6 GRADE=20,420,20 ARCI=1 AFTER=7e-8 ARM=1.0 TIP=.2 TIPER=1.7 POSTN=74 LEADRES=16e3 POST=.6e9 LOSSY=$2,19.1,90,-238,$3 OUTD=$O SAVE=1 TAG=A_$1_$2_$3 python3 jolt_solver1.py .25 0 1.2e9 .6e9 .37 238 $1 > $O/A_$1_$2_$3.txt 2>/dev/null" >> $J }
for g in 0.05 0.1 0.2 0.3 0.4 0.6 1.0 2.0; do b .1 $g 1.55; done; for g in 0.1 0.2 0.3 0.4 0.6 1.0; do b .06 $g 1.55; done; for g in 0.2 0.3 0.4 0.6 1.0; do b .03 $g 1.55; done
b .1 0.095 1.45; b .1 0.22 1.85; b .1 0.23 3; b .1 1.0 4.5; b .1 0.4 2; b .06 0.23 3; b .06 1.0 4.5; b .06 0.4 2
b .1 0.26 1.41; b .06 0.26 1.41; b .1 0.37 1.5; b .06 0.37 1.5; b .03 0.37 1.5   # LS-18 and LS-20 by the printed table of the maker's newer sheet
b .1 0.27 1.73; b .06 0.27 1.73; b .03 0.27 1.73; a .1 0.27 1.73; a .06 0.27 1.73   # LS-18 squeezed to 3/4 of its thickness, if conductivity and permittivity follow density. results/foam/squeezed/ has the finer grids
for g in 0.1 0.2 0.3 0.4 0.6 1.0; do a .1 $g 1.55; done; a .1 0.4 2; a .1 0.23 3; a .06 0.4 1.55; a .06 0.23 3
# A thin, strong sheet (LS-24 by the printed table, 3.2 mm) on the cup wall, then held 16 mm off it: thin-sheet/
mkdir -p $O/thin-sheet; for x in "on-wall 0" "off-16mm 15.9"; do echo "env HAND=1 WAND=.65 DEPTH=.37 POSTL=238 LEADR=16e3 TIPER=1.7 POSTN=74 POSTNER=1.7 RODER=20 POSTER=20 TIPLEN=200 FOAMSIG=2.3 FOAMER=7.9 FOAMTH=3.2 FOAMOFF=${x#* } python3 jolt_solver2.py 0.5 1 1 .1 fixed 0.5 70 > $O/thin-sheet/${x% *}.txt 2>/dev/null" >> $J; done
seq $(wc -l < $J) | xargs -P ${JOBS:-3} -I{} sh -c "sed -n {}p $J | sh"
