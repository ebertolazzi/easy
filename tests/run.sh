#!/bin/sh
# Regression tests for the EASY macros.
# Usage: tests/run.sh [pdflatex|lualatex|xelatex]   (default: pdflatex)
# Each test prints lines "TEST <name> PASS|FAIL" in its log; a test also
# fails if TeX reports an error.
engine=${1:-pdflatex}
here=$(cd "$(dirname "$0")" && pwd)
out="$here/build"
mkdir -p "$out"
export TEXINPUTS="$here/../tex//:"
status=0
for t in "$here"/test-*.tex; do
  name=$(basename "$t" .tex)
  # three runs: easyeqn numbers an equation only once it is referenced
  for i in 1 2 3; do
    "$engine" -interaction=nonstopmode -halt-on-error \
      -output-directory="$out" "$t" >/dev/null 2>&1
  done
  log="$out/$name.log"
  if grep -q '^!' "$log"; then
    echo "FAIL $name (TeX error, see $log)"; status=1; continue
  fi
  results=$(grep '^TEST ' "$log")
  if [ -z "$results" ]; then echo "FAIL $name (no result)"; status=1; continue; fi
  echo "$results" | sed 's/^TEST //'
  echo "$results" | grep -q FAIL && status=1
done
exit $status
