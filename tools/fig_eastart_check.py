#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.157 — 사신수 그림이 28수 본체 별 위에 앉았는지 **그림으로** 확인하는 도구.

  그림 폴더(index.json + PNG)를 받아, 사신수 구역을 접평면(gnomonic)으로 펴고
    · 28수 본체 별(흰 점·연결선) · 부속 성좌 별(회색 점) · 28수 이름
    · 그림 PNG — 앱과 같은 방식(index.json 의 투영값)으로 **역방향 재투영**(이중선형)
  을 함께 그립니다. 결과 screenshots/v3157/check_<tag>_<id>.png

  python3 tools/fig_eastart_check.py after  astronomy-site/assets/data/eastart
  python3 tools/fig_eastart_check.py before deploy/astronomy--pickle/assets/data/eastart
"""
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

WS = pathlib.Path('/workspace')
ROOT = WS / 'astronomy-site'
OUT = WS / 'screenshots' / 'v3157'
SZ = 720

BEASTS = [('qinglong', range(1, 8), '청룡'), ('xuanwu', range(8, 15), '현무'),
          ('baihu', range(15, 22), '백호'), ('zhuque', range(22, 29), '주작')]


def load_eastern():
    s = (ROOT / 'data-eastern.js').read_text(encoding='utf-8')
    i = s.index('window.SKY_EASTERN = ') + len('window.SKY_EASTERN = ')
    return json.loads(s[i:s.rindex(';')])


def vec(ra, dec):
    r, d = math.radians(ra), math.radians(dec)
    return np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])


def unit(v):
    v = np.asarray(v, dtype=float)
    n = math.sqrt(float(v[0] ** 2 + v[1] ** 2 + v[2] ** 2))
    return v / n if n else v


def basis(C):
    up = np.array([1.0, 0, 0]) if abs(C[2]) > 0.9 else np.array([0, 0, 1.0])
    E = unit(np.cross(up, C))
    return E, np.cross(C, E)


def make_pixel_of(it, w, h):
    """하늘 단위벡터 → 그림 픽셀(px,py). index.json 규약 그대로."""
    if it.get('proj') == 'eq':
        C = vec(it['c'][0], it['c'][1])
        A0 = vec(it['ax'][0], it['ax'][1])
        A = unit(A0 - float(np.dot(A0, C)) * C)
        B = np.cross(C, A)

        def f(v):
            lon = math.degrees(math.atan2(float(np.dot(v, A)), float(np.dot(v, C))))
            lat = math.degrees(math.asin(max(-1.0, min(1.0, float(np.dot(v, B))))))
            return it['cx'] + lon / it['kx'], it['cy'] - lat / it['ky']
        return f
    a = it['a']
    V = [vec(t[2], t[3]) for t in a]
    Ca = unit(np.sum(V, axis=0))
    Ea, Na = basis(Ca)
    p0 = a[0]
    Pl = []
    for v in V:
        d = float(np.dot(v, Ca))
        Pl.append((float(np.dot(v, Ea)) / d, float(np.dot(v, Na)) / d))
    det = (a[1][0] - p0[0]) * (a[2][1] - p0[1]) - (a[2][0] - p0[0]) * (a[1][1] - p0[1])

    def solve(f_):
        B_ = ((f_[1] - f_[0]) * (a[2][1] - p0[1]) - (f_[2] - f_[0]) * (a[1][1] - p0[1])) / det
        Cc = ((f_[2] - f_[0]) * (a[1][0] - p0[0]) - (f_[1] - f_[0]) * (a[2][0] - p0[0])) / det
        return np.array([B_, Cc], dtype=float)
    mx = solve([Pl[0][0], Pl[1][0], Pl[2][0]])      # X = X0 + B*(px-x0) + C*(py-y0)
    my = solve([Pl[0][1], Pl[1][1], Pl[2][1]])
    X0, Y0 = Pl[0]

    def f(v):
        d = float(np.dot(v, Ca))
        if d <= 1e-6:
            return None
        X, Y = float(np.dot(v, Ea)) / d, float(np.dot(v, Na)) / d
        M = np.array([[mx[0], my[0]], [mx[1], my[1]]])
        rhs = np.array([X - X0, Y - Y0])
        try:
            dxy = np.linalg.solve(M, rhs)
        except np.linalg.LinAlgError:
            return None
        return p0[0] + dxy[0], p0[1] + dxy[1]
    return f


def render(cid, name, mans, D, index, artdir, tag):
    it = index['items'][cid]
    stars, by = D['stars'], {c['i']: c for c in D['cons']}
    ids = ['%02dA' % n for n in mans]
    body = [(c, si) for c in D['cons'] if c['i'] in ids for line in c['p'] for si in line]
    C = unit(np.mean([vec(stars[si][1], stars[si][2]) for _, si in body], axis=0))
    E, N = basis(C)

    def pl(v):
        d = float(np.dot(v, C))
        return (float(np.dot(v, E)) / d, float(np.dot(v, N)) / d)
    P = np.array([pl(vec(stars[si][1], stars[si][2])) for _, si in body])
    lo, hi = P.min(axis=0), P.max(axis=0)
    k = float(np.max(hi - lo)) / (SZ * 0.84)

    def screen(v):
        X, Y = pl(v)
        return SZ / 2 + X / k, SZ / 2 - Y / k

    img = Image.new('RGBA', (SZ, SZ), (6, 9, 20, 255))
    art_p = artdir / (cid + '.png')
    if art_p.exists():
        art = Image.open(art_p).convert('RGBA')
        w, h = art.size
        px_of = make_pixel_of(it, w, h)
        src = np.asarray(art).astype(np.float32)
        a0 = src[:, :, 3]
        # 역방향 재투영 — 화면 픽셀 → 하늘 → 그림 픽셀(이중선형)
        rr = np.zeros((SZ, SZ, 4), dtype=np.uint8)
        for sy in range(SZ):
            for sx in range(SZ):
                X = (sx - SZ / 2) * k
                Y = -(sy - SZ / 2) * k
                v = unit(C + X * E + Y * N)
                q = px_of(v)
                if not q:
                    continue
                qx, qy = q
                if qx < -1 or qy < -1 or qx > w or qy > h:
                    continue
                x0, y0 = int(math.floor(qx)), int(math.floor(qy))
                fx, fy = qx - x0, qy - y0
                acc = 0.0
                for dy, wy in ((0, 1 - fy), (1, fy)):
                    for dx, wx in ((0, 1 - fx), (1, fx)):
                        xx, yy = x0 + dx, y0 + dy
                        if 0 <= xx < w and 0 <= yy < h:
                            acc += a0[yy, xx] * wx * wy
                rr[sy, sx] = (255, 214, 150, int(min(255, acc * 0.75)))
        img.alpha_composite(Image.fromarray(rr, 'RGBA'))
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype('/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf', 15)
        font2 = ImageFont.truetype('/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf', 13)
    except Exception:
        font = font2 = ImageFont.load_default()
    for c in D['cons']:
        if c['i'] in ids:
            continue
        for line in c['p']:
            for si in line:
                x, y = screen(vec(stars[si][1], stars[si][2]))
                if 0 <= x < SZ and 0 <= y < SZ:
                    d.point((x, y), fill=(110, 130, 165, 200))
    for c in D['cons']:
        if c['i'] not in ids:
            continue
        for line in c['p']:
            pls = [screen(vec(stars[si][1], stars[si][2])) for si in line]
            for i in range(len(pls) - 1):
                d.line([pls[i], pls[i + 1]], fill=(120, 200, 255, 210), width=1)
        for line in c['p']:
            for si in line:
                x, y = screen(vec(stars[si][1], stars[si][2]))
                if 0 <= x < SZ and 0 <= y < SZ:
                    d.ellipse([x - 2.6, y - 2.6, x + 2.6, y + 2.6], fill=(255, 255, 255, 255))
        cx0, cy0 = screen(unit(np.mean([vec(stars[si][1], stars[si][2]) for line in c['p'] for si in line], axis=0)))
        d.text((cx0 + 5, cy0 + 4), c['n'], font=font2, fill=(255, 226, 150, 255))
    d.text((12, 12), '%s(%s) · %s — %s · span %.0f°' % (name, cid, tag, it.get('kind'), it.get('span', 0)),
           font=font, fill=(230, 240, 255, 255))
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / ('check_%s_%s.png' % (tag, cid))
    img.save(p)
    print('saved', p)


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else 'after'
    artdir = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / 'assets' / 'data' / 'eastart'
    D = load_eastern()
    index = json.loads((artdir / 'index.json').read_text(encoding='utf-8'))
    for cid, mans, name in BEASTS:
        render(cid, name, mans, D, index, artdir, tag)


if __name__ == '__main__':
    main()
