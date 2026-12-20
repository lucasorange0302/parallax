#!/bin/bash
cd /workspace/astronomy-site
export LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu
OUT=/workspace/tmp/v3204/reg
for t in "$@"; do
  timeout 200 python3 tools/$t.py > $OUT/$t.txt 2>&1
  code=$?
  s=$(grep -E "요약" $OUT/$t.txt | tail -1 | cut -c1-70)
  f=$(grep -c "^FAIL" $OUT/$t.txt)
  echo "$t | exit=$code | FAIL=$f | $s"
  grep "^FAIL" $OUT/$t.txt | cut -c1-140 | head -6
done
