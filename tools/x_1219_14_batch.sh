#!/bin/bash
cd /workspace/astronomy-site
export LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu
OUT=/workspace/tmp/v3201/reg
for t in "$@"; do
  ( timeout 285 python3 tools/$t.py > $OUT/$t.txt 2>&1 ) &
done
wait
for t in "$@"; do
  f=$(grep -c "^FAIL" $OUT/$t.txt)
  s=$(grep -E "요약" $OUT/$t.txt | tail -1 | cut -c1-80)
  echo "$t | FAIL=$f | $s"
  grep "^FAIL" $OUT/$t.txt | cut -c1-150 | head -12
done
