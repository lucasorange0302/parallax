#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🌏 PARALLAX 동양(천상열차분야지도) 성좌 그림 생성기 — v3.157

  data-eastern.js (window.SKY_EASTERN · Stellarium skycultures/korean) 의 **실제 별 좌표**로
  세 층의 그림을 만듭니다.

  ① 사신수 — 동양 전통 선화 일러스트(금빛 먹선)
     원본은 tools/eastart-src/ 에 둔 선화 PNG(검정 배경). 여기서 검정을 알파로 바꾸고
     내용 경계로 잘라 줄입니다.

     ★ v3.157 — 배치를 28수 **본체** 별 좌표로 다시 잡았습니다 (남현님 「배치 다시 해줘」):
       예전에는 사신수 구역(m01~m07 등)에 딸린 **부속 성좌까지** 중심 계산에 넣어, 남쪽으로
       멀리 뻗은 성좌(고루·기진장군·이리자리 등)가 중심을 10~15° 남쪽으로 끌어내렸고, 크기도
       30° 남짓이라 7수 본체(75~100°)의 1/3 만 덮었습니다.
       이제는 28수 본체(01A~07A · 08A~14A · 15A~21A · 22A~28A)의 **실제 별**만으로
         · 중심 C — 본체 별들의 구면 중심(투영 상자 가운데로 3회 다듬음)
         · 축 A — 첫 수(머리) → 끝 수(꼬리) 방향
         · 크기 — 본체 별의 가로(축 방향)·세로(수직) 각크기
       를 계산합니다. 그림은 **회전 등거리 투영**(proj:'eq')으로 얹습니다 — 90° 넘는 긴 사신수도
       tan 폭주 없이 정확히 앉고, 앱이 그림을 여러 칸으로 나눠 그려 곡률 오차도 1° 안쪽입니다.
     · 동방 청룡(각수~기수) · 서방 백호(규수~삼수) · 남방 주작(동정~진수) · 북방 현무(남두~동벽)
       백호만 머리가 **삼수(參) 쪽**입니다 — 奎는 「兩髀之閒(두 넓적다리 사이)」이라 꼬리 끝입니다.

  ② 28수 · 큰 성좌 — 성도(星圖) 판(plate)
     그 성좌의 별을 금빛 별빛으로 찍고 연결선을 금선으로 긋고, 한자 이름을 인장(印章) 틀에
     새깁니다. 천상열차분야지도처럼 「별 + 선 + 이름」이 한 장에 담긴 판입니다.

  ③ 삼원(자미원·태미원·천시원) — 성곽(城郭) 인장
     세 원은 별자리 하나가 아니라 성벽 전체라, 판 대신 「성곽 문양 + 한자 이름」 인장을
     벽의 한가운데에 얹습니다. 벽을 이루는 별들은 앱이 따로 그립니다.

  네 번째 층(나머지 성좌의 은은한 광배·문양)은 그림 파일 없이 앱이 캔버스에 그립니다
  (app.js drawEastArt · eastart.js 의 문양 배정).

  좌표 규약
   · 성도 판·견우·직녀·삼원 — 별자리 중심 C 에서의 구면 접평면(gnomonic):
       X = (v·E)/(v·C), Y = (v·N)/(v·C)   (tan 각도)
       px = cx + X/k,  py = cy − Y/k      (k = 픽셀당 tan)
     index.json 의 a(기준점 3개: [px, py, 적경, 적위])를 conart.js 와 같은 3점 정합으로 풉니다.
   · 사신수(proj:'eq') — C 를 중심으로 A(그림 오른쪽)·B=C×A(그림 위) 축의 회전 등거리 투영:
       경도 lon = (px − cx)·kx,  위도 lat = −(py − cy)·ky   (도)
       v = C·cos(lat)cos(lon) + A·cos(lat)sin(lon) + B·sin(lat)
     kx·ky 는 픽셀당 **도**입니다. 90° 가 넘는 사신수도 tan 이 터지지 않습니다.

  실행: python3 tools/gen_eastart.py
