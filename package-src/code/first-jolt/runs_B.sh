#!/bin/zsh
# Every program B run behind the entry. Output goes to ../results/first-jolt-B-rerun/. Half an hour or so with six at once (JOBS=6); pick lines to rerun one case.
# Arguments of jolt_solver2.py: grid step (mm), foam 1 or 0, arm 1 or 0, spark time constant (ns; rise time is about 3 times that), fixed, channel radius (mm), stop time (ns)
# Spark names: .03 = 0.085 ns rise, .06 = 0.17, .1 = 0.3, .2 = 0.6; snap = jump to SNAPR0 ohm (100 kilohm if not set), then a 1 ns decay
cd ${0:a:h}; O=${OUT:-../results/first-jolt-B-rerun}; mkdir -p $O; export TMPDIR=${TMPDIR:-/tmp} OMP_NUM_THREADS=1 LEADR=16e3 TIPER=1.7 TIPLEN=200 POSTN=74 POSTNER=1.7 WAND=.65 DEPTH=.37 POSTL=238   # 850 mm wand, 200 mm tip, pad 370 mm inside the rim
J=$(mktemp); C="RODER=20 POSTER=20"      # C: resistors near catalog capacitance, the declared case
j(){ echo "$8 SAVE=$O/$6_$4.npz python3 jolt_solver2.py $1 $2 $3 $4 fixed $5 $7 > $O/$6_$4.txt 2>&1" >> $J }
for s in .1 .06; do for h in 0.125:er20h125 0.125:h125 0.18:er20h18 0.18:h18; do c=""; [[ $h == *er20* ]] && c="$C"; j ${h%:*} 1 1 $s 0.5 ${h#*:} 70 "$c"; done; done
j 0.25 1 1 .1 0.5 er20t150 150 "$C"; j 0.25 1 1 .06 0.5 er20t150 150 "$C"; j 0.5 1 1 .1 0.5 er20h50t150 150 "$C"; j 0.5 1 1 .06 0.5 er20h50t150 150 "$C"
for s in .1 .06; do j 0.25 1 1 $s 0.5 er20 70 "$C"; j 0.25 1 1 $s 0.5 er20wall25 70 "$C WX=1.5"; j 0.5 1 1 $s 0.5 er20wall 70 "$C WX=1.5"; j 0.5 1 1 $s 0.5 er20h50 70 "$C"; j 0.35 1 1 $s 0.5 er20h35 70 "$C"; j 0.5 1 1 $s 0.5 h50 70; j 0.35 1 1 $s 0.5 h35 70; done
for s in .1 .06 snap .2 .03; do j 0.25 1 1 $s 0.5 base 70; done; j 0.25 1 1 .03 0.5 er20 70 "$C"
for s in .1 .06 snap; do j 0.25 0 1 $s 0.5 nofoam 70; j 0.25 1 0 $s 0.5 noarm 70; done
for s in .1 .06; do j 0.25 1 1 $s 2.0 wide 70; j 0.25 1 1 $s 0.15 thin 70; j 0.25 1 1 $s 0.5 er3 70 "RODER=3 POSTER=3"; j 0.25 1 1 $s 2.0 worst 70 "$C"; j 0.25 0 1 $s 0.5 nofoam20 70 "$C"; j 0.25 1 1 $s 0.5 tip40 70 "$C TIPLEN=40"; j 0.25 1 1 $s 0.5 foam30 70 "$C FOAM0=.03"; done
j 0.25 1 1 .1 0.5 nose3 70 "TIPER=3 POSTNER=3"; j 0.25 1 1 .1 0.5 copper 70 "LEADR=0"; j 0.25 1 1 .1 0.5 lead1k 70 "LEADR=1e3"
j 0.25 1 1 snap 0.5 er20 70 "$C"; j 0.35 1 1 snap 0.5 h35 70; j 0.5 1 1 snap 0.5 h50 70
j 0.25 1 1 snap 0.5 basestep 70 "SNAPR0=1.0"; j 0.25 1 1 snap 0.5 er20step 70 "$C SNAPR0=1.0"
seq $(wc -l < $J) | xargs -P ${JOBS:-3} -I{} sh -c "sed -n {}p $J | sh"   # one line per job; xargs on a Mac cannot pass long lines
for t in base er20; do mv $O/${t}step_snap.txt $O/${t}_step.txt; mv $O/${t}step_snap.npz $O/${t}_step.npz; done   # SNAPR0=1 ohm is the instant step
