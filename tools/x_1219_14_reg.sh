#!/bin/bash
cd /workspace/astronomy-site
export LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu
OUT=/workspace/tmp/v3201/reg
: > $OUT/_summary.txt
for t in test_v3200 test_v3199 test_v3198 test_v3197 test_v3196 test_v3195 test_v3194 test_v3193 test_v3192 test_v3191 test_v3190 test_v3189 test_v3188 test_v3187 test_v3186 test_v3185 test_v3184 test_v3182 test_v3167 test_v3150 test_v3139 test_v3113 test_v3145 test_v3135; do
  timeout 290 python3 tools/$t.py > $OUT/$t.txt 2>&1
  s=$(grep -E "요약|통과" $OUT/$t.txt | tail -1 | cut -c1-120)
  f=$(grep -c "^FAIL" $OUT/$t.txt)
  echo "$t | FAIL=$f | $s" >> $OUT/_summary.txt
  echo "$t done" >> $OUT/_progress.txt
done
echo ALLDONE >> $OUT/_progress.txt
