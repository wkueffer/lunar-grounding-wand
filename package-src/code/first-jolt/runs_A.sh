#!/bin/zsh
# Every program A run behind the entry. Output goes to ../results/first-jolt-A-rerun/. Allow an hour or more; pick lines to rerun one case.
# Arguments of jolt_solver1.py: grid setting, liner, rod ohm, clip ohm, depth (m), post length (mm), spark time constant (ns). AFTER = seconds followed after the spark
cd ${0:a:h}; O=${OUT:-../results/first-jolt-A-rerun}; mkdir -p $O out; export WAND=0.7 LEAD=1.1 OMP_NUM_THREADS=1 TIPR=1e6 GRADE=10,510,10 ARCI=1 AFTER=7e-8
N="TIP=.16 TIPER=1.7 POSTN=24 LEADRES=16e3 POST=.6e9"; L="LOSSY=.2,19.1,90,-188,1.55"; B="0 1.2e9 .6e9"; C="GRADE=20,510,20"; J=$(mktemp)
for s in .1 .06; do echo "ARM=1.0 $C $N $L python3 jolt_solver1.py .18 $B .42 188 $s > $O/er20_$s.txt 2>&1"; echo "ARM=1.0 $C $N $L python3 jolt_solver1.py .25 $B .42 188 $s > $O/er20h25_$s.txt 2>&1"; echo "ARCI=2 ARM=1.0 $C $N $L python3 jolt_solver1.py .125 $B .42 188 $s > $O/er20h125_$s.txt 2>&1"; done >> $J
for s in .1 .06 snap .2; do echo "ARM=1.0 $N $L python3 jolt_solver1.py .18 $B .42 188 $s > $O/base_$s.txt 2>&1"; done >> $J
for s in .1 .06 snap; do echo "ARM=0 $N $L python3 jolt_solver1.py .18 $B .42 188 $s > $O/noarm_$s.txt 2>&1"; echo "ARM=1.0 $N python3 jolt_solver1.py .18 $B .42 188 $s > $O/nofoam_$s.txt 2>&1"; done >> $J
# stand-in for a spark to the side: a shallower cup (200 or 300 mm), bare metal 10 mm ahead, no post
for d in .2 .3; do for s in .1 .06 snap; do echo "ARM=1.0 TIP=.16 TIPER=1.7 LEADRES=16e3 POST=100 LOSSY=.2,19.1,90,-8,1.55 python3 jolt_solver1.py .25 $B $d 10 $s > $O/side${d}_$s.txt 2>&1"; done; done >> $J
# fault: flashover along the whole wand
for s in .1 .2 .5; do echo "TIPR= ARM=1.0 TIP=.65 LEADRES=16e3 POST=.6e9 $L python3 whole_wand_flash.py .5 $B .42 188 $s > $O/flash_$s.txt 2>&1"; done >> $J
seq $(wc -l < $J) | xargs -P ${JOBS:-3} -I{} sh -c "sed -n {}p $J | sh"   # one line per job; xargs on a Mac cannot pass long lines
