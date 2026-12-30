#!/bin/zsh
# Rebuilds ../results/charge-balance.txt. Needs numpy and scipy. Usage: zsh run.sh (about 2 minutes, parts run side by side)
cd ${0:a:h}; O=${OUT:-../results/charge-balance.txt}; T=$(mktemp -d)
P=("check" "suit floor" "suit recharge" "lander shed" "lander area" "lander2" "drain_time" "extra rail" "extra crew")
for i in {1..$#P}; do a=(${=P[i]}); (python3 $a[1].py $a[2,-1] > $T/$i.txt 2>&1 || echo "FAILED" >> $T/$i.txt) & done; wait
for i in {1..$#P}; do echo "\n===== $P[i] ====="; cat $T/$i.txt; done > $O; rm -r $T; ! grep -n FAILED $O
