#!/bin/zsh
# The published spark law inside both programs, plus a gloved hand on the grip. An hour or more with six at once (JOBS=6); pick lines to rerun one case.
# Output: OUT folder, B<name>.txt/.npz and A<name>.txt plus jolt1_*/hand1_*.npz. Then run law_table.py on that folder.
# Names: h = grid (B: step in thousandths of a mm, A: grid setting), t40, t160 = 40 or 160 mm tip, not 200, nh = no hand, g = modeled gap matched to the law's gap, r = channel radius, solid = tip and pad permittivity 3.
# Sparks: .03 = reference run, 0.085 ns rise; .1 = the 0.3 ns rise used in the entry; law:shape:cm/s:mm.
cd ${0:a:h}; O=${OUT:-../results/spark-law-rerun}; mkdir -p $O; O=${O:a}; export OMP_NUM_THREADS=1; J=$(mktemp)
P1=law:point:3e6:1; P2=law:point:3e6:2; P3=law:point:3e6:3; P5=law:point:3e6:5; F1=law:flat:3e6:1; F2=law:flat:3e6:2
b(){ echo "env WAND=.65 DEPTH=.37 POSTL=238 LEADR=16e3 TIPER=1.7 POSTN=74 POSTNER=1.7 RODER=20 POSTER=20 TIPLEN=${5:-200} $4 SAVE=$O/B$3.npz python3 jolt_solver2.py $1 1 1 $2 fixed ${6:-0.5} ${7:-70} > $O/B$3.txt 2>&1" >> $J }
a(){ echo "env WAND=0.65 LEAD=1.1 TIPR=1e6 GRADE=20,$(printf %.0f $((620-1000*${5:-.2}))),20 ARCI=${6:-1} AFTER=7e-8 ARM=1.0 TIP=${5:-.2} TIPER=1.7 POSTN=74 LEADRES=16e3 POST=.6e9 LOSSY=.2,19.1,90,-238,1.55 $4 OUTD=$O SAVE=1 TAG=$3 python3 jolt_solver1.py $1 0 1.2e9 .6e9 .37 238 $2 > $O/A$3.txt 2>&1" >> $J }
H="HAND=1"
a .125 .03 h125_ref $H .2 2; b 0.125 .03 h125_ref $H; b 0.125 $P1 h125_P1 $H; b 0.125 $P2 h125_P2 $H; a .125 $P1 h125_P1 $H .2 2; a .125 $P2 h125_P2 $H .2 2
b 0.18 .03 h180_ref $H; b 0.18 .1 h180_s3 $H; b 0.18 $P1 h180_P1 $H; b 0.18 $P2 h180_P2 $H; b 0.18 .03 h180t40_ref $H 40; b 0.18 .03 h180nh_ref ""
a .18 .03 h180_ref $H; a .18 .1 h180_s3 $H; a .18 $P1 h180_P1 $H; a .18 $P2 h180_P2 $H; a .18 .03 h180t40_ref $H .04; a .18 .03 h180nh_ref ""; a .18 $F1 h180_F1 $H; a .18 $P1 h180t40_P1 $H .04
b 0.25 .03 h250_ref $H; b 0.25 .06 h250_ref6 $H; b 0.25 .1 h250_s3 $H; b 0.25 .03 h250nh_ref ""; b 0.25 .03 h250t40_ref $H 40; b 0.25 $P1 h250t40_P1 $H 40
for s in P1 P2 P5 F1; do b 0.25 ${(P)s} h250_$s $H; done; b 0.25 $F2 h250_F2 $H 200 0.5 150; b 0.25 $P1 h250g_P1 "$H GAP=1"; b 0.25 $P2 h250g_P2 "$H GAP=2"; b 0.25 $P1 h250r2_P1 $H 200 2.0; b 0.25 $P1 h250r015_P1 $H 200 0.15; b 0.25 .03 h250r2_ref $H 200 2.0
a .25 .03 h250_ref $H; a .25 .1 h250_s3 $H; a .25 $P1 h250_P1 $H; a .25 $P2 h250_P2 $H; a .25 $P5 h250_P5 $H; a .25 $F1 h250_F1 $H; a .25 .03 h250t40_ref $H .04; a .25 $P1 h250g_P1 "$H GAP=1"; a .25 $P2 h250g_P2 "$H GAP=2"
b 0.35 .03 h350_ref $H; b 0.35 .03 h350t40_ref $H 40; b 0.35 $P1 h350_P1 $H; b 0.35 $P2 h350_P2 $H; b 0.5 .03 h500_ref $H; b 0.5 $P1 h500_P1 $H
b 0.35 .1 h350_s3 $H; b 0.5 .1 h500_s3 $H; a .35 .1 h350_s3 $H; a .5 .1 h500_s3 $H; a .35 $P1 h350_P1 $H; a .5 $P1 h500_P1 $H   # A's spark is three grid cells wide, so its two s3 runs here model a wider spark
# modeled gap matched to the law's gap, on finer grids, and the assumed 0.3 ns spark on the finest grid
b 0.125 $P1 h125g_P1 "$H GAP=1"; a .125 $P1 h125g_P1 "$H GAP=1" .2 2; b 0.125 .1 h125_s3 $H; a .125 .1 h125_s3 $H .2 2
b 0.18 $P1 h180g_P1 "$H GAP=1"; a .18 $P1 h180g_P1 "$H GAP=1"; b 0.18 $P2 h180g_P2 "$H GAP=2"; a .18 $P2 h180g_P2 "$H GAP=2"
b 0.18 $P3 h180g_P3 "$H GAP=3"; a .18 $P3 h180g_P3 "$H GAP=3"; b 0.25 $P3 h250g_P3 "$H GAP=3"; a .25 $P3 h250g_P3 "$H GAP=3"
# the 40 mm tip with a hand and the assumed 0.3 ns spark
b 0.18 .1 h180t40_s3 $H 40; b 0.25 .1 h250t40_s3 $H 40; b 0.35 .1 h350t40_s3 $H 40; b 0.5 .1 h500t40_s3 $H 40; a .18 .1 h180t40_s3 $H .04; a .25 .1 h250t40_s3 $H .04
# what raises the peak: a 0.17 ns spark, a 2 mm spark, a solid tip and pad (permittivity 3)
a .25 .06 h250_ref6 $H; a .18 .06 h180_ref6 $H; b 0.18 .06 h180_ref6 $H; b 0.25 .1 h250r2_s3 $H 200 2.0; b 0.25 .1 h250solid_s3 "$H TIPER=3 POSTNER=3"; b 0.35 .06 h350_ref6 $H; b 0.5 .06 h500_ref6 $H; b 0.25 .06 h250r2_ref6 $H 200 2.0
# a shorter tip, 160 mm, on the same 850 mm wand
b 0.25 .1 h250t160_s3 $H 160; b 0.25 .06 h250t160_ref6 $H 160; a .25 .1 h250t160_s3 $H .16; a .25 .06 h250t160_ref6 $H .16
while read -r l; do f=${${l##*> }%% *}; [[ -s $f ]] || echo "$l"; done < $J > $J.run; wc -l $J $J.run; seq $(wc -l < $J.run) | xargs -P ${JOBS:-3} -I{} sh -c "sed -n {}p $J.run | sh"   # one line per job; xargs on a Mac cannot pass lines this long