"""
import json
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'data' / 'eastart'
SRC = ROOT / 'tools' / 'eastart-src'
FONT = '/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf'

GOLD = (255, 226, 176)
GOLD_D = (255, 198, 120)

SS = 4          # 4배로 그린 뒤 줄여 계단 없이 (안티에일리어스)
PLATE = 384
MIN_SPAN = 8.0  # 별 1~3개짜리 작은 성좌도 판이 보이도록 최소 크기(도)
MAX_SPAN = 52.0 # 이보다 넓게 퍼진 성좌는 판을 만들지 않습니다(투영 오차) — 앱 문양층이 맡습니다


# ────────────────────────────────────────────────────────── 데이터·기하
def load_eastern():
    s = (ROOT / 'data-eastern.js').read_text(encoding='utf-8')
    i = s.index('window.SKY_EASTERN = ') + len('window.SKY_EASTERN = ')
    return json.loads(s[i:s.rindex(';')])


def vec(ra_deg, dec_deg):
    r, d = math.radians(ra_deg), math.radians(dec_deg)
    return np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])


def unit(v):
    n = np.linalg.norm(v)
    return v / n if n else v


def basis_of(C):
    up = np.array([1.0, 0.0, 0.0]) if abs(C[2]) > 0.9 else np.array([0.0, 0.0, 1.0])
    E = unit(np.cross(up, C))
    N = np.cross(C, E)
    return E, N


def sky_of(v):
    v = unit(v)
    dec = math.degrees(math.asin(max(-1.0, min(1.0, v[2]))))
    ra = math.degrees(math.atan2(v[1], v[0])) % 360.0
    return ra, dec


def centre_of(vecs):
    return unit(np.sum(vecs, axis=0))


def geometry(pairs, canvas, pad=0.88, min_span=MIN_SPAN, phi=None):
    """pairs = [(전역 별 index, 단위벡터)] → 판 크기·중심·평면 좌표{index: (X, Y)}."""
    vecs = [v for _, v in pairs]
    C = centre_of(vecs)
    E, N = basis_of(C)
    if phi is None:
        P = []
        for v in vecs:
            dc = float(np.dot(v, C))
            if dc > 1e-6:
                P.append((float(np.dot(v, E)) / dc, float(np.dot(v, N)) / dc))
        P = np.array(P)
        if len(P) >= 2:
            Q = P - P.mean(axis=0)
            evals, evecs = np.linalg.eigh(Q.T @ Q)
            u = evecs[:, int(np.argmax(evals))]
            phi = math.atan2(u[1], u[0])
        else:
            phi = 0.0
    E2 = math.cos(phi) * E + math.sin(phi) * N
    N2 = -math.sin(phi) * E + math.cos(phi) * N
    plane = {}
    for si, v in pairs:
        dc = float(np.dot(v, C))
        plane[si] = (0.0, 0.0) if dc <= 1e-6 else (float(np.dot(v, E2)) / dc, float(np.dot(v, N2)) / dc)
    arr = np.array(list(plane.values()))
    lo, hi = arr.min(axis=0), arr.max(axis=0)
    ext = float(np.max(hi - lo))
    k_min = math.tan(math.radians(min_span) / 2.0) * 0.92 / (canvas / 2.0)
    k = (ext / (canvas * pad)) if ext > 1e-9 else k_min            # 픽셀당 tan
    # 아주 작은 성좌 — 최소 크기로 키웁니다(별 하나짜리도 판이 보이게)
    k = max(k, k_min)
    cx = canvas / 2.0 - (lo[0] + hi[0]) / 2.0 / k
    cy = canvas / 2.0 + (lo[1] + hi[1]) / 2.0 / k
    return dict(C=C, E=E2, N=N2, plane=plane, k=k, cx=cx, cy=cy, phi=phi)


def sky_at(item, px, py):
    if item.get('proj') == 'eq':
        lon = math.radians((px - item['cx']) * item['kx'])
        lat = math.radians(-(py - item['cy']) * item['ky'])
        v = (item['C'] * math.cos(lat) * math.cos(lon)
             + item['E'] * math.cos(lat) * math.sin(lon)
             + item['N'] * math.sin(lat))
        return sky_of(v)
    X = (px - item['cx']) * item['k']
    Y = -(py - item['cy']) * item['k']
    return sky_of(item['C'] + X * item['E'] + Y * item['N'])


def anchors(item, w, h):
    out = []
    for fx, fy in ((0.10, 0.10), (0.90, 0.10), (0.50, 0.90)):
        ra, dec = sky_at(item, fx * w, fy * h)
        out.append([round(fx * w, 2), round(fy * h, 2), round(ra, 4), round(dec, 4)])
    return out


def span_deg(item, w, h):
    far = 0.0
    for px, py in ((0, 0), (w, 0), (0, h), (w, h)):
        if item.get('proj') == 'eq':
            lon = math.radians((px - item['cx']) * item['kx'])
            lat = math.radians(-(py - item['cy']) * item['ky'])
            far = max(far, math.hypot(lon, lat))
            continue
        X = (px - item['cx']) * item['k']
        Y = -(py - item['cy']) * item['k']
        far = max(far, math.atan(math.hypot(X, Y)))
    return math.degrees(far) * 2


def fit_error(item, w, h, scale=None):
    """3점 정합(conart.js affine)으로 되돌렸을 때 9격자점이 실제 투영과 얼마나 어긋나는지(px)."""
    a = anchors(item, w, h)
    V = [vec(t[2], t[3]) for t in a]
    C = unit(np.sum(V, axis=0))
    up = np.array([1.0, 0.0, 0.0]) if abs(C[2]) > 0.9 else np.array([0.0, 0.0, 1.0])
    E = unit(np.cross(up, C))
    N = np.cross(C, E)
    Pp = []
    for v in V:
        d = float(np.dot(v, C))
        Pp.append((float(np.dot(v, E)) / d, float(np.dot(v, N)) / d))
    p0 = a[0]
    det = (a[1][0] - p0[0]) * (a[2][1] - p0[1]) - (a[2][0] - p0[0]) * (a[1][1] - p0[1])

    def solve(f):
        B = ((f[1] - f[0]) * (a[2][1] - p0[1]) - (f[2] - f[0]) * (a[1][1] - p0[1])) / det
        Cc = ((f[2] - f[0]) * (a[1][0] - p0[0]) - (f[1] - f[0]) * (a[2][0] - p0[0])) / det
        return [f[0], B, Cc]

    xf = solve([Pp[0][0], Pp[1][0], Pp[2][0]])
    yf = solve([Pp[0][1], Pp[1][1], Pp[2][1]])
    worst = 0.0
    for i in range(3):
        for j in range(3):
            px, py = w * i / 2.0, h * j / 2.0
            X = xf[0] + xf[1] * (px - p0[0]) + xf[2] * (py - p0[1])
            Y = yf[0] + yf[1] * (px - p0[0]) + yf[2] * (py - p0[1])
            v = C + X * E + Y * N
            ra, dec = sky_of(v)
            tru = sky_at(item, px, py)
            # 적경은 cos(적위)로 좁혀 각도로
            dra = (ra - tru[0] + 540) % 360 - 180
            err_deg = math.hypot(dra * math.cos(math.radians(dec)), dec - tru[1])
            if item.get('proj') == 'eq':            # kx 는 픽셀당 「도」
                worst = max(worst, err_deg / item['kx'])
            else:
                worst = max(worst, math.radians(err_deg) / item['k'])
    return worst


# ────────────────────────────────────────────────────────── 그리기 도우미
def star_glint(d, x, y, r, a):
    """천상열차분야지도식 별 표시 — 가운데 점 + 8방향 짧은 광선."""
    col = (255, 240, 208, a)
    d.ellipse([x - r * 0.42, y - r * 0.42, x + r * 0.42, y + r * 0.42], fill=col)
    for k in range(4):
        ang = math.pi / 4 * k
        dx, dy = math.cos(ang) * r, math.sin(ang) * r
        d.line([x - dx, y - dy, x + dx, y + dy], fill=(255, 236, 198, int(a * 0.55)),
               width=max(1, int(r * 0.16)))
    for k in range(4):
        ang = math.pi / 4 * k + math.pi / 8
        dx, dy = math.cos(ang) * r * 0.62, math.sin(ang) * r * 0.62
        d.line([x - dx, y - dy, x + dx, y + dy], fill=(255, 240, 210, int(a * 0.30)),
               width=max(1, int(r * 0.1)))


def cloud_curl(d, cx, cy, s, a, flip=1):
    """운문(雲紋) — 나선 하나 + 꼬리 한 줄."""
    pts = []
    for k in range(26):
        t = k / 25.0
        ang = math.pi * 1.7 * t
        rad = s * (1.0 - 0.62 * t)
        pts.append((cx + flip * math.cos(ang) * rad, cy - math.sin(ang) * rad))
    d.line(pts, fill=(255, 224, 170, a), width=max(1, int(s * 0.13)), joint='curve')
    d.line([cx + flip * s, cy, cx + flip * s * 1.9, cy - s * 0.28],
           fill=(255, 224, 170, int(a * 0.65)), width=max(1, int(s * 0.10)))


def seal(d, w, h, text, size_px, alpha=205, vertical=None):
    """한자 이름 인장 — 오른쪽 위 모서리. 1~2자는 세로, 3자 이상은 가로."""
    try:
        font = ImageFont.truetype(FONT, size_px)
    except Exception:
        font = ImageFont.load_default()
    pad = int(size_px * 0.20)
    if vertical is None:
        vertical = len(text) <= 2
    if vertical:
        cw, ch = size_px + pad * 2, size_px * len(text) + pad * 2
        bx, by = w - cw - int(w * 0.025), int(h * 0.025)
        d.rounded_rectangle([bx, by, bx + cw, by + ch], radius=int(size_px * 0.12),
                            outline=(255, 208, 150, 150), width=max(1, int(size_px * 0.035)),
                            fill=(255, 210, 150, 18))
        for i, chh in enumerate(text):
            bb = d.textbbox((0, 0), chh, font=font)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            d.text((bx + cw / 2 - tw / 2 - bb[0], by + pad + i * size_px + size_px / 2 - th / 2 - bb[1]),
                   chh, font=font, fill=(255, 234, 190, alpha))
    else:
        bb = d.textbbox((0, 0), text, font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        bx, by = w - tw - pad * 2 - int(w * 0.02), int(h * 0.02)
        d.rounded_rectangle([bx, by, bx + tw + pad * 2, by + th + pad * 2], radius=int(size_px * 0.12),
                            outline=(255, 208, 150, 150), width=max(1, int(size_px * 0.035)),
                            fill=(255, 210, 150, 18))
        d.text((bx + pad - bb[0], by + pad - bb[1]), text, font=font, fill=(255, 234, 190, alpha))


def draw_plate(item, stars, lines, name_h, W=PLATE):
    """성도 판 — 별·연결선·한자 인장."""
    w = h = W * SS
    k, cx, cy = item['k'], item['cx'] * SS, item['cy'] * SS
    plane = item['plane']

    def to_px(si):
        X, Y = plane[si]
        return cx + X / k * SS, cy - Y / k * SS

    # ① 광배 — 별자리 윤곽을 크게 번지게 한 은은한 금빛
    glow = Image.new('L', (w, h), 0)
    gd = ImageDraw.Draw(glow)
    for line in lines:
        pts = [to_px(s) for s in line if s in plane]
        if len(pts) > 1:
            gd.line(pts, fill=120, width=int(9 * SS), joint='curve')
    glow = glow.filter(ImageFilter.GaussianBlur(10 * SS))
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    gold = Image.new('RGBA', (w, h), GOLD_D + (255,))
    wash = Image.composite(gold, Image.new('RGBA', (w, h), (0, 0, 0, 0)), glow)
    a = np.asarray(wash).astype(np.float32)
    a[..., 3] *= 0.22                       # 광배는 아주 옅게
    img.alpha_composite(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA'))
    d = ImageDraw.Draw(img)

    # ② 연결선 — 금선
    for line in lines:
        pts = [to_px(s) for s in line if s in plane]
        if len(pts) > 1:
            d.line(pts, fill=(255, 214, 150, 150), width=max(2, int(1.7 * SS)), joint='curve')

    # ③ 별 — 밝은 별은 크게
    for si in plane:
        st = stars[si]
        x, y = to_px(si)
        mag = st[3] if len(st) > 3 else 4.0
        r = (11.5 if mag <= 2.0 else 9.5 if mag <= 3.5 else 7.6) * SS
        star_glint(d, x, y, r, 245 if mag <= 2.5 else 210 if mag <= 4 else 180)

    # ④ 인장 — 한자 이름
    if name_h:
        seal(d, w, h, name_h, int((46 if len(name_h) <= 2 else 28) * SS))

    # ⑤ 운문 — 아래 두 모서리에 작게
    cloud_curl(d, 40 * SS, h - 46 * SS, 17 * SS, 120, 1)
    cloud_curl(d, w - 44 * SS, h - 30 * SS, 11 * SS, 95, -1)
    return img.resize((W, W), Image.LANCZOS)


def draw_wall(name_h, square=False, W=320):
    """삼원 성곽 인장 — 성가퀴(垛口) 있는 성벽 + 문 + 한자 이름."""
    w = h = W * SS
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = w / 2.0, h / 2.0
    R = w * 0.335

    def ring(r, n, a, width):
        for i in range(n):
            t0 = 2 * math.pi * i / n
            t1 = 2 * math.pi * (i + 1) / n
            if square:
                # 네모 성벽 — 모서리를 둥글린 사각형 위의 점
                def pt(t):
                    c, s = math.cos(t), math.sin(t)
                    m = max(abs(c), abs(s))
                    return (cx + r * c / m * 0.95, cy + r * s / m * 0.95)
            else:
                def pt(t):
                    return (cx + r * math.cos(t), cy + r * math.sin(t))
            d.line([pt(t0), pt(t1)], fill=(255, 214, 152, a), width=width, joint='curve')

    ring(R, 72, 165, int(2.2 * SS))                  # 바깥 성벽
    ring(R * 0.90, 72, 90, int(1.2 * SS))            # 안쪽 성벽
    # 성가퀴 — 바깥으로 짧은 톱니
    n = 40
    for i in range(n):
        t = 2 * math.pi * i / n
        if square:
            c, s = math.cos(t), math.sin(t)
            m = max(abs(c), abs(s))
            p0 = (cx + R * c / m * 0.95, cy + R * s / m * 0.95)
            p1 = (cx + R * 1.06 * c / m * 0.95, cy + R * 1.06 * s / m * 0.95)
        else:
            p0 = (cx + R * math.cos(t), cy + R * math.sin(t))
            p1 = (cx + R * 1.045 * math.cos(t), cy + R * 1.045 * math.sin(t))
        d.line([p0, p1], fill=(255, 208, 148, 120), width=int(1.6 * SS))
    # 문 — 아래쪽 두 곳을 벽 없이 끊고 문틀을 세웁니다
    for gate_t in (math.pi * 0.5, math.pi * 1.5):
        gx = cx + R * math.cos(gate_t)
        gy = cy + R * math.sin(gate_t)
        d.arc([gx - R * 0.13, gy - R * 0.13, gx + R * 0.13, gy + R * 0.13],
              start=0, end=360, fill=(255, 222, 170, 130), width=int(1.4 * SS))
    # 안쪽 — 한자 이름을 세로로
    try:
        fs = int(44 * SS) if len(name_h) <= 2 else int(30 * SS)
        font = ImageFont.truetype(FONT, fs)
    except Exception:
        font = ImageFont.load_default()
    if len(name_h) <= 2:
        for i, chh in enumerate(name_h):
            bb = d.textbbox((0, 0), chh, font=font)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            d.text((cx - tw / 2 - bb[0], cy - fs * len(name_h) / 2 + i * fs + (fs - th) / 2 - bb[1]),
                   chh, font=font, fill=(255, 234, 190, 220))
    else:
        bb = d.textbbox((0, 0), name_h, font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.text((cx - tw / 2 - bb[0], cy - th / 2 - bb[1]), name_h, font=font, fill=(255, 234, 190, 215))
    cloud_curl(d, w * 0.18, h * 0.82, 9 * SS, 90, 1)
    cloud_curl(d, w * 0.83, h * 0.20, 7 * SS, 80, -1)
    return img.resize((W, W), Image.LANCZOS)


def hero_image(src, W=380, rotate=0):
    """검정 배경 선화 PNG → 투명 PNG. 검정 = 알파 0, 금빛은 그대로."""
    im = Image.open(src).convert('RGB')
    if rotate:
        # 주작처럼 세로로 선 그림은 돌려 머리를 왼쪽으로 (반시계 = 위가 왼쪽으로)
        im = im.rotate(rotate, expand=True, resample=Image.BICUBIC)
    a = np.asarray(im).astype(np.float32)
    mx = a.max(axis=2)
    alpha = np.clip((mx - 7.0) * 1.24, 0, 255)
    rgb = np.clip(a * 1.07 + np.array([5.0, 1.0, -2.0]), 0, 255)
    img = Image.fromarray(np.dstack([rgb, alpha]).astype(np.uint8), 'RGBA')
    bb = img.getbbox()
    if bb:
        img = img.crop(bb)
    w, h = img.size
    s = W / max(w, h)
    img = img.resize((max(1, int(round(w * s))), max(1, int(round(h * s)))), Image.LANCZOS)
    # 알파를 32단계로 — 파일이 절반쯤 줄고 눈에는 티가 나지 않습니다
    px = np.asarray(img).astype(np.float32)
    px[..., 3] = np.round(px[..., 3] / 8.0) * 8.0
    return Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), 'RGBA')


# ────────────────────────────────────────────────────────── 목록
MANSIONS = ['%02dA' % i for i in range(1, 29)]

BEASTS = [
    # (id, 이름, 한자, 수 범위, 원본, 원본 회전°, 머리 쪽 수)
    #   회전 — 주작 그림만 세로형(머리 위·꼬리 아래)이라 90° 돌려 머리를 왼쪽로.
    #   머리 쪽 — 백호만 삼수(參) 쪽이 머리입니다(奎 = 兩髀之閒, 꼬리 끝).
    ('qinglong', '동방 청룡', '靑龍', range(1, 8), 'beast_qinglong.png', 0, 'g0'),
    ('xuanwu', '북방 현무', '玄武', range(8, 15), 'beast_xuanwu_clean.png', 0, 'g0'),
    ('baihu', '서방 백호', '白虎', range(15, 22), 'beast_baihu.png', 0, 'g1'),
    ('zhuque', '남방 주작', '朱雀', range(22, 29), 'beast_zhuque.png', 90, 'g0'),
]
BEAST_KY = 0.5        # 세로/가로 배율 하한 — 7수 본체 띠(7~12:1)에 맞춰 눌러 앉힐 때
BEAST_PAD = (1.0, 1.05)
HERO_CONS = [('09A', 'hero_gyeonwoo.png', 13.0), ('09E', 'hero_jiknyeo.png', 11.0)]
PLATE_EXTRA = ['P01', 'P37', 'P17', 'P27', '02B', '19H', '13G', '10R', 'H16']
WALLS = [('jami', ['P05', 'P06'], '자미원', '紫微垣', False),
         ('taemi', ['S01', 'S02'], '태미원', '太微垣', True),
         ('cheonsi', ['H01', 'H02'], '천시원', '天市垣', True)]


def main():
    D = load_eastern()
    stars, cons = D['stars'], D['cons']
    by_id = {c['i']: c for c in cons}
    OUT.mkdir(parents=True, exist_ok=True)
    items, report, skipped = {}, [], []

    def star_pairs(ids):
        out = []
        for ci in ids:
            for line in by_id[ci]['p']:
                for si in line:
                    out.append((si, vec(stars[si][1], stars[si][2])))
        return out

    def emit(iid, kind, name, hj, img, item, rank):
        w, h = img.size
        img.save(OUT / (iid + '.png'), optimize=True)
        err = fit_error(item, w, h)
        cra, cdec = sky_of(item['C'])
        items[iid] = {'kind': kind, 'name': name, 'hj': hj, 'w': w, 'h': h,
                      'ra': round(cra, 3), 'dec': round(cdec, 3),
                      'a': anchors(item, w, h), 'span': round(span_deg(item, w, h), 1), 'rank': rank}
        if item.get('proj') == 'eq':            # 사신수 — 회전 등거리 투영(앱이 이 값을 씁니다)
            ara, adec = sky_of(item['E'])
            items[iid].update({'proj': 'eq', 'c': [round(cra, 3), round(cdec, 3)],
                               'ax': [round(ara, 3), round(adec, 3)],
                               'kx': round(item['kx'], 6), 'ky': round(item['ky'], 6),
                               'cx': round(item['cx'], 2), 'cy': round(item['cy'], 2)})
        if err is not None:
            items[iid]['err'] = round(err, 2)
        report.append((iid, name, w, h, items[iid]['span'], (OUT / (iid + '.png')).stat().st_size,
                       items[iid].get('err')))

    # ── ① 사신수 — 28수 본체(7수) 별 좌표로 중심·크기·머리/꼬리 방향을 다시 잡습니다 (v3.157)
    for cid, name, hj, mans, src, rot, head_end in BEASTS:
        ids = ['%02dA' % n for n in mans]          # 본체 7수만 — 부속 성좌는 빼야 중심이 안 내려갑니다

        def con_c(ci):
            return unit(np.mean([v for _, v in star_pairs([ci])], axis=0))
        pts = np.array([v for _, v in star_pairs(ids)])
        hc, tc = (con_c(ids[0]), con_c(ids[-1])) if head_end == 'g0' else (con_c(ids[-1]), con_c(ids[0]))
        C = centre_of(pts)
        for _ in range(4):                         # 그림 상자 가운데 = 별 본체 상자 가운데 (3~4회면 수렴)
            A = unit((tc - hc) - float(np.dot(tc - hc, C)) * C)
            B = np.cross(C, A)
            lon = np.degrees(np.arctan2(pts @ A, pts @ C))
            lat = np.degrees(np.arcsin(np.clip(pts @ B, -1, 1)))
            lo = math.radians((lon.max() + lon.min()) / 2.0)
            la = math.radians((lat.max() + lat.min()) / 2.0)
            nC = unit(C * math.cos(la) * math.cos(lo) + A * math.cos(la) * math.sin(lo) + B * math.sin(la))
            if float(np.linalg.norm(nC - C)) < 1e-9:
                break
            C = nC
        A = unit((tc - hc) - float(np.dot(tc - hc, C)) * C)
        B = np.cross(C, A)
        lon = np.degrees(np.arctan2(pts @ A, pts @ C))
        lat = np.degrees(np.arcsin(np.clip(pts @ B, -1, 1)))
        span_x, span_y = float(lon.max() - lon.min()), float(lat.max() - lat.min())
        img = hero_image(SRC / src, rotate=rot, W=560)   # 100° 넘게 펴는 그림이라 결을 살립니다
        w, h = img.size
        kx = span_x / (w * BEAST_PAD[0])                     # 픽셀당 도
        ky_need = span_y / (h * BEAST_PAD[1])
        # 성도 띠(7~12:1)는 그림(1.1~1.7:1)보다 훨씬 길죽합니다. 둘 다 만족할 수는 없으니
        # ① 길이는 7수 본체에 꼭 맞추고 ② 세로 왜곡은 「본체 띠에 맞춘 값」과 「그림 원래 비율」의
        # 기하평균으로 잡습니다(= 왜곡 √배, 띠 밖으로 조금 넘침). 0.5 아래로는 눌러도 뭉개져서 안 됩니다.
        r = ky_need / kx
        ky = kx * min(1.0, max(BEAST_KY, math.sqrt(r) if r > 0 else 1.0))
        item = dict(C=C, E=A, N=B, plane={}, proj='eq', kx=kx, ky=ky,
                    cx=w / 2.0 - ((lon.max() + lon.min()) / 2.0) / kx,
                    cy=h / 2.0 + ((lat.max() + lat.min()) / 2.0) / ky)
        emit(cid, 'beast', name, hj, img, item, 1)
        items[cid]['chain'] = [round(span_x, 1), round(span_y, 1)]
        items[cid]['head'] = head_end

    # ── ② 견우 · 직녀 (일러스트)
    for ci, src, span in HERO_CONS:
        c = by_id[ci]
        pairs = star_pairs([ci])
        item = geometry(pairs, 384, min_span=MIN_SPAN)
        C = item['C']
        img = hero_image(SRC / src)
        w, h = img.size
        k = math.tan(math.radians(span) / 2) / (w / 2.0)
        emit(ci, 'hero', c['n'], c['h'], img,
             dict(C=C, E=item['E'], N=item['N'], plane=item['plane'], k=k, cx=w / 2.0, cy=h / 2.0), 1)

    # ── ③ 성도 판 — 28수(09A 는 일러스트) + 큰 성좌
    for ci in [m for m in MANSIONS if m != '09A'] + PLATE_EXTRA:
        c = by_id.get(ci)
        if not c or not c['p']:
            continue
        item = geometry(star_pairs([ci]), PLATE)
        sp = span_deg(item, PLATE, PLATE)
        if sp > MAX_SPAN:
            skipped.append((ci, c['n'], round(sp, 1)))
            continue
        img = draw_plate(item, stars, c['p'], c['h'])
        emit(ci, 'plate', c['n'], c['h'], img, item, c['r'])

    # ── ④ 삼원 성곽 인장
    for gid, ids, name, hj, square in WALLS:
        pairs = star_pairs(ids)
        # 성곽 인장은 한자 이름이 읽히도록 회전 없이(phi=0) — 하늘의 북쪽이 인장의 위쪽
        item = geometry(pairs, 320, min_span=24.0, phi=0.0)
        # 성곽 인장은 벽 한가운데에 24° 크기로
        k = math.tan(math.radians(24.0) / 2) / (160.0)
        item = dict(item, k=k, cx=160.0, cy=160.0)
        img = draw_wall(hj, square)
        emit(gid, 'wall', name, hj, img, item, 1)

    index = {
        'v': '2026-12-13.1',
        'src': 'Stellarium skycultures/korean 별 좌표 + 동양 전통 선화(tools/eastart-src)',
        'count': len(items), 'cons': len(cons), 'skipped': skipped, 'items': items,
    }
    (OUT / 'index.json').write_text(json.dumps(index, ensure_ascii=False, separators=(',', ':')),
                                    encoding='utf-8')
    tot = sum(r[5] for r in report)
    print('%-8s %-10s %5s %5s %6s %7s %6s' % ('id', '이름', 'w', 'h', 'span', 'KB', 'err'))
    for r in report:
        print('%-8s %-10s %5d %5d %6.1f %7.1f %6s' % (r[0], r[1], r[2], r[3], r[4], r[5] / 1024,
                                                     '' if r[6] is None else '%.1f' % r[6]))
    print('\n%d개 그림 · %.2f MB · index %.1f KB' % (len(items), tot / 1048576,
                                                    len((OUT / 'index.json').read_bytes()) / 1024))
    if skipped:
        print('판 생략(넓게 퍼진 성좌 → 앱 문양층):', skipped)


if __name__ == '__main__':
    main()
