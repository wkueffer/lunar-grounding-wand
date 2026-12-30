#!/bin/zsh
# Compile the sketch into the bench model and run it. Needs clang++ (or set CXX).
cd ${0:a:h}; T=$(mktemp -d); grep -v '^#include' ../light-box/light-box.ino > $T/ino_body.h
${CXX:-clang++} -O2 -std=c++17 -w -I$T -o $T/s bench_sim.cpp && $T/s | tee ../results.txt
