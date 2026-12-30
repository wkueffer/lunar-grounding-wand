#!/bin/zsh
# The 850 mm wand: 650 mm ahead of the grip, 200 mm tip, pad 370 mm inside the rim and 74 mm long, lander still 608 mm inside the rim. With a gloved hand unless marked nh.
# Same names and settings as runs_law.sh. OUT = output folder, JOBS = runs at once, ONLY = pattern to pick lines. Longest runs last.
cd ${0:a:h}; O=${OUT:-../results/short-cup-rerun}; mkdir -p $O; O=${O:a}; export OMP_NUM_THREADS=1; J=$(mktemp); P1=law:point:3e6:1
b(){ echo "env WAND=.65 DEPTH=.37 POSTL=188 LEADR=16e3 TIPER=1.7 POSTN=${POSTN:-24} POSTNER=1.7 RODER=20 POSTER=20 TIPLEN=200 $4 SAVE=$O/B$3.npz python3 jolt_solver2.py $1 1 1 $2 fixed ${5:-0.5} 70 > $O/B$3.txt 2>&1" >> $J }
a(){ echo "env WAND=.65 LEAD=1.1 TIPR=1e6 GRADE=20,420,20 ARCI=${5:-1} AFTER=7e-8 ARM=1.0 TIP=.2 TIPER=1.7 POSTN=${POSTN:-24} LEADRES=16e3 POST=.6e9 LOSSY=.2,19.1,90,-188,1.55 $4 OUTD=$O SAVE=1 TAG=$3 python3 jolt_solver1.py $1 0 1.2e9 .6e9 .37 188 $2 > $O/A$3.txt 2>&1" >> $J }
H=HAND=1
b 0.25 .1 h250_s3 $H; a .25 .1 h250_s3 $H; b 0.25 .06 h250_ref6 $H; a .25 .06 h250_ref6 $H; b 0.25 .1 h250r2_s3 $H 2.0; b 0.25 .1 h250solid_s3 "$H TIPER=3 POSTNER=3"; b 0.25 .03 h250_ref $H; a .25 .03 h250_ref $H
b 0.5 .1 h500_s3 $H; b 0.35 .1 h350_s3 $H; b 0.5 .06 h500_ref6 $H; b 0.35 .06 h350_ref6 $H; b 0.5 .03 h500_ref $H; b 0.35 .03 h350_ref $H; b 0.25 .06 h250r2_ref6 $H 2.0; b 0.25 $P1 h250_P1 $H; a .25 $P1 h250_P1 $H
b 0.25 .1 h250nh_s3 ""; a .25 .1 h250nh_s3 ""; a .18 .1 h180_s3 $H; a .18 .06 h180_ref6 $H; a .18 .03 h180_ref $H; b 0.18 .1 h180_s3 $H; b 0.18 .06 h180_ref6 $H; b 0.18 .03 h180_ref $H; b 0.18 $P1 h180_P1 $H; a .18 $P1 h180_P1 $H
a .125 .1 h125_s3 $H 2; a .125 .03 h125_ref $H 2; b 0.125 .1 h125_s3 $H; b 0.125 .03 h125_ref $H
grep -E "${ONLY:-.}" $J > $J.run; seq $(wc -l < $J.run) | xargs -P ${JOBS:-3} -I{} sh -c "sed -n {}p $J.run | sh"
