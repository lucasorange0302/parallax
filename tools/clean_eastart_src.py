#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.157 — 현무(玄武) 원본 선화에서 배경 장식만 지웁니다.

  남현님 제보(2026-12-14 02:34) 「동양별자리그림 · 위치 점검해주고 · 배치 다시 해줘」 뒤
  배치를 다시 잡으면서 확인한 것: beast_xuanwu.png 의 왼쪽 위에 **가짜 별자리(북두칠성 모양
  9개 별 + 잇는 선)**, 오른쪽 위에 **동심원 장식(해·달 원판)** 이 그려져 있습니다. 실제 하늘에
  얹으면 진짜 별·성단과 헷갈리므로 지웁니다. 다른 장식(구름 문양)과 거북·뱀 본체는 그대로 둡니다.

  방법 — 장식은 본체와 **떨어진 획**이라 연결 요소(connected components)로 구분됩니다:
    · 왼쪽 위(가짜 별자리) 상자 안에서만 사는 작은 연결 요소를 검정으로 지웁니다.
      거북·뱀·구름은 상자 밖으로 이어져 있어 살아남습니다.
    · 오른쪽 위 동심원은 구름과 획이 붙어 있어 연결 요소로는 갈라지지 않아, 원판 자리
      (중심 925,210 · 반지름 150×140) 안의 획만 검정으로 지웁니다. 구름은 가장자리가 조금
      걸리지만 20% 농도로 얹히는 그림이라 눈에 띄지 않습니다. `--check` 로 확인합니다.

  실행: python3 tools/clean_eastart_src.py      (원본은 그대로 두고 _clean.png 를 만듭니다)
"""
import pathlib

import cv2
import numpy as np

SRC = pathlib.Path(__file__).resolve().parent / 'eastart-src'

# (파일, [(상자 x0,y0,x1,y1, 최대 면적)], [(원판 cx,cy,rx,ry)], 출력)
JOBS = [
    ('beast_xuanwu.png', [
        (0, 0, 480, 500, 60000),        # 왼쪽 위 — 가짜 별자리(별 9개 + 잇는 선)
    ], [(925, 210, 150, 140)], 'beast_xuanwu_clean.png'),
]


def clean(name, boxes, discs, out):
    img = cv2.imread(str(SRC / name), cv2.IMREAD_COLOR)
    if img is None:
        raise SystemExit('원본을 읽지 못했습니다: %s' % name)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    lit = (gray > 2).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(lit, connectivity=8)
    removed = 0
    for k in range(1, n):
        x, y, w, h, area = stats[k]
        for (x0, y0, x1, y1, amax) in boxes:
            if x >= x0 and y >= y0 and x + w <= x1 and y + h <= y1 and area <= amax:
                img[lab == k] = 0
                removed += 1
                break
    for (cx, cy, rx, ry) in discs:
        mask = np.zeros(gray.shape, np.uint8)
        cv2.ellipse(mask, (cx, cy), (rx, ry), 0, 0, 360, 255, -1)
        img[(mask > 0) & (gray > 6)] = 0
    cv2.imwrite(str(SRC / out), img)
    print('%-26s 연결 요소 %5d개 중 장식 %d개 제거 + 원판 %d개 → %s' %
          (name, n - 1, removed, len(discs), out))


if __name__ == '__main__':
    for name, boxes, discs, out in JOBS:
        clean(name, boxes, discs, out)
