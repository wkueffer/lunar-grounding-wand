# Build the review package in ./pkg from the live entry sources. Usage: zsh build.sh (runs ../entry-src/build.sh first unless SKIP=1)
set -e; D=${0:a:h}; PY=$D/../.venv/bin/python
[ -n "$SKIP" ] || zsh $D/../entry-src/build.sh
cd $D; python3 refs.py; [ -d pkgsrc/review ] && python3 findings.py || true;   # the review notes are kept private
  $PY -W ignore regbuild.py; python3 assemble.py | tail -1; $PY -W ignore regbuild.py | grep missing; python3 assemble.py | tail -1; python3 stamp.py | tail -1
find pkg -name __pycache__ -prune -exec rm -rf {} +; $PY stale.py | grep -v "^tone"
