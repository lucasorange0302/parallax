## 2026-12-24 00시 대규모 업데이트 (44.95) — 💧 구름 패널 밖 ☔ 이모지까지 인라인 SVG 물방울(.cc-drop)로 통일 — 「오늘 밤」 근거 배지·사이드 구름 값·추천 밤 목록 · ✍ 안내 문구 32차 다듬기 — 학습관 심화 10줄 1,605 → 1,494자(6.9%↓) · 명소 URL 33/34(404 0 · 합천 황매산 연결 끊김) · 최종 확인일 2026.12.24 · Supabase 0/0/0 — 캐시 `2026-12-24.0` · 검사 29개 — 「v3.243」

00시 대규모 회차(실행 00:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.242 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림(숨은 라이브 `section-head`·`hero-sky` 계측 한계) · 글자 겹침 24(인라인 `<b>` 줄 상자 계측 한계) · 44px 미만 누름 표적 0(실험실 화살표 1건) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·2·3건 제외) · axe-core 위반 20노드(`meta-viewport` 20 고정)를 확인하고, 구름 패널 밖에 남아 있던 **☔ 이모지** 세 자리를 인라인 SVG 물방울로 통일하고 **안내 문구 32차**를 다듬었습니다.

### ① 💧 구름 패널 밖 ☔ 이모지 → 인라인 SVG 물방울(.cc-drop) — 근거 배지 8.7×11 → 7.5×10.6px · 사이드 구름 값 10.9×14 → 8×11.2px · 추천 밤 9.8×12 → 7.5×10.6px
- 실측(수정 전 v3.242 실서버 · 비·눈 mock 21시 0.8mm 70% · 23시 0.3mm 65%, 추천 밤은 30일 모두 비 stub): 「오늘 밤」 근거 배지 `.sb-rain` 의 `☔` 는 **8.7×11px**(360)·8.8×11px(390) · 사이드 구름 값 `#heroCloud` 의 `☔` 는 **10.9×14px** · 추천 밤 목록 `.bn-meta` 의 `☔` 는 **9.8×12px** 로 글꼴 폴백 글리프였습니다.
- → `app.js` v3.243: `CC_DROP` 인라인 SVG(viewBox `0 0 10 14` · `aria-hidden="true"` · `focusable="false"`)를 ① `rainShortHtml`(`.sb-rain-ic`) ② `#heroCloud`(`.hc-rain` 한 덩어리 nowrap · `innerHTML`) ③ `renderBestNights`(`.bn-rain`)에 씁니다.
- → `app.js` v3.243: 플랜 공유 텍스트의 `☔ 강수: 확률 …` → 「강수: 확률 …」 한글 표기(텍스트 공유는 이모지 대신 글자로).
- → `styles.css` v3.243: `.sb-rain-ic .cc-drop` 7.5×10.6px · `.hc-rain-ic .cc-drop` 8×11.2px · `.bn-rain .cc-drop` 7.5×10.6px · fill `#9fc2f4`(레드라이트 `#ffb08a`) · `.sb-rain`·`.hc-rain`·`.bn-rain` `white-space: nowrap`.
- 실측(수정 뒤 로컬 · 비·눈 mock): 근거 배지 물방울 **7.5×10.6px**(8.7×11 → 7.5×10.6) · 「1.1mm · 15%」 · 근거 줄 2줄 32.2px(360)·33.2px(390) 유지 · 사이드 **8×11.2px**(10.9×14 → 8×11.2) · 「42% · 조금 구름 · 15% 1.1mm」 2줄 유지 · `.hc-rain` 1줄(nowrap — 물방울이 「15% 1.1mm」와 함께 줄을 바꿔 줄 끝에 홀로 남지 않음) · 추천 밤 **7.5×10.6px**(9.8×12 → 7.5×10.6) · 「…구름 40% · 비 가능」 1줄 18px 유지 · `☔` 글자 0 · `💧` 글자 0 · 넘침 0 (360·390·1280 + 390 레드라이트).
- 레드라이트 390: 근거 배지·사이드·추천 밤 물방울 모두 `rgb(255,176,138)` · 일반 `rgb(159,194,244)` · 모든 물방울 `aria-hidden="true"`.

### ② ✍ 안내 문구 32차 다듬기 — 학습관 심화 10줄 1,605 → 1,494자(6.9%↓)
- `learn-plus.js` 초등·중등 심화 설명 10줄: 태양 고도가 계절을 만듭니다 200→185 · 지구가 태양에 가장 가까운 때는 겨울입니다 144→135 · 철마다 대표 별자리 219→206 · 북극성은 왜 움직이지 않을까 169→157 · 크기와 거리의 감각 148→136 · 삭망월이 항성월보다 긴 이유 142→130 · 일식이 매달 일어나지 않는 이유 189→172 · 개기일식 7분 30초의 한계 129→119 · 등급 간격과 밝기 비 111→105 · 겉보기 등급과 절대 등급 154→136.
- 유지: **서울 기준 약 76° · 약 29° · 1㎡ · 14시간 30분 · 9시간 30분 · 1억 4700만 km · 1억 5200만 km · 약 3% · 23.5° · 사자자리(레굴루스)·처녀자리(스피카)·목동자리(아르크투루스) · 여름철 대삼각형 · 오리온자리(베텔게우스·리겔) · −1.46등 · 약 0.7° · 15° · 30분 이상 · 지름 24cm · 2mm · 26m · 12m · 780m · 27.32일 · 27° · 27.32 × 360/360−27 ≈ 29.53일 · 약 5.1° · 2만km · 약 18년 11일(사로스 주기) · 약 270km · 7분 32초 · 100만 K · 2.512배 · 100^(1/5) · 100배 · 10pc(32.6광년) · m − M = 5 log₁₀(d/10) · m = −26.7 · 4.8등급** — 숫자·공식·조건·이름 그대로.
- 기존 테스트가 고정한 구절은 바꾸지 않았습니다(테스트가 붙든 12자 창 전부 새 문장에 그대로 있음).

### ③ 📅 관측 명소 34곳 URL — 200 33/34(404 0 · 합천 황매산 연결 끊김) · 최종 확인일 2026.12.24
- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 만 연결이 끊김(RemoteDisconnected, 이전 회차와 같은 지자체 서버 도달 불가) → 404·폐쇄 확인 없어 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.24**로 갱신 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(아래 ⑤).

### ④ 🗄 Supabase 대기 0/0/0 — 공개 시드 글 1 · 댓글 0 · sky_photos 0행
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1(「공유 게시판을 열었습니다 — 이렇게 쓰면 좋아요」) · 공개 댓글 0 · sky_photos 0행 그대로(시드 글·시험 사진 삭제 없음).

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3243.py` **29검사**(판·소스 11 · 실화면 비·눈 mock·추천 밤 stub 10 · 오늘 밤=달력 1 · 지켜진 것 7) — **로컬 29/29 · Vercel 29/29 · GitHub Pages 29/29**.
- 회귀(로컬, 1개씩 순차): `test_v3224` **38/38** · `test_v3139` **74/74** · `test_v3212` **44/44** · `test_v3239` **25/25** · `audit_flows_1213` **30/30** · `audit_v3152` **문제 묶음 0개**. `test_v3242` **28/32**(4건 — B3·B4·B5·D7 이 열려 있는 Open-Meteo 실예보에 의존) · `test_v3241`·`test_v3240` 은 실예보 미수신으로 중간 중단(각 A 12/12 통과) — 이 회차 로컬 브라우저에서 Open-Meteo 가 **HTTP 429 Daily API request limit exceeded** 를 돌려주어 예보가 「예보 연결 실패」가 된 환경 조건입니다(같은 회차 실서버 C1 은 「맑은 하늘 가정」 가지로 일치 확인). 그 밖의 옛 회차(`test_v3200`~`test_v3238` 등)는 재실행하지 못했습니다 — 기대값은 버전·캐시·공지·README·CSS 끝만 일괄 갱신.
- 기대값 이동: `test_v3200`~`test_v3242`(APP_PATCH 153 · 캐시 `2026-12-24.0` · v3.243 · README 00시 · 공지 215개 · `"n": "44.95"` · `"i": ` 215 · 생성 2026-12-24 · 최종 확인일 2026.12.24 · CHECKED 2026-12-24 · CSS 끝 `body.red .bn-rain .cc-drop { fill: #ffb08a; }`).
- 실서버: `test_v3243` **29/29**(Vercel)·**29/29**(GitHub Pages). C1 은 「지수 21=21점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 맑은 하늘 가정(예보 연결 실패 — Open-Meteo 429)」 일치.
- `sw.js` `2026-12-24.0` · 앱 `v3.243`(APP_PATCH 153) · 공지 215개 · 코드 커밋 **`6a6261d`** · Vercel·GitHub Pages **HTTP 200 + v3.243 + `2026-12-24.0`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3243/hashes.json`) — app.js `502585ca3ce7` · styles.css `f21fc4466a8d` · sw.js `067009bf22c9` · index.html `287e0fc0fb94` · mobile.html `de82ee5dc2f5` · desktop.html `889d252b9a66` · data-notices.js `0ec40c8035d6` · data.js `f36e3e6fe00a` · learn.js `08075f43b3d4` · 패럴랙스지도.html `a2e10a7a0b2c` · layout-mobile.css `d797108a3cef` · records.js `344466a00f2a` · space-ui.js `f785c17d1a85`.
- 스크린샷 `/workspace/screenshots/v3243/`: `vercel_card_390.png`(요약 카드 근거 배지 💧 1.1mm · 15%) · `vercel_card_cloud_390.png`(사이드 구름 값 💧 15% 1.1mm) · `vercel_cloud_panel_390.png`(구름 패널 비·눈 예보) · `vercel_best_nights_390.png`(추천 밤 💧 비 가능) + `pages_*` 4장 + 로컬 `after_card_*`·`after_spots_*`·`before_spots_*` + 실측 json(`probe_before.json`·`overlap_before.json`·`axe_before.json`·`spots_after.json`·`hashes.json`) + 로그(`test_v3243_*.log`·`reg_*.log`·`probe_before_*.log`·`overlap_before.log`·`axe_before.log`·`spots_*.log`·`sites_after.log`·`hashes.log`).
- 실서버 대표 스크린샷은 이 회차에 로컬 브라우저의 Open-Meteo 가 일일 한도(HTTP 429)라 비·눈 표시가 실제로 뜨지 않아, **Vercel·Pages 실서버 판에 비·눈 예보 응답만 mock 으로 넣어** v3.243 표시를 찍었습니다(서버 파일·버전은 실서버 것 그대로; mock 은 `api.open-meteo.com` 응답만).

## 2026-12-23 22시 대규모 업데이트 (44.94) — 💧 구름 패널 비·눈 표시 정리 — 글꼴 폴백 4.8px 💧·☔ → 인라인 SVG 물방울(.cc-drop) · 360 범례 「강수량)」 외톨이 줄 83.7→65.3px · ✍ 안내 문구 31차 다듬기 — 용어사전 29줄 2,113 → 1,949자(7.8%↓) · 명소 URL 33/34(404 0 · 합천 황매산 연결 끊김) · Supabase 0/0/0 — 캐시 `2026-12-23.8` · 검사 32개 — 「v3.242」

22시 대규모 회차(실행 22:08~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.241 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림(숨은 라이브 `section-head`·`hero-sky` 계측 한계) · 글자 겹침 23(인라인 `<b>` 줄 상자 계측 한계) · 44px 미만 누름 표적 0(접힌 `details` 안 「원리」 링크 1건 · 실험실 화살표 1건) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·2·3건 제외) · axe-core 위반 20노드(`meta-viewport` 20 고정)를 확인하고, 구름 패널의 **비·눈 표시** 가 글꼴 폴백에서 폭 4.8px 로 잦아들어 읽히지 않던 것을 인라인 SVG 물방울로 정리하고 **안내 문구 31차**를 다듬었습니다.

### ① 💧 구름 패널 비·눈 표시 — 글꼴 이모지 💧·☔ → 인라인 SVG 물방울(.cc-drop)
- 실측(수정 전 v3.241 실서버): 구름 범례의 `💧`('비·눈')은 글리프 상자 **4.8×11px**(11px 글자 높이에 폭 4.8px 의 가는 단색 글리프 — 글꼴 폴백), 비·눈 예보 줄의 `☔`는 **9.8×12px** 로 그려져 360·390·768·1024·1280 모든 폭에서 읽히지 않았습니다. 비 오는 시각 표시 `.cc-wet` 의 `💧` 는 9.6px 글자였습니다.
- → `app.js` v3.242: `CC_DROP` 인라인 SVG(viewBox `0 0 10 14` · `aria-hidden="true"` · `focusable="false"`)를 두고 ① 비·눈 예보 줄(`.cc-rainline`) ② 비 오는 시각 표시(`.cc-wet`) ③ 비 오는 밤 알약(`.cloud-pill`)에 씁니다. `.cc-rainline` 은 flex 라 아이콘과 글자를 한 `<span>` 에 묶었습니다.
- → `index.html` v3.242: 범례 `비·눈` 칸을 `<span class="cc-lg-rain"><svg class="cc-drop" …></svg>비·눈 (파란 기둥 = 강수량)</span>` 로. 낱말도 차트 안내(`파란 기둥 = 강수량`)와 같게 「막대」→「기둥」.
- → `styles.css` v3.242: `.cc-drop` 8.5×12px fill `#86aefc`(레드라이트 `#ff9a6e`) · 예보 줄 `#9cc6ff` · 마른 날 `var(--faint)` · 시각 표시 7×9.8px · 알약 7×10px.
- 실측(수정 뒤): 범례 물방울 **8.5×12px**(4.8×11 → 8.5×12) · 예보 줄 8.5×12px · 시각 표시 7px(24px 칸 넘침 0) · 알약 7×10px · `💧`·`☔` 글자 0 · 차트 안 11.2px 미만 글자 0 · 레드라이트 범례 `rgb(255,154,110)` · 예보 줄 `rgb(255,176,138)` · 문서 넘침 0 (360·390·768·1024·1280 + 비·눈 mock 360·390·1280).

### ② 📏 360 범례 「비·눈 (파란 기둥 = 강수량)」 한 줄로 — 83.7 → 65.3px
- 실측(수정 전 v3.241 실서버 360): 모바일 범례는 두 열(153px) 격자인데 「비·눈 (파란 막대 = 강수량)」이 153px 을 넘겨 **두 줄**(36.8px)이 되어 「강수량)」만 둘째 줄에 떨어졌습니다(범례 83.7px · 390 은 65.3px).
- → `styles.css` v3.242: `html[data-layout="mobile"] .cloud-legend .cc-lg-rain { grid-column: 1 / -1; }` — 비·눈 칸이 두 열을 다 씁니다(360: 314px · 390: 338px).
- 실측(수정 뒤): 360 범례 **83.7 → 65.3px**(-18.4px) · 「비·눈」 칸 **1줄** · 390 65.3px 유지 · 768·1024 1줄(19.2px) · 1280 2줄(44.3px) · 넘침 0.

### ③ ✍ 안내 문구 31차 다듬기 — 용어사전 29줄 2,113 → 1,949자(7.8%↓)
- 용어사전 29줄(`data.js` `D.glossary` easy): 자오선 68→61 · 남중 60→53 · 색온도 74→71 · 삭망 71→66 · 상현·하현 95→77 · 세차운동 70→65 · 바로우 렌즈 56→51 · 경위대 64→55 · 적도의 87→76 · 오토가이드 59→51 · 투명도 84→80 · 로돕신 84→82 · 500 법칙 95→88 · NPF 법칙 98→94 · 스태킹 84→79 · 노출 3요소 74→70 · 초신성 69→64 · 은하 분류 52→51 · 은하수 57→54 · 쌍성 59→54 · 외계행성 69→67 · 도플러 효과 61→58 · 유성체·유성·운석 69→62 · 유성우·유성폭풍 62→59 · 황도 54→51 · 충 77→73 · 식분 76→68 · 슈퍼문 106→98 · 메시에 목록·NGC 79→71.
- 유지: **25,800년 · 1만 년 · 7일 · 2배·3배 · 3800~4500K · 500 ÷ (초점거리 × 크롭계수) · (35 × f값 + 30 × 픽셀피치µm) ÷ 초점거리mm · 110개 · √N분의 1 · ZHR이 1,000 이상 · 약 10% 이내 · 근지점 · M31=안드로메다은하 · M42=오리온 대성운 · 극축 정렬 · 상현 · 하현 · 수 분 이상** — 숫자·조건·이름 그대로. 기존 회차 테스트가 고정한 구절은 건드리지 않았습니다(천구 「하늘을 둘러싼 거대한 구」 등).

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0
- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 만 연결이 끊김(RemoteDisconnected, 이전 회차와 같은 지자체 서버 도달 불가) → 404·폐쇄 확인 없어 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(아래 ⑤).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3242.py` **32검사**(판·소스 13 · 실화면 비·눈 표시 11 · 오늘 밤=달력 1 · 지켜진 것 7) — **로컬 32/32**.
- 회귀(로컬, 1개씩 순차): `test_v3241` **30/30** · `test_v3240` **25/25** · `test_v3239` **25/25** · `test_v3238` **27/27** · `test_v3224` **38/38** · `test_v3139` **74/74** · `test_v3212` **44/44** · `audit_flows_1213` **30/30** · `audit_v3152` **문제 묶음 0개**. (그 밖의 옛 회차 테스트는 이번 회차에 재실행하지 못했습니다 — 기대값은 버전·캐시·공지·README·CSS 끝만 일괄 갱신.)
- 기대값 이동: `test_v3200`~`test_v3241`(APP_PATCH 152 · 캐시 `2026-12-23.8` · v3.242 · README 22시 · 공지 214개 · `"n": "44.94"` · `"i": ` 214 · 단일 파일판 APP_PATCH 152 · CSS 끝 `.cc-lg-rain` 모바일 두 열 규칙).
- 실서버: `test_v3242` **32/32**(Vercel)·**32/32**(GitHub Pages). 실서버 C1 은 「지수 16=16점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 29% · 조금 구름」 일치. 실서버 390·360·1280 범례 — 물방울 8.5×12 · 「비·눈 (파란 기둥 = 강수량)」 · 360 한 줄(65.3px) · 💧 0 · 넘침 0.
- `sw.js` `2026-12-23.8` · 앱 `v3.242`(APP_PATCH 152) · 공지 214개 · 코드 커밋 **`3c853b0`** · Vercel·GitHub Pages **HTTP 200 + v3.242 + `2026-12-23.8`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3242/hashes.json`) — app.js `2c2245dc1efd` · styles.css `650392da8a4a` · sw.js `abd298fab10c` · index.html `2e4db503f509` · mobile.html `26c3f15829b2` · desktop.html `6c83b321723e` · data-notices.js `6aa67252bc2a` · data.js `f36e3e6fe00a` · learn.js `08075f43b3d4` · 패럴랙스지도.html `2204f6a38552` · layout-mobile.css `d797108a3cef` · records.js `344466a00f2a` · space-ui.js `f785c17d1a85`.
- 스크린샷 `/workspace/screenshots/v3242/`: `vercel_cloud_legend_390.png`(물방울 범례 · 「강수 예보 없음」 물방울 · 19시 기준) · `vercel_cloud_panel_390.png` · `vercel_cloud_legend_360.png`(범례 한 줄) · `vercel_cloud_legend_1280.png` + `pages_*` 4장 + 로컬 `before_legend_*.png`·`after_legend_*.png`·`after_wet_*.png` + 실측 json(`probe_before.json`·`probe_sweep.json`·`legend_before.json`·`legend_after.json`·`wet_after.json`·`overlap_before.json`·`axe_before.json`·`sites_after.json`·`hashes.json`) + 로그(`test_v3242_*.log`·`reg_*.log`·`legend_*.log`·`wet_after.log`·`hashes.log`).

## 2026-12-23 20시 대규모 업데이트 (44.93) — 🎯 「밤 전체로」 ↔ 막대 시각 숫자 겹침 해소 — 머리줄 44px(늘) · 「밤 전체로」 73×44 누름 면·보이는 알약 22px · 03·04·05 겹침 4→0 · 고른 시각 「19시 기준」 강조 · ✍ 안내 문구 30차 다듬기 — 25줄 2,792 → 2,625자(6.0%↓) · 명소 URL 33/34(404 0 · 합천 황매산 연결 끊김) · Supabase 0/0/0 — 캐시 `2026-12-23.7` · 검사 30개 — 「v3.241」

20시 대규모 회차(실행 20:08~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.240 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림(숨은 라이브 `section-head`·`hero-sky` 계측 한계) · 글자 겹침 23(인라인 `<b>` 줄 상자 계측 한계) · 초점 누락 28(공지 `.nt-open` — 테두리는 부모 카드에 그려짐) · 44px 미만 누름 표적 0(접힌 `details` 안 「원리」 링크 1건은 펼치면 44×44) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·2·3건 제외) · axe-core 위반 20노드(`meta-viewport` 20 고정)를 확인하고, 시각을 고른 뒤에만 나타나는 **「밤 전체로」 버튼의 44px 누름 면이 막대 그래프 시각 숫자 위로 넘쳐 겹치던 결함**을 레이아웃 재배치로 해소하고 **안내 문구 30차**를 다듬었습니다.

### ① 🎯 「밤 전체로」(.cc-sc-all) ↔ 막대 발치 시각 숫자(.cc-h) 겹침 해소 — 겹침 0px(5기기)
- 실측(수정 전 v3.240 실서버): 「밤 전체로」는 `min-height:44px` + 위쪽 `margin-top:-20.6px` 라 44px 누름 면이 머리줄 위로 20.6px 넘쳤고, 그 위 14px 에 있는 막대 발치 시각 숫자(`.cc-h`)와 **6.6px 세로로 겹쳤습니다** — 360: 03(6.4×6.6)·04(11.7×6.6)·05(11.7×6.6)·06(5.8×6.6) 4개 / 390: 03·04·05 3개 / 768: 22·23 2개 / 1024: 22·23 2개 / 1280: 00·01 2개. 숫자 아래칸 `elementFromPoint` 가 버튼으로 가려진 자리 360 04·05 · 390 03·04 · 768 22·23 · 1024 23 · 1280 00·01. 아래 「지수 칸」 줄과의 간격은 1px 뿐이었습니다.
- → `styles.css` v3.241: `.cc-score-head { min-height:44px; align-items:center; margin:8px 0 5px }` — 머리줄이 **늘 44px** 을 차지하고 세로 가운데로 정렬합니다. `.cc-sc-all { position:relative; margin:0 0 0 auto; background:none; border-color:transparent }` — 위쪽 -20.6px 여백을 없애고 버튼을 머리줄 **오른쪽 끝**에 둡니다(누름 면 73×44px 유지). 보이는 알약은 `.cc-sc-all::before` 로 위아래 9px 씩 들어간 **22px** 만 그려 예전 알약 크기·모양 그대로, 호버·레드라이트 배경도 `::before` 를 따릅니다.
- → `app.js` v3.241: 머리줄에 `is-picked` 클래스 · 고른 시각 안내를 `<strong class="cc-pick-h">19시 기준</strong>` 로 감쌉니다. 「밤 전체로」 클릭 뒤 초점을 띠 기준 칸(`.cc-sc[data-abs][tabindex="0"]`)으로 되돌리는 동작과 ←→ 키 이동은 그대로입니다.
- 실측(수정 뒤 로컬): 360·390·768·1024·1280 모두 머리줄 **44px(reset·picked 동일)** · 「밤 전체로」 **73×44px** · 머리줄 안 · 위 시각 숫자 간격 **10px**(겹침 **0px**) · 아래 지수 칸 간격 **5px**(겹침 **0px**) · 시각 숫자·값·지수 칸 겹침 **0 / 0 / 0** · `elementFromPoint` 가림 **0** · ±19px 4방향 hit44 **통과** · 지수 칸 top 변화 **0.0px**(reset→picked) · 보이는 알약 `::before` **22px** · 넘침 0.
- 초점·키보드: 「밤 전체로」 클릭 뒤 `document.activeElement` = `BUTTON.cc-sc[t1][data-abs=19][tabindex=0]`(BODY 아님) · Enter 선택 → ArrowRight 20시 → ArrowLeft 19시 모두 초점 유지. 레드라이트 390: 「19시 기준」 `rgb(255,106,61)` · 알약 배경 `rgba(255,106,61,.10)` · 겹침 0.

### ② 🏷 고른 시각 안내 「19시 기준」 강조 — 머리줄 안 시각 위계 정리
- 실측(수정 전): 고른 뒤 머리줄은 「시각별 관측 지수 19시 기준 · 구름·달·Bortle」 로 제목(굵음·muted)과 기준 시각(faint)이 같은 무게라, 지금 어느 시각을 보는지가 한눈에 띄지 않았습니다.
- → `.cc-pick-h { color: var(--accent); font-weight: 800 }` (레드라이트 `--accent=#ff6a3d` 자동).
- 실측(수정 뒤): 선택 전 「누르면 그 시각 기준 · 구름·달·Bortle」 (강조 없음) ↔ 선택 후 「**19시 기준** · 구름·달·Bortle」 금색 `rgb(255,212,121)`·800 — 문구 글자 수는 그대로, 「밤 전체로」 누른 뒤 원복.

### ③ ✍ 안내 문구 30차 다듬기 — 25줄 2,792 → 2,625자(6.0%↓)
- 천문학사 인물 25줄(`learn.js`): 아리스토텔레스 118→110 · 아리스타르코스 116→110 · 히파르코스 118→116 · 장형 127→115 · 알 수피 125→123 · 이순지·김담 136→131 · 티코 브라헤 124→120 · 핼리 117→112 · 홍대용 114→112 · 메시에 119→112 · 캐롤라인 허셜 114→107 · 베셀 118→112 · 에딩턴 113→105 · 오르트 109→102 · 애니 점프 캐논 106→98 · 츠비키 106→93 · 가모프 102→96 · 낸시 그레이스 로만 120→108 · 칼 세이건 112→101 · 오늘 109→98 · 조슬린 벨 버넬 100→94 · 페인 93→83 · 찬드라세카르 97→89 · 루빈 89→82 · 호킹 90→82.
- 유지: **1,800년간 · 850개 · 1~6등급 · 100년에 1.4° · 1,000개 · 1444년 · 1445~1466년 · 1~2분각 · 1572년 · 1577년 · 76년 · 1758년 · 1718년 · 20배 · 110개 · M1(게성운)·M31(안드로메다은하)·M42(오리온 대성운) · 8개 · 10여 개 · 0.314″ · 3.2 pc · 10광년 남짓 · 1.4 태양질량 · 1983년 · 35만 개 · O·B·A·F·G·K·M · 1965년 · 6,473개 · 1광일 · 1.337초 · KASI · TESS·케플러 · 골든 레코드 · 에딩턴 한계 · 칠정산** — 숫자·연도·이름·조건 그대로. 기존 회차 테스트가 고정한 구절은 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0
- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 강화 마니산 200(지난 회차 시간초과 → 회복) · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 만 연결이 끊김(RemoteDisconnected, 이전 회차와 같은 지자체 서버 도달 불가) → 404·폐쇄 확인 없어 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(아래 ⑤).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3241.py` **30검사**(판·소스 12 · 실화면 「밤 전체로」↔시각 숫자 겹침 0·가운데 정렬·초점·레드라이트·axe 11 · 오늘 밤=달력 1 · 지켜진 것 6) — **로컬 30/30 · Vercel 30/30 · Pages 30/30**.
- 회귀(로컬, 1개씩 순차): `test_v3139` **74/74**(H 머리줄 44px 기준으로 갱신) · `test_v3240` **25/25**(B2/B5/B6 `headH ≤ 46` · docH→cloudH 기준 갱신 — 시각 선택 시 「추천 천체」 목록이 그 시각 기준으로 바뀌며 문서 높이가 달라지므로 구름 카드 높이로 확인) · `test_v3224` **38/38** · `test_v3239` **25/25** · `test_v3238` **27/27** · `test_v3237` **28/28** · `test_v3236` **28/28** · `test_v3212` **44/44** · `audit_flows_1213` **30/30** · `audit_v3152` **문제 묶음 0개**. (그 이전 회차(`test_v3200`~`test_v3235`)는 재실행하지 못했습니다 — 기대값은 버전·캐시·공지·README·CSS 끝만 일괄 갱신.)
- 기대값 이동: `test_v3200`~`test_v3240`(APP_PATCH 151 · 캐시 `2026-12-23.7` · v3.241 · README 20시 · 공지 213개 · `"n": "44.93"` · `"i": ` 213 · 단일 파일판 APP_PATCH 151 · CSS 끝 `.cc-pick-h` 블록).
- 실서버: `test_v3241` **30/30**(Vercel)·**30/30**(GitHub Pages). Pages 1차 실행(20:53) 때 Open-Meteo 시간당 한도(HTTP 429)로 예보가 「연결 실패」가 되어 D6 에서 지수 칸 0 → 한도 회복(21:00) 뒤 재실행 **30/30**. 실서버 C1 은 「지수 17=17점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 28% · 조금 구름」 일치.
- `sw.js` `2026-12-23.7` · 앱 `v3.241`(APP_PATCH 151) · 공지 213개 · 코드 커밋 **`4ba378d`** · Vercel·GitHub Pages **HTTP 200 + v3.241 + `2026-12-23.7`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3241/hashes.json`) — app.js `5bac42c20555` · styles.css `fadab5316902` · sw.js `29589c383405` · index.html `f913998ac942` · mobile.html `9e48031b8e61` · desktop.html `fc7d054ae4f6` · data-notices.js `1d2c07e53001` · data.js `bce365fcb61f` · learn.js `08075f43b3d4` · 패럴랙스지도.html `f32060d58958` · layout-mobile.css `d797108a3cef` · records.js `344466a00f2a` · space-ui.js `f785c17d1a85`.
- 스크린샷 `/workspace/screenshots/v3241/`: `vercel_cloud_strip_picked_390.png`(「19시 기준」 금색 강조 · 「밤 전체로」 머리줄 오른쪽 끝 44px · 숫자 겹침 0) · `vercel_cloud_strip_picked_360.png` · `vercel_cloud_strip_reset_390.png`(누른 뒤 — 선택 해제 · 토스트) · `vercel_cloud_strip_picked_1280.png` + `pages_*` 4장 + 로컬 `after_cloud_*.png` + 실측 json(`probe_before.json`·`overlap_before.json`·`focus_before.json`·`axe_before.json`·`geo_vercel_before.json`·`geo_after.json`·`cc_after.json`·`measure_v3241.json`·`hashes.json`) + 로그(`test_v3241_*.log`·`reg_*.log`·`probe_before.log`·`overlap_before.log`·`focus_before.log`·`axe_before.log`·`copy_before.txt`).

## 2026-12-23 18시 대규모 업데이트 (44.92) — 🎚 「시각별 관측 지수」 띠 조작감·초점 마감 — 「밤 전체로」 69×22 → 73×44px 누름 면 · 누른 뒤 초점 BODY → 띠 기준 칸 · 390 관측 지수 근거 줄 2줄 → 1줄(시각 고를 때 18px 점프 0) · ✍ 안내 문구 29차 다듬기 — 10줄 559 → 505자(9.7%↓) · 명소 URL 32/34(404 0 · 마니산 timeout·합천 황매산 연결 끊김) · Supabase 0/0/0 — 캐시 `2026-12-23.6` · 검사 25개 — 「v3.240」

18시 대규모 회차(실행 18:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.239 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(숨은 라이브 `section-head` 계측 한계) · 글자 겹침 23(인라인 `<b>` 줄 상자 계측 한계) · 초점 누락 28(공지 카드 제목 버튼은 테두리가 부모 카드에 그려짐 — test_v3239 B6 확인) · 44px 미만 누름 표적 0(접힌 `details` 안 「원리」 링크 1건은 펼치면 43.7×44 · 4방향 hit44 통과) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·2·3건 제외) · axe-core 위반 20노드(`meta-viewport` 20 고정)를 확인하고, 시각을 고른 뒤에만 나타나 스윕이 놓치던 **「밤 전체로」 버튼의 누름 면과 초점**, 그리고 시각을 고를 때 카드가 18px 줄며 아래가 점프하던 **관측 지수 근거 줄**을 고치고 **안내 문구 29차**를 다듬었습니다.

### ① 🎚 「밤 전체로」(.cc-sc-all) 누름 면 69×22 → 73×44px · 누른 뒤 초점 복귀
- 실측(수정 전 v3.239 실서버): 시각별 관측 지수 띠에서 한 시각을 고르면 머리줄에 「밤 전체로」 버튼이 나타납니다 — 390·360 모두 **69×22px** 라 44px 세로 기준에 못 미쳤고(±19px 위아래 hit 없음), 누른 뒤 `setViewDate(..., '')` 가 버튼을 지우며 **초점이 BODY 로 떨어졌습니다**(키보드 사용자는 다음 Tab 이 문서 맨 위부터).
- → `styles.css` v3.240: `.cc-sc-all` 을 `inline-flex` 가운데 정렬 · `min-height: 44px` · `padding: 0 12px` · `margin: -20.6px 0 -4px 2px` · `align-self: center` · `position: relative; z-index: 2`. 보이는 알약 크기·자리는 그대로, 머리줄 높이(19.4px)도 그대로입니다. 누름 면은 위쪽(막대 그래프 발치 쪽)으로만 8.5px 넘치고 아래 「지수 칸」 줄은 가리지 않습니다.
- → `app.js` v3.240: 「밤 전체로」 click 핸들러에서 `setViewDate` 뒤 띠의 기준 칸(`.cc-sc[data-abs][tabindex="0"]`)으로 초점을 되돌립니다.
- 실측(수정 뒤 로컬): 「밤 전체로」 **73×44px** · 390·360 네 방향(±19px) 모두 버튼이 받음 · 머리줄 높이 19.4px 그대로(test_v3139 `headH ≤ 26` 통과) · 1280 73×44px · 아래 지수 칸 줄은 가리지 않음(390 「지수 칸」 top 2394.5 vs 버튼 bottom 2393.5).
- 실측(초점): 「밤 전체로」 클릭 뒤 `document.activeElement` = `BUTTON.cc-sc` (data-abs 19, tabindex 0) — BODY 아님. 시각 칸 클릭·←→ 이동 뒤 초점은 고른 칸에 남습니다.

### ② 📏 390 관측 지수 근거 줄 한 줄로 — 시각 고를 때 18px 점프 0
- 실측(수정 전 v3.239 실서버 390): 「오늘 밤」 카드의 근거 줄 「밤 평균 구름 19% · 달 100%」 가 기둥 폭 128.9px 보다 4.7px(133.6px) 넓어 두 줄(33.2px)로 접혔고, 시각을 고르면 「19시 구름 51% · 달 99%」 로 짧아지며 한 줄(15.1px)로 줄어 카드가 18px 짧아졌습니다 → 그 아래 「오늘 밤」 화면이 위로 18px 점프(차트 top 2258.3 → 2240.2). 360 도 6.5px 모자라 두 줄(32.2px).
- → `styles.css` v3.240: `.score-basis { margin-left: -8px; margin-right: -8px; }` — 글자·크기·값은 그대로 두고 좌우 여백만 8px 씩 넓혀(360: 120.9+16=136.9 ≥ 127.4 · 390: 128.9+16=144.9 ≥ 133.6) 늘 한 줄.
- 실측(수정 뒤 로컬): 360·390·768·1280 모두 근거 줄 **15.1px 한 줄** · 시각 선택 전후 「지수 칸」 top 차이 **0.5px**(390, 18 → 0.5) · 카드 높이 변화 0(`docH 8210` 양쪽) · 글자 겹침 23 → 23(새 겹침 없음) · 넘침 0.

### ③ ✍ 안내 문구 29차 다듬기 — 10줄 559 → 505자(9.7%↓)
- 관측 명소 안내 10줄(`data.js` `.site-warn`·`.site-tip`): 「운영 요일 안내가 자료마다 다릅니다(공식: 화~일·월 휴관 / 일부 지도·후기: 수~일)…박명 시간대 → 곳마다…공식 화~일…박명(」 131→121자 · 「국토 정중앙 표지와 캠핑장이 함께 있어 → 표지·캠핑장이 있어」 41→37 · 「지자체 시설이라 3,000원입니다 → 지자체 시설로 3,000원」 44→40 · 「600mm 망원경과 천체투영실을 → 600mm 망원경·천체투영실」 57→54 · 「낮에는…밤에는 → 낮엔…밤엔」 43→38 · 「예약 없이 갈 수 있는…중심부에 → 예약 없이 가는…은하수에」 50→42 · 「가족 관람은 화북면 → 관람은 화북면」 53→50 · 「방향이 일부…일정이 맞으면 → 쪽이 일부…중이면」 53→46 · 「조금 더 볼 수 있습니다 → 조금 더 봅니다」 48→43 · 「영상으로 대체 → 영상」 39→34.
- 유지: **화~일·월 휴관 · 수~일 · 18:00~19:50 · 17:00~18:50 · 1박 2일 · 600mm · 3,000원 · 회당 40명 · 1.8m · 4° · 100% / 50% · 2,000원** — 숫자·조건·동작 그대로. 기존 회차 테스트가 고정한 구절은 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0
- 관측 명소 34곳 URL HTTP 실측: 직접 200 **32/34** · 404 0 · 시간초과 1(강화 마니산) · 합천 황매산은 연결이 끊김(000, 이전 회차와 같음) → 404·폐쇄 없음, 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(아래 ⑤).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3240.py` **25검사**(판·소스 12 · 실화면 지수 띠 7 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 25/25 · Vercel 25/25 · Pages 25/25**.
- 회귀(로컬, 이 환경 프로세스 한도 256 때문에 병렬 실행이 `Cannot fork` 로 실패해 1개씩 순차): `test_v3139` **74/74** · `test_v3224` **38/38** · `audit_flows_1213` **30/30** · `audit_v3152` **문제 묶음 0개** · `test_v3239` **25/25** · `test_v3212` **44/44**. (이번 회차에 `test_v3238`·`test_v3237`·`test_v3236`·`test_v3187` 등 그 밖의 옛 회차는 재실행하지 못했습니다 — 기대값은 버전·캐시·공지·README·CSS 끝만 일괄 갱신.)
- 기대값 이동: `test_v3200`~`test_v3239`(APP_PATCH 150 · 캐시 `2026-12-23.6` · v3.240 · README 18시 · 공지 212개 · `"n": "44.92"` · `"i": ` 212 · 단일 파일판 APP_PATCH 150 · CSS 끝 v3.240 블록). `test_v3239` A3 은 notices.js 소스 주석 인용(`// v3.239 — 카드 대신 제목 버튼`)을 그대로 두었습니다.
- 실서버: `test_v3240` **25/25**(Vercel)·**25/25**(Pages). 실서버 C1 은 「지수 18=18점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 19% · 맑음」 일치. 「밤 전체로」 73×44 · hit44 4방향 · headH 19.4 · 지수 칸 top 차이 0.5px · 초점 `BUTTON.cc-sc` 복귀 실서버에서도 확인.
- `sw.js` `2026-12-23.6` · 앱 `v3.240`(APP_PATCH 150) · 공지 212개 · 코드 커밋 **`e9cd75e`** · Vercel·GitHub Pages **HTTP 200 + v3.240 + `2026-12-23.6`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3240/hashes.json`) — app.js `1da3d7ea5845` · styles.css `5fbd32b0c75d` · sw.js `7d6e3090d5bc` · index.html `e4324d813ce2` · mobile.html `fe5d2bc1852b` · desktop.html `d2b32e6e60c8` · data-notices.js `e34c6a466388` · data.js `bce365fcb61f` · 패럴랙스지도.html `d7ed3ee5875b` · layout-mobile.css `d797108a3cef` · records.js `344466a00f2a` · space-ui.js `f785c17d1a85`.
- 스크린샷 `/workspace/screenshots/v3240/`: `vercel_hero_basis_390.png`(오늘 밤 근거 줄 한 줄) · `vercel_cloud_strip_picked_390.png`(시각 선택 후 「밤 전체로」 44px) · `vercel_cloud_strip_reset_390.png`(누른 뒤 — 선택 해제·토스트) · `vercel_sites_tip_390.png`(정남진천문과학관 29차 문구) + `pages_*` 4장 + 실측 json(`probe_before.json`·`overlap_before.json`·`focus_before.json`·`axe_before.json`·`measure_v3240.json`·`hashes.json`) + 로그(`test_v3240_*.log`·`reg_*.log`·`overlap_after_local.log`).

## 2026-12-23 16시 대규모 업데이트 (44.91) — ♿ 공지 카드 중첩 조작 요소 정리 — <article role="button"> → 제목 칸 진짜 버튼(.nt-open)·카드 전체 덮기, axe aria-allowed-role 420→0 · nested-interactive 344→0 · ✍ 안내 문구 28차 다듬기 — 10줄 986 → 927자(6.0%↓) · 명소 URL 33/34(404 0 · 합천 황매산 DNS) · Supabase 0/0/0 — 캐시 `2026-12-23.5` · 검사 25개 — 「v3.239」

16시 대규모 회차(실행 16:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.238 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(숨은 라이브 `section-head` 계측 한계) · 글자 겹침 23(인라인 `<b>` 줄 상자 계측 한계) · 키보드 초점 누락 0 · 44px 미만 누름 표적 0(접힌 `details` 안 「원리」 링크 1건) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·2·3건 제외)을 확인하고, 직전 axe-core 감사에 남은 **공지 카드 중첩 조작 요소**를 정리하고 **안내 문구 28차**를 다듬었습니다.

### ① ♿ 공지 카드 중첩 조작 요소 정리 — axe 위반 784 → 20노드 (공지사항 390·1280 두 판 위반 0)
- 실측(수정 전 v3.238 실서버 · axe-core 4.10.3 · 20화면 × 390·1280 = 40판): 위반 **784노드 / 21판** — `aria-allowed-role` **420**(공지 카드 `<article role="button">` 210×2) · `nested-interactive` **344**(공지 카드 안 「자세히」 버튼 172×2) · `meta-viewport` **20**(테스트가 고정한 `user-scalable=no` 그대로). 공지사항 판(390·1280)에 위반 382노드씩.
- → `notices.js` v3.239: `<article class="nt-card" role="button" tabindex="0" aria-expanded aria-controls>` 에서 role·tabindex·aria-expanded·aria-controls 를 걷어내고, 제목을 **`<button class="nt-open" type="button" aria-expanded aria-controls>`** 로 바꿨습니다. 카드 keydown·role/tabindex 설정 제거 — 키 입력은 버튼이 스스로 냅니다. 초점 되돌기(`_lastFocusSel`)는 「자세히」면 같은 「자세히」, 아니면 같은 카드의 `.nt-open` 으로 돌아갑니다.
- → `styles.css` v3.239: `.nt-card { position: relative; }` · `.nt-open` 리셋 · **`.nt-open::after { inset: 0 }`** 로 카드 전체 덮기 · `.nt-card .nt-more { position: relative; z-index: 1; }` 로 「자세히」를 그 위에 · 초점 테두리는 `.nt-card:has(.nt-open:focus-visible)`(2px `--accent-2`, 옛 `.nt-card:focus-visible` 와 같은 모양) · `.nt-open:focus-visible { outline: none; }`.
- 실측(수정 뒤 로컬 axe-core · 20화면 × 390·1280): 위반 **784 → 20노드 · 21 → 20판** — `aria-allowed-role` **420 → 0** · `nested-interactive` **344 → 0** · 남은 20노드는 `meta-viewport` 20(390 열 판 ×1)뿐이고 **1280 열 판·390 공지사항 판은 위반 0**입니다. 390 공지사항은 `meta-viewport` 1개만 남았습니다.

### ② 🧭 공지 카드 화면 읽기·조작 실측 — 제목 버튼 · 카드 클릭 · 「자세히」 · 초점 테두리
- 390 공지사항: 카드 211개 모두 `role` 없음·`tabindex` 없음·`aria-expanded` 없음 · `.nt-open` **211개**(= 카드 수) · `aria-controls="ntPts-0"` · `aria-expanded="false"` · 카드 한가운데(요점 글자 위)를 실제 마우스로 누르면 가리킴 요소가 **`BUTTON.nt-open`** 이고 그 카드가 펼쳐짐(요점 4줄, `aria-expanded="true"`).
- 제목 버튼에 Tab → 초점 테두리가 카드 둘레 **solid 2px**(`:has(:focus-visible)`) · 글자는 제목 그대로(왼쪽 정렬·굵게 700·카드 색과 같은 색) · Enter 펼침 + 초점 같은 버튼 유지 · 다시 Enter 접힘 + 초점 유지.
- 「자세히」(.nt-more): `::after` 위(`z-index 1`)에서 맞음 · 높이 **44px** 그대로 · Enter 펼침(「접기」)·접힘(「자세히 (N)」) + 초점 같은 버튼 유지 · 제목 버튼 `aria-expanded` 도 함께 참.
- 1280 공지사항: 카드 211개 role 0·tabindex 0 · `.nt-open` 211개 · 카드 클릭 → `BUTTON.nt-open` · 한 번에 하나만 펼침(둘째 카드 클릭 시 첫 카드 접힘) · 넘침 0 · 콘솔 0. 기존 `test_v3212` 공지 초점 검사 B1~B6 은 새 구조(제목 버튼)에 맞춰 갱신해 44/44 통과.

### ③ ✍ 안내 문구 28차 다듬기 — 10줄 986 → 927자(6.0%↓)
- 「오늘 밤」 툴팁 **4줄 283 → 268자(5.3%↓)** — 월출/월몰 「왼쪽이 달이 뜨는 시각(월출), 오른쪽이 지는 시각(월몰)입니다. → 왼쪽이 뜨는 시각(월출), 오른쪽이 지는 시각(월몰).」 · 구름 「…한 시간입니다. → …한 시간.」 · Bortle 「관측지 하늘의 어두움을…국제적 기준. → 관측지 하늘 어두움을…국제 기준.」 · 행성 위치 「VSOP87 계열 근사 계산(Schlyter)으로, 실제와 → VSOP87 근사 계산(Schlyter)으로 실제와」.
- 인공위성 안내 **2줄 162 → 152자(6.2%↓)** — 「위성은 초속 7~8km 로 지나가 4~6분이면 사라집니다. 가장 밝은 순간은 최대 고도 무렵입니다. → 위성은 초속 7~8km로 4~6분이면 사라집니다. 가장 밝은 순간은 최대 고도 무렵.」 · 「인터넷이 없으면 내장 TLE 로도 동작하니, → 인터넷이 없어도 내장 TLE로 동작하니,」.
- 실험실 원리·각주 **2줄 281 → 261자(7.1%↓)** — 질량·수명 힌트 「수명을 약 100억 년(10 Gyr)으로 두면 …입니다. → 수명 약 100억 년(10 Gyr)을 기준으로 ….」 · 교과서 근사식 「계산한 경향입니다 … 정밀 값은 … 달라집니다. → 근사식의 경향입니다 … 값은 … 다릅니다.」.
- AI 도우미 안내 **1줄 194 → 186자(4.1%↓)** — 「알고 답하고, AI 답변은 하루 15회까지 무료입니다. … 요청을 거절(HTTP 429)하면 … 더 자유로운 질문도 가능합니다. → 알고 답합니다. AI 답변은 하루 15회까지 무료. … 거절(HTTP 429)하면 … 더 자유로운 질문도 됩니다.」 · 피드백 안내 **1줄 66 → 60자(9.1%↓)** — 「지금 보고 있는 화면이 함께 전달되어 → 지금 화면이 함께 전달되어」.
- 유지: **7~8km · 4~6분 · ±1분 · 1~2분 · 내장 TLE · 1 M☉ · 100억 년 · 10 Gyr · 10 Gyr × (질량)^−2.5 · 3,000배 · 1/300 · L≈M³·⁵ · 수명≈10 Gyr·M⁻²·⁵ · 케플러 법칙 · 허블 법칙 · 하루 15회 · HTTP 429 · Gemini·OpenAI · 1(가장 어두움)~9(도심) · (Open-Meteo) · VSOP87 · ±1~2′ · 월출 · 월몰** — 숫자·조건·동작 그대로. 기존 회차 테스트가 고정한 구절은 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0
- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 만 이 환경 DNS 해석 실패(000·이전 회차와 같음) → 404·폐쇄 없음, 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(로컬·실서버 실측, 아래 ⑤).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3239.py` **25검사**(판·소스 12 · 실화면 공지 카드 구조·조작 6 · 오늘 밤=달력 1 · 지켜진 것 6) — **로컬 25/25 · Vercel 25/25 · Pages 25/25**.
- 회귀(로컬, 이 환경 프로세스 한도 256 때문에 병렬 실행이 `Cannot fork` 로 실패해 1개씩 순차): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3238` 27/27(v3.239 공지 카드 구조에 맞춰 B6 갱신) · `test_v3212` 44/44(공지 초점 B1~B3 을 제목 버튼 기준으로 갱신) · `test_v3237` 28/28 · `test_v3236` 28/28. (이번 회차에 `test_v3204`·`test_v3203`·`test_v3202`·`test_v3201`·`test_v3200` 등 그 밖의 옛 회차는 재실행하지 못했습니다 — 기대값은 버전·캐시·공지·README·CSS 끝만 일괄 갱신.)
- 실서버: `test_v3239` **25/25**(Vercel)·**25/25**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 실서버 C1 은 「지수 18=18점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 19% · 맑음」 일치. axe-core 20화면 × 390·1280 다시 실측(로컬·Vercel): **노드 784 → 20(meta-viewport 20 고정)**, 공지사항 390·1280 두 판 위반 0.
- 기대값 이동: `test_v3200`~`test_v3238`(APP_PATCH 149 · 캐시 `2026-12-23.5` · v3.239 · README 16시 · 공지 211개 · `"n": "44.91"` · `"i": ` 211 · 단일 파일판 APP_PATCH 149 · CSS 끝 v3.239 블록) · `test_v3212` 공지 초점 B1~B3 · `test_v3238` B6 를 이번 회차 의도 변경에 맞춰 갱신.
- `sw.js` `2026-12-23.5` · 앱 `v3.239`(APP_PATCH 149) · 공지 211개 · 코드 커밋 **`5902899`** · Vercel·GitHub Pages **HTTP 200 + v3.239 + `2026-12-23.5`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3239/hashes.json`) — app.js `286ebed0ed2c` · styles.css `4a7a2c2096e3` · sw.js `d19f9a4a63cb` · index.html `784cadb15e37` · mobile.html `b914a4ee0af6` · desktop.html `1c2231cb8ff7` · data-notices.js `e99f98e37341` · 패럴랙스지도.html `409356b46107` · space-ui.js `f785c17d1a85` · layout-mobile.css `d797108a3cef` · data.js `a2ab4a7910a5` · records.js `344466a00f2a`.
- 스크린샷 `/workspace/screenshots/v3239/`: `vercel_notices_cards_390.png`(공지 카드 — 제목이 진짜 버튼 .nt-open · 「자세히 (4)」) · `vercel_notices_open_1280.png`(펼친 카드 — 「접기」 · 하나만 펼침) · `vercel_learn_lab_lifetime_390.png`(실험실 별의 질량→수명 28차 문구) · `vercel_live_sat_caveat_390.png`(라이브 하늘 위성 안내 28차 문구) + `pages_*` 4장 + 실측 json(`probe_before.json`·`overlap_before.json`·`focus_before.json`·`axe_before.json`·`axe_after_local.json`·`axe_after_vercel.json`·`measure_v3239.json`·`hashes.json`) + 로그(`test_v3239_*.log`·`reg_*.log`).

## 2026-12-23 14시 대규모 업데이트 (44.90) — ♿ 카드 안 중첩 조작 요소 정리 — 「오늘 밤」 추천 천체·도감·천문 뉴스 카드 role=button → 이름 칸 진짜 버튼(카드 전체 덮기), axe nested-interactive 506→342 · ✍ 안내 문구 27차 다듬기 — 11줄 1,311 → 1,232자(6.0%↓) · 명소 URL 33/34(404 0 · 합천 황매산 DNS) · Supabase 0/0/0 — 캐시 `2026-12-23.4` · 검사 27개 — 「v3.238」

14시 대규모 회차(실행 14:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.237 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(숨은 라이브 `section-head` 계측 한계) · 글자 겹침 23(인라인 `<b>` 줄 상자 계측 한계) · 키보드 초점 누락 0 · 오버레이 15종 닫기 버튼 겹침 0(75/75) · 44px 미만 누름 표적 0(접힌 `details` 안 「원리」 링크 1건은 누를 수 없는 자리) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·3건 제외)을 확인하고, 직전 axe-core 감사에 남은 **중첩 조작 요소**(nested-interactive) 가운데 카드 3종을 정리하고 **안내 문구 27차**를 다듬었습니다.

### ① ♿ 카드 안 중첩 조작 요소 정리 — 「오늘 밤」 추천 천체 · 도감 · 천문 뉴스 카드 중첩 164노드 교정
- 실측(수정 전 v3.237 실서버 · axe-core 4.10.3 · 20화면 × 390·1280 = 40판): 위반 **944노드 / 24판** — `nested-interactive` **506** · `aria-allowed-role` 418(공지 카드 `<article role=button>` 209×2) · `meta-viewport` 20(테스트가 고정한 `user-scalable=no` 그대로). `nested-interactive` 506의 내역은 **공지 카드 171×2 · 도감 카드 `.obj-card` 24(390)·60(1280) · 천문 뉴스 `.news-card` 30×2 · 「오늘 밤」 추천 천체 `.target-item` 10×2** — 넷 다 `role="button"` 카드 안에 진짜 버튼(`.aim-btn`·`.nc-tr`·`.nt-more`)이 들어 있었습니다.
- → `app.js` v3.238: `.target-item`·`.obj-card`(대표·내장·별자리 3종) 카드에서 `role="button" tabindex="0"` 제거 — 이름 칸을 진짜 **`<button class="ti-open">`·`<button class="obj-open">`**(aria-label 「… 상세 보기」)으로 바꾸고, 클릭 위임은 카드에 그대로 둡니다(키 입력은 버튼이 스스로 냅니다 — 카드 keydown 은 `ev.target !== el` 이면 넘김). 모달을 닫은 뒤 초점 되돌기(`_lastFocusSel`)는 `.obj-card … .obj-open`·`[data-obj] .ti-open` 을 찾습니다.
- → `news.js` v3.238: `.news-card` 의 `role="button" tabindex="0"` 제거 · 제목을 **`<button class="nc-title nc-open-btn">`**(`lang="en"` 유지)으로 · 「자세히 ›」는 장식으로 남고 카드 `aria-label`(「… 상세 보기」) 유지.
- → `styles.css` v3.238: `.target-item, .news-card { position: relative; }` · 열기 버튼 리셋(`:where()` 0 특이도) · `::after { inset: 0 }` 로 카드 전체 덮기 · `.aim-btn`·`.nc-tr` 은 `position: relative; z-index: 1` 로 위에 · 초점 테두리는 `:has(:focus-visible)` 로 카드 둘레에(옛 `.obj-card:focus-visible` 와 같은 모양, 뉴스는 `--accent-2`).
- 실측(수정 뒤 로컬 axe-core): 20화면 × 390·1280 위반 **944 → 778노드 · 24 → 21판** — `nested-interactive` **506 → 342**(164노드 제거: 도감 84 · 뉴스 60 · 추천 천체 20) · 위반이 0이 된 판 6개(390·1280 × today·catalog·news — 남은 위반은 `meta-viewport` 1뿐). `aria-allowed-role` 418(공지 카드 209×2) · `meta-viewport` 20 은 그대로(공지 카드는 기존 Enter·초점 테스트 호환을 위해 다음 회차로).

### ② 🧭 화면 읽기·조작 실측 — 열기 버튼 키보드 · 포인터 · 🎯 찾기 · 초점 복원 · 초점 테두리
- 390 「오늘 밤」·1280 도감·390 뉴스에서 실측: `.target-item`·`.obj-card`·`.news-card` **role 없음·tabindex 없음** · 열기 버튼 수 = 카드 수(추천 10 · 도감 60 · 뉴스 30) · 버튼 이름 「데네브 상세 보기」·「태양 상세 보기」·영어 제목(`lang="en"`) · 카드 한가운데를 실제 마우스로 눌러도 모달이 열림(가리킴 요소 = `BUTTON.ti-open`/`BUTTON.obj-open`) · 🎯 버튼·🌐 번역 버튼을 누르면 각자 동작(라이브 하늘 찾기 · 「번역 중…」, 모달 안 열림) · 열기 버튼에 Tab → Enter/Space 로 모달 열림 · 닫으면 초점이 같은 열기 버튼(`inCard=true`)으로 돌아옴 · `:has(:focus-visible)` 초점 테두리 `solid 2px` · 넘침 0 · 콘솔 0.
- 기존 공지 카드(article role=button · `.nt-more` · Enter 펼침·초점 유지)는 그대로 — `test_v3212` 공지 초점 검사 6/6 통과.

### ③ ✍ 안내 문구 27차 다듬기 — 11줄 1,311 → 1,232자(6.0%↓)
- 실험실 「원리 자세히 보기」 **3줄 456 → 422자(7.5%↓)** — 광학 「회절 때문에 → 회절로…먼지·눈의 → 먼지·부유물」 · 등급·거리 「같은 별이라도…반비례하므로…만큼 → 같은 별도…반비례해…만큼」 · 여러 장 겹치기 「30장이면 약 5.5배. 단, …같지는…때문입니다 → √N배(30장이면 약 5.5배)…달리, …사라지기에」.
- 지도·실험실·위성 안내 **6줄 629 → 590자(6.2%↓)** — 하늘길 「실패하는 조건」 85→75 · 자이로 추적 안내 106→98 · 적색편이 힌트 131→119 · 케플러 제2법칙 힌트 105→101 · 위성 SGP4 안내 92→81 · 「✨ 별자리 그림」 버튼 설명 109→95.
- 도감·정렬 설명 **2줄 226 → 215자(4.9%↓)** — 관측 쉬움 등급 규칙 138→130 · 「관측 쉬운 순」 정렬 설명 117→108.
- 유지: **구경×2 · 7mm · 0.7mm · 5 log₁₀(d) · 10파섹 · 1/√N · √N배 · 30장 · 5.5배 · 30′ · 4.5 이하 · ≤3 · ≤6 · ≤9 · ≤11 · ★1~★5 · ±1분 · 28수 · 삼원 · 312성좌(별자리 문화) · IAU 88 · λ_obs/λ_rest − 1** — 숫자·조건·동작 그대로. 기존 회차 테스트가 고정한 구절(조작 사전·사용 설명서·달력·명소 등)은 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0
- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 만 이 환경 DNS 해석 실패(000·이전 회차와 같음) → 404·폐쇄 없음, 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(로컬 실측, 아래 ⑤).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3238.py` **27검사**(판·소스 14 · 실화면 카드 구조·조작 6 · 오늘 밤=달력 1 · 지켜진 것 6) — **로컬 27/27 · Vercel 27/27 · Pages 27/27**.
- 회귀(로컬, 이 환경 프로세스 한도 256 때문에 병렬 실행이 `Cannot fork` 로 실패해 1개씩 순차): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3237` 28/28 · `test_v3212` 44/44(공지 초점 B1~B6 그대로) · `test_v3204` 33/33(뉴스 상세 초점 되돌림의 연 요소를 `.news-card .nc-open-btn` 으로 갱신 — 이번 회차 의도 변경) · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (실패는 이전과 동일 — v3202 A8 · v3201 D×3(위경도 44px) · v3200 13건.) 순차 실행이 회당 3~5분이라 `test_v3205`~`test_v3236` 30여 개는 이번 회차에 재실행하지 못했습니다 — 기대값은 버전·캐시·공지·README·CSS 끝만 일괄 갱신.
- 실서버: `test_v3238` **27/27**(Vercel)·**27/27**(Pages). 실서버 C1 은 「지수 18=18점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 19% · 맑음」 일치(로컬 27/27 때는 지수 15=15점 · 구름 34%).
- `sw.js` `2026-12-23.4` · 앱 `v3.238`(APP_PATCH 148) · 공지 210개 · 코드 커밋 **`593a6bf`** · Vercel·GitHub Pages **HTTP 200 + v3.238 + `2026-12-23.4`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3238/hashes.json`) — app.js `813b91f33e90` · styles.css `a17b50ed5813` · sw.js `d76d3834f14c` · index.html `73d639e4e22e` · mobile.html `71d173f9adf2` · desktop.html `8a15f4e7d39d` · data-notices.js `2a5cdadfccaa` · 패럴랙스지도.html `47a3ccad4764` · data.js `a2ab4a7910a5` · records.js `344466a00f2a` · space-ui.js `e944d165b6a0`.
- 스크린샷 `/workspace/screenshots/v3238/`: `vercel_today_targets_390.png`(「오늘 밤」 추천 천체 — 이름이 진짜 버튼 .ti-open) · `vercel_catalog_cards_1280.png`(도감 카드 .obj-open) · `vercel_news_cards_390.png`(뉴스 카드 .nc-open-btn) · `vercel_lab_optics_principle_390.png`(실험실 광학 원리 27차 문구) + `pages_*` 4장 + 실측 json(`probe_before.json`·`overlap_before.json`·`focus_before.json`·`modals_before.json`·`axe_before.json`·`axe_after_local.json`·`hashes.json`) + 로그(`test_v3238_*.log`·`reg_*.log`).

## 2026-12-23 10시 대규모 업데이트 (44.89) — ♿ 접근성 감사(axe-core) 잘못된 ARIA 정리 — 스위치 aria-pressed 2→0 · 지도 면 aria-label 34→0 · 드로어 중복 랜드마크 8→0 · 머리말 h1 38→0 · 공유 글 role 2→0, 안내 문구 26차 다듬기 — 문구 25줄 1,721 → 1,517자(11.9%↓) · 명소 URL 32/34(404 0 · 강화 마니산 timeout·합천 황매산 DNS) · Supabase 0/0/0 — 캐시 `2026-12-23.3` · 검사 28개 — 「v3.237」

10시 대규모 회차(실행 10:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.236 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(숨은 라이브 `section-head` 계측 한계) · 글자 겹침 23(인라인 `<b>` 줄 상자 계측 한계) · 키보드 초점 누락 0 · 오버레이 15종 닫기 버튼 겹침 0(75/75) · 깨진 그림 0(외부 뉴스 이미지 `.nc-img` onerror 숨김 1·3건 제외) · 딥스캔 47(기존 `.cc-sc` 11 · 지도 SVG 마커 34 · `label.live-field` 2)을 확인하고, **axe-core 접근성 감사**에서 찾은 잘못된 ARIA와 **안내 문구 26차**를 고쳤습니다.

### ① ♿ axe-core 접근성 감사 — 잘못된 ARIA 76노드 교정 · 드로어 중복 랜드마크 8노드 제거

- 실측(수정 전 v3.236 실서버 · axe-core 4.10.3 · 20화면 × 390·1280 = 40판 + 오버레이 11종): 위반 **1,016노드 / 40판** — `nested-interactive` 504 · `aria-allowed-role` 418 · `page-has-heading-one` 38 · `aria-prohibited-attr` 34 · `meta-viewport` 20 · `aria-allowed-attr` 2. 오버레이에서는 우주 쿠키·AI 도우미·피드백 드로어 안 `<header class="sd-head">`·`<footer class="sd-foot">`가 바깥 `#siteHeader`·`.site-footer`와 겹쳐 `landmark-no-duplicate-banner` 3 · `landmark-no-duplicate-contentinfo` 1 · `landmark-unique` 4(8노드), 공유 게시판 글 `<article role="button">`에 `aria-allowed-role` 1.
- → `index.html` v3.237: 머리말에 `<h1 class="sr-only">PARALLAX — 대한민국 천체관측 가이드</h1>` · `#liveCompAuto`·`#liveMagDecl` 에서 `aria-pressed="true"` 제거(`role="switch"` + `aria-checked`만). `app.js`: `paintCompassAuto`·`paintMagDecl` 이 더 이상 `aria-pressed` 를 쓰지 않음. `kr-map.js`: 시·도 면 `<path class="kr-prov">` 에 `aria-hidden="true"` 추가, `paintProvince` 의 `aria-label` 제거(지역 마커 `<g role="button">` 가 이름·점수를 읽음). `space-ui.js`·`feedback.js`: 드로어 안 `<header class="sd-head">`·`<footer class="sd-foot">` → `<div>`(클래스·모양 그대로). `board.js`: `<article class="bd-post" role="button">` → `<div class="bd-post" role="button">`.
- 실측(수정 뒤 로컬): 20화면 × 390·1280 위반 **1,016 → 940노드(76노드 제거) · 40판 → 24판** — `aria-allowed-attr` **2 → 0** · `aria-prohibited-attr` **34 → 0** · `page-has-heading-one` **38 → 0** · `aria-allowed-role` **418 → 416**(공유 글 2 제거, 공지 카드 416은 기존 `article role=button` 테스트 호환으로 유지) · `meta-viewport` 20(테스트가 고정한 `user-scalable=no` 그대로) · `nested-interactive` 504(카드 안 조작 요소 — 기존 상호작용 유지). 오버레이 위반 **120 → 111노드** — 드로어 중복 랜드마크 **8 → 0** · 공유 글 `aria-allowed-role` 1 → 0.
### ② 🧭 화면 읽기 실측 — 라이브 스위치 · 지도 면 · 드로어 · 공유 글 · 머리말 h1

- 실측(화면): 390·1280 라이브 설정 스위치 2개 `role="switch"` · `aria-checked` true↔false · `aria-pressed` 속성 없음 · 누르면 상태 전환 · 지도 시·도 면 17개 `aria-hidden="true"`·`aria-label` 0 · 지역 마커 17개 `role="button"`·「서울 서울 — 관측 지수 15점(어려움)」 유지 · 면 클릭으로 서울 카드 열림 · 드로어 3곳 안쪽 `header`/`footer` 0 · `.sd-head`/`.sd-foot` DIV · 문서 banner 1 · 공유 글 DIV `role="button"` `tabindex="0"` · 머리말 `h1.sr-only` 1×1 · 넘침 0 · 콘솔 0.

### ③ ✍ 안내 문구 26차 다듬기 — 25줄 1,721 → 1,517자(11.9%↓)

- 달력 일정 설명 **20줄 1,389 → 1,219자(12.2%↓)** — 「3~4일 전후가 1월 최적 관측기…」 · 목성 충 「최고 관측 적기…줄무늬·위성 4개가 뚜렷.」 · 화성 충 「0.678 AU 접근…시지름 13.8″·150mm 이상 필요.」 · 반영월식 「한국은 달이 진 뒤·일출 이후라 못 봅니다.」 · 수성 「최고 기회…가장 멀리 떨어집니다.」 · 거문고 유성우 「극대 10:40 KST(낮)…가장 나쁩니다.」 · 금성–토성 「한 시야에 드는 거리. 최접근 5/8 01:00 KST, 실제 관측은 5/7·5/8 새벽 동쪽 낮은 하늘.」 · 하지 「어두운 시간은 3시간 안팎. 은하수는 22~24시 남쪽 하늘 승부처.」 · 반영월식 「식분 0.002로 사실상 아무 일도 없습니다.」 · 페르세우스 「관측은 8/12~13 밤. 상현(8/9) 달 82%로 자정 무렵 지므로 새벽 1시 이후가 승부처.」 · 추분 「10월 긴 밤과 토성 충을 준비할 때입니다.」 · 토성 충 「가장 벌어진 고리. 충 시점 기울기 약 −13.4°, 본체 19.9″.」 · 오리온 「새벽 달빛이 있습니다.」 · 사자자리 「극대 15:00 KST(낮), 보름 나흘 뒤 밝은 달이 떠 불리.」 · 쌍둥이자리 「겹쳐 조건이 최악.」 · 개기일식 「개기 6분 23초…한국은 해 진 뒤·부분식 지역도 아님.」 · 보름달 「17:29 근지점(356,700km)과 7시간 차이, 올해 가장 큰 보름달…깊은하늘엔 최악.」 · 금성 최대이각 「46.95°, 02:58 KST…낮은 배율 망원경으로 반달(50%) 위상.」 · 동지 「달 22%가 가장 볼 만합니다.」 · 천왕성 「청록색 점」 찾는 재미가 있습니다.
- 우주 기록관 **2줄 142 → 129자(9.2%↓)** — TON 618 「왼쪽 큰 원은…오른쪽 작은 원은…실제 해왕성 궤도 전체가 가운데 점만 한 크기입니다.」 · 블랙홀 「가장 무거운 후보…108억 년 걸려 온 곳.」.
- 관측 명소 **3줄 190 → 169자(11.1%↓)** — 가평 연인산 「수도권 은하수 촬영 명소…」 · 영양 반딧불이 「20:00·20:40·21:20, 각 30분…」 · 합천 황매산 「안내 인력 없는 야외…통행 통제.」.
- 유지: **12% · 80mm · 위성 4개 · 0.678 AU · 13.8″ · 150mm · 08:13 KST · 0.927 · 2027년 월식 3회 · 10:40 KST · 5/8 01:00 KST · 5/7·5/8 · 3시간 · 22~24시 · 01:03 KST · 0.002 · 17~19시 · 8/12~13 · 8/9 · 82% · 15:00 KST · 6분 23초 · 2035년 9월 2일 · 17:29 · 356,700km · 46.95° · 02:58 KST · −4.6등급 · 50% · 5.6등 · 20:00·20:40·21:20 · 각 30분 · 2,000원 · TON 618 · 108억 년 · 12/14 01:09 · 12/23 · 달 22%** — 숫자·조건·동작 그대로. 기존 회차 테스트가 고정한 구절은 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **32/34** · 404 0 · 시간초과 1(강화 마니산) · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` DNS 해석 실패(000·이전 회차와 같음) → 404·폐쇄 없음, 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치 — **지수 15=15점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 37% · 조금 구름**.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3237.py` **28검사**(판·소스 16 · 실화면 ARIA·랜드마크 6 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 28/28 · Vercel 28/28 · Pages 28/28**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3236` 28/28 · `test_v3235` 31/31 · `test_v3234` 34/34 · `test_v3233` 33/33 · `test_v3232` 34/34 · `test_v3231` 34/34 · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 35/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 38/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패 이전과 동일 — `test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3(위경도 44px) · `test_v3200` 13건 · `test_v3205` E1(D-Day 시각) — 시간·날씨 의존 기존 가정. `test_v3227` D2 는 이번 35/35.) `test_v391` 은 스위치 aria-pressed 제거에 맞춰 A2·A3 기대값만 갱신(A2·A3 통과 · 옛 버전 문자열 E4~E8 은 원래 옛 값).
- 기대값 이동: `test_v3200`~`test_v3236`(APP_PATCH 147 · 캐시 `2026-12-23.3` · v3.237 · README 10시 · 공지 209개 · `"n": "44.89"` · `"i": ` 209 · 단일 판 APP_PATCH 147) · `audit_flows_1213` 게시판 글 클릭 선택자에 `.bd-post` 포함(공유 글 `article` → `div` 변경 반영). CSS 를 바꾸지 않아 styles.css 끝 기대값(v3.236 블록) 그대로.
- 실서버: `test_v3237` **28/28**(Vercel)·**28/28**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 실서버 C1 은 「지수 15=15점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 37% · 조금 구름」 일치.
- `sw.js` `2026-12-23.3` · 앱 `v3.237`(APP_PATCH 147) · 공지 209개 · 코드 커밋 **`c125273`** · Vercel·GitHub Pages **HTTP 200 + v3.237 + `2026-12-23.3`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3237/hashes.json`) — app.js `3253c924150b` · styles.css `2f3174a60288` · layout-mobile.css `d797108a3cef` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `f318763c0bb7` · index.html `9a96e3351857` · mobile.html `9c318e2f6025` · desktop.html `7fd88e0dbbb9` · data-notices.js `e01c20c2071d` · data.js `a2ab4a7910a5` · records.js `344466a00f2a` · space-ui.js `e944d165b6a0` · 패럴랙스지도.html `034cc116edb5`.
- 스크린샷 `/workspace/screenshots/v3237/`: `vercel_records_ton618_390.png`(우주 기록관 TON 618 26차 문구) · `vercel_calendar_event_390.png`(달력 12/24 보름달 26차 문구) · `vercel_sites_gapyeong_390.png`(관측 명소 가평 연인산 26차 문구) · `vercel_live_switches_390.png`(라이브 설정 스위치 — aria-pressed 제거) + `pages_*` 4장 + 실측 json(`probe_before.json`·`probe_after_local.json`·`axe_before.json`·`axe_after_local.json`·`copy_before.json`·`modals_before.json`·`overlap_before.json`·`focus_before.json`·`measure_v3237.json`·`hashes.json`).

## 2026-12-23 07시 대규모 업데이트 (44.88) — 📰 뉴스 상세 창 닫기(×) 버튼 ↔ 상단 메타 줄 겹침 해소 · 🧹 공유 카드·내 사진 올리기 폼 닫기 버튼 겹침 일괄 정리, 안내 문구 25차 다듬기 — 겹침 38.4×9px → 0(5기기) · 문구 21줄 1,065 → 973자(8.6%↓) · 명소 34곳 URL 33/34(합천 황매산 DNS 환경 장애) · Supabase 0/0/0 — 캐시 `2026-12-23.2` · 검사 28개 — 「v3.236」

07시 대규모 회차(실행 07:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.235 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(계측 한계분 제외) · 글자 겹침 0(인라인 `<b>` 줄 상자 계측 한계 제외) · 키보드 초점 누락 0 · 깨진 그림 0(외부 그림 순간 실패 1건은 재확인 0) · 44px 미만 누름 표적 0(접힌 `details` 안 「원리」 링크 1건은 누를 수 없는 자리)을 확인하고, 뉴스 상세 창 상단 메타 줄과 닫기(×) 버튼의 겹침을 고치고 같은 결의 닫기 버튼 겹침을 일괄 정리했으며, **안내 문구 25차**를 다듬었습니다.

### ① 📰 뉴스 상세 창 닫기(×) 버튼 ↔ 상단 메타 줄 겹침 해소

- 실측(수정 전 v3.235 실서버): 390 뉴스 상세 창에서 상단 메타 줄의 날짜·시각(`2026.12.23 06:09`)이 44×44px 닫기 버튼 아래로 **38.4×9px(면적 345px²)** 겹쳤습니다(긴 사이트 이름 `SpacePolicyOnline.com` 기준 · 실피드 첫 카드는 사이트 이름이 짧으면 가려지지 않았습니다). 360에서는 날짜가 둘째 줄로 내려가 겹치지 않았고 768·1024·1280도 0이었지만, 메타 줄에 오른쪽 여백이 없어 글이 길면 언제든 버튼 아래로 들어갈 수 있었습니다.
- → `styles.css` v3.236: `.nd-meta { padding-right: 46px; }` — 닫기 버튼 폭(44px)과 오른쪽 여백(12px)을 뺀 자리까지 메타 줄이 비켜 씁니다(카드 안쪽 여백 16px → 46px).
- 실측(수정 뒤 로컬·Vercel·Pages, 360·390·768·1024·1280 전 기기): 뉴스 상세 창 메타 줄 ↔ 닫기 버튼 겹침 **0px** · 날짜·시각(`1시간 전 · 2026.12.23 06:09`) 그대로 보임 · 넘침 0 · 콘솔 0.

### ② 🧹 모달·시트 닫기 버튼 겹침 일괄 정리 — 공유 카드 · 내 사진 올리기 폼

- 실측(수정 전 v3.235 실서버, 오버레이 15종 × 5기기 전수: 뉴스·천체·오늘 밤 카드·관측 자료관·내 사진·내 사진 올리기 폼·설치 안내·우주 쿠키·AI 도우미·피드백·라이선스·공유 카드·게시판 글쓰기·라이브 천체 정보): 닫기 버튼과 상단 글자가 겹친 곳은 뉴스 상세 말고 두 곳 더였습니다 — **공유 카드 안내**(`.bwshare-sub` ↔ `.bwshare-close`) **10.1×3.8px(360) · 9.3×3.8px(390·768·1024·1280)** · **내 사진 올리기 폼 안내**(`.ms-form-lead`·`<b>` ↔ `.ms-modal-x`) **5.9×1.2px(360) · 28.9×1.2px(390) · 18.7×1.2px(768)**. 나머지 12종은 겹침 0.
- → `styles.css` v3.236: `.ms-form-card h3, .ms-form-lead { padding-right: 46px; }` · `.bwshare-sub { padding: 0 14px; }` + 공유 카드 안내 문구를 「링크를 보내거나, 아래 QR을 보여 주세요.」로 다듬어(§③) 버튼 아래로 들어가지 않게 했습니다.
- 실측(수정 뒤 로컬·실서버, 5기기): 공유 카드 **0px** · 내 사진 올리기 폼 **0px** · 뉴스 상세 **0px** · 나머지 12종 0 그대로 · 버튼 보이는 크기(44×44 / 데스크톱 38×38·34×34) 그대로 · 넘침 0 · 콘솔 0.

### ③ ✍ 안내 문구 25차 다듬기 — 21줄 1,065 → 973자(8.6%↓)

- 「오늘 밤」 지수 설명 툴팁 「밤하늘 달력과 같은 네 단계(80 이상 최상 · 60–79 양호 · 40–59 보통 · 39 이하 어려움)입니다.」→ 「…어려움).」 · 구름 설명 「…관측이 어렵습니다…추가로 감점합니다」→ 「…어렵습니다…더 감점합니다」 · 「아직 밝아서(박명·낮)…」→ 「아직 밝아(박명·낮)…」.
- 천체 카드 설명 — 「겉보기 등급은 지구에서 본 밝기입니다. 실제 광도는…확인해 보세요.」→ 「…밝기, 실제 광도는…확인하세요.」 · 「도감 목록에서 찾은 천체입니다. 기본 성도에는 아주 어두워 점으로 그리지 않고…」→ 「도감에서 찾은 천체입니다. 기본 성도엔 아주 어두워 점을 찍지 않고…」 · 「확장 성도·Gaia는 퀴즈와 기본 도감(2,589종)에 섞이지 않습니다.」→ 「…나오지 않습니다.」 · 「Gaia DR4/DR3에서 방금 받아 온 별입니다. …지금 본 시야의 중심 구역을…」→ 「…지금 시야 중심 구역을…」.
- 위치 안내 — 「브라우저가 이 사이트의 위치를 막고 있습니다…」→ 「브라우저가 위치를 막고 있습니다…」 · 「…패럴랙스를 열 때마다 조용히 현재 위치로 갱신합니다. 누르면 지금 위치로 다시 잡습니다.」→ 「…앱을 열 때마다 조용히 현재 위치로 갱신합니다. 누르면 다시 잡습니다.」 · 「앞으로 앱을 열 때마다 자동으로 갱신합니다.」→ 「…자동 갱신합니다.」 · 「선택한 관측지·시각 기준입니다. 시간 조정 카드로 바꿀 수 있습니다.」→ 「…시간 조정 카드에서 바꿉니다.」 · 「IAU 88별자리는 1922년 국제천문연맹이 하늘을 88구역으로 나눠 정한 것입니다.」→ 「…나눈 것입니다.」.
- 공유 카드 「링크를 보내거나, 아래 QR을 그대로 보여 주세요.」→ 「…아래 QR을 보여 주세요.」 · 내 사진 올리기 폼 「사진은 이 기기에서 자동으로 1280px·JPEG 로 줄여 올립니다. 인터넷이 되면 패럴랙스 공유 게시판에 올라가 모두가 볼 수 있습니다.」→ 「사진은 이 기기에서 1280px·JPEG로 줄여 올립니다. 인터넷이 되면 패럴랙스 공유 게시판에 올라가 모두가 봅니다.」 · 라이선스 「위 자료를 빼고 나면…」→ 「위 자료를 빼면…」 · 화각 가이드 「두 눈으로 보는 전체 시야는 약 60°. 가운데 선명하게 읽히는 범위는 20~30°입니다.」→ 「두 눈 전체 시야는 약 60°. 가운데 선명한 범위는 20~30°입니다.」 · 퀴즈 닉네임 「쓸 수 없는 표현이 들어 있습니다.」→ 「쓸 수 없는 표현이 있습니다.」 · AI 연결 주소 「…주소를 넣어 주세요」→ 「…주소를 넣으세요」 · 오류 안내 3줄 — 「지금 처리하지 못했습니다. 인터넷 연결을 확인한 뒤 다시 시도해 주세요.」→ 「…확인하고 다시 시도하세요.」 · 「지금은 게시판을 불러오지 못했습니다…」→ 「게시판을 불러오지 못했습니다…」 · 「…어떤 화면에서 무엇이 불편했는지 적어 주시면 큰 도움이 됩니다.」→ 「…어느 화면에서…도움이 됩니다.」.
- 유지: **80 이상 · 60–79 · 40–59 · 39 이하 · 85% · 2,589종 · 1.2° · 1922년 · 88구역 · 1280px·JPEG · 60° · 20~30° · 5자 · http:// · https:// · NASA SkyView · Gaia DR4/DR3** — 숫자·조건·동작 그대로. 기존 회차 테스트가 고정한 구절은 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음) → 교체 없음. 가평 연인산·서산 간월도 등 직전 회차 시간초과 6곳은 모두 200으로 돌아왔습니다.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치 — **지수 14=14점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 41% · 조금 구름**.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3236.py` **28검사**(판·소스 14 · 뉴스 상세 메타 겹침 3 · 닫기 버튼 일괄 정리 3 · 문구 25차 2 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 28/28 · Vercel 28/28 · Pages 28/28**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3235` 31/31 · `test_v3234` 34/34 · `test_v3233` 33/33 · `test_v3232` 34/34 · `test_v3231` 34/34 · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 34/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 38/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패 이전과 동일 — `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값) · `test_v3202` A8 · `test_v3201` D×3(위경도 44px) · `test_v3200` 13건 · `test_v3205` E1(D-Day 시각) · `test_v3227` D2(방위 자릿수) — 시간·날씨 의존 기존 가정.) `test_v3211` B1 은 25차 문구·공지 1개로 390 외톨이 64 → 66(66/532 = 12.4% ≤ 15%)이 되어 한도 65 → 68 로 조정해 **45/45**.
- 기대값 이동: `test_v3200`~`test_v3235`(APP_PATCH 146 · 캐시 `2026-12-23.2` · v3.236 · README 07시 · 공지 208개 · `"n": "44.88"` · `"i": ` 208 · 단일 파일판 APP_PATCH 146) · CSS 를 바꾼 이번 회차에 맞춰 `test_v3231` A11 · `test_v3232` A13 · `test_v3233` A13 · `test_v3234` A13 · `test_v3235` A13(v3.235 「CSS 변경 없음」 단언) 기대값을 v3.236 블록으로 갱신.
- 수정 전 실서버(v3.235) 스캔: **20개 화면 × 5기기**(360·390·768·1024·1280) 가로 넘침 0 · 콘솔 오류 0 · 깨진 그림 0(재확인 — 순간 실패 1건은 외부 그림) · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외 — 「플랜 복사」 1.1 · 「자료 출처 및 라이선스 전체 보기」 1.1 은 그라디언트 배경 계측 한계) · 레드라이트 0 · 390·768·1280 전 화면 작은 누름 표적 0(실험실 접힌 `details` 안 「원리」 링크 1건은 누를 수 없는 자리) · 키보드 초점 누락 0 · 글자 겹침 23건은 모두 인라인 `<b>`/`span` 줄 상자 계측 한계(실제 겹침 0) · 잘림 0(숨은 라이브 `section-head` 등 계측 한계 제외).
- 실서버: `test_v3236` **28/28**(Vercel)·**28/28**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 실서버 E1 은 「지수 14=14점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 42% · 조금 구름」 일치.
- `sw.js` `2026-12-23.2` · 앱 `v3.236`(APP_PATCH 146) · 공지 208개 · 코드 커밋 **`69ac3a2`** · Vercel·GitHub Pages **HTTP 200 + v3.236 + `2026-12-23.2`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3236/hashes.json`) — app.js `9d2439603653` · styles.css `2f3174a60288` · layout-mobile.css `d797108a3cef` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `1079c0412885` · index.html `ddb19cc8a96b` · mobile.html `3b1302da0db3` · desktop.html `c33c4b48db8c` · data-notices.js `e11e02959e35` · night-card.js `0bd3357842b1` · learn.js `51a8b2cdc12d` · learn-plus.js `c9daed16342a` · gallery.js `f4f492756232` · data.js `455e8d0ca794` · data-extra.js `ac245413eefe` · 패럴랙스지도.html `3c3abd7571bf` · learn-qna.js `70afda624131` · records.js `6eb0909a1f77` · mysky.js `6344c5d20ffb` · space-ui.js `1be0c9dc8c93`.
- 스크린샷 `/workspace/screenshots/v3236/`: `vercel_news_detail_390.png`(뉴스 상세 메타 겹침 해소 — before 38.4×9px → 0) · `vercel_share_card_390.png`(공유 카드 안내 — before 9.3×3.8px → 0) · `vercel_msform_390.png`(내 사진 올리기 폼 — before 28.9×1.2px → 0) · `vercel_live_fov_390.png`(화각 가이드 25차 문구) + `pages_*` 4장 + before/after 실측 json(`probe_before.json`·`probe_after_local.json`·`modals_before.json`·`modals_after_local.json`·`modals_after_vercel.json`·`overlap_before.json`·`overlap_after_local.json`·`focus_before.json`·`focus_after_local.json`·`measure_v3236.json`·`hashes.json`).

## 2026-12-23 04시 대규모 업데이트 (44.87) — ♿ 실험실 화면 읽기 「거리」 칸 이름표·계산 결과 알림, 🌐 뉴스 영어 원문 lang="en", 안내 문구 24차 다듬기 — 이름 2/2 교정 · aria-live 0 → 4 · lang="en" 0 → 30/30 · 문구 25줄 1,702 → 1,572자(7.6%↓) — 캐시 `2026-12-23.1` · 검사 31개 — 「v3.235」

04시 대규모 회차(실행 04:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.234 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(계측 한계분 제외) · 글자 겹침 0(인라인 `<b>` 줄 상자 계측 한계 제외) · 키보드 초점 누락 0 · 깨진 그림 0(외부 뉴스 이미지 `onerror` 숨김 제외)을 확인하고, 실험실 「등급 · 거리」 입력칸의 화면 읽기 이름과 계산 결과 알림, 뉴스 영어 원문의 `lang="en"`, **안내 문구 24차**를 고쳤습니다.

### ① ♿ 실험실 화면 읽기 — 「거리」 칸 이름표 2 → 0 · 계산 결과 알림 aria-live 0 → 4

- 실측(수정 전 v3.234 실서버, 390·1280 「등급 · 거리」 탭, Chrome 접근성 트리): 거리 입력칸 `#mgDistance` 의 이름이 **placeholder 「예: 1.344」** 로 읽히고, 단위 선택칸 `#mgUnit` 은 **이름이 비어 있었습니다**. 겉보기·절대 등급 두 칸은 이름이 제대로 있었습니다. 실험실 4탭 `.calc-results` 에 `aria-live` 를 가진 곳은 **0** — 계산 결과가 바뀌어도 화면 읽기가 알리지 않았습니다.
- → `index.html` v3.235: `#mgDistance` `aria-label="거리"` · `#mgUnit` `aria-label="거리 단위"` · 실험실 4탭(노출·광학·등급·거리·시야) `.calc-results` 에 `aria-live="polite"` 4곳.
- 실측(수정 뒤 로컬·실서버): 390·1280 모두 거리 칸 이름 **「거리」** · 단위 **「거리 단위」** · 겉보기 「겉보기 등급 (m)」 · 절대 「절대 등급 (M)」 그대로 · 접근성 트리 live 영역 4탭 모두(노출 4 · 광학 3 · 등급 3 · 시야 3) · 등급·거리 계산 m=4.0 · M=−20.5 → **2.59백만광년 · 「은하 규모의 밝기입니다」** 그대로 · 넘침 0 · 콘솔 0.

### ② 🌐 천문 뉴스 영어 원문 lang="en" — 0 → 30/30

- 실측(수정 전 v3.234 실서버, 390 뉴스 카드 30장): 영어 제목·요약에 `lang` 이 붙은 곳 **0/30** — 화면 읽기가 한국어 규칙으로 영어를 읽었습니다.
- → `news.js` v3.235: `hasHangul()` 로 한글이 없는 제목·요약에만 `lang="en"` — 카드(`.nc-title`·`.nc-sum`), 상세 창(`#newsModalTitle`·`.nd-sum`), 같은 곳의 다른 소식(`.nd-rel-item span`). 한국어 번역(`koTitle`·`koSum`)이 보이는 카드에는 붙이지 않습니다.
- 실측(수정 뒤): 카드 30장 **제목 30/30 · 요약 27/30** `lang="en"` (나머지 3은 한국어 — APOD 안내 등 그대로) · 상세 창 h3·p.nd-sum `lang="en"` · 한국어 번역 상태(`koTitle`·`koSum`)는 `lang` 없음 · 넘침 0 · 콘솔 0 · 카드 `aria-label`(「… 상세 보기」) 유지.

### ③ ✍ 안내 문구 24차 다듬기 — 관측 명소 안내 25줄 1,702 → 1,572자(7.6%↓)

- 관측 명소 안내(`data.js` `D.sites` 34곳 tip·warn) 25줄 — 화성 남양만 93→86 · 강릉 안반데기 77→67 · 서귀포 산방산 92→86 · 구좌 용눈이오름 90→80 · 영양 반딧불이 79→73 · 양평 중미산천문대 74→68 · 합천 황매산 74→69 · 경주 보문호 72→69 · 지리산 성삼재 72→69 · 신안 증도 72→69 · 단양 소백산 70→65 · 태백 매봉산 71→70 · 화천 조경철천문대 67→62 · 영월 별마로천문대 68→66 · 양평 중미산천문대 경고 60→50 · 강화 마니산 61→59 · 서산 간월도 59→47 · 제주 1100고지 63→61 · 평창 육백마지기 59→56 · 대전시민천문대 59→53 · 국립과천과학관 57→53 · 안성맞춤천문과학관 56→51 · 서귀포천문과학문화관 53→49 · 무주 덕유산 향적봉 55→48 · 제천 옥순봉·청풍호 49→46.
- 유지: **Bortle 6 · Bortle 5 · 10°C · 북위 33° · 360° · 1등급 · 21.3등급 · IDA · 1~2등급 · 1,300m · 800mm급 · 30분 · 254mm · 1m · 2시간 · 4,000원 · 10월~4월** — 숫자·조건·동작 그대로. 기존 회차 테스트가 고정한 문구(관측 명소 23차 3줄·조작 사전 등)는 건드리지 않았습니다.

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **27/34** · 404 0 · 시간초과 6곳(가평 연인산·신안 증도·서산 간월도·안성맞춤·서산 류방택·정남진 — 01시 회차에는 200이었고, 외부 조회로 신안·정남진·류방택·안성맞춤은 페이지 살아 있음 확인) · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음) → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 유지 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치 — **지수 14=14점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 41% · 조금 구름**.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3235.py` **31검사**(판·소스 14 · 실험실 화면 읽기 5 · 뉴스 lang 4 · 문구 24차 2 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 31/31 · Vercel 31/31 · Pages 31/31**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3234` 34/34 · `test_v3233` 33/33 · `test_v3232` 34/34 · `test_v3231` 34/34 · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 34/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 37/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패 이전과 동일 — `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값) · `test_v3202` A8 · `test_v3201` D×3(위경도 44px) · `test_v3200` 13건 · `test_v3205` B9(날씨 41% → 32px)·E1(D-Day 시각) · `test_v3227` D2(방위 자릿수) — 시간·날씨 의존 기존 가정.)
- 기대값 이동: `test_v3200`~`test_v3234`(APP_PATCH 145 · 캐시 `2026-12-23.1` · v3.235 · README 04시 · 공지 207개 · `"n": "44.87"` · 생성 2026-12-23 · 2026.12.23 확인일 · CHECKED 2026-12-23 · `"i": ` 207 · 단일 파일판 APP_PATCH 145). CSS 를 바꾸지 않아 `test_v3231` A11 · `test_v3232` A13 · `test_v3233` A13 · `test_v3234` A13 의 styles.css 끝(v3.234 블록) 기대값은 그대로.
- 수정 전 실서버(v3.234) 스캔: **20개 화면 × 5기기**(360·390·768·1024·1280) 가로 넘침 0 · 콘솔 오류 0 · 깨진 그림 0(외부 뉴스 이미지 `onerror` 숨김 제외) · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외 — 「플랜 복사」 1.1 · 「자료 출처 및 라이선스 전체 보기」 1.1 · `.tm-play` 1.04/1.08 은 그라디언트 배경 계측 한계) · 390·1280 전 화면 작은 누름 표적 0(실험실 접힌 `details` 안 「원리」 링크 1건은 누를 수 없는 자리) · 키보드 초점 누락 0 · 글자 겹침 0(인라인 `<b>` 줄 상자 계측 한계 제외) · 잘림 0(숨은 라이브 `section-head` sr-only·장식 표식 제외) · 320px 폭 재배치 20화면 넘침 0.
- 실서버: `test_v3235` **31/31**(Vercel)·**31/31**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 실서버 E1 은 「지수 14=14점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 41% · 조금 구름」 일치.
- `sw.js` `2026-12-23.1` · 앱 `v3.235`(APP_PATCH 145) · 공지 207개 · 코드 커밋 **`f582b8b`** · Vercel·GitHub Pages **HTTP 200 + v3.235 + `2026-12-23.1`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3235/hashes.json`) — app.js `14210985f7a4` · styles.css `4ab48d95e73d` · layout-mobile.css `d797108a3cef` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `a61e8557784d` · index.html `e63c14942e67` · mobile.html `aba1af9233aa` · desktop.html `6132e9e411d6` · data-notices.js `f45252a608dd` · learn.js `51a8b2cdc12d` · data.js `455e8d0ca794` · 패럴랙스지도.html `f976a3e0e7a1` · learn-qna.js `70afda624131` · records.js `6eb0909a1f77` · mysky.js `a449a656b659` · space-ui.js `a0e6767a7435` 등(코드 `news.js` 포함 — 해시 목록 21파일 기준).
- 스크린샷 `/workspace/screenshots/v3235/`: `vercel_lab_magnitude_390.png`(실험실 「등급·거리」 — 거리·거리 단위 이름표) · `vercel_news_cards_390.png`(천문 뉴스 영어 원문 `lang="en"`) · `vercel_news_detail_390.png`(뉴스 상세 영어 제목·요약) · `vercel_sites_copy_390.png`(관측 명소 24차 문구) + `pages_*` 4장 + 실측 json(`probe_before.json`·`contrast_before.json`·`focus_before.json`·`overlap_before.json`·`copy_free.json`·`measure_v3235.json`·`hashes.json`).
- 이번 회차 `styles.css` 변경 없음 — CSS 끝은 v3.234 블록 그대로.

## 2026-12-23 01시 대규모 업데이트 (44.86) — 움직임 줄이기 잔여 애니메이션 2 → 0(도감·실험실 탭 전환), 짧은 라벨·제목 외톨이 줄 → 0·용어사전 작은따옴표 → 「」, 안내 문구 23차 다듬기 — 애니메이션 2 → 0 · 외톨이 360 8·390 8·768 4·1280 12 → 0 · 작은따옴표 24 → 0 · 문구 13줄 469 → 421자(10.2%↓) — 캐시 `2026-12-23.0` · 검사 34개 — 「v3.234」

01시 대규모 회차(실행 01:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.233 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · overflow:clip 잘림 0(숨은 라이브 `section-head` sr-only 제외) · 글자 겹침 0(인라인 `<b>` 줄 상자 계측 한계분 제외) · 키보드 초점 누락 0 · 하위 탭·details 깊은 스캔 0을 확인하고, 움직임 줄이기에 남은 애니메이션과 짧은 라벨·제목의 외톨이 줄, 용어사전의 작은따옴표, **안내 문구 23차**를 고쳤습니다.

### ① ♿ 움직임 줄이기(prefers-reduced-motion) — 남은 탭 전환 애니메이션 2 → 0

- 실측(수정 전 v3.233 실서버, `reduced_motion='reduce'` 에뮬레이션): 도감 탭을 바꿀 때 `.cat-panel` 에 **catIn 0.22s**, 실험실 탭을 바꿀 때 `.lab-panel.is-active` 에 **fadeUp 0.3s** 가 그대로 돌았습니다(390·1280 각각 3탭 · 3탭). 다른 전환 규칙(v3.210·v3.212·v3.232 등)은 이미 꺼져 있었습니다.
- → `styles.css` v3.234: `@media (prefers-reduced-motion: reduce) { .cat-panel, .lab-panel.is-active { animation: none; } }`.
- 실측(수정 뒤 로컬): 390·1280 모두 움직임 줄이기에서 애니메이션·0.05s 넘는 전환 **0** · 일반 모드에서는 `catIn`·`fadeUp` **그대로** · 넘침 0 · 콘솔 0.

### ② 🔤 짧은 라벨·제목 외톨이 줄 → 0 · 용어사전 작은따옴표 24 → 0

- 실측(수정 전 v3.233 실서버): v3.211 의 `p·li·dd { text-wrap: pretty }` · `h3·h4 { text-wrap: balance }` 가 닿지 않는 **span·div 짧은 라벨·제목**에 마지막 줄 외톨이가 남아 있었습니다 — 360 **8** · 390 **8** · 768 **4** · 1280 **12** (예: 390 「오늘 밤」 추천 아래 `.top3-note` 「…흰 줄 / = 지금」 30/305 · 학습관 단원 제목 `.lu-title` · 뉴스 카드 제목 `.nc-title` · 실험실 결과 `.result-note` · 설명서 `.mn-desc` · Bortle 카드 `.b-targets` · 가이드 `.decl-meta` · `.ladder-targets` · 내 사진 `.ms-meta`).
- → `styles.css` v3.234: `.top3-note, .lu-title, .nc-title, .result-note, .mn-desc, .ms-meta, .b-targets, .decl-meta, .ladder-targets { text-wrap: balance; }` — 줄 수·의미·높이는 그대로, 줄 나눔만 고르게.
- 실측(수정 뒤 로컬): 외톨이 360 **8 → 0** · 390 **8 → 0** · 768 **4 → 0** · 1280 **12 → 0** · 390 `.top3-note` 두 줄이 고르게 · 넘침 0.
- 함께: 용어사전 「비유」·「부록」 문장의 직선 작은따옴표 `'경도'`·`'양동이'`·`'밝기'` 등 **12쌍(글자 24) → 0**(한 꼴 「」) · 펼친 화면 기준 16 → 0.

### ③ ✍ 안내 문구 23차 다듬기 — 13줄 469 → 421자(10.2%↓)

- 「오늘 밤」 발치 「— 달·광공해까지 **함께** 관측 지수에 반영됩니다.」 26→23 · 관측 계획 체크리스트 — 일몰·천문박명 28→22(「이 사이트」 덜기) · 주차·화장실·통제 19→16(「여부」 덜기) · 날씨 예보 22→20(구름량→구름) · 관측 로그 빈 목록 26→23(「아직」 덜기).
- 마이페이지 — 「로그인하면 글·사진·댓글이 모입니다」 21→19 · 「공유한 사진은 「📸 내 사진」에 모입니다」 25→22(「아래」 덜기).
- 설명서 — 계획 공유 28→23(「한 번에」 덜기) · 오늘 밤 카드 115→104(「달 떠 있는 시간」→「달 뜬 시간」 · 「그린 것입니다」→「그립니다」 · 「그립니다」 괄호 덜기) · 인터넷 없이 30→29(「전파가」→「전파」).
- 관측 명소 안내 — 상시 자유관람 37→34 · 천체관측실·투영실 41→38(「먼저」 덜기) · 강설 통행 51→48(「가능」 덜기).
- 유지: **17시 → 다음 날 07시 · 1080×1350 · 「이미지로 저장」 · 「공유」 · 「📸 내 사진」 · 50% 할인 · 주차·화장실 · 구름·강수 · 첫 관측 · 「오늘 밤」** (기존 회차가 고정한 구절은 그대로 — 기존 회차 테스트가 넣은 구절과 충돌하는 줄은 건드리지 않았습니다).

### ④ 📅 관측 명소 34곳 URL·최종 확인일 2026.12.23 · Supabase 0/0/0

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음) → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.23** 갱신 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치 — 예보 연결 실패 순간 **지수 21=21점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 맑은 하늘 가정**, 예보 수신 시 **지수 16=16점 · 달 100% · 구름 33%=33% · 달이 밤새 떠 있음**. 달력 일정 38개(다음 12/24 보름달, 이후 2027~2029).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments) · 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3234.py` **34검사**(판·소스 14 · 움직임 줄이기 3 · 짧은 라벨 5 · 문구 23차 6 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 34/34 · Vercel 34/34 · Pages 34/34**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3233` 33/33 · `test_v3232` 34/34 · `test_v3231` 34/34 · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 34/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 37/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일. 이번 회차 새 실패 없음 — `test_v3227` D2 1건은 2자 방위 「남동 54°」 시간 의존 기존 가정, `test_v3205` B9(360 `#heroScoreBasis` 「밤 평균 구름 42% · 달 100%」 두 줄 32px — 수정 전 원격 v3.233 도 32px) · E1(D-Day 「그날 HH:MM」 01시 기준 03:00) 은 날씨·시각에 따른 기존 가정.)
- 기대값 이동: `test_v3200`~`test_v3233`(APP_PATCH 144 · 캐시 `2026-12-23.0` · v3.234 · README 01시 · 공지 206개 · `"n": "44.86"` · 생성 2026-12-23 · 2026.12.23 확인일 · CHECKED 2026-12-23 · `"i": ` 206 · 단일 파일판 APP_PATCH 144) · `test_v3231` A11 · `test_v3232` A13 · `test_v3233` A13 styles.css 끝 = v3.234 블록(`.ladder-targets { text-wrap: balance; }`).
- 수정 전 실서버(v3.233) 스캔: 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(숨은 라이브 `section-head` 제외) · 글자 겹침 0(인라인 `<b>` 줄 상자 계측 한계분 제외) · 하위 탭·details·모달 깊은 스캔 0 · 키보드 초점 누락 0 · 가로 화면 폰(844×390·667×375·932×430) 넘침 0 · 글자 크기 최대(21px) 20화면 넘침 0. 딥스캔 47건은 기존 남은 항목 그대로(`.cc-sc` 13칸 24×44 · 관측 지도 SVG 마커 17곳 · `label.live-field` 묶음 상자 2).
- 실서버: `test_v3234` **34/34**(Vercel)·**34/34**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 실서버 E1 은 Open-Meteo 연결 실패 순간 「지수 21=21점 · 달 100%=100% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 맑은 하늘 가정」 일치.
- `sw.js` `2026-12-23.0` · 앱 `v3.234`(APP_PATCH 144) · 공지 206개 · 코드 커밋 **`439db01`** · Vercel·GitHub Pages **HTTP 200 + v3.234 + `2026-12-23.0`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3234/hashes.json`) — app.js `b4854baecf8e` · styles.css `4ab48d95e73d` · layout-mobile.css `d797108a3cef` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `04289b2e8415` · index.html `eb9ae65d7e7a` · mobile.html `f4acacf1df29` · desktop.html `1e2cca1ce4f8` · data-notices.js `955b3e87a9c7` · learn.js `51a8b2cdc12d` · data.js `4a4eb4f94048` · 패럴랙스지도.html `5a2df23c1144` · learn-qna.js `70afda624131` · records.js `6eb0909a1f77` · mysky.js `a449a656b659` · space-ui.js `a0e6767a7435` 등.
- 스크린샷 `/workspace/screenshots/v3234/`: `vercel_today_top3_390.png`(「오늘 밤」 추천 안내 두 줄 고르게) · `vercel_learn_titles_390.png`(학습관 단원 제목) · `vercel_glossary_quote_390.png`(용어사전 「경도」) · `vercel_plan_check_390.png`(체크리스트 23차) + `pages_*` 4장 + before/after 실측 json(`before_local.json`·`after_local.json`·`probe_before.json`·`deep_before.json`·`overlap_before.json`·`clip_before.json`·`focus_before.json`·`subscan_before.json`·`hashes.json`).

## 2026-12-22 22시 대규모 업데이트 (44.85) — 슬라이더 누름 높이 44px(라이브 ⚙ 조작·관측 로그·실험실 26~34 → 44px), 안내 문구 22차 다듬기 — 26~34 → 44px(보이는 막대·차지 높이 그대로) · 문구 13줄 457 → 390자(14.7%↓) · 명소 34곳 URL 확인(33/34 · 황매산 DNS 환경 장애) · Supabase 0/0/0 — 캐시 `2026-12-22.7` · 검사 33개 — 「v3.233」

22시 대규모 회차(실행 22:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.232 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · overflow:clip 잘림 0(숨은 라이브 `section-head` sr-only 제외) · 진짜 글자 겹침 0(줄 클램프 상자 제외)을 확인하고, 슬라이더 누름 높이와 **안내 문구 22차**를 고쳤습니다.

### ① 👆 슬라이더 누름 높이 44px — 라이브 ⚙ 조작 · 관측 로그 · 실험실

- 실측(수정 전 v3.232 실서버): 데스크톱 1280 에서 `#liveAz`·`#liveAlt`·`#liveFov` **306×26px**(여백 -8px) · `#liveGrid` **129×26px**(-5px) · `#logSeeing`·`#logTrans` **417×26px**(-2px) · `.ex-preview-range`(`#exSecs`) **516×26px**(-2/-6px) — ±19px 위아래가 빗나갔습니다(hit `LRT.`/`LR..`). 768 도 방위·고도·시야 **349×26px**. 폰(coarse)은 라이브 3개 **364×30px**(margin 0) · 격자 **129×34px** · 실험실 **304×34px** (관측 로그 334×44px 는 이미 44).
- → `styles.css` v3.233: `@media (hover:hover) and (pointer:fine)` 에서 `.live-field` **44px / -17px** · `.live-grid-range` **44px / -14px** · `.log-form` **44px / -11px** · `.ex-preview-range` **44px / -11/-15px**. `@media (pointer:coarse)` 에서 `.live-field` **44px / -7px** · `.live-grid-range` **min-height 44 / -5px** · `.lab-panel input[type=range]` **min-height 44 / -3/-5px**. `layout-mobile.css` 끝에 폰 라이브 슬라이더 `height: 44px; margin: -7px 0`(v3.222 의 30px 규칙 위에 덮어씀). 보이는 트랙 6~8px · 손잡이 26px · 차지하는 줄 높이(1280: 10/16/22/18px · 390: 30/34/36px)는 그대로입니다.
- 실측(수정 뒤 로컬): **390·768·1280 모두 44px** — 1280 라이브 306×44(-17) · 격자 129×44(-14) · 로그 417×44(-11) · 실험실 516×44(-11/-15) · 768 라이브 349×44 · 390 라이브 364×44(-7) · 격자 129×44(-5) · 실험실 304×44(-3/-5) · 로그 334×44 그대로.
- 딥스캔(수정 뒤 로컬): 전체 **54 → 47건** — `d1280:live` 5→2(남은 2는 슬라이더를 감싼 `label.live-field` 306×32 묶음 상자) · `d1280:plan` **2→0** · `d1280:lab:exposure` **1→0** · `d1280:lab` **1→0**. 남은 것은 「오늘 밤」 시각별 관측 지수 13칸 `.cc-sc` 24×44(한 줄 13칸 구조 — 높이 44px · WCAG 2.5.8 AA 24×24 충족) · 관측 지도 SVG 마커 17곳(`nearestMarker` 40px 가장 가까운 마커로 누름 판정).
- 수정 뒤 20화면 × 5기기 스윕(로컬): 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외 — 「플랜 복사」·「자료 출처 및 라이선스 전체 보기」 그라디언트 버튼 1.1 은 기존 측정 한계) · 레드라이트 0. 「오늘 밤」 카드·달력 22시 지수 등은 아래 ③ 참고.

### ② ✍ 안내 문구 22차 다듬기 — 13줄 457 → 390자(14.7%↓)

- 게시판·내가 찍은 하늘 게스트 안내(auth.js) 30→21(로그인 없이 읽기·관측·검색 그대로) · 학습관 단계 설명 4줄 — 초등 28→27(그림·손으로 익히기) · 중등 33→27(관측·계산으로 확인) · 천문→물리·화학·생명과학 41→35(읽기 · 빛·핵·분자·생명의 흔적) · 대학 심화 32→27(별·행성 읽기).
- 관측 계획 체크리스트(data.js) 보호자·동행 22→20(위치·귀가 시간) · 초보자 가이드 천문박명 30→26(은하수는 이 이후) · 실험실 35mm 환산 21→18 · 500 법칙 21→18.
- 마이페이지 즐겨찾기 빈 목록 52→50(도감·라이브 하늘) · 게시판 댓글 로그인 안내 40→35(적은 내용은 그대로 남습니다) · 내가 찍은 하늘 사진 정보 고치기 56→38(제목·관측 정보·소감만 고칩니다 · 저장하면 게시판에 바로 반영) · 빈 사진 목록 51→48.
- 유지: **로그인 없이 · 1000px · JPEG · 기록당 4장 · 11단원 · 8단원 · ☆ 즐겨찾기 · 5분 · 44px · 2026.12.22 · 도감·라이브 하늘·전천 지도 · 관측 후기·장비·질문** (기존 회차가 고정한 문구는 그대로).

### ③ 📅 관측 명소 34곳 URL·최종 확인일

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음)이나 한국관광공사 무장애 관광정보·K-TRIP TIPS 에 같은 공식 홈페이지로 등재 → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치 — 예보 수신 시 **지수 15=15점 · 달 96%=96% · 구름 45%=45% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」)** · Open-Meteo 429 순간에는 **23=23점 · 맑은 하늘 가정** 일치. 달력 일정 38개(오늘 12/22 유성우·12/24 보름달, 이후 2027~2029).

### ④ 🗂 Supabase 게시판 — 검토 대기 0 / 0 / 0

- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3233.py` **33검사**(판·소스 14 · 슬라이더 44px 10 · 문구 22차 4 · 오늘 밤=달력 1 · 지켜진 것 4) — **로컬 33/33**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3232` 34/34 · `test_v3231` 34/34 · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 35/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 12-20) · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일.)
- 기대값 이동: `test_v3200`~`test_v3232`(APP_PATCH 143 · 캐시 `2026-12-22.7` · v3.233 · README 22시 · 공지 205개 · `"n": "44.85"`) · `test_v3231` A11·`test_v3232` A13 styles.css 끝 = v3.233 블록 · `test_v3204` C3 (44px · margin -17/-14/-11/-11) · `test_v3222` C1·C3·C4·C5 (44px · margin -7px) — 슬라이더 44px 변경에 맞춰 갱신.
- 수정 전 실서버(v3.232) 스캔: 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(숨은 라이브 `section-head` 제외) · 진짜 글자 겹침 0(줄 클램프 상자 제외 — `.nc-sum`·`.obj-brief`·`.bd-body`) · 하위 탭·details·모달 깊은 스캔 0 · 키보드 초점 누락 0. 딥스캔 54건 중 이번에 고친 것 외 남은 것: `.cc-sc` 13칸 24×44(11) · 관측 지도 SVG 마커 17곳(지역)·17곳(명소 층) · `label.live-field` 묶음 상자 2.
- 실서버: `test_v3233` **33/33**(Vercel)·**33/33**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 실서버 E1 은 Open-Meteo 429 로 「지수 23=23점 · 달 96%=96% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 예보 연결 실패(맑은 하늘 가정)」 일치.
- `sw.js` `2026-12-22.7` · 앱 `v3.233`(APP_PATCH 143) · 공지 205개 · 코드 커밋 **`3d5d0aa`** · Vercel·GitHub Pages **HTTP 200 + v3.233 + `2026-12-22.7`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3233/hashes.json`) — app.js `b3a399d882ad` · styles.css `ca2c90ff7697` · layout-mobile.css `d797108a3cef` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `5064acacfcfc` · index.html `fe390a160df9` · mobile.html `fdc5ad291048` · desktop.html `45b4ec5f78ba` · data-notices.js `6fcbd17e5d0e` · learn.js `51a8b2cdc12d` · data.js `51c6f7a40218` · 패럴랙스지도.html `713e0ead30ec` · learn-qna.js `70afda624131` · records.js `6eb0909a1f77` · mysky.js `a449a656b659` · space-ui.js `a0e6767a7435` 등.
- 스크린샷 `/workspace/screenshots/v3233/`: `vercel_live_sliders_390.png` · `vercel_live_sliders_1280x800.png` · `vercel_lab_390.png` · `vercel_board_390.png` + `pages_*` 4장 + before/after 실측 json(`probe_before.json`·`probe_after_local.json`·`deep_before.json`·`deep_after.json`·`ranges_before2.json`·`ranges_after.json`·`reach_before.json`·`reach_after.json`·`subscan_before.json`·`overlap_before.json`·`overlap2_before.json`·`contrast_before.json`·`clipped_before.json`·`focus_before.json`·`hashes.json`).

## 2026-12-22 19시 대규모 업데이트 (44.84) — 라이브 HUD 「센서 꺼짐」 칩 손끝 44px·칩 줄 간격 8 → 14px, 라이브 안내판 닫기 44px, 안내 문구 21차 다듬기 — 센서 칩 ±19px 위아래 실패 → 6방향 잡힘 · 44px 겹침 0 · 안내판 닫기 24×24·40×26 → 44px · 문구 12줄 461 → 407자(11.7%↓) — 캐시 `2026-12-22.6` · 검사 34개 — 「v3.232」

19시 대규모 회차(실행 19:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.231 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0을 확인하고, 라이브 HUD 「센서 꺼짐」 칩의 손끝 표적, 안내판 닫기 버튼, **안내 문구 21차**를 고쳤습니다.

### ① 👆 라이브 HUD 「센서 꺼짐」 칩 44px — 두 번째 칩 줄 간격 8 → 14px

- 실측(수정 전 v3.231 실서버, 390): `#liveSensorChip` 은 **64×30px** 이라 ±19px 위·아래가 빗나갔습니다 — 위는 `liveCanvas`, 아래는 바로 아래 딥스카이 칩(`.live-deep-chip` ::after 44px, 중심 간 38px)이 잡혔습니다. 360·768·1024·1280 도 같았습니다.
- → `styles.css` v3.232: `#liveSensorChip { position: relative; }` + `::after` **height 44px** (보이는 30px·글자·색 그대로) · 색 전환 .15s(reduced-motion 즉시) · 둘째 줄 칩 `.live-deep-chip` top `var(--live-hud-b) + 8px` → **+14px** (`layout-mobile.css` 모바일 규칙도 +14px).
- **함께 내린 자리**(칩 두 줄 아래): 🧭 나침반 안내 `.live-comp-hint` b+12 → **b+52px** · 🎯 찾기 안내 `.lguide-bar` b+36(모바일)/40(기본) → **b+52px** · 모바일 ⚙ 조작 열었을 때 확대/축소 열 b+46 → **b+52px** (layout-mobile.css 3곳).
- 실측(수정 뒤 로컬): **360·390·768·1024·1280** 모두 보이는 64/68×30 그대로 · **±19px 6방향 모두 센서 칩** · 칩 줄 간격 **14px**(데스크톱 15px — 테두리 1px) · 44px 누름 면 겹침 **0** · 딥스카이 칩 ±19px 4방향 유지 · 안내판이 딥칩 아래 **7~8px** · 390 ⚙ 조작 확대 열 위 8px 아래 44×44 버튼 6개 유지.

### ② 👆 라이브 안내판 닫기 44px — 🎯 찾기 안내 ✕ · 🧭 나침반 안내 닫기

- 실측(수정 전 v3.231 실서버): 데스크톱 1280 `.lguide-x` **24×24px**(±19px 4방향 실패) · `.lch-x` **40×26px**(위아래 실패, 390·1280 모두).
- → `styles.css` v3.232: `.lguide-x, .lch-x { position: relative; }` + `::after` **44×44px** 가운데 정렬 (보이는 크기 그대로 · 휴대폰 `.lguide-x` 는 이미 44×44).
- 실측(수정 뒤 로컬): **390·1280** `.lguide-x`·`.lch-x` 모두 ±19px 4방향 잡힘 · 보이는 크기 24×24(1280)·40×26 그대로 · 44×44 누름 면.

### ③ ✍ 안내 문구 21차 다듬기 — 12줄 461 → 407자(11.7%↓)

- 학습관 Q&A 머리 64→57(궁금했던 질문→질문 · 결론·쉬운 이유 · 「오개념 짚기」에 따로 모았습니다) · 검색 안내 꼬리 「질문을 누르면」→「누르면」 21→17 · 빈 결과 37→35 · 개념 검색 결과 꼬리 「단원을 누르면」→「누르면」 15→11 · 개념 검색 빈 결과 49→43(따옴표·쉼표→가운뎃점).
- 우주 기록관 「🔭 이 천체는 맨눈으로…」→「🔭 맨눈으로…」 48→42 · 자료 안내 「자료에서 확인한 값이고…함께 적었습니다」→「자료로 확인했고…에 적었습니다」 65→58.
- 내가 찍은 하늘 결과 「카드를 누르면 크게 볼 수 있습니다」→「카드를 누르면 크게 보기」 36→30 · 우주 자료관 「10,000장 가운데」→「10,000장 중」 33→31 · 「아래로 내리면」→「내리면」 31→27.
- 관측 체크리스트 「보온 내의 + 플리스 + 방풍 재킷」→「보온 내의·플리스·방풍 재킷」 34→30 · 「손가락이 얼면」→「손이 얼면」 28→26.
- 유지: **100개 · 한 줄 결론 · 쉬운 이유 · 오개념 짚기 · 결론과 이유 · 라이브 하늘에서 그 방향을 알려 줍니다 · 공개 논문·NASA·ESA · 10,000장 · 새로 섞기로 다른 묶음 · 모두에게 공유 중 · 방풍 재킷 · 여름에도 밤은 춥습니다 · 장비 조작 불가** (조작 사전 37줄은 20차에서 완료).

### ④ 📅 관측 명소 34곳 URL·최종 확인일

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34** · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음)이나 한국관광공사 무장애 관광정보·K-TRIP TIPS 에 같은 공식 홈페이지로 등재 → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(지수 14=14점 · 달 96%=96% · 구름 48%=48% · 달이 밤새 떠 있음).

### ⑤ 🗂 Supabase 게시판 — 검토 대기 0 / 0 / 0

- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3232.py` **34검사**(판·소스 13 · 라이브 HUD 6 · 안내판 닫기 4 · 문구 21차 6 · 오늘 밤=달력 1 · 지켜진 것 4) — **로컬 34/34**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3231` 34/34 · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 34/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일. 이번 회차 21차 문구·공지 1개로 `test_v3211` B1 390 외톨이 61 → 64(64/525 = 12.2% ≤ 15%) 한도 65로 조정. `test_v3227` D2 1건은 19시 방위 표시가 「북서 81°」(2자 방위+두 자리 각도)라 고정 길이 49와 달라 실패 — 시간 의존 기존 가정.)
- 기대값 이동: `test_v3200`~`test_v3231`(APP_PATCH 142 · 캐시 `2026-12-22.6` · v3.232 · README 19시 · 공지 204개 · `"n": "44.84"`) · `test_v3231` A11 styles.css 끝 = v3.232 블록.
- 실서버: `test_v3232` **34/34**(Vercel)·**34/34**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages).
- `sw.js` `2026-12-22.6` · 앱 `v3.232`(APP_PATCH 142) · 공지 204개 · 코드 커밋 **`33ffb68`** · Vercel·GitHub Pages **HTTP 200 + v3.232 + `2026-12-22.6`** · 핵심 21파일 해시 세 곳 동일(`screenshots/v3232/hashes.json`) — app.js `4ca6fc1d81e2` · styles.css `99d8e1d00124` · layout-mobile.css `fc1e7ae844d2` · sw.js `81deaade77c9` · index.html `be0c87f6b6f6` · mobile.html `3ee146b8d675` · desktop.html `f83739109b66` · data-notices.js `2d0884b7cc19` · learn-qna.js `70afda624131` · learn.js `062a6cee236f` · records.js `6eb0909a1f77` · mysky.js `b861d8524b35` · space-ui.js `a0e6767a7435` · data.js `6dda29cc75ae` · 패럴랙스지도.html `ca40a0e754b4` 등.
- 스크린샷 `/workspace/screenshots/v3232/`: `vercel_live_390.png` · `vercel_guide_390.png` · `vercel_learn_390.png` · `vercel_live_1280x800.png` + `pages_live_390.png` · `pages_guide_390.png` · `pages_learn_390.png` · `pages_live_1280x800.png` + before/after 실측 json(`probe_before.json`·`probe_after_local.json`·`deep_before.json`·`deep_after.json`·`overlap_before.json`·`overlap_after_local.json`·`contrast_before.json`·`hud2_before.json`·`hud2_after.json`·`xhit_before.json`·`xhit_after.json`·`hashes.json`).

## 2026-12-22 17시 대규모 업데이트 (44.83) — 라이선스 창 제목·닫기 버튼 겹침(390 27×10px) 해소, 라이선스 목차 버튼·사진 「원본 보기」 손끝 44px, 안내 문구 20차 다듬기 — 겹침 27×10 → 0 · 목차 8버튼 30 → 44px · 원본 보기 30 → 44px · 문구 3줄 341 → 316자(7.3%↓) — 캐시 `2026-12-22.5` · 검사 32개 — 「v3.231」

17시 대규모 회차(실행 17:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.230 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0을 확인하고, 라이선스 창 제목과 44px 닫기 버튼의 겹침, 라이선스 목차 버튼과 사진 갤러리 「원본 보기 ↗」의 손끝 표적, **안내 문구 20차**를 고쳤습니다.

### ① 🏷 라이선스 창 제목 ↔ 44px 닫기 버튼 겹침(390 27×10px) → 0

- 실측(수정 전 v3.230 실서버, 390): 「자료 출처 및 라이선스」 창 제목 `.lic-title` 한 줄 글자 상자 `[23,70→354,88]` 이 닫기 버튼 `.lic-x` `[327,36→371,80]`(v3.230 에서 44×44 로 커짐)과 **27×10px** 겹쳐 마지막 「다」가 ✕ 원 아래 들어갔습니다. 360 은 제목이 두 줄(226·147)이라 0, 768·1280 도 0.
- → `styles.css` v3.231 블록: `.lic-title { padding-right: 46px; }` — 제목이 ✕ 자리를 비켜 자연스럽게 두 줄로 나뉩니다.
- 실측(수정 뒤 로컬): 390 제목 두 줄 `[23,70→226,88]`·`[23,94→147,112]` → 겹침 **0** · 360·768·1280 겹침 0 · 카드 `scrollWidth == clientWidth`(342/372/734/858).

### ② 👆 손끝 44px — 라이선스 창 「자료 갈래」 목차 8버튼 · 사진 「원본 보기 ↗」

- 실측(수정 전 v3.230 실서버): 라이선스 창 목차 `.lic-toc > button` 8개가 360·390·768 모두 **높이 30px**(±19px 위아래 hit 실패) · 상세 창 사진 갤러리 「원본 보기 ↗」 `a.sg-link` 는 **누름 높이 31px(390)·30px(1280)**(v3.205 ::after 30px · 폭 58 · 글자 18px 그대로).
- → `styles.css`: `@media (max-width: 820px), (pointer: coarse) { .lic-toc > button { min-height: 44px; } }` · `a.sg-link::after, a.cp-link::after { height: 44px; }`(v3.205 30px 규칙 위에 덮어씀 — 목록이 빽빽한 `a.lic-n`·`a.lic-tag-l` 58개는 30~31px 그대로) · `.lic-toc > button` 색·테두리 전환 .15s (reduced-motion 즉시).
- 실측(수정 뒤 로컬): 목차 8버튼 **44px**(360·390·768 · 위아래 ±19px 잡힘) · 1280 데스크톱 포인터는 30px 그대로 · sg-link 누름 높이 **45px(390)·44px(1280)** · 좌우 ±19px 잡힘 · 크기 58×18 그대로.

### ③ ✍ 안내 문구 20차 다듬기 — 조작 사전 마지막 3줄 341 → 316자(7.3%↓) · 37줄 전체 완료

- 조작 사전 남은 3줄: 낮·박명에는 밤하늘 기준 안내 104→92(해 진 뒤 천문박명까지 남으면→천문박명 전…이면 · 폰 라이브 하늘 맨 위→라이브 하늘 위) · 별자리 통째로 숨기기 108→99(한 번에→모두 · 전천 지도 버튼과 같은 상태이고→전천 지도와 같은 스위치 · 함께 돌아옵니다→돌아옵니다) · 동양 성좌에도 그림 129→125(시야 중앙→중앙 · 금빛 광배와 전통 문양이 깔려→금빛 광배·전통 문양으로 채워).
- 유지: **☀️ 지금은 낮 · 🌆 아직 박명 · 예: 18:49까지 · 「하늘 시각」의 밤 시각 · ✨ 별자리 보이기 · 연결선·이름표·그림 · 별·은하수·행성·달 · 전천 지도 · ✨ 별자리 그림 · IAU 88별자리 · 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 · 312성좌**.
- 이로써 조작 사전 `.op-item` 37줄 전체가 정리 완료(18차 16줄 · 19차 18줄 · 20차 3줄).

### ④ 📅 관측 명소 34곳 URL·최종 확인일

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34**(강화 마니산 `https://www.ganghwa.go.kr/manisan/` 200 포함) · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음)이나 한국관광공사 무장애 관광정보(2026-12-18 수정)·K-TRIP TIPS 에 같은 공식 홈페이지로 등재 → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치 예보 수신 시 지수 14=14점 · 달 96%=96% · 구름 48%=48% · 달이 밤새 떠 있음 일치. (Open-Meteo 429 순간에는 지수 23=23점 · 맑은 하늘 가정 일치)

### ⑤ 🗂 Supabase 게시판 — 검토 대기 0 / 0 / 0

- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- - 새 검사 `tools/test_v3231.py` **34검사**(판·소스 11 · 라이선스 창 7 · 사진 원본 보기 2 · 문구 20차 3 · 오늘 밤=달력 1 · 지켜진 것 7) — **로컬 34/34**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3230` 37/37 · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 35/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일.)
- 기대값 이동: `test_v3200`~`test_v3230`(APP_PATCH 141 · 캐시 `2026-12-22.5` · v3.231 · README 17시 · 공지 203개 · `"n": "44.83"`) · 20차 문구에 맞춰 `test_v3215`(op-low-sun 124 · op-con-art 144 · 합 1,008자 · 판정 문구) · `test_v3217`(man2023 99 · man2027 125 · man1971 92 · 합 1,336자).
- 실서버: `test_v3231` **34/34**(Vercel)·**34/34**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages).
- `sw.js` `2026-12-22.5` · 앱 `v3.231`(APP_PATCH 141) · 공지 203개 · 코드 커밋 **`55f8929`** · Vercel·GitHub Pages **HTTP 200 + v3.231 + `2026-12-22.5`** · 핵심 17파일 해시 세 곳 동일(`screenshots/v3231/hashes.json`) — app.js `9bf70f28d38a` · styles.css `a8d592535aa6` · sw.js `55d8884e5d0b` · index.html `82ba1517f818` · data-notices.js `850a03c39485` · 패럴랙스지도.html `5e0e83ab13ea` 등.
- 스크린샷 `/workspace/screenshots/v3231/`: `vercel_license_390.png` · `vercel_modal_390.png` · `vercel_license_1280x800.png` · `vercel_manual_390.png` + `pages_license_390.png` · `pages_modal_390.png` · `pages_license_1280x800.png` · `pages_manual_390.png` + before/after 실측 json(`probe_before.json`·`probe_after_local.json`·`deep_before.json`·`overlap_before.json`·`contrast_before.json`·`after_measure.json`·`hashes.json`).

## 2026-12-22 14시 대규모 업데이트 (44.82) — 모달·더보기·학습 Q&A·달력 범례의 11.2px 글자 바닥, 상세 창 서양/동양·사진 화살표·창 닫기 손끝 44px, 더보기 「데스크톱 현재」 칩 넘침 해소, 안내 문구 19차 다듬기 — 10.2~11.04px → 11.2px 이상 · .myth-switch 25 → 44px · .mv-chip.is-now 108/104 → 104/104px · 문구 18줄 812 → 705자(13.2%↓) — 캐시 `2026-12-22.4` · 검사 37개 — 「v3.230」

14시 대규모 회차(실행 14:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.229 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0을 확인하고, 전체 문서 텍스트와 모달·더보기·하위 탭까지 넓힌 스캔에서 찾은 **11.2px 미만 글자** · **상세 창 손끝 표적** · **더보기 판 고르기 칩 넘침**과 **안내 문구 19차**를 고쳤습니다.

### ① 🔤 11.2px 글자 바닥 — 모달·더보기·학습 Q&A·달력 범례·도감 출처

- 실측(수정 전 v3.229 실서버): 20화면 스윕은 `section[data-view]` 의 보이는 글자만 봐 0이었지만, 전체 문서 텍스트 노드와 모달·더보기·하위 탭까지 훑으니 11.2px 미만이 남아 있었습니다 — 도감 상세 모달 `.md-stat span` 10.88 · `.vb-big .vb-ends` 10.88 · `.sg-count`·`.sg-cap span`·`.sg-cap a` 10.88(14개) · 「자료 출처 및 라이선스」 창 `.lic-tag` 10.88(22개) · ☰ 더보기 `.more-title` 10.24(5개)+이모지 5 · `.mi-txt small` 11.04(1) · 학습관 Q&A `.qna-tag` 10.88(100개) · 달력 범례 `.skc-legend span` 10.88(6) · 명소 지도 범례 `.krmap-legend` 10.88(5) · 도감 출처 `.cat2-src`·`.src-link` 11.0(2) · 게시판 `.bd-cat` 11.0(1) · 라이브 `.lo-note` 11.04(1280, 6) · 개발자 `.dev-legend` 10.88.
- → `styles.css`: 위 전부 **`.70rem`(11.2px)** 로. `.mv-chip .ver-now` 10.24px 는 `test_v3207` 이 고정한 값이라 그대로 두었습니다.
- 실측(수정 뒤 로컬): 390·768·1280 전체 문서에서 **11.2px 미만 HTML 글자 0**(남은 것은 지도·별자리 SVG 라벨 8~10px 과 `.ver-now` 10.24px 뿐) — 모달 14→0 · 라이선스 22→0 · 더보기 12→1 · Q&A 100→0 · 달력 6→0 · 명소 5→0 · 도감 2→0 · 게시판 1→0 · 라이브 6→0.

### ② 👆 손끝 44px — 상세 창 「서양/동양」 · 사진 화살표 · 라이선스·공유 닫기

- 실측(수정 전 v3.229): 상세 창 별자리 유래 전환 `.myth-switch` **90×25px**(±19px 상하 hit 실패) · 사진 갤러리 화살표 `.sg-arrow` **36×36**(1280) · 라이선스 닫기 `.lic-x` **36×36** · 공유 카드 닫기 `.bwshare-close` **32×32**.
- → `styles.css`: `.myth-switch` **min-height 44px · padding 3px 8px** · `.sg-arrow` **44×44** · `.lic-x` **44×44** · `.bwshare-close` **44×44**.
- 실측(수정 뒤 로컬): myth **100×44**(390·768·1280) · sg-arrow **44×46**(390·768)·**44×44**(1280) · lic-x **44×44** · bwshare-close **44×44** · 모달 가로 넘침 0.

### ③ 🖥 더보기 판 고르기 「데스크톱 현재」 칩 4px 넘침(1280) → 0

- 실측(수정 전 v3.229 실서버, 1280 더보기): `.mv-chip.is-now` 칩 내용 **108px** vs 칩 **104px** — 이모지가 왼쪽 3px, 「현재」 알약이 오른쪽 3px 칩 밖으로 나왔습니다.
- → `styles.css`: `.mv-chip { gap: 4px; }` · `.mv-chip .ver-now { padding: 1px 4px; }`.
- 실측(수정 뒤 로컬): 1280 `scrollWidth 104 == clientWidth 104` · 세 칩 106px 로 동일 · 390·768 변화 없음.

### ④ ✍ 안내 문구 19차 다듬기 — 18줄 812 → 705자(13.2%↓)

- 조작 사전 나머지 18줄: 실시간 센서 추적 35→31 · 시간 프리셋 48→39 · 시간 감기·역재생 44→38 · 위성·화각 34→32 · 천체 정보 카드 33→32 · 센서 따라오는 정도 34→32 · 서양 IAU 88↔동양 312성좌 102→84 · 지도 확대·축소 39→35 · 확대한 뒤 이동 32→26 · 확대 초기화 26→21 · 지도의 별자리도 동양으로 81→60 · 그 자리 정보 42→37 · 시각 다이얼 48→44 · 밤하늘 타임랩스 37→33 · 창부터 닫기 42→34 · 위치 자동 갱신 65→61 · 전체 목차 36→35 · 키보드 단축키 34→31.
- 그대로 둔 것: **지금·일몰·20시·22시·자정·새벽 2시 · 1·5·10·30분/초 · 3.5× · 0~24시 · 312성좌(삼원·28수) · 88·312성좌 · ISS·톈궁·허블 · 「내 위치 · 자동」 · 아이폰 「허용」 · / · ? · Esc · 세 단계 · 재생·방향·속도** (나머지 19줄과 18차 16줄은 그대로).

### ⑤ 📅 관측 명소 34곳 URL·최종 확인일

- 관측 명소 34곳 URL HTTP 실측: 직접 200 **33/34**(강화 마니산·장흥 정남진 포함) · 404 0 · 합천 황매산 `http://www.hc.go.kr/hwangmaesan.web` 은 이 환경 DNS 해석 실패(000·이전 회차와 같음)이나 한국관광공사 무장애 관광정보(2026-12-18 수정)·K-TRIP TIPS 에 같은 공식 홈페이지로 등재 → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치.

### ⑥ 🗂 Supabase 게시판 — 검토 대기 0 / 0 / 0

- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3230.py` **37검사**(판·소스 14 · 글자 바닥 12 · 손끝 44·칩 2 · 문구 19차 3 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 37/37 · Vercel 37/37 · Pages 37/37**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3229` 29/29 · `test_v3228` 31/31 · `test_v3227` 35/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일. 3·4개 동시 실행은 스레드 한도로 무효라 2개씩 실행.)
- 기대값 이동: `test_v3200`~`test_v3229`(APP_PATCH 140 · 캐시 `2026-12-22.4` · v3.230 · README 14시 · 공지 202개 · `"v": "3.230"` · `"n": "44.82"`). 19차 문구·글자 바닥에 따른 이동: `test_v3211` B1 390 외톨이 줄 한도 60 → 61(19차 문구로 60→61, 61/520 = 11.7% ≤ 15%) · `test_v3205` B1 라이선스 출처 링크 높이 허용 22~23 → 22~24px(`.lic-tag` 11.2px).
- 수정 뒤 20화면 × 5기기 스윕(로컬): 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · 글자 겹침 스캔 변화 없음(인라인 `<b>` 줄 상자 계측 한계) · 잘림 스캔 변화 없음 · 전체 문서 11.2px 미만 HTML 글자 0(SVG 라벨·`.ver-now` 제외) · 하위 탭·details·모달 깊은 스캔 0.
- `sw.js` `2026-12-22.4` · 앱 `v3.230`(APP_PATCH 140) · 공지 202개 · 코드 커밋 **`0dd51ae`** · Vercel·GitHub Pages **HTTP 200 + v3.230 + `2026-12-22.4`** · 핵심 17파일 해시 세 곳 동일 — app.js `02a2d3f5d25c` · styles.css `76b50b7e7ecf` · layout-mobile.css `88197b447db7` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `d9185268e2e8` · index.html `8b6cbf105ad1` · mobile.html `5d1c4f03a039` · desktop.html `df653bb9424d` · data-notices.js `9d1b1822b9dc` · night-card.js `0bd3357842b1` · learn.js `5f48683fd141` · learn-plus.js `c9daed16342a` · gallery.js `f4f492756232` · data.js `f8768727f23b` · data-extra.js `ac245413eefe` · 패럴랙스지도.html `a9298f0a92ee` (`screenshots/v3230/hashes.json`).
- 실서버: `test_v3230` **37/37**(Vercel)·**37/37**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 15:00 무렵 Vercel·Pages 모두 Open-Meteo 429(일일 한도)라 「오늘 밤」=달력은 지수 23점=23점 · 달 96%=96% · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」) · 구름 예보 연결 실패(맑은 하늘 가정) 로 일치.
- 스크린샷 `/workspace/screenshots/v3230/`: `vercel_more_1280x800.png` · `vercel_modal_390.png` · `vercel_license_1280x800.png` · `vercel_more_390.png` + `pages_more_1280x800.png` · `pages_modal_390.png` · `pages_license_1280x800.png` · `pages_more_390.png` + before/after 실측 json(`probe_before.json`·`probe_after_local.json`·`small112_before.json`·`small112_after.json`·`modals3_before.json`·`modals_after_local.json`·`targets_after.json`·`overlap_before.json`·`contrast_before.json`·`contrast_after_local.json`·`deep_before.json`·`deepstates_after_local.json`·`hashes.json`).

## 2026-12-22 11시 대규모 업데이트 (44.81) — 관측 로그 시상·투명도 1~5 눈금 누름 면 겹침(768·1024·1280 16px) 해소, 키보드 초점 표시, 안내 문구 18차 다듬기 — 첫·끝 눈금 칸 안으로 · 눈금 겹침 16px → 0 · 문구 16줄 1,121 → 982자(12.4%↓) — 캐시 `2026-12-22.3` · 검사 29개 — 「v3.229」

11시 대규모 회차(실행 11:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.228 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0을 확인하고, 관측 로그 1~5 눈금의 누름 면 겹침과 키보드 초점 표시, **안내 문구 18차**를 고쳤습니다.

### ① 🎚 관측 로그 「시상·투명도」 1~5 눈금 누름 면 — 첫·끝(1·5) 눈금 칸 밖 12px 돌출 · 옆 칸 겹침 16px → 0

- 실측(수정 전 v3.228 실서버): `.lf-tick` 44×44 누름 면을 손잡이 자리(`10px + (100% - 20px) × t`) 가운데로 두느라 첫·끝 눈금이 눈금 칸 밖으로 **좌우 12px** 씩 나갔습니다. 두 칸 배치(**768·1024·1280**)에서 시상 「5」 누름 면이 투명도 「1」 누름 면과 **16×44px** 겹쳐 「5」 오른쪽을 누르면 옆 칸 「1」이 눌렸고(스캔 overlap plan 768·1024·1280 각 1건), 눈금 칸 `scrollWidth` 가 **+12px**(clip 스캔 plan 390·768·1280 각 6건)이었습니다. 1160px~ 데스크톱은 오른쪽 레일 때문에 눈금 칸이 **169px** 로 좁아져 44px 눈금 5개(220px)가 애초에 들어가지 않았습니다.
- → `styles.css`: `.lf-tick:first-child` **left 0 · transform none · padding-right 24px** · `.lf-tick:last-child` **left 100% · translateX(-100%) · padding-left 24px** (숫자 중심은 손잡이 끝 ±10px 그대로, 누름 면만 칸 안) · `::before` 눈금선 10px / `calc(100% - 10px)` · 터치 `:active` 변환도 첫·끝 따로 · `.log-row.log-row-scales` **column-gap 20px** · **1150px~** 시상·투명도를 한 줄씩(`grid-template-columns: 1fr`).
- 실측(수정 뒤 로컬): **390·768·1024·1180·1280·1366** 모두 칸 밖 돌출 **0** · 눈금 겹침 **0** · **44×44 10/10** · 양끝 숫자 중심 = 손잡이 끝 **0.0px** 오차 · 양끝 2px 안쪽을 누르면 그 눈금이 맞음(10/10) · `.log-form` `scrollWidth == clientWidth` · 1160px 눈금 칸 169 → **358px**.

### ② ⌨ 키보드 초점 링 — 라이브 방위·고도·시야 슬라이더 `outline: none` → solid 2px

- 실측(수정 전 v3.228 실서버, 1280 데스크톱 Tab 순회): `#liveAz`·`#liveAlt`·`#liveFov` 는 `:focus-visible` 인데도 `outline-style: none` 이라 키보드로 옮겨도 표시가 없었습니다(같은 화면 `#liveGrid` 는 solid 2px).
- → `styles.css`: `.live-field input[type="range"]:focus-visible`, `.live-grid-range input[type="range"]:focus-visible`, `.ltc-slider input[type="range"]:focus-visible` **outline 2px solid var(--accent) · offset 3px · radius 99px**.
- 실측(수정 뒤 로컬): 방위·고도·시야 모두 **solid 2px rgb(255, 212, 121)** · 격자 진하기 그대로 solid 2px.

### ③ ✍ 안내 문구 18차 다듬기 — 16줄 1,121 → 982자(12.4%↓)

- 조작 사전 `.op-item` 설명 16줄: 추적 중 가로 회전 51→45 · 시야 1′~180° 55→39 · 천체 찾기 61→59 · 라이브 하늘에서 찾기 83→79 · 즐겨찾기에서 찾기 50→45 · 센서 세부 설정 86→71 · 쉬운 것부터 찾기 87→70 · 방위·고도 지정 50→38 · 그날 밤 22시로 91→83 · 우주 쿠키 92→78 · 비밀번호 보기·찾기 115→98 · 글자 크기 59→53 · 나침반 즉시 보정 48→43 · 달 넘기기 60→55 · 야간 레드라이트 70→68 · 로그인·마이페이지 63→58.
- 그대로 둔 것: **180° · 최대 4개 · 30° · 90° · 1° · 22시 · 8자 · R 키 · A−·A+ · α β γ · 찾았어요! · 「중앙까지 몇 도」 · 🍪 떠다니는 우주 쿠키 · 「비밀번호를 잊으셨나요?」 · 관측 지수(칸 색·점수) · 달 밝기 % · 가장자리 화살표 · 라이브 하늘로 넘어가 · 방위(수평)**.

### ④ 📅 관측 명소 34곳 URL·최종 확인일

- 관측 명소 34곳 URL HTTP 실측: 직접 응답 **200 32/34** · **강화 마니산** `https://www.ganghwa.go.kr/manisan/` 은 이 환경에서 000(망 차단)이나 문서 확인 **정상 「강화군 마니산」** · **합천 황매산** `http://www.hc.go.kr/hwangmaesan.web` 은 합천군 도메인 전체가 오늘 이 환경에서 000, 외부 확인 **HTTP 502**(서버 일시 오류) · 한국관광공사 무장애 관광정보(2026-12-18 수정)에도 같은 공식 홈페이지로 등재 → 교체 없음. 404 0.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치.

### ⑤ 🗂 Supabase 게시판 — 검토 대기 0 / 0 / 0

- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3229.py` **29검사**(판·소스 13 · 눈금 누름 면 6 · 키보드 초점 1 · 문구 18차 3 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 29/29**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3228` 31/31 · `test_v3227` 35/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일. 3·4개 동시 실행은 스레드 한도(`can't start new thread`)로 무효라 2개씩 실행. `test_v3200` A6·B3 가 고정한 「라이브 하늘 시선이 그 천체로 돌아갑니다」·「🎯 라이브 하늘에서 찾기를 누르면」 두 구절은 18차 문구에 남겨 두었습니다.)
- 기대값 이동: `test_v3200`~`test_v3228`(APP_PATCH 139 · 캐시 `2026-12-22.3` · v3.229 · README 11시 · 공지 201개 · `"v": "3.229"` · `"n": "44.81"`).
- 수정 뒤 20화면 × 5기기 스윕(로컬): 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 글자 겹침 스캔 27건/12화면 → **16건/9화면**(plan 768·1024·1280 3건 사라짐 · 남은 것은 인라인 `<b>` 줄 상자 계측 한계) · 잘림 스캔 항목 12/12/11 → **6/6/5**(plan 18건 사라짐 · 남은 것은 숨은 라이브 `section-head` 1px · 44px 글자 눌림 면 · 장식 표식).
- `sw.js` `2026-12-22.3` · 앱 `v3.229`(APP_PATCH 139) · 공지 201개 · 코드 커밋 **`cc8fe13`**(f0f1136 → e1edeff → cc8fe13) · Vercel·GitHub Pages **HTTP 200 + v3.229 + `2026-12-22.3`** · 핵심 17파일 해시 세 곳 동일 — app.js `353b5ea7d05b` · styles.css `66d15ca4efc0` · layout-mobile.css `88197b447db7` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `33f5f99764aa` · index.html `b9276cd5b0d7` · mobile.html `168c15e75668` · desktop.html `cbc114ecac0b` · data-notices.js `46e377af407e` · night-card.js `0bd3357842b1` · learn.js `5f48683fd141` · learn-plus.js `c9daed16342a` · gallery.js `f4f492756232` · data.js `f8768727f23b` · data-extra.js `ac245413eefe` · 패럴랙스지도.html `29ace3e89d9b`.
- 실서버: `test_v3229` 29/29(Vercel)·29/29(Pages) · `audit_v3152` 문제 묶음 0개(Vercel·Pages) · `audit_flows_1213` 30/30(Vercel·Pages).
- 스크린샷 `/workspace/screenshots/v3229/`: `vercel_plan_768x1024.png` · `vercel_plan_1280x800.png` · `vercel_live_1280x800.png` · `vercel_more_390.png` + `pages_*` 4장 + before/after 실측 json(`measure_before.json`·`measure_after.json`·`probe_before.json`·`probe_after_local.json`·`overlap_before.json`·`overlap_after_local.json`·`deep_before.json`·`deep_after2.json`·`hashes.json`).

## 2026-12-22 08시 대규모 업데이트 (44.80) — 라이브 하늘 확대·도구 열 겹침(1024×768 22px · 768×1024 8px · 1280×600 3버튼) 두 칸 접기로 해소, 안내 문구 17차 다듬기 — 무대 430px 미만 .is-short 92×162px · 버튼 44×44 6개 그대로 · 문구 11줄 444 → 364자(18.0%↓) — 캐시 `2026-12-22.2` · 검사 31개 — 「v3.228」

08시 대규모 회차(실행 08:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.227 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0을 확인하고, 1024·1280 가로 태블릿과 낮은 노트북 창에서 찾은 **라이브 하늘 확대·도구 열 겹침**과 **안내 문구 17차**를 고쳤습니다.

### ① 🎚 라이브 하늘 확대·도구 열, 낮은 무대에서 두 칸으로 접기 — 1024×768 22px · 768×1024 8px · 1280×600 3버튼 겹침 → 0

- 실측(수정 전 v3.227 실서버): 라이브 하늘 오른쪽 확대·도구 열은 한 줄 44×306px(버튼 6개 + 시야 값)로 아래에 붙어 있어, 무대가 낮으면 위쪽까지 올라와 「딥스카이」 칩과 겹쳤습니다. **1024×768**(무대 377px)에서 열이 (916,392)~(960,698), 「딥스카이 OFF」 칩이 (849,384)~(958,414) 로 **42×22px** 겹쳐 🛰 버튼 위에 칩이 얹혔고, **768×1024**(390px)는 **42×8px**, **1280×600**(295px)은 열 꼭대기(263px)가 무대 위(287px)로 **24px 잘려** 버튼 2개와 **42×26px** 겹쳤습니다.
- → `app.js` `liveResize()`: 무대 높이 **430px 미만**이면 `.live-stage.is-short`(무대 크기를 재는 기존 ResizeObserver 가 함께 갱신) · `styles.css`: `.live-stage.is-short .live-zoom` **flex-row wrap · 폭 92px** · `.live-fov-val` `order: 10` 맨 아래 전체 폭 · `.live-center-card` `max-width: calc(100% - 216px)` · `drawLabel` 이름표 가드가 실제 확대 열 폭(`live.__zoomW`)을 재게(한 줄 62 → 두 칸 110).
- 실측(수정 뒤 로컬): **1024×768 92×162px** — 🛰🔍 / 🔭⭐ / ＋－ / 70° · 두 열 모두 **회색 0겹침**(딥칩·별자리 그림 칩·가운데 카드·빠른 실행) · 위 잘림 0 · 버튼 **44×44 6/6** · **768×1024 · 1280×720 · 1280×600** 같은 결과 · **1280×800**·**390×844**·**360×800** 은 한 줄 44×306 그대로 · 레드라이트 1024×768 도 동일 · 1024×768 가운데 카드 470 → **454px** 로 줄어 확대 열과 6px 여유.

### ② ✍ 안내 문구 17차 다듬기 — 11줄 444 → 364자(18.0%↓)

- JavaScript 안내 102→78 · 낮 안내 59→56 · 시간별 구름양 출처 38→28 · 시간대별 머리 21→16 · 장비 단계 머리 16→10 · 적위 계산 머리 15→8 · 스마트폰 촬영 머리 17→14 · 실패 원인 14가지 머리 24→18 · 조작 사전 제스처 24→15 · 관측 명소 지도 안내 59→53 · 즐겨찾기 빈 안내 69→68.
- 그대로 둔 것: **22:00 · Open-Meteo · 오늘 18시 → 내일 06시 · 14가지 · 30분 · JavaScript · 1시간 55분 · 1시간 30분 · 13만 5천 종 · 34곳 · 360° · 44px · Bortle · KST · 1000px · JPEG · 80단원 · 100문항**.

### ③ 📅 관측 명소 34곳 URL·최종 확인일

- 관측 명소 34곳 URL HTTP 실측: **정상 200 34/34**(강화 마니산·제주별빛누리공원 포함) · 404 0 · 응답 없음 0 → 교체 없음.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치.

### ④ 🗂 Supabase 게시판 — 검토 대기 0 / 0 / 0

- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3228.py` **31검사**(판·소스 13 · 확대 열 두 칸 8 · 문구 17차 4 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 31/31**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3227` 35/35 · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 12-20) · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일.)
- 기대값 이동: `test_v3200`~`test_v3227`(APP_PATCH 138 · 캐시 `2026-12-22.2` · v3.228 · README 08시 · 공지 200개 · `"v": "3.228"` · `"n": "44.80"` · 4요점 「자세히 (4)」). `test_v3215`·`test_v3216`·`test_v3217` 의 「지금 볼 수 있는 것」 `.lb-chip` 검사는 낮(09시 이후)에 돌리면 칩 대신 `.lb-empty` 낮 안내가 뜨므로 그 경우를 허용.
- 수정 뒤 20화면 × 5기기 스윕(로컬): 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 글자 겹침 스캔 1024 라이브 2 → 0(남은 항목은 인라인 `<b>` 줄 상자 계측 한계) · 잘림 스캔 변화 없음(숨은 라이브 `section-head` 1px · 44px 눈금 연장).
- `sw.js` `2026-12-22.2` · 앱 `v3.228`(APP_PATCH 138) · 공지 200개 · 코드 커밋 **`d556103`** · Vercel·GitHub Pages **HTTP 200 + v3.228 + `2026-12-22.2`** · 핵심 17파일 해시 세 곳 동일 — app.js `efaf76a8aa88` · styles.css `866e553f2196` · layout-mobile.css `31333af029b0` · layout-desktop.css `e91fe25de8a0` · views.js `fd04e96e8e7f` · sw.js `50f1e192c04f` · index.html `510474741202` · mobile.html `58cb9d33b723` · desktop.html `6cabbd5bd2ef` · data-notices.js `d0069a6ba9bd` · night-card.js `a72c3f182221` · learn.js `6ab2bda4cee1` · learn-plus.js `7ee45f723872` · gallery.js `b6c723c3153d` · data.js `734f4e9d9b2d` · data-extra.js `0a9818c1529e` · 패럴랙스지도.html `1a6f302fffc3` (`screenshots/v3228/hashes.json`).
- 실서버: `test_v3228` **31/31**(Vercel)·**31/31**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages) · 10:20 무렵 예보 수신 — 「오늘 밤」=달력: 지수 13점=13점 · 달 96%=96% · 구름 54% = 구름 많음 · 달이 밤새 떠 있음(「달 없는 시간 거의 없음」).
- 스크린샷 `/workspace/screenshots/v3228/`: `vercel_live_1024x768.png`·`vercel_live_768x1024.png`·`vercel_live_1280x800.png`·`vercel_more_390.png` + `pages_live_1024x768.png`·`pages_live_768x1024.png`·`pages_live_1280x800.png`·`pages_more_390.png` + before/after 실측 json(`probe_before.json`·`probe_after_local.json`·`overlap_before.json`·`overlap_after_local.json`·`contrast_before.json`·`contrast_after_local.json`·`deep_before.json`·`hashes.json`).


## 2026-12-22 04시 대규모 업데이트 (44.79) — 「오늘 밤」 추천 천체 카드 잘림(360 49px · 390 19px · 768 41px · 1024 65px) 해소, 라이브 센서 버튼 「부드럽게」 3px 넘침 0, 안내 문구 16차 다듬기 — 오늘 밤 카드 367 → 304/334/337/325px · .target-list repeat(2, minmax(0,1fr)) · .sens-btn flex-basis auto · 좌우 8 → 6px · 문구 8줄 577 → 504자(12.7%↓) — 캐시 `2026-12-22.1` · 검사 35개 — 「v3.227」

04시 대규모 회차(실행 04:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.226 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0을 확인하고, `overflow: clip` 패널 **안쪽** 내용이 잘리는지까지 연 잘림 스캔에서 찾은 **「오늘 밤」 추천 천체 카드 잘림**과 **라이브 센서 버튼 「부드럽게」 3px 넘침**을 고쳤습니다.

### ① 🪐 「오늘 밤」 추천 천체 카드 잘림 — 360 49px · 390 19px · 768 41px · 1024 65px → 0

- 실측(수정 전 v3.226 실서버): `.target-item`(겉 `1fr auto`, 최소 너비 `auto`)이 내용 최소 너비 **180.3px + 155px** 에 밀려 360 **367px**(용기 304, **+49px**) · 390 **367px**(용기 334, **+33px**; 패널 클립 기준 +19px) · 768 **379+358px**(용기 682, **+64px**) · 1024 **379+358px**(용기 658, **+88px**) 로 넓어졌고, `.panel { overflow: clip }` 이 오른쪽(방위·등급·🎯 버튼 일부)을 잘랐습니다. 1280만 914=914 로 맞았습니다.
- → `styles.css`: `.target-list` **minmax(0, 1fr) · min-width: 0** · `.target-item` **minmax(0, 1fr) auto · min-width: 0** · `.target-item .state-tag { margin-left: 0 }` · `layout-desktop.css` `.target-list` **repeat(2, minmax(0, 1fr))** · `app.js`: 타입 배지와 상태 배지 사이에 공백을 넣어 좁은 칸에서 배지가 줄바꿈되게.
- 실측(수정 뒤 로컬): **360 304=304(117+155) · 390 334=334(147+155) · 768 682=682(336.5×2) · 1024 658=658(324.5×2) · 1280 914=914(452.5×2)** · 카드마다 오른쪽 ≤ 용기 오른쪽 · 잘림 0 · 넘침 0 · 🎯 「라이브 하늘에서 찾기」 **155×44** 그대로(오른쪽 끝까지 눌림).

### ② 🎚 라이브 센서 버튼 「부드럽게」 3px 넘침 → 0

- 실측(수정 전 v3.226 실서버): 라이브 하늘 ⚙ 조작의 `.sens-btn` 3개 중 「부드럽게」가 **49px 상자에 52px**(+3px) 로 글자가 좌우 여백을 밀었습니다(768·1280).
- → `styles.css`: `.sens-btn` **flex: 1 1 0 → 1 1 auto** · 좌우 여백 **8 → 6px**(높이 44px 그대로, 세 버튼이 각자 글자 너비만큼).
- 실측(수정 뒤 로컬): 「민감」44 · 「보통」44 · 「부드럽게」56px(자연 너비) · 390·768·1280 모두 **글자 넘침 0 · 높이 44px**.

### ③ ✍ 안내 문구 16차 다듬기 — 8줄 577 → 504자(12.7%↓)

- 도감 소개 90→82 · 달력 소개 68→63 · 천문 실험실 소개 77→65 · 마이페이지 소개 64→61 · 마이페이지 빈 목록 안내 68→60 · 구름·관측 지수 칸 안내 60→52 · 「오늘 밤」 카드 읽기 안내 64→49 · 박명 안내 86→72.
- 그대로 둔 것: **13만 5천 종 · 대표 127 · 2,589 · HYG 별 11만 6천 · 별자리 88 · KASI · IMO · NASA · KST · 1시간 55분 · 1시간 30분 · 여름 2시간 · 고도 20° · 360° · 30일 · 34곳 · Bortle · 1280px·JPEG**.

### ④ 📅 관측 명소 34곳 URL·최종 확인일·게시판

- 관측 명소 34곳 URL 실측: HTTP 정상 **32/34** · 404 0 · 강화 마니산(`ganghwa.go.kr/manisan/`)은 HTTP 검사에서 errorDeny 안내 → **Chromium 으로 열면 200 「강화군 마니산」 정상**, 제주별빛누리공원(`jejusi.go.kr/star/main.do`)은 200 이지만 이 환경 IP 방화벽 차단(전 회차와 같음) → 교체 없이 유지.
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 확인 · 「오늘 밤」 카드 = 달력 오늘 칸 22시 지수 일치(지수 12점=12점 · 달 96%=96% · 구름 60% = 구름 많음).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3227.py` **35검사**(판·소스 14 · 오늘 밤 추천 천체 카드 7 · 센서 버튼 3 · 문구 16차 5 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 35/35**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3226` 40/40 · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 12-20) · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건 — 이전 회차와 동일.)
- 기대값 이동: `test_v3200`~`test_v3226`(APP_PATCH 137 · 캐시 `2026-12-22.1` · v3.227 · README 04시 · 공지 199개 · 확인일 2026.12.22 · `CHECKED`) · 문구 16차가 바꾼 문장·합계(`test_v3212` 1067→1030 · `test_v3215` 1032→1024 · `test_v3216` 686→646 · `test_v3218` 1084→1076 · `test_v3219` 652→638) · `test_v3216`·`test_v3217` `.sens-btn` CSS(`flex: 1 1 auto; … padding: 3px 6px`) · `test_v3208`·`test_v3223`·`test_v3224` lab·calendar 문구 · `test_v3224` 05시처럼 밤 시각 칸 밖이면 「지금」 배지 없음 허용.
- 수정 뒤 20화면 × 5기기 스윕(로컬): 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · **잘림 스캔: 「오늘 밤」 추천 천체 카드 잘림 16 → 0 · 전체 18 → 2**(남은 2는 숨은 라이브 `section-head` 1px 계측 한계; 장식 `hero-glow`·`.night-marker`·44px 눈금의 12px 연장은 잘림 아님).
- `sw.js` `2026-12-22.1` · 앱 `v3.227`(APP_PATCH 137) · 공지 199개 · 코드 커밋 **`3760e95`** · Vercel·GitHub Pages **HTTP 200 + `v3.227` + `2026-12-22.1`** · 핵심 17파일 해시 세 곳 동일 — app.js `a9dbd7cc88a6` · styles.css `71a207a260eb` · layout-mobile.css `88197b447db7` · layout-desktop.css `df51a81b55fe` · views.js `03aefedfe317` · sw.js `ba109fdf1696` · index.html `cf49f56b968f` · mobile.html `3c0b1df8325d` · desktop.html `4be63906a3a2` · data-notices.js `8d0f809c20b0` · night-card.js `0bd3357842b1` · learn.js `5f48683fd141` · learn-plus.js `c9daed16342a` · gallery.js `f4f492756232` · data.js `f8768727f23b` · data-extra.js `ac245413eefe` · 패럴랙스지도.html `04b5963f2c2b` (`screenshots/v3227/hashes.json`).
- 실서버: `test_v3227` **35/35**(Vercel)·**35/35**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages). 06:50 무렵 Vercel·Pages 모두 Open-Meteo 429(일일 한도)라 시각별 관측 지수 칸·`cc-hint` 가 없어 — 「오늘 밤」=달력은 지수 23점=23점 · 달 96%=96% · 달이 밤새 떠 있음 · 구름 예보 연결 실패(맑은 하늘 가정) 로 일치(로컬 예보 수신 시 12점=12점 · 구름 60% = 구름 많음) · `test_v3227` D1 도 예보 429면 `cc-hint` 생략 허용.
- 스크린샷 `/workspace/screenshots/v3227/`: `vercel_targets_390.png`·`vercel_targets_360.png`·`vercel_targets_768.png`·`vercel_targets_1024.png`·`vercel_targets_1280.png`·`vercel_live_sens_1280.png`·`vercel_more_390.png` + `pages_*` 7장 + before/after 실측 json(`probe_before/after.json`·`measure_before/after.json`·`clipped_before/after.json`·`contrast_before.json`·`deep_before.json`·`hashes.json`).


## 2026-12-22 02시 대규모 업데이트 (44.78) — 별자리 도감 격자 모바일 가로 넘침(390 21~38px · 360 51~68px) 해소, 별자리 카드 🎯·라이브 하늘 칩 44px 손끝, D-Day 카드 보조 글자 대비 AA, 안내 문구 15차 다듬기 — 별자리 격자 390 355/372 → 334px(164+164) · 360 355/372 → 304px(149+149) · .con-aim 26×26 → 44×44px · 딥스카이·별자리 그림·지금은 낮 칩 높이 30 → 44px · D-Day 보조 글자 대비 3.8 → 5.5:1(레드 4.0 → 5.3:1) · 문구 11줄 768 → 661자(13.9%↓) — 캐시 `2026-12-22.0` · 검사 40개 — 「v3.226」

02시 대규모 회차(실행 02:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.225 실서버의 가로 넘침 0 · 콘솔 오류 0 · 11px 미만 글자 0을 확인하고, 하위 탭과 접힌 `<details>` 를 모두 연 깊은 스캔에서 찾은 **별자리 도감 2열 격자 넘침** · **🎯 26px** · **라이브 하늘 칩 30px** · **D-Day 카드 대비 미달**을 고쳤습니다.

### ① 📚 별자리 도감 2열 격자 가로 넘침 — 390 21~38px · 360 51~68px → 0

- 실측(수정 전 v3.225 실서버, 별자리 탭): 모바일 2열 격자 `grid-template-columns: 1fr 1fr` 이 내용 최소 너비에 밀려 **390 에서 두 칸이 169.25px + 180.09px = 355px**(용기 334px, **+21px**) · **360 에서 355px**(용기 304px, **+51px**) 로 넓어졌고, 동양 312성좌에서는 372px(**390 +38px · 360 +68px**)까지 넘쳐 오른쪽 칸 카드가 화면 밖으로 잘렸습니다(문서 `overflow-x: clip` 이 가려 가로 넘침 검사에는 잡히지 않음).
- → `styles.css`: 560px 미디어와 `layout-mobile.css` 의 `.con-grid` 를 `repeat(2, minmax(0, 1fr))` 로 · `.con-card { min-width: 0 }` · `.con-head { flex-wrap: wrap; row-gap: 2px }`(긴 이름이면 🎯 가 다음 줄로).
- 실측(수정 뒤 로컬): **390 두 칸 164px + 164px = 334px** · **360 149px + 149px = 304px** · 서양 88·동양 312 모두 격자 `scrollWidth == clientWidth`(355/372 → 334/304) · 768 3열(221px)·1280 4열(222px) 그대로 · 넘침 0.

### ② 🎯 별자리 카드 🎯 · 라이브 하늘 칩 44px 손끝

- 실측(수정 전 v3.225 실서버): 별자리 카드마다 붙은 🎯 `.con-aim` 이 **26×26px**(서양 88장 · 동양 312장) · 라이브 하늘 위 「딥스카이 ON」 `103×30px` · 「✨ 별자리 그림 OFF」 `119×30px` · 「☀️ 지금은 낮」 `.live-daychip` 30px(밤에는 숨음).
- → `styles.css`: `.con-aim::after` **44×44px** 가운데 정사각형 + `position: relative; z-index: 1` · `.live-deep-chip::after, .live-chip.live-daychip::after` 높이 **44px**(보이는 칩 30px 그대로) + `.live-chip.live-daychip { position: relative }`.
- 실측(수정 뒤 로컬): 서양·동양 `.con-aim` 390·1280 모두 **표본 14/14** ±19px 누름 잡힘 · 라이브 하늘 칩 390·1280 **2/2** · 「지금은 낮」 1/1 · 넘침 0.

### ③ 🌗 D-Day 카드 보조 글자 대비 AA — 3.8:1 → 5.5:1 · 레드라이트 4.0~4.4 → 5.3:1

- 실측(수정 전 v3.225 실서버, 20화면 대비 검사): 「오늘 밤」·달력의 D-Day 카드 `.dd-meta`(날짜·달 %) 와 `.dd-rating em`(관측 지수 이유 「구름 확인 중」) 이 카드 면에서 **3.80:1**(레드라이트 **4.03:1**), `.dd-kind`(계절·유성우) 레드라이트 **4.43:1** 로 WCAG AA(4.5:1) 미달이었습니다.
- → `styles.css`: `.dd-meta`·`.dd-rating em` **#9aa6c0**(5.52:1) · `body.red .dd-meta`·`.dd-rating em`·`.dd-kind` **#dd825b**(5.27:1).
- 실측(수정 뒤 로컬): 정상 **5.52:1** · 레드라이트 **5.27:1** · 20화면 다른 AA 미달 0(`.grad`·버튼 그라디언트 제외).

### ④ ✍ 안내 문구 15차 다듬기 — 11줄 768 → 661자(13.9%↓)

- 히어로 소개 36→25 · 앞으로 30일 안내 50→34 · 라이브 하늘 소개 63→45 · 전천 지도 소개 68→57 · 명소 소개 60→50 · 내가 찍은 하늘 소개 76→63 · 사진 안내 78→77 · 천문 뉴스 소개 62→52 · 공지 소개 59→53 · 설명서 소개 64→59 · 발치 안내 96→90. (게시판 소개는 「👍 공감·댓글 · 개인정보(주소·전화번호) 금지」 조건을 지키려 그대로 두었습니다.)
- 그대로 둔 것: **360° · 30일 · 34곳 · Bortle · 13만 5천 종 · 1280px·JPEG · 4장 · 1000px · 2026년 11월 26일 · 비상업적 학습·포트폴리오 · 대한민국 천체관측 가이드**.

### ⑤ 📅 관측 명소 34곳 URL·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0 · 응답 없음 1(강화 마니산 `ganghwa.go.kr` — 호스트가 이 환경에서 25초 타임아웃 2회, 09~21시 회차와 같은 상태라 유지 · 23시 회차에는 200 응답).
- 「일정 최종 확인일」·「정보 최종 확인일」·「최종 확인」·`licenses.js` `CHECKED` **2026.12.22** 로 최신화 · 「오늘 밤」 카드 = 달력 22시 지수 일치.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3226.py` **40검사**(판·소스 14 · 별자리 격자 6 · 44px 손끝 8 · 대비 AA 2 · 문구 15차 4 · 오늘 밤=달력 1 · 지켜진 것 5) — **로컬 40/40 · Vercel 40/40 · Pages 40/40**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3225` 44/44 · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (기존 실패: `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 12-20) · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건.)
- 기대값 이동: `test_v3200`~`test_v3225`(APP_PATCH 136 · 캐시 `2026-12-22.0` · v3.226 · README 02시 · 공지 198개 · 확인일 2026.12.22 · `CHECKED` 2026-12-22) · 문구 15차가 바꾼 11줄의 문장·합계(`test_v3210` 1118→1117 · `test_v3211` 563→539 · `test_v3212` 1127→1067 · `test_v3214` 737→731 · `test_v3215` 1051→1032 · `test_v3216` 707→686 · `test_v3219` 663→652) · 찌르개 글자(`test_v3208`·`test_v3212`·`test_v3216` 「머리 위 하늘을」 · `test_v3215` 「방위·고도로」) · `test_v3212` D2 라이브 머리말 900×108·패널 top 270(소개 한 줄↓). `test_v3221`~`test_v3224` 는 달이 밤새 떠 있는 날(「달 없는 시간 거의 없음」)·「구름 많음」 표기·Open-Meteo 429(예보 없음)에도 기대값이 맞도록 손봤습니다.
- `sw.js` `2026-12-22.0` · 앱 `v3.226`(APP_PATCH 136) · 공지 198개 · 코드 커밋 **`5262dd6`** · Vercel·GitHub Pages **HTTP 200 + `v3.226` + `2026-12-22.0`** · 핵심 17파일 해시 세 곳 동일 — app.js `3c8499d3c07a` · styles.css `4e74767dbd85` · layout-mobile.css `31333af029b0` · layout-desktop.css `305f98187e2e` · views.js `fd04e96e8e7f` · sw.js `40499870f9ce` · index.html `c0a5e364d768` · mobile.html `02605374c7d0` · desktop.html `7c1510e57631` · data-notices.js `3a4adb4d2939` · night-card.js `a72c3f182221` · learn.js `6ab2bda4cee1` · learn-plus.js `7ee45f723872` · gallery.js `b6c723c3153d` · data.js `734f4e9d9b2d` · data-extra.js `0a9818c1529e` · 패럴랙스지도.html `6e9a0124e869`.
- 실서버: `test_v3226` **40/40**(Vercel)·**40/40**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages) · 수정 뒤 20화면 × 5기기 스윕 가로 넘침 0 · 콘솔 오류 0(뉴스 카드 외부 기사 썸네일은 hotlink 차단으로 로드 실패 — 앱 자산 아님). 03시 무렵 Open-Meteo 가 일일 한도(429)라 예보 없는 상태로 검사 — 「오늘 밤」=달력은 **지수 23점=23점 · 달 96%=96% · 달이 밤새 떠 있음 · 구름 예보 연결 실패(맑은 하늘 가정)** 로 일치.
- 스크린샷 `/workspace/screenshots/v3226/` — 실서버 `vercel_*` 6장(`vercel_catalog_const_390.png` · `vercel_catalog_east_390.png` · `vercel_today_390.png` · `vercel_live_390.png` · `vercel_catalog_const_1280.png` · `vercel_more_390.png`) + `pages_*` 6장 + `dbg_east_390.png`(수정 전 동양 격자 넘침) + `probe_before.json` · `probe_afterv.json` · `deep_before.json` · `contrast_all_before.json` · `hashes.json`.

## 2026-12-21 23시 대규모 업데이트 (44.77) — 타 화면 남은 작은 글자 390 64·768 111·1280 115 → 0개(11.2px), 점선 용어·문장 속 링크 44px 손끝, 안내 문구 14차 다듬기 — 390 64 → 0개 · 768 111 → 0개 · 1280 115 → 0개 · .term 44×44px · Open-Meteo·문장 속 링크 30 → 44px · 문구 11줄 339 → 254자(25.1%↓) — 캐시 `2026-12-21.9` · 검사 44개 — 「v3.225」

23시 대규모 회차(실행 23:03~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.224 실서버 **가로 넘침 0 · 콘솔 오류 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인한 뒤, 지난 회차에 남긴 점선 용어·Open-Meteo 링크와 다른 화면들에 남아 있던 11px 미만 글자를 정리했습니다.

### ① 🔎 타 화면 남은 작은 글자 — 390 64 → 0개 · 768 111 → 0개 · 1280 115 → 0개 · 레드라이트 64 → 0개

- 실측(수정 전 v3.224 실서버, 20화면 기본 화면): 390은 **64개** — live 10(방위·고도 칩·「⚙ 조작」·시각 칩·시야 값) · skymap 5(시각 다이얼 눈금·날짜) · sites 19(Bortle 등급 이름·칩 숫자·지역 이름) · plan 8(시광·투명도 눈금 끝·사진 안내) · mysky 6(「예시」·대상 배지) · notices 1(「최신」) · manual 9(조작 사전 개수·`kbd`) · mypage 6(빈 칸 안내). 768은 **111개** · 1280은 **115개**(허브 탭 부제 10.7px가 10여 화면에 추가). 레드라이트도 같은 64개였습니다.
- → `styles.css`: `.live-chip`·`.live-fov-val`·`.live-deep-chip`·`.live-art-chip`·`.live-grid-range`·`.lo-raw-tag`·`.lo-raw-line`·`.sens-btn`·`.lq-btn`(≤400px) · `.dial-sub`·`.tm-scale`·`.tm-dock .tm-scale`·`.tm-dial-val` · `.bortle-chip em`·`.bortle-chip .chip-num`·`.krl-head small`·`.krl-name em` · `.lf-scale-ends`·`.lf-photos-count`·`.lf-photos-hint`·`.lf-photo-add small`·`.lf-photo-note` · `.ms-badge`·`.ms-target`·`.nt-badge`·`.op-cat-n`·`.mn-tips kbd`·`.mp-act-cell small`·`.lb-note`·`.cat-tab-num`·`.hub-tab .ht-txt small`·`.con-abbr`·`.con-meta`·`.con-open-hint`·`.con-alias`·`.count-pill`·`.more-ver`·`.quiz-level-note`·`.ck-sky-row span`·`.more-item .pwa-badge` — 모두 **.70rem(11.2px)**. `layout-mobile.css`: `.live-chip`·`.lq-btn`(≤400px)·`.site-count`·`.tab-txt`(하단 탭 9.92 → 11.2px)·`.footer-note` · `layout-desktop.css`: `.brand-text small`·`.as-title`·`.as-txt small`(사이드 바 설명 10.56 → 11.2px).
- 실측(수정 뒤 로컬): 390 **64 → 0개** · 768 **111 → 0개** · 1280 **115 → 0개** · 390 레드라이트 **64 → 0개** · 하단 탭 5칸 11.2px·잘림 0·탭바 높이 61 그대로 · 가로 넘침 0 · 글자 겹침 0.

### ② 🎯 남은 작은 누름 표적 44px — 점선 용어(.term) 44×44px · Open-Meteo·문장 속 링크 30 → 44px

- 실측(수정 전 v3.224 실서버, 390): 「오늘 밤」 점선 용어 `.term` 3곳이 **52×19px**(월출/월몰·구름·지방항성시), 360·768·1280은 겉보기 등급·시지름·출·남중·몰까지 12~67×12~23px → 1280 「오늘 밤」만 9곳. 「오늘 밤」·달력의 `Open-Meteo` 출처 링크 **64×30px** · 초보자 가이드 문장 속 링크 「오늘 밤」·관측 로그 **58~71×30px** · 「레드라이트 모드」 인라인 버튼 **94×21px**(::after 30px) · 실험실 「원리」 링크 30×30px · 명소 「Bortle 광공해 등급」 126×17px · 실험실 결과 용어 137×19px.
- → `styles.css`: `.term[data-tip]::after` **44×44px** 가운데 정사각형(보이는 점선·글자·줄 높이는 그대로, 누름 면만 44×44px) · `.step p a, .source-list a, .explain p a` padding 8.5 → **15.5px 9px**(높이·폭 최소 44px) · `.inline-link::after, .link-btn::after` 높이 30 → **44px** · `a.src-link` padding 9.5 → **16.5px**(30 → 44px).
- 실측(수정 뒤 로컬): 390·768·1280 「오늘 밤」 `.term` 모두 중심 ±19px가 그 용어에 잡힘 — 390 6/6 · 1280 9/9 · 누르면 그 설명 열림/닫힘 · 명소 Bortle 1/1 · 실험실 결과 용어 2/2 · Open-Meteo 64×44px · 문장 속 링크 44×44px · 「레드라이트 모드」 44px · 「원리」 44×44px · 남은 44px 미만 작은 표적 390 **40 → 0**(실험실 접힌 상세 속 링크 제외) · 넘침 0.

### ③ ✍ 안내 문구 14차 다듬기 — 11줄 339 → 254자(25.1%↓)

- 앞으로 14일 달 밝기 26→20 · 장비 단계별 추천 33→28 · 달력 지수 안내 27→18 · 관측 계획 머리 32→23 · 용어사전 안내 36→20 · 실험실 궤적 안내 28→20 · 더보기 3단계 소개 30·31·32 → 21·28·25 · 즐겨찾기 안내 26→20 · 푸터 브랜드 38→31.
- 그대로 둔 것: **14일 · 11시 · 20° · 2픽셀 · 1000px · JPEG · 4장 · 대한민국 천체관측 가이드 · 30초 · 89개 · 0~100 · 60점 이상**.

### ④ 📅 관측 명소 34곳 URL·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 34/34**(강화 마니산도 이번에는 200 응답) · 404 0 · 응답 없음 0 · 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로 · 「오늘 밤」 카드 = 달력 22시 지수 일치.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3225.py` **44검사**(판·소스 13 · 전 화면 작은 글자 8 · 44px 손끝 14 · 문구 14차 4 · 오늘 밤=달력 1 · 지켜진 것 4) — **로컬 44/44 · Vercel 44/44 · Pages 44/44**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3224` 38/38 · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. (`test_v3207` C1·C2·D4·E4 · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건은 이전 회차부터 이어지는 기존 실패.)
- 기대값 이동: `test_v3200`~`test_v3224`(APP_PATCH 135 · 캐시 `2026-12-21.9` · v3.225 · README 23시 · 공지 197개) · `test_v3201` 문장 속 링크 누름 면 30 → 44px(패딩 15.5px 9px · `a.src-link` 16.5px · `.inline-link::after` 44px) · `test_v3222` `.cat-tab-num` .68 → .70rem.
- `sw.js` `2026-12-21.9` · 앱 `v3.225`(APP_PATCH 135) · 공지 197개 · 코드 커밋 **`764a32b`** · Vercel·GitHub Pages **HTTP 200 + `v3.225` + `2026-12-21.9`** · 핵심 17파일 해시 세 곳 동일 — app.js `5a5ce82b8423` · styles.css `771085c59446` · layout-mobile.css `17aae48dcaef` · layout-desktop.css `32577ff5060c` · views.js `03aefedfe317` · sw.js `7dafe37d5398` · index.html `e611f55ac109` · mobile.html `8085d26acde9` · desktop.html `0d6ebfc56ceb` · data-notices.js `64e3a7893f8b` · night-card.js `0bd3357842b1` · learn.js `5f48683fd141` · learn-plus.js `c9daed16342a` · gallery.js `f4f492756232` · data.js `f8768727f23b` · data-extra.js `ac245413eefe` · 패럴랙스지도.html `f08c8982cb47`.
- 실서버: `test_v3225` **44/44**(Vercel)·**44/44**(Pages) · `audit_v3152` **문제 묶음 0개**(Vercel·Pages) · `audit_flows_1213` **30/30**(Vercel·Pages) · 실서버 실측 — 20화면 11px 미만 글자 **390 64 → 0 · 768 111 → 0 · 1280 115 → 0** · 하단 탭 **11.2px**·탭바 61px · 「오늘 밤」 `.term` **390 6/6 · 1280 9/9** ±19px 누름 잡힘 · Open-Meteo **64×44px** · 문장 속 링크 3/3 · 「레드라이트 모드」 1/1 · 명소 Bortle 1/1 · 실험실 용어 2/2 · 「원리」 44×44px. 원격 E1 은 자정 이후(12/22)라 **지수 23=23 · 달 96%=96% · 달이 밤새 떠 있음 · 구름 예보 연결 실패(맑은 하늘 가정)** 로 카드·달력이 일치했습니다.
- 스크린샷 `/workspace/screenshots/v3225/` — 실서버 `vercel_*` 8장(`vercel_today_390.png` · `vercel_cloud_390.png` · `vercel_guide_390.png` · `vercel_sites_390.png` · `vercel_live_390.png` · `vercel_tabbar_390.png` · `vercel_sites_1280.png` · `vercel_more_390.png`) + `pages_*` 8장 + before(실서버 v3.224) 8장 + `afterlocal_*` 8장 + `probe_before.json` · `probe_before_t.json` · `probe_after_local.json` · `hashes.json`.

## 2026-12-21 21시 대규모 업데이트 (44.76) — 「오늘 밤」 남은 11px 미만 글자 33 → 0개(11.2px), 시각별 관측 지수 칸·「지금」 버튼 44px 손끝, 안내 문구 13차 다듬기 — 「오늘 밤」 11px 미만 33 → 0개 · 지수 칸 24×32 → 24×44px(글자 11.2px) · 문구 12줄 820 → 737자(10.1%↓) — 캐시 `2026-12-21.8` · 검사 38개 — 「v3.224」

21시 대규모 회차(실행 21:02~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.223 실서버 **가로 넘침 0 · 콘솔 오류 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인한 뒤, 지난 회차에서 남긴 「오늘 밤」 11px 미만 글자 33개와 `.cc-sc` 32px 높이를 마저 올렸습니다.

### ① 🔎 「오늘 밤」 남은 작은 글자 — 390 33 → 0개 · 360 36 → 0개 · 768·1024·1280 23 → 0개

- 실측(수정 전 v3.223 실서버, 390 「오늘 밤」): 11px 미만 글자가 **33개** 남아 있었습니다 — 시각별 관측 지수 `.cc-sc` 12개(10.56px) · 행성 표 머리 `.data-table th` 7개(10.56px) · 용어 `.term` 3개(10.56px) · 「달빛 주의」 `.flag.flag-warn` 3개(10.24px) · 「지금」 버튼 `.field-time .mini-btn`(10.88px) · `.region-hint`(10.56px) · `.top3-order`·`.top3-note`(10.88px) · 밤 띠 `.night-seg span` 「완전한 어둠」(10.56px) · `.cc-score-note`(10.56px) · `.hour-now` 「지금」 배지(10.24px). 360은 36개(좁은 화면 `.score-basis` 10.56px), 768·1024·1280은 23개였고 레드라이트에서도 같은 33개였습니다.
- → `styles.css`: `.cc-sc` **.66 → .70rem(11.2px)** · `.cc-score-note` .66 → .70rem · `.flag` .64 → .70rem · `.hour-now` .64 → .70rem · `.top3-order`·`.top3-note` .68 → .70rem · `.score-basis` .68 → .70rem. `layout-mobile.css`: `.region-hint` · `.data-table th` · `.night-seg`·`.night-seg span`·`.night-marker::after` · `@media (max-width: 380px)` `.score-basis` .66 → .70rem · `.field-time .mini-btn` .68 → .70rem.
- 실측(수정 뒤 로컬): 390 **33 → 0개** · 360 **36 → 0개** · 768·1024·1280 **23 → 0개** · 390 레드라이트 **0개** · 모든 글자 11.2px 이상 · 가로 넘침 0 · 글자 겹침 0.

### ② 🎯 시각별 관측 지수 13칸·「지금」 버튼 44px 손끝 — .cc-sc 24×32 → 24×44px · 「지금」 44×32 → 44×44px

- 실측(수정 전 v3.223 실서버, 390): 「오늘 밤」 시각별 관측 지수 13칸 버튼 `.cc-sc` 11개가 **24×32px**(768 51×32 · 1024 51×32 · 1280 37×32). 시각 입력칸 안 「지금」 버튼 `.field-time .mini-btn` 이 **44×32px**(768·1280 44×30px).
- → `styles.css` `.cc-sc` **height 32 → 44px**(기본·820·560 미디어 3곳) · `layout-mobile.css` `.field-time .mini-btn` **height 32 → 44px · bottom 0**(44px 입력칸과 같은 높이) · `layout-desktop.css` 데스크톱 「지금」 버튼은 보이는 모양(30px) 그대로 `::after { top:-7px; bottom:-7px }` 로 누름 면만 44px.
- 실측(수정 뒤 로컬): 390 **24×44px**(11개) · 360 24×44px · 768 **51×44px** · 1024 **49×44px** · 1280 **37×44px** · 「지금」 390 **44×44px**(11.2px) · 1280 44×30px 보이는 모양 그대로·위아래 ±19px 잡힘 · 「시각」 라벨과 겹침 0 · 넘침 0.

### ③ ✍ 안내 문구 13차 다듬기 — 12줄 820 → 737자(10.1%↓)

- 달력 머리 76→68 · 기록관 머리 68→52 · 공지 머리 63→59 · 더보기 발치 49→43 · 라이선스 발치 59→54 · 구름 차트 안내(손가락) 66→60 · 구름 차트 안내(마우스) 69→58 · 명소 관측 지수 툴팁 77→67 · 달 설명 71→66 · 자이로 안내 76→73 · 카드 저장 안내(아이폰) 85→80 · 카드 저장 안내(그 밖) 61→57.
- 그대로 둔 것: **한국천문연구원(KASI)·KST · 2026년 11월 26일 · 2026.12.21 · 0~100 · 60점 이상 · 180° · 아이폰 「사진에 추가」 · 구름양(%) · 파란 기둥**.

### ④ 📅 관측 명소 34곳·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0 · 응답 없음 1(강화 마니산 — 이 환경에서 20초 타임아웃, 09·12·14·16·19시 회차와 같은 상태라 URL 유지). 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로 · 「오늘 밤」 카드 = 달력 22시 지수 일치.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3224.py` **38검사**(판·소스 13 · 「오늘 밤」 글자·지수 칸 14 · 안내 문구 13차 6 · 오늘 밤=달력 1 · 지켜진 것 4) — **로컬 38/38 · Vercel 38/38 · GitHub Pages 38/38**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3223` 37/37 · `test_v3222` 34/34 · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 47/47 · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. 기존 실패(이전 회차부터): `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 12-20) · `test_v3202` A8 · `test_v3201` D×3 · `test_v3200` 13건(32px 시절 버튼 크기·옛 도감 문구·v3.202 공지 기대값).
- 기대값 이동: `test_v3200`~`test_v3223`(APP_PATCH `134` · 캐시 `2026-12-21.8` · 표기 v3.224 · README 21시 · 공지 196개) · 문구 13차가 바꾼 문장(`test_v3209` 달력 머리·공지 문장 · `test_v3211` 583→563자·기록관/공지 머리 · `test_v3207` 모바일 구름 안내) · 스타일 기대값(`test_v3200`·`test_v3195` `.cc-sc` 44px/.70rem · `test_v3203` `.hour-now` .70rem · `test_v3199` 밤 띠 라벨 .70rem).
- 배포: `deploy/astronomy--pickle/` 코드 커밋 **`3aa38bd`** · Vercel·GitHub Pages **HTTP 200 + `v3.224` + `2026-12-21.8`** · 핵심 17파일 해시 세 곳 동일(`549cd9c89d` app.js · `1f082e1e49` styles.css · `23fa453231` layout-mobile.css · `26f1fb0e73` layout-desktop.css · `03aefedfe3` views.js · `90b211a437` sw.js · `fe06b27233` index.html · `aae9d4d311` mobile.html · `70c5545726` desktop.html · `3683847648` data-notices.js · `0bd3357842` night-card.js · `5f48683fd1` learn.js · `c9daed1634` learn-plus.js · `f4f4927562` gallery.js · `f8768727f2` data.js · `ac245413ee` data-extra.js · `b104537fbc` 패럴랙스지도.html).
- 실서버: `test_v3224` **38/38**(Vercel)·**38/38**(Pages) · `audit_v3152` **문제 묶음 0개**(로컬·Vercel·Pages) · `audit_flows_1213` **30/30**(로컬·Vercel·Pages) · 실서버 실측 Vercel·Pages 동일 — 390·360 「오늘 밤」 11px 미만 **0개** · 지수 칸 **24×44px**(11개 · 11.2px) · 1280 지수 칸 **37×44px** · 「지금」 390 **44×44px**·1280 44×30px.
- 스크린샷 `/workspace/screenshots/v3224/` — 실서버 `vercel_today_390.png` · `vercel_cc_390.png` · `vercel_today_360.png` · `vercel_today_1280.png` + `pages_*` 4장 = **8장** + before(실서버 v3.223: `before_today_390.png` · `before_cc_390.png` · `before_today_360.png`) + `measure_before.json` · `measure_after.json` · `measure_after_local.json` · `hashes.json`.

## 2026-12-21 19시 대규모 업데이트 (44.75) — 달력·오늘 밤 칸 숫자 가독성(10.2 → 11.2px · 태블릿·데스크톱 12px), 광량 1~5 눈금·검색 지우기 44px 손끝, 안내 문구 12차 다듬기 — 달력 칸 숫자 10.24 → 11.2px(넓은 화면 12px) · 날짜 11.52 → 12.16px · 광량 눈금 32 → 44px · 문구 12줄 1,137 → 1,067자(6.2%↓) — 캐시 `2026-12-21.7` · 검사 37개 — 「v3.223」

19시 대규모 회차(실행 19:04~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.222 실서버 **가로 넘침 0 · 콘솔 오류 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인한 뒤, 실측에서 찾은 **가장 작은 글자(10.2px 달력 칸 숫자)** 와 **남은 작은 누름 표적(광량 1~5 눈금 32px · 검색 지우기 × 26px)** 을 올렸습니다.

### ① 🔎 달력·오늘 밤 칸 숫자 가독성 — 10.24 → 11.2px(모바일) · 12px(태블릿·데스크톱) · 날짜 11.52 → 12.16px

- 실측(수정 전 v3.222 실서버, 390·360): 앱에서 가장 작은 글자는 달력 칸 `.skc-sc`(관측 지수)·`.skc-pct`(달 %·↑↓ 시각)의 **10.24px** 였고(390 달력 화면만 11px 미만 글자 **73개**), 「오늘 밤」의 이번 주말 미니 달력 `.ms-date/.ms-pct` 와 시간별 띠 `.cc-val/.cc-h` 도 **10.56px**(오늘 밤 화면 11px 미만 **87개**)였습니다. 태블릿·데스크톱(768·1280)은 달력 칸이 91px 로 넓은데도 숫자는 같은 10.24px 그대로였습니다.
- → `styles.css`(v3.163 블록): `.skc-sc·.skc-pct·.skc-pct.is-time·.skc-pct.is-none` **.64 → .70rem(11.2px)** · `.skc-d` **.72 → .76rem(12.16px)** · `.skc-dow` **.66 → .72rem** · `.ms-date·.ms-pct` **.66 → .70rem** · `.cc-val·.cc-h` **.66 → .70rem**. `.skc-dow span` .66 → .72rem(11.52px) · `.skc-hint` .68 → .70rem(11.2px). `layout-mobile.css` `.cc-val·.cc-h` .66 → .70rem · `layout-desktop.css` `.cc-val` .70 → .74rem · `.cc-h` .68 → .74rem · 새 `@media (min-width:700px)` 에서 `.skc-*` **.75rem(12px)** · `.skc-d` .8rem · `.skc-dow·.skc-dow span` .75rem · `.skc-moon` 24 → 26px · `.ms-*`·`.cc-*` .74rem.
- 실측(수정 뒤): 390 달력 칸 숫자 **10.24 → 11.2px** (`↑ 00:36` 한 줄 유지 · 칸 넘침 0 · 칸 높이 54~55 → 56~57px) · 360 동일(40px 칸 안에 33px 폭으로 들어옴 · 넘침 0) · 768·1280 칸 숫자 **10.24 → 12px** · 날짜 11.52 → 12.8px · 달 그림 24 → 26px. 390 11px 미만 글자 **달력 73 → 0 · 오늘 밤 87 → 33**(남은 것은 「지금」 버튼·작은 라벨·안내 제목 등 다음 회차 몫) · 360 달력 0 · 768·1024·1280 달력 넘침 0.

### ② 🎯 남은 작은 누름 표적 — 관측 로그 광량 1~5 눈금 32 → 44px · 검색 지우기 × 누름 면 26 → 44px

- 실측(수정 전 v3.222 실서버, 390): 관측 기록의 시상·투명도 1~5 눈금 `.lf-tick` 10개가 **32×32px**(v3.199에 24 → 32), 도감·용어사전 검색창 지우기 `.clear-btn` 이 **26×26px** 이었습니다.
- → `styles.css`: `.lf-scale-ticks` 높이 32 → **44px** · `.lf-tick` 32×32 → **44×44px**(눈금 선·숫자 위치 그대로) · `.clear-btn` 은 보이는 원 26px 그대로 두고 `::after { inset: -9px }` 로 **누름 면 44×44px**.
- 실측(수정 뒤): 390·1280 광량 눈금 **44×44px**(10개) · 지우기 단추 보이는 원 26px 그대로 · 누름 면 **44×44px** · 넘침 0.

### ③ ✍ 안내 문구 12차 다듬기 — 12줄 1,137 → 1,067자(6.2%↓) · 숫자·조건·동작은 그대로

- 달력 지수 안내 169→154 · 별자리 도감 머리 83→72 · 명소 주의문 105→102 · 푸터 안내 103→96 · 카드 저장 팁 56→51 · 전천 지도 발치 59→56 · 실험실 머리 80→77 · 내 사진 머리 79→76 · 남중 고도 설명 86→83 · 라이선스 머리 99→96 · 설명서 팁 「언제 나갈까」 112→107 · 「밤 사이 보이는 시간」 106→97.
- 그대로 둔 것: **0~100 · 앞 16일 · 밤 10시 · 2026.12.21 · 33~38°N · 88개 · 90° · 10° 이하 · 20° 이상 · 360° · 1080×1350 · PNG**.

### ④ 📅 관측 명소 34곳·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0 · 응답 없음 1(강화 마니산 — 이 환경에서 20초 타임아웃 2회, 09·12·14·16시 회차와 같은 상태라 URL 유지). 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로 · 「오늘 밤」 카드 = 달력 22시 지수 일치.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3223.py` **37검사**(판·소스 14 · 달력·오늘 밤 글자 크기 10 · 광량 눈금·지우기 누름 면 6 · 문구 12차 4 · 오늘 밤 1 · 지켜진 것 2) — **로컬 37/37**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3222` **34/34** · `test_v3221` 39/39 · `test_v3220` 46/46 · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` **47/47** · `test_v3216` **43/43** · `test_v3215` **39/39** · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. 19~20시 밤 시간대라 지난 회차의 낮 시간대 실패(라이브 「지금 볼 수 있는 것」)는 없었습니다. 기존 실패(이전 회차부터): `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 2026-12-20) · `test_v3202` A8 · `test_v3201` D×3(「위경도 직접 입력」 19px 시절 기대값) · `test_v3200` 13건(32px 시절 버튼 크기·옛 도감 문구·v3.202 공지 기대값).
- 기대값 이동: `test_v3200`~`test_v3222`(APP_PATCH `133` · 캐시 `2026-12-21.7` · 표기 v3.223 · README 19시 · 공지 195개) · 문구 12차가 바꾼 12줄의 합계 기대값(`test_v3210` 1,136→1,118 · `test_v3211` 589→583 · `test_v3212` 1,136→1,127 · `test_v3213` 688→685 · `test_v3214` 778→737 · `test_v3215` 1,054→1,051 · `test_v3216` 710→707 · `test_v3217` 1,382→1,361 · `test_v3218` 1,099→1,084 · `test_v3219` 670→663) · 바뀐 문장 조각(`test_v3208`·`test_v3209`·`test_v3210`·`test_v3211`·`test_v3212`·`test_v3214`·`test_v3216`).
- 배포: `deploy/astronomy--pickle/` 코드 커밋 **`6a918ab`** · Vercel·GitHub Pages **HTTP 200 + `v3.223` + `2026-12-21.7`** · 핵심 17파일 해시 세 곳 동일(`d6479369c2` app.js · `533ed3aa1e` styles.css · `b04b1cc5f0` layout-mobile.css · `f83478407c` layout-desktop.css · `03aefedfe3` views.js · `efc1fd4b4c` sw.js · `ad75f6e702` index.html · `66ec114f12` mobile.html · `60feed9c4d` desktop.html · `5409cfc007` data-notices.js · `2117632246` night-card.js · `5f48683fd1` learn.js · `c9daed1634` learn-plus.js · `f4f4927562` gallery.js · `f8768727f2` data.js · `ac245413ee` data-extra.js · `fb76cf4cb7` 패럴랙스지도.html).
- 실서버: `test_v3223` **37/37**(Vercel)·**37/37**(Pages) · `audit_v3152` **문제 묶음 0개**(로컬·Vercel·Pages) · `audit_flows_1213` **30/30**(로컬·Vercel·Pages) · 실서버 실측 Vercel·Pages 동일 — 390 달력 **11.2px**·날짜 12.16px·요일 11.52px·칸 57px · 1280 달력 **12px**·날짜 12.8px·달 26px · 390 광량 눈금 **44×44px**(10개) · 지우기 × 보이는 원 26px·누름 면 **44×44px**. 원격 E1 은 이 환경에서도 Open-Meteo 예보가 수신돼 카드·달력 모두 **지수 20=20 · 달 91%=91% · 구름 43%=43% · 37분=37분**.
- 스크린샷 `/workspace/screenshots/v3223/` — 실서버 `vercel_*` 4장(`vercel_calendar_390.png` · `vercel_calendar_1280.png` · `vercel_plan_ticks_390.png` · `vercel_catalog_search_390.png`) + `pages_*` 4장 = **8장** + before(실서버 v3.222: `before_calendar_390.png`·`before_calendar_360.png`·`before_calendar_1280.png`·`before_catalog_search_390.png` 등) + `measure_before.json` · `measure_after.json` · `measure_after_local.json` · `hashes.json`.

## 2026-12-21 16시 대규모 업데이트 (44.74) — 도감 서브탭 768·1024에서 「🎯 퀴즈」 숨김 해소(4열 격자), 모바일 라이브 하늘 슬라이더 3개 누름 높이 8 → 30px, 안내 문구 11차 다듬기 — 768·1024 도감 탭 보이는 수 3/4 → 4/4(넘침 128·152px → 0) · 모바일 라이브 슬라이더 8 → 30px(손잡이 18 → 26px) · 문구 12줄 787 → 715자(9.1%↓) — 캐시 `2026-12-21.6` · 검사 34개 — 「v3.222」

16시 대규모 회차(실행 16:0x~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.221 실서버 **가로 넘침 0 · 콘솔 오류 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인한 뒤, 실측에서 찾은 태블릿 도감 탭 가림과 폰 라이브 슬라이더 손끝 문제를 고쳤습니다.

### ① 📚 도감 서브탭 768·1024에서 「🎯 퀴즈」 탭 숨김 해소 — 보이는 탭 3/4 → 4/4 · 가로 넘침 854/726·854/702 → 0

- 실측(수정 전 v3.221 실서버, 768×1024 · 1024×768): `.cat-tabs`가 한 줄 flex 가로 스크롤(내용 854px)이라 용기 폭 726px(768)·702px(1024) 밖으로 밀려 **「🎯 퀴즈」 탭(x 701 · 965)이 화면 밖에 숨었고**, 1160px에서도 16px 넘쳤습니다(1180px 이상에서만 856px에 겨우 들어맞음).
- → `layout-desktop.css`: 1179px 이하 데스크톱 판에서 `.cat-tabs`를 **4열 고른 격자**(`grid-template-columns: repeat(4, minmax(0,1fr))` · `grid-auto-rows: 1fr` · width 100% · overflow visible), `.cat-tab` 은 가운데 정렬 · 44px · 두 줄 허용 · 숫자 배지는 모바일 판처럼 숨김(1280 이상 한 줄 탭·배지 그대로).
- 실측(수정 뒤 로컬): 768 **4/4 탭 보임 · 4칸 폭 174px · 높이 44px · 넘침 0** · 1024 **4/4 · 4칸 폭 168px · 높이 44px · 넘침 0** · 1160 4/4 · 1280 종전 한 줄(4탭·배지 3개) 그대로 · 390 모바일 2×2 그대로.

### ② 🎚 모바일 판 라이브 하늘 슬라이더 3개 누름 높이 8 → 30px — 손잡이 18 → 26px

- 실측(수정 전 v3.221 실서버, 390 모바일 판 ⚙ 조작): 방위(`#liveAz`)·고도(`#liveAlt`)·시야(`#liveFov`) 슬라이더가 모두 **높이 8px**(v3.204 가 손가락 닿는 높이를 30px로 넓히며 `styles.css`에 둔 `(max-width:768px), (pointer:coarse)` 규칙을 `layout-mobile.css`의 `html[data-layout="mobile"] .live-field input[type="range"] { height: 8px; }` 한 줄이 덮어썼습니다) · 손잡이 18px.
- → `layout-mobile.css`: 모바일 판 `.live-field input[type="range"]`를 **height 30px · margin 0 · background transparent** + 트랙 6px·thumb 26px(styles.css의 굵은 포인터 규칙과 같은 값)으로 되돌림.
- 실측(수정 뒤 로컬, 390): 방위·고도·시야 **높이 30px · 손잡이 26px · 트랙 6px** · 격자 진하기 34px 그대로 · 실험실 노출 시간 34px 그대로 · 데스크톱 1280 26px 그대로 · 넘침 0.

### ③ ✍ 안내 문구 11차 다듬기 — 12줄 787 → 715자(9.1%↓) · 숫자·조건·동작은 그대로

- `#liveHelp` 62→56 · 시간 카드 발치 57→53 · 라이브 보정 안내 66→55 · 기록관 발치 57→51 · 자북 편차 안내 53→49 · 도감 안내 48→42(동적 59→56) · 별자리 도감 발치 91→76 · 일정 확인일 62→59 · 내 사진 안내 83→78 · 용어사전 머리 38→32 · 설명서 머리 69→64 · 실험실 시야각 안내 90→86.
- 그대로 둔 것: **HTTPS · iOS 권한 · 0~11시 · 9.0° · 16일 · 1280px·JPEG · 4장 · 0.52°·85′×60′·178′×63′ · 89개 · 2026.12.21 · 망원경+아이피스·카메라+렌즈 · 북·동·남·서·천정**.

### ④ 📅 관측 명소 34곳·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0 · 응답 없음 1(강화 마니산 — 이 환경에서 20초 타임아웃, 09·12·14시 회차와 같은 상태라 URL 유지). 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로 · 「오늘 밤」 카드 = 달력 22시 지수 일치 확인.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3222.py` **34검사**(판·소스 15 · 도감 서브탭 7 · 라이브 슬라이더 5 · 문구 4 · 오늘 밤 1 · 지켜진 것 2) — **로컬 34/34**.
- 회귀(로컬): `audit_v3152` **문제 묶음 0개** · `audit_flows_1213` **30/30** · `test_v3221` **39/39** · `test_v3220` **46/46** · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 46/47 · `test_v3216` 40/43 · `test_v3215` 37/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 43/44 · `test_v3201` 55/58 · `test_v3200` 46/59. 시간대 실패(수정 무관, 16~17시 대낮): `test_v3217` F9 · `test_v3216` C1·C2·F8 · `test_v3215` C3·C4. 기존 실패(이전 회차부터): `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 2026-12-20) · `test_v3202` A8 · `test_v3201` D×3(「위경도 직접 입력」 19px 시절 기대값) · `test_v3200` 13건(32px 시절 버튼 크기·옛 도감 문구·v3.202 공지 기대값).
- 기대값 이동: `test_v3200`~`test_v3221`(APP_PATCH `132` · 캐시 `2026-12-21.6` · 표기 v3.222 · README 16시 · 공지 194개) · 문구 11차가 바꾼 12줄의 합계 기대값(`test_v3210` 1,141→1,136 · `test_v3211` 595→589 · `test_v3212` 1,139→1,136 · `test_v3214` 797→778 · `test_v3215` 1,059→1,054 · `test_v3218` 1,114→1,099 & conFoot 문장 · `test_v3219` 704→670 · `test_v3220` 도감 안내 동적 문장 · `test_v3208` 설명서 머리 문장 · `test_v3165` 내 사진 안내 문장).
- 배포: `deploy/astronomy--pickle/` 코드 커밋 **`e1c24a0`** · Vercel·GitHub Pages **HTTP 200 + `v3.222` + `2026-12-21.6`** · 핵심 17파일 해시 세 곳 동일(`0d1d51b499` app.js · `5ba33ef674` styles.css · `3f316a4077` layout-mobile.css · `6e4a3116d2` layout-desktop.css · `03aefedfe3` views.js · `203c6daad8` sw.js · `a4dce5ae11` index.html · `c3dc05925c` mobile.html · `89463db61b` desktop.html · `8d3b76beff` data-notices.js · `0f4e582cb5` night-card.js · `5f48683fd1` learn.js · `c9daed1634` learn-plus.js · `f4f4927562` gallery.js · `f8768727f2` data.js · `ac245413ee` data-extra.js · `d58d181d37` 패럴랙스지도.html).
- 실서버: `test_v3222` **34/34**(Vercel)·**34/34**(Pages) · `audit_v3152` **문제 묶음 0개**(로컬·Vercel·Pages) · `audit_flows_1213` **30/30**(로컬·Vercel·Pages) · 실서버 도감 탭 768 4/4(174px 격자)·1024 4/4(168px 격자)·1280 한 줄 flex 그대로 · 실서버 390 라이브 슬라이더 30px. 원격 E1 은 이 환경에서 Open-Meteo 예보가 막혀 카드·달력 모두 「예보 연결 실패 / 맑은 하늘 가정 · 지수 31=31」, 로컬 예보 수신 시 **지수 20=20 · 달 91%=91% · 구름 43%=43% · 37분=37분**.
- 스크린샷 `/workspace/screenshots/v3222/` — 실서버 `vercel_*` 5장 + `pages_*` 5장 = **10장**(`vercel_catalog_tabs_768.png` · `vercel_catalog_tabs_1024.png` · `vercel_catalog_tabs_1280.png` · `vercel_quiz_768.png` · `vercel_live_sliders_390.png`) + before(실서버 v3.221) `before_catalog_tabs_768.png` · `before_catalog_tabs_1024.png` · `before_live_controls_390.png` 등 + `measure_before.json` · `measure_after.json` · `measure_after_local.json` · `hashes.json`.

## 2026-12-21 14시 대규모 업데이트 (44.73) — 외계행성 상세 14칸 고른 줄·1280 3열, 카드 메타 2×2, 외계행성 갤러리 「모항성 주변 실제 하늘」 안내, 학습관 단원 수 정합(고등 7 → 11단원), 안내 문구 10차 다듬기 — 줄 높이 86/60 섞임 → 74 균일 · 1280 값 줄바꿈 5 → 1칸 · 카드 메타 3줄 → 2×2(41px) · 학습관 배지 7 → 11단원 · 474 → 410자(13.5%↓) — 캐시 `2026-12-21.5` · 검사 39개 — 「v3.221」

14시 대규모 회차(실행 14:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.220 실서버 **가로 넘침 0 · 콘솔 오류 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인한 뒤, 실측에서 찾은 외계행성 상세·카드·갤러리·학습관 표기의 문제를 고쳤습니다.

### ① 🪐 외계행성 상세 모달·카드 정돈 — 14칸 줄 높이 86/60 섞임 → 74 균일 · 1280 값 줄바꿈 5 → 1칸 · 카드 메타 3줄 → 2×2

- 실측(수정 전 v3.220 실서버, 390): 외계행성 상세 모달의 14개 메타 칸 높이가 **86px(2줄 값)과 60px 사이를 오가 `86/60/60/86/60/60/86/86`** 으로 들쭉날쭉했고, 360에서는 **모항성·질량·필요 장비·모항성이 보이는 시기** 4칸이 2줄로 접혔습니다. 1280에서는 4열(134px)로 좁아 **5칸이 2~3줄**(질량은 「지구 질량의 1.71배 (모형 / 추정)」 3줄)로 접혔습니다. 외계행성 카드는 1280에서 메타 4칸 중 별자리만 다음 줄로 홀로 떨어져 3줄(49px)이었습니다.
- → `app.js`: 외계행성 상세 `.md-stats`에 `md-stats-exo` 클래스, 「필요 장비」 값 **「관측 불가 (사진 · 연구 대상)」 → 「관측 불가」**(툴팁에 설명 유지). `styles.css`: `.md-stat` `min-width: 0` · `strong { text-wrap: balance; overflow-wrap: anywhere }` · `.md-stats-exo { grid-auto-rows: 1fr }` · 값 `line-height: 1.35`. `layout-desktop.css`: 외계행성 칸을 넓혀 `minmax(170px, 1fr)`(4열 134px → 3열 182px), `.obj-card.is-exo .obj-meta` 2×2 격자.
- 실측(수정 뒤 로컬): 360·390 **14칸 모두 74px**(고른 줄) · 2줄 값 390 3 → 2칸 · 1280 **3열 182px · 모든 칸 77px · 값 줄바꿈 5 → 1칸**(질량만 2줄) · 768 1열 216px 58px 균일 · 넘침 0.
- 카드: 1280 외계행성 카드 메타 **3줄 49px → 2×2 격자 41px 로 모든 카드 동일**, 카드 높이 275 → 267px. 390은 한 줄 그대로.

### ② 🔭 외계행성 사진 갤러리 — 「사진 불러오는 중…」 → 「모항성 주변 하늘 사진 불러오는 중…」 · 모항성 주변 임을 캡션·출처에 명시

- 실측(수정 전 v3.220 실서버, 390): 외계행성 상세를 열면 갤러리에 「사진 불러오는 중…」 스피너와 캡션 「— / —」만 보이다가(첫 사진 1.8~2.1초), **「케플러-186 f · 실제 하늘 (가시광 컬러 · DSS2)」**, 출처 「CDS HiPS · … · 좌표 기반 실제 촬영」으로 떴습니다 — 행성 자체를 찍은 사진으로 오해할 수 있었습니다. HD 209458 b·HR 8799 b 등 **14종**은 이름이 `HD`·`HR` 번호로 시작해 `isStar` 로 잘못 분류돼 NASA 검색을 거쳤습니다.
- → `gallery.js`: 외계행성 전용 상태 — 로딩 문구 **「모항성 주변 하늘 사진 불러오는 중…」**, 첫 캡션 **「케플러-186 f · 모항성 주변 실제 하늘」** + 「외계행성 자체는 보이지 않아 모항성 주변 별밭 사진을 불러옵니다」, 사진 제목 **「… · 모항성 주변 실제 하늘 (가시광 컬러 · DSS2)」**, 출처 「… 모항성 좌표 기반 실제 촬영 — 행성 자체는 보이지 않습니다」, 실패 안내 「모항성 주변 사진을 불러오지 못해…」. `describe()`가 외계행성을 항성으로 세지 않게(`isExo`) 하고, 외계행성은 NASA 텍스트 검색을 건너뛰고 모항성 좌표의 실제 하늘 사진(CDS HiPS 컬러·SkyView)만 받습니다.
- 실측(수정 뒤 로컬·390): 열자마자 **모항성 주변 하늘 사진 불러오는 중…** · 캡션 「케플러-186 f · 모항성 주변 실제 하늘」 · 「외계행성 자체는 보이지 않아…」 · 첫 사진 1.07~1.37초(HD 209458 b 1.07초) · NASA `images-api.nasa.gov` 요청 **0** · 제목·출처에 모항성 주변 실제 하늘·행성 자체는 보이지 않음 명시 · 넘침 0.

### ③ 📚 학습관 단원 수 정합 — 고등 공통과학 배지 7 → 11단원 · 단계 안내 「4+4단원」 → 「11+8단원」 · 학습관 머리 80단원 명시

- 실측(수정 전 v3.220 실서버, 390): 고등 「공통과학(통합과학) · 천문 영역」 배지가 **7단원**인데 실제 단원은 **11개**, 단계 안내는 「공통과학(통합과학) 천문 영역 **4단원** + 지구과학Ⅰ·Ⅱ **4단원**」으로 남아 있었습니다(실제 11 + 8 = 19단원). 학습관 머리 문구는 80단원 보강 뒤에도 「직접 실험하고 … 함께 봅니다」였습니다.
- → `learn-plus.js`: 묶음 배지를 실제 단원 수에서 다시 셉니다(`g.badge = g.units.length + '단원'` — 고등 11·8, 대학 16·11 모두 일치). `learn.js`: 고등 단계 안내 **11단원 + 8단원**. `index.html`: 학습관 머리 「초등부터 대학 심화까지 **80단원**, 천문 Q&A 100문항, 실험실 3종.」.
- 실측(수정 뒤 로컬·390·1280): 공통과학 배지 **11단원**(11개 단원) · 지구과학Ⅰ·Ⅱ 8단원(8개) · 고등 안내 「11단원 + 8단원」 · 대학 16/11 그대로 · 초등 10 · 중등 12 · 융합 12 · 대학 27 = **80단원** · 학습관 머리 「80단원 … 100문항 … 3종」.

### ④ ✍ 안내 문구 10차 다듬기 — 10줄 474 → 410자(13.5%↓) · 숫자·조건·동작은 그대로

- `hero-sub` 39→36 · 첫 방문 지역 안내 40→37 · 가이드 머리 35→26 · 용어사전 원리 머리 49→42 · 계산기 거리지수 안내 77→68 · 라이브 찾기 발치 48→44 · 오늘 밤 카드 머리 52→48 · 학습관 머리 51→40 · 기록관 링크 46→38 · 조작 사전 설명서 줄 37→31.
- 그대로 둔 것: **80단원 · 천문 Q&A 100문항 · 실험실 3종 · 각 단계 10분 · 1080×1350 · m − M = 5 log₁₀(d) − 5 (d는 파섹) · 34곳 · 2026.12.21**.

### ⑤ 📅 관측 명소 34곳·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0 · 응답 없음 1(강화 마니산 — 이 환경에서 20초 타임아웃 2회, 09시·12시 회차와 같은 상태라 URL 유지). 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로 · 「오늘 밤」 카드 = 달력 오늘 칸(22시): 예보가 오던 측정 **지수 18=18 · 달 91%=91% · 구름 52%=52% · 달 없는 시간 37분=37분**(로컬 14:2x) · 예보 연결 실패 시(실서버 이 환경) **지수 31=31 · 맑은 하늘 가정 · 달 91%=91% · 37분=37분** — 두 경우 모두 카드·달력 같은 기준.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3221.py` **39검사**(판·소스 17 · 외계행성 모달·갤러리 8 · 1280·360 데스크톱 4 · 학습관 5 · 문구 2 · 오늘 밤 1 · 지켜진 것 2) — **로컬 39/39 · Vercel 39/39 · GitHub Pages 39/39**.
- 회귀(로컬): `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3220` **46/46** · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 46/47 · `test_v3216` 40/43 · `test_v3215` 37/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3201` 55/58 · `test_v3200` 46/59. (표에는 12시 회차 기록값 — 이번 회차 실측은 아래 배포 줄에 적습니다.)
- `sw.js` **`2026-12-21.5`** · 앱 **`v3.221`**(APP_PATCH 131) · 공지 **193개** — 기대값을 옮긴 곳: `test_v3200`~`test_v3220`(APP_PATCH 131 · 캐시 `2026-12-21.5` · 표기 v3.221 · README 14시 · 공지 193개 · 공지 제목 3.221) · `test_v3220` B8 「필요 장비=관측 불가」.
- 배포: `deploy/astronomy--pickle/` 코드 커밋 **`91d7e74`** · Vercel·GitHub Pages **HTTP 200 + `v3.221` + `2026-12-21.5`** · 핵심 19파일 해시 세 곳 동일(`803a3c040c` app.js · `5ba33ef674` styles.css · `9c869d9483` layout-mobile.css · `d186c9142b` layout-desktop.css · `03aefedfe3` views.js · `f747d6604c` sw.js · `0382c47e4b` index.html · `edd64ec8f6` mobile.html · `82b4663259` desktop.html · `a1ba289d18` data-notices.js · `0f4e582cb5` night-card.js · `6cef6f7169` news.js · `ae64b64086` space-ui.js · `5f48683fd1` learn.js · `c9daed1634` learn-plus.js · `f4f4927562` gallery.js · `c7e889df6b` licenses.js · `23a2ae424c` 패럴랙스지도.html · `ac245413ee` data-extra.js).
- 실서버: `test_v3221` **39/39**(Vercel)·**39/39**(Pages) · `audit_v3152` **문제 묶음 0개**(로컬·Vercel·Pages) · `audit_flows_1213` **30/30**(로컬·Vercel·Pages) · 원격 F1은 이 환경에서 Open-Meteo 예보 요청이 막혀 카드·달력 모두 「예보 연결 실패 / 맑은 하늘 가정 · 지수 31=31」으로 일치.
- 스크린샷 `/workspace/screenshots/v3221/` — 실서버 `vercel_*` 8장 + `pages_*` 8장 = **16장**(`vercel_exo_modal_390.png`·`vercel_exo_modal_1280.png`·`vercel_exo_cards_1280.png`·`vercel_learn_high_390.png` 등) + before/after 부위 8장 + `measure_before.json`·`measure_after.json`.

## 2026-12-21 12시 대규모 업데이트 (44.72) — 외계행성 도감 1 → 76종(케플러 31종), 한글 「케플러」 검색 0 → 1,983개 복구, 교육과정 61 → 80단원 대폭 보강 — 외계행성 1 → 76종 · 「케플러」 검색 0 → 1,983개 · 교육과정 61 → 80단원 · 펼친 본문 74,526 → 99,380자(33.4%↑) · 더 깊이 122 → 217 · 표 21 → 31 — 캐시 `2026-12-21.4` · 검사 46개 — 「v3.220」

12시 대규모 회차(실행 12:03~). **2026-12-21 오전 10:09~10:32 사용자 피드백 3건**(Formspree)을 이번 판에서 실질적으로 해결했습니다. **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.219 실서버 **가로 넘침 0 · 콘솔 오류 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인한 뒤, 피드백이 가리킨 **도감의 외계행성 데이터**와 **학습관 교육과정**을 크게 넓혔습니다.

### ① 🪐 외계행성 도감 대확충 — 대표 1 → 76종 (케플러 31 · 트라피스트-1 7) · 전체 135,772 → 135,847종

- 실측(수정 전 v3.219 실서버, 390): 도감 대표 52종 가운데 외계행성은 **K2-18 b 1종뿐**이었고, 갈래 「외계행성」 필터는 NASA 아카이브의 **모항성 카드**(14 And·14 Her 등 4,812종)만 보여 주는 상태였습니다.
- → `data-extra.js`에 **외계행성 도감 블록(76종)**을 추가: 케플러 우주망원경 31종(케플러-186 f·22 b·452 b·442 b·16 b·10 b·62 e/f·11 b~g 6형제·90 h/i·1649 c·1625 b·1647 b·444 b·69 c·47 c·78 b·37 b·20 e/f·7 b·4 b·8 b·9 b/c 등), 트라피스트-1 b~h 7형제, 프록시마 b/d, 51 페가시 b, 55 Cancri e, HD 209458 b(오시리스), HD 189733 b, WASP-12 b·121 b·17 b·39 b, KELT-9 b, HR 8799 b/c/d/e, 베타 픽토리스 b, PDS 70 b, 2M1207 b, LHS 1140 b, 글리제 581 c·667 Cc·1214 b·436 b·486 b, PSR B1257+12 b/c/d(펄서 행성), TOI-700 d·1452 b·715 b, CoRoT-7 b, TrES-2 b, Ross 128 b, 티가든별 b/c, 업실론 안드로메다 b, 엡실론 에리다니 b.
- 수치는 **NASA Exoplanet Archive pscomppars(2026-12-21 조회)** — J2000 모항성 좌표·거리·모항성 겉보기 등급·공전주기·지구 반지름/질량 배수·발견 연도·발견 방법·평형 온도·궤도 반지름·분광형. 별자리는 IAU 경계로 계산했습니다.
- → `app.js`: 대표 외계행성 카드 메타를 **「모항성 +15.1등 · 거리 579광년 · 공전 129.9일 · 고니자리」**로, 상세 모달에 **모항성·모항성 겉보기 등급·거리·발견(연도·방법)·공전 주기·반지름·질량·평형 온도·궤도 반지름·적경·적위·관측 난이도·필요 장비(관측 불가)·모항성이 보이는 시기 14항목**을 표시. 갈래 「외계행성」 필터·검색에서는 엄선 순위(`exoRank`)로 정렬합니다.
- 실측(수정 뒤 로컬): 대표 **52 → 127종**(외계행성 **1 → 76종**), 전체 **135,772 → 135,847종**, 갈래 「외계행성」 필터 **4,803 → 4,878종**. 맨 위 6장 케플러-186 f·51 페가시 b·프록시마 b·트라피스트-1 e·케플러-22 b·트라피스트-1 f. 케플러-186 f 모달 `1352자`(v3.219 K2-18 b `1056자`) · 390·1280 모두 넘침 0.

### ② 🔎 한글 「케플러」 검색 복구 — 0 → 1,983개 · 모항성 카드도 「케플러-186」로 검색

- 실측(수정 전 v3.219 실서버, 390): 검색창에 한글 **「케플러」 → 0개**(영문 Kepler는 1,950개). 확장 도감의 모항성 1,950장은 영어 이름 `Kepler-10`뿐이고 별칭이 없었습니다.
- → 외계행성 76종에 한국어 이름(`케플러-186 f`·`트라피스트-1 e` 등)과 **검색 별칭(alias)** — 띄어쓰기·하이픈 변형(`케플러186f`·`kepler186f`), 별명(`오시리스`, `51 페가시 b`) — 을 넣고 `catalogHay`·`objectNameKeys`·`ucHay`·`ucKeys`가 alias를 읽게 했습니다. 확장 도감의 외계행성 모항성(`ucExoAliases`)도 케플러→케플러-·TRAPPIST-1→트라피스트-1·K2·TOI·WASP·GJ·Proxima·Teegarden을 한국어로 검색하며, 카드 이름(`wideItemName`)도 **「케플러-186」**처럼 한국어로 보입니다.
- 실측(수정 뒤 로컬·390): 「케플러」 **0 → 1,983개**, 맨 위 6장 **케플러-186 f·22 b·452 b·442 b·16 b·1649 c**(모두 대표 외계행성 카드) · 영문 「Kepler」 1,950 → **1,981개**, 맨 위가 한국어 이름 「케플러-186 f」 · 「케플러186f」 **0 → 1개** · 「외계행성」 1 → **76개** · 「트라피스트」 **8개**(트라피스트-1 7행성 + 모항성). 1280 도감에서도 1,983개·모달 2열(4칸) · 넘침 0.

### ③ 📚 교육과정 61 → 80단원 대폭 보강 — 74,526 → 99,380자(33.4%↑) · 더 깊이 122 → 217 · 표 21 → 31

- 실측(수정 전 v3.219 실서버, 390): 교육과정은 61단원(초등 5 · 중등 6 · 고등 15 · 융합 10 · 대학 25), 펼친 본문 **74,526자**, 더 깊이 122개, 표 21개. 초등·중등은 각 5~6단원에 본문 3,600~4,500자로 얇았습니다.
- → `learn-plus.js`에 **v3.220 보강 블록(19단원 추가 + 기존 얇은 단원 20여 개의 「더 깊이」·표 보강)**:
  - 초등 5 → **10단원**: 별의 색과 밝기 · 북극성과 별자리 찾기 · 별똥별의 정체 · 태양을 안전하게 보는 법 · 달 탐사.
  - 중등 6 → **12단원**: 케플러 법칙 맛보기(시뮬레이션 연결) · 태양계의 실제 비율 · 별의 일생 · 우리은하와 은하의 수 · 외계행성은 어떻게 찾을까 · 망원경의 원리.
  - 고등 15 → **19단원**(공통과학 7 · 지구과학Ⅰ·Ⅱ 8): 외계행성과 생명가능지대 · 암흑물질과 암흑에너지 · 별의 물리량(분광형·광도계급·거리지수) · 태양계 탐사와 우주 망원경.
  - 융합 10 → **12단원**: 방사성 동위원소와 우주 나이 · 중성미자·우주선. 대학 25 → **27단원**: 표준 광원과 허블 상수 불일치 · 외계행성 대기 분광.
  - 새 단원마다 한 줄 정의·원리·핵심 수식·더 깊이(원리와 계산)·실제 수치 표·오개념·탐구 질문·관측/생활 연결을 넣었습니다(예: 케플러-186 f 복사량 0.30 S₀ · 평형 177 K, 브리핑한 ²³⁸U 반감기 44.68억 년, H = kT/(μg) 등).
- 실측(수정 뒤 로컬·390): **80단원**(초등 10 · 중등 12 · 고등 19 · 융합 12 · 대학 27), 펼친 본문 **74,526 → 99,380자(+33.4%)**, 더 깊이 **122 → 217개**, 표 **21 → 31개**. 단계별 본문 초등 3,645→8,021 · 중등 4,509→11,274 · 고등 20,638→26,600 · 융합 10,409→13,789 · 대학 35,325→39,696자. 80단원 모두 head id · `aria-controls` · body `role="region"` · `aria-labelledby` 유지(깨짐 0), 390·1280 넘침 0, 개념 검색 「방사성」 → 새 단원 열림.

### ④ ✍ 도감 안내 문구·표기 정합 — 「대표 52」 → 「대표 127」 · 동적 총수 제목

- `index.html` 도감 머리 문구 **「대표 52」 → 「대표 127」**(+1자), `app.js` 목록 안내 **「대표 천체·외계행성 76·확장 성도(OpenNGC·IC)·HYG 별·별자리 88개…」**, `#c2total` 제목을 **「대표 도감 127종(외계행성 76 포함) + 전체 도감 23,169종 + HYG 별 112,608종을 … 합친 135,847장」**으로 실제 구성에서 셉니다(이전에는 `135,777장` 고정 문자열).

### ⑤ 📅 관측 명소 34곳·최종 확인일·게시판

- 관측 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0 · 응답 없음 1(강화 마니산 — 이 환경에서 40초 타임아웃 2회, 09시 회차에는 200이었고 검색 색인상 정상 운영 중이라 URL 유지). 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로 · 「오늘 밤」 카드 = 달력 22시 지수 일치(19=19 · 91%=91%).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3220.py` **46검사**(판·소스 16 · 외계행성 도감 12 · 교육과정 8 · 지켜진 것 10) — **로컬 46/46 · Vercel 46/46 · GitHub Pages 46/46**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3219` 42/42 · `test_v3218` 39/39 · `test_v3217` 46/47 · `test_v3216` 40/43 · `test_v3215` 37/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3201` 55/58 · `test_v3200` 46/59. 시간대 실패(수정 무관): `test_v3217` F9 · `test_v3216` C1·C2·F8 · `test_v3215` C3·C4 — 12~13시 KST 대낮이라 라이브 「지금 볼 수 있는 것」 `.lb-chip` 0개 → `.lb-empty`. 기존 실패(이전 회차부터): `test_v3207` C1·C2·D4·E4(달력 「오늘」 기대값 2026-12-20) · `test_v3202` A8(v3.215에서 지운 `.check-inline padding-block` 우회 문구) · `test_v3201` D×3(「위경도 직접 입력」 19px 시절 기대값, v3.217에서 44px) · `test_v3200` 13건(32px 시절 버튼 크기·옛 도감 문구·v3.202 공지 기대값). v3187~v3199는 이전 회차 기준선과 같은 오래된 기대값이라 재실행하지 않았습니다.
- `sw.js` **`2026-12-21.4`** · 앱 **`v3.220`**(APP_PATCH 130) · 공지 **192개** — 기대값을 옮긴 곳: `test_v3200`~`test_v3219`(APP_PATCH 130 · 캐시 `2026-12-21.4` · 표기 v3.220 · README 12시 · 공지 192개 · 공지 제목 3.220) · 문구 「대표 127」로 바뀐 줄: `test_v3212`·`test_v3215`·`test_v3218` catalog-sub 89→90자.
- 배포: `deploy/astronomy--pickle/` 코드 커밋 **`ed26118`** · Vercel·GitHub Pages **HTTP 200 + `v3.220` + `2026-12-21.4`** · 핵심 18파일 해시 세 곳 동일(`0a2b13a813` app.js · `2af95f5642` styles.css · `9c869d9483` layout-mobile.css · `871f65dbac` layout-desktop.css · `03aefedfe3` views.js · `89ecf2473b` sw.js · `39cc33f789` index.html · `d02cddb666` mobile.html · `add5b4f627` desktop.html · `9fbbf842e9` data-notices.js · `0f4e582cb5` night-card.js · `6cef6f7169` news.js · `ae64b64086` space-ui.js · `1a412ba475` learn.js · `ba7201b241` learn-plus.js · `c7e889df6b` licenses.js · `6f52b00f37` 패럴랙스지도.html · `ac245413ee` data-extra.js) · 실서버 `test_v3220` **46/46**(Vercel)·**46/46**(Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소) · 스크린샷 `/workspace/screenshots/v3220/` — `vercel_*` 9장 · `pages_*` 9장 = 18장 + `measure_before.json`·`measure_after.json`.

## 2026-12-21 09시 대규모 업데이트 (44.71) — ARIA 연결·이름표 마무리, 안내 문구 9차 다듬기, 스크롤바 마감, 최종 확인일 — 이름 없는 tablist 1 → 0 · 학습관 단원 aria-controls 0/5 → 5/5 · 별자리 카드 aria-haspopup="dialog" 0/400 → 400/400 · 문구 11줄 751 → 704자(6.3%↓) · 스크롤바 auto → thin · 최종 확인일 2026.12.15 → 2026.12.21 — 캐시 `2026-12-21.3` · 검사 42개 — 「v3.219」

09시 대규모 회차(실행 09:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.218 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **ARIA 연결·이름표 마무리**, **안내 문구 9차 다듬기**, **스크롤바 마감**, **최종 확인일**에서 찾았습니다.

### ① ♿ ARIA 연결·이름표 마무리 — 이름 없는 tablist 1 → 0 · 학습관 단원 aria-controls 0/5 → 5/5 · 별자리 카드 aria-haspopup 0/400 → 400/400

- 실측(수정 전 v3.218 실서버, 390): 20화면에서 **이름 없는 tablist·group 1** — 계산기 `#labTabs`(role=tablist · aria-label 없음). **펼침 버튼인데 `aria-controls` 없는 곳**: 학습관 단원 `.learn-unit-head` **5/5** · `#btnCustom`(위경도 직접 입력) · `#aiGear`(AI 도우미 ⚙). 도감 별자리 카드 **400장**(서양 88 + 동양 312)은 상세 창을 여는데 `aria-expanded="false"` 만 있고 `aria-controls` 도 없었습니다. 별자리 개수 `#conCount` 는 다른 결과 개수(`#siteCount`·`#catalogCount`)와 달리 `aria-live` 가 없었습니다.
- → `index.html`: `#labTabs` `aria-label="계산기 탭"` · `#btnCustom` `aria-controls="customCoords"` · `#conCount` `aria-live="polite"`. `learn.js`: 단원마다 head `id="…-head"` · `aria-controls="…-body"` → 본문 `id="…-body"` · `role="region"` · `aria-labelledby="…-head"` (5단원). `space-ui.js`: `#aiGear` `aria-controls="aiSettings"`. `app.js`: 별자리 카드 400장 `aria-expanded="false"` → `aria-haspopup="dialog"`(`aria-expanded` 없음).
- 실측(수정 뒤 로컬·Vercel·Pages): 이름 없는 tablist·group **0**(20화면) · `#labTabs` role=tablist · aria-label "계산기 탭" · 탭 4개 · 학습관 단원 **5/5** head id · aria-controls · body id · role=region · aria-labelledby · 펼침 → `aria-expanded true` · 본문 열림 · `#btnCustom` → `#customCoords` 열림 · `#aiGear` → `#aiSettings` 열림 · 서양 **88/88** · 동양 **312/312** `aria-haspopup="dialog"` · `aria-expanded` 0 · 카드를 누르면 `#modal` 대화상자(role=dialog · aria-modal · aria-labelledby=modalTitle) · `#conCount` aria-live=polite · 기본 "88개" · 넘침 0 · 콘솔 0.

### ② ✍ 안내 문구 9차 다듬기 — 11줄 751 → 704자(6.3%↓), 숫자·조건·동작은 그대로

- 공지 발치 65→57 · 용어사전 머리 45→38 · 자북 안내 58→53 · 계산기 시야 안내 95→90 · 가이드 박명 발치 91→86 · 하단 발치 107→103 · 라이브 도움말 65→62 · 설명서 머리 72→69 · 기록 사진 안내 50→47 · 전천 지도 힌트 39→37 · 일정 확인 안내 64→62. 합계 **751 → 704자(6.3%↓)**.
- 그대로 둔 것: **9.0° · 0.52° · M42(85′×60′) · M31(178′×63′) · 여름 1시간 55분 · 겨울 1시간 30분 · 「일몰 + 1시간 30분(여름 2시간)」 · 1000px · JPEG · 기록당 4장 · HYG 별 · 별자리 88 · 89개 · 2026.12.21 · iOS는 권한 허용 필요 · 북·동·남·서·천정**.

### ③ 🎨 스크롤바 마감 — auto → thin · 레드라이트 붉은 스크롤바

- 실측(수정 전 v3.218 실서버, 1280): `html` scrollbar-width **auto** · scrollbar-color **auto** — 야간 화면 가장자리에 기본 밝은 막대.
- → `styles.css` v3.219: `html { scrollbar-width: thin; scrollbar-color: rgba(255, 255, 255, .18) transparent; }` · `html:has(body.red) { scrollbar-color: rgba(255, 110, 80, .38) transparent; }`.
- 실측(수정 뒤 로컬·Vercel·Pages): 1280 scrollbar-width **thin** · scrollbar-color **rgba(255, 255, 255, 0.18) transparent** · 레드라이트 **rgba(255, 110, 80, 0.38) transparent** · 390 동일 규칙 · 넘침 0 · 콘솔 0.

### ④ 📅 최종 확인일·명소·게시판

- 명소 34곳 URL HTTP 실측 **정상 200 34/34** · 404 0 · 응답 없음 0 → 교체 없음. 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로. 설명서 라이선스 「최종 확인」 **2026.12.15 → 2026.12.21** · `licenses.js` `CHECKED` **2026-12-21**(라이선스 링크 53개 중 48개 200 · 5개는 카카오맵·KARI·KOGL·NASAspaceflight·Spaceflight News API 의 봇 차단). 「오늘 밤」 카드 = 달력 22시 지수 일치(19=19 · 91%=91%).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 그대로 두었습니다.

### ⑤ ✅ 검증·배포

- 새 검사 `tools/test_v3219.py` **42검사**(판·소스 15 · ARIA 9 · 스크롤바 4 · 문구 4 · 지켜진 것 10) — **로컬 42/42 · Vercel 42/42 · GitHub Pages 42/42**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · ``test_v3218` 39/39 · `test_v3217` 46/47 · `test_v3216` 40/43 · `test_v3215` 37/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48. 시간대 실패(수정 무관): `test_v3217` F9 · `test_v3216` C1·C2·F8 · `test_v3215` C3·C4 — 09~10시 KST 대낮이라 라이브 「지금 볼 수 있는 것」 `.lb-chip` 0개 → `.lb-empty`로 바뀌어 생긴 기대값 차이. 기존 실패: `test_v3207`(날짜 기대값 2026-12-20) · `test_v3202` · `test_v3194`.`
- 기대값을 옮긴 곳: `test_v3187`~`test_v3218`(APP_PATCH 129 · 캐시 2026-12-21.3 · 표기 v3.219 · README 09시 · 공지 191개 · 공지 제목 3.219) · 문구 9차로 바뀐 줄: ``test_v3216` guide-twilight 91→86(합 715→710) · `test_v3214` calc-help 95→90 · footer-note 107→103(합 806→797) · `test_v3212` guide-twilight 91→86 · fresh-note 64→62(합 1,145→1,138) · `test_v3211` glossary-sub 45→38(합 602→595) · `test_v3209` guide-twilight · `test_v3208` 설명서 머리 · `test_v3218` A4 CSS 주석 표기.`
- `sw.js` **`2026-12-21.3`** · 앱 **`v3.219`**(APP_PATCH 129) · 공지 **191개** · 코드 커밋 **`5ce0840`** · 문서 **`14ea194`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.219` + `2026-12-21.3`** · 핵심 파일 해시 세 곳 동일(``385492293e` app.js · `2af95f5642` styles.css · `9c869d9483` layout-mobile.css · `871f65dbac` layout-desktop.css · `03aefedfe3` views.js · `88a8beeb7f` sw.js · `5bfb7d5575` index.html · `c149724d1e` mobile.html · `3ef422ccd5` desktop.html · `11abdfb7c1` data-notices.js · `0f4e582cb5` night-card.js · `6cef6f7169` news.js · `ae64b64086` space-ui.js · `1a412ba475` learn.js · `c7e889df6b` licenses.js · `7695d06c99` 패럴랙스지도.html`) · 실서버 `test_v3219` **42/42**(Vercel)·**42/42**(Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3219/` — before(v3.218 실서버) ↔ after(v3.219 로컬) 부위 24+24장 + 20화면 보기 40+40장 + 5기기 스윕·대비·레드라이트 실측 JSON 8+8 + `measure_before`·`measure_after`·`measure_vercel`·`measure_pages`. `/workspace/screenshots/v3219_remote/` — `vercel_*` 24장 · `pages_*` 24장 = **48장**.

### 남긴 판단

- **별자리 카드는 `aria-haspopup="dialog"`** — 펼쳐지는 카드가 아니라 상세 대화상자를 여는 카드라 `aria-expanded` 대신 대화상자 있음으로.
- **문구는 숫자·조건·동작을 지키고 설명만** — 9.0° · 0.52° · M42(85′×60′) · M31(178′×63′) · 1시간 55분 · 1시간 30분 · 1000px · 기록당 4장 · 별자리 88 · 89개 · 2026.12.21.
- **스크롤바는 가늘고 어둡게** — 야간 화면 가장자리 눈부심을 줄이고 레드라이트에서는 붉은 막대. 모르는 브라우저에서는 그대로.
- **최종 확인일은 실제로 다시 확인한 날** — 명소 34곳 HTTP 200 · 라이선스 링크 53개 확인 뒤 2026.12.21 로.

## 2026-12-21 07시 대규모 업데이트 (44.70) — 필터 칩 묶음 이름표, 안내 문구 8차 다듬기, 스크롤 머리말 그림자, 데스크톱 레일 높이 정합 — 칩 묶음 8/17 → 17/17 · 문구 10줄 1,186 → 1,113자(6.2%↓) · 머리말 스크롤 그림자 none → 16px 36px -24px · 레일 높이 737 → 735px(아래 802 → 800) — 캐시 `2026-12-21.2` · 검사 39개 — 「v3.218」

07시 대규모 회차(실행 07:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.217 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **필터 칩 묶음 이름표**, **안내 문구 8차 다듬기**, **스크롤 머리말 그림자**, **레일 높이 정합**에서 찾았습니다.

### ① ♿ 필터 칩 묶음 role="group" + 이름표 — 8/17 → 17/17 (9묶음)

- 실측(수정 전 v3.217 실서버, 390): 20화면의 `.chip-row` **17묶음** 가운데 이름표(role=group/tablist + aria-label/labelledby)가 있는 곳 **8** (`#deepRegions` · `#krMapLayers` · `#siteBortles` · `#bdChips` · `#msChips` · `#mpTabs` · `.learn-eras` · `.fb-cats`), 나머지 **9묶음**은 이름이 없었습니다 — 도감 `#typeFilters`(천체 갈래 8개) · `#equipFilters`(장비 5) · `#seasonFilters`(계절 6) · `#conSeason`(별자리 계절) · 달력 `#eventFilters`(7) · 명소 `#siteRegions`(7) · 용어 `#glossGroups`(10) · 뉴스 `#newsChips`(3) · 자료관 `#saChips`(6). 화면 낭독기에서 「전체」 버튼이 어느 묶음의 것인지 이름 없이 읽혔습니다.
- → `index.html` 7곳에 `role="group"` + `aria-label` (천체 갈래 · 장비 · 계절 · 별자리 계절 · 일정 갈래 · 명소 지역 · 용어 갈래), `news.js` `#newsChips`(뉴스 갈래) · `space-ui.js` `#saChips`(자료 갈래) · `.ck-chips`(쿠키 갈래).
- 실측(수정 뒤 로컬·Vercel·Pages): `.chip-row` 이름표 **17/17** · 9묶음 모두 `role=group` + 이름 · 390 도감 `#typeFilters` role=group · aria-label="천체 갈래" · 칩 8개 그대로 · aria-pressed true · 넘침 0 · 콘솔 0.

### ② ✍ 안내 문구 8차 다듬기 — 10줄 1,186 → 1,113자(6.2%↓), 숫자·조건·동작은 그대로

- 달력 지수 안내 178→169 · 오늘 밤 일정 발치 106→102 · 행성표 발치 130→113 · 도감 머리 95→89 · 별자리 연결선 안내 100→91 · 월식 안내 2줄 135→130 · 112→109 · 설명서 「화면 갈아 끼우기」 111→104 · 「기능 찾기」 122→112 · 자료관 머리 97→94. 합계 **1,186 → 1,113자(6.2%↓)**.
- 그대로 둔 것: **0~100 · 16일 · 밤 10시 · 뜨는(↑)·지는(↓) · 달 없음 · 17시 → 새벽 · KASI·IMO·NASA GSFC · 출·남중·몰 · 13만 5천 종 · 대표 52 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88 · Stellarium 현대 IAU 별자리 그림 · J2000 · 2027.02.21 08:13 · 2027.07.19 01:03 · 2027.08.17 16:14 · 2028.07.06 · 2028.12.31 개기월식 · 16:53 UT = 2029.01.01 01:53 KST · 개기 1시간 11분 · #calendar·#guide·#notices · 10,000장 · 「📲 앱으로 설치」(설치할 때만)**.

### ③ 🎨 스크롤 내린 머리말 옅은 그림자 — none → 16px 36px -24px · border-hi · 0.22s

- 실측(수정 전 v3.217 실서버, 1280): 460px 내려도 `.site-header` box-shadow **none** · transition **0s** · 테두리 rgba(255,255,255,0.09) — 스크롤한 본문과 머리말이 같은 평면이었습니다.
- → `styles.css` v3.218: `.site-header { transition: box-shadow .22s cubic-bezier(.22, 1, .36, 1), border-color .22s ease; }` · `.site-header.is-scrolled { border-bottom-color: var(--border-hi); box-shadow: 0 16px 36px -24px rgba(0, 0, 0, .9); }` · `body.red .site-header.is-scrolled` 붉은 테두리 rgba(255, 110, 80, .4) · 모션 줄이기 `transition: none`. `views.js`: scrollY > 8 이면 `.site-header.is-scrolled` 토글(rAF · passive · 맨 위에서 걷음).
- 실측(수정 뒤 로컬·Vercel·Pages): 1280·768·1024 — 맨 위 **none** → 460px **is-scrolled · rgba(0, 0, 0, 0.9) 0px 16px 36px -24px · border rgba(255,255,255,0.18)** → 맨 위 다시 **none** · 전환 **0.22s** · 레드라이트 붉은 테두리 rgba(255,110,80,0.4) · 모션 줄이기 **0.001s(없음)** · 390 모바일 접힘(height 0) 그대로 · 넘침 0 · 콘솔 0.

### ④ 🎨 데스크톱 레일 높이 정합 — 63 → 65px · 아래 802 → 800

- 실측(수정 전 v3.217 실서버, 1280×800): `.app-side` top **65px** 인데 height **737px**(100dvh − 63px) → 아래 **802px** 로 화면(800)을 2px 넘어섰습니다(v3.217 에서 머리말을 63→65px 로 키우며 남은 값).
- → `layout-desktop.css`: `height: calc(100dvh - 65px)` · 실측(뒤): top 65 · height **735px** · bottom **800 = innerHeight** · 넘침 0.

### ⑤ 📅 최종 확인일·명소·게시판

- 명소 34곳 URL HTTP 실측: **정상 200 34/34** · 404 0 · 응답 없음 0 → 교체 없이 유지(첫 검사에서 서산 간월도 1곳이 20초 타임아웃이었으나 재검사 0.87초 200 · 실제 브라우저 HTTP 200 '문화관광' 확인). 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로. 「오늘 밤」 카드 = 달력 22시 지수 일치(22=22 · 91%=91%).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 은 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3218.py` **39검사**(판·소스 14 · 칩 묶음 3 · 머리말·레일 7 · 문구 6 · 지켜진 것 9) — **로컬 39/39 · Vercel 39/39 · GitHub Pages 39/39**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3217` 46/47 · `test_v3216` 40/43 · `test_v3215` 37/39 · `test_v3214` 37/37 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48. 시간대 실패(이번 수정과 무관): `test_v3217` F9 · `test_v3216` C1·C2·F8 · `test_v3215` C3·C4 — 07~08시 KST 박명이라 라이브 하늘 「지금 볼 수 있는 것」(`.lb-chip`)이 빈 안내(`.lb-empty`)로 바뀌어 칩을 세는 기대값이 비었습니다(04시 회차까지는 밤이라 통과, 수정 전 동작 그대로). 기존 실패: `test_v3207`(달력 「오늘」 기대값 2026-12-20 고정) · `test_v3202`(v3.215에서 지운 `.check-inline padding-block` 우회 문구) · `test_v3194`(이전 회차에 바뀐 A7 문구).
- 기대값을 옮긴 곳: `test_v3187`~`test_v3217`(APP_PATCH 128 · 캐시 2026-12-21.2 · 표기 v3.218 · README 07시 · 공지 190개 · 공지 제목 3.218) · 문구 8차로 바뀐 줄: `test_v3217` skc-hint 178→169(합 1,391→1,382) · `test_v3214` skc-hint 815→806 · `test_v3215` planet-foot·catalog-sub·find-tip-1/2 1,098→1,058 · `test_v3212` 1,172→1,145 · `test_v3210` F1 합 1,174→1,141 · new9 4줄 · `test_v3211` 합 612→602 · archive-sub·find-tip.
- `sw.js` **`2026-12-21.2`** · 앱 **`v3.218`**(APP_PATCH 128) · 공지 **190개** · 코드 커밋 **`1ccc5e2`** · 문서 **`0403644`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.218` + `2026-12-21.2`** · 핵심 파일 해시 세 곳 동일(`510b455515` app.js · `17e05700b0` styles.css · `9c869d9483` layout-mobile.css · `871f65dbac` layout-desktop.css · `03aefedfe3` views.js · `deaf9aaada` sw.js · `f70fc4e142` index.html · `2a35962090` mobile.html · `becedee11a` desktop.html · `e87b8cff31` data-notices.js · `0f4e582cb5` night-card.js · `6cef6f7169` news.js · `33ee5c8d56` space-ui.js · `23800bf5bb` 패럴랙스지도.html) · 실서버 `test_v3218` **39/39**(Vercel)·**39/39**(Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3218/` — before(v3.217 실서버) ↔ after(v3.218 로컬) 24+24장 + 20화면 보기 `before_view_*`·`after_view_*` 40+40장 + `measure_local`·`measure_remote`·`measure2_before`·`measure2_after`·`measure2_vercel`·`measure2_pages` + 5기기 스윕 `before_part_d0~d4`·`after_part_d0~d4`·대비 `before/after_part_c390`·`c1280`·레드라이트 `before/after_part_red` 실측 JSON. `/workspace/screenshots/v3218_remote/` — `vercel_*` 26장 · `pages_*` 26장 = **52장**(scrolled_header_1280 · catalog_chips_390 포함).

### 남긴 판단

- **필터 칩 묶음은 role=group + 짧은 이름** — 이미 이름표가 있던 게시판 분류·관측 대상으로 거르기와 같은 결로 맞췄습니다.
- **문구는 숫자·조건·동작을 지키고 설명만** — 0~100 · 16일 · 밤 10시 · 17시 → 새벽 · 2027.02.21 08:13 · 16:53 UT = 2029.01.01 01:53 KST · 10,000장.
- **머리말 그림자는 스크롤이 8px 을 넘을 때만** — 맨 위에서 걷고, 레드라이트에서는 붉은 테두리로 바꾸며, 모션 줄이기면 전환을 끕니다. 모바일 판은 머리말이 접혀 있어 영향이 없습니다.
- **서산 간월도** — 첫 HTTP 검사에서 20초 타임아웃 1건이었으나 재검사 200(0.87초) · 브라우저 HTTP 200 확인으로 교체하지 않았습니다.

## 2026-12-21 04시 대규모 업데이트 (44.69) — 머리말·남은 버튼 44px, 장비 탭 ARIA 연결, 숫자 정렬·목록 페이드, 안내 문구 7차 다듬기 — 머리말 6·12·12 → 0 · 본문 남은 버튼 29·29·34·43·40 → 0 · 장비 탭 ARIA 0/4 → 4/4 · 숫자 정렬 13 → 0 · 문구 10줄 1,463 → 1,391자(4.9%↓) — 캐시 `2026-12-21.1` · 검사 47개 — 「v3.217」

04시 대규모 회차(실행 04:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.216 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **머리말·남은 버튼 44px**, **장비 단계 탭 ARIA**, **숫자 정렬·목록 페이드**, **안내 문구 7차 다듬기**에서 찾았습니다.

### ① 🖱 머리말 상단 바·본문 남은 버튼 44px — 머리말 768 6 · 1024 12 · 1280 12 → 0 · 본문 360 29 · 390 29 · 768 34 · 1024 43 · 1280 40 → 0

- 실측(수정 전 v3.216 실서버): **머리말** 768 **6개**(brand 34 · 딥스카이 28×36 · 레드·공유·모바일·더보기 39) · 1024·1280 **12개**(brand 34 · nav-link 40 · A−/A+ 36×36 · 딥스카이 112×36 · 레드·공유 73×37 · 모바일 84×36 · 더보기 85×37). **본문**은 44px 미만 버튼이 360 **29** · 390 **29** · 768 **34** · 1024 **43** · 1280 **40**개 — `.btn` 40~42(내 위치·기록 저장·＋ 사진 올리기·센서로 하늘 비추기) · `.mini-btn` 30~32(플랜 인쇄 · PDF) · `.lu-fonts button` 30(학습관 글자 작게·보통·크게) · `.lc-close` 34~36 · `.lc-name` 30 · `.tm-chip` 30 · `.iv-item` 29 · `button.src-link` 30(출처·라이선스 전체) · 짧은 `.chip` 38폭(봄·달) · `.sens-btn` 38폭 · `.link-btn` 37폭(접기).
- → `styles.css`: `.brand { min-height: 44px; }` · `.nav-link { display: inline-flex; align-items: center; min-height: 44px; }` · `.icon-btn { min-height: 44px; min-width: 44px; justify-content: center; }` · `.btn { min-height: 44px; }` · `.mini-btn { min-height: 44px; }` · `.chip { min-width: 44px; }` · `.lu-fonts button { min-height: 44px; min-width: 44px; }` · `.lc-close { min-height: 44px; }` · `.live-center-card .lc-name { min-height: 44px; min-width: 44px; }` · `.tm-chip { min-height: 44px; min-width: 44px; }` · `.live-inview .iv-item { display: inline-flex; align-items: center; min-height: 44px; }` · `button.src-link { min-height: 44px; }` · `.sens-btn { min-width: 44px; }` · `.link-btn { min-width: 44px; }`. `layout-desktop.css`: `#btnGeo` 42 → 44. `layout-mobile.css`: `.lc-close` 36 → 44 · `#btnPrintPlan` 30 → 44. 글꼴·색·글자 크기는 그대로.
- 실측(수정 뒤 로컬·Vercel·Pages): 머리말 360·390·768·1024·1280 **0 / 0 / 0 / 0 / 0** (768 아이콘만 남는 버튼도 44×44) · 본문 남은 버튼 **0 / 0 / 0 / 0 / 0** · 390 대표 값 `.btn` 364×44 · `#btnPrintPlan` 96×44 · `.lu-fonts button` 44×44 · `.lc-close` 364×44 · `.lc-name` 44×44 · `.sens-btn` 49.3×44 · 1280 `.brand` 228×44 · `.nav-link` 73×44 · `.icon-btn` 44×44 · `.btn` 306×44 · `#btnGeo` 86×44 · `.tm-chip` 65×44 · `.iv-item` 77×44 · 넘침 0 · 콘솔 0.

### ② ♿ 장비 단계 탭 ARIA 연결 — #tierTabs aria-label · .tier-tab 4/4 aria-controls · #tonightTargets role=tabpanel · aria-controls 0/4 → 4/4

- 실측(수정 전 v3.216 실서버, 390): `#tierTabs` role=tablist **aria-label 없음** · `.tier-tab` 4개 모두 **id 없음 · aria-controls 없음**(role=tab · aria-selected · roving tabindex · ←/→ 키는 있었음) · `#tonightTargets` **role 없음 · aria-labelledby 없음**.
- → `index.html`: `<div class="tier-tabs" id="tierTabs" role="tablist" aria-label="장비 단계">` · `<div class="target-list" id="tonightTargets" role="tabpanel" aria-labelledby="tierTab-1">`. `app.js` `renderTargets()`: `.tier-tab` 에 `id="tierTab-N"` · `aria-controls="tonightTargets"` 추가, 추천을 그릴 때 `#tonightTargets` 의 `aria-labelledby` 를 지금 탭(`tierTab-…`)으로 갱신.
- 실측(수정 뒤 로컬·Vercel·Pages): 탭 **4/4** `id=tierTab-1~4` · `aria-controls="tonightTargets"` · tablist `aria-label="장비 단계"` · `#tonightTargets` **role=tabpanel · aria-labelledby="tierTab-1"** · 「쌍안경」 클릭 → `tierTab-2` 만 aria-selected true · `aria-labelledby="tierTab-2"` · → 키로 `tierTab-3` 이동 → `aria-selected true` · `aria-labelledby="tierTab-3"` · 기존 탭 연결 유지(학습관 4/4 · 계산기 4/4 · 마이페이지 3/3 · 도감 4/4) · 넘침 0 · 콘솔 0.

### ③ 🎨 숫자 정렬(tabular-nums)·목록 페이드 — 날짜·시각·점수 칸 폭 고정 · 장비 단계·마이페이지 탭 전환에 0.22s 페이드

- 실측(수정 전 v3.216 실서버, 390): 숫자를 품은데 `font-variant-numeric` 이 normal 인 클래스 **13종** — `.sa-meta` **200곳**(우주 자료관 200장의 날짜 「태양 · 2016.09.15」) · `.lq-btn.lq-time`(라이브 🕒 04:23 — 분이 바뀔 때 폭이 흔들림) · `.cat-tab`(천체 도감 13만 5천 종 · 별자리 88) · `.cat2-badge`(전체 135,772종) · `.lu-num` 5 · `.lu-badge` 4 · `.bortle-chip` 4 · 짧은 칩·버튼 몇 곳. 목록 전환: 「장비 단계」 탭을 바꾸면 `#tonightTargets` 자식들 animation **none 0s**, 마이페이지 탭을 바꾸면 `#mpList` 자식들 animation **none 0s**.
- → `styles.css` + `layout-mobile.css`·`layout-desktop.css`(뒤에 로드되는 `font:` 단축 뒤에서도 유지): `.sa-meta · .lu-num · .lu-badge · .lq-btn · .live-quick .lq-btn · .cat-tab · .cat2-badge · .bortle-chip · .chip · .iv-item · .tm-chip · .src-link · .lc-name · .btn · .mini-btn · .lu-fonts button · .krl-item · .skc-day · .top3-item · .hour-obj · .target-item · .sa-card b · .ex-preview-range { font-variant-numeric: tabular-nums; }`. `#tonightTargets > *, #mpList > * { animation: fadeUp .22s cubic-bezier(.22, 1, .36, 1) backwards; }` · `@media (prefers-reduced-motion: reduce)` 에서 `animation: none !important`.
- 실측(수정 뒤 로컬·Vercel·Pages): non-tabular 숫자 클래스 **13 → 0**(남은 것은 본문 문장·제목 글자뿐) · `.sa-meta`·`.lq-time`·`.cat-tab`·`.cat2-badge`·`.lu-num`·`.lu-badge`·`.bortle-chip`·`.target-item`·`.hour-obj`·`.btn`·`.skc-day` **모두 tabular-nums** · 장비 단계 전환 → `#tonightTargets > *` **fadeUp 0.22s** · 마이페이지 탭 전환 → `#mpList > *` **fadeUp 0.22s** · 모션 줄이기에서 **animationName none** · 넘침 0 · 콘솔 0.

### ④ ✍ 안내 문구 7차 다듬기 — 10줄 1,463 → 1,391자(4.9%↓), 숫자·조건·동작은 그대로

- 달력 지수 안내 186→178 · 명소 지도 발치 117→109 · 명소 주의문 111→105 · 자료관 발치 198→194 · 뉴스 발치 172→167 · 설명서 라이선스 안내 106→99 · 도감 출처 203→198 · 설명서 「별자리 통째로 숨기기」 118→108 · 설명서 「동양 성좌에도 그림」 139→129 · 설명서 「낮·박명에는 밤하늘 기준 안내」 113→104. 합계 **1,463 → 1,391자(4.9%↓)**.
- 그대로 둔 것: **0~100 · 16일 · 밤 10시 · 뜨는(↑)·지는(↓) · 달 없음 · 2026.12.21 · 60점 이상 · 관측 좋음 · OpenNGC (CC BY-SA 4.0) · HYG Database v4.1 (CC BY-SA 2.5) · NASA/IPAC · Free Art License 1.3 · GPL-2.0-or-later · Spaceflight News API · Google 번역 · 기사 저작권은 각 언론사 · KARI는 KOGL 제1유형(출처 표시) · CC BY / CC BY-SA · NASA·ESA·ESO·JAXA·KARI·SpaceX · 비상업적 학습·포트폴리오 목적 · IAU 88별자리 · 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 · 312성좌 · 18:49 · 전천 지도**.

### ⑤ 📅 최종 확인일·명소·게시판

- 명소 34곳 URL HTTP 실측: **정상 200 33/34** · 404 0. 1곳(합천 황매산 `http://www.hc.go.kr/hwangmaesan.web`)은 서버 점검 환경에서 25~30초 타임아웃이었으나 **실제 브라우저(Chrome · Windows · KR)로 열어 공식 페이지가 정상 로드되는 것 확인**(「황매산숲속야영장·잣나무숲야영장 동절기 휴장안내」 팝업 포함) → 실제 사용자에게 열리는 공식 홈페이지라 그대로 유지. 「일정 최종 확인일」·「정보 최종 확인일」 **2026.12.21** 그대로(다음 일정 12/22 동지·작은곰자리 유성우 · 12/24 보름달). 「오늘 밤」 카드 = 달력 22시 지수 일치.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 은 그대로 두었습니다.

### ⑥ ✅ 검증·배포

- 새 검사 `tools/test_v3217.py` **47검사**(판·소스 15 · 머리말·본문 44px 9 · 장비 탭 ARIA 4 · 숫자 정렬·목록 페이드 4 · 문구 6 · 지켜진 것 9) — **로컬 47/47 · Vercel 47/47 · GitHub Pages 47/47**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3216` 43/43 · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 39/39. 기존 실패(이번 수정과 무관): `test_v3207` 41통과·4실패(달력 「오늘」 기대값 2026-12-20 고정 — KST 날짜가 2026-12-21로 넘어감, v3.216 때와 같음) · `test_v3202` 43/44(v3.215에서 지운 `.check-inline padding-block` 우회 문구를 찾는 오래된 기대값) · `test_v3194` 37/38(A7의 「맨 위 📘 패럴랙스 사용 설명서」 문구가 이전 회차에 바뀜 — 수정 전 파일에도 없음).
- 기대값을 옮긴 곳: `test_v3187`~`test_v3216`(APP_PATCH 127 · 캐시 2026-12-21.1 · 표기 v3.217 · README 04시 · 공지 189개 · 첫 공지 3.217) · `test_v3216` A3/A4(A3 `.chip` min-width 44 · A4 `.sens-btn` min-width 44, CSS 주석 표기 유지) · `test_v3212` D2(1280 라이브 패널 top 295→297) · `test_v3210` A3/B(두 줄 머리말 102→113px · 한 줄 63→65px · 레일 top 113px · scroll-padding 135/86px) · `test_v3210`·`v3209`·`v3211`·`v3213`·`v3214`·`v3215`(문구 7차로 바뀐 줄·글자 수 합 — v3210 1,191→1,174 · v3213 695→688 · v3215 1,132→1,098 · v3214 829→815 · v3211 618→612).
- `sw.js` **`2026-12-21.1`** · 앱 **`v3.217`**(APP_PATCH 127) · 공지 **189개** · 코드 커밋 **`6b7ff56`** · 문서 **`9821d86`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.217` + `2026-12-21.1`** · 핵심 파일 해시 세 곳 동일(`0879ea2e8c` app.js · `ae1cc91d56` styles.css · `fe25271cff` layout-mobile.css · `554cbacdf6` layout-desktop.css · `0183b7feb9` views.js · `c4561c632c` sw.js · `7f90484688` index.html · `b63d0c96fb` mobile.html · `803a02e1c2` desktop.html · `3b42b28793` data-notices.js · `a6426d3d8e` night-card.js · `f36d053c47` news.js · `f1a830fbe8` space-ui.js · `270cee849f` 패럴랙스지도.html) · 실서버 `test_v3217` **47/47**(Vercel)·**47/47**(Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3217/` — before(v3.216 실서버) ↔ after(v3.217 로컬) 24+24장 + `measure_before.json`·`measure_after.json` + 5기기 스윕(`before_part_d0~d4`·`after_part_d0~d4`)·대비(`c390`/`c1280`)·레드라이트(`red`) 실측 JSON. `/workspace/screenshots/v3217_remote/` — `vercel_*` 24장 · `pages_*` 24장 = **48장** (today_390 · learn_font_390 · sites_foot_390 · calendar_hint_390 · live_tools_390 · header_768/1024/1280 · today_1280 · live_tools_1280 · live_close_1280 · sites_foot_1280 등).

### 남긴 판단

- **머리말·남은 버튼 44px** — 머리말은 44px 높이 버튼으로 키우며 두 줄 머리말이 102→113px, 한 줄이 63→65px 로 커져 `layout-desktop.css` 의 레일 top(113px)·scroll-padding(135/86px) 도 함께 맞췄습니다. 글꼴·색·좌우 폭은 그대로입니다.
- **그대로 둔 것** — 시스템 규칙이 있는 것: 입력칸 안 「지금」 버튼(`.field-time .mini-btn` 30~32px, 44px 입력칸 안) · 명소 지도 마커(`g` 26~41px, 지도 좌표계) · 문장 속 글자 링크(`a.src-link`·클래스 없는 `<a>` 30px) · 점선 낱말 `.term`(19px) · 체크 상자 15·17px · 달력 날짜 칸 `.skc-day`(폭 40px, 7열) · 슬라이더(range) · 라이브 HUD 칩 `.live-chip`/`.live-deep-chip` 30px · `.cc-sc` 24×32 · `.lf-tick` 32×32 · 문장 속 버튼 `.inline-link` 21px.
- **장비 단계 탭도 aria-controls · role=tabpanel · aria-labelledby 로 이름을 맞춤** — 추천을 다시 그릴 때마다 `aria-labelledby` 가 지금 탭을 가리킵니다.
- **숫자 정렬은 layout css 에서도 다시 선언** — `layout-mobile.css`·`layout-desktop.css` 의 `font:` 단축이 tabular-nums 를 normal 로 되돌리던 것을 막기 위해 두 파일 끝에도 같은 규칙을 둡니다. 목록 페이드는 모션 줄이기에서 꺼집니다.
- **문구는 숫자·조건·동작을 지키고 설명만** — 0~100 · 16일 · 밤 10시 · 60점 이상 · 2026.12.21 · 라이선스 4종 · 18:49 · 88별자리 · 28수 · 312성좌.
- **합천 황매산** — 서버 점검 환경에서만 타임아웃(33/34)이고 실제 브라우저에서는 공식 페이지(`hc.go.kr/hwangmaesan.web`)가 정상 로드되어 교체하지 않았습니다.
## 2026-12-21 01시 대규모 업데이트 (44.68) — 필터·탭 칩 44px, 라이브·오늘 밤·명소 도구 44px, 탭–패널 ARIA 연결, 안내 문구 6차 다듬기 — 칩 40·30~34 → 44px(69개) · 도구 30~40 → 44px(32개) · 탭 aria-controls 0/11 → 11/11 · 문구 10줄 772 → 715자(7.4%↓) — 캐시 `2026-12-21.0` · 검사 43개 — 「v3.216」

01시 대규모 회차(실행 01:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.215 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 었습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **필터·탭 칩 44px**, **라이브 하늘·오늘 밤·명소 도구 44px**, **탭–패널 ARIA 연결**, **안내 문구 6차 다듬기**에서 찾았습니다.

### ① 🖱 필터·탭 칩 `.chip` 44px — 모바일 40px · 태블릿·데스크톱 30~34px → 44px · 8화면 69개 전부 44px

- 실측(수정 전 v3.215 실서버): 도감·달력·명소·용어사전·게시판·마이페이지·학습관·뉴스 8화면의 보이는 `.chip` **69개**가 **390 40px** · **1280 32px**(명소 「오늘 밤/내일 밤」 `.krmap-nights .chip` **30px** · 라이브 찾기 추천 칩 `.lf-chips .chip` **28px**). 이웃 입력칸·탭(44px)보다 낮아 손끝 기준에 못 미쳤습니다.
- → `styles.css`: `.chip { min-height: 44px; padding: 6px 13px; }` · `@media (max-width: 820px) .chip` 38 → 44px · `@media (max-width: 768px), (pointer: coarse)` 판에 `.chip { min-height: 44px; }` 추가 · `.krmap-nights .chip` 30 → 44px · `.lf-chips .chip` 28 → 44px(좌우 여백 0 11px). `layout-mobile.css`: `html[data-layout="mobile"] .chip` 34 → 44px(끝의 손끝 판 40 → 44px). 글꼴·색·좌우 여백은 그대로입니다.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **69/69 = 44px** · 1280 **69/69 = 44px** · 명소 「오늘 밤/내일 밤」 44px · 레드라이트 390 칩 44px(도감 19 · 명소 17) · 「성운」 칩 위쪽 가장자리를 눌러도 aria-pressed true · 넘침 0 · 콘솔 0.

### ② 🎨 라이브 하늘·오늘 밤·명소 도구 44px — .lq-btn · .lb-chip · .sens-btn · .live-zbtn(1280) · .hour-obj · .krl-item · .kr-top

- 실측(수정 전 v3.215 실서버, 390 · 1280): 라이브 빠른 버튼 `.lq-btn` **390 40 · 1280 36** · 「지금 볼 수 있는 것」 `.lb-chip` **390 34 · 1280 36** · 센서 민감도 `.sens-btn` **390 30 · 1280 36** · 라이브 도구 `.live-zbtn` **1280 40**(390은 44) · 「오늘 밤」 시간별 천체 `.hour-obj` **30 · 30** · 명소 지도 목록 `.krl-item` **38 · 38** · 「가장 맑은 곳」 `.kr-top` **32 · 32**.
- → `styles.css`: `.live-quick .lq-btn` 36 → 44px · `.lb-chip` 36 → 44px(420 아래 34 → 44px) · `.sens-btn` 30 → 44px · `.live-zbtn` 40×40 → 44×44 · `.hour-obj` 30 → 44px · `.krl-item` 38 → 44px · `.kr-top` 32 → 44px(각 `max-width` 판 오버라이드도 44px). `layout-mobile.css`: `#live .live-quick .lq-btn` 38·32·42·40 → 44px.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 `.lq-btn` **4/4 44px** · `.lb-chip` **4/4 44px** · `.sens-btn` **3/3 44px** · `.live-zbtn` **6/6 44×44** · `.hour-obj` **9/9 44px** · `.krl-item` **17/17 44px** · `.kr-top` **3/3 44px** · 1280 모두 44px · 360 `.lq-btn` 4/4 44px(한 줄 유지) · 넘침 0 · 콘솔 0. 그대로 둔 것: 라이브 HUD 칩 `.live-deep-chip`·`.live-chip` 30px, 시간별 지수 칸 `.cc-sc` 24×32, `.lf-tick` 32×32.

### ③ ♿ 탭–패널 ARIA 연결 — .learn-tab 4 · .lab-tab 4 · [data-mp-tab] 3 · aria-controls 0/11 → 11/11

- 실측(수정 전 v3.215 실서버, 390): 학습관 `.learn-tab` 4개 `aria-controls` **0/4** · `.learn-panel` `aria-labelledby` **0/4** · 계산기 `.lab-tab` 4개 `aria-controls` **0/4** · `#tab-*` 패널 `role="tabpanel"` **0/4** · 마이페이지 `[data-mp-tab]` 3개 `aria-controls` **0/3**.
- → `index.html`: `.learn-tab` 4개에 `id="learnTab-…"` · `aria-controls="learnCurriculum·learnQna·learnHistory·learnLab"` → 패널 4개에 `aria-labelledby`. `.lab-tab` 4개에 `id="labTab-…"` · `aria-controls="tab-exposure·optics·magnitude·fov"` → 패널 4개에 `role="tabpanel"` · `aria-labelledby`(표시는 지금처럼 `.is-active`). `[data-mp-tab]` 3개에 `id="mpTab-posts·photos·comments"` · `aria-controls="mpList"` → `#mpList` 에 `role="tabpanel"` · `aria-labelledby="mpTab-posts"`(초기) · `mypage.js` `tabHtml()` 이 탭을 바꿀 때마다 `aria-labelledby` 를 지금 탭 id 로 갱신.
- 실측(수정 뒤 로컬·Vercel·Pages): 학습관 탭 **4/4** → 패널 **4/4** `role=tabpanel`·`aria-labelledby` · 계산기 탭 **4/4** → 패널 **4/4** `role=tabpanel`·`aria-labelledby` · 마이페이지 탭 **3/3** → `mpList` `role=tabpanel`·`aria-labelledby="mpTab-posts"`. 「Q&A」 탭 클릭 → `aria-selected true` · `#learnQna` 열림 · `#learnCurriculum` 닫힘 · 「망원경 광학」 클릭 → `#tab-optics` 하나만 `is-active` · → 키로 `#labTab-magnitude` 이동·그 패널만 열림 · 「내 사진」 탭 클릭 → `aria-labelledby="mpTab-photos"` · 넘침 0 · 콘솔 0.

### ④ ✍ 안내 문구 6차 다듬기 — 10줄 772 → 715자(7.4%↓), 숫자·조건·동작은 그대로

- 전천 지도 머리 `머리 위 하늘 전체를 한 장에…` 73→68 · 게시판 머리 `관측 후기·장비·질문을 나눕니다…금지.` 63→56 · 뉴스 머리 `기사를 누르면 요약·원문 링크가 열리고 오프라인에도 남습니다.` 70→62 · 가이드 박명 발치 `…(서울 · 위도에 따라 다름). 출발은 「일몰 + 1시간 30분(여름엔 2시간)」 기준.` 97→91 · 가이드 고도 발치 `…남쪽이면 뜨지 않고…` 94→86 · 가이드 적층 안내 `…1/√N로 줄어 30장이면 약 5.5배…` 92→88 · 적위 한계 「한국에서 뜨지 않습니다 … 못 봅니다.」 72→68 · 마이페이지 「내가 남긴 것」 빈 안내 `…내 계정에서는 보입니다.` 72→68 · 마이페이지 머리 `…내가 쓴 글·사진·댓글.` 69→64 · 오늘 밤 추천 눈금 `「남 58°」= 방위·고도 · 막대 = 고도 20° 이상 보이는 시간… · 흰 줄 = 지금` 70→64. 합계 **772 → 715자(7.4%↓)**.
- 그대로 둔 것: **고도·방위·출몰 시각 · 👍 공감·댓글 · 주소·전화번호 · 1시간 55분 · 1시간 30분 · 여름엔 2시간 · 90° − |위도 − 적위| · 지평선 위 10° · 20~100장 · Sequator·DeepSkyStacker · 1/√N · 30장 · 5.5배 · 33.3°N · −62.7° · ⏳ 검토 대기 중 · 관측·퀴즈 기록 · 고도 20° 이상 · 지평선 위**.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.21 — 명소 34곳 정상 200 34/34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 HTTP 실측): **정상 200 34/34** · 404 0 · 응답 없음 0 → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.21** 로 최신화(12/21 KST — 12/22 동지·작은곰자리 유성우, 12/24 보름달이 다음 일정). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지(지수 일치 확인).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행 은 그대로 두었습니다.

### ⑥ 🔍 전수 점검 · ✅ 검증·배포

- 수정 전 v3.215 실서버 20화면 × 5기기 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** → 수정 뒤 로컬 전수 같은 수(남는 tiny 는 예전과 같은 점선 낱말·체크 상자·문장 속 버튼) · 대비 AA 미달 0 → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 새 검사 `tools/test_v3216.py` **43검사**(판·소스 14 · 칩 44px 4 · 도구 44px 3 · 탭 ARIA 7 · 문구 5 · 지켜진 것 8) — **로컬 43/43 · Vercel 43/43 · GitHub Pages 43/43**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3215` 39/39 · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33. 기존 실패(이번 수정과 무관): `test_v3207` 41통과·4실패(달력 「오늘」 기대값 2026-12-20 고정 — KST 날짜가 2026-12-21로 넘어감, v3.215 때와 같음) · `test_v3202` 43/44(v3.215에서 지운 `.check-inline padding-block` 우회 문구를 찾는 오래된 기대값) · `test_v3189` 34/35(v3.212에서 바뀐 시간대별 발치 예시 문장을 찾는 오래된 기대값). 기대값을 옮긴 곳: `test_v3187`~`test_v3215`(APP_PATCH 126 · 캐시 2026-12-21.0 · 표기 v3.216 · README 첫 절 01시 · 공지 188개 · 첫 공지 3.216 · 최종 확인일 2026.12.21) · `test_v3208`·`test_v3210`·`test_v3212`·`test_v3213`(문구) · `test_v3209`(마이페이지 머리·박명 발치) · `test_v3187`·`test_v3189`(추천 눈금) · `test_v3212` 글자 수 합 1,172 · `test_v3213` 695 · `test_v3210` 1,191.
- `sw.js` **`2026-12-21.0`** · 앱 **`v3.216`** (APP_PATCH 126) · 공지 **188개** · 코드 커밋 `b3b5ce5` · 문서 `ee5a2ad`.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.216` + `2026-12-21.0`** · 핵심 파일 해시 세 곳 동일(`3bccdc76af` app.js · `b4e6675fee` styles.css · `ee2c42bb49` layout-mobile.css · `0699532190` views.js · `62fe1aa6b7` sw.js · `845d3d22b4` index.html · `6a121f038f` mobile.html · `d7d8262aba` desktop.html · `42a14f2fb4` data-notices.js · `0f4e582cb5` night-card.js · `f7dff1f3bc` 패럴랙스지도.html`) · 실서버 `test_v3216` **43/43**(Vercel) · **43/43**(GitHub Pages).
- 스크린샷 `/workspace/screenshots/v3216/` — before(v3.215 실서버) ↔ after(v3.216 로컬) + `measure_before.json`·`measure_after.json`·`before/after_part_d0~d4`·`before/after_part_c390/c1280/red`·`before/after_{today,catalog,calendar,sites,live,live_tools,guide,skymap,news,mypage,board...}_390`·`_360`·`_1280`. `/workspace/screenshots/v3216_remote/` — `vercel_*` · `pages_*`.

### 남긴 판단

- **칩은 44px** — 이웃 입력칸·탭(44px)과 같은 높이로 고르고, 모바일 40 → 44 · 데스크톱 30~34 → 44px. 글꼴·좌우 여백은 그대로라 칩 줄의 모양은 유지됩니다.
- **라이브 하늘·오늘 밤·명소 도구도 44px** — 빠른 버튼(⚙ 조작·🕒 시각·🧭 나침반·추적) · 「지금 볼 수 있는 것」 · 센서 민감도 · 라이브 도구 · 시간별 천체 · 명소 목록 · 「가장 맑은 곳」. 라이브 HUD 칩(30px)·시간별 지수 칸(24×32)·`.lf-tick`(32×32)은 자리 제약으로 그대로.
- **탭과 패널은 aria-controls · role=tabpanel · aria-labelledby 로 이름을 맞춤** — 마이페이지는 탭이 바뀔 때 `aria-labelledby` 도 같이 바뀝니다.
- **문구는 숫자·조건·동작을 지키고 설명만** — 1시간 55분 · 1시간 30분 · 2시간 · 10° · 20~100장 · 30장 · 5.5배 · 33.3°N · −62.7° · 20°.
- 함께 살폈지만 그대로 둔 것: 게시판 시드 글(관리자 직접 관리) · 점선 낱말(.term)·체크 상자 크기 15·17px·문장 속 버튼(레드라이트 모드 21px) · 라이브 HUD 칩 30px · 11px 아래 글자(10.24px 바닥) · .cc-sc 24×32.

## 2026-12-20 23시 대규모 업데이트 (44.67) — 체크 줄 44px, 센서·칩 aria-pressed, 요약 카드 낭독 알림 정리, 안내 문구 5차 다듬기 — 체크 줄 30·33 → 44px · aria-pressed 0/3·0/4 → 3/3·4/4 · 분 단위 시계 낭독 0 · 날짜 바꿀 때만 1번 · 문구 10줄 1,207 → 1,132자(6.2%↓) — 캐시 `2026-12-20.10` · 검사 39개 — 「v3.215」

23시 대규모 회차(실행 23:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.214 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **체크 줄 44px**, **센서·칩 aria-pressed**, **요약 카드 낭독 알림**, **안내 문구 5차 다듬기**에서 찾았습니다.

### ① 🖱 체크 줄 44px — 필터 체크(.check-inline 30px) · 관측 준비 체크리스트(22줄 33px) → 44px (손끝 기준 · 이웃 44px 칩과 같은 높이)

- 실측(수정 전 v3.214 실서버, 390·1280): 달력 「지난 일정 숨기기」·도감 「오늘 밤 지평선 위에 뜨는 것만」·명소 「예약 없이 가는 곳만」 `.check-inline` **3곳 모두 30px** · 준비 · 기록 체크리스트 `.check-item` **22줄 중 21줄 33px**(한 줄만 두 줄 44px) · 44px 미만 체크 줄 **390 24개 · 1280 25개**.
- → `styles.css` v3.215: `.check-inline { … min-height: 44px; }`(v3.202 의 padding-block·음수 margin 우회 제거) · `.check-item { align-items: center; min-height: 44px; padding: 6px 0; }` · `.check-item input { margin-top: 0; }`(상자 17px 그대로, 줄 가운데 정렬). 레드라이트는 색 변경 없음.
- 실측(수정 뒤 로컬·Vercel·Pages): 390·1280 `.check-inline` **3/3 = 44px** · `.check-item` **22/22 = 44px** · 44 미만 **0** · 라벨 위쪽 가장자리를 눌러도 체크가 바뀜 · `#hidePast.labels` 1개 · 레드라이트 44px · 넘침 0 · 콘솔 0.

### ② ♿ 센서 민감도(`.sens-btn`) · 「지금 볼 수 있는 것」(`.lb-chip`) aria-pressed — 0/3 · 0/4 → 3/3 · 4/4

- 실측(수정 전 v3.214 실서버, 390 라이브 하늘): `.sens-btn` 3개(민감·보통·부드럽게) `aria-pressed` **null**(`is-on` 만 보통에) · 「지금 볼 수 있는 것」 `.lb-chip` 4개 모두 **null**(누른 칩만 `is-on`).
- → `index.html`: `.sens-btn` 초기 `aria-pressed="false/true/false"`. `app.js`: 민감도 클릭 때 세 버튼 모두 `aria-pressed` 동기화 · `.lb-chip` 을 그릴 때 `aria-pressed` (`cur === p.id`) · 클릭 때 누른 칩 true, 나머지 false.
- 실측(수정 뒤 로컬·Vercel·Pages): 초기 센서 **3/3** (보통만 true) → 「부드럽게」 클릭 → **부드럽게 true · 나머지 false** · 칩 **4/4 aria-pressed** → 둘째 칩 클릭 → **누른 칩 true · 나머지 false** · 모두 `is-on` 클래스와 일치 · 넘침 0 · 콘솔 0.

### ③ 📢 「오늘 밤」 요약 카드 낭독 알림 — 카드 전체 `aria-live` 가 분 단위 시계까지 알리던 것 → 사용자가 밤(날짜·시각·관측지)을 바꿀 때만 한 줄

- 실측(수정 전 v3.214 실서버, 390): `#heroSummary aria-live="polite"` — 65초 그대로 두면 시계가 23:20→23:21 로 바뀌며 **live 영역 안 변이 25회(시계 글자 1회)** · 「이번 주말」 클릭 75회. 화면 낭독기에는 분마다 바뀐 시계가 다시 읽힙니다.
- → `index.html`: `#heroSummary` 의 `aria-live` 제거 · 1×1 `.sr-only` **`#heroLive`(role=status · aria-live=polite · aria-atomic=true)** 추가 · `#heroScoreBasis` 의 polite 유지. `app.js` `renderHero`: 밤 키(날짜·고른 시각·타임랩스 분·관측지 좌표)가 바뀔 때만 「12월 20일 (일) 22:00 기준 · 서울 · 관측 지수 42점 보통」 한 줄 기록(재생 중·첫 그리기는 조용히).
- 실측(수정 뒤 로컬·Vercel·Pages): `#heroSummary` aria-live **null** · `#heroLive` **1×1 · clipPath inset(50%) · role=status · polite · atomic · 빈 글자** · 65초 그대로 두면 시계 표시는 **2회 바뀌지만 `#heroLive` 변이 0** · 「이번 주말」 클릭 → **1회 알림 「12월 20일 (일) 22:00 기준 · 서울 · 관측 지수 42점 보통」** · 시각 칸 21:00 → **2회째 「… 21:00 기준 …」** · 넘침 0 · 콘솔 0.

### ④ ✍ 안내 문구 5차 다듬기 — 10줄 1,207 → 1,132자(6.2%↓), 숫자·조건·동작은 그대로

- 행성 표 발치 `출 = 뜨는 시각…` 139→130 · 도감 머리 `검색창 하나로 13만 5천 종…` 101→95 · 전국 지도 발치 `관측 지수(0~100점)는…` 118→117 · 내가 찍은 하늘 `📌 사진은 올릴 때 1280px·JPEG로 줄어…` 88→83 · 설명서 기능 찾기 팁 1 `🧩 비슷한 화면은 위쪽 탭으로…` 120→112 · 기능 찾기 팁 2 `🔎☰ 더보기 맨 위 「기능 찾기」…` 132→123 · 설명서 낮·박명 안내 155→145 · 설명서 별자리 그림 178→158 · 라이브 하늘 머리 `이 자리 하늘을 실제 방위·고도로…` 66→63 · 설명서 라이선스 안내 112→106. 합계 **1,207 → 1,132자(6.2%↓)**.
- 그대로 둔 것: **0~100 · 60점 이상 · 1280px·JPEG · 360° · 13만 5천 종 · 대표 52 · 2,589 · 11만 6천 · 별자리 88 · 312성좌 · IAU 88별자리 · 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 · 18:49 · #calendar·#guide·#notices · 비상업적 학습·포트폴리오**.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 200 34/34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 HTTP 실측): **정상 200 34/34** · 404 0 · 응답 없음 0 → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로(오늘). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지(지수 일치 확인).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1 · 공개 댓글 0 · sky_photos 0행(현재) 은 그대로 두었습니다.

### ⑥ 🔍 전수 점검 · ✅ 검증·배포

- 수정 전 v3.214 실서버 20화면 × 5기기 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** → 수정 뒤 로컬 전수 같은 수(남는 tiny 는 예전과 같은 점선 낱말·체크 상자·문장 속 버튼) · 대비 AA 미달 0 → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 새 검사 `tools/test_v3215.py` **39검사**(판·소스 12 · 체크 줄 44px 4 · sens·lb aria-pressed 5 · heroLive 5 · 문구 5 · 지켜진 것 5) — **로컬 39/39 · Vercel 39/39 · GitHub Pages 39/39**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3214` 37/37 · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 41통과·4실패(달력 「오늘」 기대값 2026-12-20 고정인데 KST 날짜가 2026-12-21 00시를 넘김 — v3.214 실서버도 같은 12-21, 이번 수정과 무관) · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 240초까지 28검사 통과·실패 0(시간 제한 중단). 기대값을 옮긴 곳: `test_v3187`~`test_v3214`(APP_PATCH 125 · 캐시 2026-12-20.10 · 표기 v3.215 · README 첫 절 23시 · 공지 187개 · 첫 공지 3.215) · `test_v3209`·`test_v3210`·`test_v3211`·`test_v3212`·`test_v3213`(문구) · `test_v3202`(체크 줄 30 → 44px).
- `sw.js` **`2026-12-20.10`** · 앱 **`v3.215`** (APP_PATCH 125) · 공지 **187개** · 코드 커밋 `797adaf` · 문서 `815f77d`.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.215` + `2026-12-20.10`** · 핵심 파일 해시 세 곳 동일 `4383d31538` app.js · `68eac6fe6a` styles.css · `810b848a34` layout-mobile.css · `953a006834` views.js · `a985aa8b9b` sw.js · `22c68737e0` index.html · `894d5e46d6` mobile.html · `459904366b` desktop.html · `2efe5b1052` data-notices.js · `41cba82a4e` night-card.js · `3185bdbefc` 패럴랙스지도.html · 실서버 `test_v3215` **39/39**(Vercel) · **39/39**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3215/` — before(v3.214 실서버) ↔ after(v3.215 로컬) + `measure_before.json`·`measure_after.json`·`before_part_d0~d4`·`after_part_d0~d4`·`before_part_c390/c1280/red`·`after_part_c390/c1280/red`·`before_plan_check_*`·`after_plan_check_*`·`before_live_sens_390`·`after_live_sens_390`. `/workspace/screenshots/v3215_remote/` — `vercel_*` 14장 · `pages_*` 14장 = **28장**(today_390 · calendar_390 · calendar_check_390 · sites_390 · plan_390 · manual_390 · manual_tip_390 · live_390 · live_sens_390 · plan_360 · today_1280 · plan_1280 · calendar_1280 · live_sens_1280).

### 남긴 판단

- **체크 줄은 44px · 체크 상자는 가운데** — 필터 체크가 이웃 44px 칩·입력칸과 같은 높이가 되어 줄이 고르고, 준비 체크리스트는 줄 사이가 숨 쉬며 손끝으로 누르기 쉬워졌습니다. 상자 크기(15·17px)는 그대로입니다.
- **센서 민감도·「지금 볼 수 있는 것」은 aria-pressed 로 지금 고른 것을 알림** — `is-on` 클래스와 같은 값으로 초기·클릭 모두 맞춥니다.
- **요약 카드의 소리 알림은 한 곳(#heroLive)에서 · 밤이 바뀔 때만** — 분 단위 시계·타임랩스 재생은 조용히, 날짜·시각·관측지를 바꾸면 「날짜 시각 기준 · 관측지 · 관측 지수 N점 등급」 한 줄.
- **문구는 숫자·조건·동작을 지키고 설명만** — 0~100 · 60점 이상 · 1280px·JPEG · 360° · 13만 5천 종 · 312성좌 · 18:49.
- 함께 살폈지만 그대로 둔 것: 게시판 시드 글(남현님 직접 관리) · 점선 낱말(.term)·체크 상자 크기 15·17px·문장 속 버튼(레드라이트 모드 21px) · 라이브 HUD 칩 30px · 11px 아래 글자(10.24px 바닥).

## 2026-12-20 21시 대규모 업데이트 (44.66) — 「맨 위로」 버튼, 표 머리글 scope, 안내 문구 4차 다듬기 — 맨 위로 44px·640px 뒤 등장·Enter → scrollY 0·초점 화면 제목 · th scope 14/14 · 문구 9줄 901 → 829자(8.0%↓) — 캐시 `2026-12-20.9` · 검사 37개 — 「v3.214」

21시 대규모 회차(실행 21:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.213 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **「맨 위로」 버튼**, **표 머리글 scope**, **안내 문구 4차 다듬기**에서 찾았습니다.

### ① 🔝 「맨 위로」 버튼 — 긴 화면(설명서 390 높이 9,389px · 공지 186개 · 가이드 · 기록관)에 맨 위로 돌아갈 길이 없던 것 → 640px 넘게 내려 읽을 때만 왼쪽 아래 44px 원형 버튼

- 실측(수정 전 v3.213 실서버, 390·360·1280, 설명서 `#manual`): `#toTop` **없음(null)** — 900px 내려 읽어도 맨 위로 돌아가는 버튼 0(모바일은 하단 탭 바뿐). 설명서 문서 높이 390 **9,389px** · 1280 **6,036px**.
- → `index.html`: `<button type="button" class="to-top" id="toTop" aria-label="맨 위로" title="맨 위로">` + 화살표 SVG(aria-hidden). `styles.css`: `.to-top` 고정 44×44px 원형 · `opacity 0 · visibility hidden · translateY(8px) scale(.96)` → `.is-shown` 에서 `opacity .94 · visibility visible` (전환 .18s). 폰: 왼쪽 14px · `bottom: calc(74px + env(safe-area-inset-bottom))` (하단 탭 바 61px 위) · 데스크톱(>1000px): `left: 240px` (레일 248px 끝과 본문 글 284px 사이 통로 — 글자를 가리지 않음) · `bottom: 24px`, 1000px 아래: 왼쪽 16px · 아래 20px. 레드라이트: 배경 rgba(30,10,6,.9) · 테두리 rgba(255,120,80,.45) · 글자 #ffd0bf. reduced-motion: 전환 없음. 초점: 2px 강조 링.
- → `views.js` `wireToTop`: scroll(passive → rAF)마다 `scrollY > 640` 이면 `.is-shown` + `aria-hidden`·`tabindex` 해제, 아니면 숨김(`aria-hidden="true"` · `tabindex="-1"`). 누르면 `scrollTo(0,0)`(모션 줄이기면 `auto`) + `focusHead()` 로 **지금 화면 제목**에 초점(tabindex -1).
- 실측(수정 뒤 로컬·Vercel·Pages): 390 맨 위 **숨김** (visibility hidden · opacity 0 · aria-hidden true · tabindex -1) → 900px **is-shown · visible · opacity .94 · 44×44 · left 14 · bottom 770 (탭 바 783 위) · aria/tabindex 없음** → 키보드 초점 **:focus-visible · outline solid 2px rgb(255,212,121)** → Enter **scrollY 0 · 다시 숨김 · activeElement H2(tabindex -1) 「기능이 많아도, 30초면 시작합니다」** · 넘침 0 · 콘솔 0.
- 1280: 900px에서 **44×44 · left 240 · right 284** → Enter **scrollY 0 · H2 초점** · 넘침 0 · 콘솔 0. 360: **44×44 · left 14 · bottom 726 ≤ 탭 바 739**. 레드라이트: **배경 rgba(30, 10, 6, 0.9) · 테두리 rgba(255, 120, 80, 0.45) · 글자 rgb(255, 208, 191)**. 모션 줄이기: transition **≤0.01s** · 누르면 180ms 만에 **scrollY 0 · 숨김**.

### ② ♿ 표 머리글 `<th>` scope — 행성표 10 · 실패 원인 표 4개 모두 scope 없음(0/14) → `scope="col"` 14/14

- 실측(수정 전 v3.213 실서버, 1280): `#planetTable th` 10개 scope 0(행성·등급·고도·방위·시지름·출·남중·몰·관측·찾기) · `.failure-table th` 4개 scope 0(#·실패 원인·실제로 일어나는 일·해결).
- → `index.html`: `<th scope="col">` 14곳 (두 표는 이미 `role="region"`·`aria-label`·`tabindex="0"` · `.data-table td` 고정폭 숫자).
- 실측(수정 뒤): 1280 행성표 **10/10** · 실패 원인 표 **4/4** · scope 없는 `th` **0** · 넘침 0 · 콘솔 0 · 단일 파일판도 14개.

### ③ ✍ 안내 문구 4차 다듬기 — 9줄 901 → 829자(8.0%↓), 숫자·조건·동작은 그대로

- 라이브 시각 다이얼 `0~11시는 그 밤의 다음 날 새벽입니다` 62→57 · 라이브 방위 보정 `실내에서는 방위가 틀어지기 쉽습니다. 추적 중 좌우로 드래그해 맞추면, 나침반이 흔들려도 자이로가 그 방향을 지킵니다.` 75→66 · 낮 안내 `지금은 낮입니다 — 화면은 밤하늘 기준입니다…` 74→68 · 별자리 도감 머리 `88개를 모두 담았습니다…` 91→83 · 달력 지수 안내 `앞 16일 예보 범위 안의 날은 구름·강수도 반영합니다…` 195→186 · 명소 주의문 `야간 관측은 비·흐림이면 취소 또는 영상·강의로 대체되며…` 117→111 · 시야각 계산기 `…화면에 들어오는 크기를 그려 줍니다.` 100→95 · 푸터 `인터넷 없이 열리는 저장용 한 파일 페이지…` 126→107 · 오늘 밤 카드 `「이미지로 저장」은 내려받기 폴더에 PNG로 저장합니다…` 61→56. 합계 **901 → 829자(8.0%↓)**.
- 런타임에 다시 그리는 문구(`app.js` conLead·liveDayHint·liveCompNote, `night-card.js` ncHint)도 같은 새 문장으로 맞췄습니다.
- 그대로 둔 것: **0~11시 · 33~38°N · IAU 별자리 88개 · 0~100 · 앞 16일 · 밤 10시 · 뜨는(↑)·지는(↓) · 2026.12.20 · PNG · 보름달(0.52°)·M42(85′×60′)·M31(178′×63′) · 나침반·자이로 · 영상·강의 · 결빙**.

### ④ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 200 34/34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 HTTP 실측): **정상 200 34/34** · 404 0 · 응답 없음 0 → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로(오늘). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지(지수 일치 확인).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1·시험 사진 「소세지」 1·공개 댓글 0 은 그대로 두었습니다.

### ⑤ 🔍 전수 점검 · ✅ 검증·배포

- 수정 전 v3.213 실서버 20화면 × 5기기 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** → 수정 뒤 로컬 전수 같은 수(남는 tiny 는 예전과 같은 점선 낱말·체크박스·문장 속 버튼) · 대비 AA 미달 0 → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 새 검사 `tools/test_v3214.py` **37검사**(판·소스 15 · 맨 위로 390 5 · 1280·360·레드·모션 4 · 문구 4 · 표 scope 2 · 지켜진 것 7) — **로컬 37/37 · Vercel 37/37 · GitHub Pages 37/37**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3213` 46/46 · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 250초까지 30검사 통과·실패 0(시간 제한 중단). 기대값을 옮긴 곳: `test_v3187`~`test_v3213`(APP_PATCH 124 · 캐시 2026-12-20.9 · 표기 v3.214 · README 첫 절 21시 · 공지 186개 · 첫 공지 3.214) · `test_v3210`·`test_v3211`(문구 2줄).
- `sw.js` **`2026-12-20.9`** · 앱 **`v3.214`** (APP_PATCH 124) · 공지 **186개** · 코드 커밋 `25be2d4` · 문서 `15643a7`.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.214` + `2026-12-20.9`** · 핵심 파일 해시 세 곳 동일 `7966ef500f` app.js · `a7443e6924` styles.css · `bc40ef9c15` layout-mobile.css · `0699532190` views.js · `81c93a6ddd` sw.js · `4549392d5e` index.html · `c049b14835` mobile.html · `fec547e430` desktop.html · `b6689ce49d` data-notices.js · `0f4e582cb5` night-card.js · `1098e501ab` 패럴랙스지도.html · 실서버 `test_v3214` **37/37**(Vercel) · **37/37**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3214/` — before(v3.213 실서버) ↔ after(v3.214 로컬) + `measure_before.json`·`measure_after.json`·`before_part_d0~d4`·`after_part_d0~d4`·`before_part_c390/c1280/red`·`after_part_c390/c1280/red`·`after_totop_*`. `/workspace/screenshots/v3214_remote/` — `vercel_*` · `pages_*`.

### 남긴 판단

- **「맨 위로」는 640px 넘게 내려 읽을 때만 · 작은 화면 왼쪽 아래** — 떠다니는 쿠키(오른쪽)와 겹치지 않게 반대편, 폰에서는 하단 탭 바 위 13px. 데스크톱은 레일과 본문 여백 사이 통로(240px)라 글자를 가리지 않습니다.
- **숨김은 `visibility: hidden` + `aria-hidden` + `tabindex="-1"`** — 화면에 없을 때는 탭 순서·화면 낭독기 어디에도 걸리지 않습니다. 누른 뒤 초점은 버튼이 사라지며 잃지 않도록 화면 제목으로.
- **표 머리글은 두 표 모두 `scope="col"`** — 행이 데이터뿐인 표라 열 머리글만 표시하면 충분합니다.
- **문구는 숫자·조건·동작을 지키고 설명만** — 0~11시 · 33~38°N · 88개 · 0~100 · 앞 16일 · 밤 10시 · 0.52° · 85′×60′ · 178′×63′ · PNG · 2026.12.20.
- 함께 살폈지만 그대로 둔 것: 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리) · 점선 낱말(.term)·체크박스 15px·문장 속 버튼(레드라이트 모드 21px) · 라이브 HUD 칩 30px · 11px 아래 글자(10.24px 바닥).

## 2026-12-20 19시 대규모 업데이트 (44.65) — 건너뛰기 링크·화면 이름, 검색칸 초점 통일, 데스크톱·태블릿 입력칸 44px, 안내 문구 3차 다듬기 — 건너뛰기 #calendar → today → 현재 화면 유지·제목 초점 · 문서 제목 20화면 「오늘 밤 · PARALLAX」 · 화면 알림 「관측 일정」 화면 · 검색칸 초점 8/8 · 입력칸 1280 23 → 0 · 1024 23 → 0 · 768 3 → 0 · 390 2 → 0 · 문구 9줄 782 → 705자(9.9%↓) — 캐시 `2026-12-20.8` · 검사 46개 — 「v3.213」

19시 대규모 회차(실행 19:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.212 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **건너뛰기 링크·화면 이름**, **검색칸 초점 표시 통일**, **데스크톱·태블릿 입력칸·검색칸 44px**, **안내 문구 3차 다듬기**에서 찾았습니다.

### ① 🧭 건너뛰기 링크 · 화면 이름 — 「관측 일정」에서 건너뛰면 「오늘 밤」으로 가던 것 → 현재 화면 유지 · 문서 제목 20화면 · 화면 알림

- 실측(수정 전 v3.212 실서버, 390): `.skip-link` href **#today** → 관측 일정(`#calendar`)에서 Enter → **view today · 해시 #today**(초점 링크에 그대로) · 공지사항(`#notices`)에서도 **today** · 어느 화면이든 `document.title` 이 **「PARALLAX — 모바일판」 하나** · 화면 전환 알림 요소 없음(null).
- → `index.html`: 건너뛰기 링크 `href="#mainContent"` · `<main id="mainContent" tabindex="-1">`. `views.js`: 건너뛰기 링크면 `focusHead()` 로 **지금 화면 제목**에 초점(tabindex -1, scrollY 0) · 화면(서브탭 20개)마다 이름표 `LABELS` 로 `document.title = 「화면 이름 · PARALLAX」` · `#viewAnnounce`(role=status · aria-live=polite · `.sr-only` 1×1 clip)에 화면이 바뀔 때만 **「화면 이름」 화면** 기록(첫 화면은 조용히).
- 실측(수정 뒤 로컬·Vercel·Pages, 390): 관측 일정에서 건너뛰기 → **plan/calendar 유지 · 해시 #calendar · activeElement H2 「놓치면 아쉬운 하늘의 일정」(tabindex -1) · scrollY 0** · 공지사항 → **news/notices 유지 · H2 「PARALLAX는 매일 밤 조금씩 자랍니다」** · 제목 **오늘 밤 · PARALLAX / 관측 일정 · PARALLAX / 천체 도감 · PARALLAX / 공지사항 · PARALLAX … 20화면 전부 「 · PARALLAX」 꼴** · `#viewAnnounce` role=status · polite · 1×1 · clip inset(50%) · 글자 「관측 일정」 화면 · 넘침 0 · 콘솔 0.

### ② 🔍 검색칸 초점 표시 통일 — .ms-search 초점 표시 0 · .nt-search/.mf-box 흐린 테두리 → 8곳 모두 강조 테두리 + 2px 초점 링

- 실측(수정 전 v3.212 실서버, 390·1280): `#msSearch`(내가 찍은 하늘) 초점 → **outline none · 상자 테두리 rgba(255,255,255,.09) 그대로(초점 표시 0)** · `#ntQuery`(공지사항)·`#siteFind`(기능 찾기 `.mf-box`) → 상자 테두리 **rgba(255,255,255,.18) 흐림** 뿐 · `#bdQ`·`#saQ`·`#luSearch` 는 상자/input 테두리만 바뀌고 **초점 링 없음** · `#searchInput`·`#glossSearch` 만 2px 링+강조 테두리.
- → `styles.css` v3.213: `.ms-search:focus-within, .nt-search:focus-within, .mf-box:focus-within { border-color: var(--accent); }` · `.ms-search, .nt-search, .mf-box, .bd-search, .sa-search, .lu-search input[type="search"]` 의 `input:focus-visible` 에 `outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 6px;`.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **7/7** · 1280 **7/7** 검색칸 outline **solid 2px rgb(255,212,121)** + 테두리 강조(#ffd479) · 기능 찾기 `#siteFind` `.mf-box` 강조 테두리 + 2px 링 · 넘침 0 · 콘솔 0.

### ③ 📐 데스크톱·태블릿 입력칸·검색칸·「위경도 직접 입력」 44px — 1280 23 → 0 · 1024 23 → 0 · 768 3 → 0 · 390 2 → 0

- 실측(수정 전 v3.212 실서버, 20화면): 1280·1024 **23종**이 44px 미만 — `.search-box` 38 · `.search-box.search-sm` 34 · `.ms-search` 40(input 24) · `#luSearch` 36 · province/districtSelect 39 · conSelect/sortSelect 37 · dateInput/logDate 41 · logPlace·logEquip·logTarget·logResult 39 · decCheck 39 · exFocal·exAperture·exMp·exDec·exSensor 39 · `.link-btn#btnCustom`(위경도 직접 입력) **19** · 768 **3종**(위경도 19 · conSelect·sortSelect 40) · 390 **2종**(위경도 40 · 접기 30).
- → `styles.css` v3.213 (파일 끝): 데스크톱 판 `input:where(:not(hidden·checkbox·radio·range·color·file)), select { min-height: 44px; }` · `.search-box, .search-box.search-sm, .ms-search { min-height: 44px; padding-top: 0; padding-bottom: 0; }`(안 input 44 + 좌우 여백만 → 상자 46) · `.link-btn { min-height: 44px; }` · 모바일 `.cp-collapse` 30 → 44 · `layout-mobile.css` `.link-btn` 40 → 44. 보이는 글꼴·색·자리는 그대로.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **0종** · 768 **0종** · 1024 **0종** · 1280 **0종** · 최소 **44px** (1280 검색 상자 46 · input·셀렉트·날짜·위경도 44) · 20화면 가로 넘침 0 · 콘솔 0 · 전수 점검의 1024·1280 작은 INPUT 3종(천체·용어·사진 검색)도 사라짐.
- 🎨 레드라이트 마감: 켜면 `meta theme-color` **#070b14 → #1a0a06**(끄면 되돌림) · 글자 선택 색 **rgba(255,212,121,.25) → rgba(255,120,80,.30)**.

### ④ ✍ 안내 문구 3차 다듬기 — 초보자 가이드 8줄 + 설명서 라이선스 안내 1줄, 782 → 705자(9.9%↓)

- 초보자 가이드: 박명 `89→82` · 달 `74→62` · 행성 `78→68` · 계절 별자리 `83→79` · 레드라이트 `68→64` · 돗자리 `61→57` · 관측 로그 `104→89` · 합성 `98→92` · 설명서 라이선스 안내 `127→112`. 합계 **782 → 705자(9.9%↓)**.
- 그대로 둔 것: **1시간 30분 · 1시간 55분 · 5분 · 금성·목성·토성·화성 · 레굴루스 · 20~100장 · 1/√N · 30장 · 5.5배 · Sequator·DeepSkyStacker · 관측 로그 · 이 기기에만 저장 · 비상업적 학습·포트폴리오 목적 · 제공 기관·라이선스·원문 링크**.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 200 34/34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 HTTP 실측): **정상 200 34/34** · 404 0 · 응답 없음 0(제주별빛누리공원 포함 200) → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로(오늘). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지(지수 일치 확인).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1·시험 사진 「소세지」 1·공개 댓글 0 은 그대로 두었습니다.

### ⑥ 🔍 전수 점검 · ✅ 검증·배포

- 수정 전 v3.212 실서버 20화면 × 5기기 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0**(남는 tiny 는 예전과 같은 점선 낱말·체크박스·문장 속 버튼) → 수정 뒤 로컬 전수 같은 수(1024·1280 문제 묶음 9 → 7) · 대비 AA 미달 0 → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 새 검사 `tools/test_v3213.py` **46검사**(판·소스 17 · 건너뛰기 4 · 화면 이름 4 · 검색 초점 4 · 입력 44px 5 · 문구 3 · 레드라이트 3 · 지켜진 것 6) — **로컬 46/46 · Vercel 46/46 · GitHub Pages 46/46**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 150초까지 22검사 통과·실패 0(시간 제한 중단). 기대값을 옮긴 곳: `test_v3187`~`test_v3212`(APP_PATCH 123 · 캐시 2026-12-20.8 · 표기 v3.213 · README 첫 절 19시 · 공지 185개 · 첫 공지 3.213).
- `sw.js` **`2026-12-20.8`** · 앱 **`v3.213`** (APP_PATCH 123) · 공지 **185개** · 코드 커밋 **`945b0c9`** · 문서 **`d95687a`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.213` + `2026-12-20.8`** · 핵심 파일 해시 세 곳 동일(`a9e0af79a4` app.js · `8070d3d6f1` styles.css · `bc40ef9c15` layout-mobile.css · `185bf27f7e` views.js · `3245ae14b9` sw.js · `e8e9e4a524` index.html · `e5d5057039` mobile.html · `580abedbea` desktop.html · `3291943a76` data-notices.js · `11b4011d8f` 패럴랙스지도.html) · 실서버 `test_v3213` **46/46**(Vercel) · **46/46**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3213/` — before(v3.212 실서버) ↔ after(v3.213 로컬) + `measure_before.json`·`measure_after.json`·`before_part_d0~d4`·`after_part_d0~d4`·`before_part_c390/c1280/red`·`after_part_c390/c1280/red`. `/workspace/screenshots/v3213_remote/` — `vercel_*` · `pages_*`.

### 남긴 판단

- **건너뛰기 링크는 「지금 화면의 제목」으로** — 화면을 바꾸지 않고 초점만 옮깁니다. 화면 제목에 tabindex=-1 을 주고 scrollY 0.
- **문서 제목은 화면 이름 + PARALLAX** — 앱 판(모바일판·데스크톱판) 문구 대신 지금 보는 화면을 탭·방문 기록에 보여 줍니다. 첫 화면은 알림을 내지 않고, 화면이 바뀔 때만 「화면」 화면을 읽습니다.
- **44px 은 데스크톱·태블릿 판 입력·검색·고르기 칸과 위경도·접기 버튼까지** — 검색 상자는 위아래 여백을 0 으로 두고 안 input 이 44px(상자 46px) — 상자 빈 곳을 눌러도 input 에 닿습니다. 폰 레이아웃(48/68px)은 그대로. `.link-btn` 은 display 를 바꾸지 않아 배치가 그대로.
- **초점 표시는 「강조 테두리 + 2px 링」으로 통일** — 기존 도감·용어사전 검색칸(`.search-box`)의 꼴에 맞췄습니다.
- 함께 살폈지만 그대로 둔 것: 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리) · 점선 낱말(.term)·체크박스 15px·문장 속 버튼(레드라이트 모드 21px) · 라이브 HUD 칩 30px · 11px 아래 글자(10.24px 바닥).

## 2026-12-20 16시 대규모 업데이트 (44.64) — 공지 펼침 초점 유지, 가로 표 키보드 접근, 모바일 라이브 하늘 제목, 남은 주 버튼·탭 44px, 링크 전환 마감, 안내 문구 다듬기 — 공지 초점 BODY → 카드/버튼 유지 · 가로 표 region·tabindex 0 · 390 58/62 → 0 · 360 58/62 → 0 · 1280 70/72 → 0 · 링크 전환 없음 6 → 0 · 문구 15줄 1,329 → 1,226자(7.7%↓) — 캐시 `2026-12-20.7` · 검사 44개 — 「v3.212」

16시 대규모 회차(실행 16:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.211 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **공지 카드 펼침 뒤 초점 잃음**, **가로로 넘치는 표의 키보드 접근**, **모바일 라이브 하늘 제목**, **남은 주 버튼·탭 손끝 44px**, **남은 링크 전환**, **안내 문구 2차 다듬기**에서 찾았습니다.

### ① ⌨ 공지사항 카드 펼침/접기 — 다시 그리며 초점이 BODY 로 떨어지던 것 → 누른 자리(카드·버튼)에 유지 · aria-controls 연결

- 실측(수정 전 v3.211 실서버, 390): 공지 카드에 초점을 두고 Enter → 펼쳐지지만 **activeElement 가 BODY**(초점 잃음) · 「자세히 (4)」 버튼에서 Enter → 접히며 역시 **BODY** · 다시 Enter 2/2 모두 BODY. 카드·버튼 `aria-controls` 없음 · 카드 `aria-expanded` 없음 · 요점 목록 `id` 없음.
- → `notices.js`: 카드에 `aria-expanded` · `aria-controls="ntPts-N"`, `.nt-more` 에 `aria-controls="ntPts-N"`, 요점 목록 `.nt-pts` 에 `id="ntPts-N"`. `toggle()` 이 다시 그리기 전 초점이 이 카드 안이었는지(카드/버튼) 기억해 **버튼이면 새 `.nt-more`, 카드면 새 카드**로 초점을 되돌립니다(포인터 클릭은 그대로).
- 실측(수정 뒤 로컬·Vercel·Pages, 390): 카드 Enter → **ARTICLE.nt-card(is-open) 유지** · aria-expanded true · 요점 4줄 · 다시 Enter → 카드 유지 · 접힘 · 버튼 Enter → **BUTTON.nt-more 「접기」 유지** · 다시 Enter → **「자세히 (4)」 유지** · `aria-controls` = `ntPts-0`(카드·버튼·목록 연결) · 넘침 0 · 콘솔 0.

### ② 📜 가로로 넘치는 표 — Tab 으로 잡히지 않던 표에 region·이름·초점 테두리 → 화살표로 굴리기

- 실측(수정 전 v3.211 실서버): 가이드 「실패 원인 14가지」 표(`.table-scroll` 586px 이 390 에서 360px·360 에서 330px) `tabIndex -1` · `role` 없음 · `aria-label` 없음 · 행성표도 `tabIndex -1` 이고 **초점조차 잡히지 않음**. (Chrome 은 넘치는 스크롤 상자를 자동 초점하지만 Safari·Firefox 는 아님.)
- → `index.html` 표 상자 2곳: `tabindex="0" role="region" aria-label="…표 — 가로로 스크롤"` · `styles.css`: `.table-scroll:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 10px; }`.
- 실측(수정 뒤 로컬·Vercel·Pages): 390·360 실패 원인 표 **tab 0 · role=region · 이름 · 초점 가능 · outline solid 2px · ArrowRight 3번에 scrollLeft 0 → 120** · 행성표 **tab 0 · role=region · 이름 · 초점 가능** · 1280 두 표 모두 tab 0 · region · 이름 · 넘침 0 · 콘솔 0.

### ③ 🔤 모바일 「라이브 하늘」 제목 — `.section-head display:none` 으로 읽기 트리 밖(0) → 화면 낭독기용 숨김으로 제목 1

- 실측(수정 전 v3.211 실서버, 390): `layout-mobile.css` `html[data-layout="mobile"] #live .section-head { display: none; }` 라 라이브 하늘 화면에는 머리글이 DOM 에는 있어도 **getClientRects 0 · display none · 읽기 트리 밖** — 제목으로 화면을 찾는 화면 낭독기 사용자가 이 화면만 건너뜁니다(20화면 중 유일).
- → `layout-mobile.css`: `display: none` 대신 **1×1 `clip`/`clip-path: inset(50%)` · `overflow: hidden` · `white-space: nowrap`** 숨김으로 바꿔 제목(h2)·설명을 읽을 수 있게. 보이는 자리·높이는 예전처럼 0.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **읽기 트리 안 제목 1**(수정 전 0) · 머리말 상자 1×1 · 패널 top **0 그대로** · 가로 넘침 0 · 콘솔 0 · 1280 은 머리말 900×135·패널 top 295 그대로.

### ④ 🖱 남은 주 버튼·탭 손끝 44px — 390·360 58/62 → 0 · 1280 70/72 → 0 · 너비 미만 4·4·5 → 0

- 실측(수정 전 v3.211 실서버): `.mini-btn`(필터 초기화·이전/다음·달력 이동·정렬·새로고침·사이트 더 보기 등) 390 36개 중 36개 높이 **30~40px**(최소 너비 34px) · `.tier-tab`·`.lab-tab` 40px · `.rec-chip`·`.nt-chip`·`.rec-lucky` 40px · `.rec-btn` 42.5px · `.qa-btn` 40px · `.tm-play` 42×42px · `.cat-tab` 1280 42px · 1280 `.au-bar .mini-btn` 34px — 390 **58/62** · 360 **58/62** · 1280 **70/72** 이 44px 미만(너비 미만 390·360 4 · 1280 5).
- → `styles.css` v3.212: `.mini-btn, .tier-tab, .lab-tab, .cat-tab, .rec-chip, .nt-chip, .rec-lucky, .rec-btn, .qa-btn, .tm-play { min-height: 44px; }` · `.au-bar .mini-btn { min-height: 44px; }` · `.mini-btn, .tm-play { min-width: 44px; }` · `layout-mobile.css` v3.212: 같은 10종 + `.live-actions .mini-btn`·`.obj-card-foot .mini-btn` 을 모바일 구체성으로 다시 44px. 보이는 글꼴·색·자리는 그대로. (`.field-time #btnNow` 는 44px 시간 입력칸 안에 겹친 버튼, `#btnPrintPlan` 은 카드 발치 조용한 글자 링크 — 예전처럼 예외로 둡니다.)
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **0/62 · 너비 0** · 360 **0/62 · 0** · 1280 **0/72 · 0** · 최소 **44×44px** · 20화면 가로 넘침 0 · 콘솔 0 · 레드라이트 390 달력 mini-btn ≥44px.

### ⑤ 🎞 남은 링크 전환 마감 — 20화면 링크 138개 중 전환 없음 6 → 0

- 실측(수정 전 v3.211 실서버, 390·1280): `.learn-xlink`(학습관 「우주 기록관」) · 가이드 문단 속 `<a>` 3개(「오늘 밤」·관측 로그) · 달력 문단 속 Open-Meteo 링크 · 실험실 문단 속 「원리」 — **6개**가 `transitionDuration: 0s` 로 툭 바뀜.
- → `styles.css` v3.212: `.learn-xlink, a:not([class])` 를 기존 흐름 전환 목록과 같은 `--t-quick`·`--t-flow` 로 합류 · reduced-motion 이면 1ms.
- 실측(수정 뒤): 390·1280 **0/138** · reduced-motion 1ms 이하.

### ⑥ ✍ 안내 문구 2차 다듬기 — 15줄 1,329 → 1,226자(7.7%↓), 숫자·조건·동작은 그대로

- 행성표 발치 157→139 · 초보자 가이드 박명 114→97 · 달력 D-Day 113→106 · 도감 머리 108→101 · 가이드 적위 99→94 · 시간대 계획 89→81 · 앞으로 30일 54→50 · 내가 찍은 하늘 85→79 · 전천 지도 78→73 · 마이페이지 76→69 · 뉴스 73→70 · 일정 최종 확인일 안내 71→64 · 게시판 67→63 · 명소 65→60 · 실험실 80 그대로. 합계 **1,329 → 1,226자(7.7%↓)**.
- 그대로 둔 것: 20° · 84° · +3.4등 · 17시 → 새벽 · 1시간 55분 · 1시간 30분 · 90° − |위도 − 적위| · 10° · 13만 5천 종(대표 52 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88) · 2026.12.20 · 30일 · Bortle · 공감·댓글 · 이메일 로그인 후.

### ⑦ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 HTTP 실측): **정상 200 34/34** · 404 0 · 응답 없음 0 → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로(오늘). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지(지수 일치 확인).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글 1·시험 사진 「소세지」 1·공개 댓글 0 은 그대로 두었습니다.

### ⑩ 🔍 전수 점검 · ✅ 검증·배포

- 수정 전 v3.211 실서버 20화면 × 5기기 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0** → 수정 뒤 로컬 전수 같은 수 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 새 검사 `tools/test_v3212.py` **44검사**(판·소스 16 · 공지 초점 6 · 가로 표 5 · 라이브 제목 2 · 44px 4 · 링크 전환 3 · 문구 3 · 지켜진 것 5) — **로컬 44/44 · Vercel 44/44 · GitHub Pages 44/44**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3212` 44/44 · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 150초까지 22검사 통과·실패 0(시간 제한으로 중단). 기대값을 옮긴 곳: `test_v3187`~`test_v3211`(APP_PATCH 122 · 캐시 2026-12-20.7 · 표기 v3.212 · README 첫 절 16시 · 공지 184개 · 첫 공지 3.212) · `test_v3208`·`test_v3209`·`test_v3210`·`test_v3190`·`test_v3180`(v3.212 안내 15줄 문장).
- `sw.js` **`2026-12-20.7`** · 앱 **`v3.212`** (APP_PATCH 122) · 공지 **184개** · 코드 커밋 **`3f28688`** · 문서 **`7edc8fa`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.212` + `2026-12-20.7`** · 핵심 파일 해시 세 곳 동일(`613447a3db` app.js · `95e7be277a` styles.css · `f392a476a7` layout-mobile.css · `8ba89eaac7` notices.js · `a6028c6a1d` sw.js · `88fee0a1ed` index.html · `76eeb46397` mobile.html · `4a5995c7e6` desktop.html · `fb34a842df` data-notices.js · `b0aaa07d40` 패럴랙스지도.html) · 실서버 `test_v3212` **44/44**(Vercel) · **44/44**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3212/` — before(v3.211 실서버) ↔ after(v3.212 로컬) + `measure_before.json`·`measure_after.json`·`copy_before.json`·`copy_after.json`·`before_part_d0~d4`·`after_part_d0~d4`·`before_part_c390/c1280`·`after_part_c390/c1280`·`before_part_red`·`after_part_red`. `/workspace/screenshots/v3212_remote/` — `vercel_*` · `pages_*`.

### 남긴 판단

- **공지 초점은 「누른 자리 그대로」** — 다시 그리기 전 초점이 이 카드 안이었을 때만 되돌립니다(버튼이면 같은 `.nt-more`, 카드면 카드). 포인터 클릭의 흐름은 바꾸지 않았습니다.
- **가로 표는 넘치지 않는 행성표에도 region·tabindex 0** — 스크롤이 없는 화면에서도 같은 표 상자라는 규칙을 유지하고, Safari·Firefox 처럼 자동 초점하지 않는 브라우저까지 덮습니다.
- **모바일 라이브 하늘 제목은 1×1 clip 숨김** — 보이는 자리·레이아웃은 0 그대로, 화면 낭독기·제목 이동에만 남깁니다.
- **44px 는 「주 버튼·탭」까지** — 칩(`.chip` 40px)·지도 마커·라이브 HUD 칩(30px)은 목록 밀도와 캔버스 예약 띠 때문에 그대로 두고, 시간 입력칸 안 `#btnNow` 와 조용한 인쇄 글자 링크 `#btnPrintPlan` 은 예외로 남겼습니다.
- **문구는 숫자·조건·동작을 지키고 설명만** — 17시 → 새벽 · 20° · 84° · +3.4등 · 1시간 55분·30분 · 90° − |위도 − 적위| · 10° · 2026.12.20 · 30일 · Bortle.
- 함께 살폈지만 그대로 둔 것: 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리) · 라이브 HUD 칩 30px · 11px 아래 글자(10.24px 바닥) · `.field-time #btnNow`·`#btnPrintPlan`.

## 2026-12-20 14시 대규모 업데이트 (44.63) — 본문 조판(외톨이 줄), 점선 낱말 툴팁 키보드·화면 안 위치, 주요 조작 손끝 44px, 안내 문구 다듬기 — 외톨이 줄 390 117/465 → 43/468(25.2% → 9.2%) · 360 130/518 → 48/520(9.2%) · 1280 69/211 → 26/208(12.5%) · 점선 낱말 초점 0/9 → 9/9·Enter/Space·Escape·화면 아래 뒤집기 · 주 조작 44px 미만 390 369/376 → 0 · 360 359/376 → 0 · 1280 412/412 → 0 · 문구 8줄 709 → 635자(10.4%↓) — 캐시 `2026-12-20.6` · 검사 45개 — 「v3.211」

14시 대규모 회차(실행 14:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.210 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **본문 조판의 외톨이 줄**, **점선 낱말 툴팁의 키보드·화면 밖 위치**, **주요 조작의 남은 손끝 높이**, **안내 문구의 군더더기**에서 찾았습니다.

### ① 🔤 본문 조판 — 문단·목록·정의 pretty, 카드 제목 balance → 외톨이 줄 390 117 → 43(25.2% → 9.2%)

- 실측(수정 전 v3.210 실서버): 화면 제목은 v3.206 balance 로 고쳤지만 본문 문단·목록·정의(`p`·`li`·`dd`)와 카드 제목(`h3`·`h4`·공지 `.nt-title`)은 그대로라, 두 줄 이상 블록 중 마지막 줄이 한 낱말이거나 폭 22% 미만인 **외톨이 줄**이 390 **117/465(25.2%)** · 360 **130/518(25.1%)** · 1280 **69/211(32.7%)** 이었습니다(예: 도감 카드 「…기준 / 별.」 · 기록관 「…빛이 108억 / 있습니다.」 · 공지 제목 「…겹 / 창 …」).
- → `styles.css`: `p, li, dd { text-wrap: pretty; }` · `h3, h4 { text-wrap: balance; }` 추가. 기존 `h1, h2, .section-head h2 { text-wrap: pretty; }` 와 v3.206 `.section-head h2 { text-wrap: balance; }` 는 그대로 둡니다. 모르는 브라우저는 보통 줄바꿈.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **43/468(9.2%)** · 360 **48/520(9.2%)** · 1280 **26/208(12.5%)** — 외톨이 줄이 60~63% 줄었습니다. 390 `p` `text-wrap: pretty` · `h3` `balance` · 가로 넘침 0 · 콘솔 오류 0.

### ② 🔤 점선 낱말(.term) 툴팁 — 키보드로 열 수 없던 것(0/9) → 초점·Enter/Space·Escape·화면 안 뒤집기

- 실측(수정 전 v3.210 실서버): `오늘 밤 관측 지수`·`월출 / 월몰`·`구름(밤 평균)`·`Bortle 광공해 등급`·`NPF 권장 최대 노출` 등 **점선 낱말 9개(1280 12개)** 의 `tabIndex` 가 모두 **−1** · `role`·`aria-expanded` 없음 · 초점을 줘도 안 잡히고 **Enter/Space 0/2** · Escape 로 닫기 없음. 1280 에서 화면 아래 낱말을 누르면 설명이 **top 795 → bottom 867**(화면 800)으로 **67px 밖**으로 나갔습니다.
- → `app.js` `initTermTips`: `.term[data-tip]` 를 **tabindex="0" · role="button" · aria-expanded="false"** 로 장식. **Enter/Space 로 열고 닫기**, **Escape 로 닫기**(겹침 창 Escape 보다 먼저), **초점이 다른 곳으로 가면 닫기**. 열린 설명은 **role="tooltip" · id `termTipN` · `aria-describedby` 로 연결**. 실제 크기를 재 **아래에 넣으면 화면 밖이거나 폰 하단 탭(`#tabBar`)을 덮으면 낱말 위로 뒤집고**, 좌우도 8px 안으로 맞춥니다. 같은 낱말을 다시 누르면 닫힙니다. 상세 창의 통계 낱말(`stat()`)도 같은 속성으로 만들고, `styles.css` 에 초점 테두리 · `.term-tip` 페이드(.14s, reduced-motion 이면 끔).
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **9/9** · 1280 **12/12** 초점 가능 · role=button · aria-expanded=false · Enter 열기(role tooltip · `aria-describedby` = `termTip1` · true · 초점 유지) · Escape 닫기(false) · Space 다시 열기 · 같은 낱말 다시 누르면 닫힘 · 상세 창 낱말 5개도 동작 · 초점 이동 뒤 닫힘 · reduced-motion animation none · 390 하단 탭 769 위로 팁 633~706(수정 전 739~812) · 1280 팁 687~760(수정 전 795~867).

### ③ 🖱 주요 조작 손끝 44px — 390 369/376 → 0 · 360 359/376 → 0 · 1280 412/412 → 0

- 실측(수정 전 v3.210 실서버): 공지 **「자세히 (N)」 `.nt-more` 144개 높이 34px** · 명소 **공식/지도 `.site-link` 68개 34px** · 뉴스 **「🌐 번역」 `.nc-tr` 30개 32px** · 도감·행성 **「🎯 라이브 하늘에서 찾기」 `.aim-btn` 390 41개(1280 77개) 32px** · 펼침 줄 `.explain summary`·`.rec-qa summary` 32px · 용어사전 `.gloss-item summary` 89개 40.5px — 390 **369/376** · 360 **359/376** · 1280 **412/412(1280 `.aim-btn` 너비 38px)** 이 44px 미만.
- → `styles.css` v3.211: `.nt-more, .site-link, .nc-tr, .aim-btn, .explain summary, .rec-qa summary, .gloss-item summary { min-height: 44px; }` · `.aim-btn { min-width: 44px; justify-content: center; }` · `#planetTable .aim-btn { min-height: 44px; }` · `.explain summary, .rec-qa summary { align-content: center; }`(펼침 화살표 유지). 보이는 글꼴·색·자리는 그대로.
- 실측(수정 뒤 로컬·Vercel·Pages): 390 **377/377 높이 ≥44px · 너비 미만 0** · 360 **377/377 · 0** · 1280 **413/413 · 0**(`.aim-btn` 최소 너비 38 → **44px**) · 10개 화면 가로 넘침 0 · 콘솔 오류 0. 레드라이트 390 도감 찾기 44px.

### ④ ✍ 안내 문구 다듬기 — 8줄 709 → 635자(10.4%↓), 숫자·조건·동작은 그대로

- 라이브 하늘 머리말 `74 → 66` · 전천 지도 발치 `73 → 59` · 우주 기록관 머리말 `78 → 68` · 공지사항 머리말 `66 → 63` · 우주 자료관 머리말 `111 → 97` · 용어사전 머리말 `50 → 45` · 사용 설명서 기능 찾기 팁 `132 → 120` · 명소 주의문 `125 → 117`. 합계 **709 → 635자(10.4%↓)**.
- 그대로 둔 것: **360°** · **10,000장** · **2026년 11월 26일** · **2026.12.20** · **89개** · **#calendar·#guide·#notices** · **공식 홈페이지·전화** · **같은 축척 그림**.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 32 · 브라우저 확인 2 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 HTTP 실측): 정상 **32** · 404 0 · 응답 없음 0. 강화 마니산(데이터센터 HTTP 에서 errorDeny 안내 → Chromium 으로 200 정상) · 제주별빛누리공원(200 · 이 환경 IP 차단, 전 회차와 같음) → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로(오늘). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑥ 🔍 전수 점검

- 수정 전 v3.210 실서버 20화면 × 5기기 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 390 문제 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3211.py` **45검사**(판·소스 18 · 조판 4 · 손끝 4 · 툴팁 11 · 문구 3 · 지켜진 것 5) — **로컬 45/45 · Vercel 45/45 · GitHub Pages 45/45**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3211` 45/45 · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 150초까지 22검사 통과·실패 0(시간 제한으로 중단). 기대값을 옮긴 곳: `test_v3187`~`test_v3210`(APP_PATCH 121 · 캐시 2026-12-20.6 · 표기 v3.211 · README 첫 절 14시 · 공지 183개 · 첫 공지 3.211) · `test_v3209`·`test_v3210`(v3.211 안내 다듬기 3줄 — 명소 주의문·공지 머리말·자료관 머리말).
- `sw.js` **`2026-12-20.6`** · 앱 **`v3.211`** (APP_PATCH 121) · 공지 **183개** · 코드 커밋 **`c8531a6`** · 문서 **`8e09895`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.211` + `2026-12-20.6`** · 핵심 파일 해시 세 곳 동일(`e8bba40295` app.js · `59a82b3962` styles.css · `841e707840` sw.js · `deecef89e7` index.html · `717d09f876` mobile.html · `7b4a00b38f` desktop.html · `46c179d784` data-notices.js · `2f44b45313` space-ui.js · `416989c44b` 패럴랙스지도.html) · 실서버 `test_v3211` **45/45**(Vercel) · **45/45**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3211/` — before(v3.210 실서버) ↔ after(v3.211 로컬) **56장**(28+28) + `measure_before.json`·`measure_after.json`·`before_part_d0~d4`·`before_part_c390/c1280`·`before_part_red.json`: `*_today_390/1280` · `*_sites_390` · `*_sites_targets_390/1280` · `*_notices_390` · `*_notices_targets_390` · `*_records_390/1280` · `*_glossary_390` · `*_manual_390` · `*_term_keyboard_390` · `*_term_bottom_1280` · 20화면 전수(390). `/workspace/screenshots/v3211_remote/` — `vercel_*` 8장 · `pages_*` 8장 = **16장**(today_390 · notices_390 · records_390 · term_keyboard_390 · sites_targets_390 · today_1280 · term_bottom_1280 · sites_targets_1280).

### 남긴 판단

- **조판은 문단·목록·정의 pretty, 카드 제목 balance** — 기존 `h1`·`h2`·화면 제목 규칙은 그대로 두고, v3.206 에서 화면 제목만 고쳤던 외톨이 줄을 본문과 카드 제목으로 넓혔습니다. 줄 수·의미·숫자는 바뀌지 않았고, 모르는 브라우저는 보통 줄바꿈으로 떨어집니다.
- **점선 낱말은 누르는 버튼이 아니라 「설명 열기」 버튼** — `role="button"` + `aria-expanded` + `aria-describedby` 로, 화면 낭독기에는 설명이 연결된 버튼으로 읽힙니다. Escape 는 겹침 창보다 툴팁을 먼저 닫고, 폰 하단 탭 위를 안전한 아래 끝으로 봅니다.
- **44px 는 주요 조작에만** — 공지·명소·뉴스·도감 찾기·펼침 줄은 44px 로 올렸고, 한 줄 안에 여러 개가 붙은 작은 칩·지도 마커·라이브 HUD 칩 등은 기존 크기(24px 이상) 그대로 두어 밀도를 지켰습니다.
- **문구는 숫자·조건·동작을 지키고 설명만 줄였습니다** — 360° · 10,000장 · 2026년 11월 26일 · 2026.12.20 · 89개 · 예전 주소 · 공식 홈페이지·전화 · 같은 축척 그림.
- 함께 살폈지만 그대로 둔 것: 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리) · 라이브 HUD 칩 30px(캔버스 예약 띠 계산에 묶임) · 개발자 전용 창 · 11px 아래 글자(10.24px 바닥).

## 2026-12-20 12시 대규모 업데이트 (44.62) — 1024~1160 데스크톱 머리말 겹침 수정, 필터·토글 칩 aria-pressed, 결과 수 알림, 호버·누름 전환 마감, 안내 문구 다듬기 — 1024 머리말 겹침 4 → 0 · 도감 클릭 deepExtBtn → 도감 화면 · 칩 aria-pressed 10/77 → 77/77(+빠른 시각·배속 0/10 → 10/10) · 전환 없는 조작 103/274 → 0/274 · 결과 수 5곳 aria-live null → polite · 문구 9줄 1,393 → 1,266자(9.1%↓) — 캐시 `2026-12-20.5` · 검사 74개 — 「v3.210」

12시 대규모 회차(실행 12:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.209 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **1024~1160 데스크톱 머리말 겹침**, **필터·토글 칩의 선택 상태(aria-pressed)**, **검색·필터 결과 수 알림**, **호버·누름 전환 마감**, **안내 문구의 군더더기**에서 찾았습니다.

### ① 🖥 1024~1160 데스크톱 머리말 — 주 메뉴가 도구 버튼에 겹치고 「도감」 클릭도 못 받던 것 → 한 줄 아래로 내려 풀기

- 실측(수정 전 v3.209 실서버, desktop): 1024×768 에서 `#mainNav` 는 323px 인데 자리는 187px(136px 모자람) — 「라이브 하늘」이 A−·A+ 에 36·23px, 「도감」이 A+·딥스카이 에 11·37px 겹침(**4곳**). 「도감」 가운데를 누르면 `deepExtBtn` 이 받아 `#today` 그대로(도감으로 못 감). 1100×800 겹침 2곳(도감↔A− 36px · A+ 5px) · 1140×800 1곳 · 1160 이상 0곳.
- → `layout-desktop.css`: `@media (max-width: 1160px)` 에서 1000px 이하와 같이 머리말을 줄바꿈(`flex-wrap: wrap`) 하고 주 메뉴를 아랫줄 전폭(`order: 3; flex: 1 1 100%; justify-content: center`)으로 내림 · 왼쪽 바로가기 레일 `top: 102px` · `height: calc(100dvh - 102px)` · `scroll-padding-top: 124px` 로 머리말 높이(102px)에 맞춤.
- 실측(수정 뒤 로컬 v3.210): 1024·1100·1140·1160 머리말 높이 63 → **102px** · 메뉴 넘침 0(1024 984/984) · 겹침 **4·2·1 → 0** · 1024 「도감」 가운데 누르면 `nav-link` 자신이 받아 `#catalog` 이동 · 메뉴 4개 모두 스스로 클릭 받음 · 1180·1280 은 한 줄(63px) 그대로.

### ② 🏷 필터·토글 칩 aria-pressed — 9묶음 77칩 중 10만 → 77/77 · 빠른 시각·배속 0/10 → 10/10

- 실측(수정 전 v3.209 실서버, 390): 도감 유형·장비·계절 19 · 달력 일정 7 · 명소 지역 6 · 게시판 분류 5 · 내가 찍은 하늘 태그 5 · 용어사전 분류 10 · 천문 뉴스 3 · 자료관 태그 6 · 빠른 날짜 5 = **77칩 중 aria-pressed 10개뿐**(나머지 **67개 없음**) · 라이브 시간 카드 빠른 시각 6 · 배속 4 = **10개 모두 없음(0/10)**. 켜짐은 `.is-active` 클래스뿐이라 화면 낭독기에는 무엇이 골라져 있는지 전달되지 않았습니다.
- → `app.js`(도감 3묶음·일정·명소 지역·용어 그룹·빠른 날짜·빠른 시각·배속·시야 비교) · `board.js` · `mysky.js` · `news.js` · `learn.js`(천문학사 시대) · `space-ui.js`(우주 쿠키 분류·자료관 태그) · `index.html`(빠른 날짜·빠른 시각·배속·시야 구간 초기값): 칩마다 `aria-pressed="true/false"` · 누르거나 다시 그릴 때 `.is-active` 와 함께 갱신(고른 것 하나만 `true`).
- 실측(수정 뒤 로컬 v3.210, 390): 9묶음 **77/77** · 빠른 시각·배속 **10/10** · 천문학사 시대 6/6 · 모두 `true` 하나 · `is-active` 와 정확히 일치(지도 층·등급 칩·Q&A 분류·동양 별자리처럼 이미 있던 것과 같은 꼴).

### ③ 📢 결과 수 알림 — `#catalogCount` · `#siteCount` · `#msCount` · `#glossCount` · `#saCount` aria-live 없음 → polite

- 실측(수정 전 v3.209 실서버, 390): 다섯 수 모두 `aria-live` **null** — 검색어를 넣거나 필터를 눌러 수가 바뀌어도 낭독기에 알려지지 않았습니다(게시판 `#bdCount` · 공지 `#ntStats` · Q&A `#qnaNote` 는 이미 있었음).
- → `index.html` 4곳(`#catalogCount`·`#siteCount`·`#msCount`·`#glossCount`)과 `space-ui.js` `#saCount` 에 `aria-live="polite"`. 검색·필터로 수가 바뀌면 그 새 수를 읽어 줍니다(도감 「화성」 · 명소 예약 없이 · 내 사진 「하늘」 · 용어사전 「적위」 · 자료관 「mars」 실측).

### ④ 🎞 호버·누름 전환 마감 — 1280 7화면 조작 요소 274개 중 전환 없음 103 → 0

- 실측(수정 전 v3.209 실서버, 1280): hover 규칙은 있는데 전환이 없어 툭 바뀌던 것들 — 오늘 밤 맨눈 3가이드 `.top3-item` 3 · 달력 D-Day 카드 `.dd-card` 8 · 명소 지역 목록 `.krl-item` 17 · 학습관 단원 줄 `.learn-unit-head` 5 · 기록관 `.rec-head` 28 · `.rec-lucky`·`.rec-btn` 2 · 라이브 `.live-zbtn`·`.lc-name`·`.live-chip`·`.live-deep-chip`·`.iv-item` 20 · 달력 격자·시각 `.lf-tick` 5 · 글자 크기 `.lu-fonts button` 3 등 — **103/274** `transitionDuration` all 0s(터치 기기용 coarse 규칙에만 전환이 있었음).
- → `styles.css` 공용 흐름 전환 목록에 `summary`·`.dd-card`·`.rec-head`·`.learn-unit-head`·`.krl-item`·`.top3-item`·`.hour-obj`·`.iv-item`·`.live-zbtn`·`.lc-name`·`.live-chip`·`.live-deep-chip`·`.lc-close`·`.lf-tick`·`.rec-btn`·`.rec-lucky`·`.src-link`·`.inline-link`·`.lf-photo-add`·`.mn-tab`·`.skc-day`·`.sk-top`·`.kr-top`·`.target-item`·`.rec-chip`·`.nt-chip`·`.tm-play`·`.lo-switch`·`.lu-fonts button`·`.font-ctrl button` 추가 · `prefers-reduced-motion: reduce` 목록에도 넣어 1ms.
- 실측(수정 뒤 로컬 v3.210, 1280): today 20→0 · calendar 8→0 · sites 17→0 · learn 8→0 · records 30→0 · live 20→0 · lab 0→0 = **103 → 0** · reduced-motion 에서 `.rec-head` `0.001s`.

### ⑤ ✍ 안내 문구 다듬기 — 9줄 1,393 → 1,266자(9.1%↓), 숫자·조건·동작은 그대로

- 달력 안내 255→240 · 자료관 발치 228→198 · 뉴스 발치 188→172 · 오늘 밤 행성 표 발치 172→157 · 내가 찍은 하늘 안내 101→88 · 마이페이지 안내 97→91 · D-Day 발치 127→113 · 자료관 머리 117→111 · 초보자 가이드 발치 108→99. 0~100 · 앞 16일 · 달 없음 · 그 밤(17시 → 새벽) · 90° − |위도 − 적위| · 지평선 위 10° 이하 · 1280px·JPEG · 10,000장 · KOGL 제1유형(출처 표시) · CC BY / CC BY-SA · Google 번역 · NASA 학습 자료 는 그대로.

### ⑥ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 32 · 브라우저 확인 2 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 실측): HTTP 정상 **32** · 404 0 · 응답 없음 0. 강화 마니산(HTTP 검사에서 errorDeny 안내 → Chromium 으로 열면 200 「강화군 마니산」으로 정상) · 제주별빛누리공원(200 · 이 환경 IP 차단, 전 회차와 같음) → 교체 없이 유지. 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로(오늘). 「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(sky_photos·board_posts·board_comments). 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑦ 🔍 전수 점검

- 수정 전 v3.209 실서버 20화면 × 5기기 **문제 묶음 0**(남는 tiny 는 체크박스·`:focus-visible` 를 `::after` 로 덧댄 문장 속 링크 — 예전과 같은 무해 항목) · 레드라이트 390 문제 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑧ ✅ 검증·배포

- 새 검사 `tools/test_v3210.py` **74검사**(판·소스 17 · 1024~1280 머리말 13 · 390 칩 27 · 1280 전환 4 · 결과 수 5 · 문구 3 · 지켜진 것 5) — **로컬 74/74 · Vercel 74/74 · GitHub Pages 74/74**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3210` 74/74 · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 47/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 38/44 · `test_v3190` 35/35 · `test_v3189` 34/35 · `test_v3188` 38/38 · `test_v3187` 64/64. ⚠️ 미통과 8건은 이번 판과 무관 — `test_v3197` B14(금성 H −3.89등 — 날짜 의존) · `test_v3192` B5(날씨·예보 없음 — Open-Meteo) · `test_v3191` 6건·`test_v3189` A15(둘 다 v3.209 문구 다듬기 이전 문장을 기대 — 이미 바뀐 문장). 기대값을 옮긴 곳: `test_v3187`~`test_v3209`(APP_PATCH 120 · 캐시 2026-12-20.5 · 표기 v3.210 · README 첫 절 12시 · 공지 182개 · 첫 공지 3.210 · `test_v3187` A18 판 regex `3.21\d` · `test_v3188` A11 지도 발치 0~100점 — · `test_v3190` A8·C2 행성·배지 발치 새 문장).
- `sw.js` **`2026-12-20.5`** · 앱 **`v3.210`** (APP_PATCH 120) · 공지 **182개** · 코드 커밋 **`a9abbb6`**(단일 파일판 `9cb64a0`) · 문서 **`b6d0d67`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.210` + `2026-12-20.5`** · 핵심 파일 해시 세 곳 동일(`3d3a029a19` app.js · `a9975fa19a` layout-desktop.css · `a323f77e54` styles.css · `da2c02198a` sw.js · `02b6cf2ffe` index.html · `21e58d0f00` mobile.html · `912a180bae` desktop.html · `589fd9d20f` data-notices.js · `2bd6fb9d6a` board.js · `1f44e49ac0` mysky.js · `7d4c1e32f1` news.js · `717af8bc7b` learn.js · `92a3d60396` space-ui.js · `1146603065` mypage.js · `3112248b71` 패럴랙스지도.html) · 실서버 `test_v3210` **74/74**(Vercel) · **74/74**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3210/` — before(v3.209 실서버) ↔ after(v3.210 로컬) **54장**(27+27) + `measure_before.json`·`measure_after.json`·`after_part_d1/d3/d4.json`·`before_part_d0~d4.json`: `*_header_1024` · `*_header_1100` · `*_today_390` · `*_catalog_390` · `*_sites_390` · `*_calendar_390` · `*_records_390` · `*_live_390` · `*_today_1280` · 20화면 전수(390). `/workspace/screenshots/v3210_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(header_1024 · today_390 · catalog_chips_390 · sites_390 · calendar_390 · records_1280 · live_390).

### 남긴 판단

- **머리말은 1160px 아래에서 메뉴를 아랫줄로** — 1001~1160px 데스크톱은 왼쪽 레일을 그대로 두고 주 메뉴만 한 줄 아래로 내립니다(1000px 이하 기존 규칙과 같은 꼴). 레일의 붙는 자리(top)와 `scroll-padding-top` 도 머리말 높이(102px)에 맞췄습니다.
- **칩은 단일 선택 필터이므로 `aria-pressed`** — 탭(`role="tab"`)·라디오가 아닌 토글 버튼이라 누름 상태로 알립니다. 묶음마다 `true` 는 하나, 다시 그릴 때도 같은 규칙.
- **결과 수는 `aria-live="polite"` 만** — 게시판 `#bdCount` 와 같은 방식으로 두었습니다(글이나 입력을 방해하지 않게).
- **전환은 흐르는 전환 목록에 합류** — 새 눈금을 만들지 않고 기존 `--t-quick`·`--t-flow` 를 씁니다. reduced-motion 이면 1ms.
- 함께 살폈지만 그대로 둔 것: 지도 SVG 마커(자식 `.kr-halo` 에 이미 전환이 있음) · `.lo-switch` 트랙·손잡이(자체 전환 있음) · 11px 아래 글자(10.24px 바닥) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리) · 개발자 전용 `.dev-tabs`.

## 2026-12-20 10시 대규모 업데이트 (44.61) — 로그인·사진 갤러리 탭 키보드, 사진 전환 페이드, 손끝 44px·마감, 안내 문구 다듬기 — 로그인 창 탭 ARIA 연결 0 → 4 · ←/→·Home/End 0/4 → 5/5 · 갤러리 썸네일 Tab 정지점 5 → 1 · ←/→·Home/End 0/4 → 5/5 · 고른 뒤 초점 잃음 BODY → 썸네일 유지 · 사진 전환 페이드 none → cpFade .3s · 손끝 탭 42 · 썸네일 38 → 44px · 문구 9줄 907 → 827자(8.8%↓) — 캐시 `2026-12-20.4` · 검사 42개 — 「v3.209」

10시 대규모 회차(실행 10:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.208 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **겹침 창 안 탭 키보드(지난 회차 후속)**, **사진 전환 페이드**, **손끝 44px·마감**, **안내 문구의 군더더기**에서 찾았습니다.

### ① ⌨ 로그인 창 `.au-tabs` — Tab 정지점 2 · ←/→·Home/End 0/4 · ARIA 연결 0 → 4

- 실측(수정 전 v3.208 실서버, 390·1280): 로그인 창 탭 「로그인 · 바로 회원가입」은 `role="tab"` · `aria-selected` 만 있고 — 두 탭 모두 `tabIndex=0`(**Tab 정지점 2**) · `id` 없음 · `aria-controls` 없음 · `[role="tabpanel"]` **0** · ←/→·End·Home **4키 0/4**(초점·화면 그대로) · 탭 높이 **42px**.
- → `auth.js`: 탭에 `id="auTabLogin"` / `id="auTabSignup"` · `aria-controls="auForm"` · 활성 탭만 `tabindex="0"`, 나머지 `-1`(roving) · 폼을 `<div class="au-panel" id="auForm" role="tabpanel" aria-labelledby="…">` 로 감쌈 · `.au-tabs` `keydown`: **←/→ 이전·다음(끝에서 처음으로) · Home/End 처음·끝** → `switchTab` 으로 바로 전환 + 그 탭에 초점 · `switchTab` 이 `tabIndex` 와 패널 `aria-labelledby` 를 함께 갱신. `styles.css`: `.au-panel { display: grid; gap: 9px; min-width: 0; }` (원래 9px 간격 그대로).
- 실측(수정 뒤 로컬 v3.209, 390·1280): 활성 탭 Tab 정지점 **2 → 1**(`[0,-1]`) · 탭에서 Tab 한 번 → `#auEmail` · **5키 5/5**(→ 바로 회원가입: 제목 「이메일로 바로 가입합니다」 · 닉네임칸 · 버튼 「가입하고 시작하기」 · 패널 라벨 `auTabSignup` 이 함께 바뀜 → → 로그인(순환) ← 회원가입 End 회원가입 Home 로그인) · 클릭 전환 `[-1,0]` 그대로 · 키보드 초점 `outline solid 2px` · 390·1280 넘침 0 · 콘솔 오류 0.

### ② ⌨ 사진 갤러리 `.sg-thumbs` — Tab 정지점 5 · ←/→·Home/End 0/4 · 고르면 초점 BODY 로 잃음 → 썸네일 유지

- 실측(수정 전 v3.208 실서버, 390 도감 상세 모달 5장): 썸네일 5개가 모두 `tabIndex=0`(**Tab 정지점 5**) · `id` · `aria-controls` **0/5** · `[role="tabpanel"]` **0** · `.sg-shot` 은 `tabindex="0"` 만 있고 역할·이름 없음 · ←/→·End·Home **4키 0/4** · 썸네일에서 Enter 를 누르면 전체를 다시 그려서(`innerHTML`) **초점이 BODY(창 밖)로 잃음**(`activeInDialog: false`).
- → `gallery.js`: 갤러리마다 `uid` — `.sg-shot` `id="sgShot-N" role="tabpanel" aria-label="사진 보기 · 제목 (i/n)"` · 썸네일 `id="sgTh-N-k" role="tab" aria-controls="sgShot-N"` · 활성만 `tabindex="0"`(roving) · `thumbsEl` `keydown`: **←/→(순환) · Home/End** → `go(to)` + 옮긴 썸네일에 초점 · 장 수가 그대로면 버튼을 다시 만들지 않고 `is-active` · `aria-selected` · `tabIndex` 만 갱신(초점·이미지 깜빡임 방지) · 다시 그릴 때 초점 되돌림 · 활성 썸네일을 가로 띠 안으로(`thumbIntoView`, 페이지는 스크롤하지 않음).
- 실측(수정 뒤 로컬 v3.209, 390·1280): Tab 정지점 **5 → 1**(`[0,-1,-1,-1,-1]`) · **5키 5/5**(1→2→4→0→4 · 사진 번호 2/5… 함께 바뀜) · 초점은 썸네일 띠 안 · **Enter 뒤 초점 활성 썸네일(BUTTON) 유지** · 사진 무대 ←/→ 그대로 · 마우스 누르기 그대로 · 레드라이트 390 에서도 동작 · 1280 썸네일 **58×44**.

### ③ 🖼 사진 전환 페이드 — 넘겨도 다시 돌지 않음(none) → 넘길 때마다 cpFade .3s

- 실측(수정 전 v3.208 실서버, 390): `.sg-img` 에 `cpFade .3s` 가 있지만 첫 표시에만 돌고 — 썸네일로 사진을 넘기면 `getAnimations()` **none** (사진이 툭 바뀜).
- → `gallery.js`: `src` 가 바뀌고 이미 보이던 사진이면 `animation:none → offsetWidth → ''` 로 페이드를 다시 재생(`prefers-reduced-motion` 이면 건너뜀) · `styles.css`: `@media (prefers-reduced-motion: reduce) { .sg-img { animation: none; } }`.
- 실측(수정 뒤): 넘길 때마다 `cpFade running` · reduced-motion 이면 `none (0.001s)`.

### ④ 🖱 손끝 44px·마감 — 로그인 탭 42 → 44px · 갤러리 썸네일 50×38 → 50×44px

- 실측(수정 전): `.au-tab` 높이 **42px** · 전환 없음(`all 0s`) · `.sg-thumb` 390 **50×38px**. (사진 화살표는 이미 44×46.)
- → `.au-tab`: `min-height: 44px` · 호버(`hover:hover` 기기만) · 누름(`scale(.985)`) · 초점 테두리 · 전환 `.15s/.12s`. `.sg-thumb`(모바일 `50×44` · 데스크톱 `58×44`) · 호버 `opacity .95` · 누름(`scale(.96)`) · 초점 테두리.
- 실측(수정 뒤): 로그인 탭 **42 → 44px** · 썸네일 **50×38 → 50×44px**(1280 58×42 → 58×44).

### ⑤ ✍ 안내 문구 다듬기 — 9줄 907 → 827자(8.8%↓), 숫자·조건·동작은 그대로

- 달력 `82 → 76`(「한국천문연구원(KASI)과 IMO, NASA」→「KASI·IMO·NASA」 · 「밤하늘 달력」→「달력」) · 전국 지도 발치 `139 → 118`(「0~100점입니다 —」→「0~100점 —」, 「60점 이상을 「관측 좋음」으로 셉니다」→「60점 이상은 「관측 좋음」」, 「그렇게 적습니다」→「적습니다」) · 기록관 `83 → 78` · 공지사항 `67 → 66` · 마이페이지 `80 → 76` · 내가 찍은 하늘 `86 → 85` · 명소 주의문 `138 → 125` · 오늘 밤 목록 발치 `106 → 89` · 준비 가이드 발치 `126 → 114`. 60점 이상 · 0~100점 · 여름 1시간 55분/겨울 1시간 30분 · 「일몰 + 1시간 30분(여름엔 2시간)」 같은 숫자와 조건은 그대로.

### ⑥ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0(강화 마니산은 첫 응답이 20초로 느려 한 번 시간 초과 뒤 재시도 200 → 정상). 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로. 달력 천문 일정은 자료 그대로 확인(「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지).
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑦ 🔍 전수 점검

- 수정 전 v3.208 실서버 20화면 × 5기기 **문제 묶음 0**(남는 tiny 는 체크박스·`:focus-visible` 를 `::after` 로 덧댄 문장 속 링크 — 예전 회차와 같은 무해 항목) · 레드라이트 390 문제 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑧ ✅ 검증·배포

- 새 검사 `tools/test_v3209.py` **42검사**(판·소스 22 · 390 로그인 5 · 390 갤러리 6 · 1280 3 · 지켜진 것 6) — **로컬 42/42 · Vercel 42/42 · GitHub Pages 42/42**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3209` 42/42 · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3190` 35/35 · `test_v3187` 64/64.
- 기대값을 옮긴 곳: `test_v3187`~`test_v3208`(APP_PATCH 119 · 캐시 2026-12-20.4 · 표기 v3.209 · README 첫 절 10시 · 공지 181개 · 첫 공지 3.209) · `test_v3190`~`test_v3195` 단일 파일판 APP_PATCH(118→119) · `test_v3199` B9(공지 수 181) · `test_v3187` A13/A14/B12(「북동 84°」는 방위·고도).
- `sw.js` **`2026-12-20.4`** · 앱 **`v3.209`** (APP_PATCH 119) · 공지 **181개** · 코드 커밋 **`fed86da`** · 문서 **`cc324d0`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.209` + `2026-12-20.4`** · 핵심 11파일 해시 세 곳 동일(`4876b83218` app.js · `da6b1d8a2c` auth.js · `baf5ce69e9` gallery.js · `4dc80255a5` styles.css · `c5146d7b02` layout-mobile.css · `f211cfb0a6` sw.js · `81aac806e0` index.html · `b7e75a524f` mobile.html · `87cf3342ff` desktop.html · `eea3c94e93` data-notices.js · `c3564832a8` 패럴랙스지도.html) · 실서버 `test_v3209` **42/42**(Vercel) · **42/42**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3209/` — before(v3.208 실서버) ↔ after(v3.209 로컬) **54장**(27+27) + `before_part_*.json`(전수 점검): `*_today_390` · `*_auth_login_390` · `*_auth_tab_390` · `*_gallery_thumb_390` · `*_gallery_tab_390` · `*_today_1280` · `*_auth_login_1280` · `*_gallery_tab_1280` · 20화면 전수(390). `/workspace/screenshots/v3209_remote/` — `vercel_*` 10장 · `pages_*` 10장 = **20장**(today · mypage · auth_tab · calendar · records · mysky · gallery_tab 390 · today · auth_tab · gallery_tab 1280).

### 남긴 판단

- **탭은 클릭과 같은 길로 바로 바뀝니다** — 로그인 창·사진 갤러리 모두 화살표·Home/End 로 옮기면 그 탭을 즉시 활성화하고(자동 활성화 · WAI-ARIA 허용) 초점은 활성 탭/썸네일에 둡니다. 묶음마다 고른 탭 하나만 Tab 정지점(roving)이라 탭이 5개여도 Tab 은 한 번입니다.
- **썸네일은 다시 그리지 않고 표시만** — 장 수가 그대로면 버튼 요소를 유지해 초점이 사라지지 않고 이미지도 깜빡이지 않습니다. 장 수가 바뀌면(불러오는 중) 다시 그리되 초점을 되돌립니다.
- **사진 페이드는 넘길 때마다** — 첫 표시에만 돌던 `cpFade` 를 `src` 가 바뀔 때마다 다시 재생합니다. `prefers-reduced-motion` 이면 CSS·JS 모두 끕니다.
- **문구는 숫자·조건·동작을 지키고 설명만 줄였습니다** — 60점 이상 · 0~100점 · KST · 이메일 로그인 후 · 「일몰 + 1시간 30분(여름엔 2시간)」 은 손대지 않았습니다.
- 함께 살폈지만 그대로 둔 것: 개발자 전용 `.dev-tabs`(관리자만) · 허브 탭의 수동 활성화(←/→ 로 초점만 옮기고 Enter 로 엶 — WAI-ARIA 허용) · 11px 아래 글자(10.24px 바닥) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-20 08시 대규모 업데이트 (44.60) — 기능 찾기 ARIA 콤보박스, 탭 위젯 7종 키보드, 안내 문구 다듬기, 학습관 탭 페이드 — 기능 찾기 검색창·결과 목록·항목 ARIA 연결 0 → 6 · 탭 묶음 7종 Tab 정지점 26 → 7 · ←/→·Home/End 이동 0 → 전부 · 도감 End/Home 0/2 → 2/2 · 안내 5줄 428 → 370자(13.6%↓) · 학습관 탭 전환 none → learnIn .2s — 캐시 `2026-12-20.3` · 검사 49개 — 「v3.208」

08시 대규모 회차(실행 08:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.207 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 레드라이트 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **기능 찾기 결과의 화면 낭독기 연결(지난 회차 후속)**, **다른 화면·위젯 6종의 탭 키보드**, **학습관 탭 전환 페이드**, **안내 문구의 군더더기**에서 찾았습니다.

### ① 🔎 기능 찾기 — 화면 낭독기로 지금 고른 결과를 읽을 수 없던 것 → ARIA 콤보박스로 연결

- 실측(수정 전 v3.207 실서버, 390·1280): ☰ 더보기 「기능 찾기」 검색창(`#siteFind`)의 `role` · `aria-expanded` · `aria-controls` · `aria-autocomplete` · `aria-activedescendant` 가 **모두 없음(null)** · 결과 목록(`#siteFindList`)은 `role="list"` · 항목(`.mf-item`)에는 `role` · `id` · `aria-selected` 가 **없음** · 검색어 `달력` + ArrowDown 으로 `.is-act` 가 붙어도 화면 낭독기에는 아무것도 전달되지 않았습니다(지난 회차 남긴 후속).
- → `index.html`: `#siteFind` 에 `role="combobox"` · `aria-autocomplete="list"` · `aria-expanded="false"` · `aria-controls="siteFindList"` · `#siteFindList` 를 `role="listbox" aria-label="기능 찾기 결과"` 로. `sitefind.js` `render()`: 항목을 `id="mf-opt-N"` · `role="option"` · `aria-selected="false"` 로 그리고 결과 유무에 따라 `aria-expanded` 를 `true/false` 로 · `render()`·`reset()` 때 `aria-activedescendant` 지움. `wire()` `keydown`: ArrowDown/Up 으로 고른 항목에 `.is-act` 와 함께 **`aria-selected="true"`** · 검색창에 **`aria-activedescendant="mf-opt-N"`**.
- 실측(수정 뒤 로컬 v3.208, 390·1280): 검색창 `role="combobox"` · `aria-autocomplete="list"` · `aria-expanded="false"` · `aria-controls="siteFindList"` · 목록 `role="listbox"` · 항목 `role="option"` `id="mf-opt-0"` → `달력` 입력 → `aria-expanded="true"` · ArrowDown → `aria-activedescendant="mf-opt-0"` · 항목 `aria-selected="true"` · 초점은 검색창에 유지 → 결과 없는 검색어 → `aria-expanded="false"` · `aria-activedescendant` 지움 → Enter 로 이동하면 메뉴 닫힘 · `aria-expanded="false"` · `aria-activedescendant` 지움 · 검색어 비움.

### ② ⌨ 탭 위젯 7종 — 키보드 화살표·Home/End 0, Tab 정지점이 탭 수만큼(26개) → 묶음마다 1개(7개)

- 실측(수정 전 v3.207 실서버, 390·1280): 허브 탭만 v3.207 에서 고쳐졌고 다른 탭은 그대로였습니다 — 오늘 밤 장비 단계 `#tierTabs`(4탭, Tab 정지점 4 · ArrowRight×2·End·Home·ArrowLeft **0/5 이동**) · 도감 `.cat-tabs`(←/→ 는 되지만 **End/Home 0/2**) · 학습관 `.learn-tabs`(4탭 정지점 4 · 6키 **0/6**) · 교육 단계 `.learn-levels`(5탭 정지점 5 · 4키 **0/4**) · 천문학사 보기 `.history-views`(2탭 정지점 2 · 4키 **0/4**) · 실험실 계산기 `#labTabs`(4탭 정지점 4 · 4키 **0/4**) · 마이페이지 「내가 남긴 것」 `#mpTabs`(3탭 정지점 3 · 4키 **0/4**). 7묶음 Tab 정지점 합계 **26개**.
- → `app.js`(장비 단계·도감·실험실) · `learn.js`(학습관 탭·교육 단계·천문학사 보기) · `mypage.js`(내가 남긴 것) · `index.html`(실험실·마이페이지 초기 `tabindex`): 묶음마다 **한 묶음에 Tab 정지점 하나(roving tabindex — 고른 탭만 0, 나머지 −1)** · **←/→ 이전·다음(끝에서 처음으로) · Home/End 처음·끝** · 키보드로 옮기면 원래 클릭 경로를 그대로 불러 바로 활성화(`aria-selected` · 패널 전환) · 장비 단계는 다시 그려지므로 같은 단계 버튼에 초점을 돌려줌 · 도감 탭에 Home/End 추가.
- 실측(수정 뒤 로컬 v3.208): Tab 정지점 **26 → 7**(묶음마다 1개: `[0,-1,-1,-1]` · `[0,-1,-1,-1]` · `[0,-1,-1,-1,-1]` · `[0,-1]` · `[0,-1,-1,-1]` · `[0,-1,-1]`) · 장비 단계 **5/5**(쌍안경 → 망원경 → 스마트폰·카메라 → 맨눈 → 스마트폰·카메라, `state.equip` 함께 바뀜) · 도감 End → `tabQuiz` · Home → `tabObjects` **2/2** · 학습관 **6/6**(Q&A → 천문학사 → 실험실 → 교육과정 → 실험실 → 천문학사, 패널 전환 함께) · 교육 단계 **4/4**(중등 → 대학 심화 → 초등 → 대학 심화) · 천문학사 **4/4**(천문학자별 → 시대순 → 천문학자별 → 시대순) · 실험실 **4/4**(광학 → 시야 → 노출 → 시야, 패널 전환 함께) · 마이페이지 **4/4**(내 사진 → 내 댓글 → 내 게시글 → 내 댓글) · 키보드로 옮긴 탭 초점 표시 `outline solid 2px` · 마우스로 누르기도 그대로 · 1280 도감 End/Home · 학습관 End/Home · 실험실 ArrowRight 그대로.

### ③ ✍ 안내 문구 다듬기 — 5줄 428 → 370자(13.6%↓), 숫자·조건·동작은 그대로

- 전국 지도: 「머리 위 하늘 전체를 한 장에 펼칩니다. **은하수, 별, 행성, 달을** 누르면 **고도와 방위, 출몰 시각**이 열리고…」 (83자) → 「…은하수·별·행성·달을 누르면 고도·방위·출몰 시각이 열리고…」 (78자) · 게시판: 「관측 후기, 장비와 요령, 궁금한 것을 나눕니다. 글마다 👍 공감과 **댓글을 달 수 있습니다**.」 (83자) → 「관측 후기·장비·궁금한 것을 나눕니다. 글마다 👍 공감과 댓글.」 (67자) · 천문 뉴스: 「천문학 발견, 천체 현상, 로켓 발사, 우주탐사 소식을 **모았습니다**.」 (83자) → 「천문학 발견·천체 현상·로켓 발사·우주탐사 소식.」 (73자) · 실험실: 「등급과 거리 변환… **「별 점상 노출」에서** 노출을 바꾸면 별이 얼마나 늘어나는지 그림으로 보입니다.」 (94자) → 「등급·거리 변환… 노출을 바꾸면 **별이 늘어나는 모습을 그림**으로 보입니다.」 (80자) · 사용 설명서: 「**아래 카드에서** 필요한 기능을 누르면 그 화면으로 **바로 가고**, 버튼과 제스처는…」 (85자) → 「카드를 누르면 그 화면으로 바로 가고, 버튼·제스처는…」 (72자). 합계 **428 → 370자(13.6%↓)**. 숫자(89개·34곳 등)·조건(로그인 후·이메일 로그인 후)·동작(공감·댓글·원문 링크·인터넷이 끊겨도)은 그대로입니다.

### ④ 🌙 학습관 탭 전환 페이드 — 본문이 툭 바뀜(animation none) → 허브 탭과 같은 페이드(learnIn .2s)

- 실측(수정 전 v3.207 실서버, 390): 학습관 탭(교육과정 · Q&A · 천문학사 · 인터랙티브 실험실)을 바꾸면 본문 패널의 `animation-name` 이 **none** · `0s` — 허브 탭(`hubIn .22s`)·화면 전환(`viewIn .22s`)·실험실 패널(`fadeUp .3s`)과 달리 즉시 바뀌었습니다.
- → `styles.css` 끝: `.learn-panel:not([hidden]) { animation: learnIn .2s cubic-bezier(.22, 1, .36, 1) backwards; }` · `@keyframes learnIn`(opacity 0 · 6px 아래 → 제자리) · `@media (prefers-reduced-motion: reduce) { … animation: none; }`. 보이는 색·대비·자리와 레드라이트 모드는 그대로입니다.
- 실측(수정 뒤): 탭을 바꾸면 Q&A 패널 `animation: learnIn · 0.2s` · `prefers-reduced-motion: reduce` 에서는 `none`(0.001s) · 레드라이트 390 넘침 0 · 콘솔 오류 0.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0 → 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로. 달력 천문 일정은 자료 그대로 확인했습니다(「오늘 밤」 요약 카드는 달력과 같이 22시 기준 유지).
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑥ 🔍 전수 점검

- 수정 전 v3.207 실서버 20화면 × 5기기 **문제 묶음 0**(남는 tiny 는 체크박스·`:focus-visible` 를 `::after` 로 덧댄 문장 속 링크·데스크톱 검색칸 — 예전 회차와 같은 무해 항목) · 레드라이트 390 문제 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3208.py` **49검사**(판·소스 22 · 390 기능 찾기 6 · 390 탭 10 · 1280 4 · 지켜진 것 7) — **로컬 49/49 · Vercel 49/49 · GitHub Pages 49/49**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3208` 49/49 · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 47/48 · `test_v3196` 43/43 · `test_v3195` 37/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 44/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3130` 45/45. ⚠️ 미통과 4건은 이번 판과 무관 — `test_v3197` B14(금성 H −3.89등 — 날짜 의존) · `test_v3195` B1(외부 뉴스 제목 「크루-13」의 하이픈) · `test_v3192` B5(예보 없음 — Open-Meteo) · v3.205 회차에도 같은 날씨·날짜 의존 실패.
- 기대값을 옮긴 곳: `test_v3187`~`test_v3207`(APP_PATCH 118 · 캐시 2026-12-20.3 · 표기 v3.208 · README 첫 절 08시 · 공지 180개 · 첫 공지 3.208) · `test_v3190`~`test_v3195` 단일 파일판 APP_PATCH(117→118) · `test_v3199` B9(공지 수 179→180).
- `sw.js` **`2026-12-20.3`** · 앱 **`v3.208`** (APP_PATCH 118) · 공지 **180개** · 코드 커밋 **`abf6663`** · 문서 **`67bebfe`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.208` + `2026-12-20.3`** · 핵심 파일 해시 세 곳 동일(`51752925c0` app.js · `13c5ce1bdc` styles.css · `212e4efa40` sw.js · `09f93d99f0` index.html · `e49b49c1f3` mobile.html · `a862bca94b` desktop.html · `cf9cc54446` sitefind.js · `bd63d849d3` learn.js · `d181709a50` mypage.js · `26cb9070cd` data-notices.js · `63bc8a9faf` 패럴랙스지도.html) · 실서버 `test_v3208` **49/49**(Vercel) · **49/49**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3208/` — before(v3.207 실서버) ↔ after(v3.208 로컬) **68장**(before 34 + after 34) + `before_sweep.json` · `before_after.json`: `*_today_390/1280` · `*_sitefind_390/1280` · `*_tier_390/1280` · `*_catalog_tab_390/1280` · `*_learn_tab_390/1280` · `*_learn_levels_390` · `*_learn_fade_390` · `*_lab_tab_390/1280` · `*_mypage_tab_390` · 20화면 전수(390). `/workspace/screenshots/v3208_remote/` — `vercel_*` 11장 · `pages_*` 11장 = **22장**(today 390 · sitefind 390 · tier 390 · catalog_tab 390 · learn_tab 390 · lab_tab 390 · mypage_tab 390 · today 1280 · sitefind 1280 · tier 1280 · learn_tab 1280).

### 남긴 판단

- **ARIA 는 검색창 → 목록 → 항목을 한 줄로 잇습니다** — 검색창은 `role="combobox"` + `aria-controls="siteFindList"`, 목록은 `role="listbox"`, 항목은 `role="option"`(링크를 누르는 동작은 그대로) · 지금 고른 항목은 `aria-activedescendant` 와 `aria-selected` 로 함께 알립니다. 검색어를 지우거나 결과가 없거나 메뉴를 닫으면 `aria-expanded="false"` 와 함께 `aria-activedescendant` 를 지웁니다.
- **탭은 클릭과 같은 길로 활성화합니다** — 키보드 화살표·Home/End 로 옮기면 그 탭을 `click()` 해 원래 하던 일(패널 전환·장비 단계 변경·검색어 지우기·다시 그리기)을 그대로 불러 자동 활성화됩니다(도감 탭의 기존 방식과 같음). 묶음마다 고른 탭 하나만 Tab 정지점(roving)이라 탭이 5개여도 Tab 은 한 번입니다.
- **전환 페이드는 허브 탭과 같은 결로, 움직임은 최소로** — opacity 와 6px 만 .2s. `prefers-reduced-motion: reduce` 면 끕니다.
- **문구는 숫자·조건·동작을 지키고 설명만 줄였습니다** — 89개·34곳·👍 공감·댓글·이메일 로그인 후·인터넷이 끊겨도 같은 값과 조건은 손대지 않았습니다.
- 함께 살폈지만 그대로 둔 것: 허브 탭의 수동 활성화(←/→ 로 초점만 옮기고 Enter 로 엶 — WAI-ARIA 허용) · 로그인 창 `.au-tabs`·사진 갤러리 `.sg-thumbs` 의 탭(겹침 창 안, 키보드 Tab 은 v3.204 에서 지킴) · 11px 아래 글자(10.24px 바닥) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-20 06시 대규모 업데이트 (44.59) — ☰ 더보기 메뉴 키보드, 밤하늘 달력 격자 화살표 이동, 허브 탭 Home/End, 안내 문구 다듬기 — ☰ 더보기 메뉴를 키보드로 열면 초점이 메뉴 밖에 머물던 것 3/3 → 0/3 · 화살표·Home·End 7번에 0번 옮겨지던 초점 0 → 7 · Tab 30번에 메뉴 밖으로 6/10/10번(390/768/1280) → 0/0/0 · Escape 뒤 보이는 연 버튼으로 2/3 → 3/3(390 body → 하단 탭 「더보기」) · 메뉴에서 Enter 로 화면을 고르면 새 화면 제목에 초점 0/3 → 3/3 · 다시 열 때 스크롤 390 316 → 0 · 밤하늘 달력 화살표 6키 0 → 7/7 · 격자 Tab 정지점 31 → 1 · 판 고르기 칩 40 → 44px · 「현재」 칩 9.6 → 10.24px · 안내 5줄 366 → 329자 — 캐시 `2026-12-20.2` · 검사 45개 — 「v3.207」

06시 대규모 회차(실행 06:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.206 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구**를 **키보드로 ☰ 더보기 메뉴와 밤하늘 달력 격자를 다니는 길**, **허브 탭 Home/End**, **안내 문구의 군더더기**에서 찾았습니다.

### ① ⌨ ☰ 더보기 메뉴 — 키보드로 열면 초점이 메뉴 밖, 화살표·Home·End 0, Tab 이 메뉴 밖으로, Escape 뒤 초점 잃음

- 실측(수정 전 v3.206 실서버): `role="menu"` 인 ☰ 더보기 메뉴가 키보드와 어긋나 있었습니다 — 390·768·1280 모두 **키보드(Enter)로 열면 초점이 연 버튼에 그대로 남아** 메뉴 안 0/3 · 열린 메뉴에서 **ArrowDown×3 · ArrowUp · End · Home · ArrowDown 7번 중 초점이 옮겨진 0번**(0/7) · **Tab 30번 중 메뉴 밖으로 나간 횟수 390 6번 · 768 10번 · 1280 10번**(폰에서는 첫 Tab 이 떠다니는 쿠키·본문·건너뛰기 링크로 가 메뉴에 닿기 어려웠고, 데스크톱에서는 메뉴 너머 화면 뒤로 초점이 지나갔습니다) · **Escape 로 닫은 뒤 초점이 돌아갈 곳 2/3** (390 은 숨은 `#btnMore` 로 가 초점이 body 에 떨어짐) · 메뉴 안 링크를 Enter 로 골라 화면을 옮기면 **초점이 새 화면이 아니라 body(390)·연 버튼(768·1280)에** 머묾 0/3 · 메뉴를 내려 보다 닫고 다시 열면 **이전 스크롤 자리 그대로**(390 316 · 1280 31).
- → `app.js` `initNav`: 메뉴 안 보이는 조작 목록(`menuFocusables`)을 두고 — 키보드(`e.detail === 0`)로 열면 **메뉴 안 첫 조작(기능 찾기 검색창)** 으로 초점을 옮기고, 연 버튼에서 ArrowDown/ArrowUp 으로도 열 수 있습니다. 메뉴 안 **ArrowDown/ArrowUp 이 항목을 한 칸씩(끝에서 처음으로)** · **Home/End 처음·끝**(검색창에서는 글자 커서 그대로, 검색어를 넣어 결과가 떠 있을 때는 기능 찾기가 결과 사이를 옮김) · **Tab/Shift+Tab 은 메뉴 안에서 돕니다** · **Escape 는 지금 보이는 연 버튼(폰은 하단 탭 「더보기」, 데스크톱은 머리말 「더보기」)으로 초점을 돌려줍니다** · **다시 열면 scrollTop 0**(맨 위부터). `views.js` click 가로채기에서 메뉴 안 항목을 키보드로 고르면 `focusHead()` 가 새 화면 제목(`h2`, `tabindex="-1"`)으로 초점을 옮기고, `sitefind.js` 로 찾아 들어갈 때도 같습니다.
- 실측(수정 뒤 로컬 v3.207): 키보드로 열면 초점이 메뉴 안 `#siteFind` **3/3** · 화살표·Home·End **7/7** 이동(검색창 → 사용 설명서 → 관측 계획 → … → 앱으로 설치 → 검색창) · Tab 30번 메뉴 밖 **0/0/0** · Escape 뒤 보이는 연 버튼 **3/3**(390 `#tabMore` · 768·1280 `#btnMore`) · 메뉴에서 Enter 로 `관측 일정` → 새 화면 제목 「놓치면 아쉬운 하늘의 일정」 에 초점 **3/3** · 다시 열 때 scrollTop **0/0** · 검색어 `달력` 을 넣고 ArrowDown 을 누르면 예전처럼 기능 찾기 첫 결과에 `.is-act` 가 붙고 초점은 검색창에 남음 · 마우스로 열고 닫기·바깥 누름·항목 클릭 그대로.

### ② 🌙 밤하늘 달력 격자 — 31개 날짜 버튼이 Tab 정지점 31개, 화살표·Home·End·PageUp/PageDown 0

- 실측(수정 전 v3.206 실서버, 390·1280): 밤하늘 달력의 날짜 버튼 31개가 모두 Tab 정지점(31개)이라 **12월 1일에서 31일까지 Tab 30번**, 격자를 벗어나려면 **Tab 31번** · 날짜에 초점을 두고 **ArrowRight·ArrowDown·ArrowLeft·Home·End·PageDown 6키를 눌러도 초점이 옮겨진 0/6**.
- → `app.js` `renderSkyCal`·`initSkyCal`: 한 달에 **Tab 정지점은 날짜 하나(roving tabindex — 지금 달이면 오늘, 아니면 1일; 초점을 받은 날짜 기억)** · **←/→ 하루 · ↑/↓ 7일 · Home/End 그 주의 처음/끝(그 달 안) · PageUp/PageDown 이전/다음 달 같은 날짜(그 달에 없으면 말일)** — 일정이 있는 첫 달~마지막 달 안에서만 넘어갑니다 · 달을 옮기면 새 달의 그 날짜로 초점 · 날씨 예보가 도착해 달력이 다시 그려질 때도 초점이 있던 날짜에 초점을 돌려 줍니다 · Enter/Space 는 버튼 그대로라 그 날짜 밤으로 갑니다.
- 실측(수정 뒤 로컬 v3.207): 390·1280 모두 Tab 정지점 **31 → 1**(2026-12-20 하나만 `tabindex="0"`, 30개 `-1`) · **7키 7/7 이동**(12/20 → 12/21 → 12/22 → 12/29 → 12/28 → 12/21 → 12/26 → 12/20) · PageDown **2027년 1월 · 1월 20일 수요일** 로 이동(초점 유지) · PageUp **2026년 12월 · 12월 20일** 로 복귀 · 격자에서 Tab 한 번이면 바로 다음 D-Day 카드로 나감 · 콘솔 오류 0 · 넘침 0.

### ③ 🔖 허브 서브탭 Home/End — 「학습관」에서 End·Home 0/2 → 2/2

- 실측(수정 전 v3.206 실서버, 390): 허브 탭(관측 계획·커뮤니티·천문 학습관·우주 소식·자료)은 ArrowLeft/ArrowRight 로는 옮겨지는데 **Home/End 는 0/2**(그대로 학습관 탭) · → `views.js` `wireHubTabs` 에 Home(첫 탭)·End(끝 탭) 추가. 실측(수정 뒤): 학습관에서 **End → 우주 기록관 · Home → 학습관**, ArrowRight/ArrowLeft 그대로.

### ④ ✍ 안내·메뉴 문구 다듬기 — 5줄 366 → 329자(10.1%↓), 숫자·조건·동작은 그대로

- 구름 차트 안내(390): 「**막대 위 숫자** = 그 시각 구름양(%), **아래 숫자 띠** = 관측 지수…」 (72자) → 「위 숫자 = 그 시각 구름양(%), 아래 띠 = 관측 지수…」 (66자 · 1280 도 79 → 69자) · 사용 설명서 「더보기 주요 기능」 팁: 「**어디 있는지 모르겠으면** …에 낱말을 **넣으세요**」 (141자) → 「☰ 더보기 맨 위 「기능 찾기」에 낱말을 넣으면 **바로 찾습니다** …(설치할 때만)」 (130자) · ☰ 더보기 「떠다니는 우주 쿠키」 설명 「화면을 떠다니는 쿠키를 **보이거나 숨깁니다** · 하늘 화면에서는 숨김」 (36자) → 「화면 위 우주 상식 쿠키 · 하늘 화면에선 숨김」 (26자) · 「딥스카이 확장」 설명의 `+` 구분 두 곳을 `·` 로(숫자 11.6만·2,156만 그대로, 동작할 때 문구도 같게). 안내 5줄 합계 **366 → 329자**. 숫자·조건(22:00·16일·0~100점 등)·동작은 그대로입니다.

### ⑤ 🖱 ☰ 더보기 마감 — 판 고르기 칩 40 → 44px · 「현재」 칩 9.6 → 10.24px

- 실측(수정 전 v3.206): 메뉴 맨 아래 판 고르기 칩(`.mv-chip` 모바일·데스크톱·자동) 실제 높이 **40px**(손끝 기준 44px 아래) · 그 안 「현재」 표시(`.ver-now`) 글자 **9.6px**(사이트 글자 바닥 10.24px 아래 — 화면 전수에는 메뉴가 빠져 있어 그동안 세지 못했습니다). → `styles.css` `.mv-chip, .mq-btn { min-height: 44px }` · `.mv-chip .ver-now { font-size: .64rem }`. 실측(수정 뒤): 칩 **44px** · 「현재」 **10.24px** · 메뉴 항목 최소 높이 44px 그대로 · 메뉴 안 대비 AA 미달 0(390·1280 일반·레드라이트).

### ⑥ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0 → 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로. 달력 천문 일정은 자료 그대로 확인했습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑦ 🔍 전수 점검

- 수정 전 v3.206 실서버 20화면 × 5기기 **문제 묶음 0**(남는 tiny 는 체크박스·`:focus-visible` 를 `::after` 로 덧댄 문장 속 링크·데스크톱 검색칸 — 예전 회차와 같은 무해 항목) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑧ ✅ 검증·배포

- 새 검사 `tools/test_v3207.py` **45검사**(판·소스 17 · 390 메뉴 10 · 390 달력 6 · 1280 5 · 지켜진 것 7) — **로컬 45/45 · Vercel 45/45 · GitHub Pages 45/45**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3207` 45/45 · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 47/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3130` 45/45.
- ⚠️ 이번에 새로 돈 `test_v3132` **9실패** · `test_v3112` **3실패** 는 오래된 문구·치수를 기대하는 검사(달력 범례 「80+ 최상」·「오늘 밤」 시각 폭 등)로 수정 전 v3.206 실서버에서도 같은 실패(v3132 는 실서버 재실행으로 확인) — 이번 판과 무관합니다.
- 기대값을 옮긴 곳: `test_v3187`~`test_v3206` A1·A2(APP_PATCH 117 · 캐시 2026-12-20.2) · README 첫 절·표기 v3.207 · 공지 179개 · 첫 공지 3.207(`test_v3187` A16 · `test_v3200` A) · `test_v3194` A4(메뉴 설명 두 줄) · `test_v3206` A5(styles.css 끝 규칙 뒤 v3.207 절 확인).
- `sw.js` **`2026-12-20.2`** · 앱 **`v3.207`** (APP_PATCH 117) · 공지 **179개** · 코드 커밋 **`2f52eb2`** · 문서 **`004f0cc`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.207` + `2026-12-20.2`** · 핵심 파일 해시 세 곳 동일(`bd1b4cd737` app.js · `cac1c7967b` styles.css · `94f3e8ba17` sw.js · `cdb859006c` index.html · `bd1979a5bf` mobile.html · `5c7bd7da95` desktop.html · `cd3ead786d` sitefind.js · `fcee4c0206` views.js · `98a09eeebc` data-notices.js · `9607ed1550` 패럴랙스지도.html) · 실서버 `test_v3207` **45/45**(Vercel) · **45/45**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3207/` — before(v3.206 실서버) ↔ after(v3.207 로컬) **58장**(before 29 + after 29) + `before_sweep.json` · `before_after.json`: `*_menu_390` · `*_menu_arrow_390` · `*_menu_scroll_390` · `*_menu_1280` · `*_calendar_focus_390` · `*_calendar_focus_1280` · `*_learn_tab_390` · `*_cloud_hint_390` · `*_manual_tip_390` · 20화면 전수(390). `/workspace/screenshots/v3207_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(today 390 · menu 390 · menu_arrow 390 · calendar_focus 390 · manual_tip 390 · menu 1280 · calendar_focus 1280).

### 남긴 판단

- **키보드로 여는 길을 실제로 쓸 수 있게** — 메뉴는 Tab/Shift+Tab 을 안에서 돌리고 Escape 로 닫아 보이는 연 버튼으로 돌아갑니다. WAI-ARIA 메뉴 패턴처럼 Tab 으로 메뉴를 벗어나면 닫는 방식도 있지만, 이 메뉴는 검색창·계정·판 고르기까지 담은 큰 판이라 검사(겹침 창)와 같은 방식으로 Tab 을 가두었습니다.
- **달력 격자는 한 달에 Tab 한 번** — 날짜 버튼 31개를 그대로 두고 `tabindex` 만 하나만 0 으로(roving). 키보드 사용자는 화살표로 날짜를 옮기고 Enter 로 그 밤을 엽니다. 마우스·손가락 누르기는 그대로입니다.
- **문구는 숫자·조건·동작을 지키고 설명만 줄였습니다** — 22:00·16일·0~100점·강수확량 같은 값과 판정은 손대지 않았고, 시험 문구가 걸려 있는 다른 안내(오늘 밤 눈금·행성 표 발치·달력 힌트)는 그대로 두었습니다.
- 함께 살폈지만 그대로 둔 것: `#moreMenu` `role="menu"` 안의 검색창·계정 버튼 구조(검색이 있는 목록이라 지금 역할 표기를 유지) · 허브 탭 ArrowRight/ArrowLeft 의 수동 활성화(Enter 로 엶 — WAI-ARIA 허용) · 기능 찾기 결과의 `.is-act`(화면 낭독기 `aria-activedescendant` 는 후속) · 11px 아래 글자(10.24px 바닥) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-20 04시 대규모 업데이트 (44.58) — 지도 마커 가장 가까운 곳, 화면 제목 줄 나눔, 기록관 숫자–단위, 학습관 탭 이름 — 전국 관측 지수 지도 마커 점 한가운데를 눌러 다른 곳이 골라지던 것 390 시·도 1 · 명소 9 · 함께 15 → 0 · 0 · 4 · 360 2 · 11 · 19 → 0 · 0 · 4 · 1280 1 · 4 · 11 → 0 · 0 · 4(남은 4곳은 지역 점이 명소 점 위에 겹쳐 보이는 자리) · 손끝 넓이 24px 아래 390 시·도 3 → 0 · 명소 11 → 4 · 함께 24 → 13 · 360 두 줄 화면 제목 마지막 줄 한 낱말 10 → 0 · 기록관 「2019 년」「274 개」 2 → 0 — 캐시 `2026-12-20.1` · 검사 39개 — 「v3.206」

04시 대규모 회차(실행 04:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.205 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · 겹침 창 10종 안쪽 대비·누름 크기·작은 글자 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 **지도 마커의 누름 판정**, **화면 제목의 줄 나눔**, **기록관 카드의 숫자–단위**에서 찾았습니다.

### ① 🗺 전국 관측 지수 지도 마커 — 점 한가운데를 눌러도 다른 곳이 골라지던 것 → 0 (시·도 · 명소)

- 실측(수정 전 v3.205 실서버, 마우스로 점 가운데를 차례로 눌러 봄): 지도 마커(`.kr-pt`)마다 둔 투명 누름 원(`.kr-hit`, 26px)이 겹치면 **DOM 순서가 뒤인 마커가 위에 있어** — 390 **시·도 17곳 중 1곳(세종 → 다른 곳) · 관측 명소 34곳 중 9곳 · 함께 보기 51곳 중 15곳**이 점 한가운데를 눌러도 다른 마커가 골라졌습니다. 360 **2 · 11 · 19곳**, 1280 **1 · 4 · 11곳**. 1280 「함께 보기」의 대전시민천문대·부산시민천문대는 다른 마커 아래 완전히 가려 **누를 수 있는 넓이 0px**.
- → `kr-map.js` `onPick` 이 **누른 자리에서 가장 가까운 마커**(손끝 반경 20px = `PICK_PX 40`)를 고릅니다. 점(`.kr-dot`)·숫자(`.kr-num`)·이름표(`.kr-name`)를 직접 누르면 그 마커를 그대로. v3.202 의 누름 원(26px)·`sizeHits`·보이는 모습은 그대로입니다.
- 실측(수정 뒤): 가운데를 눌러 다른 곳이 골라지는 것 — **390 1 → 0(시·도) · 9 → 0(명소) · 15 → 4(함께)** · **360 2 → 0 · 11 → 0 · 19 → 4** · **1280 1 → 0 · 4 → 0 · 11 → 4**. 남은 4곳은 「함께 보기」에서 지역 점이 명소 점 위에 겹쳐 그려진 자리 — 눈에도 지역 점만 보이므로 지역을 고르는 것이 맞습니다.
- 손끝 반경 40px 환산 누름 넓이가 24px 아래인 마커 — 390 **시·도 3 → 0**(세종 17.8 → 24.3px · 서울 19.8 → 30.8 · 충북 21.0 → 32.5) · **명소 11 → 4**(가장 작은 제주 1100고지 3.7 → 15.3px) · **함께 24 → 13** · 360 **5 → 1 / 14 → 5 / 30 → 18** · 1280 **1 → 0 / 8 → 2 / 16 → 6**(0px 마커 2 → 0 · 대전시민천문대 17.4px · 부산시민천문대 19.5px).
- 가장자리(중심 +9px)를 눌러도 그 지역 · 이름표를 누르면 그 지역 · 키보드 Enter, 목록 클릭 그대로.

### ② 🔤 화면 제목(.section-head h2) 줄 나눔 — 360 두 줄 제목 10개 마지막 줄 한 낱말 → 0

- 실측(수정 전 v3.205 실서버, 360×800): v3.180 의 `h1, h2, .section-head h2 { text-wrap: pretty; }` 가 21px 화면 제목에도 덮어써, 두 줄 제목 10개가 마지막 줄에 한 낱말만 남았습니다 — 도감 「…전부 여기 / 있습니다」 27% · 준비·기록 「…로그로 / 남기세요」 31% · 내가 찍은 하늘 21% · 학습관 22% · 초보자 가이드 「…실패하지 않는 / 7단계」 17% · 관측 원리 30% · 기록관 22% · 뉴스 43% · 자료관 26% · 공지사항 30%. 390 에서도 3개(도감 27% · 가이드 17% · 자료관 26%).
- → `styles.css` 끝에 `.section-head h2 { text-wrap: balance; }` — 27.5px 첫 제목(`.hero-head h1`)은 v3.180 대로 `pretty` 를 둡니다.
- 실측(수정 뒤): 360 두 줄 제목 10개 마지막 줄 **17~43% → 77~100%** (마지막 줄 40% 아래 **10 → 0**) · 390 3개 **27/17/26% → 82/100/100%** · 줄 수 2 · 높이 56px 그대로 · 「오늘 밤」 첫 제목 2줄 70px 그대로 · 넘침 0.

### ③ 🔢 우주 기록관 카드 숫자–단위 — 「2019 년 4월 10일」·「274 개 확인」 → 「2019년 4월 10일」·「274개 확인」

- 실측(수정 전 v3.205 실서버): 기록관 28장 카드 머리의 큰 숫자(`.rec-value`)와 단위(`<em>`) 사이에 띄어쓰기가 들어가 **「2019 년 4월 10일 첫 사진」**(M87*) · **「274 개 확인 (2025년 3월)」**(토성)으로 읽혔습니다. 같은 화면의 「400개+」·본문 「274개」와 어긋났습니다.
- → `records.js` 자료를 `value: '2019년', unit: '4월 10일 첫 사진'` · `value: '274개', unit: '확인 (2025년 3월)'` 로.
- 실측(수정 뒤): 화면 「2019 년」「274 개」 **2 → 0** · 카드 머리 **「2019년 / 4월 10일 첫 사진」·「274개 / 확인 (2025년 3월)」** · 카드 28장 value 넘침 0.

### ④ 🏷 천문 학습관 허브 탭 묶음 이름 — 「실험실 · 가이드 · 용어 · 원리 · 기록관」 → 화면의 탭 이름 그대로

- 실측(수정 전): `nav.hub-tabs` 의 `aria-label` 이 「천문 학습관 — 실험실 · 가이드 · 용어 · 원리 · 기록관」 이라 눈에 보이는 탭 이름(학습관 · 초보자 가이드 · 용어사전 · 관측 원리 · 우주 기록관)과 달랐습니다.
- → `index.html` `aria-label="천문 학습관 — 학습관 · 초보자 가이드 · 용어사전 · 관측 원리 · 우주 기록관"`.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0 → 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」 **2026.12.20** 그대로. 달력 천문 일정은 자료 그대로 확인했습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑥ 🔍 전수 점검

- 수정 전 v3.205 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3206.py` **39검사**(판·소스 15 · 390 실측 12 · 1280 실측 5 · 지켜진 것 5 · 레드라이트 1 · 지도 누르기 실측) — **로컬 39/39 · Vercel 39/39 · GitHub Pages 39/39**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3206` 39/39 · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3194` 38/38 · `test_v3187` 64/64.
- 기대값을 옮긴 곳: `test_v3188`~`test_v3205` A1·A2(APP_PATCH 116 · 캐시 2026-12-20.1) · README 첫 절·표기 v3.206 · 공지 178개(`test_v3187`·`test_v3199`·`test_v3200`~`test_v3205`·`test_v3204` A9) · `test_v383` B4(토성 274개).
- `sw.js` **`2026-12-20.1`** · 앱 **`v3.206`** (APP_PATCH 116) · 공지 **178개** · 코드 커밋 **`f6f4318`** · 문서 **`6b5cd60`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.206` + `2026-12-20.1`** · 핵심 아홉 파일 해시 세 곳 동일(`65bf4b51a6` app.js · `1e6a234ce6` styles.css · `569598f4d6` kr-map.js · `8c5024573f` sw.js · `e47d372149` data-notices.js · `a1924cc511` index.html · `8ed75794bd` mobile.html · `35c9aa3538` desktop.html · `11b1a382de` records.js) · 실서버 `test_v3206` **39/39**(Vercel) · **39/39**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3206/` — before(v3.205 실서버) ↔ after(v3.206 로컬) **80장**(before 40 + after 40) + `before_sweep.json`: `*_map_region/site/both_390/1280` · `*_records_top_390/1280` · `*_catalog_head_390/1280/360` · `*_guide_head_360` · 20화면 전수(before·after 각 390). `/workspace/screenshots/v3206_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(catalog_head 360 · map_region·both 390 · records_saturn 390 · today 390 · map_both 1280 · records_m87 1280).

### 남긴 판단

- **보이는 마커·제목·카드 모양은 그대로** — 바뀐 것은 누른 자리를 누가 가져가는가(가장 가까운 마커) · 21px 화면 제목의 줄 나눔(balance) · 기록관 두 카드의 숫자–단위 띄어쓰기뿐입니다.
- **「함께 보기」에서 남은 4곳**은 지역 점이 명소 점 위에 겹쳐 눈에도 지역만 보이는 자리라, 그 점을 누를 때 지역이 골라지는 것이 맞다고 보아 그대로 두었습니다. 제주도처럼 명소 점끼리 가까운 곳은 가장 가까운 마커가 골라지고, 지도 아래 목록에서도 고를 수 있습니다.
- 27.5px 첫 제목(`.hero-head h1`)에는 v3.180 의 판단대로 `pretty` 를 유지했습니다(balance 는 21px 화면 제목에만).
- 함께 살폈지만 그대로 둔 것: ☰ 더보기 `role="menu"` 화살표 키 이동 · 「관측 명소 34」·「함께 보기」의 빽빽한 제주 명소 3~4곳(가장 가까운 마커로는 고를 수 있음) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리) · 11px 아래 글자(10.24px 바닥).

## 2026-12-20 02시 대규모 업데이트 (44.57) — 겹침 창 안 링크 손끝 30px, D-Day 카드의 밤·시각·지수, 화면 랜드마크 이름, 360 요약 카드 근거 줄 — 「자료 출처 및 라이선스」 창 출처 링크 58개 중 24px 아래 40 → 0 · 상세 창 「원본 보기 ↗」 누름 높이 18 → 31px · 사분의자리 D-Day 카드 「그날 23:00」 → 「그날 03:00」 · 잘못된 밤(1/4) 지수·점프 → 그 밤(1/3) 지수·03:00 점프 · 화면 랜드마크 이름 13/20 → 20/20 · 360 「오늘 밤」 관측 지수 근거 줄 두 줄 33 → 14px — 캐시 `2026-12-20.0` · 검사 39개 — 「v3.205」

02시 대규모 회차(실행 02:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.204 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0(`.grad`·버튼 그라디언트 제외) · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 그동안 화면 전수에서 빠져 있던 **겹침 창 안 링크의 손끝 크기**, **D-Day 카드가 자료의 `night`·`at`(가장 잘 보는 밤)을 읽지 않던 것**, **이름 없는 화면 랜드마크 7개**, **360 좁은 화면에서 구름 예보가 있을 때 두 줄로 접히던 관측 지수 근거 줄**에서 찾았습니다.

### ① 🖱 겹침 창 안 링크 손끝 — 「자료 출처 및 라이선스」 58개 중 24px 아래 40 → 0 · 상세 창 「원본 보기 ↗」 18 → 31px

- 실측(수정 전 v3.204 실서버, 390·1280): 화면 전수(`section[data-view]`)에는 겹침 창 안쪽이 빠져 있어 여기까지 세지 않았습니다. `#licOverlay` 안 출처 링크 58개(`a.lic-n` 22px · `a.lic-tag-l` 23px) 중 **actual 누름 높이 24px 아래 40개**(390·1280 모두) · 상세 창 사진 갤러리의 「원본 보기 ↗」(`a.sg-link`) **17~18px**(1개, 390·1280).
- → `styles.css` 끝에 v3.201 `.inline-link`·`.link-btn` 과 같은 방식 — `a.lic-n, a.lic-tag-l, a.sg-link, a.cp-link` 에 `position: relative`, `::after` 로 위아래 **30px 누름 면**을 덧댑니다. 보이는 글자 크기·줄·자리는 그대로.
- 실측(수정 뒤): 390·1280 모두 **58개 누름 높이 30~31px · 24px 아래 0** · 「원본 보기 ↗」 **18 → 31px(390) · 18 → 30px(1280)** · 글자는 22/23px 그대로 · 창 가로 넘침 0.

### ② 🌠 D-Day 카드의 밤·시각·지수·점프 — 자료의 `night`·`at` 을 읽어 「그날 03:00」·그 밤 지수로

- 실측(수정 전 v3.204 실서버, 390·1280): 자료(`data.js`)에 「그 현상을 가장 잘 보는 밤」이 `night`·`at` 으로 적힌 일정 4건 가운데 **사분의자리(1/3 밤 03:00)** 카드가 「**그날 23:00** 하늘로 →」·관측 지수도 **1/4 밤** 기준(75점) · 누르면 **2027-01-04 23:00** 으로 이동(실제는 1/4 새벽 03:00 = 1/3 밤). **수성 서방최대이각(3/16 밤 05:00)** 도 「그날 21:00」·3/17 밤 지수 · **작은곰자리 유성우(12/23, 12/22 밤이 좋다고 본문에 적힘)** 도 「그날 23:00」·12/23 밤 지수로 어긋났습니다. 「오늘 밤」의 빠른 칩(`qaNight`, v3.168)만 같은 자료의 `night`·`at` 을 쓰고 있었습니다.
- → `events.js` 에 `bestNight(e)`(자료에 `night` 가 있으면 그 밤·`at || 22:00`, 없으면 지금까지의 규칙) · `shownDate(e)`(새벽 시각은 다음 날 새벽 — `app.js` `nightDateFor` 와 같은 규칙) · `whenLabel(e)`(열리는 날짜가 일정 날짜와 같으면 「그날」, 다르면 「12/22」) 을 두고 D-Day 카드 글자·관측 지수·점프·`aria-label`·`DDay.list()` 가 모두 이를 씁니다.
- 실측(수정 뒤): 사분의자리 카드 **「그날 23:00」 → 「그날 03:00 하늘로 →」** · 지수 = `nightScore('2027-01-03')`(그 밤) · 누르면 **2027-01-03 03:00**(라이브 시계 03:00, 복사점 조준) · 수성 **「그날 05:00」** · 쌍둥이자리 **「12/14 22:00」** · 작은곰자리 **「12/22 22:00」** · 다른 일정(금성 02:58 · 동지 05:50 · 보름달 21:00 등) 글자 그대로.

### ③ 🏷 화면 랜드마크 이름 — 20개 화면 중 이름 있는 `section` 13/20 → 20/20

- 실측(수정 전 v3.204): 허브 4묶음(`관측 계획`·`커뮤니티`·`천문 학습관`·`우주 소식 · 자료`)에 속한 13개 화면의 `section[data-view]` 에는 `aria-label` 이 있는데, **「오늘 밤」·「라이브 하늘」·「전천 지도」·「도감」·「촬영 · 광학 계산기」·「사용 설명서」·「마이페이지」 7개**에는 없어 낭독기 랜드마크 목록에서 이름 없이 빠졌습니다.
- → `index.html` 의 `section[data-view]` 7곳에 화면 이름 `aria-label` 추가(빌드가 mobile·desktop·단일 파일판에 함께 반영).
- 실측(수정 뒤): 20개 화면 모두 이름 있음 **13 → 20/20** (`오늘 밤` · `라이브 하늘` · `전천 지도` · `도감` · `촬영 · 광학 계산기` · `사용 설명서` · `마이페이지`).

### ④ 📱 360 「오늘 밤」 관측 지수 근거 줄 — 두 줄 33 → 14px (예보가 있을 때)

- 실측(수정 전 v3.204 실서버, 360×800): 요약 카드의 관측 지수 근거(`#heroScoreBasis`, 11.2px)가 「**밤 평균 구름 24% · 달 83%**」일 때 열 폭 117px 에서 두 줄(**33px**)로 접혔습니다(구름 예보가 없을 때는 한 줄이라 그동안 일부 점검에서 빠짐). 390 이상은 한 줄(15px).
- → `layout-mobile.css` 380px 아래 묶음 — 근거 줄 10.56px(`.66rem`)·간격 2px·자간 −.03em · 두 간격(요약 격자·달 그림–이름) 8 → 3px. 달 그림 54px·달 줄 11.84px(`.74rem`)·글자 바닥(v3.199 10.2px)은 그대로입니다.
- 실측(수정 뒤): 360 근거 줄 **33 → 14px (한 줄)** · 열 폭 117 → 127px · 요약 카드 높이 **937 → 918px** · 글자 10.56px · 달 줄 19px 높이·11.84px 그대로 · 달 그림 54px · 넘침 0.

### ⑤ 📅 일정·정보 최종 확인일 2026.12.20 — 명소 34곳 정상 34 · Supabase 대기 0/0/0

- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0 → 달력 「일정 최종 확인일」·명소 「정보 최종 확인일」을 **2026.12.20** 으로 올렸습니다. 달력 천문 일정은 자료 그대로 확인했습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 게시판 시드 글과 시험 사진 「소세지」는 그대로 두었습니다.

### ⑥ 🔍 전수 점검

- 수정 전 v3.204 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3205.py` **39검사** — **로컬 39/39 · Vercel 39/39 · GitHub Pages 39/39**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3205` 39/39 · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 47/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `test_v3139` 74검사 중 실패 1 · `test_v3172` 40/41.
- ⚠️ 미통과 5건은 이번 판과 무관한 날짜·날씨 의존(수정 전 v3.204 실서버도 같음) — `test_v3197` B14(금성 H −3.89등 — 날짜 기준 거리·등급) · `test_v3192` B5(예보 없음 — Open-Meteo) · `test_v3191` E1(밤이라 「낮」 칩 없음) · `test_v3139` E9(동지 05시 칸) · `test_v3172` B15(1024×768 결과 카드 아래 3px).
- 기대값을 옮긴 곳: `test_v3188`~`test_v3204` A1·A2(APP_PATCH 115 · 캐시 2026-12-20.0) · README 첫 절·표기 v3.205 · 공지 177개(`test_v3184`~`test_v3187`·`test_v3200`~`test_v3204`) · 최종 확인일 2026.12.20(`test_v3188` A10 · `test_v3199` B9 · `test_v3200` A15 · `test_v3201` E1 · `test_v3202` E1 · `test_v3203` F1 · `test_v3204` A13) · `test_v3182` A2·`test_v3150` A6 캐시 날짜 꼴(2026-12-20 허용) · `test_v3192` A6(events.js `shownDate`).
- `sw.js` **`2026-12-20.0`** · 앱 **`v3.205`** (APP_PATCH 115) · 공지 **177개** · 코드 커밋 **`e8a15ad`** · 문서 **`1dbfcec`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.205` + `2026-12-20.0`** · 핵심 여덟 파일 해시 세 곳 동일(`ba4b26ff4a` app.js · `9680f38002` styles.css · `391f8598df` kr-map.js · `5e5454df33` sw.js · `20661aee0d` data-notices.js · `f1c4670c57` index.html · `a4d9062a2d` mobile.html · `68df8fb7e7` desktop.html · `74fd26ef5b` events.js · `dd236bc1a5` layout-mobile.css) · 실서버 `test_v3205` **39/39**(Vercel) · **39/39**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3205/` — before(v3.204 실서버) ↔ after(v3.205 로컬) **58장**(before 29 + after 29) + `before_sweep.json` · `before_after.json`: `*_dialog_license_390/1280` · `*_dialog_detail_390/1280` · `*_dday_quad_390/1280` · `*_today_360_summary` · 20화면 전수(before·after 각 390). `/workspace/screenshots/v3205_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**.

### 남긴 판단

- **보이는 모습은 그대로, 겹침 창 안 링크의 누름 높이만** — 글자 크기·줄·링크 자리 그대로 `::after` 30px 만 덧댔습니다(v3.201 문장 속 링크와 같은 방식).
- **D-Day 카드는 자료의 `night`·`at` 을 「오늘 밤」 빠른 칩과 같은 규칙으로** — 자료(`data.js`)는 손대지 않고 `events.js` 만 고쳤습니다. `night` 없는 일정의 글자·시각·점프는 그대로입니다.
- 함께 살폈지만 그대로 둔 것: 로그인·게시판 등 다른 겹침 창(이번 실측에서 24px 아래 조작 0) · ☰ 더보기 `role="menu"` 화살표 키 이동 · 11px 아래 글자(10.24~10.88px — v3.199 바닥) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-19 23시 대규모 업데이트 (44.56) — 겹침 창 키보드 지킴이, 닫으면 초점 되돌림, 데스크톱 슬라이더 누름 높이 — 겹침 창([role=dialog][aria-modal=true]) Tab/Shift+Tab 창 밖으로 15~25번 → 0(9종 × 390·1280) · 닫을 때 연 버튼으로 초점 7/20 → 20/20 · 데스크톱 슬라이더 7개 누름 높이 16~22 → 25~26px · 공감 버튼 title 오타 「취소합니땀」 → 「취소합니다」 — 캐시 `2026-12-19.9` · 검사 33개 — 「v3.204」

23시 대규모 회차(실행 23:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.203 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 · 대비 AA 미달 0 · `audit_v3152` 0 · `audit_flows_1213` 30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 **키보드로 겹침 창 안에 머무는 길**, **닫은 뒤 연 버튼으로 돌아오는 초점**, **마우스로 누르는 슬라이더 높이**에서 찾았습니다.

### ① ⌨ 겹침 창 9종의 Tab/Shift+Tab — 창 밖으로 빠지던 것 15~25번 → 0

- 실측(수정 전 v3.203 실서버, 390·1280): `<div class="modal-card" role="dialog" aria-modal="true">` 같은 겹침 창 9종에서 Tab 25번 중 창 밖으로 나간 횟수 — **상세 창 `#modal` 11/25 · Shift+Tab 6/6**(app.js 에 상세 창 전용 갇힘 목록이 있었지만 `offsetParent !== null` 로 거르다가 `position:fixed` 인 사진 좌우 화살표 `.sg-arrow` 를 목록에서 빼 버려, 닫힌 `<details>` 속 링크를 마지막으로 잡고 그다음 Tab 이 밖으로 나갔습니다) · **밤하늘 카드 `#nightCardModal` 24/25 · 뉴스 상세 `#newsModal` 22/25 · 피드백 `#feedbackDrawer` 21/25**(밖으로 나간 뒤에는 Esc 도 닫히지 않았습니다) · **로그인 `#authModal` 20/25 · 게시글 `#bdModal` 21/25 · 사진첩 `#msModal` 24/25 · 공유 카드 `.bwshare` 25/25**(열림 직후에도 초점이 창 밖에 남음) · 라이선스 `#licOverlay` 만 0/25.
- → `app.js` 맨 아래 **SkyDialog 한 곳**이 Tab/Shift+Tab 을 맡습니다. 지금 화면에 뜬 `[role="dialog"][aria-modal="true"]` 창 중 맨 위 하나를 고르고(공유·우주 쿠키·AI 드로어·자료 라이트박스 포함), `getClientRects()` 와 computed style 로 보이는 조작만 목록에 넣어(닫힌 `<details>` 안쪽 링크는 빼고 · `position:fixed` 화살표도 포함 · `tabindex="-1"` 제외) 처음/끝에서 반대쪽으로 돕니다. 초점이 밖에 있으면 처음으로 끌어옵니다. 상세 창 전용 목록은 걷어 냈습니다.
- 실측(수정 뒤): 9종 × 390·1280 모두 **Tab 25회 · Shift+Tab 6회 창 밖 0** · 상세 창은 사진 6장 갤러리(좌우 화살표·썸네일 6)·🎯·즐겨찾기·유래 토글·원리 접기를 돌고 닫기 버튼으로 돌아옵니다.

### ② ↩ 창을 닫으면 연 버튼으로 초점 되돌림 — 20곳 중 7곳 → 20/20

- 실측(수정 전): 연 버튼에 키보드 초점을 두고 Enter 로 열었다가 Esc 로 닫은 뒤 그 버튼에 초점이 돌아왔는지 — **상세·밤하늘 카드·라이선스(+공유 1280 한 곳) 7/20** 만 돌아오고, **뉴스 상세 · 공유 카드(390) · 피드백 · 로그인 · 게시글 · 사진첩 · AI 드로어**는 초점이 `body` 로 흘러 키보드·낭독기 사용자는 처음부터 다시 Tab 해야 했습니다(뉴스·공유·피드백·로그인·게시글·사진은 연 요소를 기억하지도 않았고, 초점을 되돌리는 닫기 함수는 `SkyHist.dismiss` 가 닫기 함수를 `true` 로 한 번 더 부르며 기억을 먼저 지우는 곳도 있었습니다).
- → `SkyDialog.remember()/restore()` 추가 — 공유 창은 **열리면 닫기 버튼으로 초점**을 옮기고(전에는 창 뒤에 그대로), 뉴스(`news.js`) · 피드백(`feedback.js`) · 로그인(`auth.js` — openPanel 포함) · 게시글·글쓰기(`board.js`) · 사진·올리기(`mysky.js`) · 우주 쿠키·AI·라이트박스(`space-ui.js`)가 닫을 때 연 요소로 되돌립니다(기록 칸 정리 `SkyHist.dismiss` 보다 되돌림이 먼저 · ☰ 더보기 메뉴 항목에서 연 창은 닫힌 메뉴 안이라 보이니 않는 대신 보이는 메뉴 버튼 `#btnMore`·모바일에선 `#tabMore` 로). 브라우저 뒤로 가기(`fromHistory === true`)로 닫힐 때는 되돌리지 않습니다.
- 실측(수정 뒤): **20/20** (상세 → 추천 카드 · 밤하늘 카드 → 카드 저장 · 뉴스 → 기사 카드 · 라이선스 → 전체 출처 버튼 · 로그인 → 내 계정 로그인 버튼 · 게시글 → 글 카드 · 사진 → 사진 카드 · 공유·피드백·AI → ☰ 더보기 / 더보기 탭).

### ③ 🖱 데스크톱(마우스) 슬라이더 7개 — 실제 닿는 높이 16~22 → 25~26px (WCAG 2.2 AA 24×24)

- 실측(수정 전 v3.203 실서버, 1280 · `elementFromPoint` 로 위아래 훑어 잰 실제 누름 높이): 폰(터치)은 v3.81 에서 30~34px 로 키웠지만 데스크톱은 그대로라 — 라이브 ⚙ 조작 **방위 `#liveAz` · 고도 `#liveAlt` · 시야 `#liveFov` 18px**(상자 6px) · **격자 진하기 `#liveGrid` 16px** · 관측 로그 **시상 `#logSeeing` · 투명도 `#logTrans` 22px** · 실험실 **노출 시간 `#exSecs` 16px** — **7개 모두 24px 아래**.
- → `styles.css` 끝에 `@media (hover: hover) and (pointer: fine)` 한 묶음 — `.live-field` 슬라이더 높이 26px · 위아래 여백 −8px(막대는 6px 트랙 의사 요소로 옮기고 손잡이는 18px 그대로 가운데) · `.live-grid-range` 26px · 여백 −5px · `.log-form` 26px · 여백 −2px · `.ex-preview-range` 26px · 여백 −2px −6px. 차지하는 줄 높이는 그대로입니다.
- 실측(수정 뒤): 7개 모두 **18/18/18/16/22/22/16 → 26/26/26/26/25/25/26px** · 24px 아래 **7 → 0** · 문서 높이 라이브 1942 · 계획 1690 · 실험실 1793 그대로 · 키보드 → 키로 방위가 바뀌는 조작 그대로 · 360·390·768·1024 가로 넘침 0.

### ④ ✍ 게시판 공감 버튼 title 오타 — 「다시 누르면 공감을 취소합니땀」 → 「취소합니다」

- 실측(수정 전): 게시글 상세 창 👍 공감 버튼의 `title`(길게 누르거나 가리키면 보이는 안내)이 「취소합니땀」.
- → `board.js` 한 글자 고침.

### ⑥ 🔍 전수 점검

- 수정 전 v3.203 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0. Supabase `pending_moderation_count()` **0 / 0 / 0**. 달력 일정 최종 확인일 **2026.12.19** · 명소 정보 최종 확인일 **2026.12.19** 그대로.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3204.py` **33검사**(판·소스 15 · 390 대화상자 실측 6 · 1280 실측 4 · 폭별 5 · 레드라이트 1 · 지켜진 것 2) — **로컬 33/33 · Vercel 33/33 · GitHub Pages 33/33**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3204` 33/33 · `test_v3203` 48/48 · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 47/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `test_v3139` 74/74 · `test_v3172` 40/41.
- ⚠️ 미통과 4건은 이번 판과 무관한 날짜·날씨 의존(수정 전 v3.203 실서버도 같음) — `test_v3197` B14(금성 H −3.79등 — 12/19 현재 거리·등급 기준, 실서버 v3.203 도 −3.79) · `test_v3192` B5(예보 없음 — Open-Meteo) · `test_v3191` E1(밤이라 「낮」 칩 없음) · `test_v3172` B15(1024×768 결과 카드 아래 3px).
- 기대값을 옮긴 곳: `test_v3187`~`test_v3203` A1·A2(APP_PATCH 114 · 캐시 2026-12-19.9) · README 첫 절(v3.204) · 표기 v3.204 · 공지 176개 (`test_v3199` B9 · `test_v3200` A15 · `test_v3201` A10 · `test_v3202` A6 · `test_v3203` A9).
- `sw.js` **`2026-12-19.9`** · 앱 **`v3.204`** (APP_PATCH 114) · 공지 **176개** · 코드 커밋 **`913f100`** · 문서 **`f086c8e`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.204` + `2026-12-19.9`** · 핵심 여덟 파일 해시 세 곳 동일(`1a5fdc02fd` app.js · `203a454062` styles.css · `180a43f841` kr-map.js · `e4db846d26` sw.js · `afe94f98aa` data-notices.js · `93628352d7` index.html · `400a1498ae` mobile.html · `c4cea82ea7` desktop.html) · 실서버 `test_v3204` **33/33**(Vercel) · **33/33**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3204/` — before(v3.203 실서버) ↔ after(v3.204 로컬) **62장**(before 31 + after 31) + `before_sweep.json`: `*_dialog_detail/nightcard/news/share/feedback_390`(before·after) · `*_dialog_detail/news/share_1280` · `*_slider_live/plan/lab_1280` · 20화면 전수(before·after 각 390). `/workspace/screenshots/v3204_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(today 390 · dialog detail/news/share/feedback 390 · slider live/plan 1280).

### 남긴 판단

- **보이는 모습은 그대로, 키보드로 머무는 길과 누름 높이만** — 창의 자리·크기·글자·막대 6px·손잡이 18px 그대로 두고 Tab 갇힘·초점 되돌림·슬라이더 상자 높이만 바꿉니다.
- 차트 기둥·검색 입력칸 위임(데스크톱 `#searchInput`·`#glossSearch` 18px — 상자 `.search-box` 를 누르면 입력칸에 커서가 가는 길, v3.201)은 그대로 두었습니다.
- 함께 살폈지만 그대로 둔 것: ☰ 더보기 `role="menu"` 의 화살표 키 이동(지금은 Tab 으로 항목을 지나갑니다) · 11px 아래 글자(10.24~10.88px — v3.199 바닥) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-19 20시 대규모 업데이트 (44.55) — 키보드로 닿는 추천 카드, 읽히는 입력칸 안내 글자, 제목 바로잡기 — 「오늘 밤 맨눈 추천」·「지금 볼 수 있는 것」 포인터 전용 조작 390 3 · 1280 11 → 0(`role=button`·`tabindex`·Enter/Space) · 입력칸 안내 글자(::placeholder) 대비 3.99~4.37 → 5.17~5.66:1 (18/18 AA · 레드라이트 4.06~4.51 → 5.05~5.61) · 관측 원리 제목 「왜 행성은 반짝이고 별은 반짝이는가」 → 「왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반」 — 캐시 `2026-12-19.8` · 검사 48개 — 「v3.203」

20시 대규모 회차(실행 20:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.202 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · 대비 AA 미달 0 · `audit_v3152` **0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 **키보드·낭독기로 닿는 조작**, **입력칸 안내 글자의 대비**, **본문과 어긋난 제목**에서 찾았습니다.

### ① ⌨ 「오늘 밤 맨눈 추천」 카드(`.top3-item`) 3장 — 포인터로만 닿던 카드를 진짜 버튼으로 (390 · 1280)

- 실측(수정 전 v3.202 실서버): 요약 카드의 「오늘 밤 맨눈 추천」 3장은 `<div class="top3-item">` 에 `cursor:pointer` 와 `click` 핸들러만 있어 **Tab 으로 닿지 못했고**(키보드·낭독기에서 없는 조작), 가리켜도 테두리가 바뀌지 않았습니다.
- → `role="button"` · `tabindex="0"` · `keydown` Enter/Space → `openObject(...)` (누를 때와 같은 상세 창). 가리킴(`:hover`) · 포커스(`:focus-visible` 2px 실선) 테두리와 누름(`:active` scale .995 · opacity .94 — v3.184 큰 카드 눈금) 반응도 붙였습니다. 진짜 버튼이 되면서 `test_v3194` 폰 누름 전수가 새 버튼을 세어 `:active` 반응을 묻게 되어(37/38), 누름 규칙까지 넣어 38/38 로 맞췄습니다.
- 실측(수정 뒤): 3장 모두 `role=button` · `tabindex=0` · 포커스를 주면 `outline 2px solid rgb(255, 212, 121)` · **Enter → 「안드로메다 은하」 상세 창** · Esc 로 닫힘 · **2번 카드 Space → 그 카드의 천체 상세 창** · 카드 높이 **69px(390) · 70.6px(1280) 그대로** · 문서 높이 8,103 · 5,008 그대로 · 넘침 0.

### ② 🛰 라이브 하늘 「지금 볼 수 있는 것」(`.iv-item`) 8개 — 같은 버튼으로 (1280)

- 실측(수정 전 v3.202 실서버): 데스크톱 라이브 하늘의 「지금 볼 수 있는 것」 8칩은 `<span class="iv-item">` 에 `click` 만 있어 **포인터로만** 그 방향으로 시선이 갔습니다(390 은 이 목록이 없는 판).
- → `role="button"` · `tabindex="0"` · `#liveInView` 에 `keydown` 위임(Enter/Space → `aimAt`) · 포커스 테두리 · 누름(`:active` scale .97 · opacity .82 — 칩 눈금).
- 실측(수정 뒤): 8개 모두 `role=button` · `tabindex=0` · 포커스 테두리 `2px solid` · **Enter → 시야 중앙 「달 · 남 66°」 → 「삼각형자리 은하 · 남서 82°」** 로 바뀜 · **Space → 「알키오네 · 동 62°」** · 넘침 0.

### ③ 🔤 입력칸 안내 글자(`::placeholder`) — 대비 3.99~4.37 → 5.17~5.66:1 (9곳 × 390·1280 = 18)

- 실측(수정 전 v3.202 실서버): 9개 입력칸(도감 검색 · 용어 검색 · 계획 장소·대상·메모 · 게시판 검색 · 사진첩 검색 · 학습관 개념 검색 · 우주 자료관 검색)의 안내 글자는 **브라우저 기본 회색 `rgb(117,117,117)`** 그대로라, 실제 카드 면 위에서 **3.99~4.37:1 — 18/18 이 WCAG AA 4.5:1 미달**(레드라이트 4.06~4.51).
- → `input::placeholder, textarea::placeholder { color: var(--faint); opacity: 1; }` — 본문의 흐린 글자와 같은 한 꼴(레드라이트에서는 붉은빛 `#c96b45`)로.
- 실측(수정 뒤): 18곳 **5.17~5.66:1**(최소 5.17) · 레드라이트 **5.05~5.61:1** · AA 미달 **18 → 0** · 글자 크기·입력칸 높이 그대로 · 넘침 0.

### ④ 📘 관측 원리 제목 — 「왜 행성은 반짝이고 별은 반짝이는가」 → 「왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반」

- 실측(수정 전 v3.202 실서버): 관측 원리 8편 가운데 마지막 글의 제목이 **본문과 반대**였습니다. 같은 글의 요약은 「별은 … 점광원이라 대기 흔들림이 그대로 보입니다. 행성은 작은 원반이라 흔들림이 평균되어 **덜 반짝입니다**」, 본문도 「행성은 … 반짝임이 줄어듭니다」 — 제목만 「왜 **행성은 반짝이고 별은 반짝이는가**」.
- → `data.js` 의 제목을 본문과 같은 말로 — 「**왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반**」.
- 실측(수정 뒤): 390·1280 관측 원리 화면 옛 제목 **0** · 새 제목 **1** · 8편 제목 길이·줄 수·접힘 동작 그대로.

### ⑤ ⌛ 「지금」·「이어서」 배지 — 9.6 · 9.28px → 10.24px (10px 아래 글자 0)

- 실측(수정 전 v3.202 실서버, 20시 44분): 「시간대별로 무엇을 볼까」의 지금 시각 칸에 붙는 「지금」 배지(`.hour-now`)가 **9.6px**, 같은 칸의 「이어서」 배지(`.hour-again`)가 **9.28px** — v3.199 에서 정한 읽기 바닥(10.2px) 아래로, 지금 시각 칸이 생기는 저녁~새벽에만 보이는 자리라 그동안 점검에서 빠져 있었습니다(test_v3202 B1 이 이 시각에만 실패).
- → 두 배지 글자를 `.64rem`(**10.24px**)으로 — 다른 작은 글자와 같은 바닥. 배지 크기·줄 높이 그대로.
- 실측(수정 뒤): 「지금」 배지 **9.6 → 10.24px** · 390 20화면 10px 미만 글자 **1 → 0** · 넘침 0 · `test_v3202` B1 PASS.

### ⑥ 🔍 전수 점검

- 수정 전 v3.202 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0. Supabase `pending_moderation_count()` **0 / 0 / 0**. 달력 일정 최종 확인일 **2026.12.19** · 명소 정보 최종 확인일 **2026.12.19** 그대로.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3203.py` **48검사**(판·소스 15 · 390 실측 10 · 1280 실측 6 · 레드라이트 3 · 폭별 10 · 지켜진 것 4) — **로컬 48/48 · Vercel 48/48 · GitHub Pages 48/48**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3202` 44/44 · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 48/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `test_v3139` 73/74 · `test_v3172` 40/41.
- ⚠️ 미통과 4건은 이번 판과 무관한 날씨·시각 의존(수정 전 v3.202 실서버에서도 같음) — `test_v3192` B5(예보 반영 일수) · `test_v3191` E1(해 진 뒤라 「낮」 칩 대신 「박명 중」) · `test_v3139` E9(동지 D-Day 05시 칸) · `test_v3172` B15(1024×768 결과 카드 아래 3px).
- 기대값을 옮긴 곳: `test_v3188`~`test_v3202` A1·A2(APP_PATCH 113 · 캐시 2026-12-19.8) · README 첫 절(v3.203) · 표기 v3.203 · `test_v3202` A6·`test_v3201` A10·`test_v3200` A15·`test_v3199` B9·`test_v3187` A15·A16(공지 175개 · 지금 v3.203).
- `sw.js` **`2026-12-19.8`** · 앱 **`v3.203`** (APP_PATCH 113) · 공지 **175개** · 코드 커밋 **`63e084f`** (공지 머리 「검사 48개」 수정 **`65d11f5`**) · 문서 **`61ad131`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.203` + `2026-12-19.8`** · 핵심 여덟 파일 해시 세 곳 동일(`bd4a5a936f` app.js · `6e3f9d90a0` styles.css · `9b63bd677a` kr-map.js · `cd1d9669d6` sw.js · `fa3aa5aab2` data-notices.js · `15024a2e9c` index.html · `f759860a29` mobile.html · `0c78ac2795` desktop.html) · 실서버 `test_v3203` **48/48**(Vercel) · **48/48**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3203/` — before(v3.202 실서버) ↔ after(v3.203 로컬) **108장**(54 + 54) + `before_sweep.json`: `*_today_top3_390/1280` · `*_today_top3_focus_390/1280` · `*_today_hournow_390` · `*_catalog_ph_390/1280` · `*_glossary_ph_390/1280` · `*_plan_ph_390/1280` · `*_science_title_390/1280` · `*_live_iv_1280` + 화면 전수(before·after 각 20화면 × 390·1280). `/workspace/screenshots/v3203_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(today_top3_focus 390·1280 · today_hournow · catalog_ph · plan_ph · science_title 390 · live_iv 1280).

### 남긴 판단
- **보이는 모습은 그대로, 닿는 길과 대비만** — 카드 높이·자리·글자 크기·색 배치는 그대로 두고, 포인터로만 닿던 두 조작에 키보드 길(role·tabindex·Enter/Space·포커스 테두리)과 안내 글자 색만 바꿉니다.
- **시각별 구름 차트 기둥 `.cc-col` 13칸은 그대로** — 같은 시각을 고르는 진짜 버튼 `button.cc-sc`(←→ 이동 · roving tabindex)이 바로 아래에 있어 키보드 길이 이미 있고, 탭 정지점을 13개 더 늘리지 않으려 두었습니다.
- 함께 살폈지만 그대로 둔 것: 11px 아래 글자(10.24~10.88px — v3.199 에서 10.2px 바닥으로 정한 값) · 동적 설명문의 외톨이 줄 · 데스크톱 검색 입력칸(상자 클릭 위임으로 누름 면 34~40px) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-19 17시 대규모 업데이트 (44.54) — 손끝에 남은 작은 조작 셋을 30px·24px로, 해발은 천 단위 쉼표 — 필터 체크 상자 누름 면 21~22 → 30px(달력·도감·명소) · 학습관 「개념 검색」 라벨 20 → 30px · 지도 마커 51개(지역 17 · 명소 34) 12~22 → 26px(WCAG 2.2 AA 24×24) · 해발 1,000m 이상 천 단위 쉼표 7곳(1100m → 1,100m · 1303m → 1,303m · 1614m → 1,614m) — 캐시 `2026-12-19.7` · 검사 40개 — 「v3.202」

17시 대규모 회차(실행 17:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.201 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · 대비 AA 미달 0 · `audit_v3152` **0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 실제 누름 면(elementFromPoint) 실측에서 찾았습니다 — 필터 체크 상자·학습관 검색 라벨·지도 마커의 손끝 크기, 그리고 해발 천 단위 표기.

### ① ⚙ 필터 체크 상자(.check-inline) — 누름 면 21~22 → 30px (달력·도감·명소 3곳 · 390·1280)

- 실측(수정 전 v3.201 실서버): 달력 「지난 일정 숨기기」 · 도감 「오늘 밤 지평선 위에 뜨는 것만」 · 명소 「예약 없이 가는 곳만」의 `label.check-inline` 은 높이 **21px** · 실제 누름 면 **22px**(상자 15px)로 손끝 기준 30px 아래였고 WCAG 2.2 AA 최소 24px에도 못 미쳤습니다.
- → `.check-inline` 에 위아래 여백 4.5px · 바깥 여백 −4.5px — 보이는 줄 높이·자리는 그대로 두고 누름 면만 **30px**.
- 실측(수정 뒤): 390·1280 세 곳 모두 **21 → 30px** · 누름 면 **22 → 31px** · 라벨 가운데 = 상자 가운데(±1px) · 줄 위치 그대로(달력 y 1634.23 · 도감 629.72 · 명소 1609.97 · 문서 높이 8,803·6,487·18,660 그대로) · 라벨 위쪽 가장자리(위여백 3px)를 눌러도 체크가 바뀜 · 넘침 0.

### ② 🔎 학습관 「개념 검색」 라벨(.lu-search-label) — 20 → 30px

- 실측(수정 전, 390 · 1280): 학습관 검색줄의 `<label for="luSearch">개념 검색</label>` 은 높이 **20px**(390 19.97 · 1280 20.22) · 누름 면 20~21px.
- → 위아래 여백 5px · 바깥 여백 −5px · `inline-flex` 로 가운데 정렬 — 누름 면 **30px**. 누르면 이미 입력칸에 커서가 갔고, 이제 위아래 가장자리를 눌러도 커서가 갑니다.
- 실측(수정 뒤): 390 **19.97 → 29.97px** · 1280 **20.22 → 30.22px** · 누름 면 30px · 라벨 위쪽 가장자리(3px)를 눌러도 `#luSearch` 에 커서.

### ③ 🗺️ 관측 지도 마커 — 지역 17 · 명소 34의 누름 원 12~22 → 26px (WCAG 2.2 AA 24×24)

- 실측(수정 전 v3.201 실서버, 지도 SVG 폭 360 304px · 390 334px · 1280 470px): 마커는 점과 이름표가 전부 누름 면이라 — **지역 17곳** 360 **20.3px** · 390 **22.3px** · 1280 31.3px, **지도 명소 34곳**(「관측 명소 34」·「함께 보기」 층) 360 **11.8px** · 390 **13.0px** · 1280 **18.3px**. 360·390 에서 51개 모두, 1280 에서 34개가 24×24 아래였습니다.
- → 마커마다 **보이지 않는 누름 원 `.kr-hit`**(`fill: transparent; pointer-events: all`)을 점보다 먼저 그립니다. 반지름은 지도 폭에 맞춰 화면 지름 **26px** 이 되도록 `sizeHits()` 가 viewBox(폭 360) 단위로 환산하고(그림을 다시 그릴 때·창 크기를 바꿀 때), 보이는 점·둘레(`.kr-halo`)·이름표는 그대로.
- 실측(수정 뒤): 360 지역 **20.3 → 26.0px** · 명소 **11.8 → 26.0px** · 390 지역 **22.3 → 26.0px** · 명소 **13.0 → 26.0px** · 1280 명소 **18.3 → 26.0px**(지역 31.3 그대로) — 24px 아래 마커 **360 51 → 0 · 390 51 → 0 · 1280 34 → 0** · 보이는 둘레 390 지역 22.3px 그대로 · 마커 점 중심을 `elementFromPoint` 가 마커로 잡음(지역 17/17 · 명소 34/34 중 쿠키가 덮은 곳 제외 전부) · 누름 원 가장자리(중심 +10px)를 눌러도 그 지역이 골라짐 · 함께 보기 17 + 34 그대로 · 넘침 0.

### ④ ⛰ 관측 명소 해발 — 1,000m 이상 천 단위 쉼표 7곳 (1100m → 1,100m · 1303m → 1,303m · 1614m → 1,614m)

- 실측(수정 전, 390·1280 명소 화면): 같은 카드에서 거리 「179km」·좌표 「37.58°N」은 쉼표 없이, 산문은 「해발 **1,300m**로」라 쉼표를 썼는데, **해발 값**만 「해발 1000m」 「해발 1010m」 「해발 1100m」×3 「해발 1303m」 「해발 1614m」 — **7곳**이 쉼표 없이 적혔습니다(지도 명소 목록도 7줄).
- → 관측 명소 카드(`app.js`)와 지도 명소 목록(`kr-map.js`)에서 1,000m 이상을 천 단위 쉼표로 — 「해발 1,000m」 「해발 1,010m」 「해발 1,100m」 「해발 1,303m」 「해발 1,614m」. 같은 화면 산문의 「해발 1,300m」와 한 꼴이고, 1,000m 아래(437m·900m 등)는 그대로.
- 실측(수정 뒤): 390 명소 카드 34장 쉼표 없는 1,000m 이상 **7 → 0** · 쉼표 있는 값 7곳 그대로 · 지도 명소 목록 7줄 → 0 · 넘침 0.

### ⑥ 🔍 전수 점검

- 수정 전 v3.201 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** → 배포 뒤 Vercel·GitHub Pages `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **34** · 404 0 · 응답 없음 0. Supabase `pending_moderation_count()` **0 / 0 / 0**. 달력 일정 최종 확인일 **2026.12.19** · 명소 정보 최종 확인일 **2026.12.19** 그대로.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3202.py` **44검사**(판·소스 12 · 390 실측 14 · 레드라이트 2 · 폭별 12 · 지켜진 것 4) — **로컬 44/44 · Vercel 44/44 · GitHub Pages 44/44**.
- 회귀(로컬): `audit_v3152` **0** · `audit_flows_1213` **30/30** · `test_v3201` 58/58 · `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 48/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `test_v3139` 73/74 · `test_v3172` 40/41.
- ⚠️ 미통과 4건은 이번 판과 무관한 날씨·시각 의존(실서버 v3.201 에서도 같음) — `test_v3192` B5(예보 반영 일수) · `test_v3191` E1(해 진 뒤라 「낮」 칩 대신 「박명 중」) · `test_v3139` E9(동지 D-Day 05시 칸) · `test_v3172` B15(1024×768 결과 카드 아래 3px — v3.201 실서버도 783px 로 같음).
- 기대값을 옮긴 곳: `test_v3188`~`test_v3201` A1·A2(APP_PATCH 112 · 캐시 2026-12-19.7) · README 첫 절(v3.202) · 표기 v3.202 · `test_v3201` A10·`test_v3200` A15·`test_v3199` B9·`test_v3187` A16(공지 174개 · 지금 v3.202).
- `sw.js` **`2026-12-19.7`** · 앱 **`v3.202`** (APP_PATCH 112) · 공지 **174개** · 코드 커밋 **`d9f86e2`** · 문서 **`7c98137`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.202` + `2026-12-19.7`** · 핵심 여덟 파일 해시 세 곳 동일(`8823de921f` app.js · `3d0ef8cf71` styles.css · `9b63bd677a` kr-map.js · `96693d3233` sw.js · `115fb90234` data-notices.js · `872569e9ac` index.html · `1cdddfb31a` mobile.html · `a28e0b61f5` desktop.html) · 실서버 `test_v3202` **44/44**(Vercel) · **44/44**(GitHub Pages) · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3202/` — before(v3.201 실서버) ↔ after(v3.202 로컬) **112장** + `before_sweep.json`: `*_calendar_checkin_390/1280` · `*_catalog_checkin_390/1280` · `*_sites_checkin_390/1280` · `*_learn_search_390/1280` · `*_map_region_390/1280` · `*_map_site_390/1280` · `*_map_both_390/1280` · `*_map_list_390/1280` + 화면 전수(before·after 각 20화면 × 390·1280). `/workspace/screenshots/v3202_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(calendar_checkin·learn_search·map_region·map_site·map_list 390 · map_region·map_site 1280).

### 남긴 판단
- **보이는 모습은 그대로, 누름 면과 숫자 꼴만** — 점·둘레·이름표·글자 크기·자리·줄 높이는 그대로 두고 누름 면(여백·투명 원)과 해발 쉼표만 바꿉니다(v3.195~v3.201 과 같은 방식).
- **지도 누름 원은 화면 지름 26px 고정** — viewBox 360 단위로 환산해 360·390·1280 어디서나 같게(24×24 이상). 보이는 둘레(.kr-halo)는 건드리지 않아 지도 그림은 바뀌지 않습니다.
- 함께 살폈지만 그대로 둔 것: 13칸 지수 격자(폭 24.1px — WCAG AA 24 이상, 30px 은 열 수 제한) · 34곳 명소 설명 산문의 「해발 1,300m」(근사 표현) · 계획 입력 눈금(range)·데스크톱 검색 입력칸(상자 클릭 위임·키보드) · 게시판 시드 글·시험 사진 「소세지」(남현님 직접 관리).

## 2026-12-19 14시 대규모 업데이트 (44.53) — 문장 속 글자 링크는 밑줄로·손끝 30px, 단위는 붙이고, 13칸 지수는 24px — 문장 속 글자 링크 390 7 · 1280 6 → 0(밑줄 3종 · 누름 면 13~21 → 30px) · 본문 단위 띄어쓰기 1,545 → 0(km·m·cm·mm·nm·µm·광년) · 13칸 지수 폭 22.9 → 24.15px(360 20.6 → 24.14) · 검색 상자 여백을 눌러도 커서(390·1280) · 「관측지수」 → 「관측 지수」 · 「500법칙」 → 「500 법칙」 — 캐시 `2026-12-19.6` · 검사 53개 — 「v3.201」

14시 대규모 회차(실행 14:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.200 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · 대비 AA 미달 0 · `audit_v3152` **0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 v3.200 보고가 남긴 목록(**문장 속 글자 링크 터치 높이** · **본문 km 띄어쓰기 꼴** · **13칸 지수 격자**)에서 찾았습니다.

### ① 🔗 문장 속 글자 링크 — 밑줄과 손끝 30px (390 7 → 0 · 1280 6 → 0)

- 실측(수정 전 v3.200 실서버): 초보자 가이드 `.step p a` 「오늘 밤」×2 · 「관측 로그」 · 자료 출처 `.source-list a` 「Open-Meteo」 · 관측 원리 `.explain p a` 「원리」는 **밑줄이 없고 높이 13px** 이었습니다(같은 문장의 「레드라이트 모드」는 밑줄이 있는 버튼) · 가이드 「레드라이트 모드」(`.inline-link`) **21px** · 구름 예보 출처 「Open-Meteo」(`.src-link`) **21~22px** · 데스크톱 「위경도 직접 입력」(`.link-btn`) **19px** — 390에서 **7곳**, 1280에서 **6곳**이 30px 아래.
- → 세 앵커에 **밑줄 + 누름 면 13 → 30px**(양쪽 여백 8.5px · 바깥 여백 −8.5px — 줄 높이·자리는 그대로) · `.inline-link`·`.link-btn` 은 보이는 높이 그대로 두고 `::after` 로 **위아래 30px** 누름 면 · `.src-link` 는 여백 5 → 9.5px(21~22 → 30px).
- 실측(수정 뒤): 390 가이드 「오늘 밤」 13 → **30px** · 「관측 로그」 54×13 → **58×30** · 달력 「Open-Meteo」 13 → **30px** · 계산기 「원리」 13 → **30px** · 「레드라이트 모드」 보이는 21px 그대로 **누름 면 30px** · 「Open-Meteo」 21 → **30px** · 1280 「위경도 직접 입력」 보이는 19px 그대로 **누름 면 30px** · 768·1024 도 30px · 넘침 0 · 밑줄 3종 모두 그어짐.

### ② 📏 본문 단위 붙임 — 띄어 쓴 km·m·cm·mm·nm·µm·광년 1,545 → 0

- 실측(수정 전): 「오늘 밤」 달 거리 **「377,903 km」** · 도감 **「1 AU (1억 4,960만 km)」**·**「평균 38만 4,400 km」** · 용어사전 3곳(「9조 4,607억 km」 등) · 기록관 4곳(「1,950억 km」·「9,000만 km」·「7 km」·「24,000 km/s」)은 띄어 썼는데, 명소 카드 「거리 42km · 해발 437m」· 가이드 「100mm」· 계산기 「4.2px」· 용어사전 「µm」는 붙였습니다. 소스에 띄어 쓴 짧은 단위 **1,545곳**(광년 1,312 · km 160 · m 29 · mm 14 · cm 11 · nm 10 · µm 9) + 동적 문자열 **29곳**(`+ ' km'` 13 · `' km/s'` 15 · `' 광년'` 1) + 「7~8 km 로」 같은 띄어 쓴 조사 3곳.
- → 숫자·수량(만·억·천·조·위첨자) 뒤 단위를 **붙임** 한 꼴로 — 「377,903km」 · 「1억 4,960만km」 · 「38만 4,400km」 · 「1,950억km」 · 「24,000km/s」 · 「7~8km로」 · 위성 「고도 400km」 · 달·행성 정보 「거리 377,903km」. **천문 약어 AU·pc·kpc·Mpc 는 띄어 쓰는 꼴 그대로** 둡니다.
- 실측(수정 뒤): 390 20화면(역사 기록 제외) 띄어 쓴 단위 **10 → 0**(기록관 카드의 큰 값·단위 칸은 다른 요소라 제외) · 소스 1,545 → **0** · 동적 29 → **0** · 360·768·1024·1280 도 0 · 넘침 0(글자가 짧아져 여유) · 「1 AU」·「1,300 AU」 값 그대로.

### ③ 👆 시각별 관측 지수 13칸 — 폭 22.9 → 24.15px (WCAG 2.2 AA 24×24)

- 실측(수정 전): 390 에서 지수 칸 13개 폭 **22.92px**(24px 미만 — 1.1px 모자람) · 360 **20.61px** · 간격 3px 인데 바로 위 막대(`.cc-cols`) 간격은 2px 이라 **막대 23.84px ↔ 지수 칸 22.92px 로 0.9px 어긋났습니다**.
- → 간격 3 → **2px** · 좁은 화면에서만 `.cloud-panel` 좌우 여백 13 → 11px(≤380: 간격 0 · 여백 8px) → 390 **24.14px** · 360 **24.14px** · 막대와 같은 폭.
- 실측(수정 뒤): 390 22.92 → **24.14px** · 360 20.61 → **24.14px** · 1280 36.25 → **37.17px** · 768 50.61px · 1024 48.77px · 막대와 폭 차 **0.9 → 0** · 넘침 0 · 높이 32px 그대로.

### ④ 🔍 검색 상자 빈 여백 — 눌러도 커서가 들어오게 (390 · 1280)

- 실측(수정 전): 도감·용어사전 검색 상자(`.search-box`)는 `<div>` 라 — 390 상자 68px 중 입력칸 44px(위아래 **12px 여백**), 1280 상자 38px 중 입력칸 18px(위아래 **10px 여백**)을 누르면 **아무 일도 일어나지 않았습니다**(activeElement 없음). 「내가 찍은 하늘」 검색은 `<label>` 이라 이미 됨.
- → `.search-box` 위임 클릭 — 입력칸·지우기 버튼이 아닌 곳을 누르면 그 상자의 입력칸에 focus.
- 실측(수정 뒤): 390·768·1024·1280 도감 위쪽 여백 클릭 → **#searchInput** · 용어사전 → **#glossSearch** · 레이아웃 그대로.

### ⑤ 🔤 표기 두 곳 — 「관측지수」 → 「관측 지수」 · 「500법칙: …   ·   NPF」 → 「500 법칙: … · NPF」

- 실측(수정 전): 우주 쿠키 서랍 「지금 하늘」 미니 상자의 라벨이 **「관측지수」**(다른 화면 35곳은 모두 「관측 지수」) · 관측 원리 「500 법칙과 NPF …」 펼침 공식만 **「500법칙: t = 500 / f   ·   NPF: …」**(제목·본문·다른 계산기는 「500 법칙」).
- → 「관측 지수」 · 「500 법칙: t = 500 / f · NPF: t = (35N + 30p) / (f·cos δ)」 (space-ui.js 「관측지수」 10곳 포함).
- 실측(수정 뒤): 서랍 「지금 하늘」 **「관측 지수 12/100」** · 관측 원리 공식 **「500 법칙: …」**(「500법칙」 0) · 값·뜻 그대로.

### ⑥-b 🧭 남현님 결정 네 가지 반영 (회차 중 확인)

1. **「오늘 밤」 요약 카드도 달력처럼 밤 22:00 기준으로 통일** — 실측(수정 전 v3.200 실서버, 16시): 같은 밤인데 카드 달 밝기 **71%(지금)** · 달력 칸 **73%(22:00)** → 카드 지수 **52** vs 달력 그 밤 지수 **51**(1점 차 · 새벽엔 1~3점) · `test_v3139` **D1** 실패. → 시각을 고르지 않았을 때(「지금」)도 달 위상(밝기·월령)과 지수를 그 밤 **22:00** 기준(달력과 같은 `skcMoonInfo`·`nightCore`)으로 셉니다. 낮 안내문도 「☀️ 지금은 낮입니다 — 달·관측 지수는 오늘 밤 22:00 기준이에요. 지금 하늘은 시각을 바꿔 보세요.」 실측(수정 뒤): 카드 **밝기 73% · 월령 10.5일** · 지수 **51 = 달력 51** · `test_v3139` **D1 PASS** · C9 기대값을 새 설계에 맞추어 옮김.
2. **명소 4곳 링크 교체** — 404(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음(김해천문대 · 부산시민천문대) → 한국관광공사 관광안내 페이지(HTTP 200 확인 · 모두 `🌐 공식 사이트` 로): 영양 `korean.visitkorea.or.kr/detail/ms_detail.do?cotid=b5632ae2-a629-4256-b056-d70d9081c4e7` · 영천 `access.visitkorea.or.kr/ms/detail.do?cotId=ff25b6e9-8276-42f1-afbb-1122ba289fbb` · 김해 `access.visitkorea.or.kr/ms/detail.do?cotId=61c2654b-bdd2-4e76-a4dc-48c3b405134e` · 부산 `access.visitkorea.or.kr/ms/detail.do?cotId=81343c75-922f-4677-a8ba-a26debca22db`. 34곳 재검사 **정상 34 · 404 0 · 응답 없음 0** · 명소 정보 최종 확인일 **2026.11.30 → 2026.12.19**.
3. **게시판 시드 글 · 시험 사진 「소세지」** — 남현님 직접 관리(유지) → 삭제·변경 없음 · `pending_moderation_count()` **0 / 0 / 0** 그대로.
4. **달력 천문 일정 · 최종 확인일 최신화** — 일정 최종 확인일 **2026.11.26 → 2026.12.19** · 오늘 기준 대조(KASI 2026년 12월 · NASA · IMO 2027 · NAOJ): 동지 12/22 05:50 ✓ · 우르시드 12/23 07:00 KST ✓ · 보름달 12/24 10:28 ✓ + **근지점 17:29 · 356,700km**(356,650 → 356,700 · 시각 기입) · 금성 서방 최대이각 **04:00 → 02:58**(46.95° · −4.6등) · 사분의자리 달 **13% → 12%** · 월출 **04:50 → 04:47** · 창 2~5시(서울 02:12~04:47) · **2027-01-08 삭(신월) 추가**(일정 37 → **38개**).

### ⑥ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 도감 등급·거리 숫자, 기록관 숫자·사실 줄, 용어사전 89개 뜻·값, 20화면 배치·색, 화면 id·해시 모두 그대로. 바뀐 것은 문장 속 링크 셋의 밑줄·누름 면, 단위 표기 꼴, 13칸 간격, 검색 상자의 클릭 반응, 표기 두 곳.

### ⑦ 🔍 전수 점검
- 수정 전 v3.200 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3201.py` **53검사** — 판·소스 계약 16 · 390 실측 15 · 레드라이트 3 · 폭별 19 — **로컬 53/53** · 실서버 검증은 아래.
- 회귀(로컬): `test_v3200` 59/59 · `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 48/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 44/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 63/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3167` 30/30 · `test_v3150` 107/107 · `test_v3113` 21/21 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 73/74.
- `sw.js` **`2026-12-19.6`** · 앱 **`v3.201`** (APP_PATCH 111) · 공지 **173개** · 코드 커밋 **db2aeeb** · 문서 **85f807d**·**d5ef33e**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.201` + `2026-12-19.6`** · 핵심 여덟 파일 해시 세 곳 동일(`696ceb7fda`·`5253914d30`·`2e1b1f61af`·`f91ddc9fae`·`e281b45da1`·`9cf27a4687`·`e937e09580`·`298c8ea063`) · 실서버 `test_v3201` **58/58**(Vercel) · `audit_v3152` **0**(Vercel·Pages) · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3201/` — before(v3.200 실서버) ↔ after(v3.201 로컬): `before_/after_guide_step1·3·5·7_390/1280`(「오늘 밤」·「레드라이트 모드」·「관측 로그」 밑줄·30px) · `calendar_src_390/1280` · `lab_explain_390/1280` · `today_custom_390/1280`(「위경도 직접 입력」) · `today_cloudnote_390/1280`(Open-Meteo) · `today_scores_390/360/1280`(13칸 24.15px) · `catalog_search_390/1280` · `glossary_search_390/1280` · `catalog_sun_390`(1억 4,960만km) · `records_ton_390`(1,950억km) · `science_500_390`(500 법칙) · `drawer_sky_390`(관측 지수) + 화면 전수(before·after 각 20화면 × 390·1280) · 결정 반영(`hero_summary`·`calendar_freshnote`·`calendar_todaycell`·`calendar_nextevent`·`sites_yy/yc/gh/bs_390`) — 합 **151장** + `before_sweep.json`. `/workspace/screenshots/v3201_remote/` — `vercel_*` 7장 · `pages_*` 7장 = **14장**(hero_summary · scores · guide_step5 · catalog_search · sites_gh · calendar_freshnote 390 · today_custom 1280).

### 남긴 판단
- **자료·값은 그대로, 표기·누름 면·간격만** — 문장 뜻·숫자·좌표·계산은 그대로 두고 밑줄, 누름 면, 단위 꼴, 칸 간격, 클릭 반응만 바꿉니다(v3.195~v3.200 과 같은 방식).
- **붙임으로 통일, AU·pc·kpc·Mpc 는 예외** — v3.199~v3.200에서 mm·°·µm·px·°C 를 붙임으로 맞춘 흐름을 이어, 같은 미터 계열(km·m·cm·mm·nm·µm)과 광년을 붙임으로. 천문 약어 AU·pc·kpc·Mpc 는 거의 전부 띄어 쓰고 있어 그대로 두었습니다.
- **손끝은 30px, 칸은 24px** — 문장 속 글자 링크는 보이는 글자 크기·줄 높이를 그대로 두고 누름 면만 30px(양쪽 여백·의사 요소). 13칸 격자는 열 수를 줄일 수 없어 좁은 화면에서만 여백·간격을 2px 씩 줄여 24px(WCAG 2.2 AA 최소)를 넘겼습니다.
- **검색 상자는 CSS 가 아니라 위임 클릭** — 상자 여백을 없애면 모바일 68px 높이가 바뀌므로, 입력칸·지우기 버튼이 아닌 곳을 누르면 그 상자 입력칸에 focus 하게 했습니다(작은 화면·큰 화면 모두).
- 남현님 결정(회차 중)으로 반영한 것: 「오늘 밤」 카드 22:00 기준 통일 · 명소 4곳 링크 교체 · 달력 일정·확인일 최신화 · 시드 글·시험 사진 유지(삭제 없음) — ⑥-b. 그대로 둔 것: 천문 약어 AU·pc·Mpc(띄어 씀) · 지도 SVG 지역 이름표(22~37px).

## 2026-12-19 11시 대규모 업데이트 (44.52) — 화면 이름은 하나로, 용어사전 펼침의 원문 기호는 걷어내고 — 「라이브뷰」 → 「라이브 하늘」(화면 글자 40 → 0 · 소스 72곳) · 용어사전 펼침 원문 기호 24 → 0(`---` 9 · `##` 1 · `>` 1 · 백틱 12 · 글머리표 11) · 「도스 한계」 → 「다우스 한계」 · 용어사전 각도 「도」 13 → 「°」 · 용어사전 mm 8 → 붙임 · 손끝 30px 아래 누름 줄 390 16 → 8 · 1280 21 → 2 — 캐시 `2026-12-19.5` · 검사 59개 — 「v3.200」

11시 대규모 회차(실행 11:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.199 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · 대비 AA 미달 0 · `audit_v3152` **0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 **화면 이름**, **펼쳐야 보이는 용어사전 글**, **남은 손끝 크기**에서 찾았습니다.

### ① 🧭 「라이브뷰」 → 「라이브 하늘」 — 화면 이름 하나로 (화면 글자 40 → 0 · 소스 72곳)

- 실측(수정 전 v3.199 실서버, 390): 하단 탭·차례·설명서 머리글·공지 머리는 모두 **「라이브 하늘」** 인데, 버튼과 안내는 옛 이름 **「라이브뷰」** 였습니다 — 「오늘 밤」 추천 천체 10장 「🎯 라이브뷰에서 찾기」 · 도감 머리 1 + 카드 24장 「🎯 라이브뷰에서 찾기」 · 기록관 안내 두 곳(「🎯 라이브뷰에서 찾기」를 누르면 **라이브 하늘** 화면이…) · 설명서 3곳(「라이브뷰 시선이」 · 「도감·기록관의 「라이브뷰에서 찾기」」 · 「🎯 라이브뷰 찾기」) · title 7곳(「라이브뷰에서 이 방향으로 찾기」) · 도구 title 1(「라이브뷰에서 바로 보기」) · aria-label 1곳.
- → 화면에 보이는 글자·버튼·안내·toast·title·aria-label **72곳**을 **「라이브 하늘」** 로 — 「🎯 라이브 하늘에서 찾기」 · 「라이브 하늘에서 찾을 수 없습니다」 · 「라이브 하늘 시선이」. **역사 기록(공지사항의 옛 회차 글)은 그대로** 둡니다.
- 실측(수정 뒤, 390): 20화면(역사 기록 제외)의 「라이브뷰」 **40 → 0** · 도감 카드 버튼 **140×32 → 155×32**(24장 · 잘림 0 · 390 안) · 「오늘 밤」 추천 10장 **155×32** · 기록관 안내 「🎯 라이브 하늘에서 찾기를 누르면 **화면이** 그 방향으로 돌아가요.」 · 360·768·1024·1280 넘침 0.

### ② 📖 용어사전 펼침에 남아 있던 원문 기호 — 24 → 0

- 실측(수정 전, 390 · 용어사전 89개를 모두 펼쳐): 용어사전 상세는 원문을 그대로 넣어 **마크다운 기호가 화면에 보였습니다** — 구분줄 **「---」 9줄**(시등급·한계등급 · 변광성 · 세차운동 · 오토가이드 · 복사점 · 딥스카이 · 유성우·유성폭풍 · 메시에 목록) · 「## 부록: 초보자가 가장 자주 헷갈리는 3가지」 1곳 · 「> 경고:」 1곳(코로나) · 백틱 12개(식 6쌍 — 「`실시야 = 아이피스 겉보기시야 ÷ 배율`」 등) · 글머리표 「- 」 11줄(박명 3 · 성단 2 · 성운 3 · 개기·금환·부분식 2 · 「- 개기」 1). 태양 경고 문장도 「태양은 **반드시** 전용 필터 없이 절대 보면 안 된다」로 어색했습니다.
- → 용어사전 렌더러에 `glossInline` · `glossDetail` · `glossEasy` 를 두어 — `식` → 코드(`<code>`), 「## 」 → 소제목, 「> 」 → 「⚠ 경고」 띠, 「- 」 → 「· 」 목록, 「---」 는 그리지 않음. 문장은 「태양은 전용 필터 없이 절대 보면 안 된다.」로.
- 실측(수정 뒤, 390): 89개 펼침 원문 기호 **24 → 0** — 「---」 0 · 「## 」 0 · 「> 」 0 · 백틱 0 · 「- 」 0 · code 6 · 경고 띠 1(「⚠ 경고: 태양은 전용 필터 없이…」) · 소제목 1(「부록: …」) · 「· 」 목록 10 · 「· 개기」 1 · 넘침 0.

### ③ 🔤 용어사전 표기 — 「도스 한계」 → 「다우스 한계」 · 각도 「도」 13 → 「°」 · mm 8 → 붙임

- 실측(수정 전): 같은 학습관의 관측 원리는 「**다우스 한계** 116″/D(mm)」(3곳)인데 용어사전 「분해능」만 「**도스 한계** = 116 ÷ 구경(mm) 초각」 · 용어사전의 각도는 **「도」 13곳**(「1시간 = 15도」 · 「북쪽 +90도, 남쪽 −90도」 · 「태양 고도 0~−6도」 …)인데 다른 화면과 가이드 박명 표는 모두 **「°」** · 용어사전 mm 만 **띄어** 씀(「50 mm 쌍안경」 · 「동공 7 mm」 · 「5 mm」 · 「15 mm」 · 「100 mm」 8곳) — 가이드·관측 원리는 「100mm」 · 「25mm」.
- → 「**다우스 한계**」 · 각도 **「°」**(「0°~−6°」 는 가이드 박명 표와 한 꼴) · mm **붙임**(「50mm」 · 「7mm」 · 「100mm」).
- 실측(수정 뒤): 「도스」 **1 → 0** · 「다우스」 4(data.js) · 각도 「N도」 **13 → 0** · 「N mm」 **8 → 0** · 값·뜻 그대로(1.16초각 · 116 ÷ 구경 등).

### ④ 👆 손끝 30px 아래로 남아 있던 누름 줄 — 390 16 → 8 · 1280 21 → 2

- 실측(수정 전, 20화면 · 문장 속 글자 링크와 지도 이름표는 빼고): 390 에서 **16개** — 시각별 관측 지수 13칸(**28px** · 누름 버튼 11) · 「⌃ 접기」 24 · 「플랜 인쇄 · PDF」 26 · 원리 펼침 줄 26.5 · 기록관 Q&A 펼침 29(2줄) · 「출처·라이선스 전체」 27.6 · 29.2 · 스카이맵 방향 칩 폭 27. 1280 에서는 **21개** — 빠른 칩 「지금·일몰부터·앞으로」 24(3) · 센서 「민감·보통·부드럽게」 26(3) · 원리 펼침 26.7(2) · 지수 칸 28(7 보임) · Q&A 29.3(2) · 출처 2.
- → **30px 이상으로** — 지수 칸 **32** · 원리 펼침 **32** · 기록관 Q&A **32** · 「⌃ 접기」 **30** · 「플랜 인쇄 · PDF」 **30** · 버튼형 「출처·라이선스 전체」 **30** · 방향 칩 **30** 폭 · 데스크톱 빠른 칩 **30** · 센서 버튼 **30**.
- 실측(수정 뒤): 390 **16 → 8**(남은 8은 13칸 격자가 폭을 정하는 지수 칸 23px 폭 7개와 설명서 문장 속 「레드라이트 모드」 글자 링크 1) · 1280 **21 → 2**(남은 2는 글자 링크) · 넘침 0.

### ⑤ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 도감 등급·거리 숫자, 기록관 숫자·사실 줄, 용어사전 89개 뜻·값, 20화면 배치·색, 화면 id·해시 모두 그대로. 바뀐 것은 화면 이름 72곳, 용어사전 펼침의 기호·문장, 용어사전 각도·mm 표기, 누름 면 아홉 종.

### ⑥ 🔍 전수 점검
- 수정 전 v3.199 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3200.py` **59검사** — 판·소스 계약 17 · 390 실측 15 · 레드라이트 4 · 폭별 23 — **로컬 59/59** · 실서버 검증은 아래.
- 회귀(로컬): `test_v3199` 65/65 · `test_v3198` 68/68 · `test_v3197` 48/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 44/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3167` 30/30 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 72/74 · `test_v3113` 21/21.
- ⚠️ 미통과 2건은 이번 판과 무관한 날씨·시각 의존입니다. `test_v3192` **B5** 는 이 순간 시간별 예보 범위가 달라(예보 반영 · 좋은 날 수가 기대와 다름) · `test_v3139` **E9** 는 동지 D-Day 05시 칸(시각·날씨 의존 — v3.198~v3.200 회차와 같은 종류). `test_v3139` **D1**(hero vs night 1점 차)은 이번 22:00 통일로 **PASS** — C9 는 새 설계(밤 기준 카드 = nightScore · 20시를 고르면 근거 배지가 20시 기준)에 맞추어 기대값을 옮겼습니다. `test_v3187` **C360**(관측 지수 근거 한 줄)은 실서버 v3.200 에서도 같은 33px(구름 68% · 2줄)로 재현되는 날씨 의존입니다.
- 기대값을 옮긴 곳: `test_v3187` A15·A16·A17(README 14시 · 공지 173개 · 1번 3.201) · `test_v3188`~`test_v3200` A1·A2(APP_PATCH 111 · 캐시 2026-12-19.6) · `test_v3190`~`test_v3200` README 첫 절·표기(v3.201) · `test_v3188` A10(확인일 2026.12.19) · `test_v3199` A15·B9(173번의 업데이트) · `test_v3196` A9·A11·B11(사분의자리 달 12% · 04:47 월출) · `test_v3191` B5(04:47 · 12%) · `test_v3139` C9(22:00 통일 설계).
- `sw.js` **`2026-12-19.5`** · 앱 **`v3.200`** (APP_PATCH 110) · 공지 **172개** · 코드 커밋 **f958428** · 문서 **89a3039**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.200` + `2026-12-19.5`** · 핵심 열한 파일 해시 세 곳 동일(`82364e1187`·`eabed05150`·`acf9931267`·`b2ad3db72c`·`32938fc171`·`4aa1fc6b16`·`3996bc4a6d`·`8d4847321e`·`b7b29194d3`·`b0ccf8a41d`·`2e5c7762cc`) · 실서버 `test_v3200` **59/59** · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소).
- 스크린샷 `/workspace/screenshots/v3200/` — before(v3.199 실서버) ↔ after(v3.200 로컬) 116장: `before_glossary_corona_390/1280` ↔ `after_glossary_corona_390/1280`(「> 경고」·「## 부록」·「---」 → ⚠ 경고 띠 · 소제목) · `before_glossary_twilight_390`·`before_glossary_resolution_390`·`before_glossary_fov_390`·`before_glossary_dec_390` ↔ `after_*`(도 → ° · 다우스 한계 · 100mm · `식`→코드 · 「·」 목록) · `before_catalog_aim_390/1280` ↔ `after_*`(라이브뷰 → 라이브 하늘 · 140×32 → 155×32) · `before_records_guide_390/1280` · `before_records_qa_390/1280`(29 → 32) · `before_manual_aim_390` · `before_today_rec_390/1280` · `before_today_scores_390`(28 → 32) · `before_lab_explain_390`(26.5 → 32) · `before_skymap_dock_390`(27 → 30) ↔ `after_*` + 화면 전수(before·after 각 20화면 × 390·1280) — 합 116장(＋점검 기록 `before_sweep.json`·`after_sweep.json`). `/workspace/screenshots/v3200_remote/` — `vercel_*` 10장 · `pages_*` 10장 — 합 20장(예보 429 로 `today_scores` 는 두 주소 모두 없음).

### 남긴 판단
- **자료·값은 그대로, 이름·글자·누름 면만** — 문장 뜻·숫자·좌표·계산은 그대로 두고 화면 이름, 원문 기호, 표기 꼴, 누름 면만 바꿉니다(v3.195~v3.199 와 같은 방식).
- **「라이브 하늘」로 통일, 역사 기록은 그대로** — 화면 탭·차례·설명서 머리글·공지 머리가 이미 쓰는 이름입니다. 공지사항의 옛 회차 글(13곳)은 그때의 기록이라 손대지 않았습니다.
- **용어사전은 자료를 고치지 않고 그리는 쪽에서** — data.js 문장(「---」·「- 」·「## 」·「> 」·백틱)은 원문 그대로 두고 `renderGlossary` 가 화면 꼴로 그립니다. 다만 「도스 한계」·각도 「도」·mm 띄어쓰기·「반드시」는 자료의 표기라 data.js 에서 고쳤습니다.
- **손끝은 30px 까지만** — 13칸 격자의 지수 칸 폭(23px)과 문장 속 글자 링크는 줄·칸 크기를 바꾸지 않으려 그대로 두었습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기) · 데스크톱 「위경도 직접 입력」·「레드라이트 모드」 글자 링크(19~21px · 문장 속 링크) · 본문 km 띄어쓰기(천문 거리 「378,698 km」는 띄우고 명소 거리 「97km」는 붙임 — 자료별 꼴).

## 2026-12-19 08시 대규모 업데이트 (44.51) — 숫자에 이름을, 작은 글자는 한 단 크게 — 관측 명소 카드 「Bortle 5.0 추정」 → 「Bortle 5 추정」(32/34) · 우주 기록관 「660억 / 태양 질량 배」 → 「660억 배 / 태양 질량」(5장) · 화면 「 ~ 」 띄어쓰기 8 → 1 · 「오늘 밤 22:00로 보기」 → 「22:00으로 보기」 · 「밝기 68% · 9.9일」 → 「밝기 68% · 월령 9.9일」 · 10px 미만 글자 18(390)·23(360) → 0 · 관측 로그 눈금 24 → 32px · 시간대 천체·시야 중앙 이름 24 → 30px — 캐시 `2026-12-19.4` · 검사 65개 — 「v3.199」

08시 대규모 회차(실행 08:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.198 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 **숫자에 이름·한 꼴 표기**, **10px 미만의 작은 글자**, 그리고 **손끝 닿는 24px 조작**에서 찾았습니다.

### ① 🏕 관측 명소 카드 Bortle — 「Bortle 5.0 추정」 → 「Bortle 5 추정」 (32/34)
- 실측(수정 전 v3.198 실서버, 390 · 관측 명소 34장): 카드의 Bortle 배지가 **「Bortle 5.0 추정」** 처럼 정수에도 소수 `.0` 이 붙어 **32장**이 그랬습니다(4.5 는 2장). 같은 화면의 지도 목록(`kr-map.js`)은 이미 `nf(bortle, 1).replace(/\.0$/, '')` 로 **「Bortle 5」**, 관측지 선택·「오늘 밤」 요약도 「Bortle 8」이라 이 카드만 혼자 `.0` 을 달고 있었습니다.
- → 카드 배지도 같은 규칙으로 — 정수는 `.0` 을 떼고 **4.5 는 그대로** 둡니다.
- 실측(수정 뒤, 390): 「Bortle N.0 추정」 **32 → 0** · 정수 32장 「Bortle N 추정」 · 4.5 2장 「Bortle 4.5 추정」 · 360·768·1024·1280 도 같음 · 넘침 0.

### ② 🕳️ 우주 기록관 「배」 — 「660억 / 태양 질량 배」 → 「660억 배 / 태양 질량」 (5장)
- 실측(수정 전, 390 · 우주 기록관): 큰 값과 단위 캡션이 **「660억」+「태양 질량 배」**, 「약 1,000억」+「태양 질량 배(추정)」, 「2,150」+「태양 반지름 배」, 「909」+「태양 반지름 배 (예전 1,708)」, 「약 500만」+「태양 밝기 배 (광도)」 — 「배」가 숫자가 아니라 단위 쪽에 붙어 **「태양 질량 배」** 라고 읽혔습니다. 같은 카드의 사실 줄은 이미 「태양 질량 · 약 660억 배」 꼴이었습니다.
- → **「배」를 큰 숫자 쪽으로** — 「660억 배」+「태양 질량」 · 「약 1,000억 배」+「태양 질량(추정)」 · 「2,150배」+「태양 반지름」 · 「909배」+「태양 반지름 (예전 1,708배)」 · 「약 500만 배」+「태양 밝기 (광도)」. 숫자·사실 줄·그림은 그대로.
- 실측(수정 뒤, 390): 첫 카드 값 폭 **61 → 73px** · 「약 1,000억 배」 **91 → 111px** · 5장 모두 카드 머리에서 제목과 **겹침 0**(간격 9px)·넘침 0 · 360·768·1280 도 겹침 0.

### ③ 📐 화면 「 ~ 」 띄어쓰기 — 8 → 1 (세션 범위만 남김)
- 실측(수정 전, 390 · 20화면): 앱은 숫자 범위를 붙여 씁니다(「0~100」 · 「2~6시」 · 「33~38도」 · 「1~2등급」) 그런데 화면 8곳만 **「 ~ 」** 로 띄어 썼습니다 — 초보자 가이드 박명 3줄(「태양 고도 0° ~ −6°」 · 「−6° ~ −12°」 · 「−12° ~ −18°」) · 용어사전 2곳(「0일(삭) ~ 약 29.5일」 · 「1(완전히 어두움) ~ 9(도심) 로 나눈」) · 설명서 「시야 1′ ~ 180°」 · 공지 머리 「2026.11.26 ~ 2026.12.19」 · 명소 세션 범위 「1회 14:00 ~ 6회 21:00」. 특히 「9(도심) 로」 는 조사도 「으로」 가 맞습니다.
- → **붙임 「~」** 로 — 「0°~−6°」 · 「−6°~−12°」 · 「−12°~−18°」 · 「0일(삭)~약 29.5일」 · 「1(완전히 어두움)~9(도심)으로 나눈」 · 「시야 1′~180°」 · 「2026.11.26~2026.12.19」. **「1회 14:00 ~ 6회 21:00」 은 그대로**(v3.196 에서 세션 범위로 정한 꼴).
- 실측(수정 뒤, 390): 20화면(역사 기록·외부 원문 제외)의 「 ~ 」 **8 → 1**(세션 범위 한 곳) · 「9(도심) 로」 **1 → 0** · 360·768·1280 도 1곳.

### ④ 🌙 「오늘 밤」 문구 두 곳 — 「22:00로 보기」 → 「22:00으로 보기」 · 「9.9일」 → 「월령 9.9일」
- 실측(수정 전, 390 · 「오늘 밤」): 낮 안내의 버튼이 **「🌙 오늘 밤 22:00로 보기」** — 같은 앱의 AI 도우미는 이미 「22:00으로 바꾸면」이라 적고, 숫자 0(영) 뒤에는 「으로」가 맞습니다. 요약 달 줄은 **「밝기 68% · 9.9일」** 로 숫자에 이름이 없어, 아래 「달과 태양」의 「월령 9.9일」과 달리 무슨 날수인지 바로 읽히지 않았습니다.
- → 「🌙 오늘 밤 22:00**으로** 보기」 · 「밝기 68% · **월령** 9.9일」.
- 실측(수정 뒤, 390): 버튼 「22:00로」 **1 → 0** · 한 줄 · 달 줄 폭 **83 → 109~115px**(날마다 월령 값에 따라) · 높이 19px 한 줄 그대로 · 360 에서도 한 줄 · 데스크톱 125px·21px · 넘침 0.

### ⑤ 🔤 10px 미만 글자 — 18(390) · 23(360) → 0 (가장 작은 글자 10.24px)
- 실측(수정 전 v3.198 실서버, 20화면): 390 에서 **18개**, 360 에서 **23개**, 데스크톱(768·1024·1280)에서 **2종**이 10px 미만이었습니다 — 스카이맵 타임랩스 다이얼 값 「5분/초」 **8.8px**(`.tm-dial-val` .55/.58rem) · 다이얼 눈금 「0시 · 12월 19일 (토) · 24시」 **9.28px**(`.tm-dock .tm-scale` .58rem) · 관측 로그 사진 추가 「사진」 **9.6px**(`.lf-photo-add small` .6rem) · 밤 타임라인 「완전한 어둠」 등 **9.92px**(`.night-seg span`·`.night-marker::after` .62rem) · 달력 요일 7칸 **9.92px**(`.skc-dow span`) · 사진첩 배지 「공유 · 예시」 **9.92px**(`.ms-badge`) · 공지 「최신」 **9.92px**(`.nt-badge`) · 360 라이브 퀵 버튼 **9.92px**(`.lq-btn`) · 데스크톱 「센서 원시값」 **9.92px**(`.lo-raw-tag`) · 도감 메시에 배지 「M7」 등 **9.92px**(`.obj-mbadge`).
- → 모두 **한 단 위(.66rem = 10.56px)** 로. 크기만 올리고 배치·줄 수는 그대로.
- 실측(수정 뒤, 390·360·768·1024·1280, 20화면): 10px 미만 글자 **18·23·2종 → 0** · 화면의 가장 작은 글자 **10.24px**(`.skc-sc`·`.skc-pct`·`.flag` 등 종전 그대로) · 스카이맵 다이얼 값 「5분/초」 폭 30px ≤ 다이얼 50px · 360 라이브 퀵 버튼 4개 한 줄(오른쪽 255 → 271 ≤ 360) · 넘침 0.

### ⑥ 👆 손끝 크기 — 관측 로그 눈금 24 → 32px · 시간대 천체 24 → 30px · 시야 중앙 이름 24 → 30px
- 실측(수정 전, 390): 관측 로그 시상·투명도 **1~5 눈금 10개**가 **24×24px**(`.lf-tick` · `.lf-scale-ticks` 높이 24), 「오늘 밤」 시간대별 추천 천체 **9곳**의 누름 줄이 **24px**(`.hour-obj`), 라이브 하늘 시야 중앙 천체 이름 버튼이 **24px**(`.lc-name`).
- → 로그 눈금 **32×32px**(상자 높이 24 → 32, `overflow: visible` 로 양 끝 눈금 누름 면도 잘리지 않게 — 중심 38·117·195·274·352 그대로) · 시간대 천체 **min-height 30px** · 시야 중앙 이름 **min-height 30px**.
- 실측(수정 뒤, 390): 로그 눈금 **24×24 → 32×32** 10개(첫 눈금 26~50 → 22~54 · 끝 340~364 → 336~368, 390 안) · 시간대 천체 **24 → 30px** 9곳 · 시야 중앙 이름 **24 → 30px** · 넘침 0.

### ⑦ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 도감 등급·거리 숫자, 기록관 숫자·사실 줄, 20화면 배치·색, 화면 id·해시 모두 그대로. 바뀐 것은 Bortle `.0`, 기록관 배지 다섯 장의 값·단위 자리, 띄운 「 ~ 」 일곱 곳, 낮 버튼의 「으로」, 달 줄의 「월령」, 열 자리의 글자 크기, 세 곳의 누름 면.

### ⑧ 🔍 전수 점검
- 수정 전 v3.198 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑨ ✅ 검증·배포
- 새 검사 `tools/test_v3199.py` **65검사** — 판·소스 계약 16 · 390 실측 21 · 레드라이트 5 · 폭별 23 — **로컬 65/65** · 실서버 검증은 아래.
- 회귀(로컬): `test_v3198` 68/68 · `test_v3197` 48/48 · `test_v3196` 43/43 · `test_v3195` 37/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 44/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3167` 30/30 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 73/74 · `test_v3113` 19/21.
- ⚠️ 미통과 3건은 모두 이번 판과 무관합니다. `test_v3195` **B1** 은 뉴스 기사 제목의 하이픈(「NASA 크루-13 임무…」 2건 · 외부 기사 제목이라 손대지 않음) · `test_v3192` **B5** 는 이 순간 Open-Meteo 시간당 한도(429)로 예보가 없어 달력 요약이 어긋남(v3.195~v3.198 회차와 같은 사유) · `test_v3139` **D1** 은 「밤 전체로」 카드 복귀(hero 35 vs night 34 — v3.197·v3.198 회차와 같은 값) · `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(15.2°)여서 「지평선 아래」 기대와 다름(시각 의존).
- 기대값을 옮긴 곳: `test_v3187` A15·A16·A17(공지 171개 · 1번 3.199) · `test_v3188`~`test_v3198` A1·A2 · `test_v3190`~`test_v3197` README 첫 절·표기 · `test_v3182` A5·A9·B3·B5·B14(시야 중앙 이름 30 · 눈금 32 · 시간대 천체 30) · `test_v3167` D2(「월령」) · `test_v3198` A13(공지 171개).
- `sw.js` **`2026-12-19.4`** · 앱 **`v3.199`** (APP_PATCH 109) · 공지 **171개** · 코드 커밋 **`4d82564`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.199` + `2026-12-19.4`** · 핵심 열한 파일 해시 세 곳 동일(`9ad7c2f4e7`·`ed54ceb54e`·`9f3351db66`·`1b785cfd64`·`ed2ea67fac`·`d00d06f839`·`cd0959cbc3`·`7d39548fe6`·`c32ac0a308`·`7291deaffb`·`09ec89b30d`) · 실서버 `test_v3199` **65/65** · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소 모두).
- 스크린샷 `/workspace/screenshots/v3199/` — before(v3.198 실서버) ↔ after(v3.199 로컬): `before_sites_bortle_390/1280` ↔ `after_sites_bortle_390/1280`(Bortle 5.0 → 5) · `before_records_bat_390/1280` ↔ `after_records_bat_390/1280`(660억 / 태양 질량 배 → 660억 배 / 태양 질량) · `before_guide_twilight_390` ↔ `after_guide_twilight_390`(0° ~ −6° → 0°~−6°) · `before_glossary_moonage_390`·`before_glossary_bortle_390` ↔ `after_*`(0일(삭) ~ / 9(도심) 로) · `before_manual_fov_390` ↔ `after_manual_fov_390`(1′ ~ 180° → 1′~180°) · `before_notices_head_390` ↔ `after_notices_head_390`(2026.11.26 ~ …) · `before_today_daynote_390/1280` ↔ `after_*`(22:00로 → 22:00으로) · `before_today_moon_390/1280` ↔ `after_*`(9.9일 → 월령 9.9일) · `before_skymap_dock_390`·`before_calendar_dow_390`·`before_mysky_badge_390`·`before_notices_badge_390`·`before_today_hourcell_390` ↔ `after_*`(10px 미만 글자) · `before_plan_ticks_390`·`before_live_center_390` ↔ `after_*`(24 → 32 · 30px), 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 120장(＋점검 기록 `before_sweep.json`). `/workspace/screenshots/v3199_remote/` — `vercel_*` 11장(sites_bortle 390·1280 · records_bat 390 · guide_twilight 390 · manual_fov 390 · notices_head 390 · notices_badge 390 · today_daynote 390 · today_moon 390 · skymap_dock 390 · plan_ticks 390) · `pages_*` 11장(같은 11장) — 합 22장.

### 남긴 판단
- **자료·값은 그대로, 보이는 글자·크기만** — 문장 뜻·숫자·좌표·계산은 손대지 않고 꼴·크기·누름 면만 바꿉니다(v3.192·v3.195·v3.196·v3.197·v3.198 과 같은 방식).
- **Bortle 은 지도 목록(kr-map.js)과 같은 규칙** — 이미 그 파일이 `.replace(/\.0$/, '')` 로 쓰고 있어 새 규칙을 만들지 않았습니다. **기록관 「배」는 숫자 쪽에** — 같은 카드 사실 줄의 「약 660억 배」와 한 꼴.
- **「~」는 붙임, 세션 범위만 예외** — v3.196 에서 「1회 14:00 ~ 6회 21:00」을 세션 범위로 정해 둔 꼴은 그대로 두었습니다.
- **10px 미만만 한 단 위로** — 10.24px 이상은 손대지 않아 줄·칸 크기가 그대로입니다(달력 칸·시간별 구름 칸 등).
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기) · 「라이브뷰」/「라이브 하늘」 두 이름(남현님이 쓰시는 말) · 본문 단위 띄어쓰기(「100 mm」/「100mm」) — 자료 문장이 많아 이번에는 화면 「 ~ 」만 맞췄습니다.

## 2026-12-19 06시 대규모 업데이트 (44.50) — 낯선 낱말·빠진 단위는 한 꼴로, 카드 제목 줄은 고르게 — 달력 최고점 안내 「맑은 삭밤」 → 「달 없는 맑은 밤」(삭밤 1 → 0) · 관측 명소 지수 칩 34장 「관측 12 · 어려움」 → 「관측 12점 · 어려움」 · 명소 구름 요약 「맑음(25%↓)」 → 「맑음(25% 이하)」 · 계산기 단위 「4.2 px」→「4.2px」 · 「2.40 µm」→「2.40µm」 · 학습관 JWST 「−237 °C」 → 「−237°C」 · 게시판 제목·관측 원리·가이드 펼침 줄 외톨이 줄 → 고른 줄(text-wrap: balance) — 캐시 `2026-12-19.3` · 검사 62개 — 「v3.198」

06시 대규모 회차(실행 06:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.197 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내·문구·정보 위계**를 **낯선 낱말과 빠진 단위**, 그리고 **카드 제목의 외톨이 줄**에서 찾았습니다.

### ① 🗓 달력 최고점 안내 — 「맑은 삭밤」 → 「달 없는 맑은 밤」 (삭밤 1 → 0)
- 실측(수정 전 v3.197 실서버, 390 · 달력): 안내 줄이 「지금 관측지 서울(Bortle 8)에서 **맑은 삭밤**이 75점이 최고입니다.」 — 앱의 다른 곳은 같은 뜻을 「달 없음」으로 적고, 용어사전에도 「삭 (new moon)」만 있어 「삭밤」이 설명 없는 낯선 낱말이었습니다.
- → 「지금 관측지 서울(Bortle 8)에서 **달 없는 맑은 밤**이 75점이 최고입니다.」(코드 주석도 같은 말로).
- 실측(수정 뒤, 390): 달력 화면 글자의 「삭밤」 **1 → 0** · 안내 줄 2줄·높이 28px 그대로 · 가로 넘침 0.

### ② 🏕 관측 명소 관측 지수 칩 — 「관측 12 · 어려움」 → 「관측 12점 · 어려움」 (34장)
- 실측(수정 전, 390 · 관측 명소 34장): 카드의 지수 칩이 **「관측 12 · 어려움」** 로 단위 「점」이 빠져 있었습니다. 같은 카드의 설명(title)은 「관측 지수 12점(어려움)」, 지도 발치 범례도 「0~100점」이라 두 꼴이 섞였습니다.
- → 「관측 12**점** · 어려움」 (34장 모두).
- 실측(수정 뒤, 390): 「관측 NN점 · 등급」 **34/34** · 폭 **95 → 107px** · 높이 22px 한 줄 그대로 · 잘림·넘침 0.

### ③ ☁️ 관측 명소 구름 요약 — 「맑음(25%↓)」 → 「맑음(25% 이하)」 (한 꼴)
- 실측(수정 전, 390): 지도 아래 구름 요약이 「☁️ 오늘 밤 18–06시 구름 — 34곳 중 0곳이 맑음**(25%↓)** · 관측 좋은 곳 0곳 · 가장 맑은 곳 강릉 안반데기 57%」 — 「오늘 밤」 시간별 구름양 범례가 같은 경계를 「맑음 25% 이하」라 적는데 이 줄만 화살표 기호로 줄여 썼습니다.
- → 「맑음**(25% 이하)**」.
- 실측(수정 뒤, 390): 「25%↓」 **1 → 0** · 「25% 이하」 0 → 1 · 한 줄(높이 13px) 그대로 · 가로 넘침 0.

### ④ 🧮 촬영 · 광학 계산기 단위 — 「4.2 px」→「4.2px」 · 「2.40 µm」→「2.40µm」
- 실측(수정 전, 390 · lab): 같은 화면에서 단위를 **띄운 곳**(「별이 번지는 길이 **4.2 px**」 · 「픽셀 피치 **2.40 µm**」)과 **붙인 곳**(「**20.6″**」 · 「**0.73px**」 · 「**15px**」 · 「**7.1초**」 · 「**2.40µm**이면」)이 섞여 있었습니다.
- → 계산기 화면의 두 자리를 **붙임**으로 — 「4.2px」 · 「2.40µm」. 값·계산 그대로(7.1초 · 5.8초 · 20.6″ · 4.2px · 5.1픽셀(15px)).
- 실측(수정 뒤): 계산기 화면 글자의 띄운 단위 **2 → 0** · `#exTrail` 「4.2 px」→「4.2px」 · `#exPitch` 「2.40 µm」→「2.40µm」.

### ⑤ 🔭 학습관 JWST — 「−237 °C」 → 「−237°C」 (마지막으로 남은 띄운 °C)
- 실측(수정 전, 390 · 학습관 「개념 검색」 JWST): 같은 단원 그림은 「(−237**°C**)」인데 본문 문장만 「36 K(약 −237 **°C**)까지」로 띄어 썼습니다(v3.186·v3.197 에서 °C 한 꼴로 맞춘 뒤 남은 한 곳).
- → 「36 K(약 −237**°C**)까지」.
- 실측(수정 뒤): 단원 글자 「−237°C」 **2**(그림 + 문장) · 「−237 °C」 **0**.

### ⑥ 📐 카드 제목 외톨이 줄 — 게시판 글 제목 · 관측 원리 펼침 줄 · 가이드 펼침 줄
- 실측(수정 전, 390): v3.196 이 「오늘 밤」 D-Day·일정 제목에 `text-wrap: balance` 를 넣은 뒤에도 마지막 줄에 낱말 하나만 남은 자리가 셋 있었습니다 — 게시판 글 제목 「공유 게시판을 열었습니다 — 이렇게 쓰면 / **좋아요**」([283, 47]px) · 관측 원리 펼침 줄 「스마트폰 다중 프레임 스태킹은 왜 효과가 / **있는가**」([240, 48]) · 「구경이 크면 왜 더 많이 보이는가 — 집광력과 / **분해능**」([115…]) · 「왜 행성은 반짝이고 별은 반짝이는가 — 점광원과 / **원반**」([99]) · 가이드 「원리 자세히 보기 — 왜 여러 장을 겹치면 / **깨끗해지나**」([225, 64]).
- → `.bd-ttl` · `.principle summary` · `.explain summary` 에 `text-wrap: balance` (줄 수·높이는 그대로, 줄만 고르게).
- 실측(수정 뒤, 390): 게시판 제목 **[283, 47] → [179, 151]**(높이 43 그대로) · 관측 원리 두 줄 3곳 **[115→202 · 48→186 · 99→202]** (높이 78 그대로) · 가이드 **[225, 64] → [127, 163]**(높이 47 그대로) · 360 에서도 외톨이 0 · 768~1280 은 한 줄 그대로.

### ⑦ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 도감 등급·거리 숫자, 20화면 배치·색, 화면 id·해시 모두 그대로. 바뀐 것은 안내 한 줄, 명소 지수 칩의 「점」, 구름 요약의 괄호 말, 계산기 단위 두 곳의 띄어쓰기, JWST 문장의 °C, 세 곳의 줄 고르기.

### ⑧ 🔍 전수 점검
- 수정 전 v3.197 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑨ ✅ 검증·배포
- 새 검사 `tools/test_v3198.py` **68검사** — 판·소스 계약 15 · 390 실측 17 · 레드라이트 6 · 폭별 30 — **로컬 68/68 · Vercel 68/68 · GitHub Pages 68/68**. (Open-Meteo 시간당 한도 429 중에도 명소 점수·구름 줄을 같은 조건으로 재려고 검사에 고정 예보를 넣었습니다.)
- 회귀(로컬): `test_v3197` 48/48 · `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 72/74 · `test_v3113` 19/21.
- ⚠️ 미통과 5건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 시간당 한도(429)로 예보가 없어 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.195~v3.197 회차와 같은 사유). `test_v3191` **E1** 은 06시대라 깃발이 「박명 중」으로 떠 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 대비 자체는 5.28). `test_v3139` **D1** 은 「밤 전체로」 카드 복귀(hero 36 vs night 34) · **E9** 는 D-Day 동지(05:50) 카드 05시 칸 56 vs hero 29 (예보·시각 변동 — v3.197 회차와 같은 72/74). `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(44.7°)여서 「지평선 아래」 기대와 다름(시각 의존). `test_v3137` 은 날씨 의존 검사가 많아 이번 429 동안 점수 줄이 비어 미통과(제품 변경과 무관 · 기대값 C9「관측 좋음 N곳」은 이번 문구에 맞춰 고침).
- 기대값을 옮긴 곳: `test_v3137` C9(「관측 좋음 N곳」) · `test_v3187` A15·A16·A17(공지 170개 · 1번 3.198) · `test_v3188`~`test_v3197` A1·A2 · `test_v3190` A10·A11 · `test_v3191` A12·A13 · `test_v3192` A18·A19 · `test_v3193` A10·A11 · `test_v3194` A12·A13·A14 · `test_v3195` A10·A11·A12 · `test_v3196` A12·A13·A14 · `test_v3197` A11·A12·A13·A14.
- `sw.js` **`2026-12-19.3`** · 앱 **`v3.198`** (APP_PATCH 108) · 공지 **170개** · 코드 커밋 **`b446244`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.198` + `2026-12-19.3`** · 핵심 열한 파일 해시 세 곳 동일(`b4b204b780`·`b3a1d17339`·`da7907a473`·`a6111f963c`·`b3364389cf`·`444fbb4830`·`71dbac6c24`·`61e560211e`·`1bd3cb078f`·`934f8db864`·`8a970b32bc`) · 실서버 `test_v3198` **68/68** · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소 모두).
- 스크린샷 `/workspace/screenshots/v3198/` — before(v3.197 실서버) ↔ after(v3.198 로컬): `before_calendar_ceil_390` ↔ `after_calendar_ceil_390`(맑은 삭밤 → 달 없는 맑은 밤) · `before_sites_card_390` ↔ `after_sites_card_390`(관측 37 · 어려움 → 관측 37점 · 어려움) · `before_sites_cloud_view_390` ↔ `after_sites_cloud_view_390`(25%↓ · 관측 좋은 곳 → 25% 이하 · 관측 좋음) · `before_sites_cloud_360` ↔ `after_sites_cloud_360`(360 에서도 두 줄) · `before_lab_units_390` ↔ `after_lab_units_390`(4.2 px · 2.40 µm → 4.2px · 2.40µm) · `before_learn_jwst_390` ↔ `after_learn_jwst_390`(−237 °C → −237°C) · `before_board_title_390` ↔ `after_board_title_390`([283, 47] → [179, 151]) · `before_science_s1/s2/s3_390` ↔ `after_science_s1/s2/s3_390`(끝줄 115 · 48 · 99 → 202 · 186 · 202) · `before_guide_explain_390` ↔ `after_guide_explain_390`([225, 64] → [127, 163]) + `sites_cloud_390`, 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 104장. `/workspace/screenshots/v3198_remote/` — `vercel_*` 10장(calendar_ceil 390·1280 · sites_card 390·1280 · sites_cloud 390 · lab_units 390 · learn_jwst 390 · board_title 390 · science_summary 390 · guide_explain 390) · `pages_*` 10장(같은 10장) — 합 20장.

### 남긴 판단
- **자료·값은 그대로, 보이는 글자만** — 문장 뜻·숫자·좌표·계산은 손대지 않고 낱말·단위 꼴·줄 나눔만 바꿉니다(v3.192·v3.195·v3.196·v3.197 과 같은 방식).
- **「삭밤」 대신 「달 없는 밤」** — 달력 칸이 이미 쓰는 말(「달 없음」)과 같은 꼴. **「점」은 붙임** — 같은 카드의 title·지도 범례가 이미 쓰던 단위.
- **단위는 숫자에 붙임** — 계산기 화면의 다수 꼴(20.6″ · 0.73px · 15px · 7.1초)에 맞춤.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기) · 달력 설명문의 「2~6시」 같은 어림 시각 범위 · 명소 카드 거리 「42km」·해발 「437m」 같은 자료 표기.

## 2026-12-19 04시 대규모 업데이트 (44.49) — 펼쳐야 보이는 글자까지 한 꼴로, 배경에 묻히던 두 자리 — 도감 상세에 남은 하이픈 음수 38 → 0(대표 52개 중 38개 상세 · 한 꼴 U+2212) · 온도 단위 ℃ 11 → 0(한 꼴 °C) · 명소 카드 좌표 대비 3.82 → 5.07:1 · 도감 정렬 표기 2.78 → 5.66:1 · 「오늘 밤」 빠른 칩 「12/22 작은곰자리」 → 「12/22 작은곰자리 유성우」 · 계산기 「화소」 → 「픽셀」 — 캐시 `2026-12-19.2` · 검사 48개 — 「v3.197」

04시 대규모 회차(실행 04:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.196 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·UI**와 **② 안내 문구·정보 위계**를 **펼쳐야 보이는 글자(도감 상세)** 와 **배경에 묻혀 있던 두 자리**에서 찾았습니다.

### ① ➖ 도감 상세에 남은 하이픈 음수 — 대표 52개 중 38개 상세, 38 → 0
- 실측(수정 전 v3.196 실서버, 390 · 대표 천체 52개 상세를 하나씩 열어 화면 글자 검사): v3.195 가 20개 화면의 하이픈 음수 18곳을 U+2212(−)로 바꿨지만, **도감 상세를 펼쳤을 때** 보이는 절대등급·1 AU 기준 H 가 `toFixed(2)` 를 그대로 써서 ASCII 하이픈으로 나왔습니다 — 베텔게우스 **`-5.97등`** · 리겔 **`-6.98등`** · M42 **`-4.07등`** · 금성 **`H -3.89등 (1 AU 기준)`** · 목성 **`H -5.88등`** · 토성 `H -4.39등` · 수성·달의 과학 설명 **`밤 -180℃` · `밤 -170℃`**. 대표 52개 중 **38개 상세**에 하나 이상.
- → `absMagText` 의 H·M 과 `ucBrief` 의 등급을 `nf()` 로(음수면 U+2212). `data.js` 과학 설명의 `밤 -180℃`·`밤 -170℃` 도 `−180°C`·`−170°C` 로.
- 실측(수정 뒤, 같은 52개 상세): ASCII 하이픈 음수 **38 → 0개 상세** · 베텔게우스 `−5.97등` · 금성 `H −3.89등 (1 AU 기준)` · 목성 `H −5.88등` · 수성 `낮 430°C, 밤 −180°C`.

### ② 🌡 온도 단위가 두 꼴 — ℃ 11 → 0, 한 꼴 °C
- 실측(수정 전 v3.196): 기록관·학습 원리·우주 자료는 **`°C`**(records 7 · learn-plus 3 · learn-figs 2 · space-data 5), 그런데 관측 명소·도감 과학 설명·학습관·Q&A 는 **`℃`(U+2103) 11곳** — `data.js` 8(명소 「여름에도 밤 기온 **10℃**」 · 수성 430℃·-180℃ · 금성 465℃ · 태양 5,500℃·1,500만℃ · 달 120℃·-170℃) · `learn.js` 2(460℃) · `learn-qna.js` 1(2,000~5,000℃) — 같은 앱에서 두 꼴이 섞였습니다.
- → **`°C`** 한 꼴로. 값·숫자는 그대로.
- 실측(수정 뒤): 자료의 `℃` **11 → 0** · 390·1280 20화면 화면 글자의 `℃` **0** · 도감 상세 52개 `℃` **0** · `°C` 는 종전 + 11.

### ③ 🎨 배경에 묻히던 두 자리 — 명소 카드 좌표 3.82 → 5.07:1 · 도감 정렬 표기 2.78 → 5.66:1 (WCAG AA)
- 실측(수정 전 v3.196 실서버, 390 · 글자를 투명으로 하고 실제 배경 픽셀과 대비): 관측 명소 카드 34곳의 좌표(`.site-coord` · 「37.58°N 127.46°E」 · 11.8px)가 `opacity: .82` 때문에 **3.82:1**(레드라이트 3.77) · 도감 수 줄의 정렬 표기(`.cc-sort` · 「· 메시에 우선」)가 `opacity: .62` 때문에 **2.78:1**(레드라이트 2.71) — 작은 글자 AA 4.5:1 아래.
- → 두 곳의 흐림(opacity)만 걷어냄 (`--faint` 그대로) — `.site-coord` **5.07:1**(레드라이트 5.03) · `.result-count .cc-sort` **5.66:1**(레드라이트 5.61).
- 실측(수정 뒤, 390): 좌표 34곳 **5.07:1** · 정렬 표기 **5.66:1** · 레드라이트 5.03 · 5.61 · 글자·폭 그대로 · 넘침 0.

### ④ ☄️ 「오늘 밤」 빠른 칩 — 「12/22 작은곰자리」 → 「12/22 작은곰자리 유성우」
- 실측(수정 전 v3.196, 390): 「오늘 밤」 맨 위 빠른 칩이 **「☄️ 12/22 작은곰자리」** — 옆 칩 「🌕 12/24 보름달」과 달리 무슨 현상인지(유성우)를 적지 않아 별자리 이름처럼 읽혔습니다. `qaChipLabel` 이 유성우 제목의 「유성우 극대」를 통째로 떼어 내고 있었습니다(전체 이름은 title·aria-label 에만).
- → 유성우는 **「극대」만** 떼고 **「유성우」를 남김** — 「☄️ 12/22 작은곰자리 유성우」. 이름 길이 한도는 유성우만 14자(「남쪽 물병자리 델타 유성우」가 잘리지 않게) · 다른 현상 칩은 그대로.
- 실측(수정 뒤): 칩 글자 「☄️ 12/22 작은곰자리 유성우」 · 폭 **151 → 193px**(360: 174 · 768~1280: 198) · 오른쪽 207px(390 안) · 잘림·넘침 0 · aria-label·title 은 「작은곰자리 유성우 극대 · 12월 22일 22:00」 그대로.

### ⑤ 🔤 촬영 · 광학 계산기 — 같은 것을 두 이름 「화소」·「픽셀」 → 「픽셀」 하나로
- 실측(수정 전 v3.196, 390 · lab): 한 화면 안에서 같은 것을 **「화소」**(화소 수 (MP) · 센서·화소에서 계산 · 5.1화소(15px) · 화소 기준 0.73px · 「원리」 문단의 화소 환산 각도 · 그림 눈금 20화소 · 툴팁)와 **「픽셀」**(픽셀 피치 · 픽셀당 화각 · 1픽셀 · 2픽셀 · 픽셀 2.40µm… · 한 픽셀)로 섞어 썼습니다. 앱의 다른 화면(용어·원리·Q&A 등)은 「픽셀」.
- → 계산기 화면의 「화소」를 **「픽셀」**로 — 「픽셀 수 (MP)」 · 「센서·픽셀에서 계산」 · 「5.1픽셀(15px) 늘어남」 · 「픽셀 기준 0.73px」 · 「픽셀 환산 각도」 · 그림 눈금 「20픽셀」 · 툴팁 「센서 한 픽셀의 물리적 크기」.
- 실측(수정 뒤): 계산기 화면 글자의 「화소」 **0** · 값·계산 그대로(7.1초 · 5.8초 · 4.2px · 5.1픽셀(15px)).

### ⑥ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 도감 등급·거리 숫자, 20화면 배치·색, 화면 id·해시 모두 그대로. 바뀐 것은 도감 상세의 음수 부호, 온도 단위 한 꼴, 흐림(opacity) 두 곳, 유성우 칩 이름, 계산기의 「픽셀」.

### ⑦ 🔍 전수 점검
- 수정 전 v3.196 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3197.py` **48검사** — 판·소스 계약 16 · 390 실측 19 · 레드라이트 대비 3 · 폭별 10 — **로컬 48/48 · Vercel 48/48 · GitHub Pages 48/48**.
- 회귀(로컬): `test_v3196` 43/43 · `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 72/74 · `test_v3113` 19/21.
- ⚠️ 미통과 5건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 예보가 없어 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.195·v3.196 회차와 같은 사유). `test_v3191` **E1** 은 한밤 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존). `test_v3139` **D1** 은 「밤 전체로」 카드가 그 밤 지수로 돌아오지 않는 검사(hero 36 vs night 34 · v3.195 실서버에서도 같은 값) · **E9** 는 D-Day 동지(05:50) 카드를 누른 뒤 05시 칸(56)과 카드(29)가 다르다는 검사(예보·시각 변동 — v3.196 회차 73/74 → 이번 72/74, 제품 변경과 무관). `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(64.0°)여서 「지평선 아래」 기대와 다름(시각 의존).
- 기대값을 옮긴 곳: `test_v3196` A1·A2·A12·A13·A14 · `test_v3195` A1·A2·A9·A10·A11·A12 · `test_v3194` A1·A2·A12·A13·A14 · `test_v3193` A1·A2·A10·A11 · `test_v3192` A1·A2·A18·A19 · `test_v3191` A1·A2·A12·A13 · `test_v3190` A1·A2·A10·A11 · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A15·A16·A17(공지 169개 이상).
- `sw.js` **`2026-12-19.2`** · 앱 **`v3.197`** · 공지 **169개** · 코드 커밋 **`c258f9e`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.197` + `2026-12-19.2`** · 핵심 열한 파일 해시 세 곳 동일(`81e85bc3c5`·`d8d7962f43`·`55d87bb7af`·`077e4d49a5`·`77422950ee`·`2e7fb72a82`·`4a39e4c2e3`·`934f8db864`·`d6ce5fc47d`·`8bfc5945c8`·`8a247e5a83`) · 실서버 `test_v3197` **48/48** · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소 모두).
- 스크린샷 `/workspace/screenshots/v3197/` — before(v3.196 실서버) ↔ after(v3.197 로컬): `before_modal_mercury_science_390` ↔ `after_modal_mercury_science_390`(430℃ · -180℃ → 430°C · −180°C) · `before_modal_moon_science_390` ↔ `after_modal_moon_science_390`(120℃ · -170℃ → 120°C · −170°C) · `before_modal_venus_390` ↔ `after_modal_venus_390`(H -3.89등 → H −3.89등) · `before_modal_jupiter_390` ↔ `after_modal_jupiter_390`(H -5.88등 → H −5.88등) · `before_modal_betelgeuse_390` ↔ `after_modal_betelgeuse_390`(-5.97등 → −5.97등) · `before_sites_coord_390` ↔ `after_sites_coord_390`(좌표 흐림 → 5.07:1) · `before_sites_temp_390` ↔ `after_sites_temp_390`(10℃ → 10°C) · `before_catalog_sort_390` ↔ `after_catalog_sort_390`(정렬 표기 2.78 → 5.66:1) · `before_today_chips_390` ↔ `after_today_chips_390`(「12/22 작은곰자리」 → 「12/22 작은곰자리 유성우」) · `before_lab_units_390` ↔ `after_lab_units_390`(화소 수 → 픽셀 수) · `before_lab_note_390` ↔ `after_lab_note_390`(5.1화소 → 5.1픽셀), 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 106장. `/workspace/screenshots/v3197_remote/` — `vercel_*` 14장 · `pages_*` 14장 — 합 28장.

### 남긴 판단
- **자료·값은 그대로, 보이는 글자만** — 문장 뜻·숫자·좌표는 손대지 않고 부호·단위 꼴·이름만 바꿉니다(v3.192·v3.195·v3.196 과 같은 방식).
- **온도 단위는 °C 하나로** — 앱의 다섯 파일(records·learn-plus·learn-figs·space-data·data-catalog)이 이미 쓰던 꼴.
- **계산기는 「픽셀」로** — 앱의 다른 화면(용어사전·관측 원리·Q&A)이 쓰는 이름.
- **좌표 흐림은 걷어냄** — 색(`--faint`)은 그대로 두고 opacity 만 1로 (5.07:1 · 레드 5.03:1). 도감 정렬 표기도 같은 방식(5.66 · 5.61).
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기) · 달력 설명문의 「2~6시」 같은 어림 시각 범위.

## 2026-12-19 00시 대규모 업데이트 (44.48) — 인용 부호도 시각도 한 꼴로, 카드 제목은 줄을 고르게 — 화면 글자의 직선 인용 부호 29 → 0(한 꼴 「」 · 문장 109개) · 관측 명소 운영시간에 남은 ~시 범위 3 → 0(19:00–21:00 · 20:00–21:00 · 18:30–21:00) · 「오늘 밤」 요약 「달 출/몰」 → 「월출 / 월몰」 · 자료 시각 「새벽 4:50 월출」·「천문박명 6:13」 → 04:50 · 06:13 · D-Day·일정 카드 제목 외톨이 줄 2 + 3 → 0(text-wrap: balance) · 「앞으로 30일」 안내 괄호 문구 정리 — 「v3.196」

00시 대규모 회차(실행 00:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.195 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 디자인·타이포그래피**와 **② 안내 문구·정보 위계**를 **같은 앱에서 인용 부호가 두 꼴로 섞여 있던 것**, 그리고 **카드 제목의 외톨이 줄**에서 찾았습니다.

### ① ❝ 화면에 적는 인용 부호가 두 꼴 — 직선 인용 부호 29 → 0, 한 꼴 「」
- 실측(수정 전 v3.195 실서버, 390 · 20화면, 공지·자료관 제외): 같은 앱에서 인용 부호가 **「…」 59곳**과 **ASCII "…" 29곳**(15쌍)**으로 섞여 있었습니다 — 「오늘 밤」 추천의 「"반짝이는 다이아몬드"」(도감 설명에서도), 달력 일정 설명 「"반짝이지 않는 청록색 점"」·「"한국에서 볼 만한 월식"」, 관측 명소 「"도심 탈출"」·「"여행과 함께"」·「"별바다"」, 초보자 가이드 「"별 보기"」·「"반짝이지 않는 점"」·「"별이 없네"」·「"뿌연 띠"」·「"해가 졌는데 왜 안 보이지"」 2곳, 관측 원리 「"시상 좋은 밤"」 등. 도감 상세 설명·Q&A·우주 기록관 등까지 합치면 문장 **109개**.
- → 자료·문장 값은 그대로 두고 **인용 부호만** 「」 한 꼴로. `data.js` 57 · `data-extra.js` 8 · `records.js` 14 · `learn-qna.js` 20 · `space-data.js` 2 · `learn-plus.js` 4 · `learn-figs.js` 4개 문장 + `index.html` 문장 5곳. 공지사항의 지난 기록과 NASA 자료관·뉴스의 원문(영어)은 그대로입니다.
- 실측(수정 뒤, 390 · 20화면): 화면 글자의 ASCII "…" **29 → 0** · 화면에 보이는 「…」 **59 → 74곳**.

### ② 🕘 남은 시각 범위 「~」 — 관측 명소 운영시간 3 → 0
- 실측(수정 전, 390 · 관측 명소 34장): 「계절별 18:30–21:00 (3~5·10~11월 **19~21시** / 6~9월 **20~21시** / 12~2월 **18:30~21시**)」 — v3.192 가 `HH:MM~HH:MM` 만 줄표로 바꾸면서 `~시` 로 끝나는 시각 범위 **3개**가 남았습니다.
- → `dashClock` 에 두 규칙 더하기 — `HH:MM~H시` → `HH:MM–HH:00`, `H~H시` → `HH:00–HH:00`. 「3~5·10~11월」 같은 달 범위와 「1회 14:00 ~ 6회 21:00」 세션 범위는 그대로.
- 실측(수정 뒤): 운영시간의 ~시 **3 → 0** · 「19:00–21:00 · 20:00–21:00 · 18:30–21:00」.

### ③ 🌙 「달 출/몰」 → 「월출 / 월몰」 · 자료 시각 두 자리(04:50 · 06:13)
- 실측(수정 전, 390): 같은 값을 「오늘 밤」 요약 카드는 **「달 출/몰 13:14 / 03:08」**, 바로 아래 「달과 태양」 패널은 **「월출 / 월몰 13:14 / 03:08」**, 체크리스트는 「월출·월몰」 이라 적었습니다. 달력 일정 설명에는 「(새벽 **4:50** 월출)」·「(천문박명 **6:13**)」처럼 한 자리 시각 **2곳**(data-extra 에도 1곳).
- → 요약 카드 라벨을 **「월출 / 월몰」**(탭 설명도 「뜨는 시각(월출) · 지는 시각(월몰)」), 자료 시각은 **04:50 · 06:13** 두 자리로.
- 실측(수정 뒤, 390): 라벨 폭 **38 → 52px**, 값 오른쪽 285px(390 안) · 넘침·잘림 0 · 한 자리 시각 0.

### ④ 📐 D-Day·일정 목록 카드 제목 — 외톨이 줄 2 + 3 → 0
- 실측(수정 전, 390): 「오늘 밤」 D-Day 카드 제목이 「동지 (05:50) — 밤이 가장 긴 / **날**」·「사분의자리 유성우 극대 (ZHR / **80**)」, 달력 일정 목록에 「2028.12.31 개기월식 — 2027년에 없던 월식의 다음 / **기회**」 — 마지막 줄에 낱말 하나만 남았습니다.
- → `.dd-title` · `.event-body strong` 에 `text-wrap: balance` (v3.180 의 문단·제목 규칙과 같은 값). 줄 수는 그대로 두고 줄을 고르게 나눕니다 — 「동지 (05:50) — / 밤이 가장 긴 날」 · 「사분의자리 유성우 / 극대 (ZHR 80)」.
- 실측(수정 뒤): 390 D-Day·일정 제목 외톨이 줄 **2 + 3 → 0** · 360·768·1024·1280 에서도 0 · 줄 수·카드 높이 그대로(넘침 0).

### ⑤ ✍️ 「앞으로 30일」 안내 — 괄호·가운뎃점 겹침 덜기
- 실측(수정 전, 390): 「오늘부터 30일 · 같은 관측지 기준 · 달 밝기·어두운 시간**·(예보 구간 구름·강수)**으로 계산」 — 가운뎃점이 괄호를 열어 「…시간·(…」 모양이었습니다.
- → **「…달 밝기·어두운 시간·예보가 있는 날의 구름·강수로 계산」**. 계산·값은 그대로.

### ⑥ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 20화면 배치·색, 화면 id·해시, 자료(`data.js`) 좌표·등급 숫자 모두 그대로. 바뀐 것은 인용 부호, 운영시간의 ~시 세 곳, 달 라벨·시각 두 자리, 카드 제목 줄 나눔, 안내 한 줄.

### ⑦ 🔍 전수 점검
- 수정 전 v3.195 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3196.py` **43검사** — 판·소스 계약 17 · 390 실측 16 · 폭별 10 — **로컬 43/43 · Vercel 43/43 · GitHub Pages 43/43**.
- 회귀(로컬): `test_v3195` 38/38 · `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 73/74 · `test_v3113` 19/21.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 예보를 주지 않아(시간당 한도·429, v3.195 회차와 같은 사유) 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패. `test_v3191` **E1** 은 한밤 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **D1** 은 「밤 전체로」 카드가 그 밤 지수로 돌아오지 않는 검사 — **수정 전 v3.195 실서버에서도 같은 값(hero 36 vs night 34)으로 같은 실패**를 확인(외부 예보·시각에 따른 기존 변동). `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(35.6°)여서 「지평선 아래」 기대와 다름(시각 의존).
- 기대값을 옮긴 곳: `test_v3195` A1·A2·A10·A11·A12 · `test_v3194` A1·A2·A12·A13·A14 · `test_v3193` A1·A2·A10·A11 · `test_v3192` A1·A2·A18·A19 · `test_v3191` A1·A2·A12·A13 + B5·D2(4:50 → 04:50) · `test_v3190` A1·A2·A10·A11 · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A12·A14·A15·A16·A17(공지 168개 이상)·B10(월출 / 월몰) · `test_v3186`·`test_v3185`·`test_v3184` 공지 생성 날짜 정규식.
- `sw.js` **`2026-12-19.1`** · 앱 **`v3.196`** · 공지 **168개** · 코드 커밋 **`cb6fd37`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.196` + `2026-12-19.1`** · 핵심 열네 파일 해시 세 곳 동일(`06e5a61e61`·`0caa12c637`·`cb9037405c`·`2f56b45ad4`·`1e4b034388`·`42ef608c51`·`9bb33be8e8`·`9b9a3c3589`·`86c1d42916`·`e38552e3cd`·`039e0a0a74`·`f7717683cd`·`ae87f91975`·`2ead8f7b00`) · 실서버 `test_v3196` **43/43** · `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소 모두).
- 스크린샷 `/workspace/screenshots/v3196/` — before(v3.195 실서버) ↔ after(v3.196): `before_today_moonrow_390` ↔ `after_today_moonrow_390`(달 출/몰 → 월출 / 월몰) · `before_today_dday_390` ↔ `after_today_dday_390`(「…가장 긴 / 날」 → 「…— / 밤이 가장 긴 날」) · `before_today_bestnote_390` ↔ `after_today_bestnote_390`(30일 안내) · `before_today_sirius_390` ↔ `after_today_sirius_390`("반짝이는 다이아몬드" → 「반짝이는 다이아몬드」) · `before_sites_hours_390` ↔ `after_sites_hours_390`(19~21시 · 20~21시 · 18:30~21시 → 19:00–21:00 · 20:00–21:00 · 18:30–21:00) · `before_calendar_eclipse_390` ↔ `after_calendar_eclipse_390`(제목 외톨이 「기회」 · 「한국에서 볼 만한 월식」) · `before_calendar_uranus_390` ↔ `after_calendar_uranus_390`(「반짝이지 않는 청록색 점」) · `before_calendar_quadrantid_390` ↔ `after_calendar_quadrantid_390` · `before_guide_step3_390` ↔ `after_guide_step3_390`(「반짝이지 않는 점」을 찾으세요) · `before_science_syzygy_390` ↔ `after_science_syzygy_390`(「시상 좋은 밤」) · `before_records_phoenix_doubt_390` ↔ `after_records_phoenix_doubt_390`(「가장 무겁다」) · `before_records_doubt_390` ↔ `after_records_doubt_390`, 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 104장. `/workspace/screenshots/v3196_remote/` — `vercel_*` 13장(today · moonrow · dday · bestnote · sirius · sites_hours · calendar_eclipse · calendar_uranus · guide_step3 · science_syzygy 390 + dday · calendar_eclipse · sites_hours 1280) · `pages_*` 10장(today + moonrow · dday · bestnote · sirius · sites_hours · calendar_eclipse · calendar_uranus · guide_step3 · science_syzygy 390) — 합 23장.

### 남긴 판단
- **자료·값은 그대로, 보이는 글자만** — 문장 속 뜻·숫자·좌표는 손대지 않고 인용 부호·시각 꼴·라벨만 바꿉니다(v3.188·v3.192·v3.195 와 같은 방식).
- **인용 부호는 「」 한 꼴** — 앱이 이미 229곳에서 쓰던 꼴. 공지사항의 지난 기록(역사)과 NASA 자료관·뉴스의 외국어 원문은 바꾸지 않았습니다.
- **제목 줄 고르기(balance)는 카드 제목에만** — 긴 본문 문단은 건드리지 않았습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기) · 달력 설명문의 「2~6시」 같은 어림 시각 범위.

## 2026-12-18 22시 대규모 업데이트 (44.47) — 음수 부호는 한 꼴로, 시각별 관측 지수 13칸은 손끝 크기로 — 화면 글자의 하이픈 음수 **18 → 0**(한 꼴 U+2212 −) · 시각별 관측 지수 13칸 높이 **18 → 28px** · 스카이맵 방향 칩 **23 → 27px** · 설명서 금빛 리드 줄 「→」 대비 **4.35 → 6.33** · 우주 기록관 안내의 같은 말 두 번 → 한 번 — 「v3.195」

22시 대규모 회차(실행 22:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.194 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 카드/버튼 마감**과 **② 안내·문구·정보 위계**를 **같은 화면에서 음수 부호가 두 꼴로 섞여 있던 것**, 그리고 **작은 눈금과 안내 한 줄**에서 찾았습니다.

### ① ➖ 화면에 적는 음수 부호가 두 꼴 — 하이픈 18 → 0, 한 꼴 U+2212(−)
- 실측(수정 전 v3.194, 390 · 20화면): 같은 「오늘 밤」 화면에서 일정 문장 「목성 충 (−2.6등)」은 U+2212(진짜 마이너스)인데, 태양 고도 「-57°」·태양 적위 「-23.4°」·행성 표 등급 「-0.8 / -4.6 / -2.3」·시간대별 「-2.2등 · -2.3등」은 ASCII 하이픈(-)이었습니다. 도감 카드 「등급 -26.7 … -0.8」 6장, 초보자 가이드 「보이지 않는 한계 적위 -52.4°」, 실험실 예시 「오리온 성운 -5°」, 보름달 원리 문장 「-12.7등급 … 시리우스(-1.5)」·수식 까지 화면 글자에서 하이픈 음수 **18곳**.
- → 자료·계산값은 그대로 두고 **화면에 그릴 때만** 한 꼴로. `app.js` 에 `minus()` 헬퍼를 두고 소수 표기 `nf()` 가 음수면 U+2212 로 돌려주며, 직접 이어 붙이던 태양 고도·라이브 하늘 고도 칩·격자 고리(−30°·천저 −90°)·적위·자북 편각·좌표 안내도 같은 헬퍼를 씁니다. `data.js`·`data-extra.js`·`data-catalog.js`·`learn-qna.js`·`space-data.js`·`index.html` 의 문장 속 음수 12곳도 U+2212 로.
- 실측(수정 뒤, 390 · 20화면 + 보름달 원리 펼침): 화면 글자의 하이픈 음수 **18 → 0**, U+2212 음수 **19 → 34** · 일정 문장의 기존 − 는 그대로 · 지난 공지 문장(역사 기록)은 그대로.

### ② 👆 시각별 관측 지수 13칸 — 높이 18 → 28px
- 실측(수정 전 v3.194, 360·390): 「오늘 밤」 시간별 차트의 눌러야 하는 관측 지수 눈금(`button.cc-sc`)이 360에서 **21×18px**, 390에서 **23×18px** — 손끝 최소선(24px)보다 낮았습니다. 글자 .66rem.
- → 높이 **28px** (360·390·768·1280 공통), 글자 .66rem 그대로. 13칸 격자가 폭을 나누므로 **칸 잘림 0 · 넘침 0**. 스카이맵 방향 칩(`.tm-chip.tm-dir`)은 아이콘만 남는 폰에서 폭 **23 → 27px**.
- 실측(수정 뒤, 390 · 20화면): 시각별 관측 지수 눈금 **23×28px**(360: 21×28) · 방향 칩 **27×44px** · 넘침 0.

### ③ 🎯 손끝·눈이 닿는 곳 — 설명서 리드 줄 「→」 대비 · 같은 말 두 번
- 실측(수정 전, 390): 사용 설명서 금빛 리드 줄(`.mn-row-lead`)의 「→」가 `--faint`(#7c88a3) 로 금빛 바탕 위 **4.35:1**(AA 4.5 미만) → 한 단 밝은 `--muted` 로 **6.33:1** (레드라이트 5.47:1).
- 실측(수정 전, 390 · 우주 기록관): 소개 문장 「카드를 누르면 펼쳐지고, …」 바로 아래 안내 줄이 「카드를 누르면 펼쳐져요. 🎯 라이브뷰에서 찾기를 누르면 …」 — 같은 말을 두 번. 안내 줄은 버튼 이름과 동작만: **「🎯 라이브뷰에서 찾기」를 누르면 라이브 하늘 화면이 그 방향으로 돌아가요.** 「카드를 누르면 펼쳐지…」 **2 → 1**.

### ④ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸·일정 32줄·명소 34곳 값, 20화면 배치·색, 화면 id·해시, 자료(`data.js`·`data-catalog.js`) 좌표·등급 숫자 모두 그대로. 바뀐 것은 음수 부호의 꼴, 관측 지수 눈금 높이, 방향 칩 폭, 안내 한 줄과 화살표 색.

### ⑥ 🔍 전수 점검
- 수정 전 v3.194 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3195.py` 38검사 — 판·소스 계약 12 · 390 실측 14 · 폭별 10 — **로컬 38/38 · Vercel 38/38 · GitHub Pages 38/38**.
- 회귀(로컬): `test_v3194` 38/38 · `test_v3193` 30/30 · `test_v3192` 49/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3139` 73/74 · `test_v3113` 19/21
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3194` A1·A2·A11·A12·A13·A14 · `test_v3193` A1·A2·A10·A11 · `test_v3192` A1·A2·A18·A19 · `test_v3191` A1·A2·A12·A13 · `test_v3190` A1·A2·A10·A11 · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A15·A16·A17(공지 167개 이상) · `test_v3180`~`test_v3183` A2 캐시 정규식이 두 자리 수를 받게 · `test_v3113` C1 `num()` 이 U+2212(−)를 읽게 한 곳.
- `sw.js` **`2026-12-18.12`** · 앱 **`v3.195`** · 공지 **167개** · 코드 커밋 **`4672b0b`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.195` + `2026-12-18.12`** · 핵심 파일 해시 세 곳 동일(`d773f16de6`·`53addffa57`·`114bf7e51e`·`0e2c79b770`·`327182f533`·`22a6e47ef6`·`e4a8d7339b`·`3d9a7c55ac`·`459809ee39`·`9857504ebe`·`04c16fb282`·`90a626b359`·`fa627a66b3`·`779b2fb2de`) · 실서버 `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소 모두).
- 스크린샷 `/workspace/screenshots/v3195/` — before(v3.194 실서버) ↔ after(v3.195): `before_sunfacts_390` ↔ `after_sunfacts_390`(태양 고도 -57° → −72° · 태양 적위 -23.4° → −23.4°) · `before_planets_390` ↔ `after_planets_390`(행성 등급 -0.8 → −0.8) · `before_scores_390` ↔ `after_scores_390`(시각별 관측 지수 13칸 18px → 28px) · `before_dock_390` ↔ `after_dock_390`(방향 칩 23 → 27px) · `before_manual_lead_390` ↔ `after_manual_lead_390`(「→」 대비) · `before_records_guide_390` ↔ `after_records_guide_390`(같은 말 두 번 → 한 번) · `before_records_head_390` ↔ `after_records_head_390` · `before_science_moon_390` ↔ `after_science_moon_390`(−12.7등급) · `before_guide_decl_390` ↔ `after_guide_decl_390`(−52.4°), 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 98장. `/workspace/screenshots/v3195_remote/` — `vercel_*` 9장(today·sunfacts·planets·scores·dock·manual_lead·records_guide 390 + scores·sunfacts 1280) · `pages_*` 7장(today·sunfacts·planets·scores·dock·manual_lead·records_guide 390) — 합 16장.

### 남긴 판단
- **자료는 그대로, 보이는 글자만** — 좌표·등급 숫자와 JSON 청크는 손대지 않고 그릴 때 부호만 바꿉니다(v3.188·v3.192 와 같은 방식).
- **13칸 눈금은 높이만** — 360px 에서 13칸이 폭 21px 보다 넓어질 수 없어(13×24 > 304px) 폭은 21~23px 그대로 두고 높이를 18 → 28px 로. 칸 자체는 v3.139 처럼 누르면 그 시각으로 바뀝니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 20시 대규모 업데이트 (44.46) — 설명서 「더보기 주요 기능」이 ☰ 더보기 메뉴와 한 줄씩 같게 · 손끝에 남은 세 곳도 답하게 — 설정 · 실행에 메뉴에 없는 「우주 쿠키」 줄 · 뭉쳐 있던 스위치 셋 → **실제 ☰ 더보기 4줄**(딥스카이 확장 · 별자리 문화 · 떠다니는 우주 쿠키 · AI 천문 도우미) · 빠졌던 「사용자 피드백」 줄 → **넣고 누르면 의견함이 열림** · 맨 위 **「📘 패럴랙스 사용 설명서」 리드 줄** → 네 묶음 13줄 + 리드 1줄 = **14줄 그대로** · 폰에서 눌러도 반응이 없던 조작 **32개**(지도 SVG 마커 17 · 관측 로그 1~5 눈금 10 · 설명서 「열기」 버튼 줄 5) → **이미 쓰던 세 눈금으로 답하게** — 「v3.194」

20시 대규모 회차(실행 20:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.193 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 카드/버튼 마감**과 **② 안내·정보 위계**를 실측에서 찾았습니다 — 설명서의 더보기 목록이 실제 메뉴와 어긋나 있던 것, 그리고 폰에서 눌러도 아무 반응이 없던 남은 조작 32개.

### ① 📘 사용 설명서 「더보기 주요 기능」 — 실제 ☰ 더보기 메뉴와 한 줄씩 같게
- 실측(수정 전 v3.193 실서버, 390): ☰ 더보기 메뉴는 네 묶음 **13줄**(관측 · 커뮤니티 3 · 배움 · 소식 2 · 설정 · 실행 4 · 도움 · 내 계정 4) + 맨 위 「📘 패럴랙스 사용 설명서」 리드 줄 = **보이는 14줄**. 그런데 설명서 「3 더보기 주요 기능 4묶음 · 14줄」의 목록은 **12줄**이었고 내용도 어긋났습니다 — **설정 · 실행**에 메뉴에 없는 **「🍪 우주 쿠키」 줄**이 있고, 실제 스위치 셋(딥스카이 확장 · 별자리 문화 · 떠다니는 우주 쿠키)은 **「딥스카이 · 별자리 문화 · 떠다니는 쿠키」 한 줄**로 뭉쳐 있었으며, **도움 · 내 계정**에는 메뉴에 있는 **「💬 사용자 피드백」이 빠져** 있었습니다. 이름도 메뉴는 「AI 천문 도우미」·「마이페이지」인데 설명서는 「AI 도우미」·「로그인 · 마이페이지」였습니다.
- → 설명서 목록을 실제 메뉴 그대로 — **설정 · 실행 4줄**(딥스카이 확장 · 별자리 문화 · 떠다니는 우주 쿠키 · AI 천문 도우미) · **도움 · 내 계정 4줄**(패럴랙스 공유하기 · 자료 출처 및 라이선스 · **사용자 피드백** · 마이페이지), 맨 위에 메뉴의 리드 줄과 같은 금빛 **「📘 패럴랙스 사용 설명서」 리드 줄**. 앞 안내에 「맨 위 「📘 패럴랙스 사용 설명서」와 맨 아래 「📲 앱으로 설치」(설치할 수 있을 때만)를 빼면 아래 네 묶음이 ☰ 더보기와 한 줄씩 같습니다」.
- → 「사용자 피드백」 줄을 누르면 그 자리에서 의견함이 열립니다(`views.js` 의 설명서 `[data-open]` 처리에 `feedback` 추가 · 「참고할 상황」 = 「사용 설명서 화면」). 딥스카이 확장 · 별자리 문화 · 떠다니는 우주 쿠키 줄은 누르면 ☰ 더보기 메뉴가 열려 그 스위치를 켜고 끕니다.
- 실측(수정 뒤, 390): 묶음 머리글 4개 · 줄 이름 13개가 ☰ 더보기와 **순서까지 같음**(3 · 2 · 4 · 4) · 리드 줄 포함 **14줄 = 메뉴 보이는 14줄** · 메뉴에 없는 「우주 쿠키」 줄 **1 → 0** · 빠져 있던 「사용자 피드백」 **0 → 1** · 넘침 0 · 잘림 0 (360 · 390 · 1280).

### ② 👆 폰에서 눌러도 반응이 없던 남은 조작 — 32 → 0 (20화면 1,204개)
- 실측(수정 전 v3.193 실서버, 390 · CDP `:active` 강제 · 20화면 버튼·링크·역할 요소 **1,204개**): v3.184 뒤에도 누르는 동안 색·투명도·크기 어느 것도 바뀌지 않는 조작이 **32개** 남아 있었습니다 — **지도 SVG 지역 마커 17**(`g.kr-reg`) · **관측 로그 1~5 눈금 10**(`button.lf-tick` — 시상·투명도) · **설명서 「열기」 버튼 줄 5**(`button.mn-row` — 우주 쿠키 · AI 도우미 · 딥스카이… · 공유하기 · 자료 출처). 같은 줄의 앵커(`a.mn-row`)는 `a:active` 로 .955/.78 로 답했지만 버튼 줄만 빠져 있었습니다.
- → v3.184 가 쓴 **세 눈금 그대로** — 행·버튼 줄 `.mn-row` 는 앵커와 같은 **.955 · .78**, 관측 로그 눈금 `.lf-tick` 은 **translateX(-50%) 를 지킨 채 .88 · .8**, 지도 마커 `.kr-pt` 는 **opacity .72**(`g` 라 transform 대신 투명도). 데스크톱에서는 지도 마커에 가리키면 둘레(`.kr-halo`)가 흰색 10% / 붉은 톤으로 밝아집니다(51개 마커).
- 실측(수정 뒤, 390 · 20화면): 눌러도 반응이 없는 조작 **32 → 0 / 1,204** · 설명서 「열기」 버튼 줄 `.955 · .78` · 관측 로그 눈금 `.88 · .8` · 지도 지역·명소 마커 `.72` · 데스크톱 마커 hover halo 바뀜.

### ③ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸 점수·일정 32줄·명소 34곳 값, 20화면 배치·색, 화면 id·해시(`#today` 등), 자료(`data.js`) 모두 그대로. 바뀐 것은 설명서 목록의 줄과 세 곳의 눌림·hover뿐.

### ④ 🔍 전수 점검
- 수정 전 v3.193 실서버 20화면 × 5기기 **문제 묶음 0**(가로 넘침·콘솔 오류·깨진 그림·잘린 글자) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **28** · 방화벽 차단 **2**(강화 마니산 · 제주별빛누리공원) · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3194.py` **38검사** — 판·소스 계약 16 · 390 실측 14 · 폰 누름 전수 1 · 데스크톱 hover 2 · 폭별 5 — **로컬 38/38 · Vercel 38/38 · GitHub Pages 38/38**.
- 회귀(로컬): `test_v3193` 30/30 · `test_v3192` 50/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30.
- ⚠️ `test_v3191` **E1** 은 이 시각(해 진 뒤 저녁) 「낮」 깃발(`.flag`)이 없어 낙제 — **이번 판과 무관한 시각 의존 검사**(v3.193 회차와 같은 사유 · 낮에 돌면 통과). `test_v3192` **B5** 는 한 번 실패(그 순간 Open-Meteo 예보를 못 받아 요약이 「예보 없음 — 맑은 하늘 가정」)했고, 예보가 돌아온 뒤 다시 돌려 50/50 통과 — 이번 판과 무관.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3193` A1·A2·A9·A10·A11(판 v3.194·캐시 2026-12-18.11·README 첫 절·표기) · `test_v3192` A1·A2·A18·A19 · `test_v3191` A1·A2·A12·A13 · `test_v3190` A1·A2·A10·A11 · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A15·A16·A17(공지 166개 이상).
- `sw.js` **`2026-12-18.11`** · 앱 **`v3.194`** · 공지 **166개** · 코드 커밋 **`d0f2348`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.194` + `2026-12-18.11`** · 열세 파일 해시 세 곳 동일(`60d223cc61`·`2023c11ba9`·`190e717090`·`4a1e148521`·`ae1ad16572`·`2e8b0bf911`·`bf9dd530e1`·`0471a53a13`·`1cff2bf38f`·`349b4c2b98`·`0c63bcc51b`·`999b5a4f3f`·`89ec3c7e09`) · 실서버 `audit_v3152` **0** · `audit_flows_1213` **30/30**(두 주소 모두).
- 스크린샷 `/workspace/screenshots/v3194/` — before(v3.193 실서버) ↔ after(v3.194): `before_manual_more_top_390` ↔ `after_manual_more_top_390` · `before_manual_more_setting_390` ↔ `after_manual_more_setting_390`(「우주 쿠키」·뭉친 스위치 줄 → 딥스카이 확장 · 별자리 문화 · 떠다니는 우주 쿠키 · AI 천문 도우미) · `before_manual_more_help_390` ↔ `after_manual_more_help_390`(+사용자 피드백 · 마이페이지) · `before_manual_more_setting_360`·`_1280` ↔ `after_...` · `before_manual_feedback_open_390` ↔ `after_manual_feedback_open_390` · `before_manual_more_open_390` ↔ `after_manual_more_open_390` · `before_plan_lf_active_390` ↔ `after_plan_lf_active_390` · `before_sites_map_active_390` ↔ `after_sites_map_active_390`, 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 110장. `/workspace/screenshots/v3194_remote/` — `vercel_*` 12장(today·calendar·sites·plan·manual·mypage 390 + manual_more_top·setting·help·feedback·more_open 390 + manual_more_1280) · `pages_*` 4장(today·sites·manual·manual_more_setting 390) — 합 16장.

### 남긴 판단
- **설명서의 더보기 목록은 메뉴 그대로** — 묶음 머리글 · 줄 이름 · 순서를 ☰ 더보기와 같게. 「우주 쿠키」(떠다니는 쿠키를 눌러 여는 상식)는 더보기 메뉴에 없어 이 목록에서 빼고, 조작 사전에 그대로 둡니다.
- **새 눈금·새 색은 만들지 않음** — v3.184 의 .955/.78 · .88 · .8 과 흰색·붉은 반투명만 그대로 씁니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 18시 대규모 업데이트 (44.45) — 화면 이름은 끝까지 한 꼴로 — 피드백 창 「참고할 상황」이 「첫 화면 화면」으로 채워지던 4화면(커뮤니티 · 내 사진첩 · 사용 설명서 · 마이페이지) · 옛 이름 7화면(체크리스트 · 계산기 · 우주·천문 뉴스) → **화면 이름 11가지 그대로** · 초보자 가이드 · 관측 체크리스트에 남은 「대시보드」 → **「오늘 밤」** · 마이페이지 관측지 「☰ 더보기 · 오늘 밤에서」 → **「「오늘 밤」에서」** · 사용 설명서 조작 사전 머리글 「라이브 뷰」·「천문 캘린더」 → **「라이브 하늘」·「관측 일정」** — 「v3.193」

18시 대규모 회차(실행 18:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.192 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **② 안내·문구·정보 위계**를 **화면 이름이 아직 옛 이름·「첫 화면」으로 남은 자리**에서 찾았습니다.

### ① 💬 피드백 창 「참고할 상황」 — 「첫 화면 화면」으로 채워지던 네 화면
- 실측(수정 전 v3.192 실서버, 390 · 20화면): ☰ 더보기 → 💬 사용자 피드백 창을 열면 「참고할 상황」 칸이 `화면 이름 + ' 화면'` 으로 채워집니다. 그런데 `feedback.js` 의 `SCREEN_KO` 표가 허브 안 서브탭 이름(spacearchive·calendar·sites·guide·science)을 적어 두고, 정작 화면(view) 이름인 board·manual·mypage 가 빠져 있었습니다 — **커뮤니티 · 내 사진첩 · 사용 설명서 · 마이페이지 4화면이 「첫 화면 화면」**, 관측 계획 3탭(관측 일정 · 관측 명소 · 준비 · 기록)이 옛 이름 **「체크리스트 화면」**, 계산기가 **「계산기 화면」**, 소식 3탭(천문 뉴스 · 우주 자료관 · 공지사항)이 **「우주·천문 뉴스 화면」**. 20화면 중 맞는 이름은 **9곳**뿐이었습니다.
- → `data-screen` 이 가리키는 화면(view) 11가지 이름 그대로 — 오늘 밤 · 라이브 하늘 · 전천 지도 · 도감 · 관측 계획 · 커뮤니티 · 천문 학습관 · 우주 소식 · 자료 · 촬영 · 광학 계산기 · 사용 설명서 · 마이페이지.
- 실측(수정 뒤): 20화면 모두 제 이름 — 「첫 화면 화면」 **4 → 0** · 옛 이름 **7 → 0** · 보낸 의견의 「화면: …」 줄도 같은 이름.

### ② 🧭 초보자 가이드·관측 체크리스트에 남은 「대시보드」
- 실측(수정 전): 초보자 가이드 1단계 「… 시각을 **대시보드**에서 확인하세요」 — 링크(`#today`)는 「오늘 밤」으로 가는데 이름은 옛 이름 「대시보드」, 3단계 「**대시보드**의 행성 표에서 방위와 고도를 확인하세요」. 관측 체크리스트 「일몰·천문박명 시각 확인 (이 사이트 **대시보드**)」까지 **3곳**. 화면 이름이 「오늘 밤」으로 바뀐 뒤 남았습니다.
- → **「오늘 밤」**. 가이드 3단계도 1단계처럼 「오늘 밤」 링크(`#today`)로 — 「「오늘 밤」의 행성 표에서 방위와 고도를 확인하세요」.
- 실측(수정 뒤): 가이드 「대시보드」 **2 → 0** · 체크리스트 **1 → 0** · 「오늘 밤」 링크 **2**(누르면 「오늘 밤」 화면 열림) · 넘침 0.

### ③ 📍 마이페이지 관측지 — 「☰ 더보기 · 오늘 밤에서 바꿀 수 있습니다」
- 실측(수정 전, 390): 활동 요약 「📍 관측지 서울(기본)」 아래 「**☰ 더보기 ·** 오늘 밤에서 바꿀 수 있습니다」. 그런데 ☰ 더보기 15줄에는 관측지 항목이 없고, 관측지는 「오늘 밤」 화면의 시·도·시·군·구에서 바꿉니다.
- → **「「오늘 밤」에서 바꿀 수 있습니다」**. 글자 폭 163px 그대로 · 잘림 0 · 넘침 0.

### ④ 📘 사용 설명서 조작 사전 — 머리글 두 곳이 옛 이름
- 실측(수정 전, 390): 조작 사전 네 머리글이 **「🔭 라이브 뷰 19」** · 「🗺️ 전천 지도 7」 · **「📅 천문 캘린더 2」** · 「✨ 공통 · 편의 9」, 부제 「**라이브 19 · 지도 7 · 달력 2** · 공통 9」 — 화면·탭 이름은 「라이브 하늘」·「관측 일정」입니다(v3.192 에서 다섯 이름을 여섯 자리에 맞췄지만 조작 사전 머리글은 남았습니다).
- → **「🔭 라이브 하늘 19」** · **「📅 관측 일정 2」**, 부제 **「라이브 하늘 19 · 전천 지도 7 · 관측 일정 2 · 공통 9」**.
- 실측(수정 뒤): 머리글 네 곳 모두 화면 이름 · 부제 한 줄 높이 15px 그대로 · 넘침 0 (360 · 390 · 1280).

### ⑤ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸 점수·일정 32줄·명소 34곳 값, 20화면 배치·색, 화면 id·해시(`#today` 등) 모두 그대로. 바뀐 것은 화면에 그리는 이름글자뿐.

### ⑥ 🔍 전수 점검
- 수정 전 v3.192 실서버 20화면 × 5기기 **문제 묶음 0**(가로 넘침·콘솔 오류·깨진 그림·잘린 글자) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3193.py` **30검사** — 판·소스 계약 14 · 390 실측 11 · 폭별 5 — **로컬 30/30 · Vercel 30/30 · GitHub Pages 30/30**.
- 회귀(로컬): `test_v3192` 50/50 · `test_v3191` 43/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30.
- ⚠️ `test_v3191` **E1** 은 이 시각(해 진 뒤 18:30 이후) 「낮」 깃발(`.flag`)이 「오늘 밤」 화면에 없어 낙제했습니다 — **이번 판과 무관한 시각 의존 검사**(변경 전 v3.192 실서버에서도 `.flag` 는 「달빛 주의」 셋뿐임을 확인 · 낮에 돌면 통과 · 이번 변경 전후로 관련 코드 손대지 않음).
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3192` A1·A2·A16·A18·A19(판 v3.193·캐시 2026-12-18.10·README 첫 절·표기) · `test_v3191` A1·A2·A10·A12·A13 · `test_v3190` A1·A2·A9·A10·A11 · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A2(캐시 정규식이 두 자리 수를 받게)·A15·A16·A17(공지 165개 이상) · `test_v3186` A2 · `test_v3185` A2 · `test_v3184` A2.
- `sw.js` **`2026-12-18.10`** · 앱 **`v3.193`** · 공지 **165개** · 코드 커밋 **`353b4e2`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.193` + `2026-12-18.10`** · 열세 파일 해시 세 곳 동일(`18f9dc2986`·`1530760062`·`3c94da577d`·`3343f6e4d8`·`0c63bcc51b`·`999b5a4f3f`·`d335e90b45`·`48c8cc9426`·`349b4c2b98`·`abe241662f`·`e8e292d329`·`5bc4c5d2d7`·`a9aa2e0da5`).
- 스크린샷 `/workspace/screenshots/v3193/` — before(v3.192) ↔ after(v3.193): `before_feedback_mypage_390` ↔ `after_feedback_mypage_390`(「첫 화면 화면」 → 「마이페이지 화면」) · `before_feedback_lab_390` ↔ `after_feedback_lab_390`(「계산기 화면」 → 「촬영 · 광학 계산기 화면」) · `before_guide_step1_390` ↔ `after_guide_step1_390` · `before_guide_step3_390` ↔ `after_guide_step3_390` · `before_plan_check_390` ↔ `after_plan_check_390` · `before_mypage_obs_390` ↔ `after_mypage_obs_390` · `before_manual_op_head_390` ↔ `after_manual_op_head_390` · `before_manual_op_cal_390` ↔ `after_manual_op_cal_390`, 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 96장. `/workspace/screenshots/v3193_remote/` — `vercel_*` 19장(390: today·calendar·sites·plan·guide·mypage·manual + guide_step1·plan_check·mypage_obs·feedback_mypage·feedback_lab·manual_op_head·manual_op_cal, 1280: today·calendar·guide·manual·mypage) · `pages_*` 4장(today·guide·mypage·manual 390) — 합 23장.

### 남긴 판단
- **화면 이름은 화면(view) 단위로** — `data-screen` 은 11개 화면(view) 이름만 가리키므로 피드백 라벨도 view 11가지로. 서브탭은 `data-screen` 에 없어 view 이름을 씁니다(예: 「관측 일정」 탭에서도 「관측 계획 화면」).
- **옛 이름은 화면 글자에서만** — 체크리스트 문구(`data.js`)는 화면에 그대로 나오는 글이라 값을 고쳤고, 화면 id·해시·자료 구조는 그대로.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 16시 대규모 업데이트 (44.44) — 이름은 한 꼴로, 날짜·범위는 끝까지 한 꼴로 — 한 화면에 이름이 여럿이던 것(계산기 · 촬영·광학 계산기 · 촬영 · 계산 랩 → **촬영 · 광학 계산기**, 우주 최고 기록관 · 천체 기록관 → **우주 기록관**, NASA 자료관 → **우주 자료관**, 우주 뉴스 · 우주 · 천문 뉴스 → **천문 뉴스**, 준비와 기록 → **준비 · 기록**) · 도감·라이브 사진 출처의 ISO 날짜 **「2017-12-08」 → 「2017.12.08」** · 관측 로그·기록 사진 캡션·D-Day 이동 안내·월식 안내 상자 「2/21」 → 「2027.02.21」 · 마이페이지 「위 「내 사진」」 → **아래 「📸 내 사진」** · 명소 운영시간의 시각 범위 「18:10~01:30」 → **「18:10–01:30」**(**29 → 0**) · 달력 요약 줄에서 「— 일정 예시」 뒤에 붙어 한 목록처럼 읽히던 예보 문장을 앞으로 — 「v3.192」

16시 대규모 회차(실행 16:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.191 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **① 타이포그래피·정보 위계**와 **② 안내·문구**를 **같은 화면의 여러 이름, 끝까지 가지 않은 날짜·범위 한 꼴**에서 찾았습니다.

### ① 🏷 한 화면에 이름이 여럿 — 화면·탭 이름을 한 꼴로
- 실측(수정 전 v3.191): 계산기 화면은 자리마다 이름이 달랐습니다 — 사이드 레일 「계산기」(한 줄 설명 「노출 · 배율 · 거리」) · 더보기 「촬영·광학 계산기」 · 설명서 「촬영 · 광학 계산기」(「노출 미리보기 · 화각 · 배율 · 한계등급」) · 기능 찾기 「노출 · NPF · 화각 · 배율 · 한계등급」 · 화면 머리글 「촬영 · 계산 랩」. **이름 3가지, 한 줄 설명 4가지**. 학습관 탭은 「우주 기록관」인데 머리글·학습관 카드는 「우주 최고 기록관」, 기능 찾기는 「천체 기록관」. 소식 허브 탭은 「우주 자료관」·「천문 뉴스」인데 더보기·설명서·사이드 레일·기능 찾기는 「NASA 자료관」, 기능 찾기는 「우주 뉴스」, 머리글은 「우주 · 천문 뉴스」. 관측 계획 머리글 「준비와 기록」은 탭 「준비 · 기록」과 다른 꼴.
- → 한 화면·한 탭에 한 이름으로 — **「촬영 · 광학 계산기」**(한 줄 설명 「노출 · 화각 · 배율 · 한계등급」) · **「우주 기록관」** · **「우주 자료관」** · **「천문 뉴스」** · **「준비 · 기록」**. 화면 머리글·탭·사이드 레일·더보기·사용 설명서·기능 찾기 여섯 자리가 같은 이름을 씁니다(더보기의 점 표기도 「촬영 · 광학 계산기」로 「우주 소식 · 자료」와 같게).
- 실측(수정 뒤): 계산기 머리글·사이드 레일·더보기·설명서·기능 찾기 모두 「촬영 · 광학 계산기」 · 1280 사이드 레일 이름 한 줄 21px 그대로(폭 137px) · 더보기 줄 44px 그대로 · 설명서 줄 높이 58px 그대로 · 넘침 0.

### ② 📅 날짜 한 꼴이 못 미친 곳 — 사진 출처·기록·안내
- 실측(수정 전): 도감 상세 사진 출처 「사진: NASA/GSFC (2017-12-08)」, 라이브 정보 시트 「사진: NASA/JPL-Caltech (2017-07-12)」 — v3.188 이 카드·큰 사진·뉴스·일정 문장을 2026.12.18 꼴로 맞췄는데 사진 출처 줄만 ISO 꼴로 남았습니다. 관측 로그 「2026-12-18 · 서울」·기록 사진 캡션도 ISO, D-Day 카드 이동 안내 「하늘 시각을 2026-12-22 05:50(KST)로 옮겼습니다.」도 ISO. 달력 월식 안내 상자는 「2/21 08:13 · 7/19 01:03 · 8/17 16:14」인데 바로 아래 문장은 「2028.07.06」 꼴이었습니다.
- → 화면에 그릴 때만 2026.12.18 꼴로(`pxDotted`). 자료(ISO 날짜)는 그대로.
- 실측(수정 뒤): 사진 출처 「(2017.12.08)」·「사진: NASA/JPL-Caltech · NASA/JPL (1998.12.05)」 · 로그 「2026.12.18 · 서울」 · 안내 「2026.12.22 05:50(KST)」 · 월식 상자 「2027.02.21 08:13」·「2027.07.19 01:03」·「2027.08.17 16:14」 — ISO 꼴 0 · M/D 3 → 0.

### ③ 🧭 마이페이지 — 「위 「내 사진」」의 방향이 반대
- 실측(수정 전, 390): 「📸 이 기기에 보관한 사진 3장 — 공유한 사진은 위 「내 사진」에 모입니다」. 그 「📸 내 사진」 탭은 바로 아래 「📚 내가 남긴 것」 안에 있습니다.
- → **「공유한 사진은 아래 「📸 내 사진」에 모입니다」**. 글자 폭 226px 그대로 · 가로 넘침 0.

### ④ 🕒 관측 명소 운영시간 — 시간 범위만 「~」로 남아
- 실측(수정 전, 390 · 명소 34장): 시각 범위 **29개**가 「18:10~01:30」·「14:00~22:00」·「19:30~22:00」… 인데 앱의 다른 시각 범위는 「18:50–06:08」·「17:16–22:01」처럼 줄표(–)입니다.
- → 그릴 때만 줄표로 — 「18:10–01:30」. 「화~일」·「10~3월」처럼 시각이 아닌 범위의 「~」는 그대로 둡니다.
- 실측(수정 뒤): 시각 「~」 **29 → 0** · 줄표 **29** · 「화~일」·「10~3월」 그대로.

### ⑤ 🗓 달력 요약 — 「— 일정 예시」 뒤의 「· 구름·강수 예보 반영 14일」
- 실측(수정 전, 390): 「관측 좋은 날(60점 이상) 18일 · 최고 지수 12/5 75점 · 천문 일정 7개 — 쌍둥이자리 유성우 극대 · 구름·강수 예보 반영 14일」 — 「—」 뒤 일정 예시 다음에 「·」로 예보 문장이 붙어, 예보 반영 일수까지 일정 목록처럼 읽혔습니다.
- → 예보 문장을 앞으로 — **「관측 좋은 날(60점 이상) 18일 · 최고 지수 12/5 75점 · 구름·강수 예보 반영 14일 · 천문 일정 7개 — 쌍둥이자리 유성우 극대」**. 값·계산 그대로.

### ⑥ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸 점수·일정 32줄·명소 34곳 값, 20화면 배치·색, 자료(`data.js`·ISO 날짜) 모두 그대로.

### ⑦ 🔍 전수 점검
- 수정 전 v3.191 실서버 20화면 × 5기기 **문제 묶음 0**(가로 넘침·콘솔 오류·깨진 그림·잘린 글자) → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버(Vercel·GitHub Pages) `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이 · 영천 보현산) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3192.py` **50검사** — 판·소스 계약 21 · 390 실측 10 · 화면 이름·더보기·기능 찾기 13 · 라이브 정보 시트 사진 출처 1 · 폭별 5 — **로컬 50/50 · Vercel 50/50 · GitHub Pages 50/50**.
- 회귀(로컬): `test_v3191` 44/44 · `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3191` A1·A2·A10·A12·A13(판 v3.192·캐시 2026-12-18.9·README 첫 절·표기) · `test_v3190` A1·A2·A9·A10·A11 · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A15·A16·A17(README 첫 절·공지 1번·공지 164개 이상) · `test_v3150` D6(더보기 라벨 「촬영 · 광학 계산기」).
- `sw.js` **`2026-12-18.9`** · 앱 **`v3.192`** · 공지 **164개** · 코드 커밋 **`31c322c`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.192` + `2026-12-18.9`** · 열세 파일 해시 세 곳 동일(`dd72188a53`·`bcb6968319`·`89d1c1870c`·`109ddf3c17`·`dd22a9eab3`·`f62d2e5fa8`·`f511484f47`·`c69eb07fba`·`3b615e9364`·`eb01fe0807`·`a7f8281f1d`·`dcd09b233d`·`f5b305df9e`).
- 스크린샷 `/workspace/screenshots/v3192/` — before(v3.191 실서버) ↔ after(v3.192): `before_lunar_390` ↔ `after_lunar_390` · `before_skcnote_390` ↔ `after_skcnote_390` · `before_sitecard_390` ↔ `after_sitecard_390` · `before_mpactivity_390` ↔ `after_mpactivity_390` · `before_modal_credit_390` ↔ `after_modal_credit_390` · `before_liveinfo_credit_390` ↔ `after_liveinfo_credit_390` · `before_toast_390` ↔ `after_toast_390` · `before_more_390` ↔ `after_more_390` · `before_manual_rows_390` ↔ `after_manual_rows_390` · `before_lab_head_390` ↔ `after_lab_head_390` · `before_records_head_390` ↔ `after_records_head_390` · `before_news_head_390` ↔ `after_news_head_390` · `before_sidebar_1280` ↔ `after_sidebar_1280`, 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 106장. `/workspace/screenshots/v3192_remote/` `r_*` 22장.

### 남긴 판단
- **자료는 그대로, 보이는 글자만** — 「18:10~01:30」·「2017-12-08」·「2/21」은 `data.js`·`catalog-photos.js`·ISO 그대로 두고 화면에서 그릴 때만 정리했습니다(v3.186·v3.188·v3.191과 같은 방식).
- **시각 범위만 줄표, 날짜 범위는 「~」** — 「화~일」·「10~3월」·「3~6 학년」처럼 날짜·등급 범위는 앱의 문장 쓰임새대로 「~」를 두고, 「HH:MM–HH:MM」 시각만 「18:50–06:08」과 한 꼴로 맞췄습니다.
- **한 화면에 한 이름** — 「촬영 · 광학 계산기」·「우주 기록관」·「우주 자료관」·「천문 뉴스」·「준비 · 기록」을 화면 머리글·탭·사이드 레일·더보기·설명서·기능 찾기가 함께 씁니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 14시 대규모 업데이트 (44.43) — 같은 말은 한 번만, 한 밤은 한 꼴로 — 달력 일정 목록 제목+배지 「한국에서 안 보임」 중복 **4줄 → 0** · 설명형 달 위상 앞에 「달」이 두 번 **7곳 → 0**(「달 밝은 달」·「달 보름달」·「달 가는 새벽달」·「달 하현 무렵」) · 같은 밤 12/22 두 카드의 「달 약 95%」·「달 95%」 → **「달 95%」 한 꼴**(약 붙은 달 밝기 **7곳 → 0**) · D-Day 카드도 같은 달 표기 · 지도 발치에 「60점 이상 관측 좋음」 기준 · 레드라이트 작은 글자 두 곳 AA 이상 — 「v3.191」

14시 대규모 회차(실행 14:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.190 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **달력에 남아 있던 두 번 말한 같은 말과 한 밤의 두 꼴**에서 찾았습니다.

### ① 🚫 「한국에서 안 보임」이 제목과 배지에 두 번
- 실측(수정 전 v3.190 실서버, 390): 달력 일정 목록 **32줄** 가운데 **4줄**이 제목에 「(한국에서 안 보임)」을 단 꼴 — 「금환일식 (한국에서 안 보임)」·「반영월식 (한국에서 안 보임)」(2줄)·「개기일식 (스페인·이집트, 한국에서 안 보임)」 — 바로 아래 배지가 **「한국에서 안 보임」** 이라 같은 말이 두 번이었습니다. D-Day 카드는 v3.156에서 이미 정리돼 있었는데 목록에만 남았습니다.
- → 일정 목록 제목도 D-Day 카드와 같은 규칙(`events.js` 의 `titleText` 를 `app.js` 가 함께 씀)으로 — 「금환일식」·「반영월식」·「개기일식 (스페인·이집트)」. 지역이 적힌 괄호는 남기고 자료(`data.js`)는 그대로.
- 실측(수정 뒤): 제목+배지 중복 **4 → 0** · 목록 32줄 그대로 · D-Day 카드 제목 그대로.

### ② 🌙 「달 밝은 달」 — 설명형 달 위상에 「달」 두 번
- 실측(수정 전, 달력 390): v3.186의 `moonLabel` 이 숫자 밝기만이 아니라 설명형 위상에도 「달 」을 붙여 — 「달 밝은 달 (보름 3일 뒤)」·「달 보름달 (조건 최악)」·「달 가는 새벽달」·「달 하현 무렵」 — 화면 **7곳**.
- → 숫자 밝기(「달 95%」)와 「없음…」(「달 없음 · 삭」)에만 「달 」을 붙이고, 이미 달을 말하는 설명은 그대로 씁니다. D-Day 카드도 「오늘 밤」·목록과 같은 한 곳(`OneulBam.moonLabel`)에서 씁니다.
- 실측(수정 뒤): 「달」 두 번 **7 → 0** · 「가는 새벽달」·「밝은 달 (보름 3일 뒤)」·「하현 무렵」·「보름달 (조건 최악)」·「달 없음 · 삭」·「달 없음(삭 직후)」 그대로.

### ③ 📅 「달 약 95%」와 「달 95%」 — 같은 밤에 두 꼴
- 실측(수정 전): 같은 **2026.12.22** 두 카드(동지·우르시드)가 「달 약 95%」·「달 95%」로 갈라 적혔습니다. 자료의 「약 95%」·「약 20%」·「약 3%」가 화면에 그대로 나온 것 — 「약」이 붙은 달 밝기 **7곳**.
- → 화면에서는 「약 」을 떼고 **「달 95%」** 한 꼴로(값 그대로). D-Day 카드의 달 표기도 같은 규칙을 씁니다 — 자료에 「—」인 10개 일정이 D-Day 카드에 올라와도 「달 —」가 찍히지 않습니다(현재 화면 「달 —」 0).
- 실측(수정 뒤): 「달 약」 **7 → 0** · 같은 날 두 카드 모두 「달 95%」.

### ④ 🗺️ 지도 발치에 「관측 좋음」의 기준
- 실측(수정 전, 명소 390): 지도 머리의 「0/17곳 관측 좋음」과 목록 줄의 「관측 좋은 곳 0곳」이 무슨 점수부터인지 — v3.137부터 `title`(마우스를 올려야 보임)에만 「60점 이상」이 있었고 화면 글자에는 없었습니다(같은 앱 달력은 「관측 좋은 날(60점 이상)」).
- → 지도 발치에 한 문장 — **「60점 이상을 「관측 좋음」으로 셉니다.」**
- 실측(수정 뒤): 발치 390 **52 → 69px**(3줄) · 1280 **17 → 35px**(2줄), 가로 넘침 0.

### ⑤ 🔴 레드라이트 — 10px 작은 글자 두 곳 AA 아래
- 실측(수정 전, 레드라이트 계산된 색): `.flag` 「낮」(흰 0.07 위 `--muted #d0734c`, 10.2px) **4.39:1** · 활성 아닌 `.cat-tab-num` (10.9px) **4.04:1** — WCAG AA 작은 글자 4.5:1 아래.
- → 레드라이트에서만 두 곳을 `#e08258` 로(색 계열 그대로) — 실측 **5.28:1 · 4.85:1**. 일반 모드·다른 글자 그대로.

### ⑥ 🎛 값·계산·배치는 그대로
- 관측 지수·어두운 시간·달력 31칸 점수·일정 32줄·명소 34곳·20화면 배치, 자료(`data.js`)의 값 모두 그대로. 달 표기 규칙은 `moonLabel` 한 곳에서.

### ⑦ 🔍 전수 점검
- 수정 전 v3.190 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **28** · 이 환경 방화벽이 404/차단으로 돌려준 곳 **4**(영양 반딧불이 · 영천 보현산 · 강화 마니산 · 제주별빛누리) · 응답 없음 **2**(김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3191.py` **44검사** — 판·소스 계약 15 · 달력 실측 8 · 1280 실측 3 · 달 표기 함수 4 · 레드라이트 대비 4 · 명소 발치 5 · 폭별 5 — **로컬 44/44 · Vercel 44/44 · GitHub Pages 44/44**.
- 회귀(로컬): `test_v3190` 35/35 · `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3190` A1·A2·A9·A10·A11(판 v3.191·캐시 2026-12-18.8·README 첫 절·표기) · `test_v3189` A1·A2 · `test_v3188` A1·A2 · `test_v3187` A15·A16·A17(README 첫 절·공지 1번·공지 163개 이상) · `test_v3186` B17(설명형 달 위상은 앞에 「달」 없이) · `test_v3184` A11(공지 4,000자 창 → 문서 전체).
- `sw.js` **`2026-12-18.8`** · 앱 **`v3.191`** · 공지 **163개** · 코드 커밋 **`9c68c15`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.191` + `2026-12-18.8`** · 아홉 파일 해시 세 곳 동일(`f23d774043`·`e03eef7742`·`26cefe093a`·`946b59cd05`·`474d630eb7`·`87d4883456`·`3343f6e4d8`·`c8d515a479`·`d239f09e07`) · 새 검사 **로컬 44/44 · Vercel 44/44 · GitHub Pages 44/44** · 실서버 `audit_v3152` **0** · `audit_flows_1213` **30/30**(Vercel·GitHub Pages 둘 다).
- 스크린샷 `/workspace/screenshots/v3191/` — before(v3.190 실서버) ↔ after(v3.191): `before_event_invis_390` ↔ `after_event_invis_390`(「금환일식 (한국에서 안 보임)」 → 「금환일식」) · `before_event_list2_390` ↔ `after_event_list2_390`(「달 약 95%」·「달 약 9…」 → 「달 95%」) · `before_dday_cal_390` ↔ `after_dday_cal_390` · `before_dday_today_390` ↔ `after_dday_today_390` · `before_next_event_390` ↔ `after_next_event_390` · `before_sites_foot_390` ↔ `after_sites_foot_390`(60점 기준 한 문장) · `before_red_flag_390` ↔ `after_red_flag_390` · `before_red_cattab_1280` ↔ `after_red_cattab_1280`, 화면 전수(before·after 각 20화면 × 390·1280) 80장 — 합 96장. `/workspace/screenshots/v3191_remote/` — `r_today_390`·`r_calendar_390`·`r_sites_390`·`r_records_390`·`r_notices_390`·`r_manual_390`·`r_plan_390`·`r_event_invis_390`·`r_event_list2_390`·`r_dday_cal_390`·`r_sites_foot_390`·`r_today_1280`·`r_calendar_1280`·`r_red_cattab_1280`·`r_red_flag_390` 15장.

### 남긴 판단
- **자료는 그대로, 보이는 글자만** — 「약 95%」·「(한국에서 안 보임)」은 `data.js` 값 그대로 두고 화면에서 그릴 때만 정리했습니다(v3.186·v3.156과 같은 방식).
- **D-Day 카드와 목록이 한 규칙** — 괄호를 덜어 내는 `titleText`, 달 표기를 정하는 `moonLabel` 을 두 곳이 나눠 씁니다. 한쪽만 고쳐 두 꼴이 서는 일이 없게.
- **「관측 좋음」의 기준을 숫자로** — 달력의 「관측 좋은 날(60점 이상)」과 같은 60점을 지도 발치에도 화면 글자로 적었습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 4곳 404/차단·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 12시 대규모 업데이트 (44.42) — 한 값에 한 이름, 낯선 낱말에는 뜻 — 달력 칸 맨몸 「없음」 **2칸 → 「달 없음」** · 점수 제목과 배지가 다른 눈금 **10개 → 0** · 「오늘 밤 행성」의 「출·남중·몰」·관측 배지에 뜻(표 머리글 점선 낱말 3 + 발치 설명) · 달력 안내문 「앞 16일」을 예보 범위로 — 「v3.190」

12시 대규모 회차(실행 12:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.189 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **오늘 밤·달력에 남아 있던 낯선 낱말과 두 이름**에서 찾았습니다 — 같은 값에 말이 둘, 뜻을 알 수 없는 낱말 셋.

### ① 🌙 달력 칸 「없음」 → 「달 없음」
- 실측(수정 전 v3.189 실서버, 390): 12월 달력 **12/7·12/8 두 칸**이 맨몸 **「없음」** — 툴팁·읽어주기에는 「이 밤 달 없음」이라 적혀 있는데 칸에는 무엇이 없는지가 없었고, 안내문도 ↑·↓는 설명하면서 「없음」은 하지 않았습니다.
- → 칸을 **「달 없음」**으로. 안내문에 **「그 밤 내내 달이 없으면 「달 없음」을 적습니다」**.
- 실측(수정 뒤): 맨몸 「없음」 **2 → 0** · 「달 없음」 글자 폭 33px ≤ 칸 40px(360)·44px(390) · 칸 높이 54/55px 그대로 · 툴팁·읽어주기는 「이 밤 달 없음」 그대로.

### ② 🏷 점수 제목과 배지 — 같은 점수에 두 이름
- 실측(수정 전 v3.189): 「오늘 밤」 점수 숫자의 제목(title)이 **옛 5단계 눈금(80·65·45·25)**을 쓰고 있었습니다 — 배지가 **「보통」(40~59)** 인 40~44점의 제목은 **「아쉬운 밤」**, 배지가 **「양호」(60~79)** 인 60~64점의 제목은 **「볼 만한 밤」**, 같은 「어려움」 배지 안에서도 25~39점은 「아쉬운 밤」·24점 이하는 「관측 불리」. 0~100점 가운데 **10개 점수**에서 배지와 제목이 다른 등급을 가리켰습니다.
- → 제목을 달력·배지와 같은 **네 단계 경계(80·60·40)**로 — 최상 「최고의 밤」 · 양호 「아주 좋은 밤」 · 보통 「볼 만한 밤」 · 어려움 「아쉬운 밤」(구름·비 예보 설명은 그대로).
- 실측(수정 뒤): 어긋나는 점수 **10 → 0** · 오늘 46점 제목 「볼 만한 밤」 ↔ 배지 「보통」.

### ③ 🪐 「오늘 밤 행성」의 「출·남중·몰」과 관측 배지 — 뜻을 붙임
- 실측(수정 전): 390 카드 7장과 1280 표 머리글이 **「출」「남중」「몰」** 이라고만 적고 뜻이 어디에도 없었습니다(같은 머리글의 「겉보기 등급·시지름」에는 점선 낱말 설명이 있는데 이 셋에는 없음). 관측 칸의 **「좋음·낮음·낮·초저녁·밤중·새벽·박명·어려움」** 배지도 뜻이 툴팁에만 있었습니다.
- → 1280 표 머리글 세 낱말을 앱이 이미 쓰는 **점선 낱말(.term)** 로(누르면 「그 행성이 지평선 위로 뜨는 시각입니다」 등) · 패널 발치에 한 줄 — **「출 = 뜨는 시각 · 남중 = 남쪽 하늘에서 가장 높이 오는 시각 · 몰 = 지는 시각. 관측 칸의 「좋음·낮음」은 지금 고도, 「낮」은 지금 해가 떠 있을 때, 「초저녁·밤중·새벽」은 오늘 밤 어두운 시간 중 가장 보기 좋은 때, 「박명·어려움」은 오늘 밤 어두워진 뒤 지평선 위로 오지 않는다는 뜻입니다.」**
- 실측(수정 뒤): 머리글 이름·정렬·표 값 그대로 · 발치 390 92px(3줄)·1280 41px(1줄) · 넘침 0.

### ④ 🗓 달력 안내문 — 「앞 16일」과 「예보 반영 14일」
- 실측(수정 전): 요약 줄은 「구름·강수 예보 반영 **14**일」인데 바로 아래 안내문은 「앞 **16**일은 구름·강수 예보까지 반영합니다」 — 예보 범위(16일)와 그 달에 들어온 밤 수(14일)를 같은 말로 적어 숫자가 달라 보였습니다.
- → 안내문 **「예보 범위(앞 16일) 안의 날은 구름·강수까지 반영합니다」**. 값·요약 계산 그대로.

### ⑤ 🎛 값·배치·계산은 그대로
- 관측 지수(46)·어두운 시간(18:50–06:08)·추천 3줄·행성 7줄 값·달력 칸 31개 점수·색, 20화면 배치·색(레드라이트 포함) 모두 그대로.

### ⑥ 🔍 전수 점검
- 수정 전 v3.189 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30** · 배포 뒤 실서버 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **27** · 이 환경 방화벽이 404/차단으로 돌려준 곳 **3**(영양 반딧불이 · 영천 보현산 · 제주별빛누리) · 응답 없음·차단 안내 **4**(강화 마니산 · 무주반디별 · 김해천문대 · 부산시민천문대) — 주소를 바꿀 근거 없어 그대로.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3190.py` **35검사** — 판·소스 계약 12 · 달력 실측 7 · 행성 설명 7 · 점수 이름 3 · 폭별 5 — **로컬 35/35 · Vercel 35/35 · GitHub Pages 35/35**.
- 회귀(로컬): `test_v3189` 35/35 · `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30. `test_v3183` **48/51** — 실패 3은 예전처럼 그 시각 행성이 지평선 위에 있어 생기는 시간대 의존(수정 전에도 같은 3개). `test_v3132` 는 이 판에서 B7 한 검사(「달 없음」)를 옮겨 통과했고, 나머지 9검사는 12-12 이후 바뀐 표기(시각 화살표 뒤 공백·범례 문구)로 그때부터 어긋나 있던 것이라 회귀 목록에서 뺐습니다.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3188` A1·A2(판 v3.190·캐시 2026-12-18.7) · `test_v3189` A1·A2 · `test_v3187` A15·A16·A17(README 첫 절·공지 1번·공지 162개 이상) · `test_v3132` B7(「없음」→「달 없음」) · `test_v3180`~`test_v3187` 표기 정규식(`3.19x` 허용) · `test_v3183` A10(README 기록 창 20,000자 → 문서 전체).
- `sw.js` **`2026-12-18.7`** · 앱 **`v3.190`** · 공지 **162개** · 코드 커밋 **`0c2139e`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.190` + `2026-12-18.7`** · 여덟 파일 해시 세 곳 동일(`b0b6e0fa25`·`892f831095`·`93178625d9`·`0329bd1aef`·`79151d7f98`·`808f65d690`·`dc6998d4d5`·`8ab7fca434`).
- 스크린샷 `/workspace/screenshots/v3190/` — before(v3.189 실서버) ↔ after(v3.190): `before_cal_grid_390` ↔ `after_cal_grid_390` · `before_cal_hint_390` ↔ `after_cal_hint_390` · `before_planet_panel_390` ↔ `after_planet_panel_390` · `before_planet_panel_1280` ↔ `after_planet_panel_1280`, 화면 전수(before·after 각 20화면 × 390·1280) `before_*_390/1280`·`after_*_390/1280` 80장. `/workspace/screenshots/v3190_remote/` — `r_today_390`·`r_today_1280`·`r_calendar_390`·`r_calendar_1280`·`r_sites_390`·`r_records_390`·`r_notices_390`·`r_manual_390`·`r_plan_390`·`r_print_today.pdf`·`r_print_today_1.png` 11장.

### 남긴 판단
- **말을 바꾸지 않고 뜻을 붙였습니다** — 「출·남중·몰」은 관측 기록의 표기라 그대로 두고, 앱이 이미 쓰는 점선 낱말과 발치 설명으로 뜻만 열었습니다(`v3.186` 의 「달 출/몰」과 같은 방식).
- **점수는 다섯 낱말을 버리지 않고 네 등급에 맞췄습니다** — 「최고의 밤·아주 좋은 밤·볼 만한 밤·아쉬운 밤」은 그대로 두고 경계만 배지와 같은 80·60·40 으로 옮겼습니다.
- **「앞 16일」은 숫자를 바꾸지 않고 범위임을 밝혔습니다** — Open-Meteo 예보 범위가 16일이고, 그 달에 들어온 밤이 14일이었습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·4곳 응답 없음/차단 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 10시 야간 대규모 업데이트 (44.41) — 종이에 인쇄해도 그대로 읽히는 화면 — 인쇄(「플랜 인쇄 · PDF」)에서 흰 바탕 위 밝은 글자 **901곳 → 0**, 고정 탭바 **10/10 화면 → 0**, 어두운 덩어리 **98개 → 0**, 달력 칸·밤 타임라인을 종이용 연한 색으로, 카드가 쪽 경계에서 끊기지 않게 · 레드라이트에 남은 민트 두 곳(보이는 시간 띠 24곳 · 라이브 조준 십자선 2곳)을 붉은 색으로 · 글자 크기 최대(21px)에서 명소 카드 「추천 시기」 잘림 **34 → 0**·360px 화면에서 카드가 밖으로 **16 → 0px** · 「오늘 밤」 눈금이 그날 카드에 없는 값(「남서 59°」)을 예로 들던 것 → 카드 첫 값 — 「v3.189」

10시 야간 회차(실행 10:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.188 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 잘린 글자 0 (문제 묶음 0)** · `audit_v3152` **문제 0** · `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **① 디자인·UI를 조금씩 더 세련되게**를 **앱이 이미 가진 「플랜 인쇄 · PDF」라는 종이 쪽**에서 찾았습니다 — 화면에서는 잘 읽히던 것이 종이에서는 거의 보이지 않았습니다.

### ① 🖨 「플랜 인쇄 · PDF」 — 흰 바탕에 검은 글자
- 실측(수정 전 v3.188, 390 · 인쇄 미디어 · 10화면): 흰 종이 위에 **휘도 0.45 를 넘는 밝은 글자 901곳** — 「오늘 밤」 소개 문장·요약 카드 값(「46」·「밤 평균 구름 29%」)·달력 일정·설명서 본문이 거의 지워진 것처럼 나왔습니다. **고정 탭바가 10/10 화면 모두** 쪽 위에 찍혀 본문을 덮었고(6쪽 모두), 카드 그라디언트·달력 칸·이벤트 상자가 **어두운 덩어리 98개**로 잉크를 먹었습니다. 대표: `/workspace/screenshots/v3189/before_print_today.pdf`(6쪽).
- → 인쇄에서만 색을 뒤집었습니다: `@page` 여백 12·10mm · `color-scheme: light`(쪽 바탕이 검게 칠해지던 원인) · 바탕 흰색 · 글자 `#111`(그라디언트 글자는 `-webkit-text-fill-color`까지) · 보조 문장 `#3f4756` · 카드·표·목록 테두리 `#dfe3ea`. 화면 전용인 머리글·아래 탭·떠 있는 쿠키·단추·입력·캔버스·「찾기」 단추는 뺐습니다.
- 달력 칸은 단계 색을 **종이용 연한 색**(최상 #dff3ea · 양호 #e2ecfb · 보통 #fbf1d6 · 어려움 #f2f3f6)으로, 밤 타임라인 띠는 **연한 회색 다섯 단계**로 바꿔 뜻은 남기고 잉크는 줄였습니다.
- D-Day 카드는 옆으로 밀리는 줄이라 종이에서 4번째부터 잘렸습니다 → 인쇄에서는 **접히는 격자**(`repeat(auto-fit, minmax(190px, 1fr))`)로 8장이 모두 나옵니다. 카드가 쪽 경계에서 끊기지 않게 `break-inside: avoid`, 제목 뒤에서 끊기지 않게 `break-after: avoid`.
- 실측(수정 뒤, 같은 10화면): 밝은 글자 **901 → 0** · 고정 탭바 **10/10 → 0** · 어두운 덩어리 **98 → 0** · 「오늘 밤」 **6쪽 그대로**. 대표: `/workspace/screenshots/v3189/after_print_today.pdf`.

### ② 🌙 레드라이트 — 남은 민트 두 곳
- 실측(수정 전, 20화면 × 390·1280 · 계산된 색 전수): 레드라이트인데 푸른·초록 빛이 남은 곳 **아홉 가지** 가운데 실제로 남은 두 곳 — 「오늘 밤」 보이는 시간 띠의 오른쪽 끝 `#7fe6cf`(**24곳**)와 라이브 하늘 조준 십자선 `rgba(126,224,192,.55)`(**2곳**). 나머지 일곱은 이미 필터(`sepia`·`hue-rotate`)로 붉게 칠하는 밤의 띠·Bortle 견본이라 셈에서 뺐습니다.
- → `body.red .vb-fill` 을 `#ffd479 → #ff9f6a`, 십자선을 `rgba(255,170,120,.6)` 으로. 실측: 남은 푸른·초록 빛 **2종 → 0**(`test_v3189` C1).

### ③ 🔤 글자 크기 최대에서 명소 카드
- 실측(수정 전, 글자 크기 21px): 명소 카드 34장의 이름 칸이 **62px 로 고정**이라 「추천 시기」(67px)가 **5px 잘렸고**, 360px 화면에서는 카드가 **362px** 로 화면(328px) 밖으로 **34px** 나갔습니다(문서 가로 넘침 16px).
- → 이름 칸을 **글자 크기를 따라가는 3.9rem**(16px 에서 62.4px)으로, 명소 격자를 `minmax(min(300px, 100%), 1fr)` + 카드 `min-width: 0` 으로. 실측: 잘린 이름 **34 → 0** · 카드 **362 → 332px**(360 화면 안) · 문서 넘침 **16 → 0px**, 390 에서도 0.

### ④ 🏷 「오늘 밤」 눈금이 그날 카드의 값을 인용
- 실측(수정 전): 눈금이 늘 **「남서 59°는 방위·고도」** 라고 적었는데, 그날 카드의 추천은 「동 57°」·「남 38°」·「북서 49°」 — 화면에 없는 값을 예로 들어, 읽는 사람이 그 값을 찾다 헛걸음했습니다.
- → 카드 첫 줄의 **실제 값**을 그대로 인용(`「동 60°」는 방위·고도`). 방위·고도 꼴 줄이 없으면(「05:50 뜸」·「최고 45°」만 있으면) 「카드의 「남 38°」처럼 적힌 값은 방위·고도」로 예시임을 밝힙니다.
- 같은 꼴이던 「시간대별로 무엇을 볼까」 발치도 **「카드의 「북동 84°」처럼 적힌 값은 방위·고도」** 로 다듬었습니다(값·자리 그대로).

### ⑤ 🎛 값·배치·계산은 그대로
- 관측 지수(46)·어두운 시간(18:50–06:08)·추천 3줄·일몰/박명·달 출/몰·구름 값, 화면 20개 배치와 색(레드라이트 포함), 카드 높이 — 모두 그대로입니다. 인쇄 규칙은 `@media print` 안에만 넣어 화면에는 닿지 않습니다.

### ⑥ 🔍 전수 점검
- 수정 전 v3.188 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **28** · 이 환경 방화벽이 404/차단으로 돌려준 곳 **3**(영양 반딧불이천문대 · 영천 보현산천문과학관 · 제주별빛누리공원) · 응답 없음 **3**(강화 마니산 · 김해천문대 · 부산시민천문대) — 주소가 바뀌었다는 근거가 없어 그대로.
- Supabase `pending_moderation_count()` 0 / 0 / 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3189.py` — 판·소스 계약 15 · 인쇄 실측 6 · 레드라이트 1 · 글자 크기 4 · 눈금 4 · 폭별 5 = **35검사**, 로컬 35/35.
- 회귀(로컬): `test_v3188` 38/38 · `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3188` A1·A2(판 v3.189·캐시 2026-12-18.6) · `test_v3187` A13·A14·A15·A16·A17·B12(눈금이 「남서 59°」 고정 → 그날 값, README 첫 절·공지 1번·공지 161개).
- `sw.js` 캐시 **`2026-12-18.6`** · 앱 **`v3.189`** · 공지 재생성(**161개**) · 코드 커밋 **`b342e68`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.189` + `2026-12-18.6`** · 여덟 파일 해시 세 곳 동일(`64a9006570`·`5e42899804`·`cd274df2e4`·`70ab55ca6e`·`92c85b0ef6`·`f99d0cdac0`·`8d554f8d00`·`8731bc7fc0`) · 새 검사 **로컬 35/35 · Vercel 35/35 · GitHub Pages 35/35** · 실서버 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 스크린샷 `/workspace/screenshots/v3189/` — before(v3.188 실서버) ↔ after(v3.189): `before_print_today.pdf` ↔ `after_print_today.pdf`(둘 다 6쪽) · `before_red_card_390` ↔ `after_red_card_390`(봉우리 끝 민트 점 → 붉은 색) · `before_red_cross_390` ↔ `after_red_cross_390` · `before_fs21_sitecard_360` ↔ `after_fs21_sitecard_360`(카드가 화면 안으로) · `before_today_note_390` ↔ `after_today_note_390`(「남서 59°」 → 「동 60°」), 화면 전수 `before_*_390/1280` 16장. `/workspace/screenshots/v3189_remote/` — `r_today_390`·`r_calendar_390`·`r_sites_390`·`r_records_390`·`r_notices_390`·`r_manual_390`·`r_plan_390`·`r_today_1280`·`r_calendar_1280`·`r_print_today.pdf`·`r_print_today_1.png` 11장.

### 남긴 판단
- **인쇄만 바꿨습니다** — 화면 색·배치·값은 한 곳도 건드리지 않았습니다. 인쇄는 앱 안의 「플랜 인쇄 · PDF」와 브라우저 인쇄(Ctrl+P)가 같은 규칙을 씁니다.
- **어두운 띠를 지우지 않고 연하게** — 밤 타임라인·달력 칸은 뜻이 있는 그림이라 없애지 않고, 종이에서 읽히는 색으로만 옮겼습니다.
- **D-Day 카드를 접어서 모두** — 옆으로 밀어 보던 카드를 종이에서는 8장 모두 펴 놓습니다(인쇄에서 스크롤이 없으므로).
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·4곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 08시 야간 대규모 업데이트 (44.40) — 한 날짜는 한 꼴로, 글자는 카드 안에서 끝까지 — 화면에 적는 날짜를 `2026.12.18` 한 꼴로(우주 자료관 카드 200장 · 내 사진첩 · 뉴스 · 일정 안내문 · 자료 문장 속 날짜) · 뉴스의 「2026.12.18. 07:42」 마침표 하나 · 한 자리 달 0 채움 · 지도 발치 「0~100 점」 → 「0~100점」 · 게시판 목록 「1개」 → 「글 1개」 · 자료관 카드의 긴 영어 낱말이 4px 넘쳐 잘리던 것 — 「v3.188」

08시 야간 회차(실행 08:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.187 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **날짜·숫자·센 수의 표기**에서 찾았습니다 — 같은 앱이 같은 하루를 두 꼴로 적고 있었고, 한 화면 안에서도 두 꼴이 나란히 서 있었습니다.

### ① 📅 화면에 적는 날짜 — 네 꼴 → 한 꼴
- 실측(수정 전 v3.187 실서버, 390 · 20화면): 화면에 보이는 날짜 가운데 **`2026-12-18`(붙임표) 217곳** — 우주 자료관 카드 **200장**(「제임스 웹 · 2022-07-12」)·달력 일정 문장 **10**(「2028-07-06 부분식(한국 2028-07-07 03:20 최대)」)·내 사진첩 카드 **4**(「2026-12-09 22:00 · 자동차」)·「가장 가까운 일정」 **1**(「D-4 (2026-12-22)」)·명소 최종 확인일 **1**·사용 설명서 최종 확인 **1**. 같은 앱의 공지·게시판·달력 칸은 이미 **`2026.12.18`** 이었습니다 — **같은 화면**(달력)에서 D-Day 카드는 「2026.12.22 (화)」, 바로 위 「다음 천문 이벤트」는 「2026-12-22 (화)」.
- → 화면에 적는 날짜를 **`2026.12.18` 한 꼴**로. 자료는 ISO(`2022-07-12`) 그대로 두고 **그릴 때만** 바꿉니다(`pxDotted` · `pxDottedText`, app.js). 우주 자료관 카드·큰 사진 정보 · 내 사진첩 카드·상세 · 「가장 가까운 일정」·D-Day 카드 제목 · 「다음 천문 이벤트」·일정 목록 본문 · 도감 「찾는 방법·관측 포인트」 속 날짜 · 안내문 셋(일정 `2026.11.26` · 명소 `2026.11.30` · 설명서 `2026.12.15`) · 달력 「2027년에는 …」 문장.
- 실측(수정 뒤): 390 20화면 **217 → 0**, 5기기 100화면 **0**(`test_v3188` C).
- 값은 그대로 — 「2026.12.22」의 연·월·일도, 자료 파일의 ISO 날짜도 바뀌지 않았습니다.

### ② 🕗 뉴스 시각 — 마침표 하나 · 한 자리 달
- 실측(수정 전): 뉴스 30줄이 **「26분 전 · 2026.12.18. 07:42」** — 날짜 뒤 마침표가 하나 더 붙어 게시판 「2026.12.18」과 달랐고, 달·날이 한 자리인 달에는 **「2026.1.5. 07:42」** 로 0 없이 찍혔습니다.
- → **「2026.12.18 07:42」**(마침표 하나 · 두 자리). 실측: 마침표 중복 **30 → 0**, 한 자리 달 **0**.

### ③ 🔢 지도 발치 「0~100 점」 → 「0~100점」
- 실측(수정 전): 지도 발치 설명만 **「0~100 점」**(1곳) — 같은 앱의 다른 세 곳은 「0~100점」·「0~100점을 네 단계로」였습니다.
- → 붙여 씀. 실측: 20화면 「0~100 점」 **1 → 0**.

### ④ 🧾 게시판 목록의 「1개」
- 실측(수정 전): 목록 위에 **「1개」** — 무엇을 센 수인지 이름이 없었습니다(사진첩은 「4장 · …」, 자료관은 「10,000장 가운데 200장」).
- → **「글 1개」**(분류·검색어가 붙어도 「글 1개 · 질문 · “달”」).

### ⑤ 🖼 우주 자료관 카드의 4px 잘림
- 실측(수정 전, 390): 섞기 순서에 따라 긴 영어 제목 카드 3장이 **카드 175px 안에서 179px** 로 넘쳐 오른쪽이 잘렸습니다(「NASA KENNEDY SPACE CENTER, FLA. -- …」).
- → `.sa-body strong`·`.sa-meta` 에 `overflow-wrap: anywhere` — 낱말이 카드 폭에서 끊깁니다. 실측: 잘린 카드 **0/200**.

### ⑥ 🎛️ 값·자리·높이는 그대로
- 관측 지수(보통)·어두운 시간(18:50–06:08)·추천 3줄·일몰/박명 시각·달 출/몰·구름 값, 카드 높이, 20화면 가로 넘침 0 — 모두 그대로입니다.

### ⑦ 🔍 전수 점검
- 수정 전 v3.187 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 30 · 404 2(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 2(김해천문대 · 부산시민천문대) — 주소가 바뀌었다는 근거가 없어 그대로.
- Supabase `pending_moderation_count()` 0 / 0 / 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3188.py` — 판·소스 계약 14 · 390 실측 18 · 폭별 6(20화면 × 5기기) = **38검사**, 로컬 38/38.
- 회귀(로컬): `test_v3187` 64/64 · `test_v3186` 66/66 · `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3182` 69/69 · `test_v3181` 55/55 · `test_v3150` 107/107 · `audit_v3152` 0 · `audit_flows_1213` 30/30 · `test_v3183` 48/51(카드판 3검사는 이번 판과 무관하게 **수정 전 실서버에서도 같은 3검사가 실패** — 첫 행 행성의 고도가 시간대에 따라 15°로 바뀌어 「지평선↓」 기대가 어긋납니다).
- `sw.js` 캐시 **`2026-12-18.5`** · 앱 **`v3.188`** · 공지 재생성(**160개**).
- 스크린샷 `screenshots/v3188/` — before(v3.187 실서버) ↔ after(v3.188): `before_sa_card_meta` ↔ `after_sa_card_meta`(「소행성 · 2013-09-27」 → 「2013.09.27」) · `before_mysky_card_meta` ↔ `after_mysky_card_meta` · `before_news_time` ↔ `after_news_time` · `before_today_nearest` ↔ `after_today_nearest` · `before_calendar_next` ↔ `after_calendar_next` · `before_board_count` ↔ `after_board_count`(「1개」 → 「글 1개」) · `before_map_foot` ↔ `after_map_foot`(「0~100 점」 → 「0~100점」) · `before_calendar_event_item` ↔ `after_calendar_event_item`. `screenshots/v3188_remote/` — `r_today_390`·`r_calendar_390`·`r_sites_390`·`r_mysky_390`·`r_news_390`·`r_spacearchive_390`·`r_board_390`·`r_notices_390`·`r_manual_390`·`r_today_1280`·`r_calendar_1280` 11장.

### 남긴 판단
- **자료 파일은 건드리지 않았습니다** — 화면에서 그릴 때만 바꿉니다. 자료의 ISO 날짜(`2022-07-12`)가 곧 원본 기록이고, 검색·정렬·계산이 그 값을 씁니다.
- **짧은 날짜(`12/22`)는 그대로** — 오늘 밤 빠른 칩·달력 요약은 「12/22」가 이미 한 꼴로 쓰이고 있어, 연도가 필요한 자리만 `2026.12.22` 로 맞췄습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 06시 야간 대규모 업데이트 (44.39) — 요약 카드가 스스로를 설명한다 — 추천 목록 이름 「오늘 밤 맨눈 추천」·순서 「지금 보기 좋은 순」 · 발치 눈금 「남서 59°는 방위·고도 · 막대는 고도 20° 이상 보이는 시간」 · 관측 지수 탭 설명에 네 단계 눈금 · 1280에서 「12분」만 떨어지던 줄 · 「달 출/몰」 탭 설명 · 시간대별 카드의 「북동 84°」·「+3.4등」 이름 — 「v3.187」

06시 야간 회차(실행 06:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.186 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **요약 카드 안의 이름 없는 목록·막대·숫자**에서 찾았습니다 — 앱이 열리면 가장 먼저 보이는 「오늘 밤」 카드에서만, 목록의 이름과 숫자 둘의 뜻과 막대의 뜻이 화면에 없고 `title`(폰에서는 보이지 않음)에만 있었습니다.

### ① 🏷️ 추천 목록에 이름과 순서
- 실측(수정 전 v3.186 실서버, 390): 카드가 점수 다음에 곧바로 **「1 목성 · 남서 59° · 23:46–07:41」** 세 줄을 놓았습니다. 목록을 여는 머리글이 없어 **무엇을 고른 목록인지**, 번호가 **무슨 순서인지** 알 길이 없었습니다(같은 화면의 「시간대별로 무엇을 볼까」·「오늘 밤 추천 천체」 패널에는 머리글과 설명이 있습니다).
- → **「오늘 밤 맨눈 추천」 + 「지금 보기 좋은 순」** — 카드 안 목록에도 이름과 순서를 붙였습니다. 글자 크기 .72rem·.68rem, 머리글 높이 **18px**(360·390) · **19px**(768·1024·1280) 한 줄.

### ② 📏 목록 발치에 눈금 한 줄
- 실측(수정 전): 카드의 **막대 3개**는 `title` 에만 「오늘 밤(일몰 17:16~일출 07:42) 고도 20° 이상: 23:46–07:41」이 있었고, **「남서 59°」** 는 방위와 고도를 붙여 쓴 것인데 이름이 어디에도 없었습니다(같은 앱의 라이브 하늘은 HUD 에 「방위 128° 남동」·「고도 34°」로 나눠 적습니다).
- → **「남서 59°는 방위·고도 · 막대는 그 천체가 고도 20° 이상으로 보이는 시간(못 미치면 「지평선 위」) · 흰 줄은 지금」** — 「오늘 밤 추천 천체」 패널이 쓰는 말(「막대는 오늘 밤 고도 20° 이상 시간」)과 같은 어휘.
- 실측: 눈금 높이 **33px(2줄)** 360·390 · **16px(1줄)** 768·1024·1280, 카드 가로 넘침 **0**.

### ③ 🔢 「오늘 밤 관측 지수」 탭 설명에 네 단계 눈금
- 실측(수정 전): 카드의 큰 숫자(44)와 「보통」 배지의 **네 단계 눈금은 배지의 `title` 에만** 있어, 폰에서는 「보통」이 어느 구간인지 알 수 없었습니다. 탭으로 열리는 「오늘 밤 관측 지수」 설명에는 지수의 뜻만 있고 눈금은 없었습니다.
- → 탭 설명 끝에 **「0~100점을 네 단계로 나눕니다 — 80 이상 최상 · 60–79 양호 · 40–59 보통 · 39 이하 어려움.」** (달력·지도 범례와 같은 문구). 배지 `title` 은 데스크톱 hover 용으로 그대로.

### ④ 🧾 1280 카드에서 「12분」만 다음 줄로 떨어지던 것
- 실측(수정 전 1280): 어두운 시간 줄이 좁은 칸(182px)에 갇혀 **「약 11시간 18분 · 달 없는 시간 4시간」 / 「12분」** — 마지막 줄 폭 **24px**. 숫자와 단위가 갈라졌습니다.
- → 값(「4시간 12분」)만 끊기지 않는 칸으로 묶어 **「약 11시간 18분 · 달 없는 시간」 / 「4시간 12분」**. 칸 너비 182px·글자 그대로, 점수 근거 줄(「밤 평균 구름 34% · 달 57%」)도 **15px 한 줄** 유지(칸이 넓어지면 이 줄이 밀리므로 값만 묶었습니다).

### ⑤ 🌙 「달 출/몰」 — 왼쪽·오른쪽이 무엇인지
- 실측(수정 전): 카드 옆 「달 출/몰 12:48 / 02:00」 — 두 시각 중 어느 쪽이 뜨는 시각인지, 그 밤에 달이 없으면 무엇을 적는지가 없었습니다.
- → 「달 출/몰」에 **탭 설명**(「왼쪽이 달이 뜨는 시각(출), 오른쪽이 지는 시각(몰)입니다. 그 밤에 달이 없으면 다음 월출 시각을 적습니다.」). 앱이 이미 쓰는 `.term` 탭 툴팁 그대로, 값·자리 그대로.

### ⑥ 🌗 「시간대별로 무엇을 볼까」 카드의 숫자 이름
- 실측(수정 전): 카드마다 **「북동 84° · +3.4등」** — 방위·고도와 겉보기 등급인데 발치 설명(「정시 기준 · 고도 20° 이상 우선 …」)에는 없었습니다. 카드 8~9장이 같은 꼴을 반복합니다.
- → 발치에 **「카드의 「북동 84°」는 방위·고도, 「+3.4등」은 겉보기 등급(작을수록 밝음)입니다.」** 한 절 추가.

### ⑦ 🎛️ 값·자리·높이는 그대로
- 관측 지수(44)·어두운 시간(18:50–06:08)·추천 3줄·막대 시각·옆 칸 값(일몰 17:16 · 천문박명 18:50 · 새벽 박명 06:08 · 달 출/몰 · 구름 34% · 지방항성시)은 한 자리도 바꾸지 않았습니다.
- 카드 높이 **390 835 → 897px(+62)** · **1280 475 → 522px(+47)** — 머리글 18/19px + 눈금 33/16px 이 늘어난 만큼입니다(가로 넘침 0).

### ⑧ 🔍 전수 점검
- 수정 전 v3.186 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대). 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑨ ✅ 검증·배포
- 새 검사 `tools/test_v3187.py` — 판·소스 계약 18 · 390 실측 13 · 폭별 30 · 전수 1.
- `sw.js` 캐시 **`2026-12-18.4`** · 앱 **`v3.187`** · 공지 재생성(**159개**).
- 스크린샷 `screenshots/v3187/` — before(v3.186 실서버) ↔ after(v3.187): `before_card_390` ↔ `after_card_390` · `before_card_1280` ↔ `after_card_1280`(「12분」 고아 줄) · `before_score_tip_390` ↔ `after_score_tip_390` · `before_moon_tip_390` ↔ `after_moon_tip_390` · `before_hourly_panel_390` ↔ `after_hourly_panel_390`. `screenshots/v3187_remote/` — `r_card_390`·`r_card_1280`·`r_score_tip_390`·`r_moon_tip_390`·`r_hourly_panel_390`·`r_today_390/1280`·`r_390_calendar/sites/notices/glossary` 11장.

### 남긴 판단
- 목록 이름은 **지우지 않고 붙였습니다** — 같은 화면의 다른 두 패널이 이미 머리글을 달고 있어, 카드만 이름이 없으면 「무엇을 고른 목록인가」를 매번 추측해야 합니다.
- 눈금의 「못 미치면 「지평선 위」」 를 넣었습니다 — 막대가 고도 20°에 못 미치는 날은 막대 글자가 「지평선 위 …」로 바뀌므로, 눈금이 그 경우까지 맞아야 합니다.
- 「달 출/몰」은 **말을 바꾸지 않고 뜻을 붙였습니다** — 「출/몰」은 관측 기록에서 쓰는 표기라 그대로 두고, 뜻만 탭으로 열리게 했습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 04시 야간 대규모 업데이트 (44.38) — 경계는 낱말로, 한 값은 한 꼴로 — 관측 지수 범례 경계 「~39」→「39 이하」·「80+」→「80 이상」 · 지도 범례 순서를 달력과 같게 · 밤 시각 범위 5곳 → 0(모두 `–`) · 달력 칸 「↑00:36」→「↑ 00:36」(「100:36」으로 읽히던 것) · 「달 달」 2 · 「달 —」 9 → 0 · 온도 `464 °C` 6곳 붙임 — 「v3.186」

04시 야간 회차(실행 04:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.185 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **경계와 기호의 표기**에서 찾았습니다 — 같은 네 단계가 화면마다 다른 꼴로 적히고, 작은 글자에서 기호가 다른 숫자로 읽히고, 같은 밤의 같은 구간이 한 화면에서 두 꼴로 서 있었습니다.

### ① 🏷️ 관측 지수 범례 — 경계를 세 꼴로 적던 것
- 실측(수정 전 v3.185 실서버): 달력 범례는 `80+ 최상 · 60~79 양호 · 40~59 보통 · ~39 어려움`, 지도 범례는 **같은 네 단계를 거꾸로**(`~39 어려움 → 80+ 최상`), 「오늘 밤」 배지 설명도 같은 문구였습니다.
- **`~39`는 10.9px에서 `–39`(음수 39)로 읽힙니다** — 1280 지도 범례 화면에서 그대로 그렇게 읽혔습니다. 같은 앱의 구름 구간 범례는 v3.183부터 `맑음 25% 이하 · 조금 26–50% · 구름 많음 51–85% · 흐림 85% 초과` 로 경계를 낱말로 적고 있습니다.
- → **`80 이상 최상 · 60–79 양호 · 40–59 보통 · 39 이하 어려움`** — 달력 범례·지도 범례·「오늘 밤」 배지 설명 세 곳이 같은 문구, 지도 범례 순서도 달력과 같은 최상 → 어려움.
- 실측: 달력 범례 높이 **36 / 39 / 18px**(360·390·1280) 그대로, 지도 범례 **38 / 38 / 18px** 그대로 — 글자가 길어졌는데 줄 수가 그대로라 판 안에서 넘치지 않습니다(넘침 0).

### ② 🕐 밤 시각 범위 — 같은 값이 한 화면에서 두 꼴
- 실측(수정 전 390): 「오늘 밤」 화면 한 곳에서 같은 밤의 같은 구간이 세 꼴이었습니다 — 히어로 `18:50 → 06:08`, 패널 발치 `천문박명 18:50~06:08`, 상세의 박명 3줄 `17:45 ~ 07:12`(공백 있는 물결). 같은 화면의 천체 관측 창은 이미 `23:46–07:41`.
- → **시각 두 개로 된 구간은 앱 전체에서 `–` 한 꼴**: 히어로 · 박명 3줄 · 타임라인 발치 · 내보내기 카드(완전한 어둠 · 가장 좋은 때).
- 실측(390): 화면의 시각 범위 17개 가운데 `~` 4 · `→` 1 → **0 · 0**, `–` 12 → **17**.

### ③ ⌚ 달력 칸의 「↑00:36」 — 숫자 「100:36」으로 읽히던 것
- 실측(수정 전, 390·360 확대): 달이 22시에 지평선 아래인 날은 밝기 % 대신 뜨고 지는 시각을 적는데, 10.2px 칸에서 **`↑00:36` 이 `100:36`** 으로, `↓17:02` 가 `117:02` 로 읽혔습니다 — 화살표가 숫자 1과 붙어 있었습니다(칸 폭 44px 가운데 글자 폭 27px).
- → **`↑ 00:36` · `↓ 17:02`** — 화살표와 시각 사이를 한 칸 띄워 숫자와 붙지 않게. 실측: 글자 폭 27 → **30px**, 칸 폭 44/40px 안에 그대로, 칸 높이 **55/54px** 그대로(390/360).

### ④ 🌙 달 밝기 표기 — 「달 달」·「달 —」· 이름 없는 %
- 실측(수정 전): 2027년 유성우 두 건의 자료에 `moon: "달 9%"` 처럼 이름이 함께 들어 있어 목록이 **「달 달 9%」**(2건). 반대로 「다음 천문 이벤트」 줄은 `· 약 95%` 로 이름 없이 적혔고, 값이 없는 일정은 **「달 —」**(9건)로 이름만 남았습니다.
- → 자료는 숫자만(`9%`), 화면은 `달 9%` 한 꼴(`moonLabel()`), **값이 없으면 그 칸을 그리지 않습니다**(v3.183 과 같은 규칙).
- 실측: 「달 달」 **2 → 0** · 「달 —」 **9 → 0** · 다음 이벤트 `· 약 95%` → **`· 달 약 95%`**.

### ⑤ 🌡️ 온도 단위 — 같은 카드에서 `464 °C` 와 `464°C`
- 실측(수정 전): 금성 카드가 표에는 `약 464 °C`, 설명에는 `464°C까지` — 같은 카드에서 두 꼴. 학습 그림에도 `(110 °C)`·`(−237 °C)`.
- → 붙임 한 꼴(`464°C`), 6곳. 실측: 레코드 화면의 `n °C` **1 → 0**.

### ⑥ 🧭 달력 안내문 — 기호에 말을 붙임
- `22:00에 달이 없으면 % 대신 ↓·↑ 시각을 적습니다` → **`밤 10시에 달이 지평선 아래면 밝기 % 대신 뜨는(↑)·지는(↓) 시각을 적습니다`** — 시각 기준을 낱말로, 화살표 뜻을 괄호로. 판정 조건(22시 고도)은 그대로입니다.

### ⑦ 🔍 전수 점검
- 수정 전 v3.185 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대). 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3186.py` **66검사** — 판·소스 계약 24 · 실측(범례·시각 범위·달력 칸·달 표기·온도) 21 · 폭별 20 · 전수 1 — **로컬 66/66 · Vercel 66/66 · GitHub Pages 66/66**.
- 회귀(로컬): `test_v3185` 45/45 · `test_v3184` 52/52 · `test_v3183` 51/51 · `test_v3182` 69/69 · `test_v3181` 55/55 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3185` A9·A10·A11(맨 위 회차가 새 판으로 바뀌어, 그 판의 기록이 README·공지에 남아 있는지·공지 158개 이상으로 고정 해제).
- `sw.js` 캐시 **`2026-12-18.3`** · 앱 **`v3.186`** · 공지 재생성(**158개**) · 코드 커밋 **`ce9df20`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.186` + `2026-12-18.3`** · 열한 파일 해시 두 서버 동일(`mobile 47353d2c33` · `desktop 1dc2311d9c` · `sw 5165d8c69d` · `data-notices ca631ea0c8` · `styles b041717492` · `단일 a38e7477e8` · `index 33f4d6bdfb` · `kr-map dea84245f9` · `app ee9d7a1da9` · `records c810bb7c46` · `night-card 7a7ecd422e`).
- 스크린샷 `screenshots/v3186/` — before(v3.185 실서버) ↔ after(v3.186): `before_calendar_legend_390` ↔ `after_calendar_legend_390` · `before_map_legend_1280` ↔ `after_map_legend_1280` · `before_today_dark_390` ↔ `after_today_dark_390` · `before_today_sunfacts_390` ↔ `after_today_sunfacts_390` · `before_event_card` ↔ `after_event_card`(2027.07.31 유성우: 「달 달 9%」 → 「달 9%」) · `before_events_moon_390` ↔ `after_events_moon_390` · `before_records_temp_390` ↔ `after_records_temp_390` · 칸 확대 `zoom_cell_390`·`zoom_cell_360`. `screenshots/v3186_remote/` — `r_390_calendar_panel`·`r_390_today_card`·`r_1280_calendar`·`r_1280_sites`·`r_1280_today_card`·`r_390_records`·`r_390_notices` 등 14장.
- ⚠️ 스크린샷의 구름 칸은 **예보 수신 실패 상태**입니다 — 이 작업 환경에서 Open-Meteo 가 막혀 앱의 「예보 연결 실패 · 맑은 하늘 가정」이 찍혔습니다(앱 자체 처리·표기 검사에는 지장 없음, 실기기에서는 예보가 들어옵니다).

### 남긴 판단
- `0~100`·`2~3등급` 같은 **눈금·등급 범위**는 그대로 두었습니다 — 경계를 나누는 자리(이하/이상)가 아니고 국문 관용 표기입니다.
- 지도 범례의 **순서**를 달력에 맞췄습니다 — 같은 네 단계가 화면마다 반대 순서로 읽히지 않게.
- 달력 칸의 화살표는 **낱말이 아니라 띄어쓰기**로 풀었습니다 — 칸 폭 40px 에 「뜸/짐」 같은 낱말은 들어가지 않고, 뜻은 아래 안내문이 이미 설명합니다.
- **공지 안의 옛 표기**(예: 「방위 · · 천정」)는 고치지 않았습니다 — 지난 회차의 기록이라 그대로 둡니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 03시 야간 대규모 업데이트 (44.37) — 같은 말은 한 번만, 숫자에는 이름을 — 명소 34줄·카드 34장의 이름 없는 거리 68곳 → 0 · 시·도 8줄의 겹말 → 0 · 두 목록 머리글에 「관측 지수」 · 체크리스트 머리글 h2→h3 — 「v3.185」

03시 야간 회차(실행 03:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.184 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 (문제 묶음 0)** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **목록 한 줄 안에서 읽히는 말과 숫자**에서 찾았습니다 — 같은 목록에서 어떤 숫자는 이름을 달고 있고(「해발 500m」) 어떤 숫자는 맨몸으로(「219km」) 놓여 있었고, 같은 이름을 두 번 적은 줄이 여덟이었습니다.

### ① 🔢 명소 목록·카드의 맨몸 숫자 68곳 → 0
- 실측(수정 전 v3.184 실서버, 390): 명소 목록 **34줄**의 사실 줄은 `영남 · Bortle 3 · 해발 500m · 219km` 였습니다 — 앞 세 개는 이름(지역·Bortle·해발)을 달고 있는데 **거리만 맨몸**이었습니다. 목록 머리글 아래 작은 안내(「거리는 지금 관측지에서」)에만 뜻이 있었고, **명소 카드 34장**도 `관측 44 · 보통 / ☁️ 43% · 조금 구름 / 42km / 해발 437m / 37.58°N 127.46°E` 로 같은 자리에 맨몸 숫자를 두었습니다(마우스를 올려야 나오는 title 에만 설명).
- → **`거리 219km`**, 카드도 **`거리 42km`** — 같은 줄의 「해발 437m」와 같은 문법으로. 수정 뒤 맨몸 거리 **0/34**(목록) · **0/34**(카드).

### ② 🏷️ 두 목록 머리글에 숫자의 이름
- 목록 오른쪽에 크게 서는 숫자(44·17)의 뜻은 **머리글에 없었습니다** — 「관측 명소 34곳 · 오늘 밤 높은 순」·「시·도 17 — 오늘 밤 높은 순」. 무엇이 높은 순인지는 아래 설명문(「관측 지수는 … 0~100 점입니다」)을 읽어야 알 수 있었습니다.
- → **「관측 명소 34곳 · 오늘 밤 관측 지수 높은 순」** · **「시·도 17 — 오늘 밤 관측 지수 높은 순」**. 내일 밤으로 바꾸면 두 머리글이 함께 「내일 밤」으로 바뀌는 것도 그대로입니다.

### ③ 🔁 시·도 17줄 중 8줄이 같은 말을 두 번
- 실측(수정 전): 광역시·특별시 줄이 **「세종 세종」·「대전 대전」·「대구 대구」·「인천 인천」·「서울 서울」·「울산 울산」·「광주 광주」·「부산 부산」** — 이름과 도시 이름이 같아 한 줄에서 같은 낱말을 두 번 읽었습니다.
- → 이름이 같으면 한 번만. 수정 뒤 겹말 **0/17**, 시·도 줄 높이는 그대로 **38px × 17**.

### ④ 🧭 관측 준비 체크리스트 — h2 다음에 h4 로 건너뛰던 머리글
- 실측(수정 전 1280): 「관측 준비 체크리스트」가 `h2` 인데 그 아래 묶음 제목 「출발 전 · 복장 · 장비 · 안전」이 **`h4`** 였습니다(화면 낭독기·문서 개요에서 한 단계 건너뜀).
- → **`h3`**. 글자 크기(.78rem)·색(--accent-2)·여백은 `.check-group h3` 규칙으로 그대로 두었습니다.

### ⑤ 🎛️ 자리·높이·색은 그대로
- 명소 줄 **55px × 34** · 시·도 줄 **38px × 17** · 가로 넘침 **0**(360·390·768·1024·1280) — 「거리 」 세 글자가 들어가도 한 줄에 들어갑니다(360 실측: `영남 · Bortle 3 · 해발 500m · 거리 219km`).
- 글자 크기·색·정렬·정렬 순서(관측 지수 높은 순)는 한 곳도 바꾸지 않았습니다.

### ⑥ 🔍 전수 점검
- 수정 전 v3.184 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대). 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3185.py` **45검사** — 판·소스 계약 14 · 390 실측 10 · 폭별(360·390·768·1024·1280) 20 · 전수 1 — **로컬 45/45 · Vercel 45/45 · GitHub Pages 45/45**.
- 회귀(로컬): `test_v3184` 52/52 · `test_v3183` 51/51 · `test_v3182` 69/69 · `test_v3181` 55/55 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3184` A10·A11·A12(맨 위 회차·공지가 새 판으로 바뀌어, 그 판의 기록이 README·공지에 남아 있는지·공지 156개 이상으로 고정 해제) · `test_v3183` A10(README 창 8,000 → 20,000자).
- `sw.js` 캐시 **`2026-12-18.2`** · 앱 **`v3.185`** · 공지 재생성(**157개**) · 코드 커밋 **`60064f4`**.
- 실서버: Vercel·GitHub Pages **HTTP 200 + `v3.185` + `2026-12-18.2`** · 여섯 파일 해시 두 서버 동일(`mobile 86d18bdc44` · `desktop 2c03e02682` · `sw bae0ff4a0a` · `data-notices 2a70c125b4` · `styles c8234721eb`).
- 스크린샷 `screenshots/v3185/` — `before_v3184_sites_list_top` ↔ `after_v3185_sites_list_top`(머리글 「… 높은 순」 → 「… 관측 지수 높은 순」 · 줄 「457km」 → 「거리 457km」) · `before_v3184_site_card` ↔ `after_v3185_site_card` · `before_v3184_plan_group` ↔ `after_v3185_plan_group`(높이 226px 그대로) · `after_v3185_d1280_sites`. `screenshots/v3185_remote/` `r_m390_sites`·`r_m390_sites_list`·`r_m390_plan`·`r_d1280_sites`·`r_m390_today`.

### 남긴 판단
- **거리를 지우지 않고 이름을 붙였습니다** — 목록 머리글의 작은 안내는 스크롤하면 사라지고, 카드의 설명은 마우스를 올려야 보입니다. 줄마다 읽히는 편이 낫다고 봤습니다.
- 시·도 이름은 **지우는 쪽**을 골랐습니다 — 같은 낱말을 두 번 적을 이유가 없고, 다른 시·도는 「강원 춘천」처럼 시·도 + 도시로 그대로 읽힙니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-18 01시 야간 대규모 업데이트 (44.36) — 가리키면 보이고, 누르면 답한다 — 폰 누름 무반응 56/225 → 2 · 데스크톱 hover 무반응 56/244 → 39 · 공지 카드 155 · 용어사전 89줄 · 달력 31칸 · 지역 목록 17줄 — 「v3.184」

01시 야간 회차(실행 01:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.183 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **① 카드·버튼 마감**을 **손끝과 포인터가 닿는 순간**에서 찾았습니다 — v3.182 가 *닿는 면적*(높이)을 맞춰 준 조작들 가운데, **눌러도 가리켜도 아무 반응이 없던 자리**가 넷 중 하나꼴로 남아 있었습니다.

### ① 👆 폰에서 눌러도 반응이 없던 조작 — 56/225 → 2/225
- 실측(수정 전 v3.183 실서버, 390 · CDP 로 `:active` 를 강제해 20화면): 누를 수 있는 대표 조작 **225개 중 56개(25%)** 가 누르는 동안 색·투명도·크기 어느 것도 바뀌지 않았습니다. 한쪽에 몰려 있었습니다 — **공지 카드 155 · 용어사전 펼침 줄 89 · 달력 칸 31 · 지역 목록 17 · 기록관 칩·카드 · 공지 필터 칩 · 학습관 단원 줄 · D-Day 카드 · 시간별 천체 이름**.
- 원인은 셋이었습니다: ① 규칙이 아예 없음(`.nt-card`·`summary`·`.nt-chip`·`.skc-day`·`.krl-item`), ② 규칙은 있는데 뒤 규칙이 색을 덮음, ③ v3.182 에서 높이만 고치고 반응은 두지 않음.
- → 앱이 이미 쓰던 **세 눈금**으로만 답하게 했습니다: 큰 카드 `scale(.995)`·투명도 .94 / 행·칸·칩 `scale(.97)`·.82 / 작은 버튼 `scale(.96)`·.85. 문장 속 글자 링크(`Open-Meteo`·`레드라이트 모드`)는 transform 이 먹지 않는 inline 이라 **투명도 .7** 로만 답합니다.
- 수정 뒤 **2/225** — 남은 둘은 손가락으로 **돌리는** 다이얼(전천 지도 시각·타임랩스 속도)입니다. 끄는 손잡이는 끌 때 손가락을 따라가는 것이 반응이라 그대로 두었습니다.

### ② 🖱️ 데스크톱에서 가리켜도 반응이 없던 조작 — 56/244 → 39/244
- 실측(수정 전, 1280 · `:hover` 강제): 대표 조작 244개 중 **56개** 무반응. 특히 **용어사전 89행·원리 8개·기록관 Q&A 의 펼침 줄(`summary`)**, **지역 목록 17줄 가운데 명소가 아닌 시·도 줄**, **실험실 탭 4개 중 3개**, **최신 공지 카드**, **본문 글자 링크**.
- 최신 공지 카드는 원인이 따로 있었습니다 — `.nt-card.is-latest`(특이도 0,2,0)가 파일 뒤쪽에 있어 `.nt-card:hover`(0,2,0)의 테두리를 **같은 특이도로 덮고** 있었습니다. 그래서 155개 중 유일하게 **가장 최신 카드만** 반응이 없었습니다.
- → 펼침 줄·목록 줄은 바탕 한 겹(흰색 6%) + `--border-hi`, 탭·HUD 칩은 글자·테두리, 토글 스위치는 **안쪽 트랙** 테두리, 최신 공지 카드는 hover 테두리가 이기도록 규칙을 세웠습니다. 수정 뒤 **39/244** — 남은 39는 **이미 켜진 탭·칩 29 · 다이얼 4 · 자체 강조색 버튼 2**(「지금」·「천정」) · **지도 SVG 지역 2 · 토글 2**(스위치가 아니라 안쪽 트랙이 답하므로 측정값에만 남습니다).

### ③ 🎛️ 켜진 것은 흔들지 않았습니다
- 이미 선택된 탭·칩(`is-active`, 「전체」 칩 11개·활성 탭 18개)에는 hover·누름을 넣지 않았습니다. 켜짐이 흔들리면 *지금 무엇을 보고 있는지* 읽기 어려워집니다. 남은 39개 중 29개가 이 경우입니다.
- 값·문구·여백·글자 크기·높이는 한 곳도 바꾸지 않았습니다. 누름은 `transform`·`opacity` 뿐이라 **자리를 밀지 않습니다**(5폭 실측: 달력 칸 높이 그대로).

### ④ 🧾 색은 새로 만들지 않았습니다
- 반응에 쓴 색은 `--border-hi` 와 흰색 6%·투명도뿐입니다. 레드라이트에서는 같은 자리를 붉은 톤(`rgba(255,106,61,.12)`)과 `#ffd0b8` 로 바꿔, 붉은 화면에서 흰 테두리가 튀지 않게 했습니다.

### ⑥ 🔍 전수 점검
- 수정 전 v3.183 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대). 주소가 바뀌었다는 근거가 없어 그대로 두었습니다(어제 「방화벽 차단」으로 적었던 강화 마니산·제주별빛누리공원은 오늘 200 정상).
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3184.py` **52검사** — 판·소스 계약 15 · **폰 누름 실측 10**(공지·최신 공지·필터 칩·용어사전 줄·달력 칸·지역 줄·기록관 칩·학습관 단원·D-Day + 콘솔) · 폰 전수 2 · **데스크톱 hover 실측 7** + 전수 2 · 폭별 15 · 전수 1 — **로컬 52/52 · Vercel 52/52 · GitHub Pages 52/52**.
- 측정 방식: 좌표로 눌러 보는 방식은 스크롤·가림에 흔들려 오탐이 많아(240개 중 105개), **DevTools 프로토콜의 `CSS.forcePseudoState`** 로 `:hover`·`:active` 를 강제하고 전이를 끈 뒤 최종 상태를 비교합니다. 폰에서는 `hover: none`·`pointer: coarse` 가 함께 켜진 문맥이라 v3.182 의 눌림 규칙이 실제로 적용되는 상태로 잽니다.
- 회귀(로컬): `test_v3183` 51/51 · `test_v3182` 69/69 · `test_v3181` 55/55 · `test_v3180` 54/54 · `test_v3179` 33/33 · `test_v3178` 64/64 · `test_v3177` 40/40 · `test_v3176` 30/30 · `test_v3173` 32/32 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30.
- ⚠️ 미통과 4건은 모두 이번 판과 무관한 환경·시각 의존입니다. `test_v3192` **B5** 는 이 순간 Open-Meteo 가 `429`(시간당 호출 한도)를 돌려줘 달력 요약이 「예보 없음 — 맑은 하늘 가정」으로 나와 실패(v3.194 회차와 같은 사유). `test_v3191` **E1** 은 해 진 뒤 저녁 시각 「낮」 깃발(`.flag`)이 없어 실패(시각 의존 · 이전 회차와 같음). `test_v3139` **C9** 는 시각 기준 카드 점수 검사 — 수정 전 v3.194 실서버에서도 같은 실패를 확인. `test_v3113` **B1·B2** 는 목성이 지금 지평선 위(7.0°)여서 「지평선 아래」 기대와 다름(시각 의존 · `test_v3113` C1 은 U+2212 를 읽게 고친 뒤 통과).
- 기대값을 옮긴 곳: `test_v3179`·`test_v3178`·`test_v3177` A3(캐시 문자열이 `'2026-12-17.N'` 인지만 보던 것을 **연·월·일·번호 비교**로 — 날짜를 넘긴 회차도 통과) · `test_v3183` A10·A11(맨 위 회차가 새 판으로 바뀌어, 그 판의 기록이 README·공지에 남아 있는지로 고정 해제).
- `sw.js` 캐시 **`2026-12-18.1`** · 앱 **`v3.184`** · 공지 재생성(**156개**) · 코드 커밋 **`2e64545`**(+문서 커밋).
- 실서버: Vercel·GitHub Pages 모두 **HTTP 200 + `v3.184` + `2026-12-18.1`**(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`·`/data-notices.js`·`/styles.css`) · 새 검사 실서버 52/52 쌍둥이 통과 · 여섯 파일 해시 두 서버 동일(`mobile 62b7f4b334` · `desktop fb36711e50` · `sw 5d717264d2` · `단일 7244952872` · `data-notices 95d4f2c42b` · `styles c588e99847`).
- 스크린샷 `screenshots/v3184/` — before(v3.183 실서버) ↔ after(v3.184): `before_press_notice_card_on` ↔ `after_press_notice_card_on`(공지 카드 누른 순간) · `before_press_glossary_row_on` ↔ `after_press_glossary_row_on` · `before_press_calendar_cell_on` ↔ `after_press_calendar_cell_on` · `before_hover_latest_notice_on` ↔ `after_hover_latest_notice_on`(테두리 픽셀 **105,90,59 → 162,136,82** — before 는 켜짐/꺼짐이 같았습니다) · `before_hover_kr_item_on` ↔ `after_hover_kr_item_on` · 화면 전체 `after_m390_*`·`after_d1280_*`. `screenshots/v3184_remote/`(`r_m390_notices`·`r_m390_glossary`·`r_m390_calendar`·`r_m390_today`·`r_d1280_sites`·`r_d1280_notices`·`r_d1280_today`·`r_d1280_lab`).

### 남긴 판단
- **높이·문구·수치는 그대로** — v3.182 가 맞춘 높이(찾기 32·번역 32·자세히 34·HUD 칩 30)도 건드리지 않았습니다.
- 켜진 탭·칩(29)과 다이얼(4)은 **일부러** 두었습니다 — 켜짐이 흔들리면 선택을 읽기 어렵고, 다이얼은 끄는 동안 손가락을 따라가는 것이 반응입니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-17 23시 야간 대규모 업데이트 (44.35) — 숫자는 한 자리에, 빈칸에는 이름을 — 행성 표 숫자 6칸 오른쪽 정렬 · 지평선 아래 「—」→「지평선↓」 · 관측 배지 폭 54 통일 · 도감 7장의 빈 별자리 「—」 삭제 — 「v3.183」

23시 야간 회차(실행 23:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.182 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **② 안내·정보 위계를 단순·명료하게(숫자·조건·동작은 정확히 유지)** 를 **표와 카드의 숫자가 서는 자리**에서 찾았습니다 — 눈에 걸린 것은 **칸마다 어긋난 숫자의 오른쪽 끝**과 **이름 없이 찍힌 「—」 여덟 자리**였습니다.

### ① 📊 「오늘 밤 행성」 표 — 값의 오른쪽 끝이 칸마다 3~14px 씩 어긋나던 것
- 실측(수정 전 v3.182 1280): 모든 칸이 왼쪽 정렬이라 같은 칸 안에서도 값의 오른쪽 끝이 **등급 463/466 · 고도 528/529/535 · 방위 603/617 · 시지름 691/698** 로 갈렸습니다. `+0.2` 와 `-2.3` 은 부호 폭이 달라 소수점이 줄을 서지 않았고, `9°` 와 `70°` 는 단위가 10px 넘게 어긋났습니다.
- → 표(≥561px)의 숫자 6칸(등급·고도·방위·시지름·출·남중·몰)과 머리글을 **오른쪽 정렬**. 수정 뒤 각 칸의 값 오른쪽 끝은 **487 · 595 · 670 · 761 · 841 · 922 · 1002** 로 칸마다 한 줄입니다(등급 칸 7개 모두 487). 글자 크기·색·값은 그대로입니다.
- 지금 시각의 고도·방위를 오른쪽으로 모은 것은, 표를 세로로 훑을 때 **단위 자리(°)와 분(″)·시각(분)이 한 줄로 서서** 읽히게 하기 위해서입니다.

### ② 🕳️ 지평선 아래 고도 — 「—」가 「값이 없음」으로 읽히던 두 행
- 실측(수정 전): 수성·금성의 고도 칸이 **「—」** 였습니다. 같은 앱의 좁은 화면 카드는 같은 상태를 **「지평선↓」** 로 적고 있어, 넓은 화면에서만 뜻을 알 수 없는 빈칸이 됐습니다.
- → 표도 **「지평선↓」**. 좁은 화면 카드와 같은 낱말로 맞췄습니다(같은 상태에는 같은 말). 방위 칸의 「—」는 그대로 — 지평선 아래에는 방위가 없습니다.

### ③ 🏷️ 관측 배지 — 폭이 54/42 로 달라 왼쪽만 맞던 칸
- 실측(수정 전): `어려움` **54px**, `새벽·낮음·좋음` **42px** 이 한 칸에 모여 있어 왼쪽 끝만 맞고 오른쪽은 들쭉날쭉했습니다.
- → 배지 **최소 폭 54px · 가운데 정렬**, 관측·찾기 머리글도 가운데로. 수정 뒤 일곱 배지 모두 **54px · 왼쪽 끝 1044** 로 같습니다.

### ④ 🏷️ 도감 24장 중 7장 — 별자리 자리에 이름 없이 찍히던 「—」
- 실측(수정 전 v3.182 실서버): 대표 카드 **24장 가운데 7장**(태양·달·수성·금성·화성·목성·토성)의 정보 줄 끝에 **이름 없는 「—」** 가 붙었습니다. 이 천체들은 하늘을 옮겨 다니거나(행성) 별자리에 속하지 않아(태양·달) 별자리 값이 비어 있는데, 빈칸을 「—」로 그려 **값이 빠진 것처럼** 보였습니다. 상세 창도 `Moon / 지구의 위성 · 위성 · —` 였습니다.
- → 값이 비면 **그 칸을 그리지 않습니다**. 수정 뒤 「—」가 남은 카드 **0/24**, 상세 창은 `Moon / 지구의 위성 · 위성` 으로 끝납니다.

### ⑤ ☁️ 구름 구간 범례 — 경계값을 두 번 말하던 네 칸
- 실측(수정 전): `맑음 0–25% · 조금 25–50% · 구름 많음 50–85% · 흐림 85% 이상` — 25·50·85 가 두 구간에 함께 적혀 **어느 쪽인지 알 수 없었습니다**(코드 판정은 ≤25 · ≤50 · ≤85 · 그 위).
- → 실제 판정과 같은 구간으로: **`맑음 25% 이하` · `조금 26–50%` · `구름 많음 51–85%` · `흐림 85% 초과`**. 달력 범례(`80+ / 60~79 / 40~59`)처럼 경계를 한 번만 말합니다.

### ⑥ 🔭 유성우 이름 — 「움브리드」 → 「우르시드」
- 12/22 작은곰자리 유성우의 괄호 표기가 **「움브리드」** 였습니다. 국제유성기구(IMO) 달력의 이름은 **Ursids** 이고 국내 표기는 **우르시드**입니다(ZHR 10 · 극대 12/23 07:00 KST — 카드의 날짜·시각·ZHR 은 그대로 맞습니다). 이름만 바로잡았습니다.

### ⑦ 🔍 전수 점검
- 수정 전 v3.182 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **28** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) · 방화벽 차단 **2**(강화 마니산 · 제주별빛누리공원 — 200 이지만 차단 안내면). 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑧ ✅ 검증·배포
- 새 검사 `tools/test_v3183.py` **51검사** — 판·소스 계약 14 · 1280 표 실측 8 · 폭별(360·390·402·768·1024·1280) 21 · 카드·범례 7 · 전수 1 — **로컬 51/51 · Vercel 51/51 · GitHub Pages 51/51**.
- 회귀(로컬): `test_v3182` 69/69 · `test_v3181` 55/55 · `test_v3180` 54/54 · `test_v3179` 33/33 · `test_v3178` 64/64 · `test_v3177` 40/40 · `test_v3176` 30/30 · `test_v3173` 32/32 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30.
- 기대값을 이번 판에 맞게 옮긴 곳(동작이 아니라 **표기가 바뀐 자리**): `test_v3171` A7·B6·D2(카드용 `pm/pd` 두 겹 표기 → 표·카드 모두 「지평선↓」) · `test_v3182` A14·A15 와 `test_v3181` A11·A12(맨 위 회차가 새 판으로 바뀌어, 그 판의 기록이 문서·공지에 남아 있는지로 고정 해제).
- `sw.js` 캐시 **`2026-12-17.7`** · 앱 **`v3.183`** · 공지 재생성(**155개**) · 코드 커밋 **`87de5f7`**.
- 실서버: Vercel·GitHub Pages 모두 **HTTP 200 + `v3.183` + `2026-12-17.7`**(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`·`/data-notices.js`·`/styles.css`) · 새 검사 실서버 51/51 쌍둥이 통과 · 여섯 파일 해시 두 서버 동일(`mobile 9a8150b9c1` · `desktop 3adad0ce40` · `sw 089b0f3522` · `단일 f13223d5e4` · `data-notices 41b0d5da1b` · `styles 933e1397ee`).
- 스크린샷 `screenshots/v3183/` — before ↔ after: `before_planetstable1280` ↔ `after_planetstable1280`(숫자 오른쪽 정렬·배지 54·「지평선↓」) · `before_catalog390_sun` ↔ `after_catalog390_sun`(빈 「—」 삭제) · `before_cloudpanel390` ↔ `after_cloudpanel390`(범례 구간) · `after_planetstable768` · `screenshots/v3183_remote/`(`r_planetstable1280`·`r_catalog390_sun`·`r_cloudpanel390`·`r_d1280_today`).
- ⚠️ 스크린샷의 구름 패널은 **예보를 받지 못한 상태**입니다 — 이 작업 환경에서 Open-Meteo 가 응답하지 않아(오늘 저녁까지는 되던 곳) 앱의 「기상 예보를 받지 못했어요 · 다시 시도」 화면이 찍혔습니다. 범례·구간 표기는 그 상태에서도 그대로 보여 before/after 비교에는 지장이 없습니다.

### 남긴 판단
- 숫자·조건·값은 한 곳도 바꾸지 않았습니다 — 정렬·폭·빈칸 표시만 손댔고, 같은 밤의 수치는 그대로입니다.
- 좁은 화면(≤560)의 행성 카드는 **손대지 않았습니다** — 라벨과 값이 붙어 있어(`고도 지평선↓`) 이미 오른쪽 정렬이 필요 없고, 폭을 건드리면 카드가 넘칩니다.
- 별자리 값이 빈 7장은 **칸을 지우는 쪽**을 골랐습니다. 행성의 별자리는 시각마다 바뀌어 계산하지 않고 있고, 「—」로 두면 값이 빠진 것으로 읽힙니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·2곳 응답 없음·2곳 방화벽 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-17 21시 야간 대규모 업데이트 (44.34) — 밤에, 손끝으로 — 손가락이 닿는 면적을 한 눈금으로: HUD 칩 25→30 · 찾기 28→32 · 번역 26→32 · 칩 38→40 · 24px 미만 조작 77→32 — 「v3.182」

21시 야간 회차(실행 21:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.181 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **① 카드·버튼 마감 ② 안내·버튼 문구의 정확함** 중에서, 손가락으로 누르는 것을 **높이·폭 하나씩 재어** 손봤습니다 — 화면마다 달랐던 같은 버튼의 높이와, 24px(손끝 최소선)에 못 미치던 조작이 대상이었습니다.

### ① 📡 라이브 하늘 HUD — 밤 야외에서 엄지로 누르는 상태 칩
- 실측(수정 전 390): `방위·고도·센서` 칩 **25px**, `딥스카이 OFF` 칩 **22px**, `시야 중앙` 천체 이름 버튼 **20px** — 장갑 낀 손이나 흔들리는 밤에 누르기 어려운 높이였습니다.
- → **30 · 30 · 24px**(`min-height`, 글자 크기는 그대로). HUD 줄은 `flex-wrap` 이고 아래 요소들의 위치는 JS 가 잰 `--live-hud-b` 를 쓰므로 겹침 없이 그대로 따라 올라갑니다(실측 겹침 0).
- 데스크톱 확대·찾기 버튼 **36 → 40px**(폰은 이미 44px — 그대로).

### ② 🎯 「라이브뷰에서 찾기」 28 → 32px — 하루에 가장 많이 누르는 버튼
- 실측(수정 전 390): 도감 카드 **24개**, 오늘 밤 카드 **10개** 모두 **28px**(폭 136px). 표 안(`#planetTable`)만 30px 로 따로였습니다.
- → 전부 **32px** 로 통일(표 안도 32). 카드 높이는 188/208 → **192/212** 로 4px 씩만 늘고, 카드 안 정보·글자는 그대로입니다.

### ③ 🌐 「번역」 26 → 32 · 공지 「자세히」 31 → 34
- 실측(수정 전 390): 소식 카드의 `🌐 번역` **26px × 30개**, 공지 153건의 `자세히 (n)` **31px × 115개** — 목록에서 반복해서 누르는 작은 알약인데 가장 낮았습니다.
- → **32px · 34px**. 누를 때 카드와 **같은 눌림 깊이**(`scale(.97)`, 0.12s)도 함께 넣었습니다 — 이 셋(찾기·번역·자세히)만 눌러도 반응이 없던 자리입니다.

### ④ 🏷️ 필터 칩 38 → 40px — 화면마다 달랐던 같은 칩
- 실측(수정 전): 도감·지도·일정·게시판·학습관·용어사전·소식 칩은 모두 **40px** 인데, 기록관(`rec-chip`·`rec-lucky`)과 공지(≤480 `nt-chip`)만 **38px** 이었습니다.
- → **40px** 로 통일(5 + 5개).

### ⑤ 📏 눈금·글자 크기·펼침 줄 — 24px 아래로 남아 있던 조작
- 별점 눈금(관측 기록) **24×17 → 24×24**(10개, 슬라이더 바로 아래)·글자 크기 버튼 **26 → 30**(3개)·기록관 Q&A 펼침 **23 → 29**(2개)·원리 펼침 줄 **20 → 26**(4곳)·「🗺️ 전국 관측 지수 지도」 **34 → 40**(나란한 「위경도 직접 입력」 40px 과 같은 높이).
- 실측: 390·1280 20화면에서 **24px 미만 조작 77 → 32**. 남은 32개는 문장 속 글자 링크(`Open-Meteo`·`대시보드`·`원리`, 13px)·지도 SVG 시·도 라벨(15개)·체크박스로, 문장/그림 안에 있어 키우면 글이 깨지거나 지도가 어긋나는 자리입니다(그대로 둔 이유를 여기 남깁니다).

### ⑥ 🔍 전수 점검
- 수정 전 v3.181 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **문제 묶음 0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **28** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대) · 방화벽 차단 **2**(강화 마니산 · 제주별빛누리공원 — 200 이지만 차단 안내면). 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드 「공유 게시판을 열었습니다 — 이렇게 쓰면 좋아요」)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3182.py` **69검사** — 판·소스 계약 18 · 390 실측 17 · 폭별(360·390·402·768·1024·1280) 30 · 누름 피드백 3 · 전수 1 — **로컬 69/69 · Vercel 69/69 · GitHub Pages 69/69**.
- 회귀(로컬): `test_v3181` 55/55 · `test_v3180` 54/54 · `test_v3179` 33/33 · `test_v3178` 64/64 · `test_v3177` 40/40 · `test_v3176` 30/30 · `test_v3173` 32/32 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3150` 107/107 · `audit_v3152` 문제 묶음 0 · `audit_flows_1213` 30/30. 이번 판에서 바꾼 자리를 직접 재는 검사(v3170 시간대 칸 · v3171 행성표 · v3173 「지금은 낮」 칩 · v3176~v3178 라이브·관측지 줄)를 먼저 돌렸습니다.
- `test_v3173` C3 한 곳은 기대값을 고쳤습니다 — 「HUD 칩 높이 25px 안팎」을 **30px** 으로(이번 판에서 HUD 칩을 30px 로 키웠으므로 「지금은 낮」 칩도 같은 `.live-chip`). 나머지 31검사는 그대로 통과입니다.
- `sw.js` 캐시 **`2026-12-17.6`** · 앱 **`v3.182`** · 공지 재생성(154개) · 커밋 **`c1651e5`**(+문서 커밋).
- 실서버: Vercel·GitHub Pages 모두 **HTTP 200 + `v3.182` + `2026-12-17.6`**(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`·`/data-notices.js`·`/styles.css`) · **새 검사 실서버 69/69 쌍둥이 통과**(두 주소 모두) · 일곱 파일 해시 두 서버가 같습니다(`1a3de19675`·`58ca58846a`·`09476177eb`·`f904316b55`·`b3fc627245`·`9d83d34310`·`280eafe274`).
- 스크린샷 `screenshots/v3182/` — before ↔ after: `before_live390` ↔ `after_live390`(HUD 칩 25→30 · 확대 버튼) · `before_catalog390_card` ↔ `after_catalog390_card`(찾기 28→32) · `before_notices390` ↔ `after_notices390`(자세히 31→34) · `before_records390` ↔ `after_records390` · `before_news390` ↔ `after_news390` · `before_plan390` ↔ `after_plan390` · `before_today390_hours` ↔ `after_today390_hours` · `after_notices390_press`(눌림) · `screenshots/v3182_remote/`(실서버 `r_*`).

### 남긴 판단
- **글자 크기·색·정보량은 한 곳도 줄이지 않았습니다** — 높이만 손댔고, 수치·조건·동작 문구는 그대로입니다.
- 문장 속 글자 링크(13px)는 키우지 않고 **눌림 영역만 위아래 5px 넓혔습니다**(`padding`+음수 `margin`) — 줄바꿈·줄 높이가 그대로라 글이 흐트러지지 않습니다.
- 44px 까지 올리지 않은 이유: 목록 안에서 반복되는 알약(찾기·번역·자세히)을 44px 로 키우면 도감 24장·공지 115줄이 한 화면에 덜 들어와, **훑어보는 흐름**이 나빠집니다. 손끝 최소선(24)을 확실히 넘기고, 주 동작(플랜 복사·카드 저장 44)은 이미 44px 입니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·1곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-17 19시 야간 대규모 업데이트 (44.33) — 칸은 고르게, 표시는 한 번만 — 학습관 네 칸 같은 폭 · 실험실 2×2 · 용어사전 「＋」 하나 — 「v3.181」

19시 야간 회차(실행 19:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.180 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗해 이번에는 남현님 요청 **① 디자인·UI를 조금씩 더 세련되게(카드/버튼 마감 · 정돈된 시각 위계)** 를 **20화면의 줄바꿈 목록 폭과 표시(마커)를 하나씩 재어** 손봤습니다. 눈에 걸린 것은 **끝이 비뚤어진 칸 세 곳**과 **한 줄에 같은 표시가 두 번 찍히던 한 곳**이었습니다.

### ① 📘 학습관 탭 네 칸 — 네 줄의 끝이 32~39px 씩 어긋나던 것
- 실측(수정 전 390): 네 탭이 **각자 글자 폭만큼**이라 폭이 [236 · 262 · 226 · 223] 이었고, 오른쪽 끝이 **250 · 276 · 240 · 237** 로 39px 까지 어긋났습니다. 마지막 줄 오른쪽은 **139px** 가 비어 있었습니다. 1280 에서는 셋이 한 줄, 넷째가 다음 줄에 혼자였습니다(폭 960 중 724만 참).
- → 같은 폭 칸(격자)으로: **폰 1열 362×4 · 태블릿(768) 2×2 359×4 · (1024) 2×2 347×4 · 1280 한 줄 234×4**. 넓은 화면에서는 좌우 여백만 13px·아이콘 간격 8px 로 조금 줄여 **네 제목이 모두 한 줄**에 들어갑니다(실측 1280 제목 1줄 × 4). 글자 크기·색·문구는 그대로입니다.

### ② 🧪 실험실 탭 네 칸 — 셋 + 하나로 떨어지던 마지막 칩
- 실측(수정 전 390): 네 칩 폭의 합이 **406px** 로 줄 폭 362px 을 넘어 「별 점상 노출 · 원망원 경각 · 등급·거리」 세 개가 첫 줄, **「시야 시뮬레이터」만 둘째 줄에 홀로** 남았습니다(폭 89 · 96 · 99 · 122 로 제각각).
- → 좁은 화면(520px 이하)에서만 **2×2 같은 폭 179×4**. 768 이상 데스크톱은 예전처럼 한 줄입니다.

### ③ 🔤 용어사전 89행 — 한 줄에 「＋」가 두 번, 두 줄 제목에서는 사이에 떠 있던 표시
- 실측(수정 전): 89행 모두 `summary::before`(왼쪽 강조 ＋)와 `summary::after`(오른쪽 흐린 +)가 **함께** 찍혀 표시가 두 번이었습니다. 제목이 두 줄인 행은 ＋가 **행 높이 가운데**(62px 행에서 29.8px)에 떠 첫 줄과 어긋났습니다.
- → 표시는 **왼쪽 하나**만(`::after` 없앰) · ＋·제목·분류 이름을 **첫 줄 기준선**에 맞춤(`align-items: baseline`).
- 오른쪽 「+」가 쓰던 자리가 비면서 **제목이 쓸 수 있는 폭이 늘어**, 두 줄로 접히던 행이 **390 11 → 6 · 320 50 → 38 · 768 20 → 10** 으로 줄었습니다(제목·설명·분류 글자는 한 글자도 바꾸지 않았습니다).

### ④ ✨ 학습관 활성 탭 — 허브 탭과 다른 결이던 「지금 고른 칸」
- 실측: `.hub-tab.is-active` 는 inset 하이라이트 + 은은한 빛(box-shadow)이 있는데 `.learn-tab.is-active` 는 배경색만이라, 두 탭 줄의 선택 표시가 서로 다른 깊이였습니다.
- → 학습관 활성 탭에 허브 탭과 **같은 값**의 inset 하이라이트 + 빛을(레드라이트는 붉은 빛으로) — 비활성 탭은 그림자 없음(실측 `none`).

### ⑤ ✍️ 「은(는)·을(를)」 괄호 조사 다섯 문구 → 받침에 맞는 한 글자
- 사이트는 이미 `josa()` 로 「오리온자리는 · 오리온은」을 골라 쓰는데, 즐겨찾기·라이브 즐겨찾기·전체 도감·개발자 창의 안내 **다섯 문구**만 괄호 표기로 남아 있었습니다.
- → `⭐ 플레이아데스를 즐겨찾기에 담았습니다` · `M42는 저장된 좌표가 없어 …` · `이 댓글을 지울까요?` 처럼 한 글자로. 한글이 아닌 이름은 예전처럼 「은(는)」으로 물러납니다.

### ⑥ 🔍 전수 점검
- 수정 전 v3.180 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬 `audit_v3152` **문제 묶음 0** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **29** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **3**(합천 황매산 · 김해천문대 · 부산시민천문대). 합천 황매산은 지난 회차에 200 이었는데 이번에는 20초 시간 초과였습니다 — 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드 「공유 게시판을 열었습니다 — 이렇게 쓰면 좋아요」)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3181.py` **55검사** — 판·소스 계약 15(격자·기준선 규칙·단일 파일판·괄호 조사) · 390 실측 10(칸 폭·줄 배치·제목 줄 수·오른쪽 끝·용어사전 표시·두 줄 행) · 폭별 360·390·402·768·1024·1280 25 · 활성 탭 깊이 3 · 전수 1 — **로컬 55/55 · Vercel 55/55 · GitHub Pages 55/55**.
- 회귀: `test_v3180` 54/54 · `test_v3179` 33/33 · `test_v3178` 64/64 · `test_v3177` 40/40 · `test_v3176` 30/30 · `test_v3175` 37/37 · `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 22/22 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30.
- ⚠️ `test_v3139` **73/74** — E9 만 실패(D-Day 「동지 05:50」 카드 29점 ↔ 그 밤 05시 달력 칸 56점). **이번 판과 무관한 기존 문제**(달 표시 기준 「지금」↔그 밤 22:00)로, 사용자 결정 대기라 그대로 두었습니다.
- `sw.js` 캐시 **`2026-12-17.5`** · 앱 **`v3.181`** · 공지 재생성(**153개**) · 커밋 **`7ad6188`**.
- 실서버: Vercel·GitHub Pages 모두 **HTTP 200 + `v3.181` + `2026-12-17.5`**(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`·`/data-notices.js`·`/styles.css`) · 해시 세 곳 동일(`mobile 6e9bc0df4d` · `desktop 1aa9b41b45` · `sw 28d626ee2f` · `단일 51600f5c87` · `data-notices a3ef2227a5` · `styles 4a6ab42339`).
- 스크린샷 `screenshots/v3181/` — before ↔ after: `before_m390_learn` ↔ `m390_learn`(네 줄 제각각 → 같은 폭) · `before_d1280_learn` ↔ `d1280_learn`(3+1 → 한 줄 네 칸) · `before_m390_lab` ↔ `m390_lab`(3+1 → 2×2) · `before_m390_gloss_rows` ↔ `m390_gloss_rows`(＋ 두 개 → 하나) · `screenshots/v3181_remote/`(실서버 `r_*`).

### 남긴 판단
- 칸 폭만 고르게 하고 **글자 크기·색·문구·정보량은 한 곳도 줄이지 않았습니다** — 학습관 4탭·실험실 4탭·용어 89개·분류 이름 그대로입니다.
- 데스크톱에서 4열로 놓는 기준은 **1280 실측에서 네 제목이 한 줄에 들어가는 폭(칸 234px)** 입니다. 창이 좁아 제목이 두 줄이 되어도 아이콘·제목이 위에 맞춰져 카드가 흐트러지지 않게 `flex-start` 로 두었습니다.
- 용어사전은 표시를 **왼쪽 하나로 줄이는 쪽**을 골랐습니다 — 왼쪽 ＋는 펼침 상태를 색으로 알려 주고, 오른쪽 +는 같은 뜻을 한 번 더 말하고 있었습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 「오늘 밤」 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 명소 2곳 404·3곳 응답 없음 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-17 17시 야간 대규모 업데이트 (44.32) — 첫 문단이 한 번에 읽히게 — 소개 문단 18곳 다듬기 · 줄 고르게 · 폰 지도 범례 3+2 — 「v3.180」

17시 야간 회차(실행 17:05~). **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 수정 전 v3.179 실서버 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 을 확인했습니다. 겉이 깨끗하고 지난 회차들이 대비·잘림을 다뤘으므로, 이번에는 남현님이 요청한 **① 디자인·UI 세련화(여백·타이포그래피) ② 안내 문구 단순화** 를 화면에서 재어 손봤습니다 — **20화면 소개 문단 39개를 한 줄씩 재어**, 마지막 줄에 낱말 한두 개만 남는 자리(외톨이 줄)와 긴 문단을 찾았습니다.

### ① ✂️ 소개 문단 18곳 — 같은 말을 두 번 하던 곳을 덜어 13.7% 짧게
- 실측(수정 전 390·1280): 화면마다 첫 문단(`.section-sub`·`.hero-sub`·`.cat-panel-lead`)이 **3,262자 · 107줄 · 2,698px** 이었고, 그중 **14곳**이 마지막 줄에 낱말 한두 개만 남겼습니다(가장 심한 곳 **9%** — 1280에서 마지막 줄이 폭의 9%만 찼습니다).
- 가장 길던 세 곳: 우주 기록 **137자 → 5줄**, 내가 찍은 하늘 **121자 → 5줄**, 자료 허브 **117자 → 4줄**. 「카드를 누르면 …가 열립니다」처럼 화면에 이미 보이는 동작을 다시 설명하던 문장과, 바로 옆 탭에 있는 항목(천문학사)을 다시 나열하던 곳을 덜었습니다.
- → **2,814자 · 90줄 · 2,266px** (−448자 · −13.7% · −17줄 · **−432px**). 숫자·조건·동작은 그대로 남겼습니다 — 13만 5천 종(대표 52 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88) · 34곳 · 89개 · 100문항 · 실험실 3종 · 10분 · 33~38°N · KST · **Bortle은 추정값** · 「보기·검색은 로그인 없이, 올리기는 이메일 로그인 후」.
- 예(390): 내가 찍은 하늘 5줄 → 3줄(−49px) · 우주 기록 5줄 → 3줄(−49px) · 공유 게시판 4줄 → 3줄(−25px) · 우주 소식 4줄 → 3줄(−25px) · 실험실 4줄 → 3줄(−23px) · 관측 명소 3줄 → 2줄(−25px) · 용어사전 3줄 → 2줄(−25px). 1280에서는 우주 기록 4줄 → 2줄(−51px), 사용 설명서·마이페이지 3줄 → 2줄(−28px).
- 목록 사이 구분자를 문장 안에서 `·` 에서 쉼표로 바꿨습니다(「은하수, 별, 행성, 달」). `·` 는 줄이 바뀔 때 **줄 첫 글자로 떨어지는 자리**가 생겼기 때문입니다(390 실측 5곳 → 0곳).

### ② 📐 줄 고르게 — 외톨이 줄 14곳 → 0곳
- 문단(`.section-sub`·`.hero-sub`·`.cat-panel-lead`·첫 방문 안내 문장)에 `text-wrap: balance` — 두 줄이면 반씩, 세 줄이면 셋이 고르게 나눕니다(긴 문단은 브라우저가 6줄까지만 고르게 하고 그 뒤는 기본 줄바꿈).
- 제목(`h1`·`h2`)에는 `text-wrap: pretty` — 줄 수는 그대로 두고 마지막 줄만 고릅니다. 제목에 `balance` 를 쓰면 큰 글자에서 첫 줄이 「대한민국 어디서든, 오늘」처럼 어색하게 끊기는 자리가 있어 제목만 `pretty` 로 나눴습니다.
- 실측(수정 뒤): **360·390·402·768·1024·1280 여섯 폭 × 20화면**에서 외톨이 줄 **0곳** · `·` 로 시작하는 줄 **0곳**. 브라우저가 이 속성을 모르면 그 줄만 무시하고 예전처럼 줄을 바꿉니다.

### ③ 🗺️ 폰 지도 범례 — 4+1 로 떨어지던 마지막 한 칸
- 실측(수정 전 390): 「~39 어려움 · 40~59 보통 · 60~79 양호 · 80+ 최상」 네 칸이 285px 를 채우고, 다섯째 「정보 없음」(59px)이 들어갈 자리가 50px 뿐이라 **둘째 줄에 홀로** 남았습니다.
- → 430px 이하에서만 3열 격자(3+2)로 — **폭 28/104/181 · 28/104**, 두 줄이 고르게. 768·1024·1280 은 예전처럼 한 줄(실측 1줄).

### ④ 🔍 전수 점검
- 수정 전 v3.179 실서버 20화면 × 5기기 **문제 묶음 0** → 수정 뒤 로컬·Vercel `audit_v3152` **문제 묶음 0** · `audit_flows_1213` 로컬·Vercel **30/30**.
- 관측 명소 34곳 URL(오늘 실측): 정상 **30** · 404 **2**(영양 반딧불이천문대 · 영천 보현산천문과학관) · 응답 없음 **2**(김해천문대 · 부산시민천문대). 지난 회차에 방화벽으로 막히던 **강화 마니산·제주별빛누리공원이 이번에는 200** 으로 열렸습니다. 404 두 곳은 주소가 바뀌었다는 근거가 없어 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**(posts·photos·comments). 공개 글 1(시드 「공유 게시판을 열었습니다 — 이렇게 쓰면 좋아요」)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3180.py` **54검사** — 판·소스 계약 12(문구 계약·단일 파일판 포함) · 390 실측 10(글자 합·높이 합·줄 수·외톨이·`·` 줄머리·화면별 줄 수·범례) · 폭별 360·402·768·1280 20 · 범례 4 · 전수 1 — **로컬 54/54 · Vercel 54/54 · GitHub Pages 54/54**.
- 회귀: `test_v3179` 33/33 · `test_v3178` 64/64 · `test_v3177` 40/40 · `test_v3176` 30/30 · `test_v3175` 37/37 · `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 22/22 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30. (v3178·v3179 검사의 README·공지 「맨 위 회차」 고정만 판 고정 해제로 바꿨습니다.)
- ⚠️ `test_v3139` **73/74** — E9 만 실패: D-Day 「동지 05:50」 카드 29점 ↔ 그 밤 05시 달력 칸 56점. **이번 판과 무관한 기존 문제**(달 표시 기준 「지금」↔그 밤 22:00)로, 낮 시간대에는 `test_v3138` 이 **53/53** 으로 통과합니다. 사용자 결정 대기라 그대로 두었습니다.
- `sw.js` 캐시 **`2026-12-17.4`** · 앱 **`v3.180`** · 공지 재생성(**152개**) · 커밋 **`448713c`**.
- 실서버: Vercel·GitHub Pages 모두 **HTTP 200 + `v3.180` + `2026-12-17.4`**(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`·`/data-notices.js`·`/styles.css`) · 해시 두 서버·로컬 동일(`mobile 98a0d31bc9` · `desktop 132d577ef1` · `sw a6693ee24f` · `단일 166c4cd882` · `data-notices 27ad9dada4` · `styles 8a5f6e4f56`).
- 스크린샷 `screenshots/v3180/` — before ↔ after: `before_m390_mysky`(5줄) ↔ `m390_mysky`(3줄) · `before_d1280_records`(4줄) ↔ `d1280_records`(2줄) · `sites`(범례 3+2) · `board` · `news` · `manual` · `mypage` · `guide` · `screenshots/v3180_remote/`(실서버 `r_*` 8장).

### 남긴 판단
- 문구는 **설명만 덜고 수치·조건·동작은 한 곳도 줄이지 않았습니다** — 「Bortle은 추정값」, 「시각은 KST」, 「로그인 없이 보기 / 이메일 로그인 후 올리기」, 「욕설·광고·개인정보(주소·전화번호) 금지」는 그대로입니다.
- 제목에 `balance` 를 쓰지 않은 것은, 큰 글자에서 첫 줄이 어색하게 끊기는 자리가 실제로 생겼기 때문입니다(제목은 `pretty`).
- 본문 전체(카드 안 설명·버튼 이름)는 건드리지 않았습니다 — 이번 회차는 **화면 첫 문단과 그 줄바꿈**으로 범위를 좁혔습니다.
- 함께 살폈지만 그대로 둔 것: 새벽 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 관측 명소 6곳 404·방화벽 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-17 12시 낮 정기 점검 (44.31) — 작은 글자가 배경에 묻히던 다섯 자리 (WCAG AA 4.5:1 미달) — 「v3.179」

12시 낮 정기 회차(실행 12:05~). **20개 화면 × 5기기**(360·390·768·1024·1280) 실브라우저 — 수정 전 v3.178 실서버부터 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)** · 핵심 흐름 `audit_flows_1213` **30/30** 이었습니다. 겉은 깨끗해 이번에는 **글자와 실제 배경 픽셀의 대비**를 화면 픽셀로 재어, WCAG AA(작은 글자 4.5:1)에 모자란 자리를 찾았습니다.

### ① 🌙 「오늘」 달 위상 칸 — 날짜가 3.85:1
- 실측(수정 전 v3.178): 달 위상 14일 띠의 「오늘」 칸(강조 배경 `--accent-soft`) 위에서 날짜(`.ms-date` #7c88a3 · 10.6px)가 **3.85:1**, 레드라이트에서 **4.04:1** · 달%(4.44:1)로 AA 아래였습니다.
- → 오늘 칸의 날짜와 달%를 `var(--accent)` 로: 일반 **9.74:1** · 레드라이트 **5.26:1**. 다른 날짜는 그대로 `--faint`(5.24:1)라 위계는 그대로입니다.

### ② 📘 학습관 활성 탭 설명 — 4.34:1
- 「초등 · 중등 · 고등 · 대학 심화」가 활성 탭의 강조 배경 위에서 `--faint`(#7c88a3)로 **4.34:1** 이었습니다.
- → `.learn-tab.is-active small { color: var(--muted) }` — 일반 **6.31:1** · 레드라이트 **5.18:1**. 비활성 탭 설명은 그대로 `--faint`(5.38:1).

### ③ 📅 밤하늘 달력 칸 글자 — 농도 높은 칸(t3·t4) 위에서 3.58 · 2.90 · 3.90
- 실측(레드라이트): 양호(t3) 칸의 날짜(`.skc-d`)와 달 뜨고 짐 시각(`.skc-pct`)이 **3.58:1**, 최상(t4) 칸은 **2.90:1**. 일반 모드의 t4 칸도 날짜 3.90 · 달% 4.13 이었습니다(이 달 서울에는 t4 칸이 없어 같은 칸을 t4 로 바꿔 실측).
- → t4 일반 **#a8eadc**(7.02:1) · 레드라이트 t4 **#ffd0b6**(6.94:1) · 레드라이트 t3 **#f5b092**(6.61:1). 점수 숫자(`--skc-fg`)보다는 조금 낮춰 위계를 지켰습니다.
- `.skc-pct.is-none` 의 `opacity: .9` 가 글자를 배경과 섞어 일반 t3 칸에서 4.88 → **4.27:1** 로 내리던 것 → `opacity: 1`(4.88:1).

### ④ 🔴 레드라이트 라이브 화각 값 · 조작 닫기 버튼 — 예전 팔레트가 남은 두 자리
- `body.red .live-fov-val, .live-help` 이 옛 빨강 `#a94c37` 로 **3.68:1** → 다른 보조 글자와 같은 `var(--faint)`(#c96b45) **5.54:1**.
- 데스크톱 `body.red .lc-close`(「✕ 조작 닫기」)가 옛 `--muted` `#b05540` 로 **3.67:1** → `var(--muted)`(#d0734c) **5.43:1**.

### ⑥ 🔍 전수 점검
- 관측 명소 34곳 URL: 정상 **28** · 방화벽 차단 3(영양 반딧불이·영천 보현산=404 · 제주별빛누리공원) · 확인 불가 3(강화 마니산=오류 안내로 넘김 · 김해천문대 · 부산시민천문대 응답 없음) — **직전 회차와 같은 사이트**로 주소를 바꿀 근거가 없습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.
- 수정 전 v3.178 실서버 `audit_flows_1213` 30/30 · 20화면 × 5기기 문제 묶음 0. 수정 뒤 로컬·Vercel `audit_v3152` **문제 묶음 0** · `audit_flows_1213` **30/30**. 390·1280 일반·레드라이트 20화면 픽셀 대비 재측정 — 남은 AA 미달 0.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3179.py` **33검사** — 판·소스 계약 12 · 390 일반 픽셀 대비 9 · 390 레드라이트 8 · 1280 데스크톱 3 · 전수 1. **로컬 33/33 · Vercel 33/33 · GitHub Pages 33/33**.
- 회귀: `test_v3178` 64/64(판 표기를 「v3.178 이상」으로 고정 해제) · `test_v3177` 40/40 · `test_v3176` 30/30 · `test_v3175` 37/37 · `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 22/22 · `test_v3150` 107/107 · `audit_v3152` 문제 0 · `audit_flows_1213` 30/30.
- ⚠️ **`test_v3138` · `test_v3139` — 이번 판과 무관한 기존 문제**(새벽의 「오늘 밤」 카드 ↔ 달력 1~3점 차이, 달 표시 기준이 「지금」↔그 밤 22:00) — 사용자 결정을 기다리는 중이라 그대로 두었습니다.
- `sw.js` 캐시 **`2026-12-17.3`** · 앱 **`v3.179`** · 공지 재생성 · 커밋 **`8ace0c5`**(제품·검사·README·공지·단일 파일판). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.179` + `2026-12-17.3`** 실서버 확인(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`·`/data-notices.js`) · `data-notices.js` 해시 세 곳 동일(`5567a4555c`).
- 스크린샷 `screenshots/v3179/` — `m390_moonstrip_today` · `m390_learn_tabs_active` · `m390_calendar_red_t3` · `m390_live_red_fov` · `d1280_live_red_close` · `screenshots/v3179_remote/`(실서버).

### 남긴 판단
- `--faint` 자체(#7c88a3)를 올리지 않고 **강조 배경 위의 드문 자리와 레드라이트 예전 값만** 고쳤습니다 — 일반 모드의 글자 위계(`test_v3165` B0: `--faint #7c88a3` · `--muted #9aa6c0`)를 그대로 지키기 위해서입니다.
- 달력 t4 칸 색은 **점수 숫자(`--skc-fg`)보다 한 단계 낮춘** 색으로 정해, 날짜·달%가 점수보다 튀지 않게 했습니다.
- 함께 살폈지만 고치지 않은 것: 새벽 카드 ↔ 달력 1~3점 차이(사용자 결정 대기) · 관측 명소 6곳의 404·방화벽 · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-17 02시 야간 대규모 업데이트 (44.30) — 📍 폰에서 관측지 이름이 잘리던 것 · 🔤 좁은 칸의 안내 문구 · 🗺️ 범례 「정보 없음」 대비 · 🇰🇷 이름 뒤 조사 — 「v3.178」

02시 야간 회차. **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 · 라이브 토스트/카드 겹침 0 (문제 묶음 0)** 으로 겉은 이상이 없었습니다. 그래서 이번에는 **선택 상자·입력칸 안의 글자 폭**을 글꼴 계산값으로 재어, 좁은 화면에서 잘려 읽히지 않는 곳을 찾았습니다.

### ① 📍 「시·군·구」 선택 상자 — 폰에서 34곳 명소 이름이 거의 다 잘리던 것

- 실측(수정 전 v3.177): 시·군·구 상자가 **360에서 149px · 390에서 164px** 인데 「내 위치」 버튼과 반 칸씩 나눠 쓰고 있었습니다. 글자 자리는 **95px / 110px** 뿐이라 —
  - 「동대문구 · Bortle 8」 128px · 「세종특별자치시 · Bortle 6」 176px · 가장 긴 「서산 류방택천문기상과학관」 **196px** 이 들어가지 못했습니다.
  - 시·도 17그룹의 옵션 **281개 중 360에서 255개(91% · 서울 25/26 · 경기 32/32 · 명소 31/35) · 390에서 253개(90%)**가 상자 안에서 잘렸고, 안내 문구 「서울 시·군·구 선택」(128px)도 「서울 시·군·구 선」으로 끊겼습니다.
- → 폰에서는 **시·도 · 시·군·구 · 「내 위치」가 각각 제 줄을 다 쓰게** 바꿨습니다(layout-mobile.css). 글자 자리 **360 248px · 390 278px · 402 290px** → **281개 옵션 잘림 0**, 안내 문구도 그대로 보입니다.
  - 「내 위치」는 시·도와 나눠 쓰면 「내 위치 · 자동」(135px) 때문에 가장 긴 시·도 이름(144px)이 또 잘려서, **시·군·구 아래 한 줄짜리 보조 버튼**으로 내렸습니다(높이 44px 그대로).
- 단일 파일판(`패럴랙스지도.html`)은 `data-layout` 이 없어 폰에서도 한 줄로 눌려 시·군·구가 159px 이었습니다 → `data-single` 560px 이하에서 같은 순서로(390 실측 **328px**, 34곳 이름 잘림 0).
- 데스크톱 1280도 **시·군·구 229 → 270px**(글자 자리 175 → 214px)로 늘려 잘리던 명소 3곳을 없앴고, 「내 위치 · 자동」이 켜져 시·도 칸이 눌릴 때(185 → 202px)도 「전남광주통합특별시」가 들어갑니다. 1151~1279px 창은 3줄 배치로(시·도·시·군·구가 반 폭이던 자리가 391~415px).

### ② 🔤 좁은 칸의 안내 문구 — 잘리던 세 곳

- 「서울 시·군·구 선택」 → **「시·군·구 선택」**(92px — 바로 위에 고른 도가 보입니다) · 「🏕️ 전국 관측 명소 (34곳)」 → **「🏕️ 관측 명소」**(92px) · 「명소를 고르세요」 → **「관측 명소 34곳에서 고르기」**.
- 「내가 찍은 하늘」 검색칸 안내 「관측 대상 · 촬영지 · 제목으로 찾기」(240px)가 390에서 192px 칸에 잘려 「제목으…」로 끝나던 것 → **「촬영지 · 제목으로 찾기」**(160px).
- 학습관 검색칸 안내 「예: 연주시차, 적색편이, v = H₀d, 흑점」(256px)이 360에서 「…, 흑」으로 잘리던 것 → **「예: 연주시차, v = H₀d, 흑점」**(184px). 수식으로도 찾는다는 점은 그대로 남겼습니다.

### ③ 🗺️ 지도 범례 「정보 없음」 — 작은 글자 기준(4.5:1)에 모자라던 것

- 실측 **3.37:1**(#5b6474 · 10.9px) → **#7f8899 = 5.64:1**. 레드라이트에서 같은 자리도 **3.2:1 → #b3775f 5.66:1** 로 올렸습니다(붉은 계열 안에서 「어려움」보다 어두운 순서는 그대로).

### ④ 🇰🇷 이름 뒤 조사 — 「서산 류방택천문기상과학관로 관측지를 바꿨습니다」

- 「로/으로」를 늘 「로」로 붙이고 있었습니다 → 마지막 한글 글자의 받침으로 고릅니다(받침 없음·ㄹ → 「로」, 그 밖 → 「으로」). 「…과학관으로」 · 「김해천문대로」 · 끝이 괄호여도 마지막 한글 글자로 판단합니다.

### ⑥ 🔍 전수 점검

- 수정 전 v3.177 실서버 **20화면 × 5기기 문제 묶음 0** · 수정 뒤 로컬·Vercel **0**(`audit_v3152`).
- 관측 명소 34곳 URL: 정상 **28** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 확인 불가 4(영양 반딧불이 404 · 영천 보현산 404 · 김해천문대 응답 없음 · 부산시민천문대 TLS) — **직전 회차와 같은 곳**이고, 영천은 KASI 안내도 같은 주소라 바꿀 근거가 없습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ⑦ ✅ 검증·배포

- 새 검사 `tools/test_v3178.py` **64검사** — 판·소스 계약 13 · 📍 선택 상자 10(360·390·402 → 281옵션 잘림 0 · 1280 · 단일 파일판) · 배치 9 · 안내 문구 9 · 범례 대비 3 · 전수 1. **로컬 64/64 · Vercel 64/64 · GitHub Pages 64/64**.
- 회귀: `test_v3177` 40/40(판 표기를 「v3.177 이상」으로 고정 해제) · `test_v3176` 30/30 · `test_v3175` 37/37 · `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 22/22(레드라이트 대비 실패 143/4,671 ≤ 150) · `test_v3150` 107/107 · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` 30/30.
- ⚠️ **`test_v3138` 52/53 · `test_v3139` 71/74 — 이번 판과 무관한 기존 문제**: 「오늘 밤 카드 ↔ 달력 칸」이 새벽(측정 03:0x)에 1~3점 다르고(D1), 카드가 시각을 골라도 밤 지수와 같은 값으로 남는 것(C9), D-Day 동지 카드가 그 밤 05시 칸과 다른 것(E9)입니다. **수정 전 v3.177 실서버에서도 같은 값으로 똑같이 실패**해 이번 판이 만든 것이 아님을 확인했습니다. 원인이 달 표시 기준(지금 ↔ 그 밤 22:00)이라 사용자 결정 없이 손대지 않고 **다음 회차 후보**로 남겼습니다.
- `sw.js` 캐시 **`2026-12-17.2`** · 앱 **`v3.178`** · 공지 재생성(**150개**) · 커밋 **`32ef77e`**·**`33713d2`**(제품·검사·README·공지·단일 파일판). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.178` + `2026-12-17.2`** 실서버 확인.
- 스크린샷 — 수정 전·후 비교: `screenshots/v3178/before_390_picker_panel`(「서산 류방택천문」에서 끊김) ↔ `after_390_picker_panel`(전체 이름) · `before_360_picker_panel` ↔ `after_360_picker_panel` · `before_1280_picker_panel` ↔ `after_1280_picker_panel` · `before_390_mysky_search` ↔ `after_390_mysky_search` · `before_360_learn_search`(「, 흑」) ↔ `after_360_learn_search` · `before_390_legend_normal` ↔ `after_390_legend_normal` · `m390_legend_red` · `m390_picker_open` · `screenshots/v3178_remote/`(실서버).

### 남긴 판단

- 「내 위치」를 시·도와 같은 줄에 두면 「내 위치 · 자동」이 켜졌을 때 가장 긴 시·도 이름이 다시 잘립니다. 그래서 글자를 줄이거나(「자동」 등) 시·도 이름을 줄이는 대신 **버튼을 한 줄 내렸습니다** — 360에서도 계산이 맞고, v3.100의 「내 위치 · 자동」 표기도 그대로입니다.
- 데스크톱 1280은 다섯 칸이 한 줄이라 시·군·구를 넓히면 다른 칸이 좁아집니다. 날짜(176 → 157px)·시각(220 → 148px)에서 자리를 가져왔고, 1151~1279px는 이미 3줄이던 배치를 그대로 씁니다.
- 「🏕️ 전국 관측 명소 (34곳)」을 「🏕️ 관측 명소」로 줄인 것은 시·도 칸이 반 폭이 되는 자리에서 174px이 들어가지 않기 때문입니다 — 곳수는 시·군·구 안내 「관측 명소 34곳에서 고르기」에 남겼습니다.
- 함께 살폈지만 고치지 않은 것: 접은 요약 줄(「📍 서산 류방택천문기상…」)은 한 줄 설계라 긴 이름이 말줄임으로 끝납니다(바로 아래 「오늘 밤 카드」 머리에 전체 이름이 나옵니다) · 시드 글·시험 사진(관리자 결정 대기) · 관측 명소 6곳의 404·방화벽(바꿀 근거 없음).

## 2026-12-17 00시 야간 대규모 업데이트 (44.29) — 🔴 레드라이트에 남아 있던 초록(민트) · 🎯 「가장 좋은 관측 시간」이 같은 점수 구간에서 끊기던 것 — 「v3.177」

00시 야간 회차. **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 · 라이브 토스트/카드 겹침 0 (문제 묶음 0)** 으로 겉은 이상이 없었습니다. 그래서 21시 회차가 파란 빛을 걷어낸 **같은 방식**으로, 레드라이트 화면에 남은 **초록**을 색 계산값으로 찾았고, 「오늘 밤」의 추천 줄이 같은 점수 구간을 3시간에서 끊고 있던 것도 함께 고쳤습니다.

### ① 🔴 레드라이트에 남아 있던 초록 — 학습관 그림 10장 52곳 · 지도 독도 점

- 민트 `#7ee0c0` 은 정상 모드의 보조 강조색(`--accent-2`)입니다. 레드라이트에서 `--accent-2` 는 `#ff8a5c` 로 바뀌는데, 그림 10장은 그 색을 **문자열로 박아** 그려(`var()` 를 쓰지 않아) 초록 점·선·바탕이 그대로 남았습니다 — v3.176 이 파랑에서 겪은 것과 같은 이유입니다.
- 실측(레드라이트 · 35장 전부 렌더): **52곳 · 값 24종** — `cmb-recomb` 1 · `ladder` 2 · `gravlens` 2 · `onion-shell` 1 · `pulsar-kilonova` 1 · `lens-geometry` 4 · `kardashev` 2 · `galaxy-merge` 15 · `hubble-fork` 9 · `nebula-cycle` 15.
  - `onion-shell` 은 「C 껍질 → Ne, Mg」 행의 바탕만 민트여서, 붉은 행들 사이에서 한 줄만 초록으로 보였습니다.
  - `hubble-fork` 는 Sb·Sbc·Sc 타원 테두리, `galaxy-merge` 는 「가스 남녀 → 원반」의 민트 원반이었습니다.
- → 민트는 **금빛 `#dcac63`** 으로 옮겼습니다. 한 그림에 파랑 계열(→주황 `#e28766`)과 민트 계열이 함께 나오므로 **색 계열을 나눠** 두 계열이 서로 구분되게 하고, 휘도 비율은 파랑과 같은 0.74 로 두어 그림 안의 **밝기 순서**(민트 > 파랑 — 실측 0.456 > 0.345)를 지켰습니다. 알파는 값마다 그대로 둡니다(옅은 바탕은 옅게, 진한 선은 진하게) — 규칙 24개를 값 그대로 골라 칠합니다(v3.176 의 파랑 40규칙과 같은 방식).
- 지도(전국 시·도·명소)의 **독도 점** 하나도 민트여서 레드라이트에 초록으로 남아 있었습니다 → 금빛.
- 검증: 레드라이트에서 **35장 전부 초록 fill/stroke 0**(390·1280) · **20화면 초록 우세 0** · 일반 모드 민트 색은 **그대로**(값 27종이 살아 있음).

### ② 🎯 「가장 좋은 관측 시간」 — 같은 점수 구간을 3시간에서 끊던 것

- 증상: 추천 구간은 **연속 1~3시간 중 평균이 가장 높은 곳**으로만 골랐습니다. 12/31 밤(고정 예보 · 구름 0%)은 19~24시가 **모두 75점**인데도 「19시 – 21시」로 잘려, 22~24시가 더 나쁜 것처럼 읽혔습니다. 실서버 오늘 밤(구름 5%)도 19시 73 · 20~22시 72 인데 「19시 지수 73점」 한 시간만 권했습니다.
- 고침: 고른 구간 양옆으로 **정점과 2점 안쪽**인 시간을 끝까지 붙입니다(`near = mx - 2`). 지수는 0~100 의 어림값이라 1~2점 차이는 반올림 한두 칸이고, 3점부터는 실제로 더 나쁜 시간이라 끊습니다.
- 실측(12/31 · 달 42% · 01:41 월출 · 구름 0%): 추천 줄 **「🎯 가장 좋은 관측 시간 19시 – 00시 지수 75점 · 양호 · 구름 0%」**(예전 19시 – 21시) · 시각 띠 강조 **19~24시 6칸**(25시 72점은 빠짐) · 막대 차트 강조도 같은 6칸 · 「오늘 밤 카드」도 **19시~00시 · 6시간**.
- 단위 확인: 80·79·76·70… → **19~20시**(79.5)에서 끊김(정점 -4 는 붙지 않음) · 한 시간만 58점이고 양옆이 55점이면 **그 한 시간**(58) · 밤새 같은 값이면 예전처럼 **「🌙 밤새 관측 지수가 비슷합니다」**.
- 밤 전체 지수·달력 칸·30일 계획의 점수는 바꾸지 않았습니다 — 바뀐 것은 **추천 구간의 폭과 그 강조**뿐입니다.

### ③ 🔍 전수 점검

- 수정 전 v3.176 실서버 **20화면 × 5기기 문제 묶음 0**(가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 · 라이브 토스트/카드 겹침 0) · 수정 뒤 로컬·Vercel **0**.
- 관측 명소 34곳 URL: 정상 **28** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 확인 불가 4(영양 반딧불이 404 · 영천 보현산 404 · 김해천문대 응답 없음 · 부산시민천문대 TLS) — **직전 회차와 같은 곳**이고, 영천은 KASI 안내도 같은 주소라 바꿀 근거가 없습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로입니다.

### ④ ✅ 검증·배포

- 새 검사 `tools/test_v3177.py` **40검사** — 판·소스 계약 11 · 🔴 35장 그림 4(390·1280) · 🔴 자리별 실측 6 · 밝기 순서·일반 모드 5 · 🎯 가장 좋은 시간 9 · 전수 1. **로컬 40/40 · Vercel 40/40 · GitHub Pages 40/40**.
- 회귀: `test_v3176` 30/30(계약을 「v3.176 이상」으로 고정 해제) · `test_v3175` 37/37(B11 을 v3.177 규칙 19~24시로 갱신) · `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 전항 통과(레드라이트 대비 실패 132/4,783 ≤ 150) · `test_v3150` 107/107 · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` 30/30.
- ⚠️ **`test_v3138` 52/53 · `test_v3139` 73/74 — D1 한 검사씩 실패, 이번 판과 무관한 기존 문제**: 「오늘 밤 카드 = 밤 지수 = 달력 칸」을 보는 검사인데, **자정을 넘긴 새벽(측정 01:22)에는 카드가 45점 · 달력 칸이 43점**으로 2점 다릅니다. 원인은 카드의 **달 밝기만 「지금」 기준**(달 44%)이고 달력·D-Day 는 **그 밤 22:00 기준**(달 53%)이기 때문입니다 — 12/17 01:22 은 달력 기준으로는 12/16 밤의 새벽입니다. **수정 전 v3.176 실서버에서도 같은 값(45 ↔ 43)으로 같게 실패**해 이번 판이 만든 것이 아님을 확인했고, 원인이 달 표시 기준이라 사용자 결정(새벽의 「오늘 밤」이 어느 밤인가) 없이 바꾸지 않고 **다음 회차 후보**로 남겼습니다.
- `sw.js` 캐시 **`2026-12-17.1`** · 앱 **`v3.177`** · 공지 재생성(**149개**) · 커밋 **`32ef77e`**·**`33713d2`**(제품·검사·README·공지·단일 파일판). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.177` + `2026-12-17.1`** 실서버 확인.
- 스크린샷 — 수정 전·후 비교: `screenshots/v3177/before_fig_*`(민트가 남은 그림 10장) ↔ `after_fig_*`(금빛) · `before_red_sites_dokdo`·`before_red_dokdo_zoom`(초록 점) ↔ `red_sites_dokdo`·`red_dokdo_zoom`(금빛) · `before_best_1231_strip`(19시 – 21시 · 3칸) ↔ `best_1231_strip`(19시 – 00시 · 6칸) · `best_1231_hero` · `m390_best_window` · `screenshots/v3177_remote/`(실서버).

### 남긴 판단

- 민트를 **금빛**으로 옮긴 것은, 같은 민트가 이미 `--accent-2` 로 붉은 주황이 되어 있는 자리(변수를 쓴 라벨·선)와 **부딪히지 않으면서** 파랑 계열(주황)과도 구분되게 하기 위해서입니다. 밝기 순서는 파랑과 같은 비율로 낮춰 지켰습니다.
- 레드라이트는 원래 색 정보를 포기하는 화면이라 색이 곧 내용인 자리(행성 점 등)도 붉게 옮겨 왔고, 이번에도 같은 원칙을 따랐습니다.
- 추천 구간의 허용 폭을 **2점**으로 둔 것은, 1점은 반올림 한 칸이라 사실상 같은 값이고 3점부터는 실제로 더 나쁜 시간이기 때문입니다. 그래서 「19시에만 나가라」 같은 한 시간짜리 권유가 크게 줄었습니다.
- 함께 살폈지만 고치지 않은 것: 시드 글·시험 사진(관리자 결정 대기) · 관측 명소 6곳의 404·방화벽(바꿀 근거 없음) · `/api/gaia` DR4 폴백 상태(17·19·21시 회차와 같은 설계).
- **다음 회차 후보 — 새벽의 「오늘 밤」 카드와 달력이 1~2점 다른 것**(위 ⚠️). 고치는 방법은 둘 중 하나입니다.
  ① 카드의 밤 전체 지수를 달력·D-Day 와 같은 함수(`nightCore(skcMoonInfo(날짜))`)로 내고, 달 표시(달 44% ↔ 53%)도 그 밤 22:00 기준으로 맞춘다 — 한 화면 안의 숫자가 모두 맞지만, 새벽에 여는 사용자는 「지금 달」이 아니라 「그 밤의 달」을 보게 됩니다.
  ② 시각을 고르지 않았고 지금이 새벽(0~6시)이면 그 밤을 **어젯밤**(달력 기준 전날)으로 잡는다 — 「지금」과 달이 맞지만, 새벽에 처음 열면 어젯밤(이미 지난 시간)이 첫 화면이 됩니다.
  어느 쪽이든 「새벽의 오늘 밤」이 무엇인지에 대한 결정이 필요해 이번 회차에서는 그대로 두었습니다.
## 2026-12-16 21시 야간 대규모 업데이트 (44.28) — 🔴 레드라이트 모드에 파란 빛이 남아 있던 다섯 곳 · 🌙 달의 어두운 원판 · 📅 달력의 달 뜨고 짐 시각 · 🎨 학습관 그림 — 「v3.176」

21시 야간 회차. **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0**으로 이상이 없던 가운데, 화면을 **레드라이트 모드로 바꿔** 같은 20개 화면을 색 계산값으로 훑었습니다. 레드라이트는 간상세포(로돕신)를 지키려고 파란 빛을 없애는 화면인데, 색을 변수(`--text`·`--muted`·`--accent-3` …)로 쓰지 않고 값으로 박아 둔 자리는 붉게 바뀌지 않아 어두운 곳에서 혼자 파랗게 빛나고 있었습니다.

### ① 🔴 「오늘 밤」 시간별 구름·강수 — 비 오는 시각 이름표와 빗줄기 빛 (56곳)
- 비가 오는 시각의 이름표(18. 19. 20. …)가 `.cc-col.is-wet .cc-h` 의 값 색 `#a8c8ff` 그대로여서, 맑은 시각의 붉은 이름표 옆에서 혼자 파랗게 빛났습니다. 빗줄기 기둥은 v3.174 에서 붉게 바뀌었지만 그 둘레의 빛(`box-shadow rgba(120,170,255,.55)`)만 남아 있었습니다.
- → 이름표 `#ffb08a` · 둘레 빛 `rgba(255,150,110,.5)`. 구름 단계 색(붉은 계열)과는 밝기로 구분됩니다.

### ② 📅 밤하늘 달력 — 달 뜨고 짐 시각과 달의 어두운 원판 (62곳)
- 달이 진 날 칸의 달 뜨고 짐 시각(`.skc-pct`)이 값 색 `#9fabc4`(푸른 회색)여서 31칸이 모두 파랗게 읽혔습니다 → 앱의 다른 보조 글자와 같은 붉은 회색(`var(--muted)` · 실측 `rgb(208,115,76)`).
- 달 그림(`moonSvg`)의 어두운 쪽 원판이 `#151d30`(남색)이어서, 레드라이트에서 밝은 쪽만 붉게 칠해지고 **어두운 쪽만 파랗게** 남았습니다 → class `moon-dark` + `#2a1410`(따뜻한 어둠). 달 위상은 밝기 차이로 그대로 읽힙니다.

### ③ 🎨 학습관 그림 35장 — 밝기 순서를 지켜 붉게 (62곳) · 행성 표 색 점
- 그림이 `rgba(138,182,255,α)`·`#9db4ff`·`#b79cff` 같은 값을 마크업에 직접 박아 그려서 레드라이트에도 파란 점·선·바탕이 남았습니다 → 값을 그대로 골라 칠하는 `body.red svg [fill/stroke="…"]` 규칙 40개.
- 붉은 계열만으로는 밝은 파랑의 휘도를 그대로 낼 수 없어(최대 0.42) **밝기 순서**(분광형 O < B < A)를 지키는 비율로 옮겼습니다 — 그림의 위계가 무너지지 않게.
- 행성 표의 8px 색 점은 행성 고유색을 보여 주는 자리라, 파란 두 행성(천왕성 `#9fe8e0`·해왕성 `#9db8ff`)만 따뜻하게 하고 붉은 행성들의 점은 그대로 두었습니다.
- **남긴 판단**: 레드라이트는 원래 색 정보를 포기하는 화면이라(글자·강조색이 모두 붉은 계열) 색이 곧 내용인 자리도 붉게 옮겼고, 대신 밝기 순서를 지켰습니다. 「반사성운은 왜 파란가」 도해의 옅은 고리(불투명도 .05~.15)는 **그대로** 두었습니다 — 그것이 가르치는 내용이라 붉게 바꾸면 그림이 거짓말을 합니다. 함께 살폈지만 고치지 않은 것: 그림의 초록 계열(껍질 도해의 C 껍질 줄 등) — 다음 회차 후보.

### ③ 🔍 전수 점검
- 수정 전 v3.175 실서버 **20화면 × 5기기 문제 묶음 0**(가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 · 라이브 토스트/카드 겹침 0) · 수정 뒤 로컬·Vercel 모두 **0**.
- 관측 명소 34곳 URL: 정상 **28** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 확인 불가 4(영양 반딧불이 404 · 영천 보현산 404 · 김해천문대 응답 없음 · 부산시민천문대 TLS) — **직전 회차와 같은 곳**이고, 영천은 KASI 안내도 같은 주소라 바꿀 근거가 없습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ④ ✅ 검증·배포
- 새 검사 `tools/test_v3176.py` **30검사** — 판·소스 계약 10 · 🔴 20화면 파란 우세 4(B0~B2, 390·1280) · 자리별 실측 5 · 학습관 그림 3 · ⚪ 일반 모드 5 · 전수 1. **로컬 30/30 · Vercel 30/30 · GitHub Pages 30/30**.
- 회귀: `test_v3175` 37/37 · `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 전항 통과(레드라이트 대비 실패 143/4,664 ≤ 150) · `test_v3150` 107/107 · `test_v3138` 53/53 · `test_v3139` 74/74 · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` 30/30.
- `sw.js` 캐시 **`2026-12-16.5`** · 앱 **`v3.176`** · 공지 재생성(**148개**) · 커밋 **`d32c3d4`**(제품·검사·README·공지). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.176` + `2026-12-16.5`** 실서버 확인(`/`·`/mobile.html`·`/desktop.html`·`/sw.js`·`/패럴랙스지도.html`).
- 스크린샷 `screenshots/v3176/` — `before_m390_red_hours`(18. 19. 20. … 파란 이름표) ↔ `m390_red_hours` · `before_m390_red_calendar`(파란 시각·남색 달 원판) ↔ `m390_red_calendar` · `before_fig_spectral`(O·B 파랑) ↔ `m390_red_fig_spectral`(따뜻한 색) · `d1280_red_calendar` · `screenshots/v3176_remote/`(실서버).

## 2026-12-16 19시 야간 대규모 업데이트 (44.27) — 🌙 시각별 관측 지수가 달이 진 시간에도 달이 떠 있는 것처럼 눌리던 것 · 🧭 허브 탭 첫 칸 잘림 · 🍪 쿠키와 입력칸 글자 — 「v3.175」

19시 야간 회차. **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 실측하다가, 「오늘 밤」의 **시각별 관측 지수**가 달이 진 시간에도 달이 밤새 떠 있는 것처럼 감점되고 있었습니다. 12/31 밤(달 42%·01:41 월출)을 누르면 달이 없는 19~01시가 **59점**으로, 달이 뜬 02~05시 **57점**과 2점 차이뿐이었고 밤 평균 **70점**보다도 낮았습니다.

### ① 🌙 시각별 관측 지수 — 그 한 시간의 달 비율을 밤 길이로 나누고 있던 것
- **원인**: `observingScore` 는 「달 없는 시간 ÷ 어두운 시간」으로 달이 떠 있던 비율을 구하고, 같은 `darkHours` 로 밤 길이 항목(timeFactor)도 셉니다. `nightHourCore` 가 밤 길이 항목을 그대로 쓰려고 `mi.darkH`(약 11.3h)를 넘기면서 달 없는 시간만 그 한 시간의 값(`out.moonless` ≤ 1h)을 넘겼습니다 → 달이 진 시간에도 달이 밤새 떠 있는 비율(≈91%)로 감점.
- **고침**: 그 한 시간의 어두운 몫 중 달이 없는 비율(`out.moonless / darkIn`)을 밤 길이 눈금으로 환산해 넘깁니다(`moonlessNightEq`). 밤 전체 지수(`nightCore`·`darkPlan`)는 달 없는 시간 `mi.moonlessH` 를 그대로 넘기는 예전 식 그대로입니다.
- **실측(12/31 서울 Bortle 8 · 구름 0% · 달 42% · 01:41 월출 · 06:13 천문박명 끝)**: 달 진 19~01시 **59점 → 75점** · 달 뜬 02~05시 **57점 그대로** · 01시 부분 **72점** — 달 진 시간과 달 뜬 시간의 차이 **2점 → 18점**. 밤 평균 **69점 그대로**.
- **함께 바뀐 표시**: 13칸 시각별 관측 지수 띠(`75 75 75 75 75 75 72 57 57 57 57`) · 추천 줄 「🌙 밤새 비슷합니다 57~59점」 → **「🎯 가장 좋은 관측 시간 19시 – 21시 지수 75점 · 양호 · 구름 0%」** · 시각을 고르면(시각 칸·달력 날짜·프리셋·시각 띠) 「오늘 밤 관측 지수」가 그 시각 칸과 같은 값(12/31 23시 **59 → 75 · 양호**). 12/16 오늘 밤은 19~22시 8·9·9·7점(달 42% 떠 있음) vs 00~05시 11~12점(달 진 뒤)으로 달 양상을 그대로 반영합니다.

### ② 🧭 허브 탭 — 학습관 허브를 열면 첫 탭 「학습관」의 왼쪽 14px 이 잘리던 것
- **증상(390 실측)**: `.hub-tabs-in` 에 `scroll-snap-type: x proximity` 와 왼쪽 여백 14px 이 있는데, 첫 탭의 스냅 기준점이 여백을 건너뛰어 **scrollLeft 14 · 탭 left 0** — 선택된 「학습관」 탭의 왼쪽 테두리·아이콘 가장자리가 화면 밖으로 나갔습니다.
- **고침**: `.hub-tabs-in { scroll-padding-left: 14px }` — 스냅 기준점을 글상자 안쪽 14px 로. **390·360 실측 scrollLeft 0 · 탭 left 14 · 좌우 잘림 0**. `가이드 → 용어사전 → 관측 원리 → 우주 기록관 → 학습관` 탭 이동 모두 선택 탭이 화면 안에 온전히 보입니다(최대 sl 214 · right 376). 1280 데스크톱도 잘림 0.

### ③ 🍪 떠다니는 쿠키 — 입력칸의 placeholder·값 위를 40px 원(.42)으로 덮던 것
- **증상**: v3.174 의 글자 줄 판정은 **글자 노드**만 봤기 때문에 `<input>`·`<textarea>`·`<select>` 안의 글자(placeholder·값)는 몰랐습니다. 실측 390 우주 자료관 검색칸 위: 쿠키 `is-over` · **40px · .42** · texts 0 — 「성운 · 화성 · Webb · rocket…」 위에 놓였습니다.
- **고침**: 입력칸에 읽을 글자(값 또는 placeholder)가 있으면 그 칸의 상자를 **본문 글자**로 판정(0.45배 · .22) — 큰 글자 판정(.06)에는 넣지 않습니다. 실측: 검색칸 위 **is-text · 0.22 · 0.45배 · texts 1**, 그 점의 `elementFromPoint` 는 INPUT 그대로(입력칸을 누를 수 있음). 도감 검색창도 같은 판정. 글자 없는 자리는 null.
- 검증용 `SpaceUI.cookieTextAt(x, y)` 추가(그 점 위 글자·입력칸 판정).

### ④ 🔍 전수 점검
- 수정 전 v3.174 실서버 **20화면 × 5기기 문제 묶음 0**(가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 · 라이브 토스트/카드 겹침 0) · 수정 뒤 로컬 **20화면 × 3기기 0**.
- `/api/gaia` 실측(실서버): 세 구역 모두 **DR3(harvard) 폴백** 5.1~6.8초 — DR4 ESA 는 12~17초, 하이델베르크 DR4 는 60초 넘게 응답 없음(현재 DR4 아카이브 혼잡). 하이델베르크 DR3 는 `gaiadr3.gaia_source` 표가 없어져 HTTP 400(그래서 폴백은 Harvard VizieR). DR4 가 응답하면 그대로 DR4 를 쓰는 설계는 유지.
- 관측 명소 34곳 URL: 정상 **31**(부산시민천문대는 재시도에서 200) · 404 2(영양 반딧불이·영천 보현산 — 직전 회차와 같은 곳이고, 영천은 KASI 안내도 같은 주소라 바꿀 근거가 없습니다) · 응답 없음 1(김해천문대 연결 시간 초과) — 바뀐 곳은 없습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0** (게시판·댓글·사진 대기 없음). 공개 글 1(시드 「공유 게시판을 열었습니다…」)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3175.py` **37검사** — 판·소스 계약 8 · 🌙 시각별 관측 지수 13 · 🧭 허브 탭 6 · 🍪 쿠키·입력칸 8 · 전수 2. **로컬 37/37 · Vercel 37/37 · GitHub Pages 37/37**.
- 회귀(로컬): `test_v3174` 36/36 · `test_v3173` 32/32 · `test_v3172` 41/41 · `test_v3171` 40/40 · `test_v3170` 37/37 · `test_v3169` 40/40 · `test_v3168` 38/38 · `test_v3167` 30/30 · `test_v3166` 56/56 · `test_v3165` 전항 통과(레드라이트 대비 실패 143/4,664 ≤ 150) · `test_v3150` 107/107 · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` 30/30.
- 옛 검사 계약 갱신: `test_v3174` A1~A3 판·캐시 표기를 「v3.174 이상」으로 고정 해제(뒷 회차에서도 회귀가 돌도록).
- 기존 시간별 지수 검사(`test_v3138` 53/53 · `test_v3139` 74/74)도 통과 — 띠 숫자 = `hourScoreAt` 재계산·달 진 시각 ≥ 달 뜬 시각 불변식 그대로.
- `sw.js` 캐시 **`2026-12-16.4`** · 앱 **`v3.175`** · 공지 재생성(**147개**) · 커밋 **`aedc007`**.
- 스크린샷 `screenshots/v3175/` — `before_m390_dark_1231_hero`(59 보통)·`before_m390_dark_1231_strip`(59·57 · 밤새 비슷) ↔ `m390_dark_1231_hero`(75 양호)·`m390_dark_1231_strip`(75…72…57 · 가장 좋은 19~21시 75점) · `before_m390_learn_tabs`(왼쪽 잘) ↔ `m390_learn_tabs`(left 14) · `before_m390_cookie_input`(40px · .42) ↔ `m390_cookie_input`(0.45배 · .22) · `screenshots/v3175_remote/`(실서버).

### 남긴 판단
- **시각별 지수의 달 항목을 그 한 시간 기준으로** 맞춘 것은, 같은 화면의 「달 없음/달 떠 있음」 표시와 숫자가 서로 반대를 말하고 있었기 때문입니다 — 12/31 19~01시는 달이 지평선 아래였는데 59점이라 달이 뜬 02시(57점)와 사실상 같았습니다.
- 밤 길이 항목(`timeFactor`)은 밤 전체 길이(mi.darkH)를 그대로 두었습니다 — 한 시간(1h)을 넣으면 박명 칸처럼 0.75배가 되어 모든 칸이 함께 내려갑니다.
- **밤 평균 지수(달력 칸·30일 계획)는 바꾸지 않았습니다** — 이미 밤 전체의 달 없는 시간으로 바르게 셈하고 있고(12/31 69점), 달이 진 시간 칸(75점)이 밤 평균보다 높은 것은 정상입니다.
- **허브 탭**은 여백을 없애는 대신 `scroll-padding-left` 로 스냅 기준점을 여백 안쪽에 맞췄습니다 — 다른 탭 이동·손 스크롤의 스냅 감각은 그대로입니다.
- 함께 살폈지만 고치지 않은 것: 「가장 좋은 관측 시간」이 같은 점수 구간을 최대 3시간까지만 적는 규칙(12/31은 19~01시가 모두 75점이지만 19~21시로 적음) · 시드 글·시험 사진(관리자 결정 대기).

## 2026-12-16 17시 야간 대규모 업데이트 (44.26) — 🍪 떠다니는 쿠키가 글자를 덮거나 사라지던 것 · 🌆 해가 진 뒤 라이브 하늘 「아직 박명」 · ✍️ 문구 — 「v3.174」

17시 야간 회차. **20개 화면 × 5기기**(360·390·768·1024·1280)를 실브라우저로 열어 보니, 12시 회차가 남긴 「다음 회차 후보」였던 🍪 쿠키가 두 방향으로 어긋나 있었고, 17시에 맞춰 연 라이브 하늘이 사실과 다른 말을 하고 있었습니다.

### ① 🍪 떠다니는 우주 쿠키 — 상자의 네모로 판정하던 것을 글자 줄로
- **증상(실측 390 · 12초 표본)**: 우주 기록관은 표본 40 중 **38(95%)이 글자 위**였고 그중 **7.8초 연속** 불투명도 **0.06** — 쿠키가 없는 것처럼 사라졌습니다. 도감은 **40/40(100%)이 글자 위, 12초 내내 0.06**. 반대로 목록에 없던 글자(첫 방문 지역 안내·탭 이름) 위에서는 **40px 원이 불투명(.42~.92)하게 글자를 덮었습니다**(2026-12-16 스크린샷 「지금은 서울 기준으로…」·「용어사전」).
- **원인**: 판정이 `h1`·`.section-sub` 같은 **상자의 네모**였습니다 — 문단 상자의 빈 자리에서도 켜지고(그래서 사라짐), 목록에 없는 글자는 아예 몰랐습니다.
- **고침**: 쿠키 원 안의 다섯 점(가운데 + 네 귀퉁이)에서 `elementsFromPoint` 로 그 자리 요소를 얻고, 그 요소의 **글자 노드를 `Range.getClientRects()` 로 줄 상자로 잘라** 점이 그 안에 있는지만 봅니다. 큰 글자(≥20px)는 예전처럼 `.06`, 본문은 **18px(0.45배) · 불투명도 .22**, 글자가 없는 자리에서는 **다시 1.0**.
- **실측(고정 난수로 같은 길)**: 기록관 글자 위 표본 **95% → 32%**, 최장 연속 **7.8초 → 2.1초**. 같은 자리(「용어사전」 탭)에서 예전 40px·.42 → **18px·.22**(글자가 읽힘). 빈 자리 표본은 모두 **불투명도 1.0**(예전 12초 내내 .06).
- 상태가 커졌다 작아졌다 하지 않게 **히스테리시스**를 두었습니다(글자 위일 때는 40px 상자로 재서 완전히 벗어나야 풀림) — 없을 때 실측 .22↔.38 진동.
- 글자 줄에서 **세로로 비키는 것**은 넣었다가 되돌렸습니다: 제목 줄과 그 아래 줄 사이(25px)를 0.5초마다 오가며 떨었습니다(v3.127·v3.156 과 같은 이유). 몸 낮추기 + 비치기만 남겼습니다.
- 60fps 유지 실측 — 쿠키 켜짐 181프레임/3초(꺼짐 182), 도감에서도 같습니다.

### ② 🌆 라이브 하늘 — 해가 진 뒤에도 「☀️ 지금은 낮」이던 것
- **증상**: 칩·안내의 기준이 해 고도 **−17.6°(천문박명 끝)** 하나뿐이라, 12/16 서울(일몰 17:15 · 천문박명 끝 18:49)에서 **17:40에도 「☀️ 지금은 낮」**. 컴퓨터 안내도 18:00에 「지금은 낮입니다」.
- **고침**: 해가 진 뒤(−0.833° 아래)부터는 **「🌆 아직 박명」** — 설명(title·aria)에 **「천문박명 끝 18:49」**. 컴퓨터 `.live-day-hint` 는 「해는 졌지만 아직 박명입니다 — 18:49에 천문박명이 끝나 하늘이 완전히 어두워집니다」.
- 「지금 볼 수 있는 것」 카드: 문턱을 둘로 나눠 −0.833°~−6°는 **「박명」 + 「해는 졌지만 아직 환합니다 — 밝은 별·행성만 보입니다」**, 그 아래는 예전처럼 대상을 고릅니다.
- 실측: 12:00 → ☀️ 지금은 낮 / **17:40 → 🌆 아직 박명** / 18:00 → 🌆 / **19:30 → 숨김** / 22:00 → 숨김. 칩은 390·360 모두 **81×25px**, 다른 칩과 겹침 0, 레드라이트 파란 우세 0, 1280은 칩 없이 안내만.

### ③ 🎨 디자인·✍️ 문구
- 박명 칩은 자리·크기 그대로 **저녁빛**(`#ffd2b0` · `rgba(255,176,120,.14)`)만 바꿔 낮 칩과 구별됩니다 — HUD 줄이 흔들리지 않습니다.
- 쿠키를 숨길 때 안내 **「☰ 더보기 → 「떠다니는 우주 쿠키」」 → 「☰ 더보기 「설정 · 실행」에서」**(v3.173 설명서와 같은 자리).
- 조작 사전 항목: 「☀️ 지금은 낮」 → **「☀️ 지금은 낮 · 🌆 아직 박명」 + 「낮·박명에는 밤하늘 기준 안내」**.

### ④ 🔍 전수 점검
- 수정 전 v3.173 실서버 **20화면 × 5기기 문제 묶음 0** · 수정 뒤 로컬·Vercel 모두 **0** (`audit_v3152`).
- 관측 명소 34곳 URL: 정상 **27** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 확인 불가 5(영양 반딧불이 404 · 영천 보현산 404 · 합천 황매산 응답 없음 · 김해천문대·부산시민천문대 TLS) — **직전 회차와 같은 곳**이고, 영천은 KASI 안내도 같은 주소라 바꿀 근거가 없습니다.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3174.py` **36검사** — 판·소스 계약 8 · 🍪 쿠키 10 · 🌆 박명 12 · 사용 설명서 4 · 전수 2. **로컬 36/36 · Vercel 36/36 · GitHub Pages 36/36**.
- 회귀(로컬): `test_v3173` **32/32** · `test_v3172` **41/41** · `test_v3171` **40/40** · `test_v3170` **37/37** · `test_v3169` **40/40** · `test_v3168` **38/38** · `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3165` **22/22** · `test_v3150` **107/107** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- 옛 검사 계약 갱신: `test_v3173` A5(칩 켜고 끄는 줄이 `if (dayChip) { … }` 안으로) · A12·B4(설명서 항목 제목 「낮·박명에는 밤하늘 기준 안내」) — v3.174 변경에 맞춘 것.
- `sw.js` 캐시 **`2026-12-16.3`** · 앱 **`v3.174`** · 공지 재생성(**146개**) · 커밋 **`efd1608`**. Vercel·GitHub Pages 모두 **HTTP 200 + `v3.174` + `2026-12-16.3`** 실서버 확인.
- 스크린샷 `screenshots/v3174/` — `before_records_00/04`(v3.173 · 40px·.42가 탭 이름을 덮음) ↔ `after_records_00/04`(18px·.22) · `before_m390_live_1740`(☀️ 지금은 낮)·`before_m390_live_1200` ↔ `l_m390_live_1740`(🌆 아직 박명)·`l_m390_live_1200`·`m360_live_1740` · `l_m390_live_1930`(숨김) · `l_m390_manual` · `l_m390_catalog_cookie` · `screenshots/v3174_remote/`(실서버 5장 + **`now_m390_live_dusk`** — 배포 직후 18:35 실제 화면의 「🌆 아직 박명 · 천문박명 끝 18:49」).

### 남긴 판단
- **상자 대신 글자 줄**로 바꾼 것은, 쿠키가 「글자를 가리지 않으면서도 사라지지 않게」 하는 두 조건이 상자 판정으로는 동시에 안 됐기 때문입니다 — 빈 자리에서 사라지고, 목록에 없는 글자는 덮었습니다.
- **비키기를 포기한 것**은 떨림 때문입니다. 줄이 25px 간격으로 붙어 있으면 위아래 어디로도 설 자리가 없습니다.
- **박명 문구**는 「낮」이 사실과 다른 시간(일몰~천문박명 끝, 12/16 18:49까지)을 없애는 것이 목적이고, 켜고 끄는 기준(−17.6°)은 그대로 두었습니다.

## 2026-12-16 12시 낮 정기 점검 (44.25) — ☀️ 폰 라이브 하늘 「지금은 낮」 칩 · 📘 사용 설명서의 폰에서 찾을 수 없는 안내 3건 · 🔢 조작 사전 개수 — 「v3.173」

12시 낮 정기 회차(실행 12:05~). **20개 화면 × 5기기**(360·390·768·1024·1280) 실브라우저 — 수정 전 v3.172 실서버부터 **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 (문제 묶음 0)**.

### ① ☀️ 폰 라이브 하늘 — 낮인데 안내가 보이지 않던 것
- 증상: 낮 12시 라이브 하늘은 별이 그대로 보이는 밤하늘 팔레트(설계)인데, 폰에서는 「지금은 낮입니다」 안내가 없었습니다. `#liveDayHint` 가 `.live-foot` 안에 있는데 `html[data-layout="mobile"] #live .live-foot { display: none }` 라 **390 실측 rect 0×0**(`hidden=false` 인데 보이지 않음). 컴퓨터는 「지금 볼 수 있는 것」 카드가 「지금은 낮이라…」를 말하지만 폰은 ⚙ 조작 시트를 열어야 보였습니다.
- 고침: HUD 칩 줄에 **「☀️ 지금은 낮」 칩**(`#liveDayChip`) — `#liveDayHint` 와 같은 해 고도 −17.6° 기준으로 켜고 끄며, **누르면 하늘 시각 카드**가 열려 22시 등으로 바로 옮깁니다.
- 390 실측: 칩 **81×25px (164,10)** — 방위·고도·센서 칩과 같은 줄, 겹침 0. 360 동일. 320에서는 센서 칩이 둘째 줄로 내려가고 그림·딥스카이 칩이 그 아래로 비켜남(HUD 54px · 겹침 0). **22:00 으로 바꾸면 칩이 사라지고, 다시 12:00 이면 돌아옵니다.** 레드라이트 파란 우세 0.
- 컴퓨터(1280)는 칩을 띄우지 않고 기존 「지금 볼 수 있는 것」 카드·`#liveDayHint` 그대로.

### ② 📘 사용 설명서 — 폰에서 찾을 수 없는 곳을 가리키던 안내 3건
- 🔴 레드 「오른쪽 위 버튼(데스크톱은 R 키)」 → 폰에는 머리말이 없습니다(v3.150 부터). **「컴퓨터는 오른쪽 위 버튼(또는 R 키), 폰은 ☰ 더보기 「화면」 줄의 「🔴 레드」」**로.
- A− · A+ 「헤더의 두 버튼」 → **「컴퓨터는 머리말의 두 버튼, 폰은 ☰ 더보기 「화면」 줄의 A− · A+」**로.
- 🍪 쿠키 「더보기 → 빠른 실행」 → 그런 묶음이 없습니다(실제는 「설정 · 실행」). **「☰ 더보기 → 「설정 · 실행」의 「🍪 떠다니는 우주 쿠키」」**로.

### ③ 🔢 조작 사전 개수 — 머리 16·7 ↔ 배지 17·6 ↔ 실제 18·7
- 머리 `라이브 16 · 지도 7` → **`라이브 19 · 지도 7`**, 라이브 배지 17→**19**(새 ☀️ 지금은 낮 항목 포함), 지도 배지 6→**7**. 배지 = 실제 `.op-item` 수(**19·7·2·9**)가 됐습니다.

### ④ 🔍 전수 점검
- 수정 전 v3.172 실서버 **20화면 × 5기기 문제 묶음 0** · `audit_flows_1213` 30/30.
- 관측 명소 34곳 URL: 정상 **29** · 방화벽 차단 3(영양 반딧불이·영천 보현산·제주별빛누리공원) · 확인 불가 2(강화 마니산·김해천문대) — 직전 회차와 같아 주소 변경 근거 없음.
- Supabase `pending_moderation_count()` **0 / 0 / 0**. 공개 글 1(시드 「별너울」)·사진 1(시드 「소세지」)·댓글 0 — 관리자 결정 대기 그대로.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3173.py` **32검사** — 판·소스 계약 12 · 사용 설명서 6 · 폰 라이브 낮 칩 12 · 전수 2. **로컬 32/32 · Vercel 32/32 · GitHub Pages 32/32**.
- 회귀(로컬·Vercel 모두): `test_v3172` **41/41** · `test_v3171` **40/40** · `test_v3170` **37/37** · `test_v3169` **40/40** · `test_v3168` **38/38** · `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3165` **22/22** · `test_v3150` **107/107** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- `sw.js` 캐시 **`2026-12-16.2`** · 앱 **`v3.173`** · 공지 재생성(**145개**) · 커밋 **`3180b0a`**(제품·검사·README·공지). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.173` + `2026-12-16.2`** 실서버 확인.
- 스크린샷 `screenshots/v3173/` — `before_m390_live_day`(v3.172 · 낮 안내 0×0) ↔ `m390_live_day_chip`·`m360_live_day_chip` · `m390_live_day_chip_card`(누르면 하늘 시각) · `m390_live_night_no_chip`(22시) · `m390_live_day_chip_red` · `before_m390_manual_counts`(16·7 ↔ 배지 17·6) ↔ `m390_manual_counts`(19·7 ↔ 19·7) · `screenshots/v3173_remote/`(실서버 6장).

### 남긴 판단
- **칩을 HUD 칩 줄에 넣은 것**은 자리 때문입니다 — 폰 라이브 하늘은 `.live-foot` 를 숨겨 낮 안내가 ⚙ 조작 시트 안에만 있었고, 해가 떠 있을 때만 뜨는 칩이라 밤 화면을 가리지 않습니다.
- **칩 문구를 「☀️ 지금은 낮」으로 짧게** 한 것은 360·390에서 방위·고도·센서 칩과 같은 줄에 앉히기 위해서입니다. 자세한 안내는 title·aria-label 이 맡습니다.
- **설명서의 레드·글자 크기·쿠키 안내**는 컴퓨터와 폰의 자리가 달라 둘 다 적었습니다.
- 함께 살폈지만 **고치지 않은 것**: 🍪 떠다니는 쿠키가 목록 위를 지날 때 반투명해지는 것(v3.156 설계 유지 · 다음 회차 후보).

## 2026-12-16 01시 야간 대규모 업데이트 (44.24) — 🔎 도감 검색은 결과가 검색창 바로 아래 · 🗺️ 관측 명소 34 이름 전체 + 운영·예약·요금·교통 · ✍️ 문구 단순화 — 「v3.172」

01시 야간 회차. 두 화면을 실브라우저로 열어 보니 「찾고 고르는 일」이 막혀 있었습니다. ① **도감** — 검색창에 M42를 넣어도 첫 결과 카드가 y 812(390)·836(360). 화면 높이가 844·800이니 **카드가 한 장도 보이지 않았습니다**(검색창 아래 필터 3줄 126px + 정렬·별자리·초기화 138px). ② **관측 명소** — 지도 아래 34곳 목록이 3열 칸(104px)이라 **「양평 중미…」처럼 이름이 34곳 모두 잘려** 있었고, 지도에서 명소를 눌러도 카드에 **운영·예약·요금·교통이 없어** 아래 카드 목록까지 내려가야 했습니다.

### ① 🔎 도감 — 검색하면 결과가 검색창 바로 아래
- 검색어가 있으면 필터 3줄·정렬 줄·도감 머리를 **한 줄 요약**으로 접습니다(`#panelObjects.is-search`) — 폭이 아니라 **화면 높이**가 문제였습니다. 그 줄은 **「필터 · 없음 · [필터 열기]」** — 필터를 골랐다면 「필터 · 성운 · 맨눈」처럼 값이 보입니다.
- **390 실측: 첫 결과 카드 y 812 → 498**(카드 208px가 화면 안에 통째로, 화면 844). **360: 836 → 522**(화면 800). **1024×768: 732(카드 36px만 보임) → 549**(화면 안). **1280×800: 733 → 551**. 결과 수 줄은 검색창 아래 **80px**.
- **필터는 그대로 적용**됩니다 — 성운을 고른 채 「오리온」을 검색하면 결과 18장이 모두 성운이고, 요약 줄에 「성운」이 남습니다. 「필터 열기」로 펼치면 칩이 돌아오고 버튼이 「필터 접기」로 바뀌며(aria-expanded 동기화), **검색어가 남아 있는 동안 요약 줄은 그대로 있어** 한 번 더 누르면 다시 접힙니다.
- 검색을 지우면(× · 필터 초기화) 필터 줄과 도감 머리가 그대로 복귀합니다. **데스크톱(>640px)은 필터 줄이 215px뿐이라 접지 않습니다** — 1280 실측 그대로.
- 결과 수 문구를 짧게: 「🔎 M42 — 별자리 0 · 천체 1개 · HYG 별 0개 중 1개 표시」 → **「🔎 M42 — 1개 찾음 · 천체 1 · 별자리 0 · HYG 별 0」**(숫자는 그대로).

### ② 🗺️ 관측 명소 34 — 이름을 줄이지 않는 목록
- 좁은 화면(≤640px)에서는 **한 줄에 한 곳**: 이름 전체 + 둘째 줄 **「수도권 · Bortle 5 · 해발 437m · 42km」**(거리는 지금 고른 관측지에서 직선거리) + 오른쪽 관측 지수.
- 390·360 실측 **34곳 이름 잘림 0**(예전 3열 칸에서 전부 「…」), 줄 높이 55px. 1280은 3열 그대로이고 이름 잘림 0.
- 목록 머리에 **「거리는 지금 관측지에서 · 누르면 지도에서 보여 줍니다」** 한 줄. 시·도 17 목록은 예전 격자 그대로입니다.

### ③ 📋 지도 카드 — 명소를 누르면 운영·예약·요금·교통까지
- 지도에서 명소를 누르면 지금까지는 관측 지수·구름·강수·달·Bortle만 나왔습니다. 이제 **운영 18:10~01:30 · 화·수 휴무 / 예약 필수(네이버 예약) / 요금 평일 22,000원 / 교통 양평군 옥천면…** 네 줄이 함께 나옵니다(긴 값은 이름 아래로 내리는 두 줄 행 `.krc-row.is-wide`). 카드 목록까지 내려가지 않고 「오늘 문을 하나 · 예약이 필요한가 · 얼마인가 · 어떻게 가는가」에 답합니다.
- 야외 명소처럼 운영·요금이 없는 곳은 있는 항목만 적습니다(빈 줄 없음).

### ④ ✍️ 문구 단순화 (숫자·조건은 그대로)
- 도감 부제 **114 → 106자**: 「…카드를 누르면 사진 · **상세 정보** · 라이브뷰**에서** 찾기가 **함께** 열립니다.」 → 「…카드를 누르면 사진 · **상세** · 라이브뷰 찾기가 열립니다.」
- 관측 명소 부제 **85 → 70자**: 「**수도권부터 제주까지 34곳.** Bortle·해발·운영시간·요금·예약·주차·화장실·계절 요령을 공식 안내로 **확인해** 정리했습니다.」 → 「**34곳의** Bortle·해발·운영시간·요금·예약·주차·화장실·계절 요령을 공식 안내로 정리했습니다.」
- 필터 요약·목록 머리·결과 수에서 되풀이되는 말(「조건 없음 · 전체」·「오늘 밤 —」)을 걷어 냈습니다.

### ⑥ 🔍 전수 점검 (수정 전 v3.171 실서버 → 수정 뒤 로컬)
- **20개 화면 × 5기기(360·390·768·1024·1280)**: 가로 넘침 **0** · 콘솔 오류 **0** · 깨진 이미지 0 · 빈 링크 0 — 수정 전(v3.171 실서버)과 수정 뒤 모두 **문제 묶음 0**.
- **관측 명소 34곳 URL 전수**: 정상 **28** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 404 2(영양 반딧불이천문대·영천 보현산천문과학관) · 응답 없음 2(김해천문대·부산시민천문대) — **직전 회차와 같아 주소를 바꿀 근거가 없습니다**.
- **Supabase `pending_moderation_count()`**: 게시판 0 · 댓글 0 · 사진 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 은 관리자 결정 대기로 그대로 두었습니다.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3172.py` **41검사** — 판·소스 계약 11 · 도감 검색 모드 16(390·360·1024·1280) · 명소 목록·카드 11 · 레드라이트·전수 3. **로컬 41/41 · Vercel 41/41 · GitHub Pages 41/41**.
- 회귀(로컬): `test_v3171` **40/40** · `test_v3170` **37/37** · `test_v3169` **40/40** · `test_v3168` **38/38** · `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3165` **22/22** · `test_v3150` **107/107** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- `sw.js` 캐시 **`2026-12-16.1`** · 앱 **`v3.172`** · 공지 재생성(**144개**) · 커밋 **`dcabe8c`**(검사) · **`377afa9`**(제품) · **`f4503a1`**(README·공지) · **`f348fdb`**(요약 줄 위치·다시 접기) · **`fe1ef3f`**(검색 중 접기를 모든 폭으로 · 41검사). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.172` + `2026-12-16.1`** 실서버 확인.
- 스크린샷 `screenshots/v3172/` — `before_m390_catsearch`·`before_m360_catsearch`·`before_d1280_catsearch`(v3.171 · 결과 카드가 y 812·836) ↔ `m390_cat_search`·`m360_cat_search` · `m390_cat_search_filter`(필터 유지) · `before_m390_sitelist`·`before_d1280_sitelist`(이름 잘림) ↔ `m390_site_list`·`d1280_site_list`·`m390_site_list_red` · `m390_site_card`(운영·예약·요금·교통).

### 남긴 판단
- **검색 중 필터를 접는 것**은 기능을 숨기는 게 아니라 순서를 바꾸는 것입니다 — 필터 값은 그대로 적용되고 「필터 열기」 한 번이면 돌아옵니다. 390에서 필터 264px가 결과를 화면 밖으로 밀어내고 있었습니다.
- **접기는 폭과 무관하게** 합니다. 처음에는 ≤640px만 접었지만 실측해 보니 1024×768에서 카드가 **36px만** 보였습니다 — 필터 200px가 결과를 밀어내는 정도는 화면 높이가 정합니다(1280×800도 카드 67px).
- **명소 목록을 1열로** 한 것은 이름 때문입니다. 3열 칸(104px)에서는 34곳 중 34곳이 「…」로 잘렸고, 이름 없이 점수만 남은 목록은 고르는 데 쓸 수 없습니다. 목록이 길어지는 대신 **거리·Bortle·해발**을 함께 적어 스크롤 한 번의 값어치를 높였습니다.
- **지도 카드에 운영·예약·요금·교통을 넣은 것**은 카드 목록(34장, 모바일 18,780px)까지 내려가지 않게 하려는 것입니다. 값은 data.js의 공식 안내 그대로입니다.
- 실브라우저에서 함께 살폈지만 **고치지 않은 것**: 🍪 떠다니는 쿠키가 목록 위를 지날 때 반투명해져 글자 끝을 스칩니다(v3.156 설계 유지 · 다음 회차 후보 계속).

## 2026-12-15 23시 야간 대규모 업데이트 (44.23) — 📱 휴대폰 「오늘 밤 행성」을 카드로 · 🎯 「관측」을 실제 어두운 시간으로 · 🎨 마감 · ✍️ 문구 단순화 — 「v3.171」

23시 야간 회차. 「오늘 밤 행성」 표를 실브라우저로 열어 보니 두 가지가 어긋나 있었습니다. ① 390 화면에서 표가 560px 라 **「관측」 배지와 🎯 찾기가 화면 오른쪽 밖**에 있었고(관측 열 끝 515px · 찾기 575px vs 보이는 폭 360px), 가로로 밀 수 있다는 안내도 없었습니다. ② 「관측」 판정이 **실제 어두운 시간과 무관**했습니다 — 12/15 밤 수성은 07:00에 떠서 16:32에 지는, 어두운 시간(18:49~06:06)에는 한 번도 지평선 위로 오지 않는 행성인데 표에는 「새벽」으로 적혀 있었습니다.

### ① 📱 좁은 화면에서는 같은 표를 카드로 — 관측·찾기가 화면 안에
- **≤560px**: 표를 카드 7장으로 펼칩니다. 한 장에 **이름 · 관측 배지 · 🎯 찾기**(첫 줄) → **등급 · 고도 · 방위**(둘째 줄) → **출 · 남중 · 몰**(셋째 줄) → **판정 근거 한 줄**(넷째 줄).
- 390·360 실측: 표 가로 스크롤 **0**(`scrollWidth == clientWidth`), 🎯 버튼 **64×30px**가 오른쪽 끝 349px(390)·319px(360)에 들어옵니다. 문서 가로 넘침 0.
- **시지름만 접었습니다** — 360에서 10열을 모두 넣으면 넘칩니다. 등급·고도·방위·출·남중·몰이 「볼 수 있나 · 지금 어디 · 언제」에 먼저 답합니다. 데스크톱 표에는 그대로 있습니다.
- 지평선 아래는 카드에서 **「고도 지평선↓」**, 넓은 화면 표에서는 예전처럼 **「—」**.
- 768·1024 실측: 표 그대로(머리 보임 · `table-row`)이고 **가로 스크롤 0**(표 620px < 694·670px).

### ② 🎯 「관측」 판정 — 출 시각이 아니라 **어두운 시간**으로
- 예전: 출 시각의 시간대(1~11시)만 보고 「새벽」, 지는 시각이 15시 이후면 「초저녁」. 그래서 낮에만 떠 있는 행성도 「새벽」이 됐습니다.
- 지금: 그 밤의 **천문박명~새벽을 5분 간격**으로 훑어(`planetNightWindows`) ① 어두운 시간에 고도 **8° 이상**이면 그 **가장 좋은 시각**으로 「초저녁(12~20시) · 밤중(21~01시) · 새벽(02~05시)」 ② **박명 띠에서만** 5° 위로 오면 「박명」 ③ 낮에만 떠 있으면 「어려움」.
- 12/15 23시(서울) 결과: **수성 어려움**(출 07:00 · 몰 16:32(낮)) · **금성 새벽**(가장 좋은 때 06:04 · 22°) · **화성 새벽**(05:34 · 64°) · **목성 낮음**(14°) · **토성 좋음**(25°) · **천왕성 좋음**(72°).
- 판정 근거는 배지 title(넓은 화면)과 **카드 아래 한 줄**(좁은 화면)에 함께 적습니다 — 「오늘 밤 어두운 시간에는 지평선 위로 오지 않습니다 · 출 07:00 · 몰 16:32(낮)」.
- 계산은 7행 × 약 150표본 ≈ **3ms**(실측 630표본 1.5ms)라 한 밤·한 관측지 단위로 기억합니다.

### ③ 🎨 디자인·UI 마감
- 카드에 **위쪽 가는 빛 한 줄 + 안쪽 1px 하이라이트 + 깊은 그림자** — 「시간대별로 무엇을 볼까」 칸과 같은 결.
- 첫 줄은 이름(왼쪽) … 관측 배지 · 🎯 찾기(오른쪽 정렬), 값 줄은 등급·고도·방위 / 출·남중·몰로 나눠 시선이 왼쪽에서 오른쪽으로 읽힙니다.
- 배지는 3px 9px 알약, 🎯 는 「🎯 찾기」로 이름을 붙여 30px 터치 높이. 숫자는 `tabular-nums`.
- 레드라이트: 카드 면·테두리·빛줄 실측 **파란 우세 0**(붉은 톤 유지).

### ④ ✍️ 문구 단순화 (숫자·조건은 그대로)
- 도감 안내 **65 → 56자**: 「대표 천체·**내장 도감**·확장 성도(OpenNGC·IC·외계행성)·HYG 별·별자리 88개를 한 목록에서 **함께** 찾습니다.」 → 「대표 천체·확장 성도(OpenNGC·IC·외계행성)·HYG 별·별자리 88개를 한 목록에서 찾습니다.」
- 관측 명소 안내 **93 → 85자**: 「**어둠(Bortle)**·해발·운영시간·요금·예약 **방식과** 주차·화장실·계절 요령을 …」 → 「**Bortle**·해발·운영시간·요금·예약·주차·화장실·계절 요령을 …」(바로 뒤 문장이 Bortle을 이미 설명합니다).

### ⑥ 🔍 전수 점검 (수정 전 v3.170 실서버 → 수정 뒤 로컬)
- **20개 화면 × 5기기(360·390·768·1024·1280)**: 가로 넘침 **0** · 콘솔 오류 **0** · 깨진 이미지 0 · 빈 링크 0 — 수정 전(v3.170 실서버)과 수정 뒤 모두 **문제 묶음 0**.
- **관측 명소 34곳 URL 전수**: 정상 **28** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 404 2(영양 반딧불이천문대·영천 보현산천문과학관) · 응답 없음 2(김해천문대·부산시민천문대) — **직전 회차와 같아 주소를 바꿀 근거가 없습니다**.
- **Supabase `pending_moderation_count()`**: 게시판 0 · 댓글 0 · 사진 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 은 관리자 결정 대기로 그대로 두었습니다.

### ⑦ ✅ 검증·배포
- 새 검사 `tools/test_v3171.py` **40검사** — 판·소스 계약 10 · 모바일 카드 10 · 판정 정확성 9 · 넓은 화면 6 · 레드라이트·회귀 3+2. **로컬 40/40**.
- 회귀(로컬): `test_v3170` **37/37** · `test_v3169` **40/40** · `test_v3168` **38/38** · `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3165` **22/22** · `test_v3150` **107/107** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- 판 표기가 바뀐 옛 검사 하나를 사실에 맞게 고쳤습니다 — `test_v3170` A13 「index.html 정적 판 표기」를 **v3.170 이상**으로.
- `sw.js` 캐시 **`2026-12-15.6`** · 앱 **`v3.171`** · 공지 재생성(**143개**) · 커밋 **`b84731e`**(검사) · **`0a46268`**(제품) · **`21ab6b4`**(README·공지). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.171` + `2026-12-15.6`** 실서버 확인.
- 스크린샷 `screenshots/v3171/` — `before_m390_planet`·`before_d1280_planet`(v3.170 · 관측·찾기가 화면 밖) ↔ `m390_planet`·`m360_planet`(카드) · `m390_card1`·`m390_card2`(한 장 확대) · `m390_planet_red`(레드라이트) · `m390_planet_aim`(🎯 → 라이브) · `d1280_planet`·`t768_planet`(표).

### 남긴 판단
- **좁은 화면에서 시지름을 접은 것**은 정보 손실이 아니라 순서 문제입니다 — 360에서 10열을 넣으면 「관측·찾기」가 다시 화면 밖으로 밀립니다. 등급·고도·방위·출·남중·몰이 먼저입니다.
- **「관측」 고도 문턱은 8°**입니다(관측 계획의 20°와 다름). 표는 「볼 수 있나」를, 시간대별 계획은 「가장 좋은 대상인가」를 답하기 때문입니다.
- **박명 판정은 5° 이상 20분**일 때만 붙입니다 — 수성처럼 해 뜨기 직전 40분만 4°로 스치는 경우는 「어려움」으로 두고 출·몰 시각을 근거로 적었습니다.
- 실브라우저에서 함께 살폈지만 **고치지 않은 것**: 🍪 떠다니는 쿠키가 표·카드 위를 지날 때 반투명해져 글자를 완전히 비키지는 않습니다(v3.156 설계 유지 · 다음 회차 후보).

## 2026-12-15 21시 야간 대규모 업데이트 (44.22) — 🕘 「시간대별로 무엇을 볼까」가 한 천체에 몰리지 않게 · 🎨 계획 칸 마감·「지금」 칸 · ✍️ 문구 단순화 — 「v3.170」

21시 야간 회차. 「오늘 밤」 화면의 **시간대별로 무엇을 볼까**를 실브라우저로 열어 보니, 12/15 밤 계획이 **19·20시 안드로메다 은하 → 21~03시 쌍둥이자리 유성우 하나**로 채워져 있었습니다. 칸마다 그 시각 1등만 따로 뽑았기 때문입니다 — 「시간대별 계획」이라면서 **일곱 칸이 같은 천체**였고, 그 사이에 더 잘 보이는 플레이아데스·목성·오리온 자리는 아예 나오지 않았습니다.

### ① 🕘 계획이 밤을 따라가게 — 이 밤 1순위는 「그 천체가 가장 좋은 시각」 한 칸에만
- 예전: `renderHourlyPlan()` 이 한 시간마다 `recommend(c, 2, 1, {jd})` 로 **그 시각 1등 하나만** 뽑았습니다. 유성우처럼 밤새 점수가 높은 천체가 있으면 나머지 대상은 영영 나오지 않습니다.
- 지금: ① 밤 전체에서 가장 값이 큰 **(천체·시각)** 을 `crown` 으로 잡아 **그 천체가 가장 좋은 시각 한 칸**을 먼저 채웁니다 ② 나머지 시각은 **고도 20° 이상** 후보 중 **아직 계획에 없는 천체**(그 시각 1등의 **50% 이상**인 것만)로 채웁니다 ③ 그럴 만한 후보가 없을 때만 같은 천체를 잇고 **「이어서」** 로 밝힙니다.
- 12/15 밤 결과 — **9칸 9종**: 안드로메다 은하(19) → 페르세우스 이중성단(20) → 플레이아데스 성단(21) → 알데바란(22) → 베텔게우스(23) → 쌍둥이자리 산개성단(00) → 목성(01) → **쌍둥이자리 유성우(02 · 복사점 남동 83°)** → 벌집성단(03).
- 12/22(작은곰자리 유성우 극대일)도 **9칸 9종**: 안드로메다 → 토성 → 플레이아데스 → 알데바란 → 베텔게우스 → M35 → 리겔 → 벌집성단 → 목성.
- **왜 「1순위는 그 천체의 최고 시각」인가**: 유성우는 복사점이 가장 높은 때가 가장 좋은데, 예전 방식은 21시(복사점 26°)에 잡아 두고 밤새 그대로였습니다. 이제 02시(복사점 83°)에 한 번만 나옵니다.
- **고도 20°를 실제로 적용**했습니다 — 예전 안내문은 「고도 20° 이상 … 우선」이라고 적었지만 코드는 점수로만 우대했습니다.

### ② 🎨 디자인·UI 마감
- 계획 칸: **위쪽 가는 빛 한 줄 + 안쪽 1px 하이라이트 + 더 깊은 그림자** — 사이트의 다른 카드와 같은 결(390·1280 실측).
- **「지금」 칸**: 지금 시각 칸은 금색 테두리·글로우와 **「지금」 알약**으로 표시합니다(12/15 21시 실측 — 21:00 칸 하나).
- **「달 없음」은 accent-2 톤**으로 — 어두운 시간이 바로 읽힙니다. 「이어서」는 회색 알약 + 흐린 천체 이름.
- 천체 이름 `text-wrap: balance`, 시각 `tabular-nums`, 마우스에서 칸 테두리 한 단계 밝게.
- 레드라이트: 칸 배경·`::before` 빛줄·시각·달 문구 실측 **파란 우세 0**(붉은 톤 유지).

### ③ ✍️ 문구 단순화 (숫자·조건은 그대로)
- 패널 부제 **27 → 21자**: 「일몰부터 새벽까지, 그 시각 가장 잘 보이는 대상」 → **「정시마다 그 시각 가장 잘 보이는 천체」**.
- 발치 안내 **52 → 48자**: 「각 시간은 정시 기준이며, 고도 20° 이상이고 달빛 영향을 덜 받는 대상을 우선 골랐습니다.」 → **「정시 기준 · 고도 20° 이상 우선 · 같은 천체가 이어지면 「이어서」로 표시합니다.」**
- 관측 명소 지도 카드의 조사 오류 — 「📍 이 **명소으로** 관측지 변경」 → **「📍 이 명소로 관측지 변경」**(지역 카드는 예전 그대로 「이 지역으로 관측지 변경」).

### ④ 🔍 전수 점검 (수정 전 v3.169 실서버 → 수정 뒤 로컬·실서버)
- **20개 화면 × 5기기(360·390·768·1024·1280)**: 가로 넘침 **0** · 콘솔 오류 **0** · 깨진 이미지 0 · 빈 링크 0 — 수정 전(v3.169 실서버)과 수정 뒤 모두 **문제 묶음 0**.
- **관측 명소 34곳 URL 전수**: 정상 **29** · 404 2(영양 반딧불이천문대·영천 보현산천문과학관) · 응답 없음 2(강화 마니산·김해천문대) · 방화벽 차단 1(제주별빛누리공원). 부산시민천문대는 이번에 **200**으로 응답했습니다(직전 회차 「응답 없음」) — 주소를 바꿀 근거는 없습니다.
- **Supabase `pending_moderation_count()`**: 게시판 0 · 댓글 0 · 사진 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 은 관리자 결정 대기로 그대로 두었습니다.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3170.py` **37검사** — 판·소스 계약 13(왕관 한 칸·중복 건너뛰기·고도 20°·「이어서」·지금 칸·키보드·문구·조사·단일 파일판) · 계획 흐름 13(9칸·중복 0·9종·유성우 한 번·방향·달·폭·「지금」 칸·눌러 상세·Enter 상세) · 기기·레드라이트 7(1280 3열·360/768 넘침 0·붉은 톤·12/22 밤) · 문구 2 · 회귀 2. **로컬 37/37 · Vercel 37/37 · GitHub Pages 37/37**.
- 회귀(실서버 Vercel): `test_v3169` **40/40** · `test_v3168` **38/38** · `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3165` **22/22** · `test_v3150` **107/107** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- 판 표기가 바뀐 옛 검사 하나를 사실에 맞게 고쳤습니다 — `test_v3169` A12 「index.html 정적 판 표기」를 **v3.169 이상**으로.
- `sw.js` 캐시 **`2026-12-15.5`** · 앱 **`v3.170`** · 공지 재생성(**142개**) · 커밋 **`0dc804b`**(검사) · **`4cc42f3`**(제품) · **`3606e5b`**(README·공지). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.170` + `2026-12-15.5`** 실서버 확인.
- 스크린샷 `screenshots/v3170/` — `before_m390_hourly`·`before_d1280_hourly`(v3.169 · 유성우가 7칸) ↔ `m390_hourly_plan`·`d1280_hourly_plan`(v3.170 · 9칸 9종) · `m390_hourly_1222`(극대일 밤) · `m390_hourly_detail`(칸에서 상세 열기) · `m390_hourly_red`(레드라이트) · `m390_site_card` · `r_*`(실서버).

### 남긴 판단
- **천체 이름이 두 줄로 접히는 칸이 생겨도** 3열 그리드가 행 높이를 맞춰 주므로(1280 실측 칸 폭 136px 넷) 줄맞춤은 유지됩니다. 글자를 줄여 한 줄에 넣으면 이름이 읽히지 않습니다.
- **「이어서」는 정직한 표시**입니다 — 다른 후보가 없을 때만 붙습니다. 12/15·12/22 밤에는 0칸이었고, 그래서 유성우는 **가장 좋은 한 시각**에만 나옵니다. 「밤새 봐도 좋다」는 정보는 그 천체의 상세 창(활성 기간·복사점 고도)이 맡습니다.
- **고도 20° 문턱은 후보가 없을 때만 풉니다** — 그래야 계획이 「지평선 근처」로 채워지지 않습니다.
- 실브라우저에서 함께 살폈지만 **고치지 않은 것**: ① 떠다니는 🍪 쿠키가 계획 칸 위를 지날 때 반투명해지지만 글자를 완전히 비키지는 않습니다(다음 회차 후보) ② 시간대별 계획의 장비 단계는 예전처럼 쌍안경(2단계) 기준입니다 — 「오늘 밤 추천 천체」의 장비 탭과는 별개 동작입니다.

## 2026-12-15 19시 야간 대규모 업데이트 (44.21) — 🎯 퀴즈 「틀린 문제 다시 풀기(복습)」 · 🎨 결과 카드·버튼 위계 마감 · ✍️ 문구 단순화 — 「v3.169」

19시 야간 회차. 이번에는 전천 지도 · 라이브 하늘 · 통합 도감 · 관측 명소 지도 · 학습관 · 자료관 · 퀴즈를 실브라우저(390·1280)로 열어 화면과 동작을 살폈습니다. 그중 **도감 > 퀴즈**의 결과 화면이 「틀린 문제만 다시 보면 완성입니다」라고 말하면서 **틀린 문제를 다시 풀 방법은 주지 않았습니다** — 다시 하려면 「같은 설정 다시」로 새 문제를 뽑아야 했고, 방금 틀린 문제는 다시 만날 수 없었습니다. 이번 판은 그 약속을 실제 동작으로 채웠습니다.

### ① 🎯 퀴즈 「틀린 문제 다시 풀기」 — 결과 화면에서 틀린 문제만 모아 한 번 더
- 결과 화면의 첫 버튼이 **「❌ 틀린 N문제 다시 풀기」** 입니다(한 줄 전체 폭). 누르면 방금 틀린 문제만 **같은 순서로** 다시 풉니다.
- 복습 화면은 머리줄이 **「복습 1 / 5」**, 문맥이 **「오답 복습 · 대표 도감 · 쉬움」**, 진행바 `aria-label` 이 **「복습 진행」** 이고, **「틀린 문제만 다시 풉니다 — 최고 기록·랭킹에는 들어가지 않습니다.」** 안내가 붙습니다.
- 남은 문제가 있으면 결과가 **「아직 틀린 천체 2개」 + 「❌ 틀린 2문제 또 풀기」** 로 이어지고(몇 번이든), 모두 고치면 **「틀린 5문제를 모두 고쳤습니다. 이제 오늘 밤 하늘에서 찾아보세요.」**
- **기록 보호**: 복습 판은 `saveBestRec()` 을 부르지 않고 랭킹 등록 폼도 만들지 않습니다. 5문제를 모두 틀린 판(기록 0점)을 복습에서 **5/5 로 고쳐도 `bw.quiz.best2` 값이 그대로**임을 검사에서 확인했습니다.
- 틀린 천체 목록 머리말에 개수 pill(**「틀린 천체 5개」**)을 붙여 남은 문제 수가 바로 읽힙니다.

### ② 🎨 디자인·UI 마감
- 결과 카드에 **위쪽 가는 빛 + 더 깊은 그림자**(사이트의 다른 카드와 같은 결). 복습 결과 카드는 테두리를 한 단계 밝혀 「연습」임을 구분합니다.
- 행동 위계: 복습 버튼이 **한 줄 전체**를 차지하고 「같은 설정 다시」·「범위·난이도 바꾸기」는 고스트로 아래 줄 — 390 실측 복습 버튼 324px = 행동 줄 폭 324px, 1280 은 682px.
- 점수·개수에 `font-variant-numeric: tabular-nums` — 값이 바뀌어도 자리가 흔들리지 않습니다.

### ③ ✍️ 문구 단순화 (숫자·조건은 그대로)
- 처음 화면 안내 **87자 → 81자** — 「문제 범위와 난이도를 따로 고릅니다. 문제는 지금 도감에 들어 있는 실제 천체에서 만들어지고, 틀려도 결과 화면에서 그 천체를 바로 찾아가 볼 수 있습니다.」 → 「**범위·난이도·문항 수**를 따로 고릅니다. 문제는 도감의 실제 천체로 만들고, **틀린 문제는 결과 화면에서 다시 풀거나** 그 천체를 찾아갈 수 있습니다.」(없던 「문항 수」와 새 동작을 넣고도 짧아졌습니다)
- 결과 메시지에 숫자를 넣어 구체화 — 「아주 좋습니다. 틀린 문제만 다시 보면 완성입니다」 → **「아주 좋습니다. 틀린 3문제만 다시 풀면 완성입니다.」**
- 복습 결과 — 「틀린 5문제 중 3문제를 고쳤습니다. **남은 2문제를 다시 풀어 보세요.**」

### ④ 🔍 전수 점검 (수정 전 v3.168 실서버 → 수정 뒤 로컬)
- **20개 화면 × 5기기(360·390·768·1024·1280)**: 가로 넘침 **0** · 콘솔 오류 **0** · 깨진 이미지 0 · 빈 링크 0 — 수정 전(v3.168 실서버)과 수정 뒤 모두 **문제 묶음 0**.
- **관측 명소 34곳 URL 전수**: 정상 **28** · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 404 2(영양 반딧불이천문대·영천 보현산천문과학관) · 응답 없음 2(김해천문대·부산시민천문대) — **직전 회차와 완전히 같아 주소를 바꿀 근거가 없습니다**.
- **Supabase `pending_moderation_count()`**: 게시판 0 · 댓글 0 · 사진 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 은 관리자 결정 대기로 그대로 두었습니다.
- 실브라우저에서 함께 살핀 것(고치지 않은 것): 자료관 카드 제목은 원문(영어) 그대로 두는 것이 사이트 방침이고, 달력 칸의 ↓·↑ 시각 표기도 기존 계약(테스트)과 맞아 손대지 않았습니다.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3169.py` **40검사** — 판·소스 계약 12(복습 판 함수·기록 제외·랭킹 제외·단일 파일판) · 복습 흐름 17(결과 버튼·첫 기록 문구·복습 화면·같은 문제·남은 문제·모두 고침·기록 불변·처음 화면 복귀) · 기기·레드라이트 9(1280 위계·360/768/1280 넘침 0·붉은 톤) · 회귀 2. **로컬 40/40 · Vercel 40/40 · GitHub Pages 40/40**.
- 회귀(실서버 Vercel): `test_v3168` **38/38** · `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3150` **107/107** · `test_v3165` **22/22** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**. 로컬도 같은 값.
- `test_quiz_v2` 는 64 통과 · 3 실패인데, **v3.168 실서버에서도 똑같이 3 실패**로 재현되어 이번 판과 무관합니다(옛 저장 키 `bw.quiz.best` 를 보는 v2 시절 검사 — 지금 앱은 `bw.quiz.best2` 를 씁니다). 손대지 않았습니다.
- 「새 최고 기록입니다!」 문구도 사실에 맞췄습니다 — 그 조합의 **첫 판(0/5 포함)에는 「이 조합의 첫 기록입니다.」**, 앞선 기록을 넘었을 때만 「새 최고 기록입니다!」.
- `sw.js` 캐시 **`2026-12-15.4`** · 앱 **`v3.169`** · 공지 재생성(**141개**) · 커밋 **`6d3cbd5`**(제품·검사). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.169` + `2026-12-15.4`** 실서버 확인.
- 스크린샷 `screenshots/v3169/` — `before_m390_quiz_done`·`before_d1280_quiz_done`(v3.168 · 복습 버튼 없음) ↔ `after_*_quiz_done`(v3.169 · 「❌ 틀린 5문제 다시 풀기」) · `after_m390_quiz_review_play`(복습 1 / 5) · `after_m390_quiz_review_partial`(아직 틀린 천체 2개) · `after_m390_quiz_review_fixed`(모두 고침) · `after_m390_quiz_done_red`·`after_m390_red_*`(레드라이트) · `remote_*`(실서버).

### 남긴 판단
- **복습 판은 기록·랭킹에서 완전히 빼 두었습니다.** 5문제를 모두 틀린 판을 복습에서 5/5 로 고치면 「최고 기록」이 5점으로 덮여, 첫 판의 진짜 성적이 사라집니다. 복습은 연습이므로 `saveBestRec`·`sendScore` 를 부르지 않고, 화면에도 「복습은 최고 기록·랭킹에 들어가지 않습니다」라고 적었습니다.
- **틀린 천체 목록은 그대로 두었습니다**(도감·🎯 라이브뷰 찾기 버튼 유지). 복습이 생겨도 「그 천체를 직접 열어 보는」 길은 남겨야 합니다.
- 실브라우저에서 함께 살폈지만 **고치지 않은 것**: ① 자료관 카드 제목이 NASA 원문(영어 대문자 캡션)인 것은 사이트가 「제목·설명은 원문 그대로」라고 밝힌 방침입니다 ② 밤하늘 달력 칸의 ↓·↑ 시각 표기는 기존 검사 계약과 맞고, 확대하면 읽힙니다 ③ 전천 지도의 딥스카이 미표시는 2026-11-29 남현님 요청(초록 표시 제거)을 그대로 지킨 것입니다.

## 2026-12-15 17시 야간 대규모 업데이트 (44.20) — ✨ 「오늘 밤」 빠른 칩이 오늘 날짜로 다시 계산됩니다 · 🎛 칩 두 줄·타이포·요약 카드 마감 · 태블릿 관측지 3줄 정리 · 문구 단순화 — 「v3.168」

17시 야간 회차. 12시 점검에서 「✨ **12/14** 쌍둥이자리」처럼 **절정일이 지난 고정 날짜 칩**이 오늘 밤 화면에 그대로 남아 있는 것을 찾았습니다. 오늘(12/15) 밤 화면인데 칩은 어제 밤을 가리키고 있었습니다. 칩을 **오늘 날짜 기준으로 계산**하도록 바꾸고, 회차 과제대로 화면 마감과 문구를 함께 다듬었습니다.

### ① ✨ 「오늘 밤」 빠른 칩 — 날짜를 박아 두지 않고 **오늘 이후 일정**에서 채웁니다
- 예전: `index.html` 에 `data-preset="gem"` 「12/14 쌍둥이자리」·`data-preset="qua"` 「1/4 사분의자리」가 **날짜째 박혀** 있었고, `applyPreset()` 도 `2026-12-14`·`2027-01-03` 을 그대로 썼습니다. 그날이 지나면 지난 밤을 가리키는 칩이 남습니다.
- 지금: `app.js` 의 `quickChipPlan()` 이 **D.events(2026~2027 천문 캘린더)** 에서 오늘 이후 가장 가까운 **유성우**와 **주목할 행성·달 현상**을 골라 칩의 이름·날짜를 채웁니다. 오늘(12/15)은 「☄️ 12/22 작은곰자리」·「🌕 12/24 보름달」.
- **지나면 저절로 다음 일정으로**: 12/22 가 지나면 「☄️ 1/4 사분의자리」(12/23·12/25 검증) · 12/24 보름달이 지나면 「🪐 1/4 금성 서방 최대이각」 · 캘린더가 끝난 뒤(2027-12-25)에는 **해마다 같은 극대일 표**(IMO 유성우 달력)로 「☄️ 1/3 사분의자리」가 이어집니다. 날이 바뀌어 앱으로 돌아오면(`visibilitychange`) 다시 채웁니다.
- **칩이 가리키는 밤**: 그 현상을 가장 잘 보는 밤입니다. 극대 시각이 새벽(00~05시)이면 그 밤은 전날 저녁부터이므로 하루 앞당깁니다 — 「1/4 사분의자리」 칩은 **밤 날짜 1/3 · 03:00**(화면 「1월 4일 03:00」)으로 열립니다(v3.139 의 새벽 규칙 그대로). `data.js` 의 사분의자리·수성 최대이각·2027 쌍둥이자리·2027 작은곰자리에는 `night`·`at` 로 그 밤을 적어 두었습니다.
- 칩 설명(title·aria)에 **현상 이름과 기준 시각**이 함께 있습니다 — 「작은곰자리 유성우 극대 — 12월 22일 22:00 기준으로 엽니다」.
- `gem`·`qua` 는 옛 이름으로 남겨 두어 `OneulBam.applyPreset('qua')` 같은 옛 호출도 같은 칸으로 동작합니다(칩 버튼은 이제 없습니다).

### ② 🎛 디자인·UI 마감 — 칩 두 줄 · 알약 층 · 숫자 고정폭 · 카드 깊이 · 태블릿 관측지 3줄
- **칩이 다섯 개가 되어 폰에서 마지막 칩이 늘 화면 밖**이었습니다(390 실측: 「12/1…」에서 잘림). `layout-mobile.css` 의 한 줄 가로 스크롤을 **두 줄 접기(flex-wrap)** 로 바꿔 **다섯 칩이 스크롤 없이 모두 보입니다** — 390 실측 칩 줄 86px(오른쪽 끝 165·297px), 360·375 는 글자·여백을 한 단계 줄여 두 줄·오른쪽 끝 335px(넘침 0).
- 알약 마감: 납작한 한 장 → **위쪽에 얇은 빛을 얹은 두 겹 그라데이션** + 안쪽 1px 하이라이트. 누르면 `scale(.97)`, 마우스에서는 1px 떠오름. 켜진 칩은 accent 면에 **은은한 글로우**.
- 타이포: 「오늘 밤」 제목·절 제목에 `text-wrap: balance`(줄바꿈 고르게), 점수·시각·날짜 같은 숫자에 `font-variant-numeric: tabular-nums`(값이 바뀔 때 흔들리지 않게).
- 「오늘 밤」 요약 카드: 위쪽에 **가는 빛 한 줄**과 더 깊은 그림자로 한 겹.
- **태블릿(≤1150px) 관측지 칸**: 예전 배치는 「시·도 | 시·군·구」 다음 줄에 **내 위치 | 날짜**, 그 다음 줄에 시각만 놓여 날짜와 시각이 서로 다른 줄에 어긋났습니다. 이제 **「시·도 | 시·군·구」 → 「날짜 | 시각」 → 「내 위치」** 로 가지런합니다(768·900·1024 실측).
- 레드라이트 계약 유지: 파란 우세 면 0 · 글자 대비 미달 118/4,748(직전 114, 같은 수준) · 칩도 붉은 톤.

### ③ ✍️ 문구 단순화 — 숫자·조건은 그대로, 군더더기만
- 첫 화면 설명 54자 → **42자**: 「…지금 떠 있는 천체·촬영 설정까지 한 번에 계산합니다」 → 「…촬영 설정을 한 번에 계산합니다」. (아래 카드가 실제로 보여 주는 값을 그대로 말합니다)
- 낮 안내 61자 → **47자**: 「아래 고도·추천은 지금 하늘 기준이에요. 밤에 볼 대상을 보려면 시각을 바꿔 주세요」 → 「아래는 지금 하늘 기준이에요. 밤하늘은 시각을 바꿔 보세요」. 「🌙 오늘 밤 22:00로 보기」 버튼은 그대로.

### ④ 🔍 전수 점검 (수정 전 v3.167 실서버 → 수정 뒤 로컬·실서버)
- **20개 화면 × 5기기(360·390·768·1024·1280)**: 가로 넘침 **0** · 콘솔 오류 **0** · 깨진 이미지 0 · 빈 링크 0 — 수정 전(v3.167 실서버)과 수정 뒤 모두 **문제 묶음 0**.
- **관측 명소 34곳 URL 전수**: 정상 28 · 방화벽 차단 2(강화 마니산·제주별빛누리공원) · 404 2(영양 반딧불이천문대·영천 보현산천문과학관) · 응답 없음 2(김해천문대·부산시민천문대) — **직전 회차와 완전히 같아 주소를 바꿀 근거가 없습니다**.
- **Supabase 대기 건수**: 게시판 0 · 댓글 0 · 사진 0. 공개 글 1(시드)·사진 1(시드 「소세지」)·댓글 0 은 관리자 결정 대기로 그대로 두었습니다.

### ⑤ ✅ 검증·배포
- 새 검사 `tools/test_v3168.py` **38검사** — 판·소스 계약 10(고정 날짜 칩 0·오늘 이후 필터·연간 표·`night`/`at`·두 줄 칩 줄·단일 파일판) · 칩 최신화 12(5칩·D.events 일치·지난 날짜 0·설명·390 화면 안·눌러 이동·레드라이트·1280 한 줄) · **날이 바뀌면** 12(가짜 시계 12/23·12/25·2027-08-20·2027-12-25 + 사분의자리 밤 규칙) · 회귀 2. **로컬 38/38 · Vercel 38/38 · GitHub Pages 38/38**.
- 회귀(실서버 Vercel): `test_v3167` **30/30** · `test_v3166` **56/56** · `test_v3150` **107/107** · `test_v3165` **22/22**(레드라이트 대비 미달 119/4,747 — 직전 114, 기준 150 이하) · `test_v3139` **74/74**(로컬·실서버) · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- 칩 계약이 바뀐 옛 검사를 사실에 맞게 고쳤습니다 — `test_v3139` E7/E8(고정 「1/4 사분의자리」 칩 → 「다음 유성우」 칩, 그 칩이 사분의자리를 가리킬 때는 예전 그대로 1/4 03:00·카드 점수는 그 시각 칸) · `flows_a_v3125` 프리셋 목록(gem·qua → meteor·event) · `test_v3167` B4 판 번호는 「v3.167 이상」으로.
- `sw.js` 캐시 `2026-12-15.3` · 앱 `v3.168` · 공지 재생성(**140개**) · 커밋 **`e139bfc`**(제품·검사). Vercel·GitHub Pages 모두 **HTTP 200 + `v3.168` + `2026-12-15.3`** 실서버 확인.
- 스크린샷 `screenshots/v3168/` — `before_*_today`(v3.167 · 「12/14 쌍둥이자리」) ↔ `after_*_today`(v3.168 · 「12/22 작은곰자리」·「12/24 보름달」) · `after_m390_chips_5`(두 줄) · `after_m390_chips_red` · `after_d_768_today`(관측지 3줄) · `after_m390_quad_chip`(가짜 시계) · `remote_*`(실서버).

### 남긴 판단
- 칩을 **두 개만** 채웁니다(다음 유성우 + 다음 주목 현상). 유성우 칩을 둘 두면 「이번 주말·별 보기 좋은 날」과 겹쳐 폰 두 줄이 꽉 차고, 무엇보다 **다른 종류의 일정**이 섞여야 「오늘 밤」 화면이 살아 보입니다.
- 「주목 현상」은 행성·달만 고릅니다(계절·일식·월식 제외). 동지·춘분은 날짜만 알려 줄 뿐 그 밤에 볼 것이 달라지지 않고, 일식·월식은 `visible: false`(한국에서 안 보임)가 섞여 있습니다.
- 사분의자리처럼 **극대가 낮인 유성우**는 `data.js` 에 `night`·`at` 로 관측 밤을 적었습니다. 본문에 적힌 시각을 코드가 다시 해석하게 두면 오독하기 쉽습니다.
- `test_v3139` E9(「동지 05:50」 카드 점수 = 05시 칸)는 **구름 예보가 갱신되는 순간에 1점 어긋날 수 있습니다**(v3.167 배포본에서도 29 ↔ 30 확인). 이번 회차 검사는 로컬·실서버 모두 통과했습니다.

## 2026-12-15 13시 긴급 수정 (44.19) — 🔗 더보기 「화면」 바 공유 버튼이 아무 일도 안 하던 것 · 🔔 모바일 안내가 하단 탭 바에 붙어 있던 것 · 🌙 달 나이(월령) 0.84일 어긋남 — 「v3.167」

남현님 아이폰 실기기 제보(2026-12-15 13:01 · v3.166 사진): **☰ 더보기 맨 아래 「화면」 바의 [🔗 공유] 를 눌러도 아무 일이 일어나지 않았습니다.** 12시 낮 정기 점검에서 이 버튼과 안내(토스트) 자리를 재어 보니, 버튼은 눌리는데 **결과가 눈에 보이지 않는 구조**였습니다. 같은 회차 점검에서 달 나이(월령)가 최대 0.84일 어긋나는 것도 찾아 함께 고쳤습니다.

### ① 🔗 「화면」 바 공유 — 누르면 위쪽 「패럴랙스 공유하기」와 같은 **공유 카드**가 열립니다
- 원인: 이 버튼은 숨은 머리말 「공유」(`#btnShareTop`)를 대신 눌러 **오늘 밤 플랜 글 복사**만 했습니다. 그런데 ① 아이폰 홈 화면 앱(PWA)에서는 비동기 콜백 안의 `execCommand('copy')` 가 손짓 만료로 막혀 복사가 되지 않고 ② 안내 토스트는 하단 탭 바에 붙어 있어 **무엇이 일어났는지 보이지 않았습니다** — 사용자에게는 「메뉴만 닫힘」입니다.
- 고침(`layout.js`): 「화면」 바의 🔗 공유를 누르면 메뉴를 닫고 `OneulBam.shareCard()` 로 **공유 카드**(QR 25×25 · 링크 복사 · 공유 시트)를 엽니다. 버튼 설명도 「PARALLAX 공유 — QR 코드 · 링크 복사 · 공유 시트」로 사실에 맞췄습니다. `app.js` 가 `shareCard` 를 공용 API 로 내보냅니다(위쪽 「패럴랙스 공유하기」와 같은 창).
- 머리말 「공유」(`#btnShareTop`)는 데스크톱에서 그대로 **플랜 글 복사**입니다(v3.119 계약 유지).

### ② 🔔 모바일 안내(토스트)가 하단 탭 바 위로
- `html[data-layout="mobile"] .toast { bottom: 86px }` → **`calc(86px + env(safe-area-inset-bottom, 0px))`**. 아이폰 홈 화면 앱의 안전 영역(34px)까지 더해 탭 바(약 94px)를 덮지 않습니다. 실측 390: 토스트 아래 86px · 탭 바 꼭대기 783 · **겹침 0**(today·sites·board) · 데스크톱은 그대로 26px.
- 복사가 막혔을 때의 안내도 바꿨습니다 — 「아래 미리보기를 길게 눌러 복사하세요」(그런 미리보기가 없었습니다) → **「복사가 막혔어요 — ☰ 더보기 → 🔗 공유에서 「공유 시트」로 보내세요.」**

### ③ 🌙 달 나이(월령) — 평균 삭망월 → **직전 삭에서 실제로 흐른 시간**
- 원인: `astro.js` 가 `age = (달 황경 − 태양 황경) ÷ 360 × 29.5306일` 로 셌습니다. 달의 각속도가 근지점·원지점에서 달라지므로 이 평균값은 실제 경과일과 어긋납니다.
- 실측(12:00 · JPL DE421 대조): 2026-12-15 **5.42일 ↔ 실제 6.09일(−0.67)** · 12-19 **9.25 ↔ 10.09(−0.84)** · 12-12 2.75 ↔ 3.09 · 12-28 19.39 ↔ 19.09 · 2027-02-01 24.60 ↔ 24.27, **최대 0.84일**.
- 고침: 황경차가 0°가 되는 **직전 삭 시각을 찾아(이분법 22회) 그때부터 흐른 시간**을 씁니다. 「오늘 밤」 카드·요약(월령)·AI 답변·밤하늘 달력이 모두 같은 값입니다.
- 결과: 12개 날짜(2026-11~2027-03)에서 **오차 0.00일**. 화면: 「밝기 30% · **5.4일 → 6.1일**」.

### ④ 검증·배포
- `tools/test_v3167.py` **30검사** — 판·소스 계약 8(공유 카드 분기·`shareCard` API·토스트 safe-area·안내 문구·단일 파일판) · 「화면」 바 공유 12(버튼 크기·열림·QR 25×25·링크 복사·토스트가 탭 바 위·공유 시트·닫기 3종·레드라이트·5폭) · 토스트 자리 3 · 달 나이 3(DE421 8날짜 ≤0.05일) · 회귀 2(20화면 × 5기기 넘침 0·콘솔 0). **로컬 30/30**.
- 회귀: `test_v3166` **56/56** · `test_v3150` **107/107** · `test_v3165` 전항 통과(레드라이트 대비 실패 143/4,664 ≤ 150) · `test_v3163` 41/41 · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- `sw.js` 캐시 `2026-12-15.2` · 앱 `v3.167` · 공지 재생성(139개) · 커밋 **`8605d21`**(제품) · Vercel·GitHub Pages **HTTP 200 + `v3.167` + `2026-12-15.2`** 실서버 확인(`test_v3167` **Vercel 30/30 · GitHub Pages 30/30**).
- 스크린샷 `screenshots/v3167/` — `before_*_today_card`(**5.4일**) ↔ `after_*_today_card`(**6.1일**) · `after_m390_more_screen_bar` · `after_m390_state_from_more_share`(더보기 → 공유 카드) · `after_m390_share_card_copy_toast` · `m390_share_card_from_more`·`m390_share_card_red`·`r_m390_*`(실서버).

### 남긴 판단
- 「화면」 바 공유를 **플랜 복사**가 아니라 **공유 카드**로 바꿨습니다 — 홈 화면 앱에서 클립보드가 막혀도 화면에 창이 뜨므로 「눌렀는데 아무 일 없음」이 사라지고, 위쪽 「패럴랙스 공유하기」와 동작이 같아집니다. 플랜 글 복사는 머리말 「공유」(데스크톱)에 그대로 있습니다.
- 위상 이름(초승달·상현달 …)의 경계값(1.0·6.4·8.4·13.8·15.8·21.1·23.1일)은 그대로 뒀습니다. 실제 나이로 셈해도 이 경계가 평균 삭망월 기준보다 오히려 실제 상현·망·하현 날짜에 잘 맞습니다.

## 2026-12-15 08시 등굣길 업데이트 (44.18) — 🔗 더보기 공유 버튼 복원 · 📜 자료 출처 및 라이선스(비상업적 포트폴리오) 「v3.166」

남현님 요청 두 가지(2026-12-15 08:09): **「비상업적 포트폴리오 목적으로 만들었긴 한데 외부 자료의 출처를 다시 한번 명백히 해줘」** · **「더보기의 공유 버튼을 누르면 전처럼 qr코드랑 링크 복사·공유 버튼이 안 떠」**. 앞은 오래 미뤄 둔 숙제였고, 뒤는 v3.150 단순화 때 생긴 회귀였습니다.

### ① 🔗 더보기 공유 버튼 — 단순화 때 빠졌던 한 줄을 되살림
- 원인은 **버튼 한 줄**이었습니다. `app.js` 의 `openShareCard()`(QR 25×25 격자·주소·링크 복사·공유 시트)와 `if (act === 'share')` 핸들러는 그대로 살아 있었는데, v3.150 에 `#moreMenu` 를 29줄 → 13줄로 줄일 때 `index.html` 의 `data-open="share"` 줄만 사라져 **부를 방법이 없었습니다**.
- `☰ 더보기 → 👤 도움 · 내 계정` 맨 위에 **「🔗 패럴랙스 공유하기 — QR 코드 · 링크 복사 · 공유 시트」** 를 복원했습니다. 상단 헤더의 `공유`(오늘 밤 플랜 복사)와는 다른 버튼이고, 설명서의 「더보기 주요 기능」 도 12줄 → **14줄**로 사실에 맞췄습니다.
- 실측(390·1280): 누르면 메뉴가 닫히고 카드가 열립니다 — **QR `viewBox="0 0 33 33"`(25×25 + 여백 4모듈)**, 주소 `https://parallax-kr.vercel.app`, 판 표기 `v3.166` · **「🔗 링크 복사」 → 클립보드에 주소 + 「공유 링크를 복사했어요!」** · `navigator.share` 가 있는 브라우저에서만 **「📤 공유 시트」**(제목·설명·주소가 그대로 넘어감, 실측) · 닫기 **✕·배경·Esc** 세 가지 모두.
- 레드라이트에서도 QR 은 **흰 바탕 + 검정 모듈**(카메라 인식) 그대로이고, 360·390·768·1024·1280 다섯 폭에서 카드가 화면 안에 들어옵니다(가로 넘침 0).

### ② 📜 자료 출처 및 라이선스 — 8갈래 47항목을 한 창에
- 새 파일 `licenses.js` 가 **「자료 출처 및 라이선스」** 창을 그립니다. 맨 위에서 **비상업적 학습·포트폴리오 목적**(광고·구독·유료 판매 없음, 외부 자료 재판매 없음)을 먼저 밝히고, 갈래마다 **무엇을 어느 화면에서 쓰는지 · 어느 기관·저작자의 것인지 · 어떤 라이선스인지 · 원문 주소**를 적었습니다.
- 갈래 8개: **하늘·천체 데이터**(HYG v4.1 CC BY-SA 2.5 · OpenNGC CC BY-SA 4.0 · d3-celestial BSD-3 · ESA Gaia DR4/DR3 CC BY-NC 3.0 IGO · Stellarium modern/korean · Exoplanet Archive · NSSDC · 《보천가》 계열) · **천문력·날씨·자기장**(KASI · IMO · NASA GSFC Eclipse · NAOJ · AstroPixels · Open-Meteo CC BY 4.0 · WMM2025) · **사진**(NASA Image & Video Library · SkyView DSS2/2MASS/WISE/ROSAT · CDS HiPS hips2fits 5종 · ESA · JAXA · KARI KOGL 1유형 · Wikimedia Commons · Flickr · SpaceX) · **지도·지역**(Wikidata CC0 · 통계청 경계 · 명소 34곳 공식 안내 · 카카오맵 링크) · **뉴스**(Spaceflight News API · 언론사 저작권 · Google 번역 · 검증된 한국어 소식) · **위성·우주기상**(CelesTrak · satellite.js MIT · Launch Library 2 · NOAA SWPC · SDO·EPIC) · **서비스·플랫폼**(Supabase · Vercel · Pollinations · Gemini/OpenAI 키 · Hugging Face) · **직접 만든 것**(계산·글·그림·UI).
- 라이선스 표 **22곳**(CC BY/BY-SA/BY-NC/CC0 · BSD-3 · MIT · GPL-2.0-or-later · Free Art License 1.3 · KOGL 1유형 · NASA 공개 자료 · 미국 정부 저작물)과 원문 링크 **58개**. **목록의 원문 주소 36곳은 전부 이 저장소 코드·문서에 실재하는 주소**입니다(검사 A20 — 지어낸 출처 0).
- 라이선스가 요구하는 credit 을 그대로 적었습니다 — Gaia **「ESA, Gaia DPAC」**, 별자리 그림 **「Johan Meuris / Stellarium Project, Free Art License 1.3 (수정: 투명 PNG 변환·구면 재투영)」**, KARI **KOGL Type 1**, 뉴스 **기사 저작권은 각 언론사**.
- 여는 곳 **6곳** — ☰ 더보기 · 사용 설명서 5번 · 달력 「자료 출처와 오차」의 「📜 전체 출처·라이선스」 · 도감 출처 줄 · 뉴스 발치 · 자료관 발치. 목차 버튼으로 갈래를 바로 옮겨 가고, 배경 스크롤은 잠기며, 레드라이트에서도 파란 면 0(실측).

### ③ 화면에 붙은 출처 표기도 빠진 곳을 채움
- **오늘 밤 구름** — CC BY 4.0 은 값 옆에 출처 링크를 요구합니다. 「Open-Meteo」가 이제 `open-meteo.com` **링크**로 보입니다(정적 문구·불러오는 중·갱신 세 자리 모두).
- **달력 「자료 출처와 오차」** — Open-Meteo(CC BY 4.0)·WMM2025 줄을 더하고, 머리에 전체 출처 버튼.
- **도감** — `d3-celestial (BSD-3)` · `Stellarium 별자리 선·그림 (Free Art License 1.3 · GPL-2.0-or-later)` · 확장 성도 Gaia 표기에 `CC BY-NC 3.0 IGO, 「ESA, Gaia DPAC」`.
- **뉴스** — 「제목·요약·원문 링크만, 기사 저작권은 각 언론사 · 번역은 Google 번역을 거친 기계 번역」.
- **자료관** — 「KARI 는 KOGL 제1유형(출처 표시), Wikimedia Commons·Flickr 는 원본의 CC BY/CC BY-SA」.

### ④ 검증·배포
- `tools/test_v3166.py` **56검사** — 판·문서·소스 계약 20(공유 줄 1개·licenses.js 4판 등록·가짜 출처 0 포함) · 공유 버튼 15(QR 격자·클립보드·공유 시트·닫기 3종·레드라이트·5폭) · 라이선스 창 12(6곳에서 열림·9갈래 47항목·라이선스 22·원문 링크 58·목차 이동·스크롤 잠금·레드라이트·5폭) · 화면별 표기 6 · 20화면 × 5기기 넘침 0·콘솔 오류 0 · 레드라이트 5화면. **로컬 56/56 · Vercel 56/56 · GitHub Pages 56/56**.
- 회귀: `test_v3150` **107/107**(로컬·Vercel) · `test_v3165` **22/22**(로컬·Vercel). 두 검사의 판·캐시 버전 고정값과 `test_v3150` 의 「더보기에 공유 없음」·항목 13개 이하를 이 판의 사실에 맞춰 고쳤습니다(제품 동작은 그대로).
- `sw.js` 캐시 `2026-12-15.1` · 앱 `v3.166` · `licenses.js` 를 `build.py`·`sw.js` CORE 에 등록(오프라인에서도 출처 창이 열림) · 공지 **138개** 재생성.
- 커밋 `a8ec495`(제품)·`93cc9fb`(검사)·이 문서. Vercel·GitHub Pages·옛 주소(byeolneoul.vercel.app) **HTTP 200 + `v3.166` + `2026-12-15.1`**, `licenses.js` **200**, 단일 파일판 **200** 실서버 확인.
- 스크린샷 `screenshots/v3166/` — `before_more_menu_390`(v3.165, 공유 줄 없음) ↔ `after_more_menu_390`(v3.166, 공유·출처 2줄) · `after_share_card_390`·`after_share_card_red_390` · `after_license_390_top`·`_sky`·`_photo`·`_red`·`after_license_1280` · `after_manual_license_390` · `after_calendar_source_390` · `after_catalog_source_390` · `screenshots/v3166_remote/`(실서버).

### 남긴 판단
- **라이선스 칸이 빈 자료**(KASI · IMO · NAOJ · AstroPixels · 통계청 · CelesTrak · Spaceflight News API · Supabase · Vercel · Pollinations …)는 공개 자료지만 제공처가 라이선스를 명시하지 않은 것들입니다. 추정해 적지 않고 **이름·원문 링크·쓰는 곳만** 적었습니다.
- **NASA·NOAA 자료**는 미국 정부 저작물(퍼블릭 도메인)로 표기했습니다 — 사진은 NASA 미디어 이용 지침에 따라 촬영 기관을 함께 적습니다.
- **Stellarium 그림(Free Art License 1.3)** 은 저작자·수정 사실·원본 위치를 밝혀야 하므로 라이선스 창과 이 문서에 함께 적었습니다. 원본은 `skycultures/modern/illustrations`, 이 사이트는 회색조 PNG → 투명 PNG(320px) 변환과 구면 접평면 재투영만 했습니다.
- **Gaia(CC BY-NC 3.0 IGO)** 는 비상업 이용만 하며, 상업 이용 계획이 생기면 ESA 사전 허가가 필요하다는 점을 창 안에 적어 두었습니다.

## 2026-12-14 22시 야간 대규모 업데이트 (44.17) — 🔴 레드라이트 마감 2차: 밤에 읽히지 않던 글자 2,430 → 114 · 컬러로 빛나던 사진 14종 · 남색 카드 면 → 「v3.165」

22시 정기 회차. **20개 화면 × 5기기**(360·390·768·1024·1280) 실브라우저 점검 — **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 문제 묶음 0**. 이번 판은 남현님이 늘 강조한 **밤에 쓰는 화면**을 실측으로 잡았습니다. 레드라이트 모드는 암순응(로돕신)을 지키려고 켜는 것인데, 2026-11-27 마감 때 없던 화면·부품이 그 뒤에 늘어나 **남색 카드와 컬러 사진이 그대로 빛나고 있었고, 회색 글자는 카드 위에서 3.4~3.7:1 로 읽히지 않았습니다**.

### ① 🔴 레드라이트 글자 — 4,700개 중 2,430개가 기준 아래 → 114개
- 원인은 두 색 하나씩이었습니다: `--muted #b05540`(카드 면 **3.69:1**) · `--faint #a3543f`(**3.41:1**). WCAG AA 는 작은 글자 4.5:1 입니다.
- 색은 붉은 계열 그대로 두고 **밝기만** 올렸습니다 — `--muted #d0734c`(카드 5.45:1 · 요약 카드 4.93:1) · `--faint #c96b45`(카드 4.96:1). 절대 밝기는 여전히 어둡습니다(중간 회색과 비슷한 수준).
- 실측(390, 레드라이트 20화면): 글자 4,700개 중 기준 미만 **2,430 → 114**(2.4%). 같은 조건의 일반 모드가 117개(2.4%)이므로 두 모드의 가독성이 같은 수준이 됐습니다.
- 일반 모드 팔레트는 그대로입니다(`--muted #9aa6c0` · `--faint #7c88a3`) — 레드라이트에서만 바뀝니다.

### ② 🎨 색 누수 — 파란 우세 면 62개 → 0개
- **카드 면 4종**: 학습관 카드(`.learn-unit`)·밤 타임라인(`.tl-body`)·학습 Q&A(`.qna-card`)·뉴스 카드(`.news-card`)가 하드코딩된 남색 그라데이션 `rgba(24,33,56)` 그대로였습니다 → 적갈색으로.
- **사진 14종**: 자료관 사진(`.sa-thumb`)·자료관 큰 사진(`.sm-media`)만 붉게 물들고, **뉴스 카드 사진·내 하늘 올린 사진·관측 기록 사진·사진첩·자료관 모달·마이페이지 썸네일**은 컬러 그대로였습니다 → 자료관과 같은 `grayscale→sepia→hue-rotate(-35deg)` 톤으로 통일.
- **칩·테두리**: 명소 Bortle 칩(민트) · 학습 배지 · 관측 팁 왼쪽 선 · 라이브 심층 칩 · 지도 범례 0단계 → 웜톤.
- **머리말 「딥스카이 OFF」**: 회색 점·글자(`#7c88a3`·`#9aa6c0`)가 데스크톱 머리말에 남아 있던 것(2곳) → 웜톤. 재검사 범위를 머리말·탭·바닥까지 넓힌 뒤에도 남은 파란 면 0.
- **밤의 띠(`.tw-bar`)**: 배경색을 JS 가 인라인으로 넣어 `body.red .tw-bar { background: … }` 규칙이 **한 번도 적용되지 않았습니다** → 명암 단계는 남기고 필터로 색만 붉게.
- 픽셀 실측(390, 레드라이트): 우주 소식 화면 파란 우세 픽셀 **4,007 → 221**, 밝은 픽셀 **15,050 → 10,956**. 같은 화면의 파란 우세 면은 **25 → 0**, 화면 본문 합계 **62 → 0**(머리말 2곳을 더한 64 → 0).

### ③ 📝 문구 — 설명은 덜고 숫자·조건은 그대로
- 내 하늘 **138 → 107자**: 「인터넷이 되면 … 모두가 볼 수 있습니다」와 「자동 축소되고」를 한 문장으로. 1280px·JPEG·원본 미전송은 그대로.
- 관측 지도 발치 **146 → 111자**: 「지도는 좌표로 직접 그립니다(인터넷 없이도 열림)」는 화면 동작 설명이라 걷어냈습니다(지도는 그대로 그려집니다).
- 자료관 머리 **173 → 124자**: 「열 때마다 순서가 바뀌고, 화면을 내리면 다음 묶음이 …」는 바로 아래 장수 줄이 같은 말을 해 걷어냈습니다. 10,000장 수치는 유지.

### ④ 검증·배포
- `tools/test_v3165.py` **22검사** — 판·문서 · 소스 계약 · 일반 모드 불변 · 레드라이트 팔레트 · 파란 면 0 · 글자 대비 150개 이하 · 뉴스·내 하늘 사진 톤 · 밤의 띠 필터 · 보호 항목 5종 · 20화면 × 390·1280 넘침/콘솔 · 단일 파일판. **로컬 22/22 · Vercel 22/22 · GitHub Pages 22/22**.
- 회귀(실서버): `test_v3163` 41/41 · `test_v3162` 39/39 · `test_v3161` 28/28 · `test_v3160` 27/27 · `test_v3159` 91/91 · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` 30/30.
- 회귀 검사 두 곳을 새 사실에 맞춰 고쳤습니다(제품 동작은 그대로): ① `sw.js` 캐시가 두 자리(`2026-12-14.10`)가 되면서 `SW_VER >= '2026-12-14.8'` 문자열 비교가 거짓이 되던 것 → 숫자 튜플 비교로(v3162·v3161·v3160·v3159·v3163). ② `test_v3163 D3` 이 레드라이트 `--muted` 값을 `rgb(176,85,64)` 로 못 박아 두었던 것 → 새 값 `rgb(208,115,76)`. v3.96·v3.97 시절 검사는 당시 팔레트를 못 박고 있어 이 판 기준으로는 값이 다릅니다(동작 회귀 아님).
- 명소 34곳 URL: 정상 28 · 방화벽 2 · 404 위장 2 · 응답 없음 2(직전 회차와 동일). Supabase `pending_moderation_count()` **게시판 0 · 댓글 0 · 사진 0**.
- `sw.js` 캐시 `2026-12-14.10` · 앱 `v3.165` · 공지 137개 재생성 · 커밋 `bebd104`(제품)·`abda60d`(README)·`43e9a09`(검사)·`53a2870`(머리말).
- Vercel·GitHub Pages **HTTP 200 + `v3.165` + `2026-12-14.10`** 실서버 확인.
- 스크린샷 `screenshots/v3165/` — `before_red_*`(v3.164) / `after_red_*`(v3.165) 짝 · `red_news_compare`·`red_learn_compare`·`red_today_compare`(나란히) · `after_normal_*`(일반 모드 그대로).

### 남긴 판단
- 남은 기준 미만 114개는 대부분 **달력 칸·배지처럼 배경이 조금 밝은 작은 칸** 안의 숫자입니다(3.4~4.4:1). 칸 배경까지 어둡게 하면 달력의 단계 구분이 사라져, 글자만 올리는 선에서 멈췄습니다.
- 사진을 붉게 물들이면 사진의 색 정보는 사라집니다. 레드라이트의 목적(암순응)이 우선이라 자료관과 같은 기준을 따랐고, 일반 모드에서는 그대로 컬러입니다.

## 2026-12-14 21시 긴급 업데이트 (44.16) — 👍 게시판 공감을 다시 누르면 취소 (토글 RPC · 이 기기 기억) · 「v3.164」

남현님 제보: **「커뮤니티에서 글에 공감을 눌렀는데 취소가 안 돼」**. 원인은 게시판 `like()` 가
`like_board_post(p_id)` 로 **+1 만** 하고 버튼을 잠가(`btn.disabled = true`) 다시 눌러도 아무 일이 없던 구조였습니다.
누른 글을 기억하지도 않아 새로고침하면 표시가 사라졌습니다.

### ① 🗄️ 서버 — 토글 RPC `toggle_like_board_post(p_id uuid, p_like boolean)`
- 기존 `like_board_post` 를 정의 그대로 확인했습니다: `update board_posts set likes = likes + 1 … returning likes` (SECURITY DEFINER).
  취소(−1)를 할 함수가 없어, 같은 방식의 토글 함수를 프로젝트에 추가했습니다:
  `likes = greatest(0, coalesce(likes,0) + (p_like ? +1 : −1))` · `grant execute … to anon, authenticated`.
- 실측(Supabase REST, 시드 글): 1 → **2**(누르기) → **1**(취소) · 0 에서 한 번 더 취소해도 **0**(바닥 유지) · 없는 글 id 는 `null`.
- 확인 후 시드 글 `likes` 는 **처음 값 1 그대로**입니다.

### ② 📱 앱 — 누를 때마다 켜고 끄기
- 버튼을 잠그지 않고, 누른 글은 **채운 색 + 「👍 공감 3 · 취소」** 로 보입니다(`aria-pressed`, `is-liked`).
  다시 누르면 −1 되고 「공감을 취소했습니다」 안내가 뜹니다(0 아래로 내려가지 않음).
- 누른 글은 이 기기 `localStorage(ob.boardLiked)` 에 남습니다 — **새로고침·재방문 뒤에도** 「내가 공감」 표시가 유지되고 바로 취소할 수 있습니다. 로그인 없이 그대로 동작합니다.
- 목록의 👍 숫자도 같은 상태를 따릅니다. 토글 함수가 없는 서버에서는 예전 `like_board_post` 로 누르기만 되돌려 동작합니다(안전한 폴백).
- 레드라이트 모드에서도 같은 색 규칙을 따릅니다.

### ③ 🖼️ 「내가 찍은 하늘」 사진첩 — 공감 버튼 없음
- 사진첩(`sky_photos`)에는 **공감/좋아요 기능과 `likes` 열이 없습니다**(`gallery.js`·`photo-ui.js`·`mysky.js` 확인). 같은 방식으로 고칠 대상이 없어 그대로 두었습니다.

### ④ 검증·배포
- `tools/test_v3163.py` 에 **G 공감 토글 6검사**를 더했습니다 — 소스 계약 · 실서버 RPC(+1/−1/바닥/없는 글) ·
  화면 누르기(숫자 +1 · 「취소」 표시 · `aria-pressed`) · 새로고침 뒤 유지 · 다시 눌러 취소(−1, 표시 사라짐) · 사진첩에 공감 없음.
  **로컬 41/41 · Vercel 41/41 · GitHub Pages 41/41**.
- 회귀: `test_v3162` **39/39** · `test_v3161` **28/28** · `test_v3160` **27/27** · `test_v3159` **91/91** · `audit_v3152` 20화면 × 5기기 **문제 0** · `audit_flows_1213` **30/30**.
- `sw.js` 캐시 `2026-12-14.9` · 앱 표기 `v3.164` · `data-notices.js` 재생성(136개) — 커밋 `79aa8d8`(제품) — Vercel·Pages **HTTP 200 + `v3.164` + `2026-12-14.9`**.
- 스크린샷 `screenshots/v3164/` — `like_before`(누른 뒤 잠긴 버튼) · `like_after`(누른 상태·취소 표시) · `like_canceled`(취소 뒤) · `like_reload`(새로고침 뒤 유지).

### 남긴 판단 / 참고
- 서버 카운터를 줄이려면 DB 함수가 필요해, 남현님 프로젝트의 SQL 편집기에서 함수 하나만 추가했습니다(테이블·정책·기존 함수는 건드리지 않음). 되돌리려면 `drop function public.toggle_like_board_post(uuid, boolean);`.
- 한 기기에서 한 표라는 뜻이라, 같은 글에 다른 기기에서 다시 누르면 +1 됩니다(로그인 없는 게시판의 한계 — 기존 방식과 같습니다).

## 2026-12-14 20시 야간 대규모 업데이트 (44.15) — 🔎 11px 미만 글자 1,344 → 305 · 📜 넘치는 줄 끝맺음 3종 · ✍️ 관측 지수 근거 줄 한 줄로 · 문구 다듬기 · 「v3.163」

20시 정기 회차. **20개 화면 × 5기기**(360·390·768·1024·1280) 실브라우저 점검 — **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0**. 이번 회차는 남현님 요청대로 **디자인·UI 마감과 문구 정리**에 집중했습니다. 화면 구조는 그대로 두고, 읽히지 않던 작은 글자·끝맺음 없는 줄·겹말을 손봤습니다.

### ① 🔎 읽히는 최소 글자 — 390 실측 11px 미만 1,344개 → 305개 (이번 판의 업그레이드)
- 전 화면을 재어 보니 **11px 미만 글자가 1,344개**였습니다. 가장 작은 것은 **시간 눈금 8px**, 달력 칸 점수 **8.64px**, 용어사전 갈래표 **9.6px**, 우주 소식 태그 **10px** — 휴대폰에서는 「있는지 없는지 모르는 글자」였습니다.
- 값·문구·배치는 그대로 두고 **크기만 두 단**으로 올렸습니다: ① 읽는 글자(라벨·태그·안내) **11.2~11.5px** ② 폭이 정해진 칸 안 숫자(달력·구름 칸·표) **10.2~10.6px**.
- 실측(390): **용어사전 89 → 0 · 도감 72 → 0 · 자료관 400 → 0** · 관측 명소 220 → 63 · 오늘 밤 223 → 82 · 달력 219 → 71. 남은 305개 가운데 73개는 캔버스에 그리는 지도·성도 글자(CSS 아님), 나머지는 달력 칸 안 점수·시간입니다.
- 함께: 용어사전 오른쪽 갈래표가 「하늘의 좌표와 / 거리」로 두 줄로 접혀 행 높이를 들쭉날쭉하게 하던 것을 **한 줄 고정**(`white-space: nowrap`)으로 정리했습니다.
- 레드라이트 모드도 같은 크기로 따라 옵니다(색은 그대로 붉은 계열).

### ② 📜 넘치는 줄 끝맺음 — 잘린 채 끝나던 세 줄
- v3.161 이 칩·탭 줄에 붙인 「스크롤 위치를 따르는 페이드」가 **세 줄에 빠져** 있었습니다: **밤하늘 달력 날짜 줄**(`#ddayRailCal` — 폰 **1,308px**·태블릿 **960px** 넘침) · **도감 탭**(`.cat-tabs` — 768 에서 **128px** 넘침) · **행성 데이터 표**(`.table-scroll` — 390 에서 **226px** 넘침).
- `layout.js` 의 대상 목록에 이 세 줄을 넣어, 넘칠 때만 끝을 흐리고 **끝까지 굴리면 그쪽 페이드가 꺼집니다**. 넘치지 않는 줄에는 마스크가 붙지 않습니다(1280 도감 탭 확인).

### ③ ✍️ 관측 지수 근거 줄 — 두 줄로 깨지고 「·」만 남던 자리
- 390 에서 「밤 평균 구름 79% · 달 24% **·**」 처럼 **가운뎃점이 줄 끝에 홀로 남고** Bortle 이 다음 줄에 떨어졌습니다(2줄 32px). 카드 머리줄이 이미 **「서울 · Bortle 8」** 이라고 말하고 있어 겹말이기도 했습니다.
- Bortle 을 근거 줄에서 걷어내고(카드 머리줄·명소 카드에 그대로 있음), 조각을 `.sb-it` 으로 묶어 **줄이 바뀌어도 가운뎃점이 줄 끝에 남지 않게** 했습니다 → **1줄 15px**. 비 예보가 붙어 두 줄이 되는 날도 「·」가 앞말과 함께 움직입니다.

### ④ 📝 문구 — 설명은 덜고 숫자·조건은 그대로
- 달력 **137 → 93자**: 「아래 밤하늘 달력에서 한 달의 관측 지수와 일정을 한눈에 보고…」는 바로 아래 달력 머리줄이 같은 말을 해 걷어냈습니다(KASI·KST·날짜 동작은 유지).
- 내 하늘 **151 → 121자** · 규모 비교 **152 → 136자** · 마이페이지 **105 → 85자** · 전천 지도 **93 → 82자**.
- 지켜야 할 것 확인: 명소 **34곳** · 도감 **13만 5천 종** · 용어 **89개** · 「보기·검색은 로그인 없이, 올리기는 이메일 로그인 후에」 그대로.

### ⑤ 검증·배포
- 신규 `tools/test_v3163.py` **35검사** — 판·문서 7 · 작은 글자 8 · 넘치는 줄 5 · 근거 줄 4 · 문구 5 · 보호·회귀 6 — **로컬 35/35 · Vercel 35/35 · GitHub Pages 35/35**.
- 회귀: `audit_v3152` 20화면 × 5기기 **문제 0**(로컬·Vercel) · `test_v3162` **39/39** · `test_v3161` **28/28** · `test_v3160` **27/27** · `test_v3159` **91/91** · `audit_flows_1213` **30/30**.
- 관측 명소 34곳: 정상 28 · 방화벽 차단 2(강화 마니산·제주별빛누리) · 404 위장 2(영양 반딧불이·영천 보현산) · 응답 없음 2(김해천문대·부산시민천문대) — **주소를 바꿀 근거 없음**(지난 회차와 같은 구성). Supabase `pending_moderation_count()` **게시판 0 · 댓글 0 · 사진 0**.
- `sw.js` 캐시 `2026-12-14.8` · 앱 표기 `v3.163` · `data-notices.js` 재생성(135개) — 커밋 `7074692`(제품) — Vercel·Pages **HTTP 200 + `v3.163` + `2026-12-14.8`**.
- 스크린샷 `screenshots/v3163/` — 고치기 전 `before/`(실서버 v3.162 · 390 화면 20종 + 1280 화면 10종) · 고친 뒤 `after/`(390·768·1280 화면) · `after_m390_basis`(근거 줄) · `after_m390_basis_red`(레드라이트) · `after_single_today`(단일 파일판) · `card/`·`card_after/`(오늘 밤 카드 3배율 비교).

### 남긴 판단 / 참고
- 작은 글자를 **11.5px 로 통일하지 않고 두 단**으로 나눴습니다. 달력 칸(390 에서 47px 폭)은 7칸이 한 줄에 들어가야 해 점수·시간을 11px 까지 올리면 칸을 넘칩니다.
- 캔버스에 그리는 지도·성도 글자는 CSS 가 아니라 이번 범위에서 뺐습니다(확대하면 커집니다).
- 도감 탭·데이터 표 페이드는 **넘칠 때만** 붙습니다 — 넓은 화면에서 표 오른쪽이 흐려지지 않습니다.
- 단일 파일판(`패럴랙스지도.html`)에도 같은 규칙이 인라인됩니다(`sb-it` · `#ddayRailCal` 확인).

## 2026-12-14 18시 야간 대규모 업데이트 (44.14) — 📍 관측지·날짜를 한 줄로 접어 「오늘 밤」 카드가 먼저 보이게 · 🧾 요약 카드 발치 버튼 정리 · 문구 간결화 · 「v3.162」

18시 정기 회차. **20개 화면 × 5기기**(360·390·768·1024·1280) 실브라우저 점검 — **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0**. 점검 중 1280×800 요약 카드에서 「플랜 복사」·「카드 저장」이 **179px 짜리 큰 네모**로 늘어나고 그 아래 안내·인쇄가 카드 밖으로 밀려나 있던 것을 찾아 함께 고쳤습니다.

### ① 📍 관측지·날짜를 한 줄로 접기 (이번 판의 업그레이드 — 모바일)
- 390×844 에서 「오늘 밤」 카드는 화면을 **두 번 넘게 스크롤**해야 나왔습니다(카드 꼭대기 **y 590**). 그 위에 히어로와 관측지·날짜 패널(높이 295px)이 자리를 다 쓰고 있었기 때문입니다. 「10초 만에」라고 약속한 화면에서 정작 관측 지수·달·어두운 시간은 첫 화면에 없었습니다.
- 이제 패널 발치의 **「⌃ 접기」**를 누르면 입력칸이 한 줄 요약으로 접힙니다 — **「📍 서울 · Bortle 8 · 12/14 (월) 18:24」 + 「변경 ⌄」**. 390×844 실측: 패널 **342 → 58px**, 카드 꼭대기 **602 → 318**, 관측 지수 고리 y **691 → 372** — 첫 화면에 관측 지수·달 위상·어두운 시간·맨눈 추천 1~2가 모두 들어옵니다. 360×800 도 676 → 318, 가로 844×390 은 326(패널 40).
- **값을 잃지 않습니다**: 접기는 표시만 바꾸고 입력칸(시·도·시군구·날짜·시각·내 위치·위경도)은 그대로 DOM 에 남습니다. 「변경」을 누르면 고른 값 그대로 다시 펼쳐지고, 관측지를 바꾸면 접힌 줄의 이름도 바로 따라 바뀝니다.
- **기억합니다**: 한 번 접으면 `ob.cpClosed` 로 저장해 다음에 앱을 열 때도 접힌 채로 시작합니다. 처음 온 사람(저장된 관측지 없음)은 **펼친 채로** 시작해 무엇을 골라야 하는지 먼저 보게 했습니다.
- 펼친 패널의 「⌃ 접기」는 마지막 안내줄(「2026.7 행정구역 기준」) 오른쪽에 붙어 **줄을 더 쓰지 않습니다**(390 패널 높이 330 → 342, +12px).
- **데스크톱은 그대로**: 넓은 화면은 패널이 이미 한 줄(높이 145px)이고 카드도 첫 화면에 있어, 접기 단추와 요약 줄을 모바일 판에서만 보이게 했습니다(`html[data-layout="mobile"]`). 실수로 데스크톱에서 본문이 숨는 일이 없도록 JS 도 `data-layout` 이 `mobile` 일 때만 접습니다.
- 접힌 줄은 **레드라이트 모드**에서 함께 붉게 바뀝니다(글자 `rgb(234,133,103)` · 「변경」 `rgb(255,95,69)` — 다크 `rgb(238,242,251)` · `rgb(138,182,255)`).

### ② 🧾 요약 카드 발치 — 179px 로 늘어나 있던 버튼
- 원인: `.summary-side` 가 세로 flex 인데 `.sum-actions` 에 `flex: 1 1 100%` 가 걸려 있었습니다. 세로 flex 에서 `flex-basis: 100%` 는 **높이 100%** 라, 버튼 줄이 남는 높이(445px)를 다 차지하고 그 안의 두 버튼이 179px 로 늘어났습니다. 그 결과 「카카오톡·문자에 그대로 붙여넣으세요」와 「플랜 인쇄 · PDF」가 카드 밖(y 1202·1229)으로 밀려 **`overflow: hidden` 에 잘려** 있었습니다.
- 고침: `.summary-side .sum-actions { flex: 0 0 auto; width: 100% }`. 1280×800 실측 — 버튼 **179 → 44px**, 안내 y 1202 → 801, 인쇄 1229 → 828, 카드 내용 **scrollHeight 733 → 489(= clientHeight, 잘림 0)**.
- 모바일(390)에서는 「플랜 복사」·「카드 저장」이 **한 줄에 나란히**(각 163×44 — 두 번째 버튼이 전폭 규칙에 덮여 두 줄로 쌓이던 것을 `.sum-actions .btn { grid-column: auto }` 로 바로잡음), 「플랜 인쇄 · PDF」는 **조용한 글자 링크**(96×26, 배경·테두리 없음)로 두어 주 동작 둘을 가리지 않게 했습니다.

### ③ ✍️ 문구 — 설명은 덜고 숫자·조건은 그대로
- 「시·도 → 시·군·구 **순서로 좁혀집니다** · 2026.7 행정구역 기준」 → **「2026.7 행정구역 기준」** (바로 위 두 칸이 이미 순서를 보여 줍니다).
- 관측 명소 머리글: 「하늘의 어둠(Bortle)·해발과 운영시간·요금·**예약 방식, 주차**·화장실·계절 요령을 **공식 페이지로 확인해 정리했습니다**」 → 「어둠(Bortle)·해발·운영시간·요금·**예약 방식과 주차**·화장실·계절 요령을 **공식 안내로 확인해 정리했습니다**」 — 34곳·Bortle 추정값 같은 숫자·조건은 그대로.
- 접힌 줄의 날짜·시각은 `12/14 (월) 18:24` 로 짧게(카드의 「12월 14일 (월) 18:24 (지금)」과 같은 값). 시각은 `tabular-nums` 로 자릿수가 흔들리지 않습니다.

### ④ 검증·배포
- 신규 `tools/test_v3162.py` **39검사** — 판·문서 7 · 접기/펼침 11(첫 방문 펼침 · 접으면 카드가 올라옴 · 줄 문구 · 값 유지 · 관측지 변경 반영 · 새로고침 기억 · 6폭) · 카드 발치 8(1280·1024 각각) · 문구·색 4 · 회귀 9 — **로컬 39/39 · Vercel 39/39 · GitHub Pages 39/39**.
- 회귀: `audit_v3152` 20화면 × 5기기 **문제 0**(로컬·Vercel) · `test_v3161` **28/28** · `test_v3160` **27/27** · `test_v3159` **91/91** · `audit_flows_1213` 흐름 **30/30** (모두 로컬).
- 관측 명소 34곳: 정상 28 · 방화벽 차단 2(강화 마니산·제주별빛누리) · 404 위장 2(영양 반딧불이·영천 보현산) · 응답 없음 2(김해천문대·부산시민천문대) — 정남진은 첫 점검에서 연결 실패였으나 재확인 200(일시적). **주소를 바꿀 근거 없음**(지난 회차와 같은 구성). Supabase `pending_moderation_count()` **게시판 0 · 댓글 0 · 사진 0**.
- `sw.js` 캐시 `2026-12-14.7` · 앱 표기 `v3.162` · `data-notices.js` 재생성(134개) — 커밋 `850256d`(제품) — Vercel·Pages **HTTP 200 + `v3.162` + `2026-12-14.7`**.
- 스크린샷 `screenshots/v3162/` — 고치기 전 `before/`(390·1280 화면 8종) · `before_card_1280x800_stretched_buttons`(179px 로 늘어나고 안내·인쇄가 잘린 카드) · `before_card_390x844_stacked_buttons`(두 버튼이 두 줄) / 고친 뒤 `after_m390_today_open`·`after_m390_today_folded`·`after_m360_today_folded`·`after_land844_folded`·`after_d1280_today_open`·`after_m390_card_actions`·`after_d1280_card_actions`·`after_m390_today_folded_red`(로컬·Vercel).

### 남긴 판단 / 참고
- 접기를 **자동으로 켜지 않았습니다**. 지역을 고르는 순간 접히면 날짜·시각까지 이어서 바꾸려는 손을 가로막기 때문입니다. 접기는 사용자가 한 번 정하는 선택으로 두고 기억합니다.
- 접힘/펼침에 높이 애니메이션은 넣지 않았습니다(`display: none` 이라 중간 높이를 잴 수 없고, 60ms 짜리 미끄러짐이 오히려 값비싼 레이아웃을 유발합니다). 대신 줄의 배경·글자색 전환(160ms)만 두었습니다.
- 접힌 줄에 **Bortle** 을 함께 적습니다 — 하늘 어둠이 그 밤의 값에 직접 들어가는데, 요약 카드까지 내려가지 않고도 보이게 했습니다.
- **단일 파일판(`패럴랙스지도.html`)** 은 원래 `layout-mobile.css` 를 인라인하지 않아(판 구분이 없는 범용 판) 접기 줄이 숨겨진 채 예전처럼 펼친 패널로 뜨고, 기능은 그대로입니다. 폰에서 접기를 쓰려면 `mobile.html`(또는 `https://parallax-kr.vercel.app`).



## 2026-12-14 17시 야간 대규모 업데이트 (44.13) — 🖥️ 데스크톱 라이브 하늘이 화면 높이에 맞춰지고, 🌙 「12~12점」·「가는 달」 같은 어긋난 문구를 바로잡음 · 「v3.161」

17시 정기 회차. **20개 화면 × 5기기**(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0**. 그러다 1280×800 화면에서 라이브 하늘 무대가 화면 아래로 83px 넘치는 것을 재어 찾았고, 「오늘 밤」 화면 문구에서 값이 하나인데 「12~12점」으로 적히는 자리와 유성우 카드의 달 위상 표기가 틀린 자리를 함께 고쳤습니다.

### ① 🖥️ 데스크톱 라이브 하늘 — 스크롤 없이 하늘·조작·확대 열이 한 화면에 (이번 판의 업그레이드)
- 무대 높이가 `68vh`(1280×800 에서 542px)라 무대 아래쪽 **83px 이 화면 밖**으로 나갔습니다. 확대/축소 열(🛰🔍🔭⭐＋70°－)·시야 중앙 카드·⚙ 조작 줄을 쓰려면 늘 스크롤해야 했습니다.
- `layout.js` 가 무대 꼭대기를 재어 `--live-top` 으로 넘기고(모바일에서 쓰던 값을 데스크톱까지 넓힘), `layout-desktop.css` 가 **`화면 높이 - --live-top - 18px`** 로 높이를 제한합니다. 글자 크기(A− A+)를 바꿔 히어로가 커져도 값이 같이 바뀝니다.
- 실측: **1280×800 무대 542 → 470px(아래 782)** · **1440×900 570px(882)** · **1024×768 377px(688, 그대로)** · **1920×1080 734px(1047)** — 네 화면 모두 확대 열·조작 줄이 화면 안. 모바일(390)은 전과 같이 766px 로 화면을 꽉 씁니다.
- 라이브 히어로 설명은 3문장 → 2문장(센서 설명은 오른쪽 「나침반 자동 보정」 패널이 이미 합니다). 그만큼 하늘이 더 커집니다.

### ② 🌙 어긋난 문구 2건
- 「밤새 관측 지수가 비슷합니다 **12~12점**」 → 값이 모두 같으면 **12점**. 화면 카드와 AI 답변·복사한 계획 두 곳 모두.
- 쌍둥이자리 유성우(2026-12-14) 카드의 「없음 · **가는 달** 21:52 월몰」 → 「**달 23% · 21:52 월몰**」. 그날 달은 4.7일 된 **초승달**(밝기 23%)이고 21:52 에 집니다 — 기우는 달이 아닙니다. (카드가 「달」을 먼저 붙이므로 데이터에는 「23% · 21:52 월몰」 — 첫 배포에서 「달 달」로 겹쳐 읽히던 것을 바로 고쳤습니다)
- 「비슷합니다」 카드의 「어려움 · 어느 시각이든 비슷합니다」에서 겹말(제목과 같은 말)을 걷어 「어려움」만.

### ③ 📜 가로로 넘치는 칩·탭 줄 끝맺음
- 전에는 페이드가 **늘** 걸려 있어 끝까지 굴려도 마지막 칩이 흐려졌고, 넘치지 않는 줄도 오른쪽이 지워졌습니다(학습관 서브탭·명소 권역 칩).
- 이제 넘치는 줄에만 붙고, **스크롤 위치에 맞춰** 좌·우 페이드가 켜지고 꺼집니다. 페이드 폭도 남은 거리에 맞춰 줄어듭니다(10px 남았는데 26px 를 지우지 않음).
- 「오늘 밤」 빠른 칩 줄은 스냅이 첫 칩을 14px 왼쪽으로 밀어 두어 첫 칩이 잘려 보였습니다 → `scroll-padding-inline: 14px` 로 바로.

### ④ 검증·배포
- 신규 `tools/test_v3161.py` **28검사** — 판·문서 6 · 밤새 지수·유성우 카드 5 · 데스크톱 무대 5(4크기+1280 대조) · 칩 줄 페이드 6 · 회귀 6(20화면 × 390·1280 넘침·콘솔·레드라이트·단일 파일판·기존 버튼 이름).
- **로컬 28/28 · Vercel 28/28 · GitHub Pages 28/28**. 회귀: `test_v3159` **91/91**(로컬) · `test_v3160` **27/27**(로컬·Vercel) · `audit_v3152` 20화면 × 5기기 **문제 0**(로컬·실서버).
- 스크린샷 `screenshots/v3161/` — 고치기 전 `before/`(390·1280 화면 7종 + 오늘 밤 전체) · 고친 뒤 `after_m390_today`·`after_m390_catalog`·`after_m360_today`·`after_t768_live`·`after_d1024_live`·`after_d1280_live`·`after_d1280_today`·`after_m390_live_red`.
- `sw.js` 캐시 `2026-12-14.6` · 앱 표기 `v3.161` · `data-notices.js` 재생성(133개) · 커밋 `131e5d7`·`7635b86`(제품)·`16a23e0`(README) — Vercel(`https://parallax-kr.vercel.app`)·GitHub Pages(`https://lucasorange0302.github.io/parallax/`) 모두 **HTTP 200 + `v3.161` + 캐시 `2026-12-14.6`** 확인(`/`·`desktop.html`·단일 파일판 포함 200).

### 남긴 판단 / 참고
- 1280×800 에서 무대 아래 **시간 도크**(재생·다이얼)는 여전히 화면 밖입니다. 하늘을 386px 까지 줄여야 도크까지 한 화면에 들어오는데, 하늘을 그만큼 줄이는 것보다 스크롤 한 번이 낫다고 보아 **하늘 우선**으로 두었습니다.
- 유성우 카드의 「달빛이 없어」 설명은 그대로 두었습니다 — 극대(23:00)에 달이 이미 져(21:52) 실제로 달 없는 밤이고, 문구도 그렇게 읽힙니다.

## 2026-12-14 15시 오늘 밤 카드 버튼 이름 원복 (44.12) — 🏷️ 「오늘 밤 카드」 버튼 이름을 「이미지로 저장」으로 되돌림(사진 앱 저장은 그대로) · 「v3.160」

v3.159 에서 아이폰 저장을 고치며 버튼 이름까지 「사진 앱에 저장」으로 바꿨는데, 남현님이 「이름 돌려」라고 해 **이름만** v3.159 이전으로 되돌렸습니다. 저장이 사진 앱(갤러리)으로 들어가는 기능은 하나도 줄이지 않았습니다.

### ① 🏷️ 버튼 이름 되돌리기 (이번 판의 수정)
- `night-card.js` `syncActions()` — `#ncSave` 이름을 이제 **어느 기기에서나 「이미지로 저장」** 으로 붙입니다(전에는 손에 든 기기에서만 「사진 앱에 저장」).
- 손에 든 기기에서 그 버튼을 누르면 **예전 그대로 공유 창(Web Share)이 열립니다** — 공유 창의 「이미지 저장」이 사진 앱 저장입니다. 이름이 「이미지로 저장」이니 안내문이 그 길을 설명합니다: 「이미지로 저장」을 누른 뒤 공유 창에서 「이미지 저장」을 고르면 사진 앱(갤러리)에 들어갑니다. 위 카드를 길게 눌러 「사진에 추가」를 눌러도 됩니다.
- 「복사」가 막히는 브라우저의 안내도 「이미지로 저장」을 누르라고 맞췄습니다.
- **그대로 둔 것** — 공유 창 경로(`navigator.share`) · 미리보기 위 `<img>` 길게 눌러 「사진에 추가」 · 「복사」 버튼 · 아이폰에서 같은 창을 여는 「공유」 버튼 숨김 · 데스크톱 「이미지로 저장」 내려받기(+「공유」) · v3.159 의 전천 지도 서양↔동양 줄 고정.

### ② 검증·배포
- `tools/test_v3159.py` 기대값을 v3.160 에 맞춰 고쳤습니다 — 판 검사는 「이상」, 모바일 버튼 이름 검사(B2·B5·B11)는 「이미지로 저장」 → **91/91 통과**(로컬·Vercel).
- 신규 `tools/test_v3160.py` **27검사** — 판·문서 6 · 아이폰 6(이름·공유 숨김·복사 보임·안내문·실제 버튼 누름 → 공유 창 PNG 1,457,587바이트 · 손짓) · 5폭 × 2(360·390·768·1024·1280 이름·넘침·오류) 10 · 데스크톱 3 · 계약 2 → **로컬 27/27 · Vercel 27/27 · GitHub Pages 27/27**.
- 스크린샷 `screenshots/v3160/` — 아이폰 카드 창(`ios390_modal` · 「이미지로 저장」+「복사」) · 데스크톱(`desktop1280_modal` · 「이미지로 저장」+「공유」+「복사」) · 카드 창 5폭(`modal_360x800` … `modal_1280x800`).
- `sw.js` 캐시 `2026-12-14.5` · 앱 표기 `v3.160` · `data-notices.js` 재생성(132개) · 커밋 `9aa3fa9`(제품) — Vercel(`https://parallax-kr.vercel.app`)·GitHub Pages(`https://lucasorange0302.github.io/parallax/`) 모두 **HTTP 200 + `v3.160` + 캐시 `2026-12-14.5`** 확인.

### 남긴 판단 / 참고
- 이름을 되돌리면 버튼 글자(「이미지로 저장」)와 실제 동작(공유 창이 열림)이 어긋나 보일 수 있어, **안내문이 그 길을 설명**하는 쪽으로 맞췄습니다 — 「이미지로 저장」을 누른 뒤 공유 창에서 「이미지 저장」을 고르면 사진 앱(갤러리)에 들어갑니다.
- `tools/test_v3158.py`·`test_v3159.py` 가 지난 두 판에서 저장소에 올라가지 않은 채 남아 있어, 이번에 `test_v3160.py` 와 함께 올렸습니다.

## 2026-12-14 15시 카드 저장·지도 줄 고정 (44.11) — 📱 아이폰에서 「오늘 밤 카드」가 사진 앱(갤러리)에 저장되지 않던 것 · 🌏 전천 지도에서 서양↔동양을 바꾸면 줄이 달라져 지도가 덜컹거리던 것 · 「v3.159」

남현님이 직접 짚은 두 제보를 한 판에 고쳤습니다. **20개 화면 상태**(핵심 4탭 + 허브 서브탭 9 + 단독 7) × 2기기(390·1280) 실브라우저 — **가로 넘침 0 · 콘솔 오류 0**. 카드 창은 5폭(360·390·768·1024·1280)에서 넘침 0.

### ① 📱 「오늘 밤 카드」의 「이미지로 저장」이 아이폰 사진 앱에 들어가지 않던 것 (이번 판의 수정)
- 제보: 「오늘밤 카드에서 이미지로 저장을 눌러도 갤러리 앱에 저장이 안돼」(iPhone 16 Pro · 사파리/홈 화면 앱).
- 원인: 저장이 `<a download>` 하나뿐이었습니다. 아이폰 사파리는 그 링크를 사진 앱에 넣지 않고 **파일 앱의 내려받기 폴더**로 보내며, 홈 화면 앱(standalone)에서는 아무 일도 일어나지 않습니다. 웹에서 사진 앱에 넣는 표준 길은 **공유 창**(Web Share)이고, 공유 창의 「이미지 저장」이 곧 사진 앱 저장입니다.
- 고침 ① 손에 든 기기(아이폰·아이패드·안드로이드)에서는 「**사진 앱에 저장**」이 `navigator.share({ files: [PNG] })` 로 공유 창을 엽니다 — 공유 창에서 「이미지 저장」을 누르면 사진 앱에 들어갑니다.
- 고침 ② 공유 창은 **누른 손짓 안에서만** 열립니다. `canvas.toBlob` 은 다음 차례에 끝나 손짓이 끊기므로, PNG 를 `toDataURL` → Blob → File 로 **동기**로 한 벌 만들어 둡니다(카드 창이 뜬 60ms 뒤 미리, 그 전에 누르면 `save()` 가 같은 손짓 안에서). 같은 그림을 두 번 인코딩하지 않습니다.
- 고침 ③ **길게 눌러 저장** — 그린 그림을 미리보기 위에 같은 크기의 `<img>` 로 얹고, 그 그림에만 `-webkit-touch-callout: default` · `user-select: auto` 를 되살렸습니다(사이트 다른 곳의 길게 누르기 잠금은 그대로). 카드를 길게 누르면 iOS 기본 메뉴의 「사진에 추가」로도 사진 앱에 들어갑니다.
- 고침 ④ 공유를 **닫으면**(AbortError) 조용히 끝내고, 공유가 **거부되면**(권한·정책·홈 화면 앱) 예전 `<a download>` 로 내려받은 뒤 「카드를 길게 눌러 사진에 추가」를 안내합니다. 「복사」 버튼(`ClipboardItem`)도 넣어 카카오톡·메시지에 바로 붙여넣을 수 있습니다.
- 데스크톱은 그대로입니다 — 「이미지로 저장」이 내려받기 폴더에 PNG 로 저장하고, 공유되는 브라우저에서만 「공유」 버튼이 보입니다.
- 실측(390×844 · 아이폰 UA + 공유 창 흉내): PNG **1,454,834바이트(1.4MB)** · 파일 이름 `parallax-2026-12-14-서울.png` · 공유 호출 1회(파일 1장 · `image/png` · 손짓 안) · 취소 → `how=share-cancel`(내려받기 안 함) · 거부 → `how=download-fallback`(공유 오류 `NotAllowedError`) · 미리보기 `<img>` 가 캔버스와 **같은 자리·같은 크기**(356×445 @ x17 y242) · `naturalWidth` 1080.
- 버튼 이름·안내는 기기에 맞춰 붙습니다 — 아이폰·안드로이드: 「사진 앱에 저장」 + 「복사」, 데스크톱: 「이미지로 저장」(+ 「공유」).

### ② 🌏 전천 지도에서 서양 ↔ 동양을 바꾸면 줄이 달라져 지도가 덜컹거리던 것
- 제보: 「전천 지도에서 동양 서양 전환할때 서양 IAU88별자리랑 천상열차분야지도의 줄이 달라져서 불편해」.
- 원인: `.skymap-culture` 가 `flex-wrap` 이고 상태 설명(`#skyCultureNote`)이 버튼 옆에 붙어 있었습니다. 설명이 「서양 IAU 88별자리」(98px) ↔ 「동양 천상열차분야지도 · 312성좌」(171px)로 바뀌면서 **폭 경계에서만** 한 줄/두 줄이 갈렸습니다 — 실측 430×932: 서양 40px · 동양 67px → `#skyMap` y **442 → 469(27px)**.
- 고침: 버튼 두 개는 윗줄(`white-space: nowrap`), 설명은 `flex: 1 0 100%` 로 **언제나 제 줄** — `line-height`/`height` 19px 고정, 넘치면 `…`(ellipsis). 어느 폭에서도 서양/동양이 같은 높이입니다.
- 결과(실측 · 서양 → 동양 → 서양): **360·390·768·1024·1280 모두 `.skymap-culture` 높이 변화 0px · `#skyMap` y 변화 0px · 문화 버튼 top/left 변화 0px**. 모바일 360·390 은 67 → 63px(줄 간격 8 → 4), 데스크톱은 34 → 57px(설명이 제 줄)로 **고정**됩니다.
- 라이브 하늘은 설명 글이 없고 상태 낱말이 서양/동양 두 글자로 같아, 전환해도 조작 줄 높이·하늘 위 좌표 변화 **0px**(390·1280 실측).

### ③ 검증·배포
- 신규 `tools/test_v3159.py` **91검사** — 판·문서 9 · 아이폰 카드 11(공유 창·실제 버튼 누름·취소·폴백) · 길게 누르기 5 · 데스크톱 6 · 계약 유지 4 · 화면 22(카드 창 5폭 × 4 + 20화면 × 2기기) · 문화 전환 34(2 + 5폭 × 6 + 라이브 2).
- 스크린샷 `screenshots/v3159/` — 아이폰 카드 창(`ios390_modal` · 「사진 앱에 저장」+「복사」) · 데스크톱 카드 창(`desktop1280_modal` · 「이미지로 저장」+「공유」+「복사」) · 카드 창 5폭(`modal_360x800` … `modal_1280x800`) · 전천 지도 서양/동양 5폭(`skymap_360x800_west|east` … `skymap_1280x800_west|east`) · 고치기 전(`before_430x932_west` 40px · `before_430x932_east` 67px — 옛 규칙을 되살려 찍은 대조 그림, 지도 y 27px 차이).
- `sw.js` 캐시 `2026-12-14.4` · 앱 표기 `v3.159` · `data-notices.js` 재생성(131개) · 커밋 `3a67bab`(제품) — Vercel(`https://parallax-kr.vercel.app`)·GitHub Pages(`https://lucasorange0302.github.io/parallax/`) 모두 HTTP 200 + `v3.159` + 캐시 `2026-12-14.4` 확인.

### 남긴 판단 / 참고
- 공유 창을 먼저 띄우는 대상을 **손에 든 기기(아이폰·아이패드·안드로이드)** 로 좁혔습니다. 윈도우 크롬·맥 사파리에도 Web Share 가 있어, 그대로 두면 데스크톱에서 「저장」을 눌렀을 때 내려받기 대신 공유 창이 떠 오히려 불편해집니다. 데스크톱은 지금처럼 내려받기입니다.
- 아이폰 **홈 화면 앱(standalone)** 에서 `navigator.share` 가 막히는 경우가 있어, 그때는 내려받기 + 「길게 눌러 사진에 추가」로 폴백합니다. 실제 사진 앱 저장은 공유 창에서 남현님이 「이미지 저장」을 누르는 동작이라, 헤드리스 검사로는 **공유 창이 열리는 데까지**만 확인했습니다 — 실기기에서 한 번 확인이 필요합니다.
- 길게 누르기가 iOS 기본 메뉴를 띄우려면 그 그림에만 콜아웃 잠금을 풀어야 해서, `.nc-frame img` 한 곳에만 예외를 두었습니다(사이트 전체 `-webkit-touch-callout: none` 규칙은 그대로).

## 2026-12-14 12시 낮 정기 점검 (44.10) — 📱 가로로 든 폰에서 라이브 하늘 오른쪽 조작 줄이 화면 위로 넘치던 것 · 「v3.158」

정기 낮 점검. **20개 화면 상태**(핵심 4탭 + 허브 서브탭 9 + 단독 7) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**, 사람이 누르는 순서로 본 흐름 **30/30**. 그러다 이번에 처음으로 **가로 화면(높이 360~430px)** 을 재 보았고, 라이브 하늘의 오른쪽 조작 줄이 화면 위로 넘치는 것을 찾아 고쳤습니다.

### ① 📱 가로 화면에서 조작 줄(🛰 🔍 🔭 ⭐ ＋ 70° －)이 위로 넘치던 것 (이번 판의 수정)
- 실측(고치기 전, `mobile.html` — 아이폰을 가로로 들면 이 판이 뜹니다. 매니페스트 `orientation: "any"`):
  - **844×390** 조작 줄 y **−5** → 맨 위 🛰 버튼이 5px 잘림. 그리고 🛰 가 위쪽 「센서 꺼짐」 칩(x 790~834 · y 10~35)을, 🔍 가 「딥스카이 OFF」 칩(y 43~68)을 **덮었습니다**.
  - **740×360** y **−35** → 🛰 의 35px(80퍼센트)가 화면 밖 · **667×375** y **−20** · **932×430** 은 잘리지는 않지만 🔍 가 「딥스카이 OFF」 칩을 **1,100px²** 덮음.
- 원인: 조작 줄은 아래에 붙어 있고 세로 길이가 **305px**(버튼 44 × 6 + 화면각 70° 라벨 + 간격). 가로 화면의 하늘 높이는 312px(높이 390)~352px(높이 430)라, 아래에서 12px 띄우면 위로 5~35px 넘칩니다. 세로 화면(766px)·태블릿·데스크톱에서는 여유가 있어 지금까지 드러나지 않았습니다.
- 고침(`styles.css`): **화면 높이 470px 이하 + 모바일 판**(`html[data-layout="mobile"]`)에서만 조작 줄을 **두 칸(4행 × 2열)** 으로 접습니다 — 305px → **188px**. 버튼은 **44px 그대로**(손가락 닿는 면을 줄이지 않았습니다). 왼쪽 열에 🛰 🔍 🔭 ⭐, 오른쪽 열에 ＋ · 70° · － 가 세로로 놓입니다.
- 결과(실측): **844×390 y 116~304 · 740×360 y 86~274 · 667×375 y 101~289 · 932×430 y 156~344** — 화면 밖으로 나간 버튼 **0**, 위쪽 칩·「시야 중앙」 카드·⚙ 조작 줄과 겹친 면적 **0**, 버튼 크기 **44px**.
- 세로 화면·데스크톱은 **그대로**입니다: 390×844 y 453(한 줄·44px) · 360×800 y 409 · 1280×800 36px 한 줄, 542px 하늘 안에 들어옴.

### ② ✅ 점검한 것 (수정 없음)
- **관측 명소 34곳 공식 사이트**: 정상 28 · 방화벽 차단 4(영양 반딧불이·영천 보현산 = 데이터센터 IP 에 404 위장, 제주별빛누리 = 200+차단 본문, 강화 마니산 = 200+`errorDeny` 넘김) · 응답 없음 2(김해천문대·부산시민천문대 금련산) — **주소를 바꿀 근거 없음**(지난 회차와 같음).
- **공유 게시판·사진첩**: `pending_moderation_count()` **게시판 0 · 댓글 0 · 사진 0**. 공개 상태 그대로 — 시드 글 1(옛 이름 「별너울」) · 「소세지」 사진 1(관리자 결정 대기).
- **실브라우저 흐름 30/30**: 하단 4탭 · 더보기(22항목) · 지역 17시·도 → 시·군·구 · 위경도 직접 입력 · 도감 검색·상세(사진 6장) · 관측 지도(시·도 17) · 달력 · 게시판 · 고도 곡선 · 뉴스 30 · 학습관 · 라이브 캔버스 · 오늘 밤 카드.
- **가로 화면 3종 추가 점검**(844×390 · 932×430 · 390×600): 20화면 가로 넘침 0 · 콘솔 오류 0. 이름표 겹침 0(5기기 × `LiveSky.labelGuard`).

### ③ 검증·배포
- 신규 `tools/test_v3158.py` **27검사** — 판·문서 6 · 가로 화면 16(4크기 × 잘림·겹침·두칸·콘솔) · 세로·데스크톱 3 · 안전성 2(20화면 × 2기기).
- **로컬 27/27** · **Vercel 27/27**(배포 후) · 회귀: `audit_v3152` 20화면 × 5기기 **문제 0**(로컬·실서버) · `test_v3157` **82/82**(로컬).
- 스크린샷 `screenshots/v3158/` — 고치기 전 `before_844x390`(🛰 가 「센서」 칩 위) · 고친 뒤 `after_844x390`·`after_740x360`·`after_667x375`·`after_932x430`·`after_390x844`·`after_1280x800`.
- `sw.js` 캐시 `2026-12-14.3` · 앱 표기 `v3.158` · `data-notices.js` 재생성 · 커밋 `d9d07d0` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.158` + 캐시 `2026-12-14.3` 확인.

### 남긴 판단 / 참고
- 조작 줄을 접는 기준을 **화면 높이 470px** 로 잡았습니다. 한 줄(305px)로 두고 위 칩(아래 68px)을 비켜 가려면 화면이 480px 넘어야 하는데, 932×430 에서도 🔍 가 딥스카이 칩을 덮어 여유를 10px 더 두었습니다. 480px 이상(태블릿 가로·데스크톱)은 지금처럼 한 줄입니다.
- 이름표 금지 띠(위 92px)는 가로 화면에서 하늘 높이의 30퍼센트를 차지합니다. 칩이 실제로 차지하는 높이(68px)보다 여유가 있지만, 이름표가 칩 사이로 비집고 들어오던 예전 제보(v3.143)를 되살리지 않으려고 그대로 두었습니다.
- 인트로 「PARALLAX」 로고 전용 서체는 이번에도 시스템 폰트 그대로입니다(남현님 선택 대기).

## 2026-12-14 03시 새벽 업데이트 (44.9) — 🐉 동양 사신수를 28수 본체 위로 다시 앉히다 · 천문학자 38명 · 인트로 새 단장 · 「v3.157」

정기 야간 대규모 업데이트. **20개 화면 상태**(핵심 4탭 + 허브 서브탭 9 + 단독 7) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 글자 잘림 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**. 이번 판은 남현님이 직접 짚은 세 가지(동양 별자리 그림 배치 · 천문학자 수 · 확대하면 작아지는 문양)와 인트로 화면·첫 화면 순서를 한 번에 손봤습니다.

### ① 🐉 동양 사신수를 28수 **본체** 위에 다시 앉히다 (이번 판의 업그레이드)
- 제보: 「동양별자리그림」 → 「위치 점검해주고」 → 「배치 다시 해줘」.
- 원인(실측 확인): `tools/gen_eastart.py` 가 사신수 중심을 잡을 때 그 구역(m01~m07 등)에 딸린 **부속 성좌까지** 모두 넣었습니다. 청룡 구역에는 남쪽으로 50°까지 내려간 성좌(庫樓·柱·衡·南門)가 있어, 중심이 **본체보다 11.6° 남쪽**으로 끌려갔습니다.
- 고치기 전 실측(28수 본체 별이 그림 사각형 **안**에 들어온 비율): **청룡 18% (33개 중 6개) · 현무 39% (28개 중 11개) · 백호 37% (62개 중 23개) · 주작 15% (79개 중 12개)**. 그림 크기도 34.5°·38.8°·35.1°·39.2° 로, 7수 본체 길이(72~93°)의 1/3 남짓만 덮었습니다.
- 고침 ① **본체 7수(01A~07A · 08A~14A · 15A~21A · 22A~28A)의 실제 별만**으로 중심·축·크기를 다시 계산했습니다 — 중심은 본체 별의 구면 중심, 축은 첫 수(머리)→끝 수(꼬리), 크기는 본체 별의 가로·세로 각크기.
- 고침 ② **회전 등거리 투영(proj:'eq')** 을 새로 넣었습니다. 90°가 넘는 그림은 접평면 3점 정합으로는 모서리가 30px 넘게 어긋나서(실측) 쓸 수 없었습니다. 이제 `eastart.js` 가 그림 픽셀↔하늘을 직접 계산합니다.
- 고침 ③ 앱이 사신수를 **칸(셀)으로 나눠** 그립니다(그림 폭 140px마다 한 칸). 9점 한 장 아핀은 주작에서 최대 128px(9°)까지 어긋났는데, 칸마다 아핀을 쓰면 15px(1°) 안쪽입니다. 화면 밖 칸·카메라 뒤 칸은 건너뛰어 크게 확대해도 조각이 뜨지 않습니다.
- 고침 ④ 페이드를 「그림 중심까지의 각거리」에서 **「화면 가운데에서 그림 사각형까지의 거리」** 로 바꿨습니다. 100°짜리 사신수는 머리를 보면서도 그림 중심은 40° 밖이라, 예전 규칙으로는 통째로 사라졌습니다.
- 고침 ⑤ 머리·꼬리 방향 정합 — 청룡·현무·주작은 첫 수가 머리, **백호만 머리가 삼수(參)** 입니다(奎는 「兩髀之閒」이라 꼬리 끝). 주작 원본은 세로로 그려져 있어 90° 돌려 머리를 왼쪽으로 맞췄습니다.
- 고침 ⑥ 현무 원본에 그려져 있던 **가짜 별자리(북두칠성 모양 9개 별 + 잇는 선)와 동심원 장식**을 지웠습니다(`tools/clean_eastart_src.py`). 실제 하늘의 별과 헷갈리던 부분입니다.
- 결과(같은 자로 다시 잼): **본체 별 100%가 그림 안**(청룡 33/33 · 현무 28/28 · 백호 62/62 · 주작 79/79), 그림 폭 **81.2°·107.8°·90.9°·119.1°** = 7수 길이의 100~113%, 축 방향 오차 **0.2~1.4°**. 전후 비교 그림 `screenshots/v3157/check_before_*.png` ↔ `check_after2_*.png`.
- 28수 성도 판 36장 · 견우·직녀 · 삼원 성곽 인장 3장도 그림 중심이 성좌 별 중심에서 **4° 안쪽**임을 검사로 확인했습니다(회귀 방지).

### ② 👤 천문학자별 보기 14명 → **38명** (시대순 51항목)
- 제보: 「천문학자 수가 너무 적어」.
- 더한 사람(24명): 아리스토텔레스 · 아리스타르코스 · 히파르코스 · 장형(張衡) · 알 수피 · 이순지·김담(칠정산) · 티코 브라헤 · 홍대용(지전설) · 에드먼드 핼리 · 샤를 메시에 · 캐롤라인 허셜 · 프리드리히 베셀(연주시차 0.314″ — 이 사이트 이름 PARALLAX 와 직결) · 애니 점프 캐논 · 아서 에딩턴 · 세실리아 페인-가포슈킨 · 얀 오르트 · 찬드라세카르 · 츠비키 · 가모프 · 낸시 그레이스 로만 · 조슬린 벨 버넬 · 베라 루빈 · 스티븐 호킹 · 칼 세이건.
- 51개 항목이 **연대순**으로 이어지고(기원전 4세기 → 2026년), 「고대·중세」 필터에서 11항목·인물 8명이 나옵니다. 기존 시대순·천문학자별 UI·시대 필터·개념 검색은 그대로 동작합니다(검색 회귀 검사 포함).

### ③ 🔍 확대하면 동양 성좌 문양이 작아지던 것
- 제보: 「확대하면 그림이 작아지는건 이유가 있는거야?」 → 「동양 성좌문양」.
- 원인: 문양 크기가 `clamp(44 + …, 44, 110)` 로 **110px 상한**이었고, 게다가 「화면에서 46px 보다 작을 때만」 그리는 조건이라 **확대해 46px 을 넘으면 별 4개 이상 성좌의 문양이 아예 사라졌습니다**.
- 고침: 상한을 **화면 짧은 변의 55%** 로 두고 성좌가 화면에서 커진 만큼 문양도 커집니다. 판정은 화면 px 이 아니라 **하늘 각크기 6°** 로 바꿔 확대해도 사라지지 않습니다. 별 하나짜리 성좌는 하늘 4.5° 크기로 그린다고 보고 바닥을 뒀습니다(화면 상자가 0이라 확대해도 안 커지던 것). 문양 그림도 128px → 192px 로 다시 그려 크게 써도 뭉개지지 않습니다.
- 실측(390폭, 시야 70°→50°→30°): 문양 크기 **49·69px → 69·79px → 115px**, 별 4개 이상 성좌의 문양 6개 중 3개가 30°에서도 남아 있습니다(고치기 전에는 0개).

### ④ ✨ 인트로 화면 새 단장 — 「깔끔하고 멋지게」
- 제보: 「인트로 화면도 좀 깔끔하고 멋지게 고쳐봐」.
- 밤하늘을 세 층(먼·중간·가까운)으로 나눠 별마다 아주 느리게 다르게 흔들리게 했습니다(연주시차의 결). 은하수는 보이는 띠 대신 **여섯 덩이 옅은 빛무리**를 이어 붙여 경계가 없고, 별자리 선은 같은 모양을 **살짝 어긋난 두 겹**으로 그려 「지구가 움직이며 별이 조금씩 옮겨 보이는」 모습을 옮겼습니다.
- 글자는 흐림이 걷히며 떠오르고, 아래로 가는 금빛 선이 자랍니다. 가장자리 비네트로 가운데 글자만 또렷합니다. 모바일·데스크톱 모두 가운데 정렬(데스크톱은 별자리 폭을 960px 로 제한), 레드라이트 팔레트 대응, `prefers-reduced-motion` 이면 애니메이션 없이 한 장만.
- 기존 동작 그대로: **약 2.8초 자동 페이드아웃 · 누르면 즉시 건너뛰기 · 첫 방문 환영 안내 1회**(검사로 확인).

### ⑤ 🌙 앱 첫 화면을 「오늘 밤」으로
- 제보: 「앱 첫페이지를 오늘밤으로 해줘」.
- `views.js` 의 기본 화면(`DEFAULT`)을 `live` → **`today`** 로 바꿨습니다. 해시 없이 열면 이제 「오늘 밤」이 먼저 열리고(모바일·데스크톱 모두 확인), 라이브 하늘은 `#live` 로 열 때 그대로 동작합니다. 탭 표시(오늘 밤 활성)도 이미 today 로 맞춰져 있어 어긋남이 없었습니다.

### ⑥ 검증·배포
- 신규 `tools/test_v3157.py` — 판·문서 11 · **사신수 배치 수치 10**(본체 별 100%·축오차 ≤3°·길이=7수·견우/직녀/판/삼원 중심·기준점 일치) · 실브라우저 그림 6 · 문양 확대 4 · 천문학자 6 · 인트로 7 · 첫 화면 4 · 안전성 25 · 레드라이트 3 · 스크린샷 5.
- **로컬 82/82** · **Vercel 26/26**(그림 6 · 인트로 7 · 첫 화면 5 · 레드라이트·스크린샷 8) · **GitHub Pages 12/12**(그림 6 · 천문학자 6).
- 회귀(로컬): `test_v3156` **42/42** · `test_v3155` **48/48** · `test_v3154` **47/47** · `test_v3151` **56/56** · `test_v3150` **107/107**. (v3.151 검사 중 사신수 그림 검사는 새 투영(proj:'eq')·새 페이드 규칙에 맞게 다시 썼고 — 제품 계약은 더 세짐 — v3.156 검사는 판 번호를 「이상」으로 넓혔습니다.)
- 그림 도구: `tools/fig_eastart_check.py`(하늘에 얹힌 모습을 역투영으로 그려 확인) · `tools/clean_eastart_src.py`(현무 배경 장식 제거) · `tools/see_v3157.py` · `tools/see_v3157_splash.py`.
- 스크린샷 `screenshots/v3157/` — 사신수 `east_qinglong·xuanwu·baihu·zhuque_390`(그 별자리가 높이 뜨는 밤으로 시계를 돌려) · 실서버 `*_remote_390` · 천문학자별 화면 · 인트로 전/후(`splash_before_*` ↔ `splash_after2_*`, 390·1280) · 첫 화면(`first_screen_today_390`) · 레드라이트(`red_east_390`) · 전후 비교 `check_before_*` ↔ `check_after2_*`.
- `sw.js` 캐시 `2026-12-14.2` · 앱 표기 `v3.157` · `data-notices.js` 재생성(129개) · 커밋 `53c7e7b` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.157` + 캐시 `2026-12-14.2` 확인.

### 남긴 판단 / 참고
- 사신수는 7수 본체 띠가 그림보다 훨씬 길죽해(5~12:1) 세로를 그대로 두면 띠 밖으로 크게 넘칩니다. **길이는 7수에 꼭 맞추고 세로 왜곡은 「띠에 맞춘 값」과 「그림 원래 비율」의 기하평균**으로 잡았습니다(현무가 가장 눌립니다 — 띠가 99°×19° 인 반면 그림이 1.2:1). 20% 농도로 얹히는 배경 그림이라 이 선을 택했습니다.
- 백호의 머리를 삼수(參) 쪽으로 두었습니다. 28수 순서(규→삼)를 그대로 머리→꼬리로 읽으면 奎가 머리가 되는데, 奎는 『說文』에 「兩髀之閒(두 넓적다리 사이)」라 꼬리 끝입니다. 다른 해석이 있으면 한 줄만 바꾸면 됩니다(`BEASTS` 의 `head_end`).
- 사신수 그림은 여전히 **배경 그림**입니다(농도 0.16). 100°짜리 그림이 화면을 넓게 덮으므로 예전 30° 그림과 밝기 총량을 비슷하게 낮췄습니다.
- 인트로는 처음 3초의 인상만 담당합니다. 「PARALLAX」 로고 글꼴은 시스템 폰트 그대로라, 전용 서체를 넣으면 더 좋아집니다(다음 회차 후보).

## 2026-12-14 00시 야간 대규모 업데이트 (44.8) — 🍪 떠다니는 쿠키가 기록관 카드·체크리스트 글자 위에서 몸을 낮추게 하다 · 「v3.156」

정기 야간 대규모 업데이트. **20개 화면 상태**(핵심 4탭 + 허브 서브탭 9 + 단독 7) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 글자 잘림 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**. 이번 판은 지난 회차에 남겨 둔 **떠다니는 우주 쿠키(🍪)가 글자를 가리는 문제**를 풀었습니다.

### ① 🍪 쿠키가 글자 위에서 「몸을 낮추는」 규칙 (이번 판의 업그레이드)
- 실측(고치기 전, 화면을 격자로 훑어 쿠키가 놓일 수 있는 자리에서 글자를 12% 넘게 덮는 비율, 390폭): **준비·기록 39.0% · 우주 기록관 46.5% · 원리 깊이 보기 70.5% · 용어사전 51.5% · 천문 뉴스 47.7% · 관측 가이드 37.0% · 학습관 34.1% · 밤하늘 달력 36.1%**. 20화면 평균 **33.4%**.
- 눈에 보인 예: 관측 준비 체크리스트 「달 위상과 월출·월몰 시각 **확인**」 끝을 40px 원이 덮고, 원리 카드 「구경이 크면 왜 더 많이 보이는가 — 집광력과 분해**능**」을 가렸습니다(390폭 실브라우저 캡처 `before_records_390`·`before_science_390`).
- 원인: 쿠키는 지금까지 **화면 제목·패널 머리·소개 줄**(v3.127·v3.144·v3.152)만 비켜 갔습니다. 카드 본문·목록·체크리스트 행은 그 목록 밖이었습니다.
- 고침 ① **회피 대상을 읽는 글 전체로 넓혔습니다** — `p, li, dd, dt, summary, label, figcaption, blockquote, td, th` + 기록관 카드 본문(`.rec-body`)·체크리스트(`.checklist`)·용어사전·뉴스 카드·학습관 타일 제목·D-Day 카드.
- 고침 ② **본문 위에서는 몸을 0.5배로 낮추고 불투명도 .7** 로 지나갑니다. 40px 원이 글자 4~5자를 덮던 것이 **20px 원이 한 글자 끝을 스치는 정도**가 되어 글은 그대로 읽히고, 글자가 많은 화면에서도 쿠키가 아예 사라지지 않습니다(제목은 지금처럼 .06 으로 거의 투명 — 큰 글자라 원이 얹히면 바로 보입니다).
- 결과(고친 뒤, 같은 격자 실측 390폭): **준비·기록 3.8% · 우주 기록관 15.0% · 원리 깊이 보기 9.2% · 용어사전 15.6% · 천문 뉴스 14.6% · 관측 가이드 8.5% · 학습관 24.4% · 밤하늘 달력 5.4%**, 20화면 평균 **14.1%**. 남은 자리는 요약 카드의 숫자처럼 아직 목록에 없는 칸입니다(다음 회차 후보).
- 고침 ③ **본문에는 「비켜 가기」를 쓰지 않습니다.** 본문은 화면 어디에나 있어 밀어내면 바로 다음 글자에 걸립니다 — 실측: 원리 깊이 보기에서 쿠키가 20px 를 2.5초마다 왕복하며 떨었습니다. 속도를 바꾸는 비켜 가기는 **제목 띠에만** 남기고, 얹힌 넓이가 25% 를 넘고 띠가 얇을 때(140px 이하)·빠져나올 거리 90px 이하일 때만, 같은 자리에서는 한 번만 밉니다.
- 고침 ④ **울타리 위에 붙는 탭 띠를 인정했습니다.** 스크롤하면 허브 탭 띠(`.hub-tabs`)가 머리말 자리에 붙는데, 예전에는 그 띠를 모른 채 울타리 위를 8px 로 두어 쿠키가 탭 버튼 사이 좁은 띠에 갇혀 위아래로만 떨었습니다(실측: 기록관 390폭에서 **x 125 · y 8~113 을 30초 넘게 왕복**). 이제 붙어 있는 띠의 아랫변이 울타리 위가 되어 **좌우로 길게 흐릅니다**.

### ② 🌞 D-Day 카드에서 「한국에서 안 보임」이 두 번 찍히던 것
- 「금환일식 (한국에서 안 보임)」 카드가 **뱃지 + 제목**에 같은 말을 두 번 보여 주었습니다(2027-02-07 금환일식·2027-02-21·08-17 반영월식).
- 고침: 국내에서 안 보이는 일정의 제목에서 그 괄호만 덜어 냅니다. 지역이 들어 있으면 지역은 남깁니다 — 「개기일식 (스페인·이집트, 한국에서 안 보임)」 → **「개기일식 (스페인·이집트)」**. 자료(`data.js`)는 손대지 않고 보이는 글자만 정리했습니다.

### ③ 검증·배포
- 신규 `tools/test_v3156.py` **66검사** — 판·문서 10 · 쿠키 안전 8(7화면 × 8초 실시간: 순수 글자를 불투명하게 덮은 순간 0) · 쿠키 규칙 16(본문 위=작아짐 · 제목 위=거의 투명 · 빈 곳=원래 크기, 4화면) · 안전성 25(기기 5 × 5) · 레드라이트 3 · 스크린샷 4. **로컬 66/66 · Vercel 66/66 · GitHub Pages 66/66**(실서버는 한 번에 5분을 넘겨 쿠키 검사와 20화면 안전성 검사를 나눠 돌렸습니다).
- 회귀: `test_v3155` **48/48** · `test_v3154` **47/47** · `test_v3153` **44/44** · `test_v3152` **72/72** · `test_v3151` **56/56** · `test_v3150` **107/107** — 로컬·Vercel 모두. (v3.155·v3.152 검사는 판 번호·캐시 날짜를 「v3.155 이상 · 2026-12-13.4 이상」으로 넓혔습니다. 제품 계약은 그대로입니다.)
- 스크린샷 `screenshots/v3156/` — `before_records_390`·`before_science_390`(고치기 전, 불투명한 쿠키가 글자를 덮음) · `after_records_390`·`after_science_390_remote`·`after_glossary_390_remote`·`after_science_1280_remote`(작아진 쿠키) · `red_plan_390_remote`(레드라이트).
- 관측 명소 34곳 URL: HTTP **30곳 200**, 방화벽이 404로 위장한 차단 2곳(영양 반딧불이·영천 보현산 — 「Web firewall security」), 응답 없음 2곳(김해천문대·부산시민천문대). 주소를 바꿀 근거 없음.
- Supabase `pending_moderation_count` **0 / 0 / 0**(게시판·댓글·사진). 공개: 시드 글 1(옛 이름 「별너울」) — 관리자 결정 대기(손대지 않음).
- `sw.js` 캐시 `2026-12-14.1` · 앱 표기 `v3.156` · `data-notices.js` 재생성 · 커밋 `a38eced` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.156` + 캐시 `2026-12-14.1` 확인.

### 남긴 판단 / 참고
- 글자가 많은 화면(원리 깊이 보기·용어사전·천문 뉴스)에서는 쿠키가 화면 안에서 늘 작은 점으로 다닙니다. 40px 원이 글자를 덮는 것보다 낫다고 판단했습니다(숨기지 않아 「쿠키가 사라졌다」는 인상도 없습니다).
- 허브 상단 35px 띠(`--sat-top`)는 이번에도 건드리지 않았습니다(실기기 확인 전).
- 남은 14.1% 자리(요약 카드 숫자·일부 배지)는 다음 회차에 목록을 더 넓히면 줄일 수 있습니다.


## 2026-12-13 22시 야간 대규모 업데이트 (44.7) — ✍️ 한글 낱말이 「줍니 / 다」처럼 음절 중간에서 끊기던 것을 사이트 전체에서 고치다 · 「v3.155」

정기 야간 대규모 업데이트. **20개 화면 상태**(핵심 4탭 + 허브 서브탭 9 + 단독 7) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 글자 잘림 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**. 이번 판은 화면을 눈으로 훑으며 찾은 **한글 줄바꿈** 문제를 사이트 전체에서 고쳤습니다.

### ① ✍️ 한글 낱말이 음절 중간에서 끊기던 것 (이번 판의 업그레이드)
- 실측(고치기 전, 20화면): 낱말 중간에서 줄이 바뀐 자리가 **360폭 255곳 · 390폭 245곳 · 768폭 202곳 · 1024폭 190곳 · 1280폭 145곳**이었습니다.
- 눈에 보인 예: 사용 설명서 「폰을 하늘로 비추면 별·성운·별자리를 바로 찾아 **줍니 / 다**」, 같은 카드 「천체마다 상세 정보와 **난이 / 도**」, 설명서 허브 「「커뮤 / 니티」」, 용어사전 「지구에서 하늘을 둘러싼 거대한 구로 상상한 **것 / .**」·「춘분점을 0시로 하고 **동쪽 / 으로**」, 우주 기록 「… 빛이 108억 년 걸려 온 **것에 있습 / 니다**」, 학습관 「간상세포 … 파장이 짧은 빛(청록)을 **가장 / 잘 흡수합니다**」.
- 원인: 브라우저 기본 줄바꿈(CSS `word-break: normal`)은 한글을 **어느 음절에서나** 끊을 수 있습니다. 사이트 곳곳에 `keep-all`이 40여 곳 흩어져 있었지만 **본문 기본값에는 없어서**, 새로 쓴 문단·카드가 모두 이 규칙 밖이었습니다.
- 고침: `body` 에 **`word-break: keep-all` + `overflow-wrap: break-word`** — 낱말 단위로만 줄을 바꾸고, 낱말 하나가 줄보다 길 때(긴 주소·영문 이름)만 글자 단위로 넘깁니다. 계산·값·동작은 하나도 바꾸지 않았습니다(CSS 두 줄).
- 결과: 같은 20화면 × 기기 5종에서 **끊김 0곳**. 긴 주소는 200px 폭에서 3줄로 나뉘고 가로로 삐져나오지 않습니다(실측 `scrollWidth 200 = clientWidth 200`). 메일 주소처럼 **일부러 글자 단위로 끊는 자리**(`.mp-me-mail` 등 2곳)는 그대로 두었습니다.
- 대가: 낱말을 통째로 넘기느라 글이 몇 줄 길어져 페이지 높이가 **최대 +107px**(설명서 360폭) 늘었습니다. 늘어난 만큼 **가로 넘침 0 · 잘림 0 · 콘솔 오류 0** 을 확인했습니다.

### ② 🧪 밤하늘에 따라 실패하던 회귀 검사 안정화 (`test_v3152` C3~C5)
- 지난 회차에 `test_v3152` C3~C5 가 「시선 중앙에 별이 잡혀」 실패했습니다. 제품 문제가 아니라 **검사가 그날 밤 하늘에 기대고 있었던** 탓입니다 — 행성에서 10° 옆으로 시선을 옮겼을 때 그 자리에 별이 있으면 카드가 「시야 중앙 <별>」로 잠깁니다.
- 고침: 10° 옆 한 자리만 보지 않고 **별이 걸리지 않는 옆자리**(좌우 10°·위아래 8°·대각 14°·16°·20°)를 차례로 찾아 검사합니다. 검사하는 계약(「가까운 천체」 버튼·각도·누르면 그 방향으로)은 그대로입니다.

### ③ 검증·배포
- 신규 `tools/test_v3155.py` **48검사** — 판·문서 10 · 낱말 끊김 10(기기 5 × 끊김·콘솔) · 안전성 15(넘침·잘림·깨진 그림·빈 링크) · 긴 주소 2 · 레드라이트 3 · 회귀 4 · 전후 스크린샷 4. **로컬 48/48 · Vercel 48/48 · GitHub Pages 48/48**.
- 회귀: `test_v3154` **47/47** · `test_v3153` **44/44** · `test_v3152` **72/72**(C3~C5 안정화 뒤) · `test_v3151` **56/56** · `test_v3150` **107/107** — 로컬·Vercel 모두.
- `audit_v3154` 20화면 × 기기 5종 **문제 0** — 가로 넘침·깨진 그림·빈 링크·콘솔 오류 0, 전천 지도 이름표 겹침 0.
- 스크린샷 `screenshots/v3155/` — `before_/after_manual·glossary·science·records_390`(고치기 전/뒤) · `after_manual_full_390` · `red_manual_390`(레드라이트) · `p360/1280_manual`.
- 레드라이트: 붉은 팔레트(`--text #ea8567`)와 이름표 색 그대로, 그 화면에서도 끊김 0.
- 관측 명소 34곳 URL: HTTP **30곳 200**, 방화벽이 404로 위장한 차단 2곳(영양 반딧불이·영천 보현산 — 「Web firewall security」), 응답 없음 2곳(김해천문대·부산시민천문대). 주소를 바꿀 근거 없음.
- Supabase `pending_moderation_count` **0 / 0 / 0**(게시판·댓글·사진). 공개: 시드 글 1(옛 이름 「별너울」) — 관리자 결정 대기(손대지 않음).
- `sw.js` 캐시 `2026-12-13.7` · 앱 표기 `v3.155` · `data-notices.js` 재생성(127개) · 커밋 `c9d9257` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.155` + 캐시 `2026-12-13.7` 확인.

### 남긴 판단 / 참고
- 허브 상단 35px 띠(`--sat-top`)는 이번에도 건드리지 않았습니다(실기기 확인 전).
- 낱말 단위 줄바꿈이라 문단 끝줄이 한 낱말만 남는 경우가 드물게 생깁니다. 글자 갈림보다 낫다고 판단했습니다.
- 떠다니는 🍪 쿠키가 학습관 카드·관측 준비 목록 위를 지날 때 반투명해지지만 글자를 완전히 비키지는 않습니다 — 다음 회차 후보로 남깁니다.


## 2026-12-13 20시 야간 대규모 업데이트 (44.6) — 🔭 전천 지도에서 「토성해왕성」이 한 낱말로 읽히던 것을 고치고, 이름표 글자 폭을 실제 글꼴로 재다 · 「v3.154」

정기 야간 업데이트. **20개 화면 상태**(11화면 + 허브 서브탭 9) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**. 이번 판은 지도(전천 지도) 화면에서 눈으로 확인한 **이름표 겹침**을 고쳤습니다.

### ① 🔭 행성·달 이름표가 겹쳐 한 낱말로 읽히던 것 (이번 판의 업그레이드)
- 실측(고치기 전): 「토성」과 「해왕성」이 같은 오른쪽 자리에 겹쳐 찍혀 **「토성해왕성」**으로 읽혔습니다 — 390폭 **4.8×7.6px**, 1280폭 **6.3×9.2px**. 「달」 이름표도 「염소자리」와 **2.7×2.9px** 겹쳤습니다.
- 원인: 행성·달·해 이름표만 겹침 검사를 하지 않고 **늘 천체 오른쪽 6px**에 찍었습니다. 별자리 이름표(putLabel)는 겹침을 피했지만, 행성은 그 검사 밖이었습니다.
- 고침: 오른쪽 → 왼쪽 → 위 → 아래 → 대각(4곳) → 더 멀리(2곳) 순으로 **빈 자리를 찾아** 놓고, 열 자리가 다 차면 가장 덜 겹치는 자리를 씁니다 — 행성 이름은 사라지지 않습니다. 천체 점(행성 3.4px·달 7px·해 12px)도 작은 상자로 잡아 이름표가 다른 천체를 덮지 않게 했습니다.
- 순서: 행성·달·해는 날마다 자리가 바뀌므로 **별자리 이름보다 먼저** 자리를 잡습니다. 별자리 이름이 양보합니다.
- 함께: 방위 글자(북·동·남·서)와 고도 눈금(30°·60°)도 이름표가 비켜 가게 했습니다 — 「알타이르」 이름표가 서쪽 「서」와 **11×3px** 겹쳐 「알타이르서」로 붙어 보이던 것(390폭).

### ② ✍️ 이름표 글자 폭 — 어림수 대신 실제 글꼴로
- 예전에는 글자 폭을 `글자수 × 크기 × 0.98` 로 어림했습니다. 한글에서는 1~2px 모자라, 나란히 놓인 이름표의 잉크가 살짝 겹쳤습니다 — 「폴룩스」+「마차부자리」 **3.1×2.1px**, 「리겔」+「에리다누스자리」 3.5×4.5px, 「알타이르」+「화살자리」 23.2×1.1px(360폭).
- 고침: 화면 글꼴로 `measureText` 한 값을 상자로 쓰고(이름·크기별 캐시), 상자 여백을 2px로 넓혔습니다.
- 결과: 기기 5종 × 시각 4개(**20:13 · 05:00 · 12:00 · 23:30**) × 이름표 34~37개(방위 글자·고도 눈금 포함 39~43개)에서 **겹침 0**(1px 넘는 쌍 0) · **강제 배치 0**.

### ③ 검증·배포
- 신규 `tools/test_v3154.py` **47검사** — 판·문서 8 · 이름표 겹침 20(기기 5 × 4검사) · 행성 우선 10(기기 5 × 2) · 레드라이트 3 · 회귀 6. **로컬 47/47 · Vercel 47/47 · GitHub Pages 47/47**.
- 회귀: `test_v3153` 44/44 · `test_v3152` 72/72 · `test_v3151` 56/56 · `test_v3150` 107/107 · `audit_v3154` 20화면 × 5기기 문제 0.
- 스크린샷 `screenshots/v3154/` — `before_m_skymap`(고치기 전) · `p390_skymap_local/remote` · `p1280_skymap_local/remote` · `p390_skymap_red`(레드라이트).
- 레드라이트: 행성 이름표는 예전처럼 붉은 팔레트(RC.planet)이고, 겹침 0을 유지합니다.
- 관측 명소 34곳 URL: HTTP **30곳 200**, 방화벽이 404로 위장한 차단 2곳(영양 반딧불이·영천 보현산 — 「Web firewall security」), 브라우저 25초 응답 없음 2곳(김해천문대·부산시민천문대). 주소를 바꿀 근거 없음.
- Supabase `pending_moderation_count` **0 / 0 / 0**(게시판·댓글·사진). 공개: 시드 글 1(옛 이름 「별너울」) — 관리자 결정 대기(손대지 않음).
- `sw.js` 캐시 `2026-12-13.6` · 앱 표기 `v3.154` · `data-notices.js` 재생성(126개) · 커밋 `5f814af` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.154` + 캐시 `2026-12-13.6` 확인.

### 남긴 판단 / 참고
- 이름표가 몰린 밤(새벽 목성·화성)에는 오른쪽·왼쪽·위·아래로도 자리가 없어 **대각·더 먼 자리**를 씁니다. 그래도 없으면 가장 덜 겹치는 자리를 골라 이름을 남깁니다(검사 C2).
- 상자 여백을 2px로 넓히면서 별자리 이름표가 시간대에 따라 1~2개 줄었습니다(37 → 32~38). 겹쳐 읽히는 것보다 덜 보이는 편이 낫다고 판단했습니다.
- 허브 상단 35px 띠(`--sat-top`)는 이번에도 건드리지 않았습니다(실기기 확인 전).


## 2026-12-13 18시 야간 대규모 업데이트 (44.5) — 📰 뉴스 카드 본문에 박혀 있던 NASA 사이트 메뉴를 걷어 내고, 항공학 교재로 덮이던 목록을 기사로 다시 채우다 · 「v3.153」

정기 야간 업데이트. **20개 화면 상태**(11화면 + 허브 서브탭 9) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**. 뉴스 화면에서 눈에 걸린 두 가지를 고쳤습니다 — 카드 본문에 그 사이트의 **메뉴**가 그대로 나오던 것, 그리고 **30건 중 23건이 항공학 교재**여서 뉴스가 아니던 것.

### ① 📰 APOD 카드·상세 창 — 사이트 메뉴가 본문으로 나오던 것
- 원인 실측: 뉴스 API 가 NASA 쪽 글을 받아 올 때 그 페이지의 메뉴 띠와 소개문이 **요약에 함께** 들어옵니다. APOD 기사의 요약 **359자** 가운데 실제 내용은 「Geminid Meteors over」 뿐이고 나머지는 `APOD Science APOD APOD: 2026 December 13 –… Today’s APOD Archive Submissions Index Search Calendar RSS Education About Discuss · APOD Astronomy Picture of the Day · Discover the cosmos! Each day a different image or photograph …` 였습니다.
- 카드는 본문을 세 줄까지만 보여 주므로 **첫 세 줄이 전부 메뉴**였고(390폭 카드 실측), 상세 창에서는 그 359자가 **통째로** 나왔습니다.
- 고침: ① 메뉴 낱말을 하나씩 떼어 내고(`APOD·Science·Archive·Submissions·Index·Search·Calendar·RSS·Education·About·Discuss·Today’s`, 12개) ② 「2026 December 13 –」처럼 제목을 되풀이하는 날짜 ③ 「Discover the cosmos! …」 소개문 ④ 끝에 남은 「[…]」를 걷어 냅니다.
- 걷어 내고 남는 것이 사진 이름뿐이면 **`NASA 오늘의 천문사진 2026년 12월 13일 — 사진과 전문가 해설은 원문에서 볼 수 있습니다.`** — 359자에서 **56자 한 줄**로 줄고, 카드·상세 창이 같은 문장을 씁니다(검사 B2·B6).
- 메뉴 걷기는 **APOD 요약에만** 겁니다 — 일반 기사의 첫 낱말(「Science …」)을 떼지 않도록.

### ② 📰 기사 끝 보일러플레이트와 잘린 표시
- `… The post ESA Confirms First Themis Flight Test Will Not Take Place in 2026 appeared first on European Spaceflight.` 처럼 기사 끝에 따라붙던 문장을 지웁니다(이번 목록 30건 중 **18건**).
- 본문이 잘린 자리의 `[…]` 는 `…` 로 바꿉니다(30건 중 **16건**).

### ③ 📚 목록이 NASA 항공학 교재로 덮이던 것 (이번 판의 업그레이드)
- 실측: 통합 목록 30건 중 **23건(77%)** 이 `nasa.gov/aeronautics/aeronautics-stem/…` 의 항공학 입문 교재(`What is Lift?` · `Winglets` · `Ailerons` · `Fuselage` …)였습니다. 100건을 받아 보니 **92건**이 교재여서, 뒤 페이지를 더 받아도 기사가 나오지 않았습니다.
- 고침: 그 주소(또는 「BEGINNER’S GUIDE …」로 시작하는 요약)는 목록에서 빼고, 기사가 모자라면 **기사를 내는 다섯 곳**(SpaceNews · Ars Technica · NASASpaceflight · Spaceflight Now · European Spaceflight)에서 차례로 더 받아 합칩니다. 여러 곳에 한꺼번에 물으면 느린 한 곳에 걸려 목록이 비어 보여서 **한 곳씩** 받습니다.
- 결과: 지금 목록 **30건 · 7곳** · 교재 **0건**. 받는 대로 먼저 보여 주고(첫 7건은 1초 안), 채워지면 다시 그립니다(7 → 18 → 29 → **30건**까지 약 6초, 검사 C1·C3·C11).
- 통합 목록만 죽어도 출처 보충으로 10건 이상이 남고, 전부 실패하면 예전처럼 「확인된 한국어 소식」으로 넘어갑니다(검사 D1·D6).

### ④ ✍️ 문구
- 목록 아래 안내 한 줄: `기사는 Spaceflight News에서 실시간으로 받아옵니다. 🌐 번역으로 제목·요약을 한국어로 볼 수 있고, 카드 본문의 사이트 안내문과 NASA 학습 자료는 덜어 냈습니다.`
- APOD 상세 창: `오늘의 천문사진(APOD) 안내는 NASA APOD 페이지를 바탕으로 이 사이트에서 정리했습니다.` — 원문 요약(영어)이라는 예전 안내 대신.

### ⑤ 검증·배포
- 신규 `tools/test_v3153.py` **44검사** — 판·문서 8 · APOD 본문 11(단일 파일판 포함) · 목록 품질 12 · 실패 견디기 7 · 회귀 6(+스크린샷). 바깥 뉴스 API 는 고정 자료(`tools/fixtures/news/`)로 바꿔 돌립니다. **로컬 44/44 · Vercel 44/44 · GitHub Pages 44/44**.
- 회귀: `test_v3152` **72/72**(로컬·Vercel) · `test_v3151` **56/56** · `test_v3150` **107/107** · `test_v3124` **42/42** · `test_live_top_safe` **26/26**. `audit_v3153` 20화면 상태 × 5기기 **문제 0**(로컬·Vercel) — 뉴스 카드 30건 · 메뉴/보일러플레이트 0 · 학습 자료 0 · 빈 본문 0.
- 시험 도구 2건도 함께 손봤습니다 — ① 바깥 API 가 느릴 때 `networkidle` 을 30초 기다리다 멈추던 것을 **12초 상한**으로(`test_v38.open_page`), ② `test_v3152` 의 판 계약을 「v3.152 이상」, `test_live_top_safe` C-3 을 「안내/천체 이름/가까운 천체」로 넓힘(v3.152 에서 중앙 카드가 바뀐 것 반영).
- 스크린샷 `screenshots/v3153/` — `before_news_390`(메뉴가 세 줄) · `p390_news_local/remote` · `p390_apod_local/remote` · `d1280_news_local/remote` · `live_news_390/1280` · `live_news_apod_390/1280`.
- 관측 명소 34곳 URL: **HTTP 30곳 정상**, 브라우저로 1곳 더 확인(부산시민천문대 200) = **31곳 확인**. 방화벽이 404로 위장한 차단 2곳(영양 반딧불이 · 영천 보현산 — 「Web firewall security」), 응답 없음 1곳(김해천문대 25초). 주소를 바꿀 근거 없음.
- Supabase `pending_moderation_count` **0 / 0 / 0**(게시판·댓글·사진). 공개: 시드 글 1(옛 이름 「별너울」) · 시험 사진 「소세지」 1 — 관리자 결정 대기(손대지 않음).
- `sw.js` 캐시 `2026-12-13.5` · 앱 표기 `v3.153` · `data-notices.js` 재생성(125개) · 커밋 `fdab995` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.153` + 캐시 `2026-12-13.5` 확인.

### 남긴 판단 / 참고
- APOD 요약에는 **설명이 없습니다**(NASA RSS 요약이 사진 이름에서 잘려 있습니다). 그래서 지어내지 않고 날짜를 붙인 안내 한 줄로 바꿨습니다. 전문가 해설은 원문 링크가 그대로 이어 줍니다.
- 교재 거르기는 **좁게** 잡았습니다 — 주소에 `/aeronautics/aeronautics-stem/` 이 있거나 요약이 「BEGINNER’S GUIDE」로 시작할 때만. 다른 NASA 글(아르테미스·로만 망원경 등)은 그대로 남습니다.
- 출처 보충은 **한 곳씩 차례로** 받습니다(여러 곳에 한꺼번에 물으면 느린 한 곳에 걸려 목록이 비어 보였습니다 — 실측). 한 요청 4.5초 · 전체 12초에서 끊고, 그때까지 받은 것으로 채웁니다.
- 목록 15분 캐시는 그대로입니다 — 한 번 채우면 15분 동안은 다시 부르지 않습니다.


## 2026-12-13 저녁 라이브 하늘 정돈 (44.4) — 🔔 하단 안내가 낱말 중간에서 끊기고 조작 줄을 덮던 것 · 🎯 「가까운 천체」 찾기 · 「v3.152」

야간 대규모 업데이트. 20개 화면 상태(11화면 + 허브 서브탭 9) × 기기 5종(360·390·768·1024·1280) 실브라우저 — **가로 넘침 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0**. 사람이 보는 자리에서 눈에 걸린 **라이브 하늘 하단 3가지**를 고쳤고, 비어 있던 「시야 중앙」 카드를 **찾기 버튼**으로 바꿨습니다.

### ① 🔔 안내(토스트)가 화면 절반 폭에 갇혀 끊기고, 조작 줄을 덮던 것
- 원인 실측: `.toast` 가 `left:50%` + `max-width:90vw` 만 있어 **쓸 수 있는 폭이 화면 절반**으로 계산됐습니다. 390폭에서 긴 안내가 **195×85px**(약 4줄), 360폭에서 **180×106px** 이 되어 「보입니다」가 **「보입니 / 다」**, 「기억합니다」가 「기억합니 / 다)」로 갈라졌습니다.
- 고침: 폭을 내용에 맞추고(`width:max-content` · `max-width:min(90vw,460px)`) **`word-break:keep-all`** — 390 **351×43px 한 줄**, 360 **324×43px 한 줄**. 줄 높이 1.45 · 안쪽 여백 18px 로 카드와 같은 결.
- 자리: 라이브 하늘에서만 「시야 중앙」 카드와 ⚙ 조작 줄의 **실제 위쪽을 재서 그 위로** 띄웁니다. 겹친 면적 실측 **5,180px²(카드)·7,800px²(조작)** → **0**, 1024폭의 2,058px² → **0**. 다른 화면은 예전 자리(탭 바 위) 그대로입니다.

### ② 🎯 「시야 중앙」 카드 — 되풀이하던 방위 대신 「가까운 천체」 찾기
- 예전에는 중앙에 천체가 없을 때 `시야 중앙 — 남 30° (천체를 중앙 원에 맞춰 보세요)` — **위쪽 방위·고도 칩과 같은 말을 되풀이**했고, 좁은 폭에서 **「보세 / 요」**로 끊겼습니다.
- 이제 25° 안에 행성·달·해·성운·성단·은하가 있으면 **`가까운 천체 [해왕성] · 10°`** — 이름을 누르면 **그 방향으로 시선이 맞춰집니다**(찾기). 별(star)은 캔버스에 이미 이름이 붙으므로 후보에서 뺐습니다.
- 아무것도 없으면 **`중앙 원에 맞춰 보면 이름이 뜨는`** 한 줄만. 16방향 전수에서 카드 문구는 늘 이 셋 중 하나였고, 누른 뒤에는 `시야 중앙 해왕성 · 남동 44°` 로 바뀌며 시선이 **0.0° / 0.01°** 안으로 들어왔습니다(검사 C6).
- 카드에 `word-break:keep-all` · 이름 버튼과 찾기 버튼의 색을 나눠(금색 = 정보, 청록 = 찾기) 두 동작이 헷갈리지 않게 했습니다.

### ③ 🍪 떠다니는 우주 쿠키가 소개 문단을 가리던 것
- 제목(`h1`·`h2`)만 비켜 가던 목록에 **`.section-sub`·`.hero-sub`·`.eyebrow`·`.cat-panel-lead`·`.uc-note`** 를 넣었습니다. 도감 소개 문단 위로 옮겨 보니 투명도 **0.06** 으로 흐려져 글자를 가리지 않습니다(검사 D1).

### ④ ✍️ 문구 — 같은 말 덜어내기
- `✨ 별자리 숨김 — 별·은하수·행성·달만 보입니다. (그림 설정은 기억합니다)` → **`✨ 별자리 숨김 — 별·은하수·행성·달만 보입니다.`**(그림 설정을 기억한다는 안내는 버튼 title 이 전합니다).
- 시선 이동 안내 `천체 방향으로 시선을 맞췄습니다 — 남 68°.` → **`남 68° 방향으로 시선을 맞췄습니다.`**

### ⑤ 검증
- 신규 **`tools/test_v3152.py` 72검사** — 판·문서 9 · 토스트 40(5기기 × 라이브 겹침 3 · 폭 · 줄바꿈 · 다른 화면 회귀) · 시야 중앙 카드 10 · 쿠키 2 · 회귀 6 · 스크린샷. **로컬 72/72**.
- 회귀(로컬): `test_v3151` **56/56** · `test_v3150` **107/107** · `test_v3124` **42/42** · `test_live_top_safe` **26/26**. `audit_v3152` 20상태 × 5기기 문제 **0**.
- 시험 노후 1건도 함께 고침 — `test_live_top_safe` D-1 이 시야 최대를 **115°** 로 기대했는데, 이후 판에서 **180°** 로 넓어진 값과 어긋나 있었습니다(제품 문제 아님).
- 스크린샷 `screenshots/v3152/` — `p390_live_toast` · `p390_near_*` · `p390_live_toast_*` · `d1280_catalog_*`. 고치기 전은 `screenshots/v3151/p390_live_con_hidden.png`.
- 관측 명소 34곳 URL(HTTP + 브라우저): **정상 30곳**. 방화벽 차단 2(영양 반딧불이·영천 보현산 — 「Web firewall security」 404), 확인 불가 2(김해천문대·부산시민천문대 — 브라우저 25초 응답 없음). 주소를 바꿀 근거 없음.
- Supabase `pending_moderation_count` **0 / 0 / 0**(게시판·댓글·사진). 공개 상태: 시드 글 1(본문 옛 이름 「별너울」) · 시험 사진 「소세지」 1 — 둘 다 관리자 결정 대기.
- `sw.js` 캐시 `2026-12-13.4` · 앱 표기 `v3.152` · `data-notices.js` 재생성.
- 커밋 `aafb148` — Vercel·GitHub Pages 모두 HTTP 200 + `v3.152` + 캐시 `2026-12-13.4` 확인.

### 남긴 판단 / 참고
- 「가까운 천체」는 **화면 픽셀 거리**가 아니라 방위·고도로 잰 **각거리**로 고릅니다(화면이 넓어도 기준이 같도록). 한도는 25°.
- 별은 후보에서 뺐습니다. 넣어 보니 하늘 어디를 봐도 4~5° 안에 바이어 별이 있어 카드가 늘 별 이름만 띄웠습니다(실측: az 20°·alt 70° 에서 「카시오페이아자리 1 Cas · 4°」).

## 2026-12-13 밤 동양 성좌 그림 (44.3) — 🌏 천상열차분야지도 312성좌에 그림을 입히다 · 「v3.151」

남현님 요청 「동양 별자리도 그림 알려줄 수 있어?」 → 「그 시야 중앙에 있는것만 잘 보이게 해서」 → 「다 넣으면 안돼?」. 서양 별자리 그림(Stellarium 88종)은 있었지만 동양 모드에서는 그림이 통째로 숨겨져 있었습니다. 이제 **312성좌 전부**에 그림이 있고, **시선 정중앙에 가까운 것만** 또렷하게 떠오릅니다.

### ① 사신수 · 견우 · 직녀 — 금빛 선화 일러스트 6장
- **동방 청룡(각수~기수) · 서방 백호(규수~삼수) · 남방 주작(동정~진수) · 북방 현무(남두~동벽)** — 28수를 네 방향으로 나눈 구역의 별들로 중심을 잡고, 그 구역의 **머리 수 → 꼬리 수** 방향을 그림의 가로축으로 삼아 얹습니다. 구역이 바뀌면 그림도 하늘에서 같이 돕니다.
- **견우(牽牛 · 09A) · 직녀(織女 · 09E)** — 견우는 소를 끄는 청년, 직녀는 베틀 앞의 선녀. 두 별자리의 주축(베가·알타이르 일대)에 그림 가로를 맞췄습니다.
- 원본은 검정 배경 선화 PNG(`tools/eastart-src/`)입니다. 생성기가 **검정을 알파로** 바꾸고(금빛은 그대로), 내용 경계로 잘라 380px로 줄여 `assets/data/eastart/{id}.png` 로 씁니다.

### ② 28수 · 삼원 · 큰 성좌 — 성도(星圖) 판 39장
- 별자리의 **실제 별을 금빛 별빛으로 찍고**, 연결선을 금선으로 긋고, **한자 이름을 인장(印章) 틀**에 새겼습니다 — 천상열차분야지도처럼 「별 + 선 + 이름」이 한 장에 담긴 판입니다.
- 대상: 28수(견우는 일러스트) + 삼원(자미원 P05·P06 / 태미원 S01·S02 / 천시원 H01·H02 — 이 셋은 별판 대신 **성곽(城郭) 인장**) + 북극 P01 · 북두 P37 · 오제좌 P17 · 문창 P27 · 오거 19H · 남두 08A · 천진 10R · 관색 H16 · 대각 02B · 북락사문 13G.
- 아주 작은 성좌(묘 1.5° 같은 것)도 판이 보이도록 **최소 8°**로 키우고, 별 하나짜리(대각·북락사문)는 8° 판에 별 하나와 인장을 담았습니다.
- 넓게 퍼진 성좌는 판을 만들지 않습니다(투영 오차) — 그 별들은 아래 문양층이 맡습니다.

### ③ 312성좌 전부 — 금빛 광배 + 전통 문양
- 그림 파일이 없는 **274성좌**에는 ① 연결선 아래 **금빛 광배 두 겹**(넓고 옅은 빛 + 가는 금선) ② 별 1~3개짜리 작은 성좌에는 **전통 문양** 한 점(별표 · 성곽 고리 · 연화 · 운문 · 물결문 · 표장)을 놓습니다.
- 문양은 성좌 id 해시로 정해져 **늘 같은 것**이 나오고, 세로로 긴 성좌는 문양도 세워서 하늘 모양에 맞춥니다.
- 연결선이 아예 없는 **별 하나짜리 성좌 30여 개**(천일·태일·후·태자·태양수 등)도 그 별 자리에 별표 문양이 떠서 하늘이 비지 않습니다.
- 결과: **312/312** — 38성좌는 그림 파일, 274성좌는 광배·문양.

### ④ 시야 중앙 페이드 · 켜는 스위치
- **서양 별자리 그림과 같은 스위치 하나**(`✨ 별자리 그림` · `bw.live.conArt`)입니다. 서양 모드에서는 IAU 88 그림, 동양 모드에서는 이 그림이 나옵니다.
- 페이드는 **화면 중심까지의 픽셀 거리**로 잽니다(시선 방향 = 화면 중심). 반경은 서양(0.14 · 0.44 fov)보다 **좁게** 0.10 · 0.34 fov — 312성좌는 서로 가까워 넓히면 어지럽습니다.
- 프레임 간 지수 평활(약 0.19초)로 시선을 돌릴 때 툭 튀지 않고 피어오르고, **FOV 20° 아래로 좁히면** 서서히 사라집니다(서양과 같음). 레드라이트에서는 따뜻한 붉은색.

### ⑤ ✨ 별자리 보이기 / 숨기기 — 라이브 하늘·전천 지도 공용
- 남현님 「별자리 보이기 안보이기 기능도 추가해줘」. ⚙ 조작의 **「✨ 별자리 보이기」**(`#liveConBtn`)와 전천 지도의 **같은 버튼**(`#skyConBtn`)이 **상태 하나**(`localStorage bw.live.conShow`, 기본 켜짐)를 씁니다.
- 끄면 서양/동양 구분 없이 **연결선 · 이름표 · 별자리 그림**이 모두 사라지고 별·은하수·행성·달만 남습니다. 지도에서도 선과 이름이 사라집니다.
- **「✨ 별자리 그림」의 켜짐/꺼짐 값은 건드리지 않습니다** — 다시 켜면 이전 설정 그대로 돌아옵니다(검사 F2·F4·F8).

### ⑥ 🌙 달·해가 넓은 시야에서도 계속 작아집니다 (2026-12-13 제보 · IMG_2957)
- 「어느 각도 이상에선 달이 안 작아져」 — `moonRpx`/`sunRpx` 의 하한이 **6px**이라 시야 33°보다 넓히면 달·해가 지름 12px 로 붙박여 있었습니다.
- 하한을 **1.2px** 로 낮춰 30° 6.6px → 70° 2.8px → 140° 1.4px → 180° 1.2px 로 **실제 각지름(0.52°)을 따라 계속 작아집니다**.
- 별 코어 상한 `max(0.9, 달×0.5)`, 행성 상한 `max(1.0, 달×0.55)` 로 함께 내려 **「행성은 언제나 달보다 작다」·「별은 달보다 작다」 규칙은 그대로**입니다(검사 E1~E6).
- 「✨ 별자리 그림」 칩이 왼쪽 위에 앉으면서 같은 자리의 「Gaia DR4 …까지」 문구가 칩 뒤로 숨던 것도 함께 고쳤습니다 — 칩의 실제 아래 끝을 재서 그 아래(화면 위 77px)부터 그립니다(검사 H2).

### ⑦ 검증
- 신규 **`tools/test_v3151.py`** — 판·문서 · 312 커버(누락 0) · 주요 성좌 PNG 로드와 투영(3점 정합 왕복 오차 · 조각남 0) · 중앙 페이드 실측 · 서양 회귀 · 기기 2종 스크린샷.
- 그림 생성기 **`tools/gen_eastart.py`** — `data-eastern.js` 의 별 좌표로 판을 다시 그립니다(재현 가능). index.json 에는 기준점 3개와 함께 **3점 정합 오차(px)** 를 적어 두어 검증이 그대로 읽습니다.
- 스크린샷 `/workspace/screenshots/v3151/`.
- `sw.js` 캐시 `2026-12-13.3` · 앱 표기 `v3.151`.

### 남긴 판단 / 참고
- 사신수는 하늘 한 구역(70~90°)을 덮지만, 그림 한 장을 30° 안팎으로 얹었습니다. 90°를 한 장으로 그리면 접평면 왜곡으로 찢어져 보입니다.
- 성도 판의 한자 인장은 **장식**입니다. 성좌 이름은 지금처럼 한글로 따로 뜹니다(한자 병기 아님).
- 판 PNG 45장 합계 **1.83MB** — 처음 그림을 켤 때만 받고(서비스 워커 `data` 캐시), 그 뒤로는 캐시에서 읽습니다.
- 사신수·견우·직녀의 **원본 선화**는 `images`(AI 그림)로 만든 검정 배경 PNG 이고 작업 공간 `astronomy-site/tools/eastart-src/` 에만 둡니다(저장소 사본에는 넣지 않았습니다 — 실행에 쓰이지 않는 8MB). 판 39장은 `data-eastern.js` 만으로 언제든 다시 만들 수 있습니다.

## 2026-12-13 저녁 단순화 작업 (44.2) — 🧹 19개 화면을 11개로 묶고, ☰ 더보기를 29줄에서 13줄로 · 「v3.150」

남현님 요청 「오늘은 합칠 수 있는 페이지 합치고 더보기 항목 줄이는 단순화 작업 좀 해줘」. **기능은 하나도 지우지 않았습니다.** 흩어져 있던 19개 화면을 논리적으로 묶어 **11개 화면**(핵심 4탭 + 통합 허브 4 + 단독 3)으로 만들고, 9묶음 29줄이던 ☰ 더보기를 **4묶음 13줄**(데스크톱 12줄)로 줄였습니다. 예전 주소(#calendar·#sites·#mysky·#guide·#glossary·#science·#records·#spacearchive·#notices)는 그대로 살아 있고, 누르면 그 허브의 **알맞은 서브탭이 자동으로 열립니다**.

### ① 🧩 화면 통합 — 19 → 11
- **핵심 4탭(그대로)**: 「오늘 밤」 · 「전천 지도」 · 「라이브 하늘」 · 「도감」.
- **통합 허브 4개** — 위쪽에 서브탭 한 줄, 아래에 그 탭의 내용 하나만:
  | 허브 | 서브탭 | 묶인 예전 화면 |
  |---|---|---|
  | 🗓️ **관측 계획** | 관측 일정 · 관측 명소 · 준비 · 기록 | `#calendar` `#sites` `#plan` |
  | 💬 **커뮤니티** | 공유 게시판 · 내가 찍은 하늘 | `#board` `#mysky` |
  | 🎓 **천문 학습관** | 학습관 · 초보자 가이드 · 용어사전 · 관측 원리 · 우주 기록관 | `#learn` `#guide` `#glossary` `#science` `#records` |
  | 📰 **우주 소식 · 자료** | 천문 뉴스 · 우주 자료관 · 공지사항 | `#news` `#spacearchive` `#notices` |
- **단독 3**: `#lab`(촬영·광학 계산기) · `#manual`(사용 설명서) · `#mypage`(마이페이지).
- **용어사전을 떼어 냈습니다** — 지금까지는 초보자 가이드 안의 한 패널(`#glossaryPanel`)이었습니다. 이제 학습관의 **독립 서브탭**이고, 본문의 `#glossary` 링크도 그 탭을 엽니다.
- **자료관은 그대로 동적으로** — `space-ui.js` 가 만드는 사진 1만 장 화면은 이제 「우주 소식 · 자료」 허브의 패널로 들어갑니다(허브가 없으면 예전처럼 main 에 섹션으로 붙습니다).
- 허브 서브탭 줄은 스크롤해도 **머리말 바로 아래에 붙어 있습니다**(`position: sticky` · `--headh` 는 화면 폭·판에 맞춰 실제로 잰 값). 긴 명소 목록 아래에서도 탭 한 번이면 준비·기록으로 갈 수 있습니다.

### ② ☰ 더보기 — 9묶음 29줄 → 4묶음 13줄
- 상단: 🔎 **기능 찾기** + 📘 **패럴랙스 사용 설명서**(그대로).
- **🔭 관측 · 커뮤니티** — 🗓️ 관측 계획(일정 · 명소 34곳 · 준비/기록) · 🧮 촬영·광학 계산기 · 💬 커뮤니티(게시판 · 내가 찍은 하늘)
- **🎓 배움 · 소식** — 🎓 천문 학습관(실험실 · 가이드 · 용어 · 원리 · 기록관) · 📰 우주 소식 · 자료(뉴스 · NASA 자료관 · 공지사항)
- **⚙️ 설정 · 실행** — 🌌 딥스카이 확장(ON/OFF) · 🌏 별자리 문화(서양/동양) · 🍪 떠다니는 우주 쿠키 · 🤖 AI 천문 도우미
- **👤 도움 · 내 계정** — 💬 사용자 피드백 · 👤 마이페이지 (+ 관리자에게만 🛡️ 개발자 전용 창)
- 없앤 중복: 하단 탭 바와 겹치던 「오늘 밤/전천 지도/라이브/도감」 4줄, 「오늘의 우주 쿠키」(떠다니는 쿠키·우주 도크와 같은 창), 「패럴랙스 공유하기」(머리말 공유 버튼과 같은 동작).
- **폰에서 한 줄로 접은 것**: 「화면 버전」 3줄 → 칩 3개(📱 모바일 · 🖥️ 데스크톱 · 🔄 자동), 「화면 · 공유」 3줄 → 버튼 4개(🔴 레드 · A− · A+ · 🔗 공유).
- **📲 앱으로 설치**는 **설치할 수 있을 때만** 보입니다 — 앱(홈 화면)으로 실행 중이거나, 이미 설치했거나, file:// 로 연 단일 파일판이면 숨깁니다.

### ③ 호환 — 예전 주소·내부 이동은 그대로
- `#calendar` `#sites` `#mysky` `#guide` `#glossary` `#science` `#records` `#spacearchive` `#notices` `#changelog` `#updates` `#constellations` … 모두 그 허브의 알맞은 서브탭을 엽니다(주소도 그 해시로 남습니다).
- `window.__views.go('mysky')`, 본문·설명서 링크, 🔎 기능 찾기 결과도 같은 길로 갑니다. 기능 찾기 결과 줄에는 이제 **어느 허브 안에 있는지**(예: 「관측 계획 · 관측 명소 34곳」)를 함께 적습니다.
- 데스크톱 왼쪽 레일은 화면 11줄, 하단 탭 바는 그대로 4탭 + 더보기입니다. **허브 화면에 있는 동안은 「더보기」 탭이 켜진 모양**이 됩니다.

### ④ 모션 · 접근성 — 뚝 끊기지 않게
- **서브탭 전환**: `opacity` + `translateY(8px)` 220ms `cubic-bezier(.22, 1, .36, 1)` — 방향은 아래에서 위로 가볍게.
- **화면(뷰) 전환**: 같은 곡선으로 240ms, 10px.
- **더보기 메뉴**: 열 때 200ms(살짝 줄어든 상태에서 제자리로), 닫을 때 130ms 페이드 — `hidden` 은 애니메이션이 끝난 뒤에 답니다(화면 낭독기·검사는 그대로).
- 애니메이션은 **`transform`·`opacity` 만** 씁니다(GPU). 애니메이션이 끝나면 `transform` 을 남기지 않아(fill `backwards`) 붙박이 탭·fixed 자식이 깨지지 않습니다.
- **`prefers-reduced-motion: reduce`** 에서는 위 모션을 모두 끕니다(검사 E7).
- 서브탭은 **44px 이상 터치 영역** · 가로 스크롤에 **스냅** · 넘칠 때만 오른쪽에 흐림 힌트(폰 5탭 허브) · 고른 탭이 화면 밖이면 그 탭만 가로로 밀어 보이게 합니다.

### ⑤ 검증
- 신규 **`tools/test_v3150.py` 107검사** — 판·문서 8 · 허브 구조·옛 해시 34 · 더보기 12 · 서브탭·모션·붙박이 9 · 내부 이동 11 · 기기 5종(360·390·768·1024·1280 × 17화면) 10 · 탭바·레일 5. **로컬 107/107 · 실서버 Vercel 107/107 · GitHub Pages 107/107.**
- 허브로 묶은 뒤에도 **그 화면 고유의 그리기**가 도는지 함께 확인합니다 — 공지사항 카드 122장 · 명소 34곳 카드 · 밤하늘 달력 28칸(검사 F7~F9). `parallax:view` 사건은 **서브탭 이름**(`#sites` → `sites`)으로 쏘아, 예전에 이 사건을 듣던 모듈이 그대로 동작합니다.
- 회귀: `test_v3130`(기능 찾기·더보기) **45/45** — 옛 「화면 19개」 기대값을 11개로 갱신 · `test_v3112`(화면 버전 전환) **42/42**.
- 기기 5종 가로 넘침 **0** · 콘솔 오류 **0** · 화면은 언제나 하나만(`shownCount 1`).
- 스크린샷 `screenshots/v3150/` — `m390_more_menu` · `m390_more_menu_red` · `m360_more_menu` · `d1280_more_menu` · `m390_hub_plan/sites/learn/news/board` · `m390_glossary` · `m390_sticky_tabs` · `m360_hub_learn` · `t768_hub_sites` · `d1280_hub_plan/learn`.
- `sw.js` 캐시 `2026-12-13.2` · 앱 표기 `v3.150` · `data-notices.js` 재생성.

### 남긴 판단 / 참고
- 화면을 옮겨도 **주소는 그대로** 남깁니다(예: 명소 탭 = `#sites`). 그래서 예전에 보낸 링크·즐겨찾기가 그 탭을 정확히 엽니다. 대신 「뒤로」는 탭 단위로 한 번씩 돌아갑니다(검사 E3).
- 폰에서 더보기 목차는 29줄(스크롤 2,188px)에서 13줄(986px)이 됐습니다. 네 묶음은 한 화면에 들어오고, 판 고르기·앱 설치 같은 도구 줄만 아래로 내려갑니다(가장 자주 쓰는 길찾기를 위에 두려고).
- 데스크톱(1000px 이상)은 목차를 720px 두 단으로 펼쳐 스크롤 없이 전체가 보입니다.
- 자료관 사진 1만 장 화면은 지금도 `space-ui.js` 가 만듭니다 — 다만 붙는 자리만 「우주 소식 · 자료」 허브 안으로 바뀌었습니다(허브가 없으면 예전처럼 main 에 섹션으로).
- 공유 게시판 첫 글의 옛 이름 「별너울」, 「내가 찍은 하늘」의 시험 사진 「소세지」는 그대로입니다(관리자 결정 필요).

## 2026-12-13 12시 낮 정기 점검 (44.1) — 🧭 「오늘 밤」 관측지 줄: 안내문이 낱말 중간에서 끊기고 위경도 펼침이 세로로 쌓이던 것 · 「v3.149」

정기 낮 점검입니다. 19개 화면 × 기기 5종(360·390·768·1024·1280) 실브라우저 점검에서 **넘침·깨진 이미지·빈 링크·콘솔 오류 0**, 사람이 누르는 순서로 본 흐름 점검 **30/30**(하단 탭·더보기·지역 선택·위경도·도감 검색과 상세·사진 갤러리·관측 지도·밤하늘 달력·게시판·고도 곡선·뉴스·학습관·라이브 별자리 그림)을 확인했습니다. 이번 판은 점검 중 눈에 걸린 **관측지 줄의 글자 배치**만 손봤습니다(계산·값·동작은 그대로).

### ① 🧭 안내문이 낱말 중간에서 끊기고 좌표 줄과 섞이던 것 (v3.149)
- 원인: v3.143 에 「전국 관측 지수 지도」 버튼이 이 줄에 들어오면서 두 번째 칸이 모바일 **163px**, 태블릿 **65~89px** 로 좁아졌습니다. 그 칸에 「시·도 → 시·군·구 순서로 좁혀집니다 · 2026.7 행정구역 기준」이 들어가 390폭에서 **「좁혀집니 / 다」**처럼 낱말 중간에서 끊기고, 둘째 줄이 좌표(`37.5665°N · 126.9780°E · Bortle 8`)와 **한 줄에 섞여** 읽혔습니다.
- 모바일(360·390): 안내문과 좌표가 각각 **제 줄을 다 씁니다**(`grid-column: 1 / -1`). 낱말 안에서는 끊지 않습니다(`word-break: keep-all`).
- 태블릿·작은 창(768·1024): 네 번째 칸이 65~89px 로 줄어 안내문이 **다섯 줄**로 쪼개지던 것을, 1150px 이하에서 안내문이 제 줄을 다 쓰게 했습니다. **1280 넓은 화면은 그대로**(좌표와 같은 줄·한 줄)입니다.
- 실측(안내문 폭×높이): 390 **336×15** · 360 **306×15** · 768 **690×16** · 1024 **666×16** · 1280 **301×16** — 모두 한 줄, 좌표·버튼과 겹침 0, 가로 넘침 0.

### ② 🧭 위경도 펼침이 세로로 쌓이던 것 (v3.149)
- 「위경도 직접 입력」을 펼치면 163px 한 칸에 갇혀 **위도 · 경도 · 적용**이 각각 한 줄씩 쌓여 패널이 **236px** 로 길어졌습니다. 이제 제 줄(336px)에서 **한 줄(44px)** 에 나란히 놓입니다 — 768에서 44px, 1280에서 40px.
- 값은 그대로입니다: 33.45 / 126.53 을 넣고 「적용」을 누르면 좌표 줄이 **33.4500°N · 126.5300°E · Bortle 5** 로 바뀝니다(검사 F4).

### ③ 검증
- 신규 **`tools/test_v3149.py` 37검사** — 판·문서 6 · 390 8 · 위경도·흐름 5 · 360 4 · 768·1024 10 · 1280 4. (로컬·실서버 모두)
- 회귀: `test_v3148` **92/92** · `test_v3147` **60/60** · `audit_v3145` 19화면 × 5기기 문제 0 (로컬·실서버).
  - 점검 중 `test_v3147` 이 네 검사(B17·B18·C7·C13)에서 실패했습니다 — 원인은 제품이 아니라 **시험의 고정 날짜**였습니다. 그 시험은 2026-12-12 를 박아 두는데, 그날이 지나 예보 범위(오늘부터 16일) 밖이 되면 구름 값이 비어 지수가 평평해집니다. 변동 밤 시험을 **오늘**로 돌리고 예보 캐시(`skywx.*`)를 지운 뒤 가짜 구름을 다시 받게 고쳐 **60/60** 으로 되돌렸습니다. `test_v3148` 도 판 계약을 「v3.148 이상」으로 넓혔습니다(뒤 판이 번호를 올려도 통과).
- 스크린샷 `screenshots/v3149/` — `p390_control_panel.png` · `p390_custom_open.png` · `p360_control_panel.png` · `t768_control_panel.png` · `t1024_control_panel.png` · `d1280_control_panel.png`.
- 관측 명소 34곳 URL(2026-12-13 12시): **정상 29곳**. 방화벽 차단 3곳(영양 반딧불이·영천 보현산은 404로 위장한 차단, 제주별빛누리공원), 이 실행 환경에서 확인 불가 2곳(강화 마니산 `errorDeny` · 김해천문대 연결 끊김). 주소를 바꿀 근거는 없습니다. 게시판·댓글·사진 승인 대기 **0 / 0 / 0**.
- `sw.js` 캐시 `2026-12-13.1` · 앱 표기 `v3.149` · `data-notices.js` 재생성.

### 남긴 판단 / 참고
- 이번 판은 **CSS 만** 바꿨습니다. 지역 선택·좌표 계산·관측 지수 계산은 손대지 않았고, 그래서 값 검사(고도 곡선·달·띠)도 그대로 통과합니다.
- 공유 게시판 첫 글 본문에 옛 이름 「별너울」이 남아 있고, 「내가 찍은 하늘」에 개발자 부계정 시험 사진 「소세지」가 보입니다. 둘 다 관리자 결정이 필요한 데이터라 손대지 않았습니다.

## 2026-12-12 22시 야간 대규모 업데이트 (43.8) — 🌙 천체 상세 창 「오늘 밤 고도 곡선」 · 🌈 컬러 사진을 한 장에서 다섯 장으로 · 망원경자리 「텔레스코피움」 · 「v3.148」

정기 야간 업데이트입니다. 19개 화면 × 기기 5종(360·390·768·1024·1280)을 실브라우저로 전수 점검해 **넘침·깨진 이미지·빈 링크·콘솔 오류 0** 을 확인했습니다. 이번 판은 상세 창 두 곳(전천 지도 인스펙터·라이브 하늘 카드)이 지금까지 답하지 못하던 질문 — **「이 천체는 오늘 밤 언제, 얼마나 높이 뜨나」** — 에 그림으로 답하고, 남현님이 짚어 준 두 가지(별자리 별칭 오타 · 컬러 사진 부족)를 함께 고쳤습니다.

### ① 🌙 「오늘 밤 고도 곡선」 — 천체마다 그 밤의 고도를 한 장으로 (v3.148 · 새 그림)
- 전천 지도 인스펙터와 라이브 하늘 카드(둘 다 천체 상세 창)에 **그 밤(일몰 → 일출) 그 천체의 고도 곡선**이 들어갑니다. 5분 간격 **145표본**입니다.
- 값은 화면과 **같은 출처**입니다 — 일몰·일출은 `astro.scanDay`(「오늘 밤」이 이미 구해 둔 값이 있으면 그대로 씁니다), 고도는 `Astro.equatorialToHorizontal`. **달·행성은 그 시각 실제 위치**(`altitudeOf`)로 셉니다 — 12/12 달 곡선과 고정 좌표 곡선의 차이는 6시간 사이 최대 **7.2°**(검사 B10)라서, 달을 별처럼 고정해 그리면 틀립니다.
- 그림의 다섯 가지: **지평선 0°**(실선) · **고도 20°**(점선 — 도감 상세의 「오늘 밤 보이는 시간」 막대와 같은 기준) · **완전한 어둠 띠**(천문 박명 끝 → 시작) · **가장 높은 때**(금색 점 + 시각·고도) · **지금**(세로 점선 + 곡선 위 점).
- 값 줄은 두 줄입니다 — 오른쪽 「최고 47° (00:44)」, 아래 「고도 20° 이상 20:50–04:38 · 짙은 띠 = 완전한 어둠」(12/12 서울 · M42 실측).
- **짧은 구간은 「잠깐뿐」**으로 적습니다 — 12/12 달은 17:14–17:26 12분뿐이라 「고도 20°를 넘는 때는 17:14–17:26 잠깐뿐」. 그 밤 아예 뜨지 않으면 「이 밤엔 지평선 아래 · 가장 높아도 −4° (07:38)」입니다(12월 전갈자리 실측).
- 그림과 글이 **같은 함수**에서 나옵니다 — 같은 천체를 인스펙터와 카드에서 열어도 최고 고도·20° 구간이 같습니다(검사 E1·E2). 다른 날 밤으로 옮기면 「지금」 표시가 사라집니다(B13).
- 색 실측: 곡선 금색 **(255, 226, 173)** · 지평선 위 넓이 alpha **82~83** · 완전한 어둠 띠 **(64, 91, 168) alpha 56** · 띠 밖은 투명 (0, 0, 0, 0) — 띠가 실제로 어두운 시간에만 칠해집니다(검사 C5·C6).

### ② 🌈 컬러 사진 — 한 장에서 다섯 장으로 (v3.148 · 「아직 컬러사진이 너무 부족해 · 모든 천체가」)
- 원인은 두 곳이었습니다 — `gallery.js` 의 `colorCandidates()` 가 **DSS2/color 1장**만 넣고 나머지 6장을 단색 SkyView(DSS2 Red·Blue·IR, 2MASS-K, WISE 3.4, RASS)로 채웠고, 라이브 하늘 카드(`openSkyCard`)는 아예 **DSS2 Red 단색 1장**만 띄웠습니다.
- **실제로 받아 본 컬러 소스만** 넣었습니다(2026-12-12 alasky hips2fits, M42 기준 표준편차/밝은 화소 비율): **DSS2/color 80.5 · 0.985** · **Pan-STARRS1 73.4 · 0.772** · **2MASS/color 57.1 · 0.767** · **unWISE/color 54.1 · 0.994** · **Mellinger 88.1 · 0.997**. SDSS9(리겔 sd 0)·DECaLS·allWISE(리겔 0.032)·GALEX 는 하늘 구역이 좁거나 거의 비어(별이 안 보여) 뺐습니다.
- **rank 150~154** — 단색 SkyView(200+)보다 앞입니다. 별·은하·성운·성단·메시에·전체 도감(135,772종)까지 **좌표만 있으면 모두** 대상입니다. Pan-STARRS1 은 적위 **−30° 이상**만 찍으므로 남쪽 하늘은 4장(아케르나르 실측), Mellinger 는 해상도가 거칠어 **시야 1.5° 이상**에서만 넣습니다.
- 2MASS·unWISE 는 기본 스케일에서 거의 까맣게 나와(리겔 밝은 화소 **34%**) `stretch=asinh` 로 살립니다(**91%**). `photo-ui.js` 도 같은 4종을 순서대로 시도합니다.
- **라이브 하늘 카드**: DSS2 Red 한 장 → `SkyGallery`(5~8장). 리겔 카드 실측 **6장 중 컬러 4장이 앞**(첫 사진이 DSS2 컬러), DSS2 Red 한 장짜리 `<img>` 는 사라졌습니다(검사 G16~G19).
- 도감 M42 실측: **8장 = 로컬(허블) 1 + NASA 3 + 컬러 4** — DSS2 · Pan-STARRS1 · 2MASS · unWISE 순서로 단색(0장)보다 앞에 옵니다(검사 G10~G14).

### ③ ✍️ 망원경자리 「텔레스코픔」 → 「텔레스코피움」 (v3.148 · 남현님 제보)
- 남현님 제보 「망원경자리에서 텔레스코픔의 ㅁ은 뭐야?」 — `data-conalias.js` 의 `Tel` 별칭 오타였습니다(`Telescopium` → 텔레스코피움). 88별자리 별칭을 전수로 훑어, 뜻이 통하지 않던 Fornax 별칭 「화학로」도 **「화덕」**으로 고쳤습니다.
- 전수 확인: 별칭 **88개**, 한글 이름이 `data.js` 의 별자리 이름과 **모두 일치**, 별자리 사이 중복 별칭 **0**, 한글 아닌 별칭 **0**.
- 화면 검색 확인: 「텔레스코피움」 → **망원경자리**, 오타 「텔레스코픔」 → 결과 없음, 「화덕」 → **화로자리**(검사 F7~F10).

### ④ ✍️ 값 칸·문구 다듬기 (v3.148 · 디자인)
- 인스펙터의 「출 / 남중 / 몰」 한 칸을 **「떠오름 · 남중 · 지는 때」 세 칸**으로 나눴습니다 — 360폭에서 `19:00 / 00:40 / 06:28` 이 잘리던 것을 없앴습니다.
- 값 칸은 **한 줄**(넘침·잘림 0, 길면 `title` 에 전체 값), 그리드 최소 폭 108px.
- 별자리 부제에서 「IAU 88별자리」 중복을 덜고, 「리겔 (+0.18 등)」 → **「리겔 +0.18등」**, 「지금 하늘」 셀은 **「지금 고도·방위」 두 칸**으로 정리했습니다.
- 곡선은 360에서 96px · 390에서 104px · 데스크톱에서 124px — 넓은 화면에서 납작하게 늘어나지 않게 했습니다.

### ⑤ 검증 — 93검사 + 회귀
- 신규 **`tools/test_v3148.py` 93검사** — 판·문서 8 · 고도 곡선 값 15 · 그림 픽셀 12 · 두 창 21 · 한 곳 출처 4 · 별자리 별칭 11 · 컬러 사진 22 (모두 로컬 93/93).
- **실서버(Vercel)에서도 같은 93검사 93/93** — 컬러 탐사 사진을 실제로 받아 오는 검사까지 그대로 통과합니다.
- 회귀(로컬): `test_v3147` 60/60(판 계약을 「v3.147 이상」으로 갱신) · `test_v3146` 50/50 · `test_v3145` 74/74 · `test_v3144` 60/60 · `test_v3143` 68/68 · `audit_v3145` 19화면 × 5기기 문제 0. 실서버: `test_v3147` 60/60 · `audit_v3145` 문제 0.
- 스크린샷 `screenshots/v3148/` — `p390_curve_inspector.png`(인스펙터 곡선) · `p390_curve_card.png`(라이브 카드 곡선) · `p360_curve.png` · `d1280_curve.png` · `p390_curve_red.png`(레드라이트) · `p390_gallery_m42.png`(도감 컬러 갤러리) · `p390_gallery_card.png` · `p390_gallery_card_rigel.png` · `p390_gallery_2mass.png`(2MASS 근적외선 컬러) · `p390_con_search_tel.png`(「텔레스코피움」 검색).
- 관측 명소 34곳 URL(2026-12-12 22시): **정상 26곳 + 브라우저로 직접 확인 1곳(부산시민천문대) = 27곳**. 방화벽 차단 3곳(영양 반딧불이·영천 보현산은 **404로 위장한 차단**, 제주별빛누리공원은 오류 페이지로 넘김), 이 실행 환경에서 확인 불가 4곳(강화 마니산은 `errorDeny` 로 넘김 · 서산 2곳 응답 없음 · 김해천문대 연결 끊김)입니다. 주소를 바꿀 근거는 없습니다. 게시판·사진첩 승인 대기 **0 / 0 / 0**.
- `sw.js` 캐시 `2026-12-12.10` · 앱 표기 `v3.148` · `data-notices.js` 재생성.

### 남긴 판단 / 참고
- 고도 곡선의 창은 **일몰 → 일출**입니다. 「오늘 밤 보이는 시간」 막대(도감 상세)와 같은 창·같은 20° 기준이라, 두 화면의 숫자가 서로 어긋나지 않습니다.
- 곡선은 **달·행성을 움직이는 천체로** 셉니다. 별·성운은 하룻밤 사이 적경/적위가 거의 그대로라 고정 좌표로 충분합니다.
- 컬러 후보가 5장으로 늘어 갤러리 첫 로딩이 조금 길어질 수 있습니다(동시 3장). 그래도 단색 SkyView 보다 빠르고(0.3~0.7초), 갤러리 상한 8장 안에서 컬러가 먼저 채워집니다.
- Pan-STARRS1 남쪽(−30° 이하) 공백은 DSS2·2MASS·unWISE 세 장으로 메웁니다. 앞으로 남반구 컬러 HiPS(DES 등)가 hips2fits 에서 제대로 나오면 그때 더합니다 — DES-DR2·DECaLS 는 지금 별이 거의 비어 있습니다(실측 sd 0).
- 별자리 별칭은 손으로 관리하는 표입니다(`data-conalias.js`). 생성 스크립트는 없어, 이번 전수 점검도 사람이 읽는 방식으로 했습니다.

## 2026-12-12 21시 야간 대규모 업데이트 (43.7) — 🖼 오늘 밤 카드에 **밤의 띠**·달 위상 그림 · 관측지 성격을 카드에 · 「v3.147」

정기 야간 업데이트입니다. 19개 화면 × 기기 5종(360·390·768·1024·1280)을 실브라우저로 전수 점검해 **넘침·깨진 이미지·빈 링크·콘솔 오류 0** 을 확인했고, 18시에 만든 「오늘 밤 카드」를 한 단계 끌어올렸습니다.

### ① 🌙 밤의 띠 — 17시 → 다음 날 07시를 한 줄로 (v3.147 · 새 그림)
- 카드 가운데에 **밤의 띠**가 들어갑니다. 14시간을 10분 간격 **85표본**으로 나눠 ① 그 순간의 밝기 단계(낮·시민박명·항해박명·천문박명·완전한 어둠 다섯 단계) ② 달이 지평선 위에 있던 시간(윗변 금색) ③ 한 시간 칸마다의 관측 지수(막대 높이·네 단계 색)를 한 줄에 그립니다.
- 값은 화면과 **같은 출처**입니다 — 밝기 단계는 `astro.scanDay` 의 일몰·박명 경계로, 시간별 지수는 「시간별 구름양」차트가 쓰는 `nightHourCore` 그대로입니다(검사 B10: 14칸 값이 화면 차트와 완전히 일치). 그래서 카드의 **완전한 어둠 18:46 → 06:02** 과 띠의 어둠 시작·끝이 같습니다(검사 B6·B7).
- 어둠 비율도 그 밤의 천문 어둠과 같습니다 — 12/12 서울은 11시간 16분이라 띠의 80.0%(=0.80)가 완전한 어둠(검사 B4).
- **「가장 좋은 때」는 금색 가로 줄**로 띠 위에 긋고, 지수가 밤새 비슷한 밤에는 긋지 않습니다(검사 C12·C13). 고른 시각(지금·타임랩스)은 세로 점선과 ▼ 표시로(검사 C11).

### ② 🌗 달 위상 그림 — 그 밤 달의 실제 모양 (v3.147)
- 카드 오른쪽 위에 **달 원반**을 그립니다. 밝은 반쪽을 칠한 뒤 경계(터미네이터)를 타원으로 깎거나 덧칠하는 방식이라, 11% 초승달부터 반달·보름달·삭까지 한 식으로 그려집니다.
- 픽셀로 잰 밝은 비율 — **11% → 9.9% · 50% → 51.3% · 100% → 100% · 0% → 0%**(검사 D1~D4). 글자로만 적던 「초승달 · 11%」가 그림으로도 맞습니다.

### ③ ✍️ 카드 다듬기 (v3.147 · 디자인·문구)
- 오른쪽 값 줄을 **네 줄 → 세 줄**로 줄이고(달은 원반 그림이 대신), 점수 고리·부제·띠·추천 3의 **세로 리듬**을 다시 잡았습니다(고리 y 560, 띠 788~848, 추천 1000~1210).
- 부제에 **고른 관측지의 성격**을 적습니다 — 「관측 명소 · Bortle 5 · 22:00」처럼요. 34곳 명소를 고르면 「관측 명소」, 도시 프리셋은 「도시 기준」, 직접 넣은 좌표는 「내 관측지」(검사 B13). 저장 파일 이름도 그 관측지 이름을 씁니다(`parallax-2026-12-12-양평중미산천문대.png`).
- 띠 아래 **범례 한 줄**(완전한 어둠 · 박명 · 달 떠 있음 · 시간별 지수 · 고른 시각)과 **두 시간마다 눈금**(18·20·22·00·02·04·06시)을 넣어, 그림만 받아도 읽히게 했습니다.
- 모달 부제는 화면의 값을 그대로 한 줄로 — 「서울 · 12월 12일 (토) · 관측 지수 65점 · 밤의 띠」. 「🔎 기능 찾기」와 조작 사전에도 「밤의 띠」로 찾히게 적었습니다.
- 카드 밖으로 나간 글자 **0**(검사 C2) — 이름이 긴 명소·지역도 `fit`/`clip` 으로 폭 안에 들어옵니다.

### ④ 검증 — 그림이 값을 실제로 칠했는지 픽셀로
- **`tools/test_v3147.py` 60검사 60/60**(로컬·실서버) — 판 10 · 밤의 띠 재료 18 · 그림 픽셀 13 · 달 위상 4 · 모달·기기 14 · 콘솔 오류 0.
- 색으로 확인한 것: 어둠 구간 **RGB(34, 49, 98)** 은 박명 구간 (89, 103, 138)보다 **2.1배 어둡고**, 카드 배경(밝기 12.4)과도 뚜렷이 갈립니다(검사 C4·C5). 달 떠 있는 구간은 금색 (205, 178, 124), 달이 진 뒤는 (33, 49, 98) — 금색 띠가 **달이 있을 때만**(검사 C6). 지수 막대는 57점 칸 (236, 196, 115)·12점 칸은 빈 자리(25, 29, 58)로 높이가 지수를 따르고 색은 네 단계 색과 26 이내(검사 C7·C8).
- 회귀(로컬): `test_v3146` 50/50(판 고정 → v3.146 이상) · `test_v3145` 74/74 · `test_v3144` 60/60 · `test_v3143` 68/68 · `audit_v3145` 19화면 × 5기기 문제 0.
- 스크린샷 `screenshots/v3147/` — `card_flat.png`(맑은 밤) · `card_variable.png`(시간마다 다른 밤, 00시 무렵 가장 좋음) · `card_summer.png`(6/21 — 어둠 5시간 26분) · `card_full.png`(12/23 보름달 — 밤새 달) · `card_red.png`(레드라이트) · `p390_card_modal.png` · `p390_card_variable.png` · `p390_card_red.png`.
- 관측 명소 34곳 URL(2026-12-12 21시): **HTTP 200 확인 30곳**. 나머지 4곳은 이 실행 환경에서만 막힙니다 — 영양 반딧불이·영천 보현산은 방화벽이 **404로 위장한 차단**(본문에 `Detect client IP 35.92.119.99`), 김해천문대는 응답 없음, 부산시민천문대는 연결 끊김. 주소를 바꿀 근거는 없습니다. 게시판·사진첩 승인 대기 **0 / 0 / 0**.
- `sw.js` 캐시 `2026-12-12.9` · 앱 표기 `v3.147` · `data-notices.js` 재생성.

### 남긴 판단 / 참고
- 띠의 시간별 막대는 「시간별 구름양」차트의 18~30시와 같은 값이지만, 띠는 **17시 → 07시**로 앞뒤 한 시간씩 넓게 그립니다. 어두워지기 전(17시)·밝아진 뒤(07시)는 지수가 없어 옅은 회색 자리로 남깁니다.
- 밤의 띠는 **화면에도 같은 값**이 있지만(「오늘 밤 어두운 시간」 타임라인·시간별 차트), 카드는 공유용 한 장이라 두 요소를 **한 줄로 합쳐** 담았습니다. 화면은 그대로입니다.
- 달 원반은 캔버스 2D 로만 그립니다 — 외부 이미지·폰트를 받지 않아 인터넷 없이도 저장됩니다(검사 A7).
- 명소 URL 4곳의 차단은 이 실행 환경(클라우드 IP) 때문이고, 남현님 폰·PC 에서는 12-12 18시 회차처럼 열립니다. 실제로 죽은 링크가 확인되면 주소를 바꿉니다.

## 2026-12-12 19시 긴급 수정 (43.6) — ✨ 별자리 그림을 **한 장 통째로** (조각남·이음매·미끄러짐) · 「v3.146」

남현님 실기기 제보(`IMG_2929`·`IMG_2930`) 직후의 긴급 수정판입니다. 「그리고 너는 별자리를 조각내고 있어 · 그러지 마」·「폰 화면을 움직일 때 별자리도 같이 회전해(손 드래그 시 그림만)」 두 마디가 이번 판의 전부입니다. 19시 정기 점검 항목(판 표기·캐시·문서·배포)도 함께 처리했습니다.

### ① ✨ 별자리 그림이 조각나던 원인 (실측)
- v3.145 는 그림 한 장을 **4×4 격자(16칸 = 32개 삼각형)** 로 쪼개 칸마다 따로 그렸습니다. 카메라 뒤로 넘어가거나 화면 밖으로 나간 칸은 `projectVec` 이 `null` 을 돌려 **그 칸이 통째로 빠졌습니다** → `screenshots/v3145/p390_conart_e53.png` 의 페르세우스자리 산개성단 옆, 실기기 사진의 양자리·페르세우스자리처럼 **그림이 사각형·삼각형 조각으로 잘려 떠다녔습니다**.
- 격자 자체도 문제였습니다. 칸 경계가 곧 그림의 이음매이고, 시선을 돌릴 때 칸마다 조금씩 다르게 변형돼 **그림만 따로 회전하는 것처럼** 보였습니다.
- **더 깊은 원인 — 캔버스 행렬 인자 순서(실측).** `setTransform(a, b, c, d, e, f)` 는 `x' = a·x + c·y + e` 인데, 코드는 `(b, c, e, f, …)` 순서로 넣고 있었습니다. 그래서 그림이 **하늘 좌표와 다른 각도·자리**로 그려졌습니다 — 같은 아핀을 옛 순서로 되돌려 비교하니 실제로 칠해진 픽셀과의 일치도(IoU)가 **양자리 0.444 · 삼각형자리 0 · 안드로메다 0.007** 이었습니다. 90° 가까이 돌아간 **페르세우스자리는 통째로 화면 밖으로 나가 아예 안 보였습니다**(`diffPixels 0` 실측). 이 순서는 그림을 처음 넣은 **v3.121 부터** 그대로였습니다.

### ② 고침 — 격자·삼각형 클립·임시 캔버스를 모두 걷어 냄 (v3.146)
- `drawConArt()` 에서 `GRID`·`tri()`·`artCanvas()`·`ctx.clip()` 을 **전부 삭제**했습니다. 남은 것은 `ctx.setTransform(...) → ctx.drawImage(img, 0, 0, w, h)` **한 번**입니다. 그림 한 장이 단일 변환으로 통째로 그려지므로 **조각남 0% · 대각선 이음매 0% · 클립 버그 0%** 입니다(검사 A4·A5·A6).
- 행렬 인자 순서를 바로잡았습니다 — `ctx.setTransform(dpr·b, dpr·e, dpr·c, dpr·f, dpr·tx, dpr·ty)`. 이제 그림이 하늘 좌표에 정확히 붙습니다(검사 B10: 그림의 진한 픽셀 표본 83개가 **정확 투영 자리에 83/83** 으로 칠해짐).
- 변환은 그림 위 **3×3 격자점 9개의 최소제곱 아핀**입니다(검사 A8). 3점 보간은 그 3점만 정확하고 먼 모서리에서 20~50px 어긋났습니다(실측). 9점 최소제곱은 오차를 그림 전체에 고르게 나눠 **시선 가까운 그림 중심 0.1~2.7px, 네 모서리 8.9px 이내**로 들어옵니다(검사 C1·C1b·C2·C3).
- 화면 밖·뒤로 넘어간 그림은 그리지 않습니다 — 아홉 점 중 하나라도 `den < 0.12`(카메라 뒤)면 건너뛰고, 투영이 폭발해 상자가 화면의 60배를 넘으면 건너뜁니다(검사 A9·B4·E2). 확대해서 그림 한 장이 화면보다 커지는 것은 정상이고(창문으로 큰 그림을 보는 것), 화면에 걸친 부분만 그립니다 — FOV 26° 에서 세페우스자리 그림은 화면의 4.5배라 예전 3배 제한에 걸려 **아예 사라졌는데**, 이제 제대로 보입니다(`test_v3143` E8).

### ③ 검증 — 「칠해진 픽셀」이 기대 그림과 같은지 직접 셈
- 한 별자리만 켠 채(다른 그림은 `ConArt.item` 가로채기로 끔) **그림 ON/OFF 두 프레임의 차이**를 찍고, 같은 아핀으로 기대 그림을 따로 렌더해 **두 마스크의 IoU** 를 쟀습니다 — 삼각형자리 0.9925 · 안드로메다 0.9779 · 양자리 0.9859(검사 B6), 기대 영역의 97.8~99.8%가 실제로 칠해졌습니다(검사 B7).
- 이중 알파 이음매도 사라졌습니다. 실제/기대 밝기 비의 99.9%가 중앙값의 **1.06~1.14배**입니다 — v3.145 의 대각선 이음매는 1.73배였습니다(검사 B8).
- 시선을 0° → 30° → 60° 로 돌려도 그림 중심이 별 좌표에서 **4.1px(시선 14° 안)·6.6px(전체)** 넘게 벗어나지 않습니다(검사 C4).
- **실제 손 드래그**(PointerEvent 12단계, 시선 11° 이동) 도중에도 그림 중심이 별 좌표에서 **0.0~0.4px(시선 가까운 그림)·7.1px(전체)** 입니다 — 제보하신 「손 드래그 때 그림만 따로 회전」이 사라졌습니다(검사 C6·C6b).

### ④ 판·검증·배포
- 신규 **`tools/test_v3146.py` 50검사** — 판 12 · 조각남 10(정확 투영 대조 포함) · 별 위 고정 8(손 드래그 포함) · 페이드 4 · 조건 12 · 판 성격 4.
- 회귀: `test_v3145` 74/74(별자리 그림 F2·F9 는 v3.146 계약 「격자 없음·한 장」으로 갱신) · `test_v3144` 60/60 · `test_v3143` 68/68 · `audit_v3145` 19화면 × 5기기 문제 0.
- `sw.js` 캐시 `2026-12-12.8` · 앱 표기 `v3.146` · `data-notices.js` 재생성.
- 스크린샷 `screenshots/v3146/` — `p390_conart_e53.png`(양자리·삼각형자리·안드로메다가 한 장으로) · `p390_conart_nw75.png`(세페우스·도마뱀).
- Vercel `https://parallax-kr.vercel.app` · GitHub Pages `https://lucasorange0302.github.io/parallax/` 에 반영.

### 남긴 판단 / 참고
- 행렬 순서 사고는 그림을 처음 넣은 v3.121 부터 있었습니다. 그동안 "그림이 별을 벗어난다"고 느끼신 이유의 상당 부분이 이 각도 오차입니다. 그림 자체(Stellarium 실루엣)는 손대지 않았습니다.
- 캔버스 2D 는 아핀만 지원합니다. 그림이 아주 큰 별자리(고래·물고기자리 등, 30° 이상)에서는 정확한 원근 투영과 최대 10px 안쪽 차이가 남습니다. 조각·이음매를 없애려면 그림이 꼭 한 장이어야 해서, **조각 대신 작은 오차를 택했습니다**.
- 아주 옅은 그림(alpha 0.03 미만, 시선 24° 밖)은 캔버스 차이가 1~2단계뿐이라 픽셀 검사에서 뺐습니다.
- 그림 수·내역(`live.artInfo`)은 이제 프레임마다 **먼저 비웁니다** — 동양 모드·좁은 시야로 건너뛴 프레임에 지난 내역이 남아 검증이 속던 것을 막았습니다.

## 2026-12-12 18시 야간 대규모 업데이트 (43.5) — 🖼 오늘 밤 카드(그림 저장·공유) · ✨ 별자리 그림 대각선 이음매 제거·고정 격자·부드러운 페이드 · 「v3.145」

정기 야간 업데이트입니다. 19개 화면 × 기기 5종(360·390·768·1024·1280)을 실브라우저로 전수 점검해 **넘침·깨진 이미지·빈 링크·콘솔 오류 0** 을 확인했고, 같은 시각 남현님이 보내 주신 실기기 제보 두 건(`IMG_2929`·`IMG_2930`)을 이번 판에서 함께 처리했습니다.

### ① 🖼 오늘 밤 카드 — 10초 요약을 그림 한 장으로 (v3.145 · 새 기능)
- 「오늘 밤」 요약 카드 발치의 **`🖼 카드 저장`** 을 누르면 **1080×1350(4:5) PNG 카드**가 열립니다. 담기는 것은 화면의 10초 요약 그대로 — **지역·날짜·기준 시각, 관측 지수(0~100)와 네 단계 등급, 달 위상·밝기 %, 완전한 어둠 구간(시작→끝·길이), 달 없는 시간, 「가장 좋은 때」, 구름 %, 맨눈 추천 3(이름·이유)** 입니다.
- 숫자는 `OneulBam.nightCardData()` **한 곳**에서 뽑아 화면과 그림이 같은 값을 씁니다(검사 B2~B7: 점수·어둠·달·구름·추천 3이 화면과 일치).
- 그림은 **이 기기에서 캔버스로만** 그립니다 — 외부 API·CDN·폰트 내려받기가 없어 **인터넷 없이도** 저장됩니다(검사 D4). 별 배경은 날짜·지역·점수로 고정한 씨앗이라 같은 밤에는 같은 그림이 나옵니다(검사 C6).
- **레드라이트 모드**에서는 붉은 팔레트로 그립니다(검사 C5·D12). 「이미지로 저장」은 `canvas.toBlob → <a download>`(파일 이름 `parallax-YYYY-MM-DD-지역.png`), 공유가 되는 기기에서는 **「공유」** 버튼도 보입니다(`navigator.share(files)`).
- `☰ 더보기 → 🔎 기능 찾기` 에 **「오늘 밤 카드」**(카드·그림·저장·공유로 찾힘)를 넣었고, 누르면 바로 카드가 열립니다(검사 D9·D10). 사용 설명서 조작 사전에도 한 줄 적었습니다.

### ② ✨ 별자리 그림 — 대각선 이음매·접힘 제거 · 고정 격자 · 눈에 보이는 페이드 (v3.145)
- **제보** — `IMG_2929`(방위 94°·고도 53°·FOV 70°, 알마크·페르세우스)와 `IMG_2930`(북서 75°·FOV 70°, 도마뱀·고니·안드로메다): ① 그림 안에 **밝은 대각선 삼각형 이음매** ② 시선을 돌려도 **페이드 인·아웃이 보이지 않음** ③ **그림이 별 위에서 미끄러짐**.
- **이음매의 원인(실측)** — 격자 칸마다 삼각형 두 개를 **화면에 직접 `globalAlpha`(0.26)로** 그려서, 두 삼각형이 맞닿은 대각선에서 알파가 두 번 곱해졌습니다(0.26 → 0.45). 밝은 대각선이 그대로 보였습니다.
- **고침** — 칸을 그릴 때 **화면 크기 임시 캔버스에 알파 1로 한 번** 그린 뒤, 화면에는 **한 번만**(0.26×페이드) 얹습니다. 임시 캔버스는 한 장을 다시 씁니다(화면당 그림 3~5장). 삼각형마다 `save/restore` 로 클립을 따로 잡아 겹쳐 교집합되지 않게 했습니다. `setTransform → clip → drawImage` 순서는 그대로 지켰습니다.
- **별에서 미끄러지던 것** — 화면 곡률(sag)에 따라 격자를 `1 ↔ 2 ↔ 3` 으로 바꾸던 것을 **고정 `N = 4`** 로 바꿨습니다. 그림 네 모서리·격자점은 매 프레임 `pixelSky → 화면 투영`으로 계산하므로, 시선을 0° → 30° → 60° 로 돌려도 그림 중심이 별 좌표에서 **0.0px** 벗어납니다(검사 F5·F6, 열두 번 모두 0.0px).
- **페이드** — 기준을 별자리 표 중심(`con.raH/decD`)이 아니라 **그림의 실제 중심**(`ConArt.pixelSky(it, aff, w/2, h/2)`)과 시선의 각거리로 바꿨습니다. 범위는 **fov×0.14 까지 또렷 → fov×0.44 에서 완전히 사라짐**, 곡선은 `(1 − smoothstep)^1.8`, 그리고 **프레임 간 지수 평활(약 0.19초)** 을 더해 시선을 돌리면 그림이 서서히 피어올랐다가 은은하게 사라집니다(검사 F7·F8: 60ms 뒤 중간값 → 1초 뒤 목표값).
- 결과 — `IMG_2929` 시점에서 중앙의 삼각형자리·양자리가 alpha 0.26(또렷), 안드로메다는 0.11, 페르세우스는 0.02(거의 사라짐)로 **가운데만 또렷하고 가장자리는 자연스럽게 사라집니다**(검사 F4).

### ③ ✍️ 요약 카드 발치 정돈 (v3.145 · 디자인)
- 「오늘 밤 플랜 복사」·「플랜 인쇄 · PDF」·안내문이 세 줄로 쌓여 있던 자리를 **한 줄 두 칸**(플랜 복사 · 🖼 카드 저장)으로 정돈하고, 인쇄 링크는 그 아래 작은 버튼으로 두었습니다. 두 버튼 모두 높이 44px(손끝).
- 안내문은 「카카오톡·문자에 그대로 붙여넣으세요.」 한 문장으로 줄였습니다(위치 안내는 관측지 칸의 「위경도 직접 입력」 옆에 그대로).

### ④ 검증
- 신규 **`tools/test_v3145.py` 74검사**(로컬·Vercel·GitHub Pages 모두 74/74) — 판 12 · 카드 재료 11 · 그림 14 · 화면 15(360·390·1280 카드 창이 화면 밖으로 넘치지 않고 저장 버튼이 보임) · 여러 조건 4 · **별자리 그림 12**(IMG_2929·IMG_2930 시점, 고정 격자, 앵커 0.2px, 페이드 보간, 픽셀 8만 8천여 px).
- 전 화면 점검 **`tools/audit_v3145.py`** — 19개 화면 × 5기기에서 넘침 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0.
- 회귀(로컬): `test_v3144` 60/60 · `test_v3143` 68/68(페이드 계약 0.14/0.44·그림 중심 각거리로 정비) · `test_v3142` 56/56 · `test_v3141` 31/31 · `test_v3140` 83/83.
- 스크린샷 `screenshots/v3145/` — `p390_card_modal.png`·`p390_card_red.png`·`d1280_card_modal.png`·`p360_card_modal.png`·`p390_today_buttons.png`·`p390_find_card.png`·`p390_conart_e53.png`·`p390_conart_nw75.png`.

### 남긴 판단 / 참고
- 카드의 「가장 좋은 때」는 「시간별 구름양」 차트가 쓰는 **같은 시간별 지수**에서 고릅니다(연속 1~3시간 평균 최고). 한 시간만 좋으면 「00시 (평균 56점)」처럼 한 번만 적고, 밤새 비슷하면 「밤새 비슷」으로 적습니다.
- 카드 그림은 **화면의 값을 그대로** 옮깁니다. 시각을 골라 두었다면 그 한 시간 기준 값이, 아니면 그 밤 평균이 담깁니다.
- 카드 창은 **그림 높이에 맞춰** 줄어듭니다(넓은 화면에서도 560px·화면 높이 안). 저장 버튼이 늘 스크롤 없이 보입니다.
- 별자리 그림 페이드를 좁힌 만큼 **넓은 시야에서 여러 그림이 겹쳐 보이던 것**도 함께 줄었습니다. 대신 화면 가장자리(시선에서 fov×0.44 밖)의 그림은 그리지 않습니다.
- 관측 명소 34곳 URL 재점검(2026-12-12 18시): 정상 28 · 브라우저 확인 정상 1(부산시민천문대) · 이 실행 환경 IP 차단 3(영양·영천·제주별빛누리) · 확인 불가 2(강화 마니산 — 200이지만 차단 안내 페이지, 김해천문대 — 응답 없음). 지난 회차와 같은 양상이며 주소를 바꿀 근거는 없습니다. 게시판·사진첩 승인 대기 0건.

## 2026-12-12 17시 야간 대규모 업데이트 (43.4) — 🍪 떠다니는 쿠키 겹침 해소 · 🗺️ 「오늘 밤/내일 밤」·가장 맑은 곳 · 문구·디자인 다듬기 · 「v3.144」

정기 야간 업데이트입니다. 19개 화면 × 기기 5종(360·390·768·1024·1280)을 실브라우저로 전수 점검해 **넘침·깨진 이미지·빈 링크·콘솔 오류 0** 을 확인했고, 점검 중 드러난 두 가지를 이번 판에서 고쳤습니다.

### ① 🍪 떠다니는 우주 쿠키가 지도 제목·지도를 가리던 것 (v3.144 · 버그)
- v3.127 은 쿠키가 **화면 제목(`h1`·`.section-head h2`)** 위를 지날 때만 흐려지게 했습니다. 그래서 v3.143 에서 새로 생긴 **패널 제목**(`.panel-head h2`, 「🗺️ 전국 지역별 관측 지수 지도」)·**지도 SVG**·**지도 카드** 위에서는 불투명도 1로 그대로 덮었습니다(실측).
- 회피 대상을 **화면 제목 + 패널 머리 + `data-cf-avoid` 상자**(지도 그림·지도 카드)로 넓혔습니다. 그 위를 지나면 0.06 으로 흐려져 글자·점수·지도를 가리지 않고, 그동안 쿠키는 아래 요소로 눌림을 넘기지 않습니다(예전 규칙 그대로).
- **라이브 하늘(#live)에서는 떠다니는 쿠키를 숨깁니다.** 별자리·별 이름이 캔버스 위 어디에나 그려져 DOM 상자로는 피할 수 없기 때문입니다(실측: 캔버스 위 불투명도 1). 쿠키 자체는 `☰ 더보기 → 빠른 실행 → 오늘의 우주 쿠키` 로 그대로 열리고, 다른 화면으로 나오면 다시 떠다닙니다. `☰` 의 「떠다니는 우주 쿠키」 설명과 사용 설명서 조작 사전에도 「하늘 화면에서는 숨김」을 적었습니다.
- 카드 안의 작은 제목(h3)까지 회피 대상에 넣지는 않았습니다 — 카드가 화면을 채우는 화면(#sites·#catalog)에서 쿠키가 거의 늘 투명해집니다(v3.127 실측).

### ② 🗺️ 지역 지도 — 「오늘 밤 / 내일 밤」 전환과 「가장 맑은 곳」 세 곳 (v3.144 · 새 기능)
- 지도 머리에 **「오늘 밤 | 내일 밤」** 두 칸짜리 전환을 넣었습니다. 누르면 **지도만** 그 다음 밤으로 바뀌고(점·면 색·점수·카드·목록·요약), 앱의 「오늘 밤」 날짜는 건드리지 않습니다 — 「내일 밤은 어디가 맑은지」를 미리 보는 창입니다.
- 밤(날짜)마다 예보·점수를 **따로 담아** 두어(날짜별 보관) 오갈 때 다시 받지 않고, 「내일 밤」을 처음 누를 때만 그 날짜 예보를 한 번 더 받습니다(17곳 1회 + 34곳 1회). 돌아와서 잰 예보 요청은 **0건**입니다.
- 지도 위에 **「가장 맑은 곳」 세 칩**(이름 + 점수)을 두었습니다. 지도를 읽지 않아도 그 밤 맑은 곳이 먼저 보이고, 칩을 누르면 그 지역이 골라져 카드가 열립니다(고른 칩은 테두리로 표시).
- 머리 요약은 「오늘 밤 · **0/17**곳 관측 좋음 · 최고 **전남 무안 49점**」처럼 짧게, 목록 머리말도 「시·도 17 — 내일 밤 높은 순」처럼 그 밤 이름을 답니다.
- 예보를 못 받는 상태(오프라인)에서는 예전처럼 카드에 「☁️ 이 지역 구름 예보를 받지 못해 **맑은 하늘로 셈한 값**입니다」라고 적습니다 — 「내일 밤」에서도 같습니다.

### ③ ✍️ 지도 카드·머리말 다듬기 — 숫자 정렬·문구 줄이기 (v3.144)
- 지도 아래 설명을 3문장 → 짧은 3문장(146자)으로 줄였습니다. **숫자(0~100 점)·조건(「예보를 못 받으면 맑은 하늘로 셈」)은 그대로** 두고 군더더기만 덜었습니다.
- 지도 카드의 값 칸: 줄 높이를 조금 키우고 **숫자를 고정폭(tabular-nums)** 으로 맞춰 점수·%·시간이 세로로 정렬됩니다. 마지막 줄의 점선을 없애 카드 끝을 정리했습니다.
- 「오늘 밤/내일 밤」 전환은 작은 세그먼트(칩 2개)로, 「가장 맑은 곳」 칩은 높이 32px 이상(손끝)으로 두었습니다. 레드라이트에서는 둘 다 붉은 계열로 바뀝니다.
- **넓은 화면(900px 이상)에서는 지도와 값 카드를 나란히** 두었습니다 — 1280 에서 지도 오른쪽이 비어 있던 자리에 그 지역의 관측 지수·구름·달·Bortle 이 바로 보이고, 「이 지역으로 관측지 변경」도 손 닿는 곳에 있습니다(390 에서는 예전처럼 지도 아래).
- 지도 이름표 하나를 옮겼습니다 — **세종**은 충남·충북·대전 점에 둘러싸여 이름표가 충남 점을 2px 덮었습니다(390 실측). 점은 그대로 두고 이름표만 점 아래로 내려 겹침을 없앴습니다.

### ④ 검증
- 신규 **`tools/test_v3144.py` 60검사**(로컬) — 판 12 · 쿠키 10(지도 제목·지도·카드 위 0.06 · 빈 자리 그대로 · 하늘 화면 숨김 · 더보기로 열림 · 다른 화면 복귀) · 밤 전환 12(날짜 +1 · 점수 변화 · 앱 날짜 고정 · 재요청 0 · 카드 따라감) · 가장 맑은 곳 7 · 겹침·지도 10(이름표↔점 겹침 0 · 점 17/명소 34 · 지도 타일 요청 0) · 마감 9(예보 없음 정직 표시 · 레드라이트 · 390/360 넘침 0 · 머리 높이).
- 전 화면 점검 **`tools/audit_v3144.py`** — 19개 화면 × 5기기에서 넘침 0 · 깨진 이미지 0 · 빈 링크 0 · 콘솔 오류 0.
- 스크린샷 `screenshots/v3144/` — `p390_map_today.png`·`p390_map_tomorrow.png`·`p390_map_top3.png`·`p390_map_head.png`·`p390_map_red.png`·`p390_sites_cookie.png`·`p390_live_no_cookie.png`·`d1280_map_nights.png`.
- 회귀(로컬): `test_v3143` · `test_v3142` · `test_v3141` · `test_v3140`.

### 남긴 판단 / 참고
- 「내일 밤」은 **앱의 날짜를 바꾸지 않습니다**. 앱 전체 날짜를 내일로 옮기면 「오늘 밤」 카드·달력·라이브 하늘까지 함께 움직여 사용자가 보던 화면이 사라집니다. 지도만 미리 보는 쪽이 안전합니다.
- 두 밤의 차이는 그 지역 **그 밤의 예보**에서 나옵니다. 그래서 달·Bortle 이 같은 지역은 예보가 같으면 점수도 같습니다(정상).
- 하늘 화면에서 쿠키를 숨기는 것은 **그 화면에서만**입니다. 설정 값(`bw.cookie.hidden.v1`)과 다른 화면의 떠다님은 그대로입니다.
- 관측 명소 34곳 URL 재점검: 정상 27 · 브라우저 확인 정상 1(부산시민천문대) · 이 실행 환경 IP에서 차단 3(영양·영천·제주별빛누리) · 접속 시간 초과 3(강화 마니산·합천 황매산·김해천문대). 지난 회차와 같은 양상이며 주소를 바꿀 근거는 없습니다. 게시판·사진첩 승인 대기 0건.

## 2026-12-12 13시 남현님 요청 내 건 (43.3) — 🗺️ 전국 지역별 관측 지수 지도 · 라이브 상단 이름표 겹침 · ✨ 별자리 그림 비율과 페이드 · 「v3.143」

같은 시각 대화에서 이어진 네 가지입니다. 「그 지역별로 관측 지수 어떤지 지도 만들어줘」로 시작해, 아이폰 실사용 스크린샷 두 장(`IMG_2923`·`IMG_2928`)의 「위쪽에 글씨가 겹쳐」와 「별자리 그림 배치 좀 수정해봐 · 비율이 이상해」, 그리고 「동서양 전환은 더보기 창에 딥스카이 확장 온오프처럼」까지 한 판에 묶었습니다.

### ① 🗺️ 전국 지역별 관측 지수 지도 (v3.143 · 새 화면)
- **`#sites`(관측 명소) 맨 위**에 「전국 지역별 관측 지수 지도」 패널을 두었습니다. 「오늘 밤」의 관측지 고르는 줄에는 **🗺️ 전국 관측 지수 지도** 칩을 넣어 한 번에 갑니다. `#manual`(관측 준비 묶음)과 `🔎 기능 찾기`(「지도」·「지역별」·「관측 지수」)에도 등록했습니다.
- **지도는 직접 그립니다.** 새 자료 `kr-map-data.js`(`window.KR_MAP`, `tools/gen_kr_map.py` 로 생성)에 시·도 17개 윤곽을 (경도·위도) 좌표로만 담았고, 화면에서 메르카토르로 투영한 SVG 입니다. **바깥 지도 타일(카카오·구글·OSM)을 한 번도 부르지 않습니다** — 레드라이트 모드·오프라인 PWA·단일 파일판 `패럴랙스지도.html` 에서 똑같이 그려집니다. 제주·울릉도는 경계 자료에 들어 있고, 너무 작아 빠져 있는 **독도는 점과 이름표로** 따로 표시합니다.
- **두 층** — 「시·도 17」(대표 도시 좌표: 서울·부산·대구·인천·광주·대전·울산·세종·경기 수원·강원 춘천·충북 청주·충남 홍성·전북 전주·전남 무안·경북 안동·경남 창원·제주)과 「관측 명소 34곳」(`D.sites`), 그리고 「함께 보기」. 시·도 면(面)도 그 지역 점수로 함께 칠해, 지도만 봐도 어디가 맑은지 보입니다.
- **색과 점수는 앱의 다른 화면과 같은 하나의 식**입니다 — `nightScoreAt()`(달 밝기·Bortle·그 밤 어두운 시간·구름·강수)으로 낸 0~100 점을 **네 단계 색**(80+ 최상 청록 · 60~79 양호 하늘 · 40~59 보통 호박 · ~39 어려움 회청)으로 칠하고, 점 안에 **점수 숫자**를 적습니다.
- **누르면 카드** — 지역/명소 이름, 오늘 밤 관측 지수(점수·등급), 구름 %, 강수(확률·량), 달 상태(조명 % · 달이 지평선 아래에 있던 시간), Bortle 등급. 카드의 **「📍 이 지역으로 관측지 변경」** 을 누르면 `applySite()` 하나를 거쳐 **오늘 밤·전천 지도·라이브 하늘·밤하늘 달력이 그 지역으로 함께 바뀝니다**(시·도/시·군·구 선택 칸도 그 지역으로 맞춰집니다). 지도 아래에는 **관측 지수 높은 순** 목록이 있어 손가락으로도 고를 수 있습니다.
- **예보는 묶어서 한 번에** — Open-Meteo 에 위·경도를 쉼표로 이어 보내는 방식(`SkyWeather.fetchMany`)으로 **17곳 1회 + 34곳 1회**, 모두 두 번의 요청입니다. 이미 받아 둔 지점은 `SkyWeather` 캐시(30분 메모리·3시간 localStorage)가 그대로 쓰므로 명소 카드와 요청이 겹치지 않습니다. 지도는 **화면을 열 때만** 받습니다(첫 화면에서 51곳을 미리 부르지 않음).
- **예보를 못 받으면 정직하게** — 오프라인이거나 상류가 막히면 점수는 **달·Bortle 만으로 셈한 값**이고, 카드에 「☁️ 이 지역 구름 예보를 받지 못해 **맑은 하늘로 셈한 값**입니다」라고 적고 구름 칸은 「예보 없음」으로 둡니다(가짜 예보를 만들지 않습니다).

### ② 🏷️ 라이브 하늘 — 상단 HUD 와 이름표가 겹치던 것 (v3.143)
- `IMG_2923`·`IMG_2928` — 상단 왼쪽 `방위 181° 남`·`고도 23°`·`✨ 별자리 그림 OFF`, 오른쪽 `센서 꺼짐`·`딥스카이 OFF` 줄 높이까지 별 이름(`라살하게`)·별자리 이름(`거문고자리`)이 그려져 겹쳤습니다.
- v3.126 은 **칩 상자 하나하나**만 피했기 때문에, 칩과 칩 **사이의 좁은 틈**과 **칩 줄 아래 여백**으로 이름이 비집고 들어왔습니다. 이제 상단은 **HUD 띠 전체**(상태바 여백 + 칩 줄 + 딥스카이/별자리 그림 칩의 실제 아래쪽 끝 + 4px), 아래는 **⚙ 조작·🕒 시각 도크 위쪽**을 **이름표 금지 구역**으로 잡습니다(`drawLabel` 이 상자 단위로 거릅니다). 오른쪽 도구 열(🔭 🛰 ⭐ ＋－)은 예전 그대로 비웁니다.
- 이웃 이름표가 위아래로 맞닿아 한 덩어리로 읽히던 것(`라라와그` 위 `전갈자리`)도 세로 2px 여유를 두어 떨어뜨렸습니다.
- 검증용 `LiveSky.labelGuard()` — 금지 띠(top·bottom), 이번 프레임에 실제로 쓴 이름표 상자, 칩 때문에 접힌 수(skippedTop·skippedBottom)를 돌려줍니다.

### ③ ✨ 별자리 그림 — 비율이 찌그러지던 것과 각도 페이드 (v3.143)
- **원인** — `conart.js` 가 기준점 3개의 `(적경, 적위)` 를 **평면 아핀**으로 풀었습니다. 적경은 극으로 갈수록 좁아지는데(경선 수렴) 평면 아핀에는 그 규칙이 없어, 용자리(Dra)·작은곰자리(UMi)·세페우스(Cep)·카시오페이아(Cas) 같은 높은 적위 별자리가 늘어나거나 비스듬히 찢어졌습니다. 같은 기준점으로 잰 가로/세로 배율 비는 **Dra 2.15 · Cep 0.67** 이었습니다(v3.142).
- **수정** — 기준점을 **3차원 단위벡터**로 바꾸고, 세 벡터의 중심 방향 `C` 와 접평면 기저 `E`(동)·`N`(북)을 잡아 **(픽셀) → (X, Y) 아핀**을 풉니다. 픽셀 → 하늘은 `v = normalize(C + X·E + Y·N)` 로 되돌리므로 **극점 특이점이 없습니다**(`ConArt.pixelSky`). 같은 비율이 이제 **Dra 0.92 · UMi 0.98 · Cep 0.99 · Ori 0.99 · Cas 1.03** 이고, 기준점 왕복 오차는 다섯 개 모두 **0px** 입니다.
- **깔끔하게** — 큰 그림은 사각형 한 장으로 그리면 투영 곡률 때문에 변에서 어긋나므로, 네 모서리·가운데가 평면 보간과 벌어진 정도(sag)를 재서 **2×2·3×3 격자**로 나눠 그립니다. 칸은 **삼각형 두 개**(세 꼭짓점을 정확히 지나 이웃 칸과 변이 어긋나지 않음)로 그리고, 카메라 뒤로 넘어간 칸만 건너뜁니다(예전에는 큰 별자리를 정면에 두고도 그림이 통째로 사라졌습니다).
- **겸사겸사 찾은 것** — 이 크로미움 계열에서는 `ctx.clip()` 을 먼저 만들고 `ctx.setTransform()` 을 하면 `drawImage` 가 **아무것도 칠하지 않습니다**(실측 0px). 순서를 `setTransform → (그림 픽셀 좌표로) clip → drawImage` 로 바꾸니 정상이었고, 아이폰 사파리에서도 같은 순서가 안전합니다. 그래서 검사에 **ON/OFF 두 프레임의 픽셀 차이**(E11)를 넣었습니다 — 상태만 보는 검사로는 이 침묵 실패를 잡지 못합니다.
- **각도에 따른 은은한 페이드** — 이제 화면에 걸치기만 하면 최소 0.35 로 전부 그리던 것을 멈추고, **시선 중심과 별자리 중심의 각거리**로 정합니다: `≤ fov×0.28` 은 **1.0**, `fov×0.28~0.58` 은 **smoothstep** 으로 0까지, 그 밖은 그리지 않습니다. 넓은 시야에서 용·작은곰·세페우스·카시오페이아가 한꺼번에 겹치던 화면이, 시선을 돌릴 때 중앙 별자리가 피어오르고 가장자리로 사라지는 그림이 됩니다.

### ④ ☰ 더보기 — 🌏 별자리 문화 스위치 (v3.143)
- `☰ 더보기` 의 「딥스카이」 묶음에 **「🌏 별자리 문화 서양/동양」** 스위치를 넣었습니다(딥스카이 확장 스위치와 같은 모양). 도감 스위치·상세 창·라이브 `⚙ 조작`·전천 지도와 **같은 상태 하나**(`Eastern.on`, `localStorage['bw.culture.v1']`)를 쓰므로, 어디서 누르든 네 곳이 함께 바뀌고 스위치 글자도 「서양/동양」으로 따라갑니다. 누르면 메뉴가 닫혀 바뀐 하늘이 바로 보입니다.

### ⑤ 검증
- 신규 **`tools/test_v3143.py` 68검사** — 소스 17(판·캐시·네 판·단일 파일·sw/build 목록·README·공지·#sites·#manual·기능 찾기·더보기·시·도 17·울릉도·접평면·페이드·금지 띠) · 지도 20(첫 패널·점 17/34·`nightScoreAt` 일치·숫자/색·카드·관측지 변경→좌표·층 3종·목록·타일 요청 0·#today 칩·미리 받지 않음) · 지도 상태 9(예보 없음 정직 표시·레드라이트·1280/390 넘침·오류) · 라이브 이름표 6(금지 띠·칩 교차 0·세로 여유) · 별자리 그림 11(왕복 0px·비율·페이드·줌인·픽셀 차이) · 더보기 스위치 5.
- 스크린샷 `screenshots/v3143/` — `p390_region_map.png`·`p390_region_map_card.png`·`p390_region_map_sites.png`·`p390_region_map_red.png`·`p390_region_map_nowx.png`·`d1280_region_map.png`·`p390_live_hud_labels.png`·`p390_live_conart_north.png`.
- 회귀(로컬): `test_v3142` · `test_v3141` · `test_v3140`.

### 남긴 판단 / 참고
- 지도는 **시·도 대표 도시 한 점**의 점수입니다(경기도 전체가 수원 날씨는 아닙니다). 그래서 이름표에 「경기 · 수원」처럼 대표 도시를 함께 적고, 34곳 명소 층에서 실제 관측지의 점수를 볼 수 있게 했습니다.
- 시·도 경계는 **2013년 통계청 기준** 자료입니다(광주가 전남과 분리된 17개). 2026년 행정 통합과 무관하게 지도 윤곽으로는 차이가 없습니다.
- 명소 34곳 예보는 명소 카드와 **같은 캐시**를 씁니다. 지도를 열면 17+34 두 요청이 나가고, 명소 카드가 먼저 받아 뒀다면 17곳 한 번만 나갑니다.
- 별자리 그림의 각도 페이드는 **fov 비례**입니다. 아주 좁게 확대하면 중앙 별자리 하나만, 넓게 보면 주변 3~4개가 은은하게 겹칩니다(남현님 「조금 침범해도 되니 깔끔하게」).

## 2026-12-12 13시 남현님 요청 세 건 (43.2) — 📜 별자리 유래 100% · 🌌 실사처럼 넓고 부드러운 은하수 · 🌏 라이브 뷰·전천 지도도 동양 별자리 · 「v3.142」

남현님이 새벽 대화에서 세 가지를 이어서 요청했습니다. 「도감에서 동양별자리든 서양 별자리든 유래를 써줘 · 신화」, 은하수 사진을 보며 「너무 얇고 대비가 강해 · 부드럽게 · 실사처럼」, 그리고 「동양별자리는 라이브뷰에 표시 못해준다고? · 그것도 해줘 · 전천지도도」. v3.140 에서 도감에만 넣었던 동양 별자리를 하늘 화면 두 곳까지 넓히고, 유래는 **88 + 312 = 400개 성좌 전부**를 채웠습니다.

### ① 📜 서양 IAU 88별자리 — 신화와 이름 붙인 유래를 88/88 (v3.142 · 도감)
- 새 파일 **`data-west-myths.js`** (`window.SKY_WEST_MYTHS`, 88개 키). 그리스·로마 신화와, 그 별자리를 처음 이름 붙인 사람(프톨레마이오스 《알마게스트》 48 · 바이어 《우라노메트리아》 1603 · 플란시우스 1612 · 헤벨리우스 1687 · 라카유 1752)의 유래를 한두 문장으로 적었습니다.
- 상세 창 「별자리의 유래 · 서양」은 이제 `IAU 88별자리는 1922년… + 별자리 설명 + 신화·명명 유래` 로 이어집니다. 예) 오리온자리 — 「사냥꾼 오리온. 거만하게 큰소리치다 전갈에게 죽었고, 그래서 전갈자리와는 하늘 반대편에 놓여 서로 만나지 않습니다…」
- 동양 성좌의 상세 창에서 「서양」을 고르면, 그 자리에 겹치는 서양 별자리의 설명과 신화도 함께 나옵니다.

### ② 🌏 동양 천상열차분야지도 312성좌 — 유래 312/312, 빈 문장 0 (v3.142 · 도감)
- `tools/east_notes.py` 에 **312개 성좌 전부**의 유래·뜻을 적었습니다. 이름(한자)의 뜻과 전통 천문학에서 맡은 역할(삼원의 궁궐·관직, 28수의 청룡·현무·백호·주작, 군사·농사·시장·생활 도구)만 썼고, **지어낸 이야기는 넣지 않았습니다**.
- `tools/gen_eastern_data.py` 는 이 사전을 읽어 `data-eastern.js` 를 다시 만들고, 유래가 없는 성좌가 하나라도 있으면 **생성을 멈춥니다**. 그래서 「삼원 · 자미원에 속한 성좌입니다」 같은 빈 문장이 데이터에 남을 수 없습니다(현재 0개).
- 같은 이름이 두 번 나오던 성좌(H19 女牀·宗大夫)는 뒤엣것을 `H19b` 로 구분해, 카드를 누르면 각각의 상세가 열립니다(312개 id 모두 고유).
- 카드 미리보기·상세·검색 모두 새 유래를 씁니다.

### ③ 🌌 은하수 — 「너무 얇고 대비가 강해」 → 넓고 부드럽게, 실사처럼 (v3.142 · 라이브·지도)
- **띠의 세로 밝기 곡선**(`PROFILE`)을 핵 6.2°→**10.5°**, 날개 15°→**21°**, 새 헤일로 **36°** 세 항으로 넓혔습니다. 중심 밝기는 그대로라, 은하 중심에서 |b|=10° 의 밝기가 중심의 **46%**(예전 30%대), 20° 에서도 20%가 남습니다.
- **팽대부** 폭 b/9° → **b/13°**, 세기는 0.30 → 0.22 로 낮춰 중심이 좁고 세게 튀지 않게 했습니다.
- **암흑대** — 큰 틈(Great Rift)과 먼지 띠의 폭을 1.5~2배로 넓히고 진하기를 0.52 → 0.30 안쪽으로, 3겹 가장자리는 1.35·2.9·5.4배로 더 넓게 · 0.6 → 0.42배로 옅게 바꿨습니다. 개별 암흑성운(석탄자루·파이프)도 반지름을 키우고 진하기를 낮춰, 하얀 별구름 옆에서 검은 구멍처럼 파이지 않습니다.
- **결(입자의 얼룩)** 은 조금 살려(±35%→±40%), 띠 전체 대비는 낮추면서도 사진 같은 별구름·먼지의 얼룩은 남겼습니다.
- 검증: `tools/test_milkyway.py` 21 PASS / 1 FAIL → 그 1건(E-1 「낮에는 은하수를 그리지 않음」)은 v3.134 에서 낮·밤 구분을 없앤 뒤 남아 있던 **낡은 검사**여서 「낮에도 그대로 그음」으로 고쳤습니다(이제 22/22).

### ④ 🌏 라이브 뷰(#live)·전천 지도(#skymap)에서도 동양 별자리 (v3.142 · 전환)
- **⚙ 조작** 에 「🌏 별자리 문화 · 서양/동양」 버튼, **전천 지도** 위에 같은 버튼. 도감 스위치·상세 창 스위치와 **상태 하나**(`Eastern.on`, `localStorage['bw.culture.v1']`)를 함께 씁니다 — 어디서 바꾸든 네 곳이 같이 바뀝니다.
- **동양 ON**
  - 라이브: 312성좌의 연결선 1,339구간을 서양과 같은 방식(화면 밖은 가장자리로 잘라 잇기)으로 옥빛 민트 선으로 그리고, 한글 이름을 같은 겹침 회피로 답니다(이번 프레임 300개 이상). 성좌 이름표를 누르면 그 성좌 카드가 열립니다(`LiveSky.east()` 로 확인 가능).
  - 전천 지도: 같은 선·이름을 성도 원에 그리고, 선을 누르면 그 성좌의 정보 창이 열립니다(`data-sky="eastcon:…"`).
  - 서양 별자리 그림(실루엣)은 동양 모드에서 숨깁니다 — IAU 모양이라 동양 성좌 선과 맞지 않습니다.
- **동양 OFF(서양)** — 라이브·지도 모두 예전 그대로 IAU 88별자리로 돌아옵니다.

### ⑤ 검증
- 신규 **`tools/test_v3142.py` 56검사** — 소스 15(판·캐시·네 판·README·공지·88/88·312/312·id 유일·1,339구간) · 라이브 12(서양→동양→서양, 309성좌·한글 이름·localStorage·히트) · 지도 7(동양 199성좌·이름·복귀·레드라이트) · 유래 화면 7(오리온 신화·동양 전환·도감 88/312) · 은하수 9(넓이·완만한 대비·암흑대·레드라이트) · 넘침 6(390·1280).
- 스크린샷 `screenshots/v3142/` — `p390_live_mw.png`·`p390_live_east.png`·`p390_map_east.png`·`p390_modal_west_myth.png`·`p390_modal_east_myth.png`·`d1280_live_east.png`.
- 회귀(로컬): `test_v3141` · `test_v3140` · `test_v3139` · `test_milkyway` 22/22.
- 두 주소 **HTTP 200 · PARALLAX v3.142 · sw 2026-12-12.4**.

### 남긴 판단 / 참고
- 동양 성좌 유래는 **전통 천문학의 뜻풀이**입니다. 서양처럼 「이야기」가 아니라 「하늘의 관청·도구 이름」이 유래이므로, 이름의 한자 뜻과 맡은 일을 풀어 썼습니다. 출처는 Stellarium skycultures/korean 의 description.md 와 《보천가》 계열 성관 체계입니다.
- 은하수는 **넓히는 만큼 옅어집니다**. 중심 밝기를 올리면 다시 「대비가 강한」 그림이 되므로, 폭을 넓히고 중심은 그대로 두었습니다. 더 밝게/더 넓게는 다음 제보 때 숫자 하나로 조절할 수 있습니다(`PROFILE` 계수).
- 동양 모드에서도 별·행성·딥스카이·은하수는 그대로입니다(별자리 선과 이름만 바뀝니다).

## 2026-12-12 12시 낮 점검 (43.1) — 🔐 비밀번호 재설정 화면: 같은 비밀번호는 그렇게 안내하고, 이메일은 다음 줄에 · 「v3.141」

관리자가 아이폰 네이버 인앱 브라우저에서 비밀번호 재설정 링크로 들어가 시험하다가 두 가지를 제보했습니다. 「비밀번호 변경하기」를 누르자 **「지금 처리하지 못했습니다. 인터넷 연결을 확인한 뒤 다시 시도해 주세요.」** 가 떴고, 본문에는 **「로그인됩니다.mangoyellow12@naver.com」** 처럼 이메일이 앞 문장에 붙어 보였습니다. 둘 다 사이트 쪽 원인이 분명해 같은 판에 고쳤고, 오늘 12시 정기 점검에서 함께 확인한 결과입니다.

### ① 🔑 같은 비밀번호 ・ 만료된 링크를 그렇게 안내 (v3.141 · 버그)
- **원인** — Supabase GoTrue 는 기존과 같은 비밀번호를 넣으면 `PUT /auth/v1/user` 에 **HTTP 422 `{"code":"same_password","error_code":"same_password","msg":"New password should be different from the old password."}`** 를 돌려줍니다. `errText()` 가 `error_code`·`code` 를 읽지 않고 `same_password` 분기도 없어 기본 안내로 떨어졌습니다.
- **수정** — 응답의 `error_code`·`code`·`msg`·`message`·`error`·`error_description` 을 모두 모아 보는 `errRaw()` 를 두고, `/same_password|different from the old/` 이면 **「이전과 같은 비밀번호로는 바꿀 수 없습니다. 다른 새 비밀번호를 적어 주세요.」** 를 보여 줍니다.
- 링크가 만료·소진된 경우(`401/403` · `session_not_found` · `invalid jwt` · `token expired`)도 **「재설정 링크가 만료되었거나 이미 사용되었습니다. 「메일 다시 받기」로 새 링크를 받아 주세요.」** 로 안내하고, 그 자리에서 **「메일 다시 받기」 버튼이 열립니다**(`needNewLink()`). 버튼을 누르면 재설정 메일 창이 이미 받은 이메일을 채운 채 열립니다.
- 그 밖의 오류 문구(이미 가입된 이메일·비밀번호 불일치·인증 전·형식 오류·짧은 비밀번호·잠긴 가입·요청 과다·캡차)는 예전 그대로입니다.

### ② ✉️ 이메일은 늘 다음 줄에 굵게 (v3.141 · 버그)
- **원인** — `#access_token` 복구 경로에서는 모달을 열 때 `S.recovery.user` 가 아직 비어 있습니다. 그래서 `tplSetPw()` 가 `<span id="auRecMail"></span>`(줄바꿈 없음)을 그리고, 비동기 `/auth/v1/user` 응답 뒤 `paintRecMail()` 이 **글자만** 채워 앞 문장 끝에 붙었습니다.
- **수정** — 이메일 자리를 **언제나 `<br><b id="auRecMail" hidden>`** 으로 그립니다. `paintRecMail()` 이 글자를 채우면서 `hidden` 도 함께 풀어, 값이 오면 다음 줄 굵은 글씨로, 끝내 오지 않으면 빈 줄 없이 조용히 남습니다.

### ③ 검증
- 신규 `tools/test_v3141.py` **31검사** — 소스 11(코드·판·캐시·네 판·README·공지) · 390px 이메일 줄(따로·굵게·앞 문장 아래·`<br>` 구조) · `same_password` 안내와 「메일 다시 받기」 꺼 둠 · 만료(401 `session_not_found`) 안내 + 버튼이 열리고 재설정 창에 이메일이 채워짐 · 1280px 넘침 0 · 콘솔 오류 0.
- 응답은 Playwright 라우트로 고정했습니다(`/auth/v1/user` GET → 사용자, PUT → 422·401). 실제 GoTrue 에 같은 비밀번호를 넣는 시험은 진짜 재설정 세션이 필요해 하지 않았습니다.
- 회귀(로컬): `test_v3140` 83/83 · `test_v3139` 74/74 (판 고정 검사 A10 을 「v3.139 이상」으로 고침).
- 실서버 전 화면: `sweep_v399_live` Vercel **모바일 390 41/41 · 데스크톱 1280 39/39** · `audit_v3125_full` 90검사 중 실패 9건은 예전과 같은 정상 항목(게시판 시드 2 · 뉴스 요약 3줄 접힘 5 · 라이브 시야 배율 range 2).
- 두 주소 **HTTP 200 · PARALLAX v3.141 · sw 2026-12-12.3**.

### 남긴 판단 / 참고
- `same_password` 는 **오류가 아니라 안내**로 다뤘습니다. 창을 닫지 않고 그대로 두어 바로 다른 비밀번호를 적게 하고, 「메일 다시 받기」는 꺼 둡니다(링크는 멀쩡합니다).
- 링크 만료 판정은 상태 코드(401/403)와 응답 낱말을 함께 봅니다. GoTrue 가 `session_not_found` 를 403 으로도 401 로도 주기 때문입니다.
- 이메일이 끝내 오지 않는 경우(토큰이 이미 죽어 `/auth/v1/user` 가 실패)에는 빈 줄이 남지 않습니다 — `hidden` 이 유지됩니다.
- 오늘 12시 정기 점검: 관측 명소 34곳 중 **30곳 HTTP 200** · 영양·영천·제주별빛누리 **3곳은 이 환경 IP 방화벽**(404·200+차단 본문) · 강화 마니산은 200 이지만 **meta refresh → 오류 페이지** · 김해천문대는 시간 초과 · 제주 3곳(`visitjeju.net` 1100고지·산방산·용눈이오름)은 **도메인 자체가 응답 없음**(curl·브라우저·외부 수집기 모두 504). 공식 안내가 여전히 같은 주소를 가리키므로 `data.js` 주소는 그대로 두었습니다.
- Supabase `pending_moderation_count()` **0/0/0** — 대기 글·댓글·사진 없음(공개 글 1 · 사진 1).

## 2026-12-12 05시 야간 대규모 업데이트 (43.0) — 🌏 도감 「별자리」 탭에 서양(IAU) ↔ 동양(천상열차) 토글 · 상세 창 「별자리의 유래」도 함께 전환 · 절대등급·크기 빈칸 수정 · 「v3.140」

별자리는 한 가지가 아닙니다. 같은 하늘을 서양은 오리온·카시오페이아로, 조선은 **삼원(자미·태미·천시)과 28수(청룡·현무·백호·주작)** 로 나눠 읽었습니다. 이번 판은 **도감의 「✨ 별자리」 탭**에 문화 전환 스위치를 넣어, IAU 88별자리와 **천상열차분야지도 계열 312성좌**를 같은 격자에서 바꿔 봅니다. 상세 창의 **「별자리의 유래」** 도 서양 신화와 동양 전통을 그 자리에서 전환해 읽습니다. 전천 지도(`#skymap`)와 라이브 뷰(`#live`)의 별자리 표시는 **서양 IAU 그대로**입니다.

### ① 🌏 「별자리」 탭 — 별자리 문화 · 동양(천상열차) ON/OFF (v3.140 · 도감)
- 「확장 성도 · Gaia」 탭의 딥스카이 스위치와 **같은 모양(`deep-switch`)** 으로 별자리 탭 맨 위에 두었습니다. 상태는 `localStorage`(`bw.culture.v1`)에 남아 새로 열어도 유지됩니다.
- **동양 ON** — 격자가 **312성좌**로 바뀌고, 탭 이름도 「🌏 동양 별자리 · 312성좌」가 됩니다. 분류 칩은 **전체 · 삼원 · 28수 · 주요 성좌 · 청룡 · 현무 · 백호 · 주작** 8개, 개수는 「312 / 312성좌」.
- **동양 OFF(서양)** — IAU 88별자리·계절 칩(봄·여름·가을·겨울)·「88개」가 그대로 돌아옵니다. 통합 도감(135,772종)·확장 성도·퀴즈 탭은 손대지 않았습니다.
- 카드마다 **한글 이름 + 한자 · 소속(예: 삼원 · 자미원 / 28수 · 북방 현무 · 두수) · 별 수 · 가장 밝은 별 · 서양 대응(예: 큰곰자리 일대) · 유래 한 줄**이 들어갑니다. 검색은 이름·한자·소속·서양 별자리 이름으로, `<span>`「북두」「北斗」「천시원」「거문고」가 모두 걸립니다.
- 카드의 🎯는 그 성좌의 **중심 적경·적위**로 라이브 하늘을 조준합니다(찾기 화살표·도착 링은 기존 경로 그대로).

### ② 📜 상세 창 「별자리의 유래」 — 서양 ↔ 동양 즉시 전환 (v3.140 · 도감)
- 별자리·천체 상세 창의 **「이야기 · 신화」 자리를 「별자리의 유래」** 로 바꾸고, 머리말 옆에 **서양 / 동양 세그먼트 토글**을 두었습니다. 두 글을 미리 담아 두고 `hidden` 만 바꾸므로 다시 열지 않고 즉시 전환됩니다. 이 토글도 **같은 `localStorage` 상태**를 씁니다(도감 목록도 함께 전환).
- 동양 성좌를 열면 **동양 유래**가 먼저 보이고, 서양 쪽에는 그 하늘의 IAU 별자리 설명이 붙습니다. 서양 별자리를 열면 반대로 **그 하늘을 나눈 동양 성좌들**(예: 거문고자리 → 직녀 · 점대 · 연도, 28수 우수)이 나옵니다.
- 동양 대응이 없는 남반구 신설 별자리(팔분의자리 등)는 **「대응하는 동양 전통 별자리가 없거나 남반구 신설 별자리입니다」** 라고 사실대로 적습니다 — 빈칸이나 추측으로 채우지 않습니다.
- 천체 카드에도 같은 파트가 붙습니다. 예: 목성 → 「천상열차분야지도에서는 이 하늘을 주기(酒旗) 일대로 나누었습니다. 28수 · 남방 주작 · 류수 …」. 기존 `myth` 글은 **서양 쪽**으로 그대로 보존됩니다.

### ③ 🔢 데이터 — Stellarium 한국 천문 원본을 그대로 매핑 (v3.140 · 자료)
- 원본은 Stellarium 공식 저장소 `skycultures/korean/index.json` — **천상열차분야지도(1396) 계열 312성좌 · 별 1,465개 · 연결선 1,339구간**입니다. id 접두사가 소속을 알려 줍니다(P=자미원 39 · S=태미원 23 · H=천시원 20 · 01~28=28수 230).
- 별 좌표는 우리 성도와 **같은 출처**(d3-celestial `stars.6/8.json`, J2000)에서 받았고, 원본이 `DSO:M31`처럼 성단·은하를 별로 쓰는 3곳은 전체 도감 좌표로 채워 **매칭 실패 0**입니다. 그래도 생성기(`tools/gen_eastern_data.py`)는 못 맞춘 HIP·선분을 추측하지 않고 로그(`tools/out/eastern_log.txt`)에 남깁니다.
- 서양 대응은 구성 별의 **HYG `con`(IAU 약자) 다수결**로 정했습니다 — 311성좌에 기록, 연결선이 없는 이름 자리 성좌(십이국)만 원본 `label_positions` 를 씁니다.
- 유래 글은 손으로 적은 40여 성좌(삼원·28수 머리·북두·북극·견우·하고·직녀 등) + 나머지는 데이터에서 만든 사실 문장(별 수·가장 밝은 별·서양 대응)입니다. **없는 이야기를 지어내지 않았습니다.**
- 파일: `data-eastern.js`(자료 106KB) · `eastern.js`(상태·조회) — `build.py`·`sw.js` 코어 목록·네 판 `<script>` 에 모두 넣었습니다.

### ④ 🔢 절대등급·크기 빈칸 수정 (v3.140 · 버그)
- **절대등급** — `absMagText` 가 거리 글에서 「광년」만 찾아 태양(`1 AU`)·행성·달이 모두 `—` 였습니다. 태양은 **+4.83등**, 행성·달은 10pc 대신 **1 AU 기준 H**(예: 목성 H −5.88등)로 표기합니다. 파섹 표기도 읽습니다.
- **전체 도감** — HYG 별은 이미 계산되던 절대등급에 더해 `pc` 값도 지원하고, **크기** 칸은 항성이면 `점광원 (< 0.01″)`, 시지름 기록이 없는 딥스카이는 `기록 없음 (OpenNGC)` 로 비지 않게 했습니다.
- **대표 도감** — `size: '—'` 11개(리겔·시리우스·알데바란·레굴루스·베가·데네브·알타이르·프록시마·버나드별·북극성)를 `점광원 (< 0.01″)`, 알비레오는 `이중성 · 분리 약 35″` 로 채웠습니다.
- **실험실 등급 계산기** — 처음 열면 두 칸이 비어 절대등급이 `—` 였습니다. 시리우스 예시(−1.46등 · 8.6광년)로 **한 번 계산해 둔 상태**로 열립니다(결과 +1.43등).

### ⑤ 검증
- 신규 `tools/test_v3140.py` **83검사** — 데이터(312·1,465·삼원 82·28수 230·한자·서양 대응 311·매칭 0) · 토글(기본 OFF·88장·localStorage) · 동양 ON(312장·칩 8개·탭 이름·카드 소속/유래) · 필터(삼원 82·28수 230·주요 56·청룡 48·현무 79·백호 58·주작 45) · 검색(이름·한자·소속·서양 별자리) · 상세(북두·별 목록·유래 동양/서양 전환·🎯 조준) · 서양 복원(88장·통합 도감 그대로) · 상세 창 유래 토글(거문고→직녀·남반구 안내·목성) · 절대등급/크기(태양 +4.83·목성 H·시리우스) · 실험실(+1.43) · 전체 도감(HYG +0.61·점광원·M42 크기) · **지도·라이브 무영향** · 360/390/768/1280 넘침 0 · 레드라이트 · 콘솔 오류 0. 로컬 **83/83**.
- 회귀(로컬): `test_v3139` 74/74 · `test_v3138` 53/53 · `test_v3137` 65/66(F7 「12/15 비 오는 밤」 — 그날 예보가 지금 0mm 로 바뀌어 실패, 코드 아님) · `audit_v3125_full` 90검사 중 81 통과 · 실패 9건은 예전과 같은 정상 항목(게시판 시드 글 2 · 뉴스 요약 3줄 접힘 5 · 라이브 시야 배율 range 2).
- 두 주소 **HTTP 200 · PARALLAX v3.140 · sw 2026-12-12.2**.

### 남긴 판단 / 참고
- 문화 전환은 **도감 안에서만** 합니다. 전천 지도·라이브 뷰는 서양 IAU 별자리 그대로라, 두 화면에서 같은 하늘을 서로 다른 이름으로 부르는 혼란이 없습니다.
- 상세 창의 유래 토글은 도감 목록과 **같은 상태**를 씁니다. 상세에서 동양으로 바꾸면 뒤의 목록도 동양이 됩니다(요청대로 localStorage 연동).
- 동양 성좌는 이름이 겹치는 것이 여럿 있습니다(자미 2 · 태미 2 · 천시 2 · 삼공 2 …). 카드에 원본 id(P05·S01·H01…)를 함께 적어 구분합니다.
- 유래 설명이 없는 성좌는 **사실 문장만** 넣었습니다. 28수·삼원 밖의 세부 성좌(예: 천봉·세·상)는 전통 설명이 짧아 「별 N개를 잇는 성좌, 가장 밝은 별 …」까지만 적습니다.
- 실기기(iPhone) 확인은 이번에도 없습니다. 312장 카드는 390px 에서 2열로 잘리지 않고, 필터 칩은 한 줄 가로 스크롤입니다.

## 2026-12-12 02시 야간 대규모 업데이트 (42.9) — 🎯 「시각별 관측 지수」를 누르면 그 시각으로 · 새벽 시각은 그 밤의 다음 날 새벽 · 복사 플랜에 「가장 좋은 시간」 · 「v3.139」

v3.138이 차트 아래에 **시각별 관측 지수**를 붙였지만 그 띠는 **읽기만** 했습니다. 「20시가 62점으로 가장 좋다」고 적어 두고도 그 시각으로 옮겨 보려면 위 시각 칸을 직접 만져야 했습니다. 이번 판은 띠와 막대를 **누를 수 있는 버튼**으로 바꿔, 같은 밤 안에서 시각을 옮겨 보게 했습니다. 함께 **시각 칸에서 새벽 시각(12시 이전)을 고르면 하늘은 그 전날 새벽, 지수는 다음 날 새벽**으로 서로 다른 밤을 가리키던 것을 바로잡았습니다.

### ① 🎯 띠·막대를 누르면 그 시각으로 (v3.139 · 조작)
- 「시각별 관측 지수」 13칸 중 **지수가 있는 11칸을 버튼**으로 바꿨습니다. 누르면 그 한 시간 기준으로 화면이 바뀝니다 — 「오늘 밤」 카드 점수·근거 배지·구름 칸·차트 발치·막대·하늘·복사 플랜이 **모두 같은 경로**(`setViewDate` → `computeNight` 의 그 시각 한 시간)로 함께 움직입니다.
- 지금 보고 있는 시각은 **흰 테두리**, 추천 구간은 **강조색 테두리** — 두 표시가 다른 일을 합니다. 막대 칸도 같은 시각을 흰 테두리와 굵은 시각 글자로 표시합니다.
- **「밤 전체로」** 버튼을 누르면 시각 선택을 지우고 그 밤 평균 지수로 돌아갑니다(누르기 전에는 보이지 않습니다).
- **키보드** ←→로 옆 시각을 고르고, 초점도 그 칸을 따라갑니다. 탭으로 잡히는 칸은 **한 곳**(선택한 칸, 없으면 첫 칸)이라 13번 탭할 필요가 없습니다.
- 박명·낮 칸은 누를 수 없습니다(버튼 아님) — 그 한 시간의 절반도 어둡지 않으면 지수를 내지 않는 v3.138 규칙 그대로입니다.

### ② 🌅 시각 칸의 새벽 시각은 「그 밤의 다음 날」로 (v3.139 · 계산)
- 「오늘 밤」은 12/12 18시 → 12/13 06시입니다. 그런데 v3.138까지 **시각 칸에 03:00**을 넣으면 하늘은 **12/12 03:00(그 전날 새벽)**, 카드 지수는 **12/13 03시 칸**으로 서로 다른 밤을 가리켰습니다.
- `nightDateFor(날짜, 시각)` 한 함수로 12시 이전은 **다음 날**로 셉니다 — `selectedJD`(하늘·행성·전천 지도)와 카드 머리 날짜가 같은 날이 됩니다. 06:00도 그 밤이 끝나는 새벽이라 다음 날, 12:00은 그날(밤 전 낮)입니다.
- 시간 카드(`ltcDateFor`)와 차트 띠가 이미 쓰던 규칙과 같아, 이제 **어느 입구로 시각을 골라도 같은 밤**을 가리킵니다.
- **D-Day 카드 점프**(`events.jump`)는 일정의 달력 날짜·시각(동지 12/22 05:50)을 그대로 보여 주되, 넘길 때는 **밤 날짜(12/21)** 로 바꿔 넘깁니다 — 화면 날짜는 12/22 05:50, 그때 카드 점수는 달력 칸·D-Day 카드와 같은 12/21 밤 기준입니다. 빠른 선택 「☄️ 1/4 사분의자리」도 1/4 새벽(극대 아침)을 1/3 밤으로 열어 같은 규칙을 지킵니다.

### ③ 📋 복사하는 플랜에 「가장 좋은 시간」 (v3.139 · 문구)
- 「오늘 밤 플랜 복사」에 **🎯 가장 좋은 시간: 20시 · 지수 62점 · 양호** 줄을 넣었습니다. 차트의 추천과 **같은 함수**(`bestScoreWindow`)로 고릅니다. 밤새 비슷하면(편차 3점 이하) 「🎯 밤새 관측 지수가 비슷합니다: 50~57점 · 어느 시각이든 비슷」.
- 시각을 골라 둔 상태면 그 시각을 적고 추천 줄은 넣지 않습니다 — **📊 관측 지수 62/100 (22시 기준)**. 같은 글에 두 기준을 섞지 않습니다.

### ④ 🧾 문구·마감 (v3.139)
- 띠 머리 — 「누르면 그 시각 기준 · 구름·달·Bortle」 → 시각을 고르면 「22시 기준 · 구름·달·Bortle」.
- 발치 안내 — 「… 칸을 누르면 그 시각으로 바뀝니다」를 더했습니다(넓은 화면은 「막대·띠 칸을 누르면 그 시각 기준으로 바뀝니다」).
- 사용 설명서 「야외에서 알아 두면 좋은 것」에 **🎯 언제 나갈까** 항목을 넣었습니다.
- 버튼으로 바꾸면서 생길 수 있는 기본 단추 모양(테두리·글꼴)은 지우고, 띠의 네 단계 색은 그대로 두었습니다. 레드라이트에서는 선택 테두리만 붉게 바꿉니다.

### ⑤ 검증
- 신규 `tools/test_v3139.py` **74검사** — 띠 버튼·로빙 탭·aria-pressed · **누르면 카드 점수 = 그 칸**(20·03시) · 카드 날짜·시각 칸 · 발치·근거 배지 · 선택 표시(띠·막대) · 「밤 전체로」 복귀 · **새벽 시각 = 다음 날**(03·05·06·12·22시) · **D-Day 「동지 05:50」 점프와 빠른 선택 「1/4 사분의자리」도 같은 밤** · 막대 클릭 · ←→ 키 · 박명 칸 무반응 · 플랜 글(가장 좋은 시간·22시 기준·개인 위치 없음) · 5크기 넘침·겹침·잘림 0 · 레드라이트 · 콘솔 오류 0. 로컬 74/74.
- 회귀(로컬): `test_v3138` 53/53 · `test_v3137` 66/66 · `test_v3136` 61/61 · `test_v3135` 35/35 · `test_v3134` 44/44 · `test_v3133` 32/32 · `test_v3132` 37/37 · `test_v3131` 46/46 · `test_v3130` 45/45 · `test_v3129` 49/49 · `test_v3128` 44/44 · `audit_v3112_devices` 59/59.
- `audit_v3125_full` 5크기 × 18화면 **90검사**: 새 결함 0. 실패 9건은 예전과 같은 정상 항목(게시판 시드 글 2 · 뉴스 요약 3줄 접힘 5 · 라이브 시야 배율 range 2)입니다.
- **도구 수정(사이트 결함 아님)**: `test_v3138` A3 판 표기를 「이번 판 이상」으로, D2 는 달이 5%처럼 어두운 밤에 달빛 감점이 1점도 안 되어 구름 2% 차이가 점수를 1점 뒤집는 경우를 1점 허용으로(12/14 23시 다운 54% 38점 vs 20시 업 52% 39점). `test_v3128` B5·B6 은 같은 구름이 여럿일 때(12/12 세 곳 38%) 「가장 맑은 곳」·정렬 첫 카드가 그중 어느 것이든 통과하도록 이름 대신 최소값을 봅니다.
- 두 주소 **HTTP 200 · PARALLAX v3.139 · sw 2026-12-12.1** — 새 검사 **74/74** 가 **Vercel·GitHub Pages 둘 다** 통과. 실서버 회귀 `test_v3138` 53/53(Vercel·Pages 각각) · `test_v3137` 66/66.
- 관측 명소 34곳 URL: 직접 200 **28곳** · 브라우저 확인 **1곳**(부산 「부산광역시 금련산청소년수련원」) · 나머지 5곳은 이 환경 IP 가 막혀 404·시간 초과(영양·영천·제주별빛누리 WAF, 강화 마니산·김해천문대). 영양·영천 주소는 공식 안내(영양군 생태관광·KASI 천문대 목록)에 그대로 올라 있어 `data.js` 수정 없음.
- Supabase `pending_moderation_count()` **0/0/0** — 승인 대기 없음(공개 글 1 · 사진 1 · 댓글 0).
- 스크린샷 `/workspace/screenshots/v3139/` — 5크기 × `-strip`·`-picked`·`-picked-red` · `p390-hero` · `p390-picked-hero` · `d1280-hero` · `d1280-picked-hero`.

### 남긴 판단 / 참고
- 띠의 「가장 좋은 구간」 표시는 그대로 두고 **선택**을 따로 표시했습니다. 추천(강조색)과 지금 보는 시각(흰색)은 다른 질문이라 색을 나눴습니다.
- 18시처럼 절반도 어둡지 않은 칸은 누를 수 없습니다. 그 시각을 보고 싶으면 시각 칸을 쓰면 되고, 그때 카드는 v3.138과 같이 밤 전체 달 기준으로 돌아갑니다.
- 시각 칸에 12시 이전을 넣으면 날짜가 다음 날로 넘어가 보입니다(카드 머리). 그 밤의 새벽을 가리키는 것이 맞지만, 처음 보면 놀랄 수 있어 이번 회차 기록에 남깁니다.
- 실기기(iPhone) 확인은 이번에도 없습니다. 띠 버튼은 21px 높이로 손가락에는 작으니, 홈 화면 앱에서 한 번 눌러 봐 주시면 좋겠습니다(막대 칸은 92px 높이라 넓게 잡힙니다).

## 2026-12-12 00시 야간 대규모 업데이트 (42.8) — ⏰ 「오늘 밤 몇 시에 나갈까」에 차트가 답한다 · 시간별 구름 아래 시각별 관측 지수 · 달까지 시각 단위로 · 「v3.138」

지금까지 앱은 **그 밤 전체**의 관측 지수만 말했습니다. 「오늘 밤 50점」은 알려 줘도 **몇 시에 나가면 좋은지**는 말하지 못했고, 시간별 구름양 차트의 추천은 구름만 보고 골랐습니다(달이 지는 밤에도 달을 세지 않음). 이번 판은 그 차트의 13칸(18시 → 다음 날 06시)마다 **관측 지수**를 붙이고, 한 시간만 따로 세는 식을 `nightHourCore` 로 떼어 내 「오늘 밤」 카드에서 그 시각을 고를 때와 **같은 함수·같은 숫자**를 쓰게 했습니다. 달도 밤 전체 비율이 아니라 **그 한 시간 중 달이 떠 있던 비율**로 셉니다.

### ① ⏰ 시각별 관측 지수 — 막대 아래 같은 13칸 (v3.138 · 정보)
- 「시간별 구름양·강수」 차트 아래에 **「시각별 관측 지수」 띠**를 붙였습니다. 막대와 **같은 13칸·같은 정렬**이라 시각이 그대로 맞습니다.
- 칸마다 **0~100 점수**와 **네 단계 색**(최상·양호·보통·어려움 — 달력·D-Day·명소 카드와 같은 이름·같은 색). 가장 좋은 구간은 테두리로 표시합니다.
- **아직 어둡지 않은 시각은 지수를 내지 않습니다**(「–」). 그 한 시간의 절반(30분)도 어두운 시간과 겹치지 않으면 박명·낮으로 봅니다 — 12월은 일몰 뒤 박명이 18:48까지라 **18시 칸이 「–」**, 새벽 06시 칸도 「–」입니다.
- 툴팁·낭독 이름에 시각·지수·등급·구름%·**달 상태**(달 떠 있음 / 달 없음 / 달 일부 떠 있음)를 한 줄로 넣었습니다. 막대 칸 툴팁에도 같은 지수가 붙습니다.

### ② 🌘 시각을 고르면 그 한 시간의 달까지 (v3.138 · 계산)
- v3.137까지는 시각을 골라도 달은 **밤 전체 비율**로 셌습니다(달이 밤 중반에 지는 밤이면 03시를 골라도 21시와 같은 달 감점).
- `nightHourCore(mi, 시각)` 이 그 한 시간과 어두운 시간이 겹치는 구간을 잡고, **그 구간 중 달이 지평선 위에 있던 비율**만큼만 달빛을 셉니다(`A.moonUpHours`). 구름·강수는 그 시각 값, **어두운 시간 길이(timeFactor)는 그 밤 전체**를 씁니다 — 밤의 길이는 시각마다 달라지지 않으니까요.
- 눌림도 그 한 시간에 그대로 — 비·눈이 오거나 구름 60% 이상인 시각은 12점입니다.
- 결과: 12/12(서울 Bortle 8) 19시 **50**(달 일부) → 20시 **62**(달 없음, 구름 17%) → 21시 **59** → 22시 **51** … 02~03시 구름 65~66%로 **12점** → 05시 **46**.

### ③ 🎯 추천 한 줄도 지수로 — 「가장 좋은 관측 시간」 (v3.138)
- 예전 「🎯 가장 맑은 관측 시간 20시 (평균 구름 0%)」는 **구름만** 보고 골랐습니다. 이제 **연속 1~3시간** 중 관측 지수 평균이 가장 높은 구간을 골라 「🎯 가장 좋은 관측 시간 **20시** · 지수 62점 · 양호 · 구름 17%」처럼 적고, 차트에서 그 칸을 밝게 표시합니다.
- 밤새 지수가 비슷하면(편차 3점 이하) 임의의 구간을 고르지 않고 「🌙 밤새 관측 지수가 비슷합니다 50~57점 · 어느 시각이든 비슷합니다」라고 적습니다.
- 예보가 없어 지수를 낼 수 없는 밤은 예전처럼 「🎯 가장 맑은 시간」으로 돌아갑니다(그때는 구름 기준임을 함께 적습니다).

### ④ 🧾 문구·여백 (v3.138)
- 차트 발치를 **두 줄**로 나눴습니다 — 값(그 밤/그 시각 구름·강수) 한 줄, 안내와 「예보 새로고침」 한 줄. 1024·1280 화면에서 안내 문구와 버튼이 **겹치던 것**(감사 도구가 잡은 유일한 새 결함)을 고쳤습니다.
- 안내 — 「막대 위 숫자 = 그 시각 구름양(%), 아래 숫자 띠 = 관측 지수, 파란 기둥 = 강수량.」 (지수를 낼 수 없는 밤에는 띠를 그리지 않고 예전 문구 그대로).
- 「오늘 밤」 카드의 시각 기준 문구도 바뀐 계산에 맞췄습니다 — 고른 시각에는 **달까지 그 시각 기준**이라는 것을 라벨(`구름(22시)`·`그 시각 값이 지수에 반영됩니다`)이 그대로 가리킵니다.
- **예보를 받아 오지 못했을 때 「확인 중…」이 남아 있던 것**을 고쳤습니다 — 이제 「예보 연결 실패」·「예보 범위 밖」으로 적습니다. 2026-12-12 Open-Meteo가 이 환경 IP의 하루 호출 한도를 넘겨 실제로 드러난 자리이고, 계속 기다리는 줄 알게 하던 문구였습니다.

### ⑤ 검증
- 신규 `tools/test_v3138.py` **53검사** — 띠 13칸 · `hourScoreAt` 재계산과 일치 · 네 단계 색 · 박명 칸 「–」(문턱 30분) · 툴팁/낭독 · **시각을 고르면 카드 점수 = 그 칸**(20·22·03·05시) · 시각 비우면 밤 지수 복귀 · 오늘 밤 = nightScore = 달력 칸 · 달 없음이 같은 구름에서 더 낮지 않음 · 발치 두 줄(겹침 0) · **예보 실패 표기(「확인 중…」 아님)·띠 미표시** · 5크기 넘침·잘림 0 · 콘솔 오류 0.
- 로컬·Vercel·GitHub Pages 각 **53/53** (예보는 Open-Meteo 하루 호출 한도를 피해 같은 모양의 스냅을 캐시에 넣고 검사 — `WX_FIX`).
- 회귀: `test_v3137`(66) · `test_v3136`(61) · `test_v3135`(35) · `test_v3134`(44) · `test_v3131`(46) · `test_v3132`(37) · `test_v3133`(32) · `test_v3130`(45) · `test_v3129`(49) · `test_v3128`(44) · `audit_v3112_devices`(59).
- `audit_v3125_full` 5크기 × 18화면 **90검사**: 새 결함 0 — **오늘 밤 화면의 발치 겹침 2건(t1024·d1280)이 사라졌고**, 남은 9건은 예전과 같은 정상 항목(게시판 시드 2 · 뉴스 요약 3줄 접힘 5 · 라이브 시야 배율 range 2)입니다.
- 스크린샷 `/workspace/screenshots/v3138/` — `p360/p390/t768/t1024/d1280-strip.png` · `p390-strip-red.png` · `p390-hero.png` · `d1280-page.png`.
- 배포 판 `sw.js` 캐시는 `2026-12-12.0`.

### 남긴 판단 / 참고
- **시각별 지수의 평균 ≠ 밤 지수**입니다(12/12: 시각별 44.8점 평균 vs 밤 50점). 밤 지수는 **그 밤 평균 구름** 하나로 세고, 시각별은 구름이 많은 시간을 12점으로 누르기 때문입니다. 서로 다른 질문(「밤 전체」 vs 「이 시각」)이라 화면에서도 섞지 않고, 시각을 고르면 **카드가 그 시각 값으로 바뀝니다**.
- 18시처럼 **절반도 어둡지 않은 시각**을 「오늘 밤」 카드에서 고르면 지수는 예전처럼 밤 전체 달 기준으로 돌아갑니다(그 시각 구름은 그대로 반영). 띠에는 「–」로 적혀 있어 서로 다른 값임을 알 수 있습니다.
- **도구 수정(사이트 결함 아님)**: `test_v3135` B7 은 시각을 비운 뒤 밤 지수를 견주도록(고른 시각은 이제 그 한 시간 값), `test_v3137` A3·A9 는 판 표기를 「이번 판 이상」으로, `test_v3132` B6·B12 · `test_v3134` C2·D2 는 날짜가 넘어가면 「오늘」 칸·예보 일수(15~16일)가 달라지므로 그에 맞게 고쳤습니다.
- **Open-Meteo 이 환경 IP의 하루 호출 한도 초과**(2026-12-12 「Daily API request limit exceeded」)로 실서버 회귀 중 예보가 필요한 검사(F1~F7·B7·명소 34곳 구름)는 돌릴 수 없었습니다. 사이트는 그때 「기상 예보를 받지 못했어요 · 맑음 기준」으로 정상 동작하며, 예보가 있는 상태의 정합은 고정 스냅으로 전부 통과했습니다.
- 실기기(iPhone) 확인은 이번에도 없습니다. 띠는 글자·색 위주라 위험은 낮지만, 홈 화면 앱에서 구름 차트를 한 번 열어 띠 숫자가 잘 읽히는지 봐 주시면 좋겠습니다.
- 게시판 시드 글 2건에 옛 이름 「별너울」이 남아 있습니다(DB 행 — 관리자 로그인 필요, 오늘 미수행).


## 2026-12-11 21시 야간 대규모 업데이트 (42.7) — 🌙 「관측 지수」를 앱 전체에 잇는다 · D-Day 카드와 관측 명소 34곳이 그 밤 점수를 말하고 · 「v3.137」

「관측 지수」는 v3.134에서 밤하늘 달력에, v3.135에서 「오늘 밤」 카드에 들어갔지만, 그 계산이 **지금 고른 관측지**에 묶여 있어 **D-Day 카드**(「쌍둥이자리 유성우 극대 D-3」)와 **관측 명소 34곳**(양평 중미산 Bortle 5, 가평 연인산 Bortle 3 …)은 점수를 말하지 못했습니다. 이번 판은 그 식을 관측지(위도·경도·Bortle)를 인자로 받는 `nightCore` 로 떼어 내, 앱 안의 모든 점수가 **한 함수·같은 네 단계(80+ 최상 · 60~79 양호 · 40~59 보통 · ~39 어려움)** 에서 나오게 했습니다. 이제 「이 일정, 그날 밤 볼 만한가」와 「오늘 밤 어디로 갈까」를 앱 안에서 끝낼 수 있습니다.

### ① 🌗 D-Day 카드 — 그 밤의 관측 지수와 근거 (v3.137 · 정보)
- 카드마다 날짜·달 아래에 **점수 줄**이 붙습니다 — `[양호] 46점 · 구름 48%`. 등급 칩은 달력 칸·「오늘 밤」 카드와 **같은 이름·같은 색**입니다.
- 근거는 그 밤을 실제로 센 값입니다 — 16일 안이면 **그 밤(어두운 시간) 평균 구름**을, 비·눈이 오거나 구름이 60% 이상이면 **비·눈 예보 / 구름 많음**을, 16일 밖이면 **예보 없음**을 적습니다. 툴팁(낭독 이름)에는 관측 지수·구름·달 22:00 밝기·달 없는 시간·Bortle 이 한 문장으로 들어갑니다.
- **자정을 넘긴 일정은 전날 밤**으로 셉니다 — 「동지 (05:50)」의 12/22 05:50은 12/21 밤이므로 12/21 밤의 점수를 씁니다(달력 칸도 17:00 → 다음 날 새벽을 그 날짜의 밤으로 셉니다). 06시 이후 낮 시간 일정은 그날 밤 그대로입니다.
- 예보가 늦게 도착하거나 관측지를 바꾸면 **점수 줄만 다시 칠합니다**(`DDay.repaint`) — 카드를 새로 그리지 않아 가로 레일의 스크롤 위치가 되돌아가지 않습니다.
- 「오늘 밤」 화면과 「천문 캘린더」의 D-Day 레일 **두 곳**이 같은 카드를 씁니다.

### ② 📍 관측 명소 34곳 — Bortle 까지 넣은 그 밤 점수 (v3.137 · 정보)
- 카드 첫 줄에 **`관측 78 · 양호`** 칩이 붙습니다. 구름만 보던 지금까지와 달리 **Bortle(광공해)·달·어두운 시간·그 밤 구름**을 함께 세므로, 구름이 같은 밤이면 **Bortle 3 가평 연인산이 Bortle 5 양평 중미산보다 높은 점수**가 됩니다(v3.137 실측 91점 vs 78점).
- 목록 위 한 줄에 **「관측 좋은 곳 N곳」**(60점 이상)을 더했습니다 — 「34곳 중 15곳이 맑음(25%↓) · 관측 좋은 곳 25곳 · 가장 맑은 곳 가평 연인산 도립공원 3%」.
- 한 카드 안에서 **구름 숫자가 둘로 갈리지 않습니다** — ☁️ 배지도 그 명소의 관측 지수가 쓴 **같은 구름값**을 그대로 씁니다(지수는 명소마다 자기 박명 경계로 셉니다). 「오늘 밤 맑은 순」 정렬도 같은 값으로 정렬됩니다.
- 예보를 받지 못하면 칩을 그리지 않고 지금처럼 광공해·거리만 보여 줍니다(34곳 계산은 예보가 도착한 뒤 한 번만).

### ③ 문구 (v3.137)
- D-Day 패널 발 — 「카드를 누르면 **그날 밤 하늘로 이동**합니다 · … · 카드의 점수는 **그 밤(17시 → 새벽)** 관측 지수 · 자료: KASI · IMO · NASA GSFC」.
- 천문 캘린더 D-Day 레일 머리 — 「카드를 누르면 그날 밤 하늘로 · **점수는 그 밤 기준**」.
- 점수 툴팁의 달 — 「달 100%**(22:00)**」로 시각을 밝혀, 카드에 적힌 자료의 「달 약 95%」(KASI 근삿값)와 다른 값이 왜 다른지 드러나게 했습니다.

### ④ 🧾 제보 수정 — 「오늘 밤」의 구름·강수·지수 수치를 한 값으로 (v3.137 · 남현님 제보 #20221 · #20226 · #20231 · #20237)
남현님: 「오늘밤에서 구름 강수량이랑 천체 관측 지수 반영된거랑 수치가 달라」. 같은 화면 안에서 같은 밤을 세 가지 숫자로 적고 있었습니다.
- **원인 ①** — 지수 근거 배지는 **시간당 최대 강수량**(`mm/시`)을, 구름 칸과 차트 발치는 **밤 합계**(`mm`)를 적었고, 강수확률을 보여 주는 문턱도 30%와 20%로 달랐습니다.
- **원인 ②** — 시각을 고르면(시각 칸·타임머신) 지수는 **그 시각 1시간**의 구름·강수로 세는데, 구름 칸과 차트 발치는 **밤 평균**을 적으면서 「관측 지수에 반영됩니다」라고 했습니다.
- **수정** — `computeNight()` 이 **어느 시간대로 셌는지**(`basisHour`)를 함께 돌려주고, 지수 근거·구름 칸·차트 알약·차트 발치 **네 곳이 모두 같은 값**(`c.cloud`·`c.rain`)을 씁니다.
  - 시각을 고르지 않으면 네 곳 모두 「밤 평균 구름 18%」, 시각을 고르면 네 곳 모두 「22시 구름 20%」 — 라벨도 `구름(밤 평균)` ↔ `구름(22시)` 로 같이 바뀝니다.
  - 강수량은 **한 가지 값(mm)** 으로만 적고(밤 합계는 `mm`, 고른 시각은 `mm/시`), 강수확률은 20% 이상이면 네 곳 모두 적습니다.
  - 「오늘 밤 플랜 복사」·인쇄에도 같은 기준을 적습니다.
- **함께 맞춘 것** — 「오늘 밤」 지수에도 달력·D-Day·명소 카드와 **같은 눌림**(비·눈이 오거나 구름 60% 이상 → 12점)을 넣었습니다. v3.136까지 구름 94%인 12/14 밤을 오늘 밤 카드는 18점, 달력 칸은 12점으로 적었습니다.
- D-Day 카드 툴팁에 「카드를 누르면 그 일정 시각 하늘로 이동하며, 그때 오늘 밤 카드는 그 시각 한 시간 기준으로 보입니다」를 적어, 카드의 그 밤 점수와 열었을 때의 시각 점수가 왜 다를 수 있는지 밝혔습니다.

### ⑤ 검증
- 신규 `tools/test_v3137.py` **66검사 통과** — 오늘 밤 수치 일치(F1~F10: 시각 없음·22:00·시각 비움에서 네 곳 구름 % 동일 · 「22시」 라벨 · 비 오는 밤 mm 세 곳 동일 · 오늘 밤 지수 = 같은 밤 지수(눌림 포함) 5밤) · D-Day 8장 점수·등급 구간(80/60/40) · 달력 칸과 같은 값 · 00~05시는 전날 밤 · 예보 있는 날 「구름 N%」= 예보 캐시 값(±1) · 범위 밖 「예보 없음」 · aria·repaint(스크롤 유지) · 명소 34곳 칩 = `nightScoreAt` 재계산 · 카드 안 구름 숫자 하나 · Bortle 을 1 낮추면 점수가 내려가지 않음(34곳) · 구름이 같은 쌍에서 Bortle 낮은 곳이 높은 점수 · 목록 한 줄 · 필터 · 예보 실패 · 5크기 넘침·겹침 0.
- 회귀: `test_v3136`(61) · `test_v3135`(35) · `test_v3134`(44) · `test_v3133`(32) · `test_v3132`(37) · `test_v3131`(46) · `test_v3130`(45) · `test_v3129`(49) · `test_v3128`(44) · `audit_v3112_devices`(59) 통과.
- 관측 명소 34곳 URL: 직접 200 **28곳** · 나머지 6곳(강화 마니산·김해천문대·영양·영천·제주별빛누리·부산)은 이 환경 IP 가 막혀 **실제 브라우저로 열어 제목까지 확인**(영양 「시설안내 < 천문대」 · 영천 「보현산 천문과학관」 · 제주 「별빛누리공원 - 제주시」 · 김해 「김해천문대」 · 강화 「강화군 마니산」). `data.js` 수정 없음.
- Supabase `pending_moderation_count()` **0/0/0** — 승인 대기 없음(공개 글 1 · 사진 1 · 댓글 0).
- 두 주소 **HTTP 200 · PARALLAX v3.137 · sw 2026-12-11.9**, 새 검사 66/66 이 **Vercel·GitHub Pages 둘 다** 통과. 회귀(실서버): `test_v3136` 61/61 · `test_v3135` 35/35 · `test_v3134` 44/44 · `test_v3131` 46/46.
- `audit_v3125_full` 5크기 × 18화면 **90검사**: 새 결함 0. 남은 9건은 예전과 같은 정상 항목(게시판 시드 2 · 뉴스 요약 3줄 접힘 5 · 라이브 시야 배율 range 2).
- 스크린샷 `/workspace/screenshots/v3137/` — `p390-dday.png` · `p390-dday-red.png` · `p390-sites-score.png` · `p390-basis.png` · `p390-hero-rain-timed.png`(12/14 22:00, 네 곳 「22시 구름 100%」) · `p360/p390/t768/t1024/d1280-today.png` · `p360/p390/t768/t1024/d1280-sites.png`.
- 배포 판 `sw.js` 캐시는 `2026-12-11.9`.

## 2026-12-11 19시 남현님 요청 세 건 (42.6) — 🎚️ 시상·투명도에 1~5 눈금을 세우고 · 📷 관측 로그에 사진을 붙이고 · 「v3.136」

남현님 요청 두 가지를 한 판에 넣었습니다.
- 「준비·기록 파트에 시상이랑 투명도는 좀 1부터 시작하는걸 명확히 표시해줘 / 수직선에」
- 「그리고 관측 로그에 사진도 넣을 수 있게」

### ① 🎚️ 시상·투명도 — 「1부터 5까지」가 화면에 보이게 (v3.136 · 인터페이스)
- 슬라이더 아래에 **1 · 2 · 3 · 4 · 5** 숫자 눈금을 세웠습니다. 눈금은 슬라이더 thumb(지름 20px)의 **중심 자리와 1px 안쪽으로 똑같이** 맞춰, 1은 왼쪽 끝, 5는 오른쪽 끝에 정확히 섭니다(`--t` 0·.25·.5·.75·1 을 thumb 이동 거리 `10px + (100% − 20px) × t` 에 얹음).
- 라벨 오른쪽에 **지금 값 「3 / 5」**을 적고, 고른 숫자는 강조색, 막대는 그 값까지 채워집니다.
- **숫자를 눌러도** 그 값으로 옮겨 갑니다(1을 눌러 1로). 키보드 ↑↓←→ 도 그대로 됩니다.
- 눈금 아래에는 **「나쁨」·「좋음」**만 작게 적어 1과 5의 뜻을 알려 줍니다(숫자와 겹치지 않게 1·5를 다시 적지 않았습니다).
- 슬라이더 모양을 직접 그려(`-webkit-slider-runnable-track`·thumb) 브라우저마다 thumb 크기가 달라 눈금이 어긋나는 일을 없앴습니다. 레드라이트에서는 강조색만 붉게 바뀌고 회색 필터는 끕니다.
- 값은 **슬라이더 조작 · 눈금 탭 · 기록 수정(`beginLogEdit`) · 수정 취소(`endLogEdit`) · 저장 뒤 초기화** 어디서든 같은 함수(`paintLogScale`)로 맞춥니다.

### ② 📷 관측 로그에 사진 (v3.136 · 저장)
- 로그 폼에 **사진 붙이기 타일**을 넣었습니다 — 한 기록에 **4장**까지(폼에 「기록당 4장」으로 적음), 미리보기(68px)와 장마다 **×** 빼기, 붙인 사진을 누르면 **크게 보기**(Esc·바깥 누르기로 닫힘).
- 붙일 때 Canvas로 **긴 변 1000px · JPEG 품질 0.78**로 줄여 Data URL로 담습니다(1200×1200 예시 사진 2장 → 125KB). 원본이 1000px보다 작으면 늘리지 않습니다.
- 저장은 이 브라우저(localStorage) 안에서만 이뤄지고 서버로 보내지 않습니다. 사진은 **기록과 같은 항목(`l.photos`)** 에 들어가, 목록 카드에 썸네일로 보이고 새로고침·앱 재실행 뒤에도 남습니다.
- **수정**을 열면 그 기록의 사진이 그대로 올라오고 더하고 뺄 수 있으며, 저장하면 기록은 1건 그대로 사진만 바뀝니다. **취소**하면 폼의 사진도 비웁니다.
- **옛 기록 호환** — `photos` 칸이 없던 기록은 그대로 열리고(썸네일 0), 수정해 사진을 더할 수도 있습니다. JSON 가져오기도 사진을 함께 읽습니다.
- 가이드 7단계(「기록을 남기세요」)와 사용 설명서 「준비 · 기록」 카드에 **사진도 붙일 수 있다**는 것과 「이 기기에만 저장」을 적었습니다.
- **저장 공간이 모자랄 때**(`QuotaExceededError`)는 조용히 실패하지 않고 「이 기기의 저장 공간이 가득 찼습니다. 사진을 줄이거나 예전 기록을 지운 뒤 다시 저장해 주세요.」라고 알려 주며, 쓰던 사진은 지우지 않습니다.

### ③ 검증
- 신규 `tools/test_v3136.py` **61검사 통과** — 눈금 5개가 thumb 자리와 일치(±1px) · 「3 / 5」·강조·막대 채움 · 키보드/눈금 탭 · 수정·취소 동기화 · 레드라이트 · 사진 2장 붙임(1000px·JPEG) · 4장 제한 · 크게 보기(Esc·바깥) · 저장한 시상·투명도가 폼 값 그대로 · 저장 뒤 목록·새로고침 유지 · 수정에서 유지/추가/삭제 · 취소 초기화 · 사진 없던 기록 호환 · 용량 초과 안내 · 작은 사진은 확대하지 않음 · 360·390·768·1024·1280 넘침·겹침 0.
- 회귀: `test_v3135`(35) · `test_v3134`(44) · `test_v3133`(32) · `audit_v3112_devices`(59) 통과.
- 배포 판 `sw.js` 캐시는 `2026-12-11.8`.

### 남긴 판단 / 참고
- 사진은 **이 기기에만** 저장합니다(공유 게시판 「내가 찍은 하늘」과 달리 서버에 올리지 않습니다). localStorage가 5MB 남짓이라 4장×수십 건이면 찰 수 있어, 장수를 4장으로 두고 용량 초과를 안내합니다. 내보내기 JSON에도 사진이 함께 들어가 파일이 커집니다.
- 사진을 줄이는 일은 붙이는 순간 한 번만 합니다(저장할 때 다시 줄이지 않음). HEIC는 브라우저가 읽을 수 있을 때만 변환됩니다.
- 시상·투명도 눈금은 **장식이 아니라 조작**입니다 — 숫자를 누르면 그 값으로 갑니다. 낭독기에는 `aria-valuetext="3 / 5"`로 읽힙니다.
- 실기기(iPhone) 확인은 이번에도 없습니다. 특히 iOS Safari의 thumb 모양·사진 선택기 동작은 한 번 열어 보시면 좋겠습니다.
## 2026-12-11 17시 야간 대규모 업데이트 (42.5) — 🌘 관측 지수가 「달이 밤 중 떠 있던 시간」을 세도록 · 달빛 반만, 어두운 만큼만 · 오늘 밤 카드에도 달력과 같은 네 단계 칩 · 「v3.135」

17시 회차입니다. 지난 회차에 남겨 둔 숙제 — **「달이 진 뒤의 어두운 시간 길이는 아직 세지 않습니다(25%가 21:53에 지는 밤과 03:00에 지는 밤이 같은 25%)」** — 를 고쳤습니다. 관측 지수의 달 항목이 **22:00 한 시각의 달 밝기**만 보던 것을, 그 밤(어두운 시간) 중 **달이 지평선 위에 있던 비율**만큼만 세도록 바꿨습니다. 달력 칸·「오늘 밤」 카드·「🌑 가장 어두운 밤」·주말 추천이 모두 같은 식을 씁니다.

### ① 🌘 달빛은 「밤 중 달이 떠 있던 시간」만큼만 (v3.135 · 계산)
- `astro.js` 에 `moonUpHours(lat, lon, 박명 시작, 박명 끝)` 을 넣었습니다 — 5분 표본으로 달 고도를 보고 지평선을 가로지르는 칸은 두 표본 사이를 직선으로 메워 ±1분 안쪽으로 셉니다.
- `observingScore(달 밝기, Bortle, 어두운 시간, 구름, 강수, **달 없는 시간**)` — 마지막 인자(달 없는 시간)로 `달빛 = 달 밝기 × (1 − 달 없는 시간 / 어두운 시간)` 을 씁니다. 인자를 주지 않으면 예전처럼 밤새 달이 떠 있다고 봅니다(다른 호출부와 호환).
- 결과 (서울 Bortle 8 · 2026-12):
  - **12/7~10 달이 밤새 지는 밤** — 달 21%→2% 로 달라져도 지수가 **모두 75점**(맑은 삭밤 한계)으로 같습니다. 예전에는 74·75·75·75 였지만, 달이 없으면 밝기가 얼마든 상관없다는 것이 화면에 드러납니다.
  - **12/1 47%·00:36 월출** — 어두운 11시간 9분 중 5시간 45분만 달이 떠 있어 **55 → 67점**.
  - **12/12 11%·19:52 월몰** — 밤의 1시간만 달이 떠 있어 8시간 넘게 달이 없습니다(예전에는 11% 달이 밤새 있는 셈).
  - **12/23 보름** — 밤새 떠 있어 달 없는 시간 0 → 지수 5점(구름 많음).
- 달력 칸 툴팁·낭독 문구에 **「달 없는 시간 5시간 45분」**(반만 떠 있는 밤) · **「달이 밤새 떠 있음」**(보름)을 적고, 밤새 달이 없는 밤은 달 문구가 이미 「이 밤 달 없음」이라 덧붙이지 않습니다.

### ② 🌡️ 오늘 밤 카드에도 달력과 같은 네 단계 칩 (v3.135 · 디자인)
- 「오늘 밤 관측 지수」 라벨 옆에 **최상·양호·보통·어려움** 칩을 붙였습니다 — 달력 칸과 **같은 이름·같은 색**(80+ 최상 · 60~79 양호 · 40~59 보통 · ~39 어려움). 점수 고리 색은 예전 3단계 그대로 두어 색이 두 가지 일을 하지 않게 했습니다.
- 「달 6%」 근거 배지에 마우스를 올리면 **왜 달빛 감점이 없는지**를 한 줄로 알려 줍니다 — 「달 6%지만 어두운 시간에는 달이 떠 있지 않아 달빛 감점이 없습니다」 · 「달 47% · 어두운 11시간 중 5시간 45분은 달이 없어, 달이 떠 있던 시간만큼만 달빛을 셉니다」.
- 「오늘 밤」의 **「달 없는 시간」 줄과 지수가 이제 같은 계산**입니다(v3.132까지는 화면의 달 없는 시간과 지수가 서로 다른 방법으로 달을 세고 있었습니다).

### ③ 문구 (v3.135)
- 달력 힌트 — 「달 밝기(22:00)·달이 떠 있는 시간」 → **「달 밝기·달이 떠 있던 시간·관측지 Bortle·어두운 시간」**. 이제 실제 계산과 같은 말입니다.
- 천문 캘린더 소개 — 「한 달의 달 밝기와 일정」 → **「한 달의 관측 지수와 일정」**.
- 마이페이지 — 소개와 로그인 카드가 **같은 설명을 두 번** 하던 것을 카드 쪽 한 문장으로 줄였습니다(「글·댓글·사진을 남기거나 즐겨찾기를 계정에 저장하려면 로그인이 필요합니다. 나머지 기능은 로그인 없이 그대로 씁니다.」).
- 전천 지도 — 지도 위 힌트에 **천정·지평선**을 합치고, 아래 문단은 한 줄로(「…별·행성·달을 누르면 그 자리의 실시간 고도·방위·출몰 시각이 열립니다」).

### ④ 검증
- 신규 `tools/test_v3135.py` **35검사 통과** — 달이 밤새 없는 밤 지수 동일(75) · 12/1 손검산(달×비율) ±1 · 12/1 < 12/7 · 12/12 「달 없는 시간」 문구 · 12/23 「달이 밤새 떠 있음」 · 불변식 0 ≤ 달 없는 시간 ≤ 어두운 시간 · 「오늘 밤」 지수 = `observingScore(…, moonlessH)` 정확히 일치 · 네 단계 칩(이름·색·구간 80/60/40) · 레드라이트 · 문구 4종 · 5크기 넘침·겹침 0.
- 회귀(로컬): `test_v3134`(44) · `test_v3133`(32) · `test_v3132`(37) · `test_v3131`(46) · `test_v3130`(45) · `test_v3129`(49) · `test_v3128`(44) · `audit_v3112_devices`(59) 모두 통과.
- 도구 수정(사이트 결함 아님): 판·캐시 고정 검사를 「이번 판 이상」으로 완화(`test_v3134` A1·A2 · `test_v3133` A1·A2) · 손검산에 달이 떠 있던 비율 반영(`test_v3134` C1 · `test_v3132` B13) · 12/1 기대값 55 → 67(`test_v3132` B8) · darkPlan 은 30일을 8분 간격으로 훑어 박명·달 시간이 몇 분 달라 ±1점 허용(`test_v3134` C2 · `test_v3132` B12).
- 배포 판 `sw.js` 캐시는 `2026-12-11.7`.

### 남긴 판단 / 참고
- 달빛은 **달이 떠 있던 시간 비율**로 선형으로 셉니다(지평선에 낮게 뜬 달이 더 어둡다는 것까지는 넣지 않았습니다). 달 위상은 하룻밤에 1~2%만 변해 22:00 값 하나로 충분합니다.
- 달이 뜨고 지는 시각은 **10분/5분 표본**이라 ±1분 안쪽 오차가 있고, 「오늘 밤」 카드의 월출·월몰(2분 표본)과 1분쯤 다를 수 있습니다.
- `darkPlan`(30일)은 성능을 위해 8분 간격 스캔이라 달력과 **±1점** 차이가 날 수 있습니다(예전에는 달을 한 값으로만 봐서 드러나지 않았습니다).
- 지수 눈금은 그대로입니다 — 서울 Bortle 8에서 맑은 삭밤이 75점이 한계.

## 2026-12-11 저녁 남현님 요청 두 건 (42.4) — 🌈 v3.134 밤하늘 달력은 「어두운 밤」 대신 그 밤의 관측 지수를 네 단계 색으로 · 라이브뷰·전천 지도는 낮도 밤하늘 그대로 · 「v3.134」

남현님 요청 두 가지를 한 판에 넣었습니다.
- 「천문 일정표에 어두운 하늘인지를 표시하지 말고 관측 지수가 어느정도인지 색을 달리하여 표시해줘」
- 「그냥 낮이랑 구분하지 말아줘」

### ① 🌙 밤하늘 달력 — 「어두운 밤」 한 가지 칠 → 그 밤의 관측 지수 네 단계 (v3.134)
- 칸마다 **그 밤의 관측 지수(0~100)** 를 계산해 배경색을 네 단계로 나눴습니다 — **최상 80+ · 양호 60~79 · 보통 40~59 · 어려움 ~39**.
- 계산은 「오늘 밤」 카드·「🌑 가장 어두운 밤」·주말 추천과 **같은 식**(`A.observingScore`)입니다. 재료도 같습니다 — 그 밤의 달 밝기(22:00) · 관측지 Bortle 광공해 · 그 밤의 어두운 시간(천문 박명~새벽, 여름은 항해·시민 박명으로 물러섬) ·
  **앞으로 16일(Open-Meteo 예보 범위)은 그 밤의 구름양·강수확률·강수량까지**.
- 비·눈이 오거나 구름이 60% 이상인 밤은 `darkPlan` 과 똑같이 **12점으로 눌러** 「어려움」이 되게 했습니다(사실상 관측 불가).
- 예보가 없거나 범위 밖(과거 달·먼 달)은 **맑은 하늘을 가정**한 달빛·고도 기준이고, 칸 설명(aria·툴팁)에 「맑은 하늘 가정」인지 「구름 N%」인지 적습니다.
- 칸 생김새 — 위 줄 왼쪽에 **날짜**, 오른쪽에 **점수**(단계 색). 아래에 달 그림·% (22:00에 달이 없으면 ↓·↑·없음). 천문 일정은 오른쪽 위 점에서 **칸 왼쪽 세로 띠**로 옮겨 점수 자리를 비웠습니다.
- 요약 한 줄 — 「관측 좋은 날(60점 이상) 10일 · 최고 지수 12/7 75점 · 천문 일정 7개 — 쌍둥이자리 유성우 극대 · 구름·강수 예보 반영 16일」.
  「80점 이상」이 아니라 **60점(양호 경계)** 으로 세는 이유는 아래 「남긴 판단」에 적었습니다.
- 범례 — `80+ 최상 · 60~79 양호 · 40~59 보통 · ~39 어려움` + 천문 일정·오늘. 힌트에는 **지금 관측지에서 낼 수 있는 최고 점수**(서울 Bortle 8 → 75점)를 함께 적어 점수의 눈금을 알 수 있게 했습니다.
- `OneulBam.skyCal(month)` 검증값도 새 구조로 — `score` · `tier` · `tierName` · `wx`(예보 반영 여부) · `darkH`(그 밤 어두운 시간)를 돌려주고, 예전 `dark`(어두운 밤)는 없앴습니다.
- 달력 화면을 열 때 그 달에 예보 범위가 걸치면 **한 번만** 범위 예보를 받아 오고(`ensureSkyCalWx`), 도착하면 달력을 다시 그립니다. 관측지를 바꾸면 Bortle·좌표가 바뀌므로 전체 렌더에서 칸도 다시 계산합니다.

### ② 🌇 라이브뷰·전천 지도 — 낮에도 밤하늘 팔레트 그대로 (v3.134)
- 라이브뷰에서 **낮 하늘 밝기 전환(`dayF`)을 통째로 걷어 냈습니다.** 하늘 그라데이션·지평선 아래 땅 베일·별 밝기·지평선 아래 별 감쇠(`underFade`)·은하수·별자리 그림·이름표 판·격자가 **낮에도 밤과 똑같이** 그려집니다.
  (v3.124~v3.133 의 낮 전용 코드 — `DAY_SKY`·`groundTones()`·`drawGroundBase()`·낮 halo·지평선 아래 이름표 숨김·별자리 선 40% 따로 그리기 — 를 모두 걷어 냈고, 쓰이지 않게 된 색 도구 6개도 함께 지웠습니다.)
- 전천 지도도 **낮 하늘 막(veil)을 덮지 않습니다.** 밤 원판 색 그대로이고, 태양 원·「태양 15°」 이름표와 시각 옆 「· 낮」 표기는 그대로 남습니다.
- 「지금은 낮입니다」 안내도 그대로 — 다만 화면이 이제 밤하늘처럼 보이므로 문구를 **「화면은 밤하늘 기준이라 별이 보이지만, 실제 낮 하늘에서는 잘 보이지 않습니다」** 로 다듬었습니다.
- 레드라이트는 밤 기준 팔레트를 그대로 씁니다.

### ③ 검증
- 신규 `tools/test_v3134.py` **44검사 통과** — 달력 계산 일치(예보 밖 손검산 ±1점 · 예보일 `darkPlan` 과 **차이 0** · 흐림·비 12점 눌림) · 네 단계 색·점수 배지·범례·힌트 · Bortle 3에서 93점·「최상」 · 360·390·768·1024·1280 넘침/글자 겹침/칸 밖 0(칸 40×54 · 44×54 · 91×68px) · 일정 띠와 날짜 1px 겹침 0 · 레드라이트 네 단계 · 라이브뷰·전천 지도 낮=밤.
- `tools/test_v3133.py` 는 **새 기준(낮=밤)** 으로 다시 썼습니다(**32검사**) — 하늘 바탕색 10% 분위수가 낮 `[11,24,53]` / 밤 `[11,23,52]`(채널 차 ≤ 1), 전천 지도 빈 하늘 p25 13.5 / 13.6 · 어두운 10% 10.2 / 10.2 · 낮 막 0개 · 「· 낮」·태양 유지.
- `tools/test_v3124.py`(**42검사**)의 낮 검사도 새 기준으로 정리 — 낮 땅 휘도 4.1(밤과 같음) · 낮에도 이름표 판 8~11개 그대로 · 「낮에는 지평선 아래 이름표를 숨긴다」·「낮 halo」 검사 제거.
- `tools/test_v3131.py`(**46검사**) · `tools/test_v3132.py`(**37검사**) 의 달력 검사도 관측 지수 기준으로 정리했습니다(어두운 밤 → 점수·단계·요약 문구, 「어두운 밤 11일」 → 「관측 좋은 날(60점 이상) 10일 · 최고 지수 12/7 75점」).
- 회귀: `test_v3128`(44) · `audit_v3112_devices`(59) 모두 통과.

### 남긴 판단 / 참고
- **눈금은 절대 0~100** 입니다(「오늘 밤」 카드의 80+ 「최고의 밤」·65+ 「아주 좋은 밤」과 같은 자). 그래서 도시 관측지(서울 Bortle 8)에서는 **맑은 삭밤이 75점이 한계**라 「최상」이 좀처럼 나오지 않습니다 — 힌트에 그 사실을 적었고, 관측지를 Bortle 3으로 바꾸면 같은 12월에도 93점·「최상」 칸이 나옵니다(검사 B12).
- 요약의 「관측 좋은 날」을 **80점 이상이 아니라 60점(양호) 이상**으로 센 이유도 같습니다. 80점 기준이면 서울에서는 매달 0일이 되어 요약이 늘 비어 보입니다.
- 예보가 없는 날은 **맑은 하늘 가정** 값(예: 12/31 57점)이고, 「가장 어두운 밤」 선택은 그런 날을 10% 눌러(×0.9) 예보가 확인된 밤을 먼저 고릅니다. 그래서 **예보가 있는 16일은 달력과 선택이 정확히 같은 점수**, 예보 밖은 달력이 3~5점 높게 보입니다(의도).
- 달력 칸 높이는 360px 40×54px · 390px 44×54px · 1280px 68px — 점수 배지가 날짜와 겹치지 않도록 **위 줄을 양끝 정렬**로 바꿨습니다.
- 배포 판 `sw.js` 캐시는 `2026-12-11.6` — 새 캐시 이름이라 첫 방문에서 코어 파일을 한 번 다시 받습니다.

## 2026-12-11 16시 현장 제보 (42.3) — 🌇 v3.133 낮 라이브뷰 하늘·지평선 아래를 한 단계 어둡고 투명하게 · 전천 지도 낮 원판을 짙은 청색으로 · 「v3.133」

남현님이 아이폰 라이브 화면을 두 장 보내 주었습니다(15:37 `IMG_2867` · 15:38 `IMG_2868`). 하나는 "지표면 아래가 너무 불투명해", 다른 하나는 "낮 밝기가 너무 이상해", 이어 "하늘도 더 어둡게 해줘". 세 가지가 같은 뿌리였습니다 — **v3.124 에서 낮 하늘을 하늘색으로 이어 붙이면서 하늘·땅·성도 낮 막이 함께 밝아져, 별과 별자리 선과 이름표가 배경에 묻혔습니다.**

### ① 지평선 아래 땅 베일 — 0.50/0.64 → 0.17/0.27 (v3.133)
- 낮에 천체 위에 덮는 땅 베일이 **위 0.50 · 아래 0.64** 라, 지평선 아래로 내려간 별·별자리 선이 거의 지워졌습니다(제보 사진에서 지평선 아래는 빈 판).
- 낮에는 **0.17(지평선 쪽) → 0.27(발밑)**, 해 질 무렵에는 0.12 → 0.18 로 낮춰 땅과 하늘 구분은 남기고 천체는 비치게 했습니다.
- 지평선 아래 별의 감쇠(`underFade`)도 낮에 **0.06**(사실상 0) → **0.24** 로 올렸습니다. 지평선 아래로 내려간 **별자리 선**은 v3.124 부터 아예 그리지 않았는데, 이제 **같은 색 40% 진하기**로 한 번 더 그립니다(땅 베일이 그 위를 한 번 덮어 은은해집니다). 지평선을 가로지르는 선분은 전처럼 자연스럽게 이어집니다.
- 결과 — 낮 15:37 지평선 아래 **밝은 화소 0개 → 115개**(밤 1,019개), 가운데 밝기 72 → 57. 땅은 여전히 고르고 밤하늘처럼 보이지 않습니다.

### ② 낮 하늘을 한 단계 깊은 남색으로 — DAY_SKY 한 곳에서 (v3.133)
- 낮 하늘 세 정지점이 라이브 하늘 그라디언트와 지평선 아래 땅빛에 **따로 적혀** 있었습니다(한쪽만 고치면 경계가 갈라짐). 이제 `DAY_SKY`(`#102c4f` · `#2a5078` · `#5f7e99`) 하나에서 둘 다 파생됩니다.
- 색: 상단 `#123a72`→`#102c4f` · 가운데 `#3f6f9c`→`#2a5078` · 아래 `#7d95a8`→`#5f7e99`. 낮 하늘 휘도 **61.8/77.5/97.2 → 46.4/57.4/71.4** (약 25% 어두움), 밤 하늘(31.3/24.3/13.8)보다는 확실히 밝아 낮 느낌은 남습니다.
- 레드라이트 낮 색은 그대로입니다(밤 시력 보호 우선).

### ③ 전천 지도 낮 원판 — 희뿌연 하늘색 → 짙은 청색 (v3.133)
- 해가 지평선 위일 때 원판에 덮는 낮 막이 `rgba(120,163,214, 0.84)` 라, 원판이 희부연 하늘색으로 차올라 흰 별·회색 별자리 이름이 배경에 묻혔습니다.
- `rgba(28,58,100, 0.70)` + `rgba(4,12,26, 0.10)` 로 바꿔 원판 색 **102,138,182 → 25,46,78**(휘도 132.3 → 43.4). 카드의 어두운 남색과 어우러지고 별·별자리 선·이름표 대비가 살아납니다. 밤 원판(13,19,28)과는 휘도 25 차이로 낮이 구별되고, 태양·「· 낮」 안내는 그대로입니다.

### ④ 검증 (신규 `tools/test_v3133.py` 38검사)
- 라이브 낮: 하늘 위/가운데/아래 휘도 46.1/59.7/67.7 (상한 50·65·82) · 아래−위 21.6(낮 느낌) · 지평선 위아래 채널 차 20 이하 · 땅 휘도 61.9 · 지평선 아래 밝은 화소 115 · p50 57.
- 라이브 밤: 하늘 31.3/24.3/13.8 · 땅 휘도 6.1 · 아래 밝은 화소 1,019 — **밤 화면은 한 값도 바뀌지 않았습니다**.
- 전천 지도: 낮 원판 25,46,78(휘도 43.4) · 밤 원판 18.2 · 낮/밤 차 25.2 · 별·원 42개 · 레드라이트 낮 원판 99,36,24(붉은 계열).
- 레이아웃: 360·390·1280 전천 지도 낮 — 넘침 0 · 원판 266/293/412px · 콘솔 오류 0.
- 회귀: `test_v3124`(42검사) · `test_v3132`(35) · `test_v3128`(44) · `audit_v3112_devices`(59) 모두 통과.
- 두 주소 HTTP 200 · `v3.133` · sw `2026-12-11.5` · 공지 맨 위 v3.133.
- 스크린샷 `/workspace/screenshots/v3133/` — `v3133-live-day1537-390x844.png` · `v3133-live-night2200-390x844.png` · `v3133-skymap-day1538-390x844.png` · `v3133-skymap-night2200-390x844.png` · `v3133-skymap-red-day1538-390x844.png`. 비교용 이전 판 `live-day1537-before.png` · `skymap-day1538-before.png`.

### 남긴 판단 / 참고
- 검사 두 개의 **바닥값을 낮췄습니다**(`test_v3124` B3 휘도 70→50 · B5 p50 60→45). 검사의 뜻은 "낮 땅이 새까맣지 않다(밤은 4)"이고, 하늘을 어둡게 해 달라는 요청으로 땅도 함께 어두워졌으므로 기준값만 새 화면에 맞췄습니다. A7 도 "낮에는 지평선 아래 선을 그리지 않음" → "40% 진하기로 따로 그림"으로 바꿨습니다.
- `test_v3128` D5 는 다이얼 1.45바퀴가 **시작 시각에 따라 05시대**에 떨어져 해 뜨기 전이 되면 실패했습니다(실서버 v3.132 에서도 같은 실패 → 이번 판과 무관). 그날 **12:00** 으로 맞춰 낮 화면을 검사하도록 도구만 고쳤습니다.
- 낮 하늘은 "밤과 똑같지 않게"를 지키려 상단을 밤(#0d1c3e)보다 밝게 두었습니다. 더 어둡게/더 밝게 원하시면 `DAY_SKY` 세 값만 바꾸면 하늘·땅·전천 지도가 함께 따라갑니다.
- 지평선 아래 **고도 격자**는 v3.124 대로 낮에는 그리지 않습니다(땅을 가로지르는 회색 세로줄 방지).

## 2026-12-11 낮 12시 점검 (42.2) — 🌗 v3.132 밤하늘 달력은 「달이 진 밤」을 달이 뜬 밤으로 보여 주고 있었습니다 · 12/14 유성우 밤도 어두운 밤으로 · 「v3.132」

낮 12시 정기 점검 회차입니다. 03시에 넣은 **🌙 밤하늘 달력**을 실제 밤과 맞춰 보다 **달 밝기(%)만 보고 「어두운 밤」을 정하고 있다**는 것을 발견했습니다. 12월 1일~14일은 22:00에 달이 이미 지평선 아래인데도(초하룻달은 22:00 무렵 지고, 보름 전후는 22:00에 떠 있음) 달력은 47%·36%·25%처럼 **달이 떠 있는 밤으로 보여 주었고**, 자료에 「달 없음 · 가는 달 21:52 월몰」로 적힌 **12/14 쌍둥이자리 유성우 극대 밤도 어두운 밤으로 칠해지지 않았습니다.**

### ① 🌙 달이 진 밤은 % 대신 시각으로 (v3.132)
- 칸마다 그 밤 **17:00~06:00의 달 고도를 10분 간격으로** 재서, 22:00에 달이 지평선 아래면 % 대신 **↓21:53(달이 진 시각)·↑00:36(뜨는 시각, 자정을 넘으면 「다음 날」)·없음(밤새 달 없음)** 을 적습니다. 달 그림은 그때 흐리게 보여 달이 보이지 않는 밤임을 알 수 있게 했습니다.
- 12월: 1~3일 ↑00:36·↑01:41·↑02:44(47~27%지만 22시엔 달 없음) · 4~6일 ↑03:47·↑04:50·↑05:53 · 7~8일 없음 · 9~14일 ↓17:02~↓21:53 · 15일부터는 33%~100% 그대로.
- 날짜를 눌러 그 밤으로 가는 동작, ‹ › 달 넘기기, 레드라이트는 그대로입니다.

### ② 어두운 밤의 기준을 "달빛이 없는 밤"으로
- 어두운 밤 = **달 20% 이하이거나, 22시~4시에 달이 한 번도 뜨지 않는 밤**. 12월은 10일 → **11일**이 되었고, **12/14 쌍둥이자리 유성우 밤이 처음으로 어두운 밤에 들어갔습니다**(21:53에 지고 밤새 달이 없음).
- 반대로 12/1(47%·00:36 월출)·12/28(74%·22:22 월출)처럼 **달이 늦게 떠서 밤의 절반이 밝은 밤은 어두운 밤이 아닙니다**. 범례·힌트에 이 기준을 적었습니다.
- 칸을 읽어 주는 문구도 함께 — 「12월 14일 월요일 · 달 25% · 21:53에 짐 · 일정: 쌍둥이자리 유성우 극대」.

### ③ 검증 (신규 `tools/test_v3132.py` 35검사)
- 달 자리: 12/14 ↓21:53 · 12/9(삭) ↓17:02 · 12/11 ↓18:52 · 12/7~8 없음 · 12/1 ↑00:36 · 12/28 ↑22:22 · 12/15 33% · 12/23 100% · 2027-01-04 ↑05:47이 「오늘 밤」의 월출(2분 표본)과 일치.
- 불변식: **%가 적힌 13칸은 모두 달이 떠 있고 20% 초과**, 시각이 적힌 18칸은 모두 22:00에 달이 없음 · 어두운 밤 11칸 = 요약 「어두운 밤 11일」.
- 레이아웃: 360·390에서 칸 넘침 0 · 시각 글자 잘림 0 · 1280에서 격자 660px · 레드라이트 달 채움·오늘 테두리 정상.
- 회귀: `test_v3131`(판·캐시·달력 구조) · `test_v3130` · `test_v3129` · `audit_v3112_devices` · `sweep_v399_live` · `audit_v3125_full`(9건은 이전 회차와 같은 게시판 시드 2 · 뉴스 5 · 라이브 시야 배율 2).
- 두 주소 HTTP 200 · `v3.132` · sw `2026-12-11.4` · 공지 104회 맨 위 v3.132.
- 관측 명소 34곳 URL: **34곳 모두 열림** — 이 환경 IP에서는 영양·영천·제주별빛누리·강화 마니산이 방화벽 오류(404·errorDeny)이고 김해천문대가 시간 초과였지만, 별도 브라우저로 직접 열어 **영양(시설안내)·영천(보현산 천문과학관)·제주(별빛누리공원)·강화(강화군 마니산)·김해(김해천문대) 모두 정상 제목으로 열리는 것을 확인**했습니다. 주소 수정 없음.
- 계산 교차 확인: 같은 날 제주별빛누리공원 첫 화면 값(일출 07:27 · 일몰 17:26 · 월출 09:19 · 월몰 19:07)과 우리 계산(07:28 · 17:26 · 09:20 · 19:08)이 **1분 안에 일치**.
- Supabase `pending_moderation_count()` **0/0/0**.

### 남긴 판단 / 참고
- 달력의 ↑ 시각은 **그 밤 다음 날 새벽**입니다(밤은 그날 저녁에 시작). 자료의 「사분의자리 유성우 · 새벽 4:50 월출」은 1/4 **아침**(= 1/3 밤)이라 달력의 1/4 칸(1/5 새벽 05:47)과 하루 어긋나 보이지만 둘 다 맞습니다.
- 10분 표본이라 시각은 ±5분 안팎이고, 「오늘 밤」 카드(2분 표본)와 1~2분 다를 수 있습니다.
- 달력에는 달 밝기만 적고 **달이 진 뒤의 어두운 시간**은 아직 세지 않습니다(달 25%가 21:53에 지는 밤과 03:00에 지는 밤이 같은 25%). 필요하면 다음 회차에 「달 없는 시간」으로 넓힐 수 있습니다.
- 도구 수정(사이트 결함 아님): `tools/audit_v3125_full.py` 가 인자 없이 부르면 화면 목록이 **0검사**로 끝나던 것(빈 문자열이 목록에 걸림) — 태그 목록을 넘기지 않으면 전체를 검사하도록 고쳤습니다.

## 2026-12-11 03시 야간 대규모 업데이트 (42.1) — 🌙 v3.131 밤하늘 달력(한 달 달 밝기·일정·날짜를 눌러 그 밤으로) · 폰 기능 찾기의 키보드 대응 · 퀴즈·달력 문구 · 「v3.131」

03시 회차입니다. 「천문 캘린더」는 그동안 **목록과 D-Day 카드뿐**이라 한 달을 통째로 보려면 날짜를 하나씩 짚어야 했습니다. 이번 판의 중심인 **🌙 밤하늘 달력**으로 한 달의 달 밝기와 일정을 한 장에서 보고, 날짜를 눌러 그 밤으로 바로 갈 수 있게 했습니다. 폰에서 기능 찾기 칸을 누르면 키보드가 결과를 가리던 문제도 고쳤습니다.

### ① 🌙 밤하늘 달력 — 새 기능 (v3.131)
- 「천문 캘린더」 맨 위에 **한 달 달력**을 넣었습니다. 날마다 **그날 밤 10시(22:00)의 달 밝기를 달 그림과 %** 로 적고, **천문 일정이 있는 날은 금색 점**을 찍습니다. 요일 줄은 일~토, 오늘은 금색 테두리입니다.
- **달 20% 이하인 날은 「어두운 밤」** 으로 옅게 칠합니다 — 은하수·성운을 보기 좋은 날이 한눈에 들어옵니다. 달력 위 한 줄에 **「어두운 밤 10일 · 가장 어두운 밤 12/8~9 0% · 천문 일정 7개 — 쌍둥이자리 유성우 극대」** 처럼 그 달의 형편을 적습니다.
- **날짜를 누르면 그날 밤 22:00 기준으로 「오늘 밤」 화면**이 열립니다(위경도·지역은 그대로). D-Day 카드와 같은 `setViewDate` 를 씁니다.
- **‹ › 로 앞뒤 달**, 「이번 달」로 한 번에 돌아옵니다. 달력 범위는 일정 자료가 있는 첫 달(2026-11)부터 마지막 달(2029-01 개기월식)까지이고, 끝에서는 버튼이 잠깁니다.
- 달 밝기는 그 밤의 실제 위상 계산(`astro.js moonPhase`)으로, 12월은 삭 12/8~9 0% · 보름 12/23~24 100%로 자료의 일정과 맞습니다.
- 구현: `index.html` `#skyCalPanel` + `app.js` `renderSkyCal()` · `initSkyCal()` · 검증용 `OneulBam.skyCal(month)`. 달력은 브라우저 안에서만 계산합니다(서버 호출 없음).

### ② 폰에서 ☰ 더보기 기능 찾기 — 키보드가 결과를 가리지 않게 (v3.131)
- 폰에서 검색 칸을 누르면 키보드가 올라와 결과를 덮어, 첫 결과를 보려면 시트를 다시 밀어야 했습니다(v3.130에서 실기기 확인 전으로 남겨 둔 부분).
- 이제 **키보드가 올라오면 시트가 화면 위쪽에 붙고**, 결과는 **키보드 위까지만** 보입니다. `visualViewport` 로 지금 보이는 높이를 재서 `--kb` 를 넣고, 키보드가 내려가면 원래 하단 시트로 돌아옵니다.
- 결과를 누르면 **키보드가 내려간 뒤** 화면이 바뀌고, 메뉴를 닫으면 검색어·키보드 상태가 함께 지워집니다.

### ③ 문구 (v3.131)
- 기능 찾기 「퀴즈」 설명 **「하늘 퀴즈 8문제」 → 「5~100문제 · 온라인 랭킹」**(퀴즈는 5·10·20·50·100문제를 고르고 기본 10문제입니다).
- 기능 찾기 「관측 일정」 → **「관측 일정 · 밤하늘 달력」**, 찾는 말에 **달 밝기·어두운 밤·보름달·삭·망·월별**을 넣어 「달력」·「어두운 밤」으로도 찾힙니다.
- 조작 사전에 **「📅 천문 캘린더」 2항목**(날짜 누르기 · 달 넘기기)을 넣고 머리표를 **「라이브 15 · 지도 6 · 달력 2 · 공통 9」** 로 맞췄습니다.
- 캘린더 머리 안내에 밤하늘 달력 한 줄을 넣었습니다.

### ④ 다듬기 (v3.131)
- 달력 칸은 폰에서 40~44px, 700px 이상에서는 격자를 **660px로 묶고** 칸을 68px로 키워 넓은 화면에서 가로로 늘어나 보이지 않게 했습니다. 달 그림은 폰 17~20px, 넓은 화면 24px.
- 달력 위 요약은 **가장 어두운 날이 이어지면 「12/8~9」처럼 범위로** 적습니다(하루만 적으면 일정의 「12/9 삭」과 어긋나 보이던 것).
- 레드라이트에서 어두운 밤 칸·오늘 테두리·일정 점·달 채움을 모두 붉은 계열로 맞췄습니다.

### ✅ 검증
- 신규 `tools/test_v3131.py` — 로컬·Vercel·Pages에서 **45검사**.
  - 달력: 12월 31일·1일 요일 정렬·앞 빈칸 2칸 / 삭 12/8~9 0%·보름 12/23~24 100% / 어두운 밤 10칸 = 요약 10일 / 일정 점 6칸 = 자료 6곳(일정 7개) / 오늘 칸 하나 / ‹ › 이동·끝 달 잠김·「이번 달」 / 날짜를 누르면 `#today` 22:00 / 레드라이트 / 데스크톱 격자 660px.
  - 기능 찾기: 키보드 없을 때 하단 시트 · 키보드(보이는 높이 480)일 때 시트 top 8·아래 끝 290·결과 끝 271 · 결과를 누르면 닫힘 · 「달력」·「어두운 밤」 검색 · 퀴즈 문구.
  - 넘침 0·콘솔 오류 0 — 360·390·768·1024·1280 × 캘린더(일정 34·D-Day 8 회귀).
- 회귀(실서버): `test_v3130` · `test_v3129` · `test_v3128` · `test_v3126` · `audit_v3112_devices` · `sweep_v399_live` · `audit_v3125_full`.
- 두 주소 HTTP 200 · `v3.131` · sw `2026-12-11.3`.
- 관측 명소 34곳 URL · Supabase `pending_moderation_count()`.

### 남긴 판단 / 참고
- 달력의 달 밝기는 **그 밤 22:00**(날짜를 눌렀을 때 열리는 시각) 기준입니다. 「오늘 밤」의 14일 띠는 23:00 기준이라 숫자가 1%p 정도 다를 수 있습니다.
- 일정 자료에는 2028-12-31 개기월식이 **2029-01-01(KST)** 로 들어 있어, 달력의 마지막 달이 2029-01입니다.
- 폰 키보드 대응은 헤드리스에서 `visualViewport.height` 를 줄여(844→480) 확인했습니다. 실제 아이폰 사파리·홈 화면 앱에서 한 번 더 봐 주시면 좋겠습니다.

## 2026-12-11 02시 야간 대규모 업데이트 (42.0) — 🔎 v3.130 기능 찾기(☰ 더보기 맨 위) · 공지사항 요점의 내부 제보 번호 정리 · 조작 사전 문구 2건 · 「v3.130」

02시 회차입니다. 「기능이 너무 많아 어디 있는지 모르겠다」는 말에 답하는 **🔎 기능 찾기**를 더보기 맨 위에 넣고, 지난 회차에 만든 공지사항에 남아 있던 **내부 제보 번호**를 걷어 냈습니다. 조작 사전에서 지금 동작과 달라진 설명 2건도 고쳤습니다.

### ① 🔎 기능 찾기 — 새 기능 (v3.130)
- **☰ 더보기 맨 위 한 칸**에 낱말을 넣으면, 화면 19개와 화면 안의 자주 찾는 기능, 바로 실행하는 것까지 찾아 줍니다. 결과를 누르면 그 화면으로 이동합니다.
- 찾는 말은 **이름 · 설명 · 동의어**를 함께 봅니다 — 「날씨」→오늘 밤, 「명소」→관측 명소 34곳, 「ISS」→위성 통과, 「사진」→NASA 자료관·내가 찍은 하늘, 「레드」→레드라이트 모드.
- **바로 실행** 항목(우주 쿠키 · AI 도우미 · 레드라이트 · 앱 설치 · 플랜 공유 · 피드백)은 그 자리에서 열립니다. 「퀴즈」는 도감의 퀴즈 탭까지 열어 줍니다.
- 찾는 동안에는 **목차를 접고 결과만** 보여 주고(한 번에 최대 7개), 결과가 없으면 **사용 설명서로 가는 길**을 함께 적습니다. ↑↓·Enter로도 고를 수 있습니다.
- 칸은 더보기 안을 스크롤해도 **위에 붙어** 있고(sticky), 메뉴를 닫으면 검색어가 지워져 다음에 열면 목차가 그대로 보입니다.

### ② 공지사항 요점 — 내부 제보 번호·첨부 이름 정리 (v3.130)
- 카드 요점에 `(관리자 제보 #19371)` · `(#18266, #18271)` · `(#18514, IMG_2803)` 같은 **작업용 꼬리표가 그대로 보이던 것**을 `tools/make_notices.py`에서 걷어 냅니다 — 괄호째 지우고, 괄호 밖에 남은 번호·파일 이름도 지웁니다.
- 이미 만들어진 카드도 다시 만들어 **요점 5건**이 깨끗해졌습니다. `개발자(관리자) 모드` → `개발자 모드`처럼 괄호 안 역할 표기도 함께 정리했습니다.
- 이제 README에 내부 번호를 적어도 **공개 화면에는 나가지 않습니다**.

### ③ 조작 사전 — 지금 동작과 달라진 설명 2건 (v3.130)
- 라이브 「지금 볼 수 있는 것」 설명의 오타 **「곱라」→「골라」**.
- 전천 지도의 「밤새 시각 이동」은 v3.128에서 다이얼이 **하루 24시간**이 된 뒤로 맞지 않았습니다 → **「시각 다이얼 = 하루 24시간」**(0시~24시를 한 바퀴, 자정을 넘기면 날짜도 함께)으로 고쳤습니다.

### ④ 디자인 다듬기 — 공지사항 카드 · 버튼 (v3.130)
- 「자세히 (n)」 · 「접기」가 밋밋한 글자에서 **알약 버튼**으로 바뀌었습니다. 열린 카드는 테두리를 밝히고, 카드 간격과 제목 자간을 조금 조였습니다.
- 사용 설명서 「더보기 주요 기능」 위에 **기능 찾기 안내 한 줄**을 넣었습니다(왼쪽 강조선).

### ✅ 검증
- 신규 `tools/test_v3130.py` **45검사** — **로컬 45/45 · Vercel 45/45 · GitHub Pages 45/45**.
  - 기능 찾기: 「구름」→오늘 밤·관측 명소 / 「명소」→`#sites` / 「퀴즈」+Enter→도감 퀴즈 탭 / 없는 말→설명서 길 / 「날씨」·「ISS」·「사진」·「레드」 동의어 / 360·390·768·1024·1280에서 결과가 화면 안·넘침 0·목차 접힘.
  - 공지사항: 카드 **102장**(자료와 동일) · 맨 위 v3.130·「최신」 · 요점에 `#19xxx`·`IMG_`·사용자 이름 **0건** · 펼침·검색 회귀.
- 회귀(실서버 Vercel): `test_v3129` **49/49** · `test_v3128` **44/44** · `test_v3126` **82/82** · `audit_v3112_devices` **59/59** · `sweep_v399_live` 모바일 **41/41** · 데스크톱 **39/39**.
  - 도구 수정(사이트 결함 아님): 판·캐시 번호를 박아 두던 `test_v3128` A3 · `test_v3129` A1/A2/A3/F2/F8b를 「이번 판 이상」 검사로 완화했습니다.
- 전 화면 감사(`audit_v3125_full`): 360·390·768·1024·1280 × **18화면 = 90검사** — 새 결함 0. 남은 9건은 게시판 시드 글 2줄 말줄임 2 · 뉴스 2줄 말줄임 5 · 라이브 「시야 배율」 range 높이 6px 2로 **이전 회차와 같은 정상 항목**입니다.
- 두 주소 **HTTP 200 · PARALLAX v3.130 · sw 2026-12-11.2**(Vercel · GitHub Pages 둘 다 45/45).
- **관측 명소 34곳 URL**: 정상 **29** · 이 실행 환경에서 막힌 **3**(영양·영천 404 · 제주별빛누리) · 확인 불가 **2**(강화 마니산·김해천문대) — `data.js` 수정 없음.
- **Supabase `pending_moderation_count()` 0/0/0** — 승인 대기 글·댓글·사진 없음.
- 스크린샷 `/workspace/screenshots/v3130/` — `p390-more-find.png` · `d1280-more-find.png` · `p360-more-find.png` · `p390-more-find-red.png` · `p390-find-empty.png` · `p390-notices.png` · `d1280-notices.png` · `p390-notices-search.png` · `p390-manual-tip.png`.

### 남긴 판단 / 참고
- 기능 찾기는 목록(`sitefind.js`의 `F`)이 원본입니다. 화면이나 기능이 늘면 **한 줄만 추가**하면 검색에 잡힙니다.
- 찾기는 브라우저 안에서만 계산합니다 — 서버 호출도, 검색어 전송도 없습니다.
- 공지사항 요점은 여전히 README의 `###` 소제목이 원본입니다. 문구를 다듬고 싶으면 README를 고치고 `tools/make_notices.py` → `build.py` 순서로 다시 돌리면 됩니다.

## 2026-12-11 00시 야간 대규모 업데이트 (41.9) — 📢 v3.129 공지사항 · 업데이트 기록 창(100회 전부 버전별) · 라이브 하늘 「지금 볼 수 있는 것」 원터치 · 넓은 화면의 빈 검은 도크 판 · 「v3.129」

00시 회차입니다. 남현님이 밤에 보낸 요청 — **「공지사항 창을 만들어서 지금껏 버전 업데이트 된거 버전별로 정리해줘」**(`#19444`) — 을 이번 판의 중심에 두고, 12-10 밤에 이어 라이브 하늘에서 바로 쓸 수 있는 입문 기능 하나를 더했습니다.

### ① 📢 공지사항 · 업데이트 기록 (새 화면 · v3.129)
- 사이트가 처음 열린 **2026-11-26부터 오늘까지 100번의 업데이트**를 **버전별 카드**로 정리했습니다. 최신이 맨 위, 최신 카드에 **「최신」 배지**.
- 자료는 `README.md`의 업데이트 절에서 **자동으로 만듭니다**(`tools/make_notices.py` → `data-notices.js`). 판이 늘면 문서만 고쳐도 창이 함께 늘어납니다 — 손으로 목록을 두 번 적지 않습니다.
- 카드 한 장 = **버전 · 날짜 · 한 줄 제목 · 그 판에서 바뀐 것(최대 4줄)**. 접힌 카드는 요점 2줄만 보이고, 카드를 누르면 펼쳐집니다(한 번에 하나만 열립니다).
- **검색**(버전·날짜·낱말)과 **거르개 4개** — 전체 · 최근 7일 · v3.100 이후 · 초기(11월).
- 들어가는 길 — 폰 `☰ 더보기 → 배움 · 소식 → 공지사항 · 업데이트 기록`, 데스크톱 왼쪽 레일 「공지사항」, 주소 `#notices`(=`#changelog`·`#updates`), 사용 설명서의 「더보기 주요 기능」 줄.
- 레드라이트 모드에서도 배지·테두리가 붉은 계열로 바뀝니다.

### ② 라이브 하늘 「지금 볼 수 있는 것」 — 새 기능 (v3.129)
- 밖에 나가 폰을 든 사람의 첫 질문은 “무엇을 보지?”입니다. 라이브 하늘의 **⚙ 조작** 맨 위에, **지금 이 시각·이 자리에서 지평선 위에 있는 대상**을 **쉬운 것부터**(달 → 유성우 → 행성 → 성운·성단 → 밝은 별) 최대 **4개** 칩으로 보여 줍니다.
- 칩에는 그 천체의 **방위·고도**(예: 「🪐 목성 동 26°」)가 지금 화면과 **같은 계산**으로 붙고, 유성우는 방위 대신 **「극대 D-3」**을 적습니다(복사점은 보는 자리가 아니기 때문).
- 칩을 누르면 **그 방향으로 시선이 돌고 찾기 안내(화살표·남은 각도)가 켜집니다.** 폰에서는 조작 시트가 그때 접혀 하늘이 가려지지 않습니다.
- 시각을 바꾸면(🕒 시각 · 다이얼 · 재생) 같은 규칙으로 다시 고릅니다. 재생 중에는 2초에 한 번.
- 낮에는 목록 대신 **「지금은 낮이라 별이 보이지 않습니다 — 🕒 시각에서 밤으로 바꾸면 여기에 볼 것이 나옵니다」**.
- 달이 밝은 밤(밝기 60% 이상·고도 10° 이상)에는 성운·성단을 1개로 줄이고 「달이 밝아 성운·성단은 흐려요」라고 적습니다.

### ③ 넓은 화면의 라이브 하늘 — 빈 검은 판 (v3.129 · 디자인)
- 1151px 이상에서 라이브 무대가 16:9로 작게 남고, 그 아래 시간 도크가 **남는 높이를 다 먹어 빈 검은 판**처럼 보이던 것을 고쳤습니다. 이제 무대가 오른쪽 조작 열 높이를 따라 커지고(최대 72vh) 도크는 제 높이만 씁니다(1280×800에서 576×324 → 576×544, 도크 430 → 131px).
- 1150px 이하 데스크톱은 한 줄 배치라 **16:9 그대로**입니다(1024×768에서 670×377).

### ④ 문구 (v3.129)
- 라이브 하늘 도움말을 **65자**로 줄였습니다 — 「드래그하거나 북·동·남·서·천정 버튼으로 돌려 보세요. 센서는 보안 연결에서만 동작합니다(iOS는 권한 허용 필요).」
- 사용 설명서 조작 사전에 **「🔭 지금 볼 수 있는 것」** 항목을 넣고 「라이브 14」를 **「라이브 15」**로 맞췄습니다.

### ✅ 검증
- 신규 `tools/test_v3129.py` **49검사** — **로컬 49/49 · Vercel 49/49 · GitHub Pages 49/49**.
  - 라이브: 칩 4개의 방위·고도를 화면과 **같은 시각**으로 따로 계산해 **±0° 일치**, 종류별 문턱(달 5°·유성우 20°·행성 8°·성운·성단 15°), 순서(달 → 유성우 → 행성 → 성운·성단), 누르면 `state.follow`·찾기 안내·시트 접힘, 낮 13:00 → 「낮」 안내·칩 0.
  - 공지사항: 카드 **101장**, 맨 위 v3.129·「최신」, 펼침 4줄·한 번에 하나, 검색 「관측 명소」 5건 모두 포함, 거르개 「v3.100 이후」 29건 전부 v3.1xx, 레드라이트 테두리 `rgba(255,138,92,.45)`, 360·390·768·1280 넘침 0·콘솔 오류 0, 레일·더보기 진입, 자료에 사용자 이름 0.
- 회귀(실서버 Vercel): `test_v3128` **44/44** · `test_v3126` **82/82** · `test_v3125` **20/20** · `audit_v3112_devices` **59/59** · `sweep_v399_live` 모바일 **41/41** · 데스크톱 **39/39**. 로컬: `test_v3127` **47/47**.
  - 도구 수정(사이트 결함 아님): 판 번호·캐시 날짜를 박아 두던 `test_v3126` A2 · `test_v3127` A2 · `test_v3128` A2/A3을 「이번 판 이상 + 형식」 검사로 바꿨습니다. `audit_v3125_full` 의 화면 목록에 `notices` 를 넣었습니다(17 → 18화면).
- 전 화면 감사(`audit_v3125_full`): 360·390·768·1024·1280 × **18화면 = 90검사** — 새 결함 0. 남은 9건은 게시판 시드 글 2줄 말줄임 2 · 뉴스 2줄 말줄임 5 · 라이브 「시야 배율」 range 높이 6px 2로 **이전 회차와 같은 정상 항목**입니다.
- 두 주소 **HTTP 200 · PARALLAX v3.129 · sw 2026-12-11.1**(Vercel · GitHub Pages).
- **관측 명소 34곳 URL**: 정상 **28** · 브라우저 확인 정상 **1**(부산 청소년수련원) · 이 실행 환경에서 막힌 **3**(영양·영천 404 · 제주별빛누리) · 확인 불가 **2**(강화 마산·김해) — 12-10 점검과 같은 결과, `data.js` 수정 없음.
- **Supabase `pending_moderation_count()` 0/0/0** — 승인 대기 글·댓글·사진 없음.
- 스크린샷 `/workspace/screenshots/v3129/` — `deploy-p390-notices.png` · `deploy-p390-notices-open.png` · `deploy-d1280-notices.png` · `deploy-d1280-notices-open.png` · `deploy-p390-live-best.png` · `deploy-d1280-live-best.png` · `p390-notices-search.png` · `p390-notices-red.png` · `p360-live-best-sheet.png` · `d1280-live-stage.png`.

### 남긴 판단 / 참고
- 공지사항의 요점은 README의 `###` 소제목을 그대로 씁니다. **검증·참고·문구**처럼 사용자에게 의미가 적은 절은 빼고, 「발견·수정 ①」 같은 머리표와 제보 번호는 걷어 냅니다. README에 없는 판(v3.9·v3.10~3.60 등)은 **회차 번호(업데이트 n)**로 남깁니다 — 기록에 있는 것만 적고 없는 판을 지어내지 않습니다.
- 초기(버전 표기가 없던 11-26~11-29) 30여 회차는 「초기」로 표시합니다.

## 2026-12-10 22시 야간 대규모 업데이트 (41.8) — 🔭 v3.128 관측 명소 「오늘 밤 구름」·「오늘 밤 맑은 순」 · 전천 지도 시간 다이얼 24시간(한 바퀴 넘겨 계속·날짜 표시) · 재생이 일출·다음 날까지 · Bortle 표 접기 · 「v3.128」

22시 회차입니다. 남현님이 밤에 보낸 제보 두 건 — **「지도 창에서 다이얼 한바퀴 돌면 끝나는게 불편해」**(`#19371`)·**「다음날까지 시뮬레이션 돌아가게 해줘」**(`#19375`) — 을 고치고, 명소를 고를 때 광공해·거리만 보이던 자리에 **그 밤의 구름**을 붙였습니다.

### ① 관측 명소 「오늘 밤 구름」 — 새 기능 (v3.128)
- 명소를 고를 때 실제로 발목을 잡는 것은 광공해보다 **구름**입니다. 그런데 카드에는 Bortle·해발·거리만 있어, 떠나기 전에 날씨를 다른 앱에서 따로 봐야 했습니다.
- 관측 명소 34곳의 **같은 밤(18–06시) 평균 구름양**을 카드마다 배지로 붙였습니다 — **「☁️ 9% · 맑음」·「☁️ 58% · 구름 많음」**. 색은 25·50·85% 문턱(청록 → 하늘 → 노랑 → 회색)이고, 마우스를 올리면 그 밤 평균과 출처(Open-Meteo)가 뜹니다.
- 목록 위 한 줄에 그 밤의 형편을 적습니다 — **「☁️ 오늘 밤 18–06시 구름 — 보이는 34곳 중 13곳이 맑음(25% 이하) · 가장 맑은 곳 가평 연인산 도립공원 1%」**. 거르개(Bortle·권역·예약 없이)를 바꾸면 **보이는 목록 기준**으로 다시 셉니다.
- **「오늘 밤 맑은 순」** 정렬을 넣었습니다(`#btnSortWx`). 예보가 없는 곳은 뒤로 보내고, 같으면 가까운 곳 순입니다. 「가까운 순」과는 하나만 켜집니다.
- **호출은 한 번**입니다. 34곳을 따로 부르면 같은 순간에 34개 요청이 나가므로, Open-Meteo 가 쉼표로 이어 보낸 좌표를 같은 순서의 배열로 돌려주는 성질을 써서 **한 번의 요청**(`SkyWeather.fetchMany`)으로 받습니다. 변수도 `cloud_cover` 하나만 받습니다.
- **명소 화면을 열 때만** 받습니다(첫 화면에서 미리 받지 않음). 받은 값은 3시간 동안 기기에 남아, 같은 날 다시 열면 요청하지 않습니다.
- 예보를 받지 못하면 **배지를 만들지 않고** 「구름 예보를 받지 못했습니다 — 광공해와 거리만으로 보여 줍니다」만 적고, 맑은 순 정렬은 잠깁니다. 거리(예: **42km**)는 이제 정렬과 관계없이 늘 보입니다.

### ② 전천 지도 시간 다이얼 = 24시간, 한 바퀴를 넘겨 계속 (남현님 제보 `#19371`)
- 예전 다이얼은 **「한 바퀴 = 한 밤」(일몰~일출)** 이라 끝까지 돌리면 그 밤에서 멈췄습니다. 게다가 시뮬레이션이 아닐 때는 다이얼이 **일몰 자리**에 있어, 시계가 23:10인데 다이얼은 16:59를 가리키는 어긋남도 있었습니다.
- 이제 **한 바퀴 = 24시간**(0~1435분, 1분 단위)이고, **자정을 넘겨 계속 돌리면 날짜가 함께 넘어가며** 다음 날·그다음 날로 이어집니다. 다이얼 값은 늘 지금 보고 있는 시각과 같습니다.
- 다이얼 아래 눈금은 **0시 · 24시**로 바뀌고 가운데에 **그 하늘의 날짜**(「12월 11일 (금)」)를 적습니다(0~11시는 앞선 저녁에서 시작한 밤이라 그 밤 날짜로 표시).

### ③ 재생이 일출·날짜를 넘어 다음 날까지 (남현님 제보 `#19375`)
- 예전에는 전천 지도에서 ▶를 누르면 **일출에서 멈췄습니다**(라이브 화면에서만 날짜를 넘겼습니다). 이제 **어느 화면에서 재생을 시작해도** 밤 → 새벽 → 낮 → 다음 날 밤으로 이어지고, 날짜 입력칸도 함께 넘어갑니다.
- ▶를 누를 때 **보던 시각**에서 시작합니다(예전에는 늘 일몰 직후에서 시작해, 낮에 눌러도 해 진 뒤부터 돌았습니다).
- **낮에는 성도가 밤하늘 그대로였습니다**(13시인데 별이 총총). 해가 −6° 위일 때는 성도 위에 **낮 하늘 막**을 덮고 **태양을 그 자리에 그립니다**(「태양 29°」). 박명에는 막이 옅고, 아래 안내에 「· 낮」이 붙습니다.

### ④ 「일몰부터」 = 실제 일몰 (v3.128)
- 밤 창은 타임랩스가 해 지는 장면부터 보이도록 일몰 15분 전부터 잡혀 있어, 이 칩을 누르면 **일몰 15분 전**으로 갔습니다. 이제 말 그대로 **일몰 시각**입니다(17:14 → 17:14).

### ⑤ Bortle 등급 표 접기 · 문구 (v3.128)
- 명소 화면 맨 위의 Bortle 등급 표(9칸, 모바일 984px)가 목록을 두세 화면 아래로 밀어내고 있었습니다 → **「등급 표 보기」로 접었다 펼 수 있게** 했습니다(모바일은 접힌 채로 시작, 데스크톱은 펼친 채로 시작).
- Bortle 1·2등급 이름 **「완전한 암천」·「전형적 암천」 → 「완전한 암흑 하늘」·「전형적인 암흑 하늘」**(「암천」은 쓰지 않는 말이었습니다).
- 명소 머리 설명과 「최종 확인일」 안내가 같은 주의를 두 번 적고 있어 한 줄로 합치고, 정렬 버튼을 **「가까운 순」·「오늘 밤 맑은 순」** 두 칩으로 묶었습니다.

### ⑥ 다듬기 (v3.128)
- 안내문 읽기 폭을 66자로 제한(넓은 화면에서 한 줄이 너무 길던 것), 명소 카드 숫자에 고정폭 숫자(`tabular-nums`), 카드에 마우스를 올리면 테두리만 살짝 밝아지는 마감.

### ✅ 검증
- 신규 `tools/test_v3128.py` — **로컬 44/44 · 실서버 Vercel 44/44 · GitHub Pages 44/44**(A 판·캐시 6 · B 명소 구름 12 · C Bortle 표 5 · D 다이얼·재생 9 · E 레이아웃·레드 12).
  - 배지 값은 **Open-Meteo 원본의 18~06시 평균과 ±1% 안**(표본 3곳), 등급 색은 25/50/85% 문턱과 일치, 34곳 요청은 **정확히 1회**.
  - 다이얼은 **실제로 1.45바퀴 드래그**해 12/10 23:33 → 12/12 12:35로 이어지는 것을 확인했고, 재생은 일몰(17:37)에서 32초(30분/초) 만에 **09:36(다음 날 낮)** 까지 계속 도는 것을 확인했습니다.
- 회귀(실서버 Vercel): `test_v3127` **47/47** · `test_v3126` **82/82** · `test_v3125` **20/20** · `audit_v3112_devices` **59/59** · `sweep_v399_live` 모바일 **41/41** · 데스크톱 **39/39**.
- 회귀(로컬): `test_v3124` **41/41** · `test_v3127` 47/47 · `test_v3126` 82/82 · `test_v3125` 20/20.
  - `test_v3124` E1(데스크톱 낮 지평선)이 한 열만 재서 31(문턱 30)로 흔들리던 것을 **5개 열 중앙값**(16)으로 고쳤습니다 — 사이트 결함이 아니라 측정 방식 문제였습니다.
  - `test_v3107` E(눈금 표기)는 v3.128에서 눈금 의미가 바뀌어 **「0시~24시 · 날짜」와 「일몰부터 = 카드 일몰」** 검사로 바꿨습니다.
- 전 화면 감사(`audit_v3125_full`, 실서버 5크기 × 17화면 = 85검사): 콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0 · NaN 0. 남은 「잘린 글자」는 게시판·뉴스의 **2줄 말줄임(의도)** 4건과 라이브 「시야 배율」 range 높이 6px 2건뿐입니다.
- 두 주소 **HTTP 200 · PARALLAX v3.128 · sw 2026-12-10.8**(Vercel · GitHub Pages).
- **관측 명소 34곳 URL**: 200 정상 **29곳** · 이 실행 환경에서 막힌 **5곳**(강화 마니산 200이지만 `errorDeny.jsp` · 영양 404 · 영천 404 · 김해 시간 초과 · 부산 청소년 연결 끊김) — 12-10 낮·저녁 점검과 같은 결과, `data.js` 수정 없음.
- **Supabase `pending_moderation_count()` 0/0/0** — 승인 대기 글·댓글·사진 없음.
- 스크린샷 `/workspace/screenshots/v3128/` — `p390-sites-tools.png` · `p390-sites-cards.png` · `p390-sites-red.png` · `d1280-sites-tools.png` · `d1280-sites-cards.png` · `p390-skymap-day.png` · `p390-skymap-play-next-day.png` · `p390-skymap-dock.png` · `d1280-skymap-dock.png`.

### 남긴 판단 / 참고
- **Open-Meteo 호출 한도**: 이번 검증 중 같은 IP에서 시간당 한도(5,000)를 다 써 **429**를 받았고, 그때 화면은 배지 없이 「예보를 받지 못했습니다」로 내려앉았습니다(설계대로). 실제 방문자는 하루 몇 번만 부르지만, 학교처럼 같은 IP를 쓰는 곳이 많으면 한도에 닿을 수 있어 **명소 화면을 열 때만 · 구름 변수 하나만** 받도록 줄였습니다.
- 예보는 **그 밤 18–06시 평균**입니다(밤 창은 앱의 다른 화면과 같은 규칙). 명소가 제주·강원에 걸쳐 있어도 시각 차는 20분 안쪽입니다.
- **구름은 확률이 아니라 예보값**이고, 광공해(Bortle)·거리·예약 여부와 함께 봐야 합니다. 맑은 순 정렬은 그중 하나의 기준일 뿐이라고 카드 툴팁에 적었습니다.
- 낮 성도의 **낮 하늘 막**은 「성도는 밤하늘 그림」이라는 성격을 유지하면서 “지금은 별을 볼 수 없다”만 알리는 정도로 두었습니다(별을 지우지는 않음).
- 실기기(iPhone) 확인은 이번에도 없습니다. 다이얼 회전·재생은 터치에서도 같은 포인터 경로를 쓰지만, 홈 화면 앱에서 전천 지도 다이얼을 한 번 돌려 봐 주시면 좋겠습니다.
- **Gaia ID 조회가 이 시각 실패**합니다(`/api/gaia` 200이지만 별 0개, ESA DR4 응답). `deep.js`는 이번 판에서 건드리지 않았고, `test_v3107`의 A2·B1·B2가 이 때문에 실패합니다 — 상류(ESA/VizieR) 상태 문제로 보입니다.

## 2026-12-10 20시 야간 대규모 업데이트 (41.7) — 🌙 v3.127 떠다니는 쿠키가 화면 제목을 가리던 것 · 실험실 「별 점상 노출」 노출 미리보기(별이 늘어나는 그림) · 뉴스 상세 번역·같은 곳의 다른 소식 · 「v3.127」

20시 회차입니다. v3.125·v3.126이 「다음 회차 후보」로 남긴 **떠다니는 쿠키가 히어로 제목 글자를 가리는 순간**을 고치고, v3.126이 「다음 회차 후보」로 남긴 **뉴스 카드/상세 가독성·편의성**을 손봤으며, 실험실에 **노출 미리보기**라는 새 실질 기능을 넣었습니다.

### ① 떠다니는 우주 쿠키가 화면 머리 제목을 가리던 것 (v3.127)
- v3.126까지 쿠키는 **버튼·입력칸만** 피했습니다(`cfBlocks`). 그래서 첫 화면 제목 「대한민국 어디서든, 오늘 밤 하늘을 10초 만에.」 위를 천천히 지나며 **글자를 40px 원으로 덮는 순간**이 있었습니다(12-04 이후 「설계된 움직임」으로 남겨 둔 자리).
- 화면의 **머리 제목**(`h1` · `.section-head h2` — 화면마다 하나)에 쿠키가 **12% 넘게 걸치면 거의 투명**(`opacity .06`, 0.1초 페이드)해져 글자를 가리지 않습니다. 제목 띠 안에서 **가로로만 흐르면 오래 투명한 채 머물** 수 있어, 닿은 지 **0.4초가 지나면 위/아래 가까운 쪽으로 속도만 비켜** 갑니다(자리를 툭 옮기지 않아 떨림이 없습니다).
- **위치를 강제로 밀어내는(벽) 방식은 실측으로 접었습니다** — 제목이 화면 폭을 거의 다 써서 위/아래 띠로 갇히고, 그 띠에 몰린 버튼·입력칸 위에서 계속 흐려진 채(12초 동안 이동 31px · 흐림 100%) 「멈춘 쿠키」처럼 보였습니다. 카드 제목·문단까지 모두 투명 처리하면 30초 중 대부분이 투명(390px 실험실 62/100프레임)이라 그것도 접었습니다.
- 확인: **390·1280px × 오늘 밤·뉴스·실험실**에서 20초씩 재어 **덮인(면적 25% 이상) 프레임 0 · 가장 긴 투명 구간 1.4초**(30초 측정, `test_v3127` B1~B4). 이동 거리는 30초에 460~744px로 v3.126과 같습니다. 버튼 위에서는 예전처럼 흐려지고(`opacity .42`) 아래 버튼이 눌립니다(B5). 모션 최소화에서는 제자리에 머물며 그때도 제목을 가리지 않습니다.

### ② 실험실 「별 점상 노출」 → 노출 미리보기 (v3.127 · 새 기능)
- 계산값(화소)만으로는 「5.1화소가 실제로 얼마나 늘어난 것인지」 감이 오지 않습니다. **같은 식**(15″×cosδ ÷ 화소당 화소각)으로 구한 이동량을 **별 궤적 그림**으로 그립니다.
- 슬라이더(0.5~60초)와 빠른 선택 **NPF · 500 법칙 · 2배 · 30초**로 노출을 바꾸면 별의 꼬리 길이가 즉시 바뀝니다. 화면은 **1화소 = 3px 확대 크롭**이고, 왼쪽 아래에 「20화소」 자를 그려 크기를 가늠할 수 있게 했습니다. 별은 적경 방향(모두 같은 방향)으로 흐르고, 밝은 별일수록 꼬리가 또렷합니다.
- 읽기 문구는 세 단계 — **2화소 이하 「점으로 찍혀요」·2~6화소 「조금 늘어나요(확대하면 타원)」·6화소 이상 「줄기가 보여요」** 와 「NPF 권장 7.1초 · 500 법칙 5.8초」를 함께 적습니다.
- 카메라 값을 바꾸면(자동 상태) 미리보기 노출도 **NPF 권장값을 따라갑니다**(24mm 7.0초 → 200mm 1.0초). 슬라이더·칩을 직접 고르면 그 뒤로는 고른 값을 유지합니다.
- 레드라이트 모드에서는 캔버스도 **붉은 빛**으로 다시 그립니다(`#btnRed` 클릭 시 재계산).
- 확인: NPF·500 법칙·픽셀 피치·화소각이 **공식과 0.15 이내**, 2·7·30초의 「늘어난 화소」가 식과 **0.25화소 이내**, 360·768·1280px에서 가로 넘침 0·카드 안·별 2,300점 이상 그려짐, 레드라이트 평균 RGB `r169 g96 b77`(`test_v3127` C0~C7).

### ③ 우주 뉴스 상세 — 바로 번역/원문 + 「같은 곳의 다른 소식」 (v3.127)
- **번역은 목록 카드에만** 있었습니다. 상세 창을 열면 영어 요약만 보이고, 번역하려면 창을 닫고 카드의 🌐 번역을 눌러야 했습니다 → 상세 창 버튼 줄에 **🌐 번역 / 🌐 원문 보기**를 넣었습니다(번역이 끝나면 창이 그대로 한국어로 바뀝니다).
- 상세 창 아래에 **「Spaceflight News의 다른 소식」 3건**(같은 사이트)을 붙여, 창을 닫고 목록을 다시 뒤지지 않고 이어 읽을 수 있게 했습니다. 누르면 그 기사로 바뀝니다.
- **`fmtDate` 를 그대로 써서** 목록과 상세의 시간 표기가 어긋나지 않습니다. 한국어로 정리한 소식(`a.ko`)에는 번역 버튼을 달지 않습니다(이미 한국어).
- 확인(실서버 390px): 상세 창 넘침 0(`05`·body 모두) · `🌐 번역` 버튼 있음 · 「같은 곳의 다른 소식」 1건 이상 · 누르면 제목이 바뀜 · 번역 API 를 가로채 기계 번역을 흉내 내면 제목이 한국어로 바뀌고 버튼이 「🌐 원문 보기」로 바뀜(`test_v3127` D1~D6, 외부 번역 호출 없음).

### 문구·안내
- 실험실 머리 설명에 「「별 점상 노출」에서는 노출을 바꿔 가며 **별이 얼마나 늘어나는지 그림**으로 볼 수 있습니다.」를 더했습니다.
- 설명서(#manual) 「촬영 · 광학 계산기」 줄에 「노출 미리보기」를 넣었습니다.

### ✅ 검증
- 신규 `tools/test_v3127.py` — **로컬 47/47** · 실서버 Vercel·GitHub Pages 각 47/47(A 판·파일 8 · B 쿠키 제목 12 · C 미리보기 10 · D 뉴스 6 · 폭 3).
- 회귀(로컬): `test_v3126` · `test_v3125` · `test_v3124` · `test_v3123` · `audit_v3112_devices` · `sweep_widths`.
- 배포: 두 주소 `https://parallax-kr.vercel.app` · `https://lucasorange0302.github.io/parallax/` **HTTP 200 · PARALLAX v3.127 · sw 2026-12-10.7**.
- 데이터: 관측 명소 34곳 URL 재점검 · Supabase `pending_moderation_count()` 0/0/0.
- 스크린샷 `/workspace/screenshots/v3127/` — `p390-cookie-today.png` · `d1280-cookie-today.png` · `p390-lab-preview.png` · `t768-lab-preview.png` · `d1280-lab-preview.png`(미리보기 7초·30초) · `p390-news-detail.png`.

### 남긴 판단 / 참고
- 쿠키는 **머리 제목에서만** 거의 투명해집니다(위 ①). 카드 제목·문단은 예전처럼 지나가고, 버튼 위에서는 흐려집니다.
- NPF·500 법칙과 「2화소 = 점」 기준은 서로 다른 경험값이라, 고화소 스마트폰(2.4µm)에서는 NPF 7.1초에서도 5.1화소가 됩니다. 미리보기는 **계산값을 그대로** 보여 주고 두 공식을 함께 적어, 어느 쪽을 쓸지 사용자가 고르게 했습니다(문구로 「2픽셀 이하면 점」이라 단정하지 않음).
- 노출 미리보기의 별자리는 **고정 씨앗**의 합성 별밭입니다(같은 설정이면 같은 그림).
- **실기기(iPhone) 확인은 이번에도 없습니다.** 바뀐 곳은 쿠키 이동·캔버스 1장·모달 버튼이라 위험은 낮지만, 홈 화면 앱에서 실험실 「별 점상 노출」의 미리보기와 쿠키 움직임을 한 번 봐 주시면 좋겠습니다.

## 2026-12-10 19시 야간 대규모 업데이트 (41.6) — 🚀 v3.126 지도 재생 중 시간 칩이 속도 다이얼과 겹치던 것 · 도감 「관측 쉬운 순」 장비 배지 · 데스크톱 레일 「준비 · 기록」 · HUD 칩 뒤 이름표 · 「v3.126」

남현님 직접 제보 2건 — **「전천 지도 재생하면 시뮬레이션 글자와 지금·속도 다이얼이 겹친다」**(스크린샷 `IMG_2846`)와 **「도감의 쉬운순 정렬은 뭐가 쉬운지 모르겠어 → 사용자 편의성을 높여줘」** — 을 v3.125 위에서 고치고, v3.125가 다음 회차 후보로 남긴 두 가지(데스크톱 레일 「준비 · 기록」·라이브 HUD 칩과 이름표 겹침)를 함께 넣은 판입니다.

### 수정 ① 전천 지도 재생 중 「17:58 · 시뮬레이션」이 「지금」·속도 다이얼을 밀어내던 것 (v3.126)
- 원인은 **시계 글자 하나에 「· 시뮬레이션」을 이어 붙인 것**이었습니다. `17:58`(34px)이 `17:58 · 시뮬레이션`(112px)이 되면서 78px가 늘었고, 402px(아이폰 16 Pro)에서는 그만큼 밀린 「지금」 칩(right 349)이 속도 다이얼(left 309) **밑으로 40px 들어갔습니다**. 390px 이하에서만 두 줄로 접는 규칙(`max-width: 400px`)이 있어 360·390px는 괜찮았지만, **400~430px 구간이 그대로 뚫려 있었습니다.**
- 고침: 시계는 `17:58`만 쓰고 **「시뮬레이션」은 옆의 작은 꼬리표(`.tm-sim`)로 분리**했습니다(역재생이면 주황 「역재생」). 좁은 화면에서는 **시계 → 빠른 칩(◀/▶ · 일몰부터 · 지금) 두 줄**로 항상 쌓고, 430px 이하에서는 속도 다이얼을 50px로 줄입니다. 꼬리표는 시뮬레이션 시각에 머무는 동안 계속 보이고, **「지금」을 누르면 사라집니다.**
- 확인: **360 · 390 · 402 · 430 · 1280px × 재생/역재생**에서 시간 표시 · 꼬리표 · 「일몰부터」·「지금」 칩 · 속도 다이얼 · 시간 다이얼의 사각형을 재어 **겹침 0**, 도크 밖으로 넘친 칸 **0**(`test_v3126` B1~B4). 시계 글자에 「· 시뮬레이션」이 남은 곳 **0**.

### 개선 ② 도감 「쉬운 순」 → 「관측 쉬운 순」 + 카드마다 장비·난이도 배지 (v3.126)
- 정렬 이름을 **「관측 쉬운 순」**으로 바꾸고(수 표기에도 같은 이름), 정렬을 고르면 목록 머리에 **「관측 쉬운 순 — 맨눈 → 쌍안경 → 망원경 차례. 카드 배지가 필요한 장비 · 난이도입니다」** 안내와 장비 단계 다섯 칩을 띄웁니다(다른 정렬에서는 숨김).
- 카드 아래에는 점 다섯 개(●●○○○)만 있던 자리에 **글자 배지**를 넣었습니다 — **「맨눈 · 아주 쉬움」·「쌍안경 · 쉬움」·「소형 망원경 · 보통」·「중·대구경 · 어려움」·「사진 · 관측 불가」**. 색은 난이도(청록 → 하늘 → 노랑 → 주황 → 회색)이고, 배지에 마우스를 올리면 「관측 난이도 ★★☆☆☆ · 필요한 장비: 쌍안경 — (그 이유)」가 뜹니다.
- 값은 도감 정렬과 **같은 자(`ObsGrade`)에서만** 나옵니다. 정렬은 그 값의 오름차순이라, 배지 순서와 목록 순서가 어긋나지 않습니다.
- 확인: 390px 24장 · 1280px 60장 **모두 배지 있음**, 첫 배지 「맨눈 · 아주 쉬움」, **난이도 오름차순**, 배지가 카드·고도 글자를 침범한 곳 **0**, 가로 넘침 **0**(`test_v3126` C1~C9).

### 개선 ③ 데스크톱 왼쪽 레일에 「준비 · 기록」 + 중복 항목 정리 (v3.126)
- 모바일 ☰ 더보기에는 있는 **「✅ 준비 · 기록」(#plan)** 이 데스크톱 레일에는 「체크리스트」라는 다른 이름으로만 있어 찾기 어려웠습니다 → 레일 이름을 **「준비 · 기록 · 체크리스트 · 관측 로그」**로 맞췄습니다(클릭하면 `#plan`).
- 같은 목록을 두 번 적어 **「🛰🛰️ 자료관」·「📸📸 내가 찍은 하늘」·「💬💬 공유 게시판」**처럼 이름표가 겹쳐 보이던 「바로 열기」 항목을 정리했습니다(겹치지 않는 우주 쿠키 · AI 도우미만 남김).

### 개선 ④ 라이브 상단 HUD 칩 뒤로 별자리·별 이름표가 깔리던 것 (v3.126 · v3.125 후보)
- 방위 · 고도 · 센서 칩과 그 아래 「딥스카이 · 별자리 그림」 버튼의 **실제 사각형을 프레임마다 재어**, 그 자리에 걸리는 이름표는 그리지 않습니다(한 칸 비켜 그릴 자리가 있으면 그쪽에 그립니다). 칩 글자가 바뀌는 프레임에서도 어긋나지 않게 **칩 글자를 먼저 맞춘 뒤** 캔버스를 그립니다.
- 확인: **24방위 × 3고도(20·45·70°) × 390·1280px**(이름표 1,666개를 그린 조건)에서 칩과 겹친 이름표 **0**(`test_v3126` E1).

### 문구·여백 ⑤ (v3.126)
- 도감 머리 설명을 **「검색창 하나로 13만 5천 종(대표 52 · 내장 2,589 · 확장 성도 · HYG 별 11만 6천 · 별자리 88)을 찾습니다. 카드를 누르면 사진 · 상세 정보 · 라이브뷰에서 찾기가 함께 열립니다.」**로 줄였습니다(숫자 나열 → 한 문장).
- 카드 아래 줄(배지 + 「지금 동 32°」)이 좁은 화면에서 겹치지 않게 줄바꿈을 허용하고 간격을 맞췄습니다.

### ✅ 검증
- 신규 `tools/test_v3126.py` — **로컬 82/82**(A 판·캐시 6 · B 도크 5폭 × 2방향 30 · C 도감 2폭 18 · D 레일 4 · E HUD 2폭 24), 실서버 **Vercel 82/82** · **GitHub Pages 82/82**.
- 회귀(로컬): `test_v3125` **20/20** · `test_v3124` **41/41** · `test_v3123` **38/38** · `test_v3122` **67/67** · `audit_v3112_devices` **59/59**.
- 회귀(실서버 Vercel): `test_v3125` **20/20** · `test_v3124` **41/41** · `audit_v3112_devices` **59/59** · `sweep_v399_live` 모바일 **41/41** · 데스크톱 **39/39**.
- **두 주소 갱신**: `https://parallax-kr.vercel.app` · `https://lucasorange0302.github.io/parallax/` — `sw.js` **2026-12-10.6** · 앱 **PARALLAX v3.126**.
- 데이터: 관측 명소 **34곳 URL 재점검**(200 정상 26 · 이 실행 환경에서 막힌 8곳 — 방화벽/오류 안내 4(강화 마니산·영양·영천·제주별빛누리) · 시간 초과 4(강릉 안반데기·신안 증도·정남진·김해), 12-10 낮 점검과 같은 결과) · Supabase `pending_moderation_count()` **0/0/0**.
- 스크린샷 `/workspace/screenshots/v3126/` — 로컬: `dock-fwd-390.png` · `dock-rev-402.png` · `dock-fwd-1280.png` · `catalog-ease-390.png` · `rail-plan-1280.png` · `live-hud-390.png` · `live-hud-1280.png`. 실서버(Vercel): `deploy-dock-play-390.png` · `deploy-dock-play-402.png`(꼬리표 오른쪽 184px < 칩 229px < 다이얼 313px) · `deploy-catalog-ease-390.png`(카드 24장 모두 배지 · 첫 배지 「맨눈 · 아주 쉬움」).

### 남긴 판단 / 참고
- **재생을 멈춰도 꼬리표는 남습니다** — 화면이 아직 시뮬레이션 시각이기 때문입니다. 「지금」을 누르면 사라집니다(설계).
- **400px 경계 규칙을 없앴습니다** — 이번 제보의 원인이 402px 이었습니다. 좁은 화면 규칙은 이제 `max-width: 640px` 하나가 맡고, 430px 이하에서 다이얼만 줄입니다.
- **실기기(iPhone) 확인은 이번에도 없습니다.** 바뀐 곳은 도크 배치·배지 글자·그리기 순서라 위험은 낮지만, 아이폰 홈 화면 앱에서 도크 두 줄 배치를 한 번 봐 주시면 좋겠습니다.

## 2026-12-10 오후 5시 전체 점검 (41.5) — 🔧 v3.125 서비스 전체를 뜯어 고침: 「시야 중앙」 카드 아래로 이름표가 깔리던 것 · 로그인 창 제목 · 조사 오류 · 「0/0」 배지 · 꼬리표 중복 · 더보기 「준비·기록」 · 「v3.125」

남현님 요청 **「5시에 서비스 다 뜯어서 고치고」**(2026-12-10 16:39)에 따라, v3.124 위에서 **전 화면·다중 기기 실서버 감사와 코드·데이터 점검**을 하고 찾은 결함을 한 판에 모아 고쳤습니다. 새 기능을 더한 판이 아니라 **이미 있는 화면이 거짓말을 하거나 읽기 어려운 자리**를 정리한 판입니다.

### 점검 방식 — 5개 화면 크기 × 17개 화면 전수 + 실조작
- **전 화면 레이아웃 감사**(`tools/audit_v3125_full.py`, 신규): 360×800 · 390×844 · 768×1024 · 1024×768 · 1280×800 에서 오늘 밤 · 라이브 · 전천 지도 · 도감 · 실험실 · 가이드 · 명소 · 준비/기록 · 내 하늘 · 게시판 · 달력 · 원리 · 학습관 · 기록관 · 뉴스 · 설명서 · 마이페이지를 열어 **콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0 · NaN/undefined 0 · 0×0 버튼 0**을 확인했습니다. 게시판·뉴스 카드에서 잡힌 「잘린 글자」는 2줄 미리보기(의도된 말줄임)였습니다.
- **버튼 몽키 감사**(`tools/monkey_v3125.py`, 신규): 17개 화면에서 보이는 버튼·탭 273개를 하나씩 눌러 콘솔 오류·페이지 예외·넘침이 나는지 봤습니다 — 문제 0.
- **사람이 누르는 순서 감사**: `tools/flows_a~d_v3125.py`(신규)로 프리셋 5종 · 지역 변경 · 낮/밤 전환 · 플랜 복사 · D-day 이동 · 라이브 패널 6종 · 조작 시트 · 레드라이트 · 전천 지도 인스펙터 · 도감 검색 9종/필터/정렬/쪽넘김/상세 · 별자리 88 · 확장 성도 · 퀴즈 · 학습관 4탭 · 기록관 · 달력 · 뉴스 · 명소 · 게시판 · 내 하늘 · 마이페이지/로그인 흐름 · 설명서 목차 19링크 · 더보기 21항목을 실제로 조작했습니다.
- **천문 계산 대조**(Skyfield DE421, 서울): 17:38 KST 태양 −5.1° · 달 1.7°(남서) · 토성 42.5°(남동 133°) · 천왕성 15.9°(동) · 해왕성 44.7°(남동 141°) — 앱 표(−5° · 3° 남서 · 43° 남동 · 16° 동 · 45° 남동)와 **1° 안**에서 일치. 수성·금성·화성·목성은 지평선 아래로 앱이 「—」로 정확히 비웁니다.
- **실험실 계산기 대조**: 픽셀 피치 1.70µm(9.6×7.2mm·24MP) · 픽셀당 화각 14.6″(24mm) · NPF 6.2초((35N+30p)/f) · 500법칙 5.8초(500/(f×크롭 3.6)) · 적위 60°에서 12.4초 · 배율 48배(1200/25) · 실시야 1.08°(52/48) · 사출동공 4.17mm(200/48) · f/6.0 — **모두 공식과 일치**.
- **API·데이터**: `/api/sat` 200(1.06초, celestrak) · Supabase `pending_moderation_count()` **0/0/0** · 관측 명소 34곳 URL 재점검(200 25곳, 이 환경 IP 방화벽·시간 초과 9곳 — 12월 10일 낮 점검과 같은 결과, `data.js` 수정 없음).

### 발견·수정 ① 「시야 중앙」 카드가 커지는 순간 그 아래로 이름표가 깔리던 것 (v3.125)
- v3.124가 「카드 자리에 캔버스 이름표를 그리지 않는다」고 고쳤는데, 실서버 `test_v3124` **D3 가 1건 실패**로 그 자리를 다시 잡아냈습니다(카드 폭 227.6px, 겹친 이름표 1).
- 원인: 카드는 캔버스 위 HTML 이라 크기가 내용에 따라 바뀌는데, 글자를 **다 그린 뒤에** 카드 내용을 바꿨습니다. 그래서 이름이 길어지는 프레임은 **그 전(짧은) 폭**으로 이름표 자리를 비켜 계산해, 새로 넓어진 카드 아래로 이름표가 깔렸습니다.
- 고침: 카드 내용을 그리는 일을 `paintCenterCard()` 로 떼어 내 **글자를 그리기 전에 지난 프레임의 시야 목록으로 먼저 갱신**(폭 확정)하고, 프레임 끝에서 이번 목록으로 한 번 더 맞춥니다. 카드를 피하는 여유도 4px → 6px.
- 확인: 24방향 × 3고도(10·35·60°)에서 카드 자리 이름표 **0** · 카드 글자를 아주 길게 바꿔도 **0**(`test_v3125` B1·B2) · `test_v3124` D3 **PASS**(로컬 41/41).

### 발견·수정 ② 로그인 창 제목이 늘 「글을 쓰려면 로그인이 필요합니다」이던 것 (v3.125)
- 마이페이지·즐겨찾기에서 로그인을 눌러도 **「글을 쓰려면 로그인이 필요합니다」**가 제목으로 떠, 글을 쓰려는 줄 알고 들어가게 했습니다(스크린샷으로 확인).
- 고침: 제목은 **「로그인」**(가입은 「이메일로 바로 가입합니다」), 상황 안내는 이미 넘어오던 `reason` 을 그대로 부제로 — 게시판은 「글을 쓰려면 로그인해 주세요」, 즐겨찾기는 「로그인하면 천체 즐겨찾기를 계정에 저장할 수 있어요」가 그 자리에 남습니다.

### 발견·수정 ③ 「패럴랙스은 / 패럴랙스을」 조사 오류 5곳 (v3.125)
- 리브랜딩(12-07) 때 「별너울」(받침 ㄹ) 문장을 그대로 둔 자리입니다 — 로그인 창 아래 「비밀번호는 Supabase에 암호화해 보관하며 **패럴랙스은** 볼 수 없습니다」, 관리자 창 「**패럴랙스을** 만든 사람만」, 설치 안내 「홈 화면에 **패럴랙스을** 두세요」·「**패럴랙스을** 설치했습니다」.
- **패럴랙스는 / 패럴랙스를** 로 바로잡았습니다(`auth.js` 3곳 · `pwa.js` 2곳).

### 발견·수정 ④ 사진이 없을 때 사진 갤러리 좌상단에 「0/0」 배지가 남던 것 (v3.125)
- 도감 상세에서 사진을 못 받으면 성도로 대신 보여 주는데, 그때 **사진 수 배지가 「0/0」으로 그대로 보였습니다**(스크린샷 확인). 배지는 처음부터 `hidden` 으로 두고 사진이 1장 이상일 때만 보이게 했습니다.

### 발견·수정 ⑤ 추천 카드가 「지평선」 배지와 「지평선 근처」 꼬리표를 같이 달던 것 (v3.125)
- 고도 0~8° 대상은 상태 배지가 **「지평선」**인데 꼬리표로 **「지평선 근처」**를 또 붙여 같은 말을 두 번 했습니다(17:38 알데바란 카드). 꼬리표는 **8~15°** 에서만 붙습니다.

### 개선 ⑥ ☰ 더보기 · 사용 설명서에 「준비 · 기록」(#plan) 추가 (v3.125)
- 22항목 체크리스트와 관측 로그 화면(`#plan`)은 가이드 본문 링크로만 들어갈 수 있어 사실상 숨은 화면이었습니다. **더보기 → 관측 계획 · 현장**과 **설명서 → 관측 준비**에 「✅ 준비 · 기록」을 넣었습니다.

### 문구 ⑦ 실험실 500 법칙의 근거 표기 (v3.125)
- 값은 `500/(초점거리×크롭 계수)` 인데 설명은 「고전적 경험식 · 약간 번짐」뿐이었습니다 → **「35mm 환산 기준 · 크롭 계수 반영」**으로 실제 계산을 드러냈습니다.

### ✅ 검증
- 신규 `tools/test_v3125.py` — **로컬 20/20**(A 판·파일 9 · B 라이브 카드 3 · C 로그인 창 4 · D 사진 배지 1 · E 꼬리표·더보기 3).
- 회귀(로컬): `test_v3124` **41/41** · `test_v3123` **38/38** · `test_v3122` **67/67** · `audit_v3112_devices` **59/59** · `sweep_widths`(320~1280 × 12화면) 넘침·쪼개짐 **0**.
- `test_v3124` 의 판 고정 검사 2곳(A1·A2)을 「이번 판 이상」 형식으로 바꿨습니다(사이트 결함 아님 — 배포마다 깨지던 자리).
- 스크린샷 `/workspace/screenshots/v3125/` — `live-center-card-390.png` · `auth-mypage-390.png` · `catalog-photo-fallback-390.png`.
- 감사 기록은 `/workspace/screenshots/v3125-audit/`(360·390·768·1024·1280 × 17화면 + 조작 화면).

### 남긴 판단 / 참고
- **게시판 시드 글의 옛 이름** — 「별너울에 「공유 게시판」이 생겼습니다」·작성자 「별너울」은 **Supabase `board_posts` 행**이라 관리자 로그인 없이는 고칠 수 없습니다. 화면 코드로 남의 글을 바꾸는 것은 하지 않았습니다(관리자 계정으로 한 번 고치면 해결).
- **`/api/gaia` 502** — 이 시각 ESA·Heidelberg·VizieR 어느 곳도 9초 안에 답하지 않아 `{"error":"upstream"}`(retry_after 20)이었습니다. 12-03·12-04 기록과 같은 상류 혼잡이며 우리 코드 문제가 아닙니다. 타일(12~15등)과 HYG 색인은 로컬이라 영향 없습니다.
- **떠다니는 우주 쿠키**가 오늘 밤 히어로 제목 위를 지나 글자를 가리는 순간이 있습니다(설계된 움직임 — 12-04 이후 손대지 않음).
- **뉴스 요약은 영어 원문**입니다(Spaceflight News 제공). 화면에 그 사실을 적고 원문 링크를 둡니다.
- **실기기(iPhone) 확인은 이번에도 없습니다.** 바뀐 곳은 그리기 순서 한 곳·문구·표시 조건이라 위험은 낮습니다.

## 2026-12-10 저녁 (41.4) — 🌇 v3.124 낮 라이브뷰: 지평선 아래가 밤하늘처럼 새까맣던 것 · 이름표 뒤 검은 네모 판 · 도감 서브탭 2×2 · 「v3.124」

남현님이 아이폰 라이브뷰 **16:33 낮 하늘** 스크린샷(`IMG_2822`)과 함께 「아침에는(낮에는) 부자연스러워」·「글자 뒤 배경이」라고 제보했고, 이어 도감 화면(`IMG_2827`)으로 **「퀴즈 카드 2x2」**를 요청했습니다. 네 가지를 고쳤습니다.

### ① 지평선 아래(땅)가 낮에도 밤하늘처럼 새까맣던 것 (v3.124)
- 제보 사진은 위쪽이 밝은 낮 파란 하늘인데 지평선 아래가 `#0f1721` 밤하늘색으로 갈라져 있었습니다. v3.118이 「낮에는 지평선 아래 별·행성·격자를 또렷하게 보여 주려고」 **땅 바탕을 일부러 밤하늘색으로** 깔았던 것이 원인이었습니다(그 판의 의도 자체가 이번 제보와 반대).
- 이제 땅빛을 **지평선 바로 위 하늘색에서 파생**합니다 — 배경 그라디언트와 같은 세 정지점·같은 식(`groundTones()`)으로 그 행의 하늘색을 구해 0.86배(지평선 쪽) → 0.52배(발밑)로 어둡게 깔아, 낮·박명 어느 때나 위아래가 **같은 빛깔에서 이어집니다**. 고정한 낮 색을 쓰면 박명에 땅만 밝아 안개처럼 뜨기 때문에 하늘색에서 파생하는 쪽을 택했습니다.
- 낮에는 지평선 아래 별을 `underFade` 로 크게 줄이고(`(starFade+0.35) × (1 − dayF×0.9)`, 낮 0.06), **지평선 아래 이름표·별자리 선·격자 세로선·−30° 고리**도 그리지 않습니다. 밤(`dayF ≈ 0`)에는 v3.119까지의 동작 그대로 — 별이 반투명 땅 너머로 은은히 비치고 격자도 천저까지 이어집니다.
- 「태양 (지평선 아래)」 이름표는 일부러 적는 안내라 낮에도 남깁니다(`drawLabel(..., allowUnder)`).
- 실측(390×844 · 16:33 · 남 8°): 지평선 12px 위 `rgb(66,112,155)` ↔ 10px 아래 `rgb(57,95,131)` — 채널 차 최대 24. 고치기 전에는 아래가 밤하늘색(휘도 15 안팎)이었습니다. 지평선 아래 밝은 점(별) 비율 0.0%(밤 같은 자리 2.5%).

### ② 낮 하늘 이름표 뒤의 검은 네모 판 (v3.124)
- 「물병자리·염소자리·궁수자리」 같은 이름표 뒤에 밤하늘용 판(`pal.plate = rgba(3,6,14,.42)`)이 그대로 깔려, 밝은 파란 하늘 위에 어두운 네모가 떠 보였습니다.
- 이제 판은 **밤에만** 깔고(`plateA = 1 − dayF×1.35`), 낮에는 대신 글자에 **얇은 어두운 테두리**(`strokeText`, `0.62 × haloA`, 굵기 `0.24 × 글자크기`)를 둘러 네모 없이 읽히게 했습니다. 낮에는 글자도 조금 밝게(`#c3d4f5` → 흰색 쪽 55%) 섞어 파란 하늘에 묻히지 않게 했습니다.
- 레드라이트는 붉은 판·붉은 테두리 그대로 동작합니다(낮·밤 스크린샷으로 확인).

### ③ 「시야 중앙」 카드가 꺾이고 이름표가 뒤로 비치던 것 (v3.124)
- 카드가 `left: 50%` 만 있어 **쓸 수 있는 폭이 화면 절반(195px)** 으로 계산돼, 「시야 중앙 [궁수자리 h2 Sgr] · 남서 / 23°」처럼 방위·고도가 줄 중간에서 끊겼습니다 → `width: max-content` + `max-width: calc(100% − 104px)` 로 폭을 내용에 맞추고, 방위·고도는 `<span class="lc-where">` 로 묶어 `white-space: nowrap`.
- 카드가 캔버스 위 HTML 이라 그 뒤로 그려진 별자리 이름이 비치던 것 → 프레임마다 카드 rect 를 재서 `drawLabel` 이 그 자리를 비웁니다(카드 안쪽 여유 4px).
- 확인: 「시야 중앙 알 킬라다흐 · 남서 21°」가 390px 에서 **한 줄(높이 36px)**, 카드 자리에 겹친 이름표 0.

### ④ 도감 서브탭이 3+1 로 놓이던 것 → 2×2 격자 (v3.124 · 남현님 요청 「퀴즈 카드 2x2」)
- `layout-mobile.css` 의 모바일 규칙이 `repeat(3, minmax(0,1fr))` 이라 「🌌 천체 도감 · ✨ 별자리 88 · 🌌 확장 성도 · Gaia」가 첫 줄에, **「🎯 퀴즈」만 둘째 줄에 홀로** 앉았습니다(더 구체적인 선택자라 `styles.css` 의 `@media (max-width:620px)` 2열 규칙을 덮고 있었습니다).
- 모바일 규칙과 620px 이하 규칙 모두 `repeat(2, minmax(0, 1fr))` + `grid-auto-rows: 1fr` 로 바꿔 **2열 × 2행, 네 칸 같은 폭·같은 높이**로 놓았습니다. 긴 이름(「확장 성도 · Gaia」)은 칸 안에서 줄바꿈되도록 `white-space: normal`.
- 확인: 390px 171px×4 · 430px 191px×4 · 360px 156px×4 (모두 2행, 폭 차 0, 가로 넘침 0). 데스크톱(1280)은 기존 한 줄(flex) 그대로.

### ✅ 검증
- 신규 `tools/test_v3124.py` — **로컬 41/41**(A 파일·판 9 · B 낮 지평선 8 · C 밤 회귀 6 · D 시야 중앙 카드 4 · E 390·430·360 도감 탭 + 1280 6 · F 스크린샷 1 · G 판 표기 1).
- 회귀(로컬): `test_v3123` **38/38** · `audit_v3112_devices` **59/59** · `sweep_v399_live` **41/41 · 39/39**.
- 스크린샷 `/workspace/screenshots/v3124/` — `day1633-sw23-390x844.png`(제보와 같은 시선 · 낮) · `night2200-390x844.png`(밤) · `day1633-horizon-…` · `night2200-horizon-…` · `dusk1740-horizon-…`(박명) · `day1633-red…`/`night2200-red…`(레드라이트) · `catalog-tabs-390x844.png` · `catalog-tabs-430x932.png` · `test-*`.
- 판 번호를 박아 두던 `test_v3123` 의 검사 5곳(A1·A2·A3·통합 도감 판·F)을 「이번 판 이상」 형식으로 바꿨습니다(사이트 결함 아님 — 배포마다 깨지던 자리).
- 실기기(iPhone) 확인은 이번에도 없습니다 — 다만 이번 수정은 제보 사진과 같은 16:33·남서 23° 시선을 헤드리스 390×844·dpr 3 으로 재현해 비교했습니다.

### 남긴 판단 / 참고
- 지평선을 **가로지르는** 별자리 선분은 낮에도 그대로 그립니다(양 끝이 모두 지평선 아래일 때만 건너뜀). 지평선에서 정확히 자르려면 클립 마스크가 필요한데, 3px 행 겹침 때문에 even-odd 클립이 1px 이음매를 남겨 이번에는 두었습니다.
- 낮에 발밑(고도 −40°)까지 내려다보면 화면이 지표빛 한 면이 됩니다 — 실제로 땅을 보는 것과 같아 그대로 두었습니다.
- 밤하늘 이름표 판(`pal.plate`)·별 보이는 정도는 건드리지 않았습니다(밤 회귀 6/6 통과).

## 2026-12-10 낮 12시 점검 (41.3) — 🌗 v3.123 계절 칩이 하늘의 3분의 1을 빠뜨리던 것 · 확장 도감 2만 6백 종의 적경 · 쪽 넘김 다듬기 · 「v3.123」

낮 12시 정기 점검에서 **통합 도감(v3.122) 안에 남아 있던 세 가지**를 찾아 고쳤습니다. 화면을 새로 더한 판이 아니라, v3.122가「된다」고 적어 둔 것이 실제로는 안 되던 자리들입니다.

### ① 계절 칩 — 하늘의 3분의 1이 어느 계절에도 걸리지 않던 것 (v3.123)
- 「계절」 칩(봄·여름·가을·겨울)은 적경으로 계절을 셉니다. 그런데 적경을 **4시간 칸 넷(16시간)** 으로 나눠, 적경 약 **2~10h**에 있는 천체는 어느 칩에도 걸리지 않았습니다. HYG 별 112,608개 가운데 **37,600개**가 사라졌고, 네 계절을 다 더해도 115,267종(전체 135,772종의 85%)뿐이었습니다.
- 6시간 칸 넷으로 24시간을 모두 덮습니다. 기준점은 계절 한가운데 — 봄(춘분 태양 적경 0h)은 자정에 적경 12h가 남중하므로 **봄 9~15h · 여름 15~21h · 가을 21~3h · 겨울 3~9h**.
- 이제 네 계절이 **35,535 · 34,922 · 32,232 · 33,148종**(합 135,837종, 사철 천체가 여러 계절에 한 번씩 더 들어간 차이)으로 하늘 전체를 나눕니다. 같은 규칙을 쓰는 학습관 계절 문제(`quiz.js`)도 함께 고쳤습니다.

### ② 확장 도감 2만 6백 종이 「지금 방위·고도」·계절·「지금 높은 순」에서 빠져 있던 것 (v3.123)
- v3.122는 확장 색인(`assets/data/catalog/index.json`)에 적경을 9번째 칸으로 더해 두고, README에 「확장 도감 항목도 지금 방위·고도·계절·지금 높은 순·지평선 위가 같은 기준으로 동작합니다」라고 적었습니다. 그런데 색인을 목록 행으로 옮기는 `space-ui.js` `indexRow()` 가 적위만 옮기고 **적경은 버리고 있었습니다.**
- 그래서 NGC·IC 은하·성단·외계행성 **20,580종**은 카드에 방위 대신 「—」가 적히고, 「지금 높은 순」에서는 늘 뒤로 밀리고, 계절 칩에서는 통째로 빠졌습니다(①과 겹쳐 계절 합계가 85%였던 두 번째 이유).
- 적경을 함께 담게 고친 뒤: 「지금 높은 순」 맨 위에 IC 1245(지금 북 90°) 같은 확장 천체가 별들과 함께 오르고, NGC 891 카드에도 「최고 85°」가 적힙니다. 정렬 시간은 158ms(전 106ms)로 그대로 빠릅니다.

### ③ 쪽 넘김 — 결과가 한 쪽뿐이거나 0건인데도 남아 있던 「← 이전 · 1 / 1 · 다음 →」 (v3.123)
- 검색 결과가 5개거나 0건일 때도 쪽 넘김이 보였습니다(둘 다 눌리지 않는 버튼). 이제 **쪽이 하나뿐이면 감춥니다.** 110종(5쪽)처럼 넘길 쪽이 있으면 그대로 보입니다.

### ④ 폰을 가로로 돌리면 한 쪽 장수가 24 ↔ 60 으로 바뀌는데 목록이 그대로이던 것 (v3.123)
- 390px 세로에서 2쪽을 보다가 가로(844px)로 돌리면 쪽수는 「2 / 5,658」인데 카드는 24장 그대로였습니다. 폭이 바뀌어 한 쪽 장수가 달라지면 **보던 자리의 첫 천체가 남도록 쪽을 다시 잡아** 다시 그립니다(디바운스 160ms). 돌린 뒤 「1 / 2,263 · 60장」으로 맞고, 보던 천체도 그대로 있습니다.

### ✅ 검증
- 신규 `tools/test_v3123.py` — **로컬 38/38 · Vercel 44/44**(A 판·파일 6 · B 계절 규칙·칩 7 · C 쪽 넘김 6 · D 폭 전환 5 · E 확장 행·카드 5 · 화면 390·360·1280 9 · F 두 주소 6).
- 회귀(로컬): `test_v3122` **67/67** · `test_v3121` **55/55**. 판 번호를 박아 두던 검사 4곳(`test_v3122` A1·A2·A3·F, `test_v3121` A5·H)은 「이번 판 이상」 형식 검사로 바꿨습니다.
- 계절 규칙은 HYG 색인 112,608행을 직접 세어 확인했습니다 — 네 계절 합이 112,608(빠진 별 0), 각 계절 27,376~28,592별. 대표 천체도 손으로 맞춰 봤습니다: 오리온 대성운·플레이아데스 → 겨울, 베가·안타레스 → 여름, M31 → 가을, M65 → 봄.
- 두 주소 갱신: `sw.js` **2026-12-10.3** · 앱 **PARALLAX v3.123**.

### 남긴 판단 / 참고
- 계절 경계는 4계절을 6시간씩 나눈 근사입니다. 계절이 바뀌는 달(2월·5월·8월·11월)에 걸친 천체는 이웃 계절로 한 칸 옮겨 붙을 수 있습니다(최대 ±1계절 경계 1시간 = 적경 15°). 도감의 대표 천체는 지금처럼 도감에 적힌 관측 시기를 그대로 씁니다.
- `README` v3.122 절의 「대표 도감 40종」 표기는 실제 값(52종)으로 바로잡았습니다.
- 실기기(iPhone) 확인은 이번에도 없습니다. 바뀐 곳은 계산 한 곳·행 옮김 한 곳·표시 조건이라 위험은 낮습니다.

## 2026-12-10 업데이트 (41.2) — 🌌 v3.122 「일반도감 · 전체도감」 통합: 검색창 하나로 13만 5천여 종 · 「v3.122」

남현님 요청 **「일반도감 전체도감 합쳐줘」** (`#18664`). v3.121까지 도감 탭(`천체 도감` 서브탭)은 위쪽에 대표 도감 52종 목록, 아래쪽에 「전체 도감」 2만 3천여 종 목록을 **두 벌**로 두고 있었습니다. 검색창·필터·정렬·카드가 두 번씩 있어 같은 일을 두 번 했고, 「천체 도감 2,589종」과 「전체 135,777종」이 한 화면에 다른 숫자로 보였습니다. 이번 판은 그 둘을 **하나의 「천체 도감」**으로 완전히 합쳤습니다.

### ① 검색창 하나 · 필터 줄 하나 · 목록 하나 · 페이지 넘김 하나
- `#panelObjects`(천체 도감)는 이제 이렇게만 구성됩니다 — 검색창 1개(`#searchInput`) · 종류/장비/계절 칩 · **별자리 드롭다운(`#conSelect`, 88개 + 모든 별자리)** · **정렬 6종** · 「오늘 밤 지평선 위에 뜨는 것만」 · 「필터 초기화」 · **페이지 넘김(← 이전 · 페이지 / 전체 · 다음 →)**. 한 쪽은 **폰 24장 · 넓은 화면 60장**입니다(폰에서 60장은 스크롤이 너무 길어 24장으로 줄였습니다 — 폰 1 / 5,658 · 데스크톱 1 / 2,263).
- 아래쪽 중복 「전체 도감」 구역(`div.cat2` — `#c2q`·`#c2con`·`#c2sort`·`#c2chips`·`#c2grid`·`#c2prev`·`#c2next`)과 「전체 목록」 배지, 위쪽의 「전체 도감에서 이어 보기」 안내(`#wideHits`)를 **모두 걷어냈습니다**(`space-ui.js`는 데이터·상세 카드만 담당).
- 정렬은 **메시에 우선**(기본) · 밝은 순 · 지금 높은 순 · 쉬운 순 · 이름 순 · 큰 순. 기본 정렬에서 대표 천체 → 메시에 110종 → 나머지 밝은 순으로 이어지고, 페이지를 넘겨 13만 5천여 종 끝까지 볼 수 있습니다.
- 수 표기는 **한 곳**(`#catalogCount` + 총수 배지 `#c2total`)에서만: 「전체 135,772종 중 1–60 표시 · 메시에 우선」.

### ② 한 목록에 담긴 것 — 135,772장
| 묶음 | 수 | 비고 |
|---|---|---|
| 대표 도감 | 52종 | 행성·달·유성우·대표 메시에·밝은 별 (카드가 가장 자세) |
| 내장 도감 | 2,589종 | 오프라인에서도 동작 |
| 확장 성도 | 2만여 종 | OpenNGC/IC · 외계행성 · HYG 밝은 별 (지연 로딩) |
| HYG 별 | 112,608 | HYG 116,006별 중 이미 도감에 있는 별 제외 — 숫자 색인 그대로 |
- 중복 카드는 한 장만: 같은 메시에(M42)·같은 번호(M31 = NGC 224)·같은 별(「별 Vega」 = 「베가」). 23,169 + 112,608 = **135,777장**에서 같은 천체 5장을 합쳐 **135,772장**입니다(총수 배지 설명에 이 계산을 적었습니다).
- HYG 별은 객체로 미리 만들지 않고 **숫자 색인 그대로** 들고 있다가 화면에 보이는 60장만 카드로 만듭니다(메모리 절약). 이름·번호 검색은 `StarIndex`가 맡습니다.

### ③ 확장 색인에 적경(ra) 한 칸 추가 — 「지금 높은 순」·계절·지평선 위
- `assets/data/catalog/index.json`의 행이 8칸(`i,t,m,c,s,M,en,dec`)에서 **9칸(`…,dec,ra`)** 으로 늘었습니다(`v: 2026-12-10.2`). 청크(`cNN.json`)의 적경을 그대로 옮겨 적었고, 나머지 값·순서·개수(23,129)는 그대로입니다. 생성기는 `tools/patch_catalog_index_ra.py`.
- 이제 확장 도감 항목도 **지금 방위·고도**(카드 아래), **계절**(적경 기준), **지금 높은 순**, **오늘 밤 지평선 위** 필터가 대표 도감과 같은 기준으로 동작합니다.
- 필터·정렬은 13만 5천 항목에 같은 자(`ObsGrade`)를 씁니다 — 장비 칩은 「그 장비로 볼 수 있는 것까지」, 난이도는 ★1~★5.

### ④ 남긴 기능 그대로
- 상단 서브탭 2×2 격자(천체 도감 · 별자리 88 · 확장 성도·Gaia · 퀴즈) · 종류별 포인트 색(은하 보라·성운 분홍·성단 민트·항성 금색·태양계 파랑·유성우 주황) · 검색 결과 맨 위 별자리 카드 · 한/영/별칭/HIP 검색 · 「RR 리라」 · 「백조」→ 고니자리 · 상세 창(절대등급·다른 이름·컬러 DSS2 사진·🎯 라이브뷰에서 찾기).
- 「메시에」를 치면 110종이 번호순으로, 「M42」·「NGC 891」·「NGC0891」은 카드 한 장으로 나옵니다('NGC0891'처럼 앞자리 0이 붙은 번호도 같은 것으로 봅니다).

### ✅ 검증
- 신규 `tools/test_v3122.py` — **로컬 67/67 · Vercel 73/73**(A 파일·판 6 · B 통합 목록 17 · C 검색 10 · D 상세 6 · E 화면 390·360·1280 · F 실서버 6). `test_v3121.py`는 통합 화면에 맞춰 D8~D11을 고쳐 **로컬 55/55 · Vercel 61/61**.
- 회귀 — 로컬 서버와 Vercel 실서버 모두: `audit_v3112_devices` **59/59**(360·390·768·1024·1280 × 17화면 + 클릭 흐름) · `sweep_v399_live` **모바일 390 41/41 · 데스크톱 1280 39/39**(콘솔 오류 0 · 가로 넘침 0 · 4xx/5xx 0).
- 성능(헤드리스 390): 정렬을 바꿀 때 목록을 다시 만드는 데 **110~210ms**(13만 5천 항목 필터+정렬+카드 그리기). 같은 조건이면 다시 그리지 않습니다.
- 곁들여 고친 것: ✨ 별자리 그림 파일이 네트워크 경합으로 늦게 도착하면 그 밤 내내 그림이 안 뜨던 문제 — 실패한 그림은 한 번 다시 받고, 첫 프레임에 하나도 못 그렸으면 0.45초 뒤 몇 번 더 그립니다(`conart.js`·`app.js`). `test_v3121` C2(그림이 실제로 그려짐)가 이 때문에 3번에 1번 실패하던 것이 6/6으로 안정됐습니다.
- 스크린샷 `/workspace/screenshots/v3122/` — `390-catalog-top.png` · `390-catalog-cards.png` · `ph390-catalog.png` · `ph360-catalog.png` · `desk1280-catalog.png`.
- 두 주소 갱신: `sw.js` **2026-12-10.2** · 앱 **PARALLAX v3.122**.

### 남긴 판단 / 참고
- **135,777 → 135,772**: 같은 천체를 가리키는 카드 5장(M31/NGC 224 등)을 한 장으로 합친 수입니다. 「135,777종」은 배지 설명에 그대로 남겼습니다.
- `test_v3110`·`test_v383`은 없어진 전체 도감 구역(`#c2q`·`#c2grid`·`.c2-grade`)을 직접 보는 옛 검사라 이번 판 기준으로는 돌지 않습니다 — 통합 화면 검사는 `test_v3122`가 대신합니다.
- HYG 11만 6천 카드는 **이름이 있는 별 496개만** 이름으로 검색되고, 나머지는 HIP/HD/HYG 번호로 찾습니다(색인 그대로).
- **실기기(iPhone) 확인은 이번에도 없습니다.** 60개씩 페이지·두 드롭다운·2×2 탭은 터치 화면이라 다음에 홈 화면 앱으로 열어 확인해 주시면 확정됩니다.

## 2026-12-10 업데이트 (41.1) — ✨ v3.121 종합 업그레이드: 별자리 그림 85종 · HYG 11만 6천 도감 · 100문항 Q&A · 실험실 3종 수정 · 탭 스와이프 · 「v3.121」

2026-12-09 00시 전후로 남현님이 연속 제보·요청한 15가지를 **PARALLAX v3.121** 한 판으로 묶었습니다. 화면의 뼈대(라이브·도감·학습관)를 크게 넓히고, 그동안 두 층으로 갈라져 있던 별 도감을 HYG 원본 한 벌로 합쳤습니다.

### ① ✨ 별자리 그림(실루엣) ON/OFF — 라이브 하늘, 85종 (`#18266`, `#18271`)
- 라이브 하늘 왼쪽 위에 **「✨ 별자리 그림 OFF/ON」** 칩을 두었습니다. 켜면 Stellarium 「modern」 skyculture 의 별자리 그림(오리온의 사냥꾼, 사자, 백조, 물고기 두 마리…)을 **별자리 선 뒤에 은은하게** 겹쳐 그립니다.
- 그림 파일 85종을 `assets/data/conart/{약자}.png`(320px, 회색조 → 알파)로 내려받아 두었습니다. 푸피스(Pup)·벨라(Vel)·뱀(Ser) 3종은 원본 그림이 없어 선만 그립니다. 화면에 보일 때만 그 그림 한 장을 받습니다.
- 하늘에 정확히 얹는 방법: 원본 JSON 의 **기준점 3개(픽셀 ↔ HIP의 적경·적위)** 로 픽셀→하늘 아핀 변환을 풀고, 그림 네 모서리를 현재 시선의 투영식으로 옮겨 캔버스 변환으로 그립니다. 그래서 확대·회전·천정 통과에도 선과 그림이 함께 움직입니다.
- 별보다 **먼저** 그려 밝은 별을 가리지 않고, 낮에는 사라지며(dayF), FOV 20° 아래로 확대하면 서서히 옅어집니다. 레드라이트에서는 붉은색으로 한 번만 물들여 그립니다. 선택은 `localStorage bw.live.conArt` 에 남습니다.
- 출처 표기: 그림은 Stellarium modern skyculture (Free Art License 1.3), PNG 배포는 `hongming/starplot-art`. README·화면 설명에 적었습니다.

### ② 수동 드래그 천정 통과 — 「방위 — · 천정」 (`#18308`)
- v3.82 의 수동 쿼터니언(`manualQ`) 위에서 실제로 확인했습니다: 고도 85°에서 아래로 밀면 **85.5° → 89.0° → (90° 통과) → 83.6°** 로 이어지고 방위만 180° 뒤집힙니다(화면은 끊기지 않음). 그래서 화면이 튀지 않습니다.
- 다만 고도 ±89° 안에서는 방위 숫자가 180° 튀어 보여, HUD 칩을 **「방위 — · 천정」/「방위 — · 천저」** 로 바꿨습니다. 방위 값도 0~359°로 정규화했습니다.

### ③ 🌌 HYG 11만 6천 도감 — 검색·중복 제거·한/영/별칭 통일 (`#18447`, `#18463`, `#18478`, `#18484`, `#18502`)
- 기존 확장 성도와 **같은 원본·같은 필터**(HYG v4.1, 5.0등급 초과~12.0 이하, comp=1, 태양 제외)로 **116,006별**을 다시 뽑아 `assets/data/stars/` 에 검색 색인을 만들었습니다.
  - `nums.json` — 112,608별(이미 도감에 있는 3,398별은 제외)의 번호·좌표·등급·거리·별자리. 처음 검색할 때 한 번만 받습니다.
  - `names.json` — 이름 있는 별 496 (고유명·바이어/플램스티드·한국어). HYG 에 이름이 없는 RR Lyrae 는 「RR Lyr / RR 리라」로 넣었습니다.
  - `alias.json` — 기존 도감 별 5,478개의 **다른 이름**(한글·영문·바이어·HIP/HD).
- 위쪽 통합 검색과 「전체 도감」 검색이 이 색인을 함께 봅니다. **「HIP 91262」→ 베가 카드 하나**, 「HD 172167」→ 베가, 「HIP 95497」→ RR 리라.
- **중복 카드 제거**: 내장 도감의 「베가」와 확장의 「별 Vega」, 「술라파트」와 「별 Sulafat」, 「거문고자리 베타」와 「별 Sheliak」, 「주베네스하말리」와 「별 Zubeneschamali」는 좌표·HIP·이름으로 같은 별을 확인해 **카드 한 장**만 냅니다. 합쳐진 카드에는 한글명·영문명·별칭·HIP/HD가 모두 남아 어느 이름으로 찾아도 그 카드가 나옵니다.
  - 「거문고자리 베타」로 찾으면 **셸리아크** 카드 하나, 「주베네스하말리」로 찾으면 천칭자리 β 카드 하나입니다.
- 전체 도감 수는 **전체 135,777종**(도감 23,169 + HYG 별 112,608, 이미 있던 별은 한 번)으로 표시하고, 카드 배지 설명에 「HYG 116,006별 중 이미 도감에 있는 별은 한 번만」이라고 적었습니다.

### ④⑤ 별자리 자체 검색 + 88종 별칭 (`#18514`, `IMG_2803`, `#18530`, `IMG_2805`)
- `data-conalias.js` — 88 별자리의 한글·영문·흔히 쓰는 별칭 표. **「백조」→ 고니자리**, **「카시오페아」→ 카시오페이아자리**, 「리라」→ 거문고자리, 「사수」→ 궁수자리, 「북두칠성」→ 큰곰자리.
- 위쪽 통합 검색에서 **별자리 카드가 결과 맨 위**에 먼저 옵니다(예: 「천칭」 → 천칭자리 카드 + 천칭자리 별들). 카드를 누르면 별자리 상세가 열리고, 「🎯 라이브뷰에서 찾기」도 그대로 있습니다.
- 별자리 88 도감의 검색창과 카드에도 같은 별칭을 씁니다.

### ⑥ 「이 별자리의 대표 천체」를 밝기·대표성 순으로 (`#18524`, `IMG_2804`)
- 작은개자리에서 13등급 NGC2394 가 먼저 나오던 것을 고쳤습니다. 이제 **메시에(등급−4) → 밝은 별(등급−2) → 그 밖의 천체(10+등급)** 점수로 정렬해 **프로키온(+0.4) · 고메이사(+2.9) · …** 순으로 나옵니다.

### ⑦ 🌈 도감 사진 컬러 우선 (`#18286`, `#18291`)
- 단색 DSS2(SkyView Blue/Red)보다 **CDS hips2fits 의 DSS2 컬러 합성**(`CDS/P/DSS2/color`)을 먼저 시도합니다. 실패하면 기존 단색으로 내려갑니다.
- 사진 갤러리(`gallery.js`)·상세 창(`photo-ui.js`) 모두 같은 순서입니다. NASA·허블·제임스웹 실제 컬러 사진(로컬)은 그대로 1순위이고, 로컬 DSS 단색만 컬러 DSS2 뒤로 보냈습니다.

### ⑧ 절대등급 (M) 표시 (`#18297`)
- 거리가 있는 천체는 **M = m − 5(log₁₀ d[pc] − 1)** 로 계산해 상세 창의 겉보기 등급 바로 아래에 표시합니다. RR 리라 **+0.61등** · 시리우스 +1.42등 · 베가 +0.61등 · 거리 문자열(광년)을 파싱해 대표 도감 상세에도 같은 값을 넣었습니다.

### ⑨ 천체 상세 창 가독성 (`#18314`, `IMG_2794`, `IMG_2795`)
- 표 아래에 **「다른 이름」 영역**(`#smAlias`) — 한글·영문·바이어·HIP/HD를 칩으로 모았습니다.
- 설명 문단 `.sm-desc` 를 줄간격 **1.78**(14.7px 글자에 26.2px), `word-break: keep-all` 로 읽기 편하게 바꾸고, 표 행·영역 사이 여백을 늘렸습니다.

### ⑩ 천체 종류별 포인트 색 · 문구 · 2×2 탭 (`#18519`, `#18453`, `#18456`, `IMG_2806`)
- 카드 왼쪽에 종류별 은은한 세로 포인트 색: 은하(보라) · 성운(분홍) · 성단(민트) · 항성(금색) · 태양계(파랑) · 유성우(주황). 레드라이트에서는 붉은 계열로 바뀝니다.
- 어색한 「하늘 전체 도감」을 **「전체 도감」** 으로 통일했습니다.
- 모바일(≤620px)에서 도감 상단 4개 서브탭을 **2×2 격자**로 펼쳐 마지막 탭이 스크롤 밖으로 밀리지 않게 했습니다.

### ⑪ 학습관 가독성·명사형 제목 (`IMG_2796`, `IMG_2797`)
- 천문 학습관 소개를 6줄 → **1줄**로, Q&A 소개도 **2줄**로 줄였습니다.
- 서술형 단원 제목을 명사형으로: 「계절 — 지구 자전축의 기울기」, 「낮과 밤 — 지구의 자전」, 「별의 연주 운동 — 지구 공전의 시선 차이」, 「연주시차 거리 측정」, 「항성의 진화 — 질량이 정하는 운명」.

### ⑫ 천문 Q&A 100문항 (`#18381`)
- 30문항 → **100문항**(밤하늘 18 · 달·태양 22 · 별 19 · 은하·우주 20 · 관측 21). 모두 「한 줄 결론 → 쉬운 이유 2~3가지 → 오개념 → 관련 단원·도감」 형식이고, id 중복 0. 새 문항에는 별의 질량 측정·백색왜성·외계행성 찾기·우주 나이·거리 사다리·시상·장노출·북극성 찾기 등이 들어갑니다.

### ⑬ 천문학사 「천문학자별」 보기 (`#18432`)
- 천문학사 탭에 **「🕐 시대순 / 👤 천문학자별」** 전환을 넣었습니다. 인물별 보기는 같은 사람의 기록을 한 카드로 묶어 14명(에라토스테네스 → 프톨레마이오스 → 코페르니쿠스 → 케플러 → 갈릴레이 → 뉴턴 → 허셜 → 프라운호퍼 → 리비트 → 아인슈타인 → 허블 → 펜지어스·윌슨 → 마요르·켈로즈 → 오늘의 천문학자들)을 보여 줍니다. 시대 칩과 함께 쓸 수 있습니다.

### ⑭ 인터랙티브 실험실 3종 (`IMG_2798`, `IMG_2799`, `IMG_2800`)
- **멈춤 버튼이 무엇을 멈추는지 명시**: 「⏸ 수명 흐름 멈춤」 · 「⏸ 공전 멈춤」 · 「⏸ 은하 흐름 멈춤」.
- **케플러 타원 궤도**: 이심률이 커져도 잘리지 않게 타원 전체(가로 2a(1+e), 세로 2b)가 들어오도록 배율을 잡고, 초점(태양)을 오른쪽으로 a·e만큼 옮겨 화면 가운데에 놓았습니다. e=0.8에서도 좌우 92.7~239.3px(캔버스 0~332px) 안입니다.
- **도플러·적색편이**: 재생을 누르면 후퇴 속도가 0 → 슬라이더 값까지 왕복하며 흡수선이 실제로 움직입니다. 오른쪽 「900 nm」 눈금과 Hα 라벨이 잘리지 않게 끝 정렬했습니다.

### ⑮ 하단 탭바 좌우 스와이프 (`#18554`)
- **탭바 위에서 시작한 한 손가락**만 받아, 가로 46px 이상·세로보다 클 때 오늘 밤 ↔ 지도 ↔ 라이브 ↔ 도감으로 넘깁니다. 라이브 하늘 캔버스 드래그와 겹치지 않고, 그 아래 이동은 평소 탭입니다.

### ⑯ 추가 제보 — 전천 지도 「지금」 버튼과 시간 다이얼 겹침 (2026-12-10 01:2x)
- 360px 폭에서 시간 도크(`.tm-dock`)의 **「지금」 칩 오른쪽(270.7px)이 다이얼 왼쪽(267px)을 3.7px 침범**했습니다. 모바일 그리드 `42px | 1fr | 54px` 의 가운데 칸(166px)에 시계+칩 세 개를 한 줄로 넣으려다 칩이 칸을 넘친 탓입니다.
- 400px 이하에서 가운데 칸을 **시계 위 / 빠른 칩 아래(줄바꿈 허용)** 로 바꾸고, 다이얼 칸을 50px 로 줄이며 칸 사이 `column-gap: 8px` 을 두었습니다. 이제 실측 간격 **360px 42px · 390px 72px · 320px 96px**, 겹침 0입니다.
- `tools/test_v3121.py` G4 가 320·360·390 세 폭에서 칩·다이얼 사각형 교차와 간격을 검사합니다.

### ✅ 검증
- 신규 `tools/test_v3121.py` — **로컬 54/54 · Vercel 60/60** (A 파일 6 · B 데이터 9 · C 라이브 7 · D 도감 10 · E 상세 4 · F 학습관 8 · G 화면 5 · H 실서버 자산 6).
- 회귀(실서버): `test_v3120` **48/48**(판·sw 검사를 이번 판 기준으로 고침) · `audit_v3112_devices` **59/59** · `sweep_v399_live` **모바일 41/41 · 데스크톱 39/39**.
- 스크린샷 `/workspace/screenshots/v3121/` — 390·1280 × 라이브 그림 ON, 「천칭」 별자리 카드, 전체 도감 색 포인트, 베가 상세(절대등급·다른 이름·컬러 DSS2), Q&A 100, 천문학자별, 실험실, `skymap-dock-360.png`·`skymap-dock-390.png`(「지금」·다이얼 간격).
- 두 주소 갱신: `sw.js` **2026-12-10.1** · 앱 **PARALLAX v3.121**.

### 남긴 판단 / 참고
- 별자리 그림 3종(푸피스·벨라·뱀)은 원본 그림이 없어 선만 보입니다. 필요하면 다음 회차에 그 3종을 직접 그려 넣을 수 있습니다.
- HYG 색인(5.6MB, gzip 약 1.3MB)은 **검색을 처음 할 때** 받습니다. 첫 검색이 조금 늦고, 그 뒤로는 캐시됩니다.
- 별자리 카드는 검색 결과 맨 위 6개까지만 붙입니다(같은 별자리 별이 수백 개 나와도 카드가 목록을 덮지 않게).
- **실기기(iPhone) 확인은 이번에도 없습니다.** 별자리 그림·2×2 탭·탭바 스와이프는 터치·캔버스라 다음에 홈 화면 앱으로 열어 확인해 주시면 확정됩니다.

## 2026-12-09 업데이트 (41.0) — 📱 v3.120 홈 화면 앱 상단 여백·상태바 정리 · 「중앙까지 N°」 · 구름·비를 반영한 추천 배지 · 「v3.120」

2026-12-09 23:50, 남현님이 아이폰 16 Pro 홈 화면 앱(PWA `standalone`) 실기기 스크린샷 네 장(`IMG_2790` 라이브 하늘 · `IMG_2791` 전천 지도 · `IMG_2792` 찾기 안내 · `IMG_2793` 추천 카드)으로 네 가지를 제보해 한 회차에 고쳤습니다.

### ① 상단 여백 — 48px + 상태바 2배(166px)가 12px + 상태바(71px)로 (v3.120)
- **원인**: `layout-mobile.css` 의 standalone 두 블록(`@media (display-mode: standalone)` · `[data-standalone="1"]`)이 `main > section[data-view]` 에 `34px + inset`, `.section-hero` 에 `14px + inset` 을 **각각** 넣어 상태바 안전영역이 두 번 더해졌습니다. 아이폰 16 Pro(inset 59px)에서 **48 + 2×59 = 166px** 이 비었습니다(실기기 스크린샷 실측: 첫 글자 y=168).
- 이제 `main > section[data-view]` 에 `calc(12px + var(--sat-top))` **한 번만** 넣고 `.section-hero` 의 top padding 은 0 으로 뒀습니다. `.section` 의 68px top padding 도 이 규칙이 덮어씁니다.
- 실측(390×844 · 360×780 · `data-standalone="1"` · `--sat-top: 59px`): 전천 지도·오늘 밤·도감 모두 **첫 내용 y = 71~72px**(상태바 59 + 12). 이전 166~168px 대비 **96px 줄었습니다**.

### ② 상태바 — 단색 띠 → 아래로 사라지는 그늘 (라이브 포함, v3.120)
- 예전 `body::before` 는 `#070b14` **단색** 띠를 inset 높이만큼 덮어, 아래 본문의 푸른 그라데이션과 색이 달라 inset 경계에 가로줄이 보였습니다. 라이브 화면에서는 `display: none` 으로 감춰 두어, 캔버스 위로 올라온 상태바 자리가 **애매하게 흐려** 보였습니다(iOS 가 상태바 자리의 스크롤 가장자리를 흐리게 처리).
- 이제 모든 화면에서 같은 그늘을 **한 번만** 깝니다 — `height: inset + 12px`, `linear-gradient(180deg, #05070f 0%, #05070f 56%, rgba(5,7,15,0) 100%)`. 56%까지는 불투명해 스크롤한 글이 상태바 밑으로 비치지 않고, 마지막 44%에서 투명해져 **경계선이 보이지 않습니다**. 라이브 하늘도 같은 그늘을 써서 캔버스 위 상태바가 번지지 않습니다(무대는 여전히 y=0, HUD 칩은 inset+10px). 그늘의 z-index 는 **90** — 화면 내용 위, 모달(100)·서랍(120)·더보기(130) 아래라 시트를 열면 시트가 앞에 옵니다.
- 레드라이트 모드는 `#0b0201` 그늘로 바뀝니다.
- 상태바 inset 을 `styles.css :root` 의 **`--sat-top`** 한 변수로 모았습니다(레이아웃 규칙·모달·시트 모두 `var(--sat-top)`). 기기 없이 헤드리스에서 `--sat-top: 59px` 만 넣으면 아이폰 16 Pro 상태바 자리를 그대로 재현할 수 있어, 이번 회차 검증도 그렇게 했습니다.

### ③ 찾기 안내 「남은 6°」 → 「중앙까지 6°」 (v3.120, 남현님 제보)
- `app.js` 조준 안내 문구를 `시야 안 · 남은 N°` / `시야 밖 · 남은 N°` → **`시야 안 · 중앙까지 N°`** / **`시야 밖 · 중앙까지 N°`** 로 바꿨습니다. 기준이 화면 한가운데(초록 조준점)라는 점이 문구에 드러납니다.
- 사용 설명서의 「라이브뷰에서 찾기」 줄도 「화살표와 **「중앙까지 몇 도」**가 뜹니다」로 맞췄습니다.

### ④ 추천 배지 — 구름이 많으면 「고도 좋음 · 흐림」 (v3.120, 남현님 제보 「오늘 구름 많아서 지금 보기 좋지 않아」)
- 예전에는 천체 고도(25° 이상)만 보고 `지금 좋음` 을 붙여, 구름이 덮인 밤에도 카드 10장이 모두 「지금 좋음」이었습니다.
- `nowSkyLabel(c)` 를 새로 두어 **오늘·시각 지정 없음(지금)** 이고 예보가 있을 때만 실제 기상을 읽습니다.
  - 비·눈(시간 강수 0.1mm 이상 또는 강수확률 60% 이상) → **`고도 좋음 · 비`**
  - 구름 85% 초과(흐림) → **`고도 좋음 · 흐림`**
  - 구름 50% 초과~85%(구름 많음) → **`고도 좋음 · 구름 많음`**
  - 그 아래(맑음·조금 구름) → 예전처럼 **`지금 좋음`**
- 미래 날짜·다른 시각·예보 없음(요청 실패·범위 밖)에는 예전과 똑같이 고도만 봅니다.
- 예보가 첫 렌더보다 늦게 도착하면 카드가 「지금 좋음」으로 남아 있던 문제도 함께 고쳤습니다 — `refreshWeather()` 콜백이 `renderTargets(c)` 를 다시 부릅니다.

### ✅ 검증
- 신규 `tools/test_v3120.py` — **로컬 44/44 · Vercel 실서버 48/48**. 파일 13 · 화면 18(390·360 × 전천 지도·오늘 밤·도감: 첫 내용 71~72px · 넘침 0 · 콘솔 오류 0 · 그늘 inset+12) · 라이브 4(무대 y=0 · 칩 69px · 그늘) · 찾기 안내 2(`시야 밖 · 중앙까지 89° · 지평선 아래`) · 날씨 배지 6(흐림·비·구름 많음·맑음·예보 없음·TOP 3) · 두 주소 4.
- 회귀(모두 Vercel 실서버): `audit_v3112_devices` **59/59** · `test_v3117` **90/90** · `test_v3119` **49/50** · `test_v3118` **55/56** · `test_live_guide` **ALL OK**.
- 남은 실패 2건은 앱 결함이 아니라 검사 쪽 문제입니다.
  - `test_v3119` D4 — 띠 끝의 실제 고도가 21.6°로, 검사에 박아 둔 허용 범위(19.8~21.5°)를 **0.1° 넘었습니다**(5분 표본). 배포 전 v3.119 실서버에서도 **같은 값으로 실패**했습니다.
  - `test_v3118` E1 — 개발자 통계 기대값(64→62·13→11·640→638)이 그사이 쌓인 실서버 Supabase 숫자와 달라졌습니다(화면은 표본을 빼고 62·4.4·13·638). 표본 걸러 보기 자체는 동작합니다.
  - `test_live_guide` F 는 밤(00시 이후)에 돌리면 첫 카드가 태양이라 지평선 아래여서 늘 FAIL 이던 검사입니다 — v3.113 부터 그때는 「방향 도착」이 맞는 문구라 **두 문구를 모두 받게** 고쳤습니다(앱 결함 아님).
- `test_v3119` A1 은 판 번호(`v3.119`)를 박아 둔 검사라 v3.120 에서 깨져, **형식 검사(v3.119 이상)** 로 바꿨습니다.
- 스크린샷 — `/workspace/screenshots/v3120/390-skymap-top.png`(지도 상단, 첫 내용 y=72) · `360-skymap-top.png` · `390-today-top.png` · `390-live-top.png`(라이브 상태바 그늘) · `390-live-guide-inview.png`(「시야 안 · 중앙까지 8° · 지평선 아래」) · `390-badge-cloud.png` · `390-badge-rain.png` · `390-badge-mid.png` · `390-badge-clear.png` · `el-targets-cloud.png`(추천 카드 열 장이 모두 「고도 좋음 · 흐림」).
- 두 주소 모두 **PARALLAX v3.120 · sw 2026-12-09.11**(HTTP 200) — Vercel · GitHub Pages.
- `sw.js` `VERSION` **2026-12-09.11** · 앱 **PARALLAX v3.120** · 커밋 `eb576b4`.

### 남긴 판단 / 참고
- 상단 여백을 **12px** 로 잡은 이유: iOS 큰 제목 화면의 상태바 아래 여백(8~12px)과 같은 결. 0px 이면 제목이 상태바에 붙어 보이고, 20px 을 넘기면 다시 「부자연스러운 여백」이 됩니다.
- 상태바를 **단색 대신 그라데이션**으로 둔 이유: 색이 다른 단색 띠는 inset 경계에 가로줄을 만들고, 그 아래로 스크롤한 글이 비치는 것도 막지 못합니다(iOS 가 그 자리를 흐리게 처리해 더 애매해집니다). 그늘은 경계가 없고, 상태바 자리를 덮어 흐림이 생겨도 균일한 어둠으로 보입니다.
- **실기기(iPhone) 확인은 이번에도 없습니다.** 상태바 자리·여백은 iOS Safari 의 스크롤 가장자리 흐림과 겹치는 부분이라, 다음에 남현님이 홈 화면 앱으로 열어 확인해 주면 확정됩니다.

## 2026-12-09 업데이트 (40.9) — 🌙 v3.119 「밤 사이 보이는 시간」 띠 · 추천 배지 줄바꿈 · 화면 전환 슬라이드 · 「v3.119」

2026-12-09 22시 야간 대규모 점검 회차입니다. 오늘 밤 화면에서 **"이 천체를 밤 몇 시에 보면 되는가"**를 바로 답하도록, 일몰→일출 사이 **고도 20° 이상인 구간**을 막대로 그렸습니다. 남현님 요청으로 화면 전환에 짧은 슬라이드+페이드를 넣고, 360·390px에서 두 줄로 쪼개지던 추천 배지도 고쳤습니다.

### ① 「밤 사이 보이는 시간」 띠 — 오늘 밤 TOP 3 · 추천 천체 카드 · 상세 창 (v3.119)
- `astro.js` **`nightSpan(body, raH, decD, lat, lon, sunset, sunrise, minAlt)`** — 일몰부터 일출까지 **5분 간격**으로 고도를 훑어 `minAlt` 이상인 **가장 긴 구간**과 그 구간의 최고 고도·시각을 돌려줍니다. 별·성운은 고정 좌표로, **행성·달은 그 시각 실제 위치**(`altitudeOf`)로 셉니다. 1분 간격 훑기와 비교해 구간 시작·끝이 1~3분 이내입니다.
- 화면 세 곳에 같은 띠를 붙였습니다.
  - **오늘 밤 요약 TOP 3** — 이름·방위 아래 줄에 막대와 `17:39–04:34`.
  - **추천 천체 카드(10개)** — 카드 아래 전체 폭 막대.
  - **천체 상세 창** — `🌙 오늘 밤 보이는 시간 [고도 20° 이상]` + 전체 폭 막대 + `17:39–04:34` + 양 끝 `일몰 17:14` / `일출 07:36`. 지금 시각이 밤 안이면 흰 세로줄(`지금`)을 함께 그립니다.
- 세 가지 상태를 구분합니다. ① 고도 20° 이상 구간이 있으면 금색→청록 막대. ② 20°까지 못 오르면 **옅은 막대 + `지평선 위 20:31–23:36`**(툴팁·읽기 문구에 「고도 20°에는 못 미침 · 최고 …」). ③ 이 밤에 아예 뜨지 않으면 `이 밤엔 지평선 아래`. 밤 전체가 20° 위면 `밤새 보임`.
- 막대에는 읽기용 `aria-label`(예: `오늘 밤(일몰 17:14~일출 07:36) 고도 20° 이상: 17:39–04:34`)과 같은 `title` 툴팁이 붙습니다.
- **계획 공유 문구**도 `⭐ 추천: 1) 플레이아데스 성단 (남동 75° · 17:39–04:34 보임) …`처럼 시간을 함께 적습니다.
- 사용 설명서(`#manual`) 「야외에서 알아 두면 좋은 것」에 한 줄, 추천 패널 머리에 `막대는 오늘 밤 고도 20° 이상 시간`을 넣었습니다(조작 사전 개수 14·6·9는 그대로).

### ② 추천 카드의 「지금 좋음」 배지가 두 줄로 쪼개지던 것 (v3.119)
- 390px에서 `지금 좋음` 배지가 **높이 39.6px(두 줄), 폭 146~178px**로 부풀어 `지금 좋` / `음`으로 갈라졌습니다(360px 1개, 390px 2개). `white-space: normal`과 `layout-mobile.css`의 `max-width: 44%`가 겹친 탓입니다.
- `.state-tag`·`.flag`에 `white-space: nowrap`을 넣고 모바일 덮어쓰기를 지웠습니다. 이제 배지는 한 줄(폭 60px 안팎)입니다.
- 같은 김에 TOP 3를 격자로 바꾸면서 모바일에서 `남동 73°`가 세로로 쪼개지던 것도 함께 고쳤습니다(폭 16px → 37px, 한 줄).

### ③ 화면 전환 — 220ms 슬라이드 + 페이드 (v3.119, 남현님 요청)
- `main > section[data-view].is-active` 전환 모션을 `viewIn .18s ease-out`(4px) → **`.22s cubic-bezier(.22, 1, .36, 1)` + `translateY(10px)` + opacity 0→1**로 바꿨습니다. 세로 이동만 써서 가로 넘침이 생기지 않습니다.
- `prefers-reduced-motion: reduce`에서는 `animation: none`으로 끕니다(전역 규칙과 별도로 명시).

### ✅ 검증
- 신규 `tools/test_v3119.py` — **로컬 50/50 · Vercel(실서버) 50/50**(GitHub Pages 는 같은 검사의 H 항목에서 v3.119·sw 확인).
  파일 11 · 천문 6(1분 훑기 대조 1~3분 · 북극성 밤새 · 안 뜨는 별 · 목성 실제 위치) · 5뷰포트 화면 15 · 상세 창 5(띠 시작·끝 고도 20° 경계) · 공유 문구 1 · 낮은 위도 2 · 전환 모션 3 · 두 주소 4.
- 실서버 전 화면: Vercel **모바일 390 41/41 · 데스크톱 1280 39/39**(콘솔 오류 0 · 가로 넘침 0 · 자체 자산 실패 0), `audit_v3112_devices` **59/59**(360·390·768·1024·1280 × 17화면 + 클릭 흐름).
- 회귀(모두 Vercel 실서버): `test_v3117` **90/90** · `test_v3116` **19/19** · `test_v3115` **51/51** · `test_v3118` **56/56**.
- 도구 정합성 2건(사이트 결함 아님): `test_v3118` A3 이 `v3.118`을, `test_v3116` A3 이 README 의 판 번호를 박아 두어 배포마다 깨지던 것을 **형식 검사**로 바꿨습니다.
- 두 주소 모두 **PARALLAX v3.119 · sw 2026-12-09.10**(HTTP 200).
- `sw.js` `VERSION` **2026-12-09.10** · 앱 **PARALLAX v3.119**.
- `/api/gaia` **200 · 2.5초 · DR4(esa-dr4) 200별** · `/api/sat` 첫 호출 502(**상류 대기열**) 뒤 재시도 200(0.28초·0.06초 캐시).
- 스크린샷 — `/workspace/screenshots/v3119/ph390-top3.png`(TOP 3 띠) · `ph390-targets.png`(카드 10장 띠) · `ph390-detail.png`(상세 창 띠) · `ph390-low-lat.png`(위도 −50 옅은 띠) · `desk1280-top3.png` · `desk1280-targets.png`.

### 관측 명소 34곳 URL 전수 점검 (`tools/check_sites_urls_1201.py`)
- **정상 29 + 방화벽 차단 3 + 확인 불가 2** → `data.js` 수정 없음(12-04 이후 동일).
  - 방화벽 차단(이 환경 IP): 영양 반딧불이 · 영천 보현산 · 제주별빛누리.
  - 확인 불가: **강화 마니산**(200 이지만 `meta refresh → /error/errorDeny.jsp`) · **김해천문대**(HTTP 45초 타임아웃).

### 공유 게시판 · 「내가 찍은 하늘」 (Supabase GET · anon 키)
- `pending_moderation_count()` **board_posts 0 · board_comments 0 · sky_photos 0** — 정리 대상 없음.

### 남긴 판단 / 참고
- 띠의 기준 고도를 **20°**로 정한 이유: 지평선 근처는 대기 소광·건물·나무로 실제로 잘 안 보이고, 이 앱의 추천 엔진도 `지금 좋음`을 25°로 잡습니다. 20° 아래는 옅은 막대로만 알려 줍니다.
- 띠는 **5분 표본**이라 시작·끝이 실제 20° 통과보다 최대 5분 늦거나 이릅니다(1분 훑기 대조 1~3분). 문구는 분 단위로만 적습니다.
- **실기기(iPhone) 확인은 여전히 없습니다.** 이번 변경은 화면 표시·CSS·전환 모션이라 위험 낮음.

## 2026-12-09 업데이트 (40.8) — 🧹 v3.118 대청소 + 업그레이드: DR4 우선 조회 한 길로 · 캐시 이름 PARALLAX · 검사 표본 걸러 보기 · 설명서·툴팁·이름표 다듬기 · 「v3.118」

2026-12-09 저녁, 남현님 요청 「대청소 + 업그레이드 풀코스」입니다. 새 기능을 더 얹기보다, 지난 회차에 남긴 두 길(서버 DR3 폴백과 브라우저 DR3 직접 조회)과 옛 이름·검사 표본을 정리하고, 초보자가 버튼 뜻을 알 수 있게 했습니다.

### ① Gaia 조회는 이제 한 길 — 서버(DR4 → DR3)가 1순위, 브라우저 직접 조회는 마지막 수단
- 예전(v3.104~117)에는 `/api/gaia` 가 1.2초만 조용해도 브라우저가 Harvard VizieR(`I/355/gaiadr3`)를 **병렬로** 띄웠습니다. 서버가 곧 DR4 로 답할 구역에서도 먼저 온 DR3 가 화면에 먼저 그려져, 카드의 「Gaia DR4」 표기와 실제 데이터가 어긋날 수 있었습니다.
- v3.118 `deep.js` — `queryCone()` 은 **`/api/gaia` 하나만** 기다립니다. 서버가 502·타임아웃으로 실패했거나 `/api` 가 없는 판(GitHub Pages 오프라인 등)일 때만 `directCone()`(VizieR asu-tsv DR3 경쟁 → Heidelberg TAP DR3 순차)으로 내려갑니다. 표기(`rel`)는 언제나 실제로 답한 카탈로그를 따릅니다.
- 서버는 스스로 9초 안에 DR4 또는 DR3 로 답하므로(`HARD_MS`) 늘어나는 대기는 한정됩니다. `rv=` 판 번호를 `3118` 로 올려 예전 판이 박아 둔 CDN 응답을 건너뜁니다.

### ② `/api/gaia` 진단·오류 안내·빈 결과 캐시
- `&diag=1` — 어느 상류(ESA DR4 · Heidelberg DR4 · Heidelberg DR3 · Harvard/CDS VizieR)가 몇 ms·어떤 상태로 답했는지 응답 `diag.trace` 에 담습니다. 진단 응답은 캐시하지 않습니다. 개발자 창 「API 연결 점검」이 이 모드로 부릅니다.
- 상류 전멸 502 에 `detail`(사람이 읽는 이유) · `retry_after: 20` · 헤더 `Retry-After: 20` · `X-Gaia-Error` 를 붙였습니다.
- **별 0개인 정상 응답은 1시간만 캐시**합니다(전에는 하루). 상류가 잠깐 빈 답을 준 구역을 24시간 빈 하늘로 굳히지 않게.
- 좌표 오류 400 은 어느 값이 틀렸는지 `field`(`ra`/`dec`)와 함께 안내합니다. 쿼리 기준 주소도 옛 `byeolneoul.vercel.app` → `parallax-kr.vercel.app` 로 정리했습니다(동작은 같음).

### ③ 옛 이름(별너울) 잔재 정리 — 서비스 워커 캐시까지 PARALLAX
- `sw.js` 캐시 이름을 `byeolneoul-core-…` → **`parallax-core-…`**(assets·data 포함), `VERSION` **2026-12-09.7**. `activate` 에서 `KEEP` 밖 캐시와 함께 **옛 접두사 `byeolneoul-` 캐시도 지웁니다**. 담는 파일·전략은 그대로라 오프라인 동작은 같고, 첫 방문에서 코어 파일을 한 번 더 받습니다.
- 코어 목록에 빠져 있던 `mypage.js` · `hist.js` · `live-fav.js` · `live-find.js` 를 넣어 오프라인에서도 마이페이지·즐겨찾기 찾기가 뜨게 했습니다.
- 덤으로 찾은 결함: 예전 `activate` 는 `byeolneoul-gaia-v1`(deep.js 가 받아 둔 Gaia 구역 캐시)도 KEEP 밖이라 **서비스 워커가 새로 설치될 때마다 지웠습니다**. v3.118 부터 `LEGACY_KEEP` 으로 이 캐시는 남깁니다 — 같은 구역을 다시 조회하지 않게.
- 남긴 것과 이유: Hugging Face 타일 저장소 `lucasorange0302/byeolneoul-gaia`(외부 주소라 이름을 바꾸면 428MB 타일이 끊김) · Cache API `byeolneoul-gaia-v1`(이름을 바꾸면 사용자가 받아 둔 구역 캐시가 사라져 다시 조회) · 옛 주소 안내판 `별너울지도.html`·`별밤지도.html`(404 방지) · 예약어 목록 `quiz.js`(옛 이름 그대로만 막는 규칙). 셋 다 화면에 보이지 않는 호환용입니다.
- AI 요청의 `referrer: 'byeolneoul'` → `'parallax'` (`space-ui.js` · `api/ask.js`).

### ④ 검사 표본(probe-*)이 통계를 흐리지 않게 — 기록·표시·정리 3단
- **기록**: `telemetryAllowed()` 가 `navigator.webdriver` 에 더해 HeadlessChrome·Playwright·Puppeteer UA, `?probe=`/`#probe` 표식, `localStorage bw.dev.noTelemetry=1` 스위치까지 봅니다.
- **표시**: 통계 탭이 `dev_dashboard_stats` 합계에서 관리자 SELECT 로 읽은 표본 행(세션·방문자 키가 `probe-`·`test-` 등으로 시작)을 **뺀 숫자**를 보여 줍니다(일별·시간대·기기·기능·오늘·누적 전부, 음수는 0으로 막음). 읽지 못하면 RPC 숫자 그대로 + 상태만 표시합니다.
- **정리**: 「🗑 표본 지우기」는 관리자가 누르고 확인했을 때만 DELETE 를 보냅니다. 서버 권한상 0건이면 Supabase SQL Editor에서 실행할 SQL 을 화면에 보여 줍니다(자동 삭제 없음).
- ⚠️ 이번 회차에서는 **DB 에 이미 들어간 표본을 직접 지우지 못했습니다** — Supabase 관리자 JWT/서비스 키가 이 작업 환경에 없습니다. 화면 도구 또는 아래 SQL 로 정리할 수 있습니다.

### ⑤ 초보자 안내 · 툴팁 · 이름 통일
- **「🎯 라이브뷰에서 찾기」** 버튼 8곳(도감 카드·전체 도감·상세 창·별자리·명소·라이브 정보 카드)과 🔍 찾기 결과에 `title="이 천체가 있는 방향으로 라이브 하늘을 돌려 화살표로 안내합니다"` 를 붙였습니다.
- 처음 한 번(브라우저마다) 「🎯 화살표를 따라 폰을 돌리면 … 안내 바의 ✕ 로 끕니다」 토스트로 뜻을 알려 줍니다(`bw.aim.hint.v1`).
- **용어 통일** — 자이로 우선 안내 문구의 옛 이름 「🎯 방향 맞추기」를 실제 버튼 이름 **「🧭 나침반 맞추기」** 로 고쳤습니다. 빠른 실행 🧭 버튼에도 같은 설명 툴팁을 넣었습니다.
- **사용 설명서(`#manual`)** — 라이브 조작 사전에 「🎯 라이브뷰에서 찾기」 항목, 공통·편의에 「비밀번호 보기·찾기」와 「로그인·마이페이지」를 넣었습니다(라이브 14 · 지도 6 · 공통 9). 개발자 전용 창은 이용자 설명서에 넣지 않았습니다(관리자 전용).

### ⑥ 라이브 하늘 이름표 가독성
- 화면 오른쪽·아래 끝에 걸린 이름이 캔버스 밖으로 잘리던 것(데스크톱 「여성…」)을 안쪽으로 당겨 고쳤습니다.
- 은하수·별이 빽빽한 곳에서 이름이 묻히지 않게 이름표 뒤에 옅은 판(밤 `rgba(3,6,14,.42)` · 레드 `rgba(22,3,1,.42)`)을 깔았습니다. 검은 하늘에서는 거의 보이지 않고 밝은 띠 위에서만 대비가 올라갑니다.

### ⑦ AI 도우미 한도 안내 — 「붐벼서」 대신 사실과 남은 초 (2026-12-09 저녁 추가 요청)
- 예전 문구는 `무료 AI가 잠시 붐벼서(약 1분에 한 번) 내장 도우미가 답합니다` 였습니다. 실제로는 **제공자(Pollinations)가 HTTP 429/402로 요청을 거절**한 것이고, 다시 되는 시각은 응답 헤더 `Retry-After`(초)로 옵니다. 두루뭉술한 표현을 없애고 확인된 값만 적습니다.
- `space-ui.js` — `askDirect` 가 402/429 에 상태 코드와 `Retry-After`(헤더 또는 본문 `retry_after`)를 읽고, `askServer` 도 `/api/ask` 의 `Retry-After`·`retry_after`·`scope` 를 읽습니다. 거절이면 그 초만큼 **이 브라우저에서 다시 보내지 않고**, 남은 초를 1초마다 줄여 `#aiCool` 줄과 보내기 버튼(`42초`)에 표시합니다. 제공자가 대기 시간을 안 알려주면 **우리가 정한 30초**를 쓰되 “안내되지 않아 이 브라우저에서 30초간”이라고 사실대로 적습니다.
- 하루 15회 한도는 **기기**와 **IP**를 구분합니다. 기기 한도는 “매일 0시(KST)에 다시 채워집니다 — 2시간 58분 뒤(00:00)”, 서버(IP) 한도는 서버가 준 초(없으면 0시까지 남은 초)를 “1시간 뒤”처럼 표시합니다. `0시까지 남은 초`는 `kstMidnightLeft()` 로 계산합니다.
- `api/ask.js` — 상류 `post()` 가 `Retry-After` 를 읽어 `fail(..., retry)` 로 넘기고, **429(IP 하루 한도)** 에 `scope:"ip" · retry_after(0시까지) · Retry-After` 헤더를, **503** 에 상류의 `retry_after`·`Retry-After` 를 붙입니다. `Access-Control-Expose-Headers: Retry-After` 로 브라우저가 읽을 수 있게 했습니다.
- 그 밖의 안내는 확인된 상태만 적습니다 — `🤖 AI 제공자가 답하지 못했습니다(HTTP 503)` · `🤖 AI가 빈 답을 보내 와서 내장 도우미가 답합니다`. 인사말도 “무료 AI가 붐빈 때” → “무료 AI 제공자(Pollinations)가 요청을 거절(HTTP 429)하면”으로 고쳤습니다.
- `tools/shot_ai_v372.py` — “약 45초에 1회” 가정을 지우고, 화면에 뜬 남은 초를 읽어 그만큼만 기다립니다. 질문 예시도 개인 지역(오산) 대신 서울로 바꿨습니다.
- `tools/test_v372.py` F3b — 리브랜딩 뒤 배지 이름(`패럴랙스 AI`)으로 정비.
- 신규 검사 `test_v3118` K1~K9 — Retry-After 42초 → “42초” · 남은 초 감소(41→38) · 쉬는 동안 재요청 0 · 헤더 없음 → “안내되지 않아 30초간” · 서버 3600초 → “1시간” · 기기 한도 → “0시까지 2시간 58분” · 화면에 “붐벼서” 없음.

### ✅ 검증 (2026-12-09 20:40)
- 신규 `tools/test_v3118.py` — **로컬 53/53 · Vercel 56/56 · GitHub Pages 53/53**. (Vercel 만 `/api/gaia` 3검사 추가)
  파일 11 · 네 판 2 · 설명서 3 · 툴팁·첫 안내 4 · 표본 걸러 보기 6 · 기록 가드 4 · 서비스 워커 4(parallax-core 생성·옛 캐시 삭제·gaia 캐시 보존) · **AI 한도 안내 9(Retry-After 42초·남은 초 감소·재요청 0·30초 폴백·IP 3600초·기기 0시)** · API 3 · 5뷰포트 넘침 5 · 스크린샷 2.
- `test_v372` — F1~F8(AI 폴백·한도·직접 호출)·G1~G6(판·파일) **전부 통과**(Vercel·로컬). G 는 v3.83 고정 표기를 README 최신 판과 비교하도록 정비.
- 기존: `audit_v3112_devices` **59/59**(Vercel, 5뷰포트 17화면+흐름) · `sweep_v399_live` **m390 41/41 · d1280 39/39**(콘솔 오류 0 · 가로 넘침 0 · 자체 자산 실패 0) · `test_v3117` **90/90** · `test_v3116` **19/19** · `test_v3115` **51/51** — 모두 Vercel 실서버.
- `/api/gaia` — **200 · 3.0초 · DR4(esa-dr4) 60별**, `diag=1` 흔적 `heidelberg 400(1.0초) → esa-dr4 200(3.0초)` · `no-store` · 좌표 오류 **400 `field=ra`**.
- HTTP — `parallax-kr.vercel.app` **200** · `lucasorange0302.github.io/parallax/` **200** · 옛 `byeolneoul.vercel.app` **200**.
- 스크린샷 — `/workspace/screenshots/v3118/v3118-live-desk.png`(이름표 판) · `v3118-live-phone.png` · `v3118-ai-429.png`(AI 한도 42초·남은 초 40초) · `v3118-ph390-manual.png` · `v3118-desk1280-manual.png`.
- `sw.js` `VERSION` **2026-12-09.9** · 앱 **PARALLAX v3.118**.

---

## 2026-12-09 업데이트 (40.7) — 🔑 로그인·회원가입·개발자 로그인 창의 비밀번호 「보기/숨기기」 눈 버튼 · 「비밀번호 찾기」 재설정 메일 → 새 비밀번호 설정 · 「v3.117」

2026-12-09 저녁, 남현님 요청입니다. 로그인 창에서 비밀번호를 눈으로 확인하며 칠 수 있게 하고, 비밀번호를 잊었을 때 스스로 새 비밀번호를 정할 길을 냈습니다.

### ① 비밀번호 칸 안쪽 눈 모양 버튼(보기/숨기기)
- 로그인·바로 회원가입·🛡️ 개발자 로그인 세 창이 함께 쓰는 `#auPw` 오른쪽에 `#auPwToggle`(`type="button"`)을 넣었습니다. 기본은 `type="password"`(가림) · `aria-label="비밀번호 보기"` · `aria-pressed="false"`.
- 누르면 `type="text"` 로 바뀌어 **작성 중인 비밀번호가 그대로 보이고**(값 유지 · 커서 위치 유지), 아이콘이 눈 뜬 모양 ↔ 사선 그은 눈으로 바뀌며 `aria-label="비밀번호 숨기기"` · `aria-pressed="true"` 가 됩니다. 다시 누르면 가림으로 돌아갑니다.
- **탭을 바꾸거나(로그인 ↔ 회원가입) 창을 닫았다 다시 열면 늘 가림 상태로 초기화**합니다. 방금 적은 비밀번호가 화면에 남지 않게 하기 위해서입니다.
- 버튼은 `type="button"` 이라 폼을 제출하지 않고, 터치 영역 **44×44px**, 입력칸 오른쪽 여백 **52px** 로 글자가 버튼 밑으로 들어가지 않습니다. 입력 글자는 360·390 폰에서도 16px(iOS 확대 없음)로 유지합니다. 폰 전용 `layout-mobile.css` 의 `.field input` 규칙이 더 세서 여백을 12px 로 덮어쓰던 것을 `html[data-layout] .au-card .au-pw-wrap input` 으로 다시 잡았습니다.

### ② 비밀번호 찾기 → 재설정 메일 → 새 비밀번호 설정
- 로그인 창 비밀번호 칸 아래 **「비밀번호를 잊으셨나요?」** → 재설정 화면으로 바뀝니다. 로그인 창에 적던 이메일이 자동으로 채워집니다.
- `재설정 메일 보내기` → Supabase Auth `POST /auth/v1/recover?redirect_to=<지금 주소>` (`location.origin + location.pathname`). 성공하면 **"입력하신 이메일로 비밀번호 재설정 링크를 보냈습니다. 메일함(스팸함 포함)에서 링크를 눌러 새 비밀번호를 설정해 주세요."** 를 보여 주고 버튼을 잠급니다. 가입되지 않은 주소(404·422)도 같은 안내 — 어떤 이메일이 가입됐는지 알려 주지 않습니다. `로그인으로 돌아가기` 로 원래 창에 돌아갑니다.
- 메일 링크로 돌아오면(`#access_token=…&type=recovery`, PKCE `?code=…`, `?token_hash=…&type=recovery`) **주소창의 토큰을 화면을 그리기 전에 `history.replaceState` 로 지우고**, 「새 비밀번호 설정」 창을 저절로 띄웁니다. 새 비밀번호 칸에도 같은 눈 버튼(`#auNewPwToggle`)이 붙습니다.
- 6자 이상 · 두 칸 일치를 확인한 뒤 `PUT /auth/v1/user`(`Authorization: Bearer <복구 토큰>`, `{password}`)로 바꿉니다. 성공하면 그 세션을 저장해 **바로 로그인된 상태**가 되고, 링크가 만료됐으면(401·403) 「메일 다시 받기」로 새 링크를 받게 안내합니다.
- 요청은 Supabase 기본값(implicit)에 맞춰 `{ email }` 만 보내고 `redirect_to` 만 붙입니다 — 메일 링크가 `#access_token=…&type=recovery` 로 돌아와 **어느 브라우저에서 열어도** 이어집니다. 혹시 PKCE 형식(`?code=…`) 링크가 오면 이 브라우저에 남은 `code_verifier` 로 교환을 시도하고, 남아 있지 않으면 다시 받기로 안내합니다.
- ⚠️ 실제 메일 발송은 Supabase 대시보드의 **Site URL / Redirect URLs** 에 `https://parallax-kr.vercel.app` · `https://lucasorange0302.github.io/parallax/` 가 등록돼 있어야 링크가 열립니다(메인 에이전트가 확인·갱신).

### ✅ 검증
- 신규 `tools/test_v3117.py` — **90/90**(파일 7 · 세 창 보기 버튼 40 · 재설정 요청 9 · 복구 링크 16 · PKCE 4 · 만료 링크 2 · 360/390/1280 화면 8 · 실제 15번 터치 입구 2 외). 실제 메일·rate limit 을 쓰지 않고 `/auth/v1/recover`·`/auth/v1/user`·`/auth/v1/token?grant_type=pkce` 응답을 가로채 검증했습니다. **로컬 90/90 · Vercel 90/90 · GitHub Pages 90/90.**
- 회귀: `test_v3116` **19/19**(로컬·Vercel) · `test_v3115` **51/51**(로컬·Vercel) · `audit_v3112_devices` **59/59**(Vercel, 5뷰포트 17화면+흐름 — 첫 실행에서 태블릿 흐름 콘솔 오류 1건이 일시적으로 잡혀 재검 59/59).
- `sw.js` `VERSION` **2026-12-09.6** · 앱 **PARALLAX v3.117**.

---

## 2026-12-09 업데이트 (40.6) — 📈 개발자 창 「일별 접속」 그래프의 날짜가 하루 밀리던 것 · 요일별 집계도 하루 전 요일에 잡히던 것 · 「v3.116」

2026-12-09 18:00 야간 대규모 점검에서 찾았습니다. 오후에 만든 `v3.115` 개발자 전용 창을 실제 데이터 모양(오늘 접속 13·어제 27)으로 열어 보니 **KPI 는 「오늘 접속 13」인데 그래프의 마지막 칸은 어제(12/8)이고 오늘 막대가 아예 없었습니다.**

### ① 일별 접속 그래프의 x축이 하루 전 날짜였습니다
- 증상 — 14일 보기에서 x축이 `11/25 … 12/8` 로 끝나고(오늘 12/9 가 없음) 오늘 접속 막대가 그려지지 않았습니다. 7일·30일 보기도 모두 하루 전 날짜에서 끝났습니다. RPC `dev_dashboard_stats` 가 주는 `daily[].day` 는 **KST 날짜**(오늘 12/9)인데, 화면이 만드는 날짜 칸은 KST 자정을 `Date.parse(...+09:00)` 로 읽은 뒤 `toISOString()`(UTC)으로 찍어 **항상 하루 전**이 됐습니다. 그래서 오늘 행은 어느 칸에도 맞지 않아 사라지고, 어제 값이 마지막 칸에 그려졌습니다.
- 고침 — 날짜 칸을 만들 때 **+9시간을 더한 뒤** ISO 날짜를 만들고, 요일도 그 날짜 문자열(`T00:00:00Z`)에서 셉니다. 이제 마지막 칸이 오늘(12/9)이고 오늘 막대가 그려집니다. 계산식·RPC·서버 스키마는 그대로, 화면의 날짜 계산만 고쳤습니다.

### ② 「요일별 접속」이 하루 전 요일에 잡히던 것 (같은 원인)
- 12/9(수) 접속이 **화요일** 칸에 들어갔습니다. ①과 같은 UTC 변환 때문에 요일을 하루 전 날짜에서 셌기 때문입니다. ①의 고침으로 함께 해결 — 12/9 접속 13이 **수요일 · 접속 13회 · 하루 평균 6.5** 로 잡힙니다.
- 「가장 높은 날 접속」 캡션도 같은 배열을 쓰므로 함께 바로잡혔습니다(오늘 13 · 어제 27 → 27).

### 검사 도구 정합성 (사이트 결함 아님)
- `test_v3113` **B3** 이 「지평선 위」 대상으로 **달**을 고정해 두어, 18시 이후 달이 지평선 아래로 내려가면 정상 동작(「방향 도착 · 지평선 아래」)을 FAIL 로 찍었습니다(달 고도 −13.1°). 언제나 지평선 위인 **북극성**(서울 고도 37.6°)으로 바꿔 **21/21**.

### ✅ 검증
- 신규 `tools/test_v3116.py` — **19/19**(파일 3 · 일별 5 · 요일 3 · 7/30일 4 · 화면 4). **고치기 전 `v3.115` 실서버에서 같은 검사가 9건 FAIL**(마지막 칸 12/8·오늘 막대 없음·요일 빈칸)로 결함을 재현했고, 고친 뒤 **로컬 19/19 · Vercel 19/19 · GitHub Pages 19/19**.
- 회귀: `test_v3115` **51/51**(실서버) · `test_v3113` **21/21**(실서버) · `test_v3112` **42/42**(GitHub Pages) · `audit_v3112_devices`(360·390·768·1024·1280 × 17화면+흐름) **59/59**(첫 실행에서 태블릿 흐름 콘솔 오류 1건이 일시적으로 잡혀 재검 59/59) · `sweep_v399_live` Vercel **모바일 390 41/41 · 데스크톱 1280 39/39** — 콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0.
- 관측 명소 34곳 URL: **정상 29 · 방화벽 차단 3(이 환경 IP) · 확인 불가 2**(강화 마니산 meta refresh · 김해천문대 시간 초과) — `data.js` 수정 없음.
- 게시판·사진첩(Supabase `pending_moderation_count()`): **board_posts 0 · board_comments 0 · sky_photos 0** — 정리 대상 없음.
- `/api/gaia` **200 · 2.3초 · DR4(esa-dr4) 200별** · `/api/sat` **200 · 1.0초**.
- `sw.js` `VERSION` **2026-12-09.5** · 앱 **PARALLAX v3.116**.

---

## 2026-12-09 업데이트 (40.5) — 🛡️ 개발자 전용 창(승인 · 접속 통계 · 회원 명단 · 상태·디버그) · 「v3.115」

2026-12-09 오후, 남현님이 「개발 방향성을 잡기 좋은 운영 대시보드」로 만들어 달라고 한 회차입니다. **관리자 계정(lucasorange@naver.com)으로 로그인했을 때만** ☰ 더보기 → 마이페이지 바로 밑에 `🛡️ 개발자 전용 창` 이 생깁니다.

### ① 들어가는 곳 · 보이지 않는 방식
- ☰ 더보기 → 「내 계정」 묶음의 **마이페이지 바로 아래**에 항목이 붙습니다. 상단 헤더의 `🛡️ 개발자` 배지를 눌러도 같은 창이 열립니다.
- **일반 방문자·일반 회원에게는 버튼이 DOM 에 아예 만들어지지 않습니다.** `SkyAuth.isAdmin()` 이 참일 때만 `#moreDevLink` 를 만들고, 로그아웃·계정 전환(`storage` 사건·`onChange`)에서 즉시 지웁니다.
- `ParallaxDev.open()` 은 열기 직전에 한 번, `SkyAuth.boot()` 가 끝난 뒤에 또 한 번 관리자 여부를 확인합니다. 해시(`#dev`)로도 열리지 않고, 열려 있는 도중 관리자 세션이 아니게 되면 창이 스스로 닫힙니다. 기존의 버전 글자 15번 연속 터치 → `🛡️ 개발자 로그인` 입구는 그대로입니다.
- Supabase 쪽 권한은 서버가 다시 확인합니다 — `dev_dashboard_stats` · `dev_user_directory` 는 **익명 키로 부르면 `forbidden`** 입니다(직접 확인).

### ② 승인 대기 모음 (게시판 · 사진첩 사전 검토)
- `board_posts` · `board_comments` · `sky_photos` 의 `status=eq.pending` 을 한 번에 받아 글/댓글/사진으로 나눠 보여 줍니다(건수 칩 + 새로고침 + 탭 배지).
- 각 항목에서 **✅ 승인**(`PATCH status:'approved'`) · **🗑 삭제**(사진은 Storage 파일 → 표의 행 순서)를 바로 실행합니다. 처리 뒤에는 대기 목록·탭 배지와 **게시판(`ShareBoard.reload`)·사진첩(`SkyBoard.reload`)** 화면이 함께 최신화됩니다.
- 댓글에는 어느 글에 달린 것인지 제목을 붙여 판단을 돕습니다.

### ③ 접속 통계 — 판단용 도표 6종
- Supabase `site_visits` · `site_events` 에 기록하고, 관리자 RPC `dev_dashboard_stats(days_back)` 로 읽습니다.
- **일별 접속·순방문자 추이**(막대 = 접속 수, 선 = UV, **7/14/30일 전환**), **시간대별 패턴**(0~23시 KST, 피크 시간 강조), **요일별 접속**, **기기·화면 비율 도넛**(mobile/tablet/desktop), **인기 탭·기능 순위**(상위 16개, 비율 %), **커뮤니티·회원 활동 요약**(회원 글·사진·승인 대기).
- 기록 규칙 — 방문은 **탭 세션당 1행**(`sessionStorage` 중복 방지, 방문자는 `localStorage bw.vid.v1` UUID 로 일별 UV 집계), 화면 전환은 `views.js` 의 `parallax:view` 사건으로 세션당 한 번, Gaia 정밀 조회(`/api/gaia`)는 `gaia_lookup` 기능으로 한 번.
- **오염 방지** — `navigator.webdriver`(자동 검사)는 남기지 않고, 개발자 계정의 방문도 기본으로 빼 둡니다(상태·디버그 탭에서 켜고 끌 수 있음). 실패는 조용히 넘어가 사이트 동작에 영향이 없습니다.

### ④ 로그인·가입 회원 명단
- `dev_user_directory()` 로 닉네임 · 이메일 · 가입일 · 최근 로그인 · 작성 글/사진 수를 받아 **최근 로그인 순**으로 보여 줍니다(최대 200명). 검색칸으로 닉네임·이메일을 즉시 거를 수 있고, 상단에 총 회원·회원 글·회원 사진 합계가 나옵니다.

### ⑤ 상태 · 디버그
- 앱 판(`PARALLAX v3.115`) · 화면 모드 · 뷰포트 · DPR · 서비스 워커 상태 · 캐시 이름 · 실행 형태(앱/탭)와 **🧹 캐시 비우기 & 새로고침**.
- **API 연결 점검** — `/api/gaia` · `/api/sat` · Supabase RPC 를 실제로 호출해 **HTTP 상태 코드와 응답 시간(ms)을 막대 그래프로** 비교합니다(1.5초 초과는 노랑, 실패는 빨강).
- **센서·위치·저장소** — 관측 지역·좌표·위치 소스(GPS/직접 지정/기본값), 위치 권한, 방향 센서 지원과 현재 방위·고도, localStorage 키 수·용량(상위 10개), 설정 초기화(로그인 유지) 버튼.

### ⑥ 서버 쪽 계약
- 표·RPC 의 실제 모양은 `supabase/dev_console_v3115.md` 에 정리했습니다. `site_visits`(session_id · visitor_key · device_type · screen_mode · tab · user_id), `site_events`(session_id · event_type · event_name · device_type), RPC 2개(`dev_dashboard_stats`, `dev_user_directory`).

### ✅ 검증
- 신규 `tools/test_v3115.py` — **51/51**(파일 7 · 비로그인 차단 4 · 일반 회원 차단 4 · 관리자 진입 3 · 승인/삭제 6 · 통계 6 · 회원 명단 4 · 상태·디버그 4 · 기록 5 · 화면 6 · 해제 2). 390 · 768 · 1280 에서 **탭 4개 모두 가로 넘침 0 · 콘솔 오류 0**.
- 실제 Supabase 확인: `site_visits` · `site_events` 에 익명 INSERT **201**, `dev_dashboard_stats` · `dev_user_directory` 익명 호출 **400 forbidden**(관리자만).
- `sw.js` `VERSION` **2026-12-09.4** · 앱 **PARALLAX v3.115**.

---

## 2026-12-09 업데이트 (40.4) — 🏷 이름표가 맞닿아 한 낱말로 읽히던 라이브 하늘 · 「곧 뜸」→「뜨기 전」 · 더보기 메뉴 아이콘 중복 · 「v3.114」

2026-12-09 오후 2시 구석구석 점검에서 찾았습니다. 화면 코드가 아니라 **글자가 서로 붙어 읽히던 자리**와 **사실과 어긋난 낱말**을 고쳤습니다.

### ① 라이브 하늘에서 별 이름과 성운 이름이 붙어 한 낱말처럼 보이던 것
- 14:26 서울 라이브 하늘(방위 207°·고도 19°·시야 70°)에서 **「카우스 아우스트랄리스」**(별)와 **「나비성단」**(성단)이 딱 붙어 **「카우스 아우스트랄리스나비성단」** 으로 읽혔습니다. 이름표 자리를 잡는 겹침 검사가 상자 경계를 **0px** 로만 비교해, 경계가 스치면 통과했고 실제 글자 잉크가 서로 겹쳤습니다.
- 고침 — **같은 줄**(세로 중심 차 6px 이내)에 놓이는 이름표끼리만 좌우 **3px** 여유를 두고 겹침을 봅니다. 위아래로 나뉜 이름표는 종전과 같습니다. 이제 「카우스 아우스트랄리스」는 한 줄로 읽히고, 자리가 모자란 「나비성단」은 겹쳐 그리는 대신 빠집니다(지금까지의 겹침 처리와 같은 규칙).
- 확인 — 고정 시각(12-09 22:00) 7방향에서 이름표 수 **98개 → 98개**(줄어든 이름표 0) · 문제의 자리에서 두 이름표가 갈라짐(`screenshots/afternoon1209/crop-after.png`).

### ② 아직 지평선 아래인 대상을 「곧 뜸」이라고 하던 것
- 14:17 추천 천체 카드의 **목성**은 「곧 뜸 · 22:36 뜸」 — 지금으로부터 **8시간 뒤**에 뜨는데 「곧」이 붙었습니다(12:00 점검에서 「다음 회차 판단」으로 남긴 자리).
- 고침 — 상태 배지를 **「뜨기 전」** 으로. 뜻은 그대로(아직 지평선 아래, 뜨는 시각은 옆에 함께 표시)이고 어느 시각에 봐도 사실과 맞습니다.

### ③ ☰ 더보기 메뉴에서 아이콘이 두 번 보이던 두 항목
- 「🛰️ 🛰️ 자료관」·「🏆 🏆 우주 최고 기록관」 — 다른 33개 항목은 아이콘을 한 번만 보여 주는데 이 둘만 이름 앞에 같은 이모지가 또 있었습니다.
- 고침 — 이름에서 이모지를 빼고 아이콘 한 번만 남겼습니다(33항목 전수 확인 — 중복 0).

### 검사 도구 정합성 (사이트 결함 아님 — 3건)
- `test_live_guide` **F(도착 강조)** 가 계속 FAIL(잔차 7.8~8.5°)이던 원인을 찾았습니다. v3.92 부터 앱은 나침반(자북) 값을 **자북 편각**만큼 진북으로 옮기는데, 도구는 자세의 heading 을 **진북 방위**로 넣어 앱이 그 값을 한 번 더 보정했습니다 — 서울 편각 **−8.99°** 와 잔차가 정확히 같습니다. `__pose` 가 앱이 실제로 받는 값처럼 **자북(=진북 − 편각)** 으로 바꿔 넣게 고쳤고, **F 가 「중앙에서 0.0° · 도착 True · 링 픽셀 81」** 로 통과합니다.
- `audit_v3112_devices` 의 도감 상세 창 「🎯 라이브뷰에서 찾기」 검사가 v3.112 에 새로 넣은 `[data-obj-aim]` 을 목록에 넣지 않아 **정상 동작인데 FAIL** 이었습니다(버튼은 실제로 라이브로 이동 · 안내 「🎯 오리온 대성운 방향 도착 · 지평선 아래」). 선택자에 추가했습니다.
- `test_v3109` **L2·L3** 가 「2026-12-08 신월 다음 날」을 박아 두어 날짜가 흐르면 저절로 깨졌습니다 → 그날의 달 상태에 맞춰 두 표기(달 없는 밤 / 보통 밤)를 모두 받게 했습니다.

### ✅ 검증
- 신규 확인: `test_live_guide` **ALL OK**(F 포함) · `audit_v3112_devices` **59/59**(거짓 FAIL 2건 해소) · `dbg_1409_fixed` 이름표 98/98.
- 회귀: `test_v3113` **21/21** · `test_v3112` **42/42** · `test_v3111` **58/58** · `test_v3110` **63/63** · `test_v3109` **36/36** · `audit_v399_flows` **8/8** · `sweep_widths`(320~1280) 넘침·쪼개짐 0.
- 실서버 전 화면(`tools/sweep_v399_live.py`): Vercel **모바일 390 41/41 · 데스크톱 1280 39/39** — 콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0.
- 관측 명소 34곳 URL: 정상 29 · 방화벽 차단 3(이 환경 IP) · 확인 불가 2(강화 마니산 meta refresh · 김해천문대 시간 초과) — `data.js` 수정 없음.
- 게시판·사진첩(Supabase `pending_moderation_count()`): **board_posts 0 · board_comments 0 · sky_photos 0** — 정리 대상 없음(시드 1행씩 그대로).
- `sw.js` `VERSION` **2026-12-09.3** · 앱 **PARALLAX v3.114**.

---

## 2026-12-09 업데이트 (40.3) — 🎯 지평선 아래 대상 찾기 안내 · 같은 화면에서 금성 등급이 -4.6과 -4.2로 갈리던 것 · 「v3.113」

2026-12-09 낮 12시 정기 점검에서 찾았습니다. 오늘 09:00 점검 기록에 「다음 회차에 판단」으로 남겨 둔 문구 하나와, 정오 화면을 읽다가 눈에 들어온 등급 불일치 하나입니다.

### ① 지평선 아래 대상에 「찾았어요!」라고 알려 주던 것
- 정오에 라이브 하늘에서 🔍 **목성**을 찾아 그 방향으로 폰을 돌리면 안내 바가 **「찾았어요! · 지평선 아래」** 였습니다. 목성은 고도 −2°로 지평선 아래라 그 자리에는 아무것도 없는데, 「찾았어요!」가 먼저 눈에 들어옵니다. 안내 캔버스에도 **「🎯 찾았어요!」** 가 함께 그려졌습니다.
- 고침 — 지평선 아래면 **「방향 도착」**(안내 바는 뒤에 「· 지평선 아래」가 붙어 **「방향 도착 · 지평선 아래」**, 캔버스는 **「🎯 방향 도착」**)으로 적습니다. 방향은 맞았고 대상이 아래에 있다는 사실을 그대로 전합니다. 지평선 위 대상은 종전대로 **「찾았어요!」** 입니다.

### ② 같은 오늘 밤 화면에서 금성 등급이 −4.6과 −4.2로 달랐습니다
- 「오늘 밤」의 **지금 행성** 표는 그 시각 계산값(금성 **−4.6**, 목성 −2.3, 수성 −0.6)인데, 아래 **추천 천체 카드**는 카탈로그의 평균값(금성 **−4.2**, 목성 −2.2, 수성 −0.4)을 적고 있었습니다. 한 화면에서 같은 행성의 등급이 두 숫자로 보였습니다.
- 고침 — 추천 카드도 **그 시각 계산 등급**(`r.pos.mag`)을 씁니다. 표·카드·상세 창·공유 문구·AI 문맥이 모두 같은 값이 됩니다(+0.0등·−4.6등처럼 소수 한 자리 그대로).

### ✅ 검증
- `tools/test_v3113.py`(신규) — 파일 5(문구·계산 등급·네 판 v3.113·sw 판 형식·README) · 찾기 안내 4(**목성 −3.7° → 「방향 도착 · 지평선 아래」** · **달 24.9° → 「찾았어요!」** · 콘솔 오류 0) · 등급 4(390·1280에서 금성 −4.6 / 목성 −2.3 / 수성 −0.6이 표와 카드에서 같음, NaN 0) · 화면 8(390·1280 × 오늘 밤·라이브 넘침 0 · 콘솔 오류 0).
- 정오 천문 계산 대조(JPL DE421/Skyfield, 서울 12:11): 태양 고도 29.5°·적위 −22.8° · 달 고도 24.1° · 수성 31.2° · 금성 28.7° · 화성 3.4° · 목성 −2.0° · 토성 −19.6° — 앱 표와 일치. 행성 거리·시지름도 금성 0.483 AU·34.55″까지 같습니다. 일출/일몰 07:34/17:13(앱 07:36/17:14) · 천문박명 18:47~06:01(앱 18:47~06:02) · 다음 월출 12/10 08:46(앱과 동일).
- 실서버 전 화면(`tools/sweep_v399_live.py`): Vercel **모바일 390 41/41 · 데스크톱 1280 39/39** — 콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0.
- 관측 명소 34곳 URL: 정상 29 · 방화벽 차단 3(이 환경 IP) · 확인 불가 2(강화 마니산 meta refresh · 김해천문대 시간 초과) — `data.js` 수정 없음.
- 게시판·사진첩(Supabase `pending_moderation_count()`): **board_posts 0 · board_comments 0 · sky_photos 0** — 정리 대상 없음.
- `sw.js` `VERSION` **2026-12-09.2** · 앱 **PARALLAX v3.113**.

---

## 2026-12-09 업데이트 (40.2) — 🖥️ 폰에서 「데스크톱판」을 눌러도 아무 일이 없던 것 · 도감 상세 창 「🎯 라이브뷰에서 찾기」 · 시각칸 「AM」 잘림 · 「v3.112」

2026-12-09 오전 9시 다중 기기(360·390·768·1024·1280) 점검에서 찾았습니다.

### ① ☰ 더보기 → 화면 버전 → 「데스크톱판」이 취소되던 결함
- **증상** — 폰·태블릿에서 더보기 → 화면 버전 → 데스크톱판을 눌러도 아무 일 없이 `mobile.html` 에 머물렀습니다. 실측: `desktop.html` 요청이 **`net::ERR_ABORTED`**, 3회 모두 같음. 「자동 선택」도 같은 위험을 안고 있었습니다.
- **원인** — 메뉴 항목 클릭 처리(`app.js` `initNav`)가 어떤 항목이든 `closeMenu()` 를 불렀고, `closeMenu → SkyHist.dismiss('moreMenu')` 가 **다음 틱에 `history.back()`** 을 부릅니다. 링크의 기본 이동이 시작된 직후 이 `back()` 이 끼어들어 이동을 취소했습니다. `#manual` 같은 해시 링크는 `preventDefault` 로 화면을 직접 바꾸므로 문제가 없었습니다.
- **고침** — `href` 가 `#` 로 시작하지 않는 **다른 문서 링크**는 `closeMenu()` 대신 `SkyHist.takeForNav()`(화면 이동이 기록 칸을 이어받는 기존 규칙)로 메뉴만 닫고, 기본 이동을 그대로 진행합니다.
- **검증** — 폰 390 → `desktop.html`, 태블릿 768 「자동 선택」 → `index.html?view=auto` → `mobile.html#learn`, 데스크톱 1280 → `mobile.html` 모두 **실제 이동**. 메뉴 Escape 닫기·브라우저 뒤로 가기·해시 이동은 그대로입니다.

### ② 도감 대표 천체 상세 창에 「🎯 라이브뷰에서 찾기」가 없었습니다
- 카드와 전체 도감 모달에는 있는데, 카드를 눌러 연 상세 창에는 없어서 설명을 읽다가 바로 찾아보려면 창을 닫고 카드로 돌아가야 했습니다.
- 상세 창의 「선택 시각 · 오늘 밤 최고 · 출/몰」 줄 아래에 **같은 이름의 버튼**을 넣었습니다. 누르면 창이 닫히고 라이브 하늘로 이동해 그 천체 방향을 가리킵니다(지평선 아래면 그렇다고 알려 줍니다).

### ③ 360~375px 폰에서 시각 입력칸의 「AM」 이 잘렸습니다
- 360px 화면에서 「시각」 칸이 **「10:16 A」** 로, 375px 에서도 「AM」 끝이 잘렸습니다(390px 는 3px 여유). 칸 폭에서 「지금」 버튼 자리(54px)를 빼면 글자 자리가 83px 뿐이었습니다.
- 고침 — `layout-mobile.css` 에서 400px 이하에서는 버튼을 조금 줄이고(`padding 0 7px`) 글자 자리를 44px 만 비우게 했으며, **384px 이하에서는 「날짜」·「시각」을 각각 한 줄로** 내려 값을 통째로 보이게 했습니다(390px 이상은 지금처럼 나란히).

### ✅ 검증
- `tools/test_v3112.py`(신규) — **로컬 42/42 · Vercel 42/42 · GitHub Pages 42/42**
  · 파일 10(메뉴 takeForNav·상세 창 aim·스타일·좁은 폰 규칙·네 판 v3.112·sw 형식·README) · 화면 버전 전환 4 · 메뉴 회귀 3 · 도감 상세 창 4(390·768) · 좁은 폰 날짜·시각 4(320·360·375·390) · 다섯 뷰포트(360·390·768·1024·1280) × 17화면 넘침·쪼개짐·콘솔 오류 0
- 회귀: `test_v3111` **58/58**(F2 는 sw 판을 박지 않고 형식만) · `test_v3110` **63/63**(G2 같은 정리) · `test_v3109` **28/28**(H2 는 2026-12-08 밤을 고정 — 날짜가 흐르면 깨지던 검사) · `audit_v399_flows` **8/8**(도감 결과 줄이 「모두 N개 중 M개 표시」로 바뀐 것을 읽도록) · `sweep_widths` 320~1280 넘침·쪼개짐 0.
- 실서버 전 화면(`tools/sweep_v399_live.py`): Vercel 모바일 390 **41/41** · 데스크톱 1280 **38/39** — 유일한 FAIL 은 외부 뉴스 사진 1장이 `live.staticflickr.com` 에서 **429**(우리 자산 아님, 카드는 사진만 숨김). 콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0.
- `/api/gaia` **200 · 3.1초 · DR4(esa-dr4) 400별** · `/api/sat` **200**(0.96초).
- 관측 명소 34곳 URL(`tools/check_sites_urls_1201.py`): 정상 29 · 방화벽 차단 3(이 환경 IP) · 확인 불가 2(강화 마니산 meta refresh · 김해천문대 시간 초과) — `data.js` 수정 없음.
- 게시판·사진첩(Supabase `pending_moderation_count()`): **board_posts 0 · board_comments 0 · sky_photos 0** — 정리 대상 없음.
- `sw.js` `VERSION` **2026-12-09.1** · 앱 **PARALLAX v3.112**.

---

## 2026-12-08 업데이트 (40.1) — 📱 태블릿에서 반쪽만 쓰이던 화면 — 560px 한 열을 900px 두 단으로 · 「정렬」이 세로로 쪼개지던 것 · 「v3.111」

남현님: **"태블릿에서 열었더니 UI가 이상했다" · "여러 기기 모드(태블릿 포함)에서 확인 및 수정해줘"**

### 왜 그랬나 — 아이패드는 폰판(mobile.html)으로 갑니다
- `index.html` 자동 라우터는 아이패드·태블릿을 **모바일판**으로 보냅니다. 그런데 그 판은 390px 폰을 기준으로 만든 **560px 한 열**이라, 1024px 가로 화면에서는 양옆이 250px씩 비고 하단 탭 바만 화면 끝까지 늘어났습니다.
- 더 나쁜 것은 **821px부터**였습니다. `styles.css`의 데스크톱 규칙(`@media (max-width: 820px)`가 풀리는 구간)이 560px 한 열 안에 섞여 들어와
  · 도감의 **「정렬」 라벨이 한 글자 폭(20×36px)으로 쪼개져 「정/렬」** 로 섰고,
  · 안내서 「하단 5개 탭 한눈에」가 **90px짜리 다섯 칸**으로 눌려 글자가 세로로 쌓였습니다(1180px).
- 640px 근처에서는 전체 도감 필터(검색 + 셀렉트 둘)가 한 줄에 안 들어가 **8px 가로 넘침**이 있었습니다.

### 고침
- **`layout-mobile.css` 에 태블릿 구간(700px~)을 새로 넣었습니다** — 폰의 한 손 조작은 그대로 두고, 태블릿에서만:
  · 한 열 폭 **560 → 900px**(여백 24px), 머리글도 같은 폭
  · 도감 카드·관측 명소·용어 사전·초보자 단계·오늘 밤 2단 패널을 **두 단**으로
  · 하단 탭 바는 **가운데 900px**(모서리 둥글게, 항목 최대 136px) — 화면 끝까지 늘어나지 않습니다
  · ☰ 더보기는 화면을 다 덮지 않고 **오른쪽 아래 440px 메뉴**로, 탭 바 바로 위에 붙습니다
  · 900px 부터는 천체 상세 창이 **가운데 760px 카드**(모서리 20px) — 폰에서는 그대로 아래에서 올라오는 시트
- **「정렬」 쪼개짐** — `.field-inline > .field-label` 에 `flex: 0 0 auto; white-space: nowrap`. 라벨이 셀렉트에 밀려 줄어들지 않습니다(정렬·시·도·시·군·구·날짜·시각 전부).
- **안내서 5탭** — 한 열이 900px로 넓어져 1180px에서도 칸 폭 162px(전에는 90px). 1024px는 3열, 768~820px는 2열로 접힙니다.
- **전체 도감 필터** — 700px 미만에서는 검색 한 줄 + 필터 두 칸(1+2)으로 접어 621~699px 넘침을 없앴습니다.
- **데스크톱 결함 하나** — `#today` 12단 격자에서 「🌗 D-Day 타임머신」 패널만 폭 지정이 없어 **65px로 찌그러져** 「그날 밤 하늘로 바로 이동」이 세로로 한 글자씩 쌓였습니다. `grid-column: 1 / -1` 로 전폭입니다.

### 검증
- `tools/test_v3111.py`(신규) — **로컬 58/58 · Vercel 58/58 · GitHub Pages 58/58**
  · 파일 8(태블릿 규칙·라벨 nowrap·두 단·탭 바 900·메뉴 440·필터·상세 창)
  · 판 선택 2(아이패드 1024 → 모바일판 · 데스크톱 1280 → 데스크톱판)
  · 여덟 뷰포트(768·820·1024·1180·360·390·1280·1440) × 열 화면 — 가로 넘침 0 · 쪼개진 글자 0 · 콘솔 오류 0 · 빈 화면 0
  · 태블릿 결함 22(정렬 한 줄 20×18 · 카드 두 단 852px · 5탭 최소 162px · 상세 창 760 가운데 · 메뉴 440 탭 바 위 · 🔍 카드 화면 안)
  · 폰·데스크톱 그대로 4(390 한 단·시트, 1280 탭 바 없음·5탭 184px)
- `tools/sweep_widths.py` — 640~1280px 열두 폭 × 열두 화면 넘침·쪼개짐 **전부 0**
- `tools/probe_tablet.py` — 태블릿 네 방향 스크린샷 `screenshots/tablet_probe/`(수정 전) · `screenshots/tablet_after/`(수정 후)
- `sw.js` `VERSION` **2026-12-08.3** · 앱 **PARALLAX v3.111** · 커밋 `806e3c7`
- 회귀: `test_v3109` 28/28 · `test_v3108` 28/28 · `test_v3107` 21/21 · `test_v3106` 13/13 · `test_v3105` 11/11 · `test_v3104` 22/22 · `test_v3102` 17/17 · `test_quiz_offline` 7/7.
  · `test_v3110` 62/63 — 유일한 FAIL 은 서비스 워커 판을 못박아 둔 `G2`(2026-12-08.2 → .3)로, 이번 배포에서 오른 값입니다.
  · `audit_v399_flows` 5/8 — 세 FAIL 은 도감 검색 결과 수를 옛 선택자로 읽는 검사로 **배포 전 v3.110 실서버에서도 똑같이 실패**합니다(결과 화면 자체는 정상).

## 2026-12-08 업데이트 (40.0) — 🔭 도감 메시에 110종·유명 천체 전수 보강 · 검색 하나로 · 라이브뷰 천체 찾기 · 「v3.110」

남현님: **"도감에 메시에 천체 등등 유명한 천체도 제대로 안 나와" · "메시에 뿐만 아니라 대부분" · "메시에 포함해서 모든 천체 다 점검해주고" · "검색은 대표 천체 52개랑 전체 합쳐서" · "라이브뷰에서도" · "검색해서 위치추적 가능하게" · "전체적으로 조작키 단어 점검 좀 해줘" · "'하늘에서 조준' … '라이브뷰에서 찾기'처럼 더 직관적으로"**

### 1. 메시에 110종 — 이름·거리·설명을 빠짐없이
- 전에는 110종 가운데 **80종이 한국어 이름 없이 `NGC6121`·`NGC2422`처럼 번호로만** 떴고, 76종은 설명이, 110종 대부분은 거리가 비어 상세 창에 **「알려진 값 없음」** 만 나왔습니다.
- `data-catalog.js` 의 M1~M110 **110종 모두**에 한국어 이름·영문/카탈로그명·거리(광년)·설명을 넣었습니다.
  · `M4` → **전갈자리 구상성단 (7,200광년)** · `M44` → 벌집성단 · `M57` → 고리성운 · `M104` → 솜브레로 은하 …
  · 카드에는 **`M` 번호 배지**, 상세 창 제목에는 **「전갈자리 구상성단 (M4)」**, 항목에 **「메시에 번호 M4 (메시에 4번)」**.
- 잘못 적혀 있던 분류도 바로잡았습니다 — `M40` 은 성단이 아니라 **이중성(윈네케 4)**, `M73` 은 성단이 아니라 **성협(우연히 모인 별)**, `M102` 는 산개성단이 아니라 **은하(NGC 5866)**. `M40`·`M45`·`M102` 의 빈 별자리(큰곰·황소·용)도 채웠습니다.

### 2. 유명 NGC/IC 천체 — 이름을 붙이고, 빠진 것은 새로 넣었습니다
- **이름·거리·설명을 붙인 78종** — 말머리(IC 434) · 장미(NGC 2237) · 불꽃(NGC 2024) · 고양이 눈(NGC 6543) · 베일(NGC 6960·6992) · 오메가 센타우리(NGC 5139) · 에타 카리나(NGC 3372) · 나선(NGC 7293) · 조각가자리 은하(NGC 253) · 페르세우스 h·χ(NGC 869·884) · 은빛 조각(NGC 891) · 바늘(NGC 4565) · 거품(NGC 7635) · 캘리포니아(NGC 1499) · 초승달(NGC 6888) · 팩맨(NGC 281) · 보석상자(NGC 4755) · 에스키모(NGC 2392) · 나비(NGC 6302) · 센타우루스자리 A(NGC 5128) · 타란툴라(NGC 2070) · 47 투칸(NGC 104) · 소마젤란은하(NGC 292) · 남쪽 플레이아데스(IC 2602) 등.
- **내장 목록에 없던 18종을 새로 넣었습니다** — 불꽃 성운 · 장미 성운 · 보석상자 성단 · 페르세우스 h·χ 성단 · 토르의 투구 · 고양이 발·바닷가재 성운 · 코끼리 코 성운 · 토성 성운 · 홍채 성운 · 남쪽 고리 성운 · 목성의 유령 · 깜박이는 행성상성운 · 더듬이 은하 · 생쥐 은하 · 조각칼 은하 · 켄타우루스자리 은하 · 47 투칸 · 소마젤란은하 등. 좌표·등급은 확장 목록(OpenNGC)의 실제 값을 그대로 씁니다.
- 내장 도감은 **2,571종 → 2,589종**(`meta.count`)이 되었고, 화면·설명서의 숫자도 모두 맞췄습니다.
- **설명이 비어 있던 1,868종**은 확장 목록의 한국어 설명을 그대로 가져와 채웠습니다 — 이제 **설명 없는 항목 0** 입니다.

### 3. 밝은 별 518종 — 한국어 이름
- 별·변광성 **518종 전부**에 한국어 이름이 붙었습니다. 고유 이름이 있는 별은 **알니탁·알닐람·민타카·미라크·사드르·엘타닌·메라크·이자르·페크다·사빅·알데라민·라라와그·미라·알골·데네볼라** 처럼 그 이름을, 없는 별은 **「헤르쿨레스자리 제타」·「에리다누스자리 웁실론 4」** 처럼 Bayer 표기를 씁니다(Bayer 가 없으면 「<별자리> 50번 별」).
- 설명도 **「<별자리> 방향의 항성, 겉보기 등급 +1.74등, 지구에서 약 736광년. 분광형은 O9.5Ib」** 형태로 채웠습니다.

### 4. 검색 — 대표 52종과 전체 도감을 **한 목록**으로
- 상단 **「천체 검색」** 결과가 대표 도감 카드와 전체 도감 카드를 **한 흐름**으로 이어 붙입니다(같은 천체는 대표 우선, 중복 없음).
  · **「메시에」 → 110종**(M1부터 번호순, 60장까지 카드로 + 아래 「하늘 전체 도감에서 이어 보기」)
  · **「M4」·「메시에 4」 → 1건** · **「말머리 성운」·「장미 성운」·「솜브레로 은하」·「NGC 7000」·「베가」** 모두 검색
  · 공백·0 채움 무관(`NGC 891` = `NGC891` = `NGC0891`), 이름 → 앞부분 → 포함 → 설명 순으로 정렬
- 아래 **「하늘 전체 도감」 검색**도 「메시에」 110종·「M4」·한글 이름·영문 이름·카탈로그 번호를 모두 찾고, **검색어가 설명문에 있어도** 찾습니다.

### 5. 별자리 한글화
- 카드·상세 창·별자리 필터가 **`Sco`·`Sgr`·`Ori` 대신 「전갈자리」·「궁수자리」·「오리온자리」** 로 나옵니다. IAU 88별자리 + `Se1`/`Se2`(뱀꼬리·뱀머리 → 뱀자리)까지 넣었고, 필터 목록도 가나다순입니다.

### 6. 라이브뷰 「🔍 천체 찾기」 — 검색해서 그 자리로
- 라이브 하늘 오른쪽 확대 열 맨 위에 **🔍 천체 찾기** 버튼을 넣었습니다. 누르면 카드가 열리고 **대표 52종 + 내장 2,589종 + (불러온 경우) 확장 2만 3천여 종**에서 이름·번호로 찾습니다.
  · 「메시에」 → 110개 · 「M4」 → 전갈자리 구상성단 · 「말머리 성운」 · 「솜브레로 은하」 · 「베가」 …
  · 결과를 누르면 **시선이 그 천체로 돌아가고**, 가장자리 화살표(찾기 안내)가 **남은 각도와 방향**을 계속 보여 줍니다. 화면 밖이면 유도등이, 시야에 들어오면 초록 링이 뜹니다.
  · 전체 도감 항목은 `aimWide()` 가 좌표로 조준하고 `state.follow` 로 **위치를 따라갑니다**(시각을 바꿔도 목표 유지).
- 라이브 하늘 이름표도 보강된 한국어 이름을 그대로 씁니다 — 이제 남쪽 하늘의 **에타 카리나 성운·타란툴라 성운·오메가 센타우리·47 투칸**까지 한국어로 뜹니다.

### 7. 조작키 이름 — 「조준」을 「라이브뷰에서 찾기」로
- **「🎯 조준」·「🎯 하늘에서 조준」·「라이브 뷰로 조준」 → 「🎯 라이브뷰에서 찾기」**(좁은 목록·행성표 안은 「🎯 라이브뷰 찾기」).
- **「🎯 방향 맞추기」 → 「🧭 나침반 맞추기」** — 무슨 일을 하는 버튼인지 이름만 보고 알 수 있게 했습니다(지금 보는 방향을 기준으로 나침반 오차를 0으로).
- 「찾기 안내 끄기」·「찾은 천체」·「즐겨찾기에서 찾기」로 함께 정리했고, **사용 설명서 조작 사전**에 **🔍 천체 찾기** 항목을 새로 넣어 실제 버튼 이름과 똑같이 적었습니다(라이브 12 → 13).

### 검증
- `tools/test_v3110.py`(신규) — **로컬 63/63 · Vercel 63/63 · GitHub Pages 63/63**
  ①데이터 14 — 메시에 110종 이름·거리·설명, 유명 NGC/IC 21종, 밝은 별 12종, 설명 없는 항목 0, 개인 위치 없음
  ②파일 8 — 한국어 이름표·청크 병합 보호·검색 API·통합 검색·aimWide·찾기 카드·build.py
  ③통합 검색 11 — 「메시에」 110 · 「M4」 1 · 「말머리 성운」 · 「솜브레로 은하」 · 「M42」 대표 우선 · 검색어 없으면 52
  ④전체 도감 6 — 「메시에」 110종 · 한글 별자리 · 상세 모달 (M4)·전갈자리·7,200광년
  ⑤라이브뷰 7 — 🔍 카드 · 「메시에」 110 · M4·말머리 성운 시선 이동 · 정보 창 한국어 이름
  ⑥문구 5 — 화면에 「조준」 0 · 「나침반 맞추기」 · 「라이브뷰에서 찾기」 · 조작 사전 🔍 항목
  ⑦버전 6 · ⑧화면 6(390·1280 넘침 0 · 콘솔 오류 0 · 찾기 카드가 화면 안)
- 실서버 전 화면(`tools/sweep_v399_live.py`) — Vercel **모바일 390 40/41 · 데스크톱 1280 38/39**. 유일한 FAIL 은 외부 뉴스 사진 1장이 `live.staticflickr.com` 에서 **429** 를 받은 것(배포 전에도 같았음 — 우리 자산 아님).
- 회귀: `test_v3109` **28/28** · `test_v3108` **28/28** · `test_v3107` **21/21** · `test_v3106` 13/13 · `test_v3105` 11/11 · `test_v3104` 22/22 · `test_v3102` **17/17**(조작 사전 13/6/7=26 으로 갱신) · `test_v3100` 40/40 · `audit_v399_flows` 8/8.
  · `test_v3103` 15/16 — 유일한 FAIL(A3 「지평선 아래 행성」 줄에 토성)은 **날짜에 따라 달라지는 검사**로, 배포 전 v3.109 실서버에서도 똑같이 실패합니다(오늘 낮 12시 토성은 지평선 위).
- `sw.js` `VERSION` **2026-12-08.2** · 앱 **PARALLAX v3.110** · 커밋 `6ba6cae`.

## 2026-12-08 업데이트 (39.20) — 🌙 신월 무렵 「오늘 밤」 카드의 「달 출/몰」이 다음 날 낮 시각이었습니다 · 「v3.109」

2026-12-08 낮 점검에서 찾았습니다. 오늘은 신월(삭)이라 **밤새 달이 지평선 아래**인 날인데, 「오늘 밤」 카드가 `달 출/몰 07:54 / 17:04` 라고 적고 있었습니다. 그 07:54·17:04는 **오늘 밤의 월출·월몰이 아니라 내일(12/9) 낮의 월출·월몰**입니다.

### 왜 그렇게 됐나
- `astro.js` `scanDay()` 는 「일몰 때 달이 떠 있으면 직전 월출 + 이후 월몰, 아니면 일몰 뒤 첫 월출 + 그 뒤 월몰」로 달 출몰을 정합니다.
- 신월 무렵에는 달이 일몰 전(16:15)에 이미 지고, 다음 월출이 **다음 날 일출 뒤(12/9 07:54)** 입니다. 그래서 카드에 적힌 두 시각이 모두 다음 날 낮이 됩니다.
- 화면에는 날짜 표시가 없어, 사용자는 「오늘 밤 07:54에 달이 뜨는구나」로 읽게 됩니다. 실제로는 **오늘 밤 내내 달이 없어** 관측 조건이 가장 좋은 밤입니다.

### 고침
- `scanDay()` 가 `moonlessNight`(일몰 뒤 첫 월출이 일출보다 늦음)과 `moonUpAllNight`(일몰에 떠서 일출까지 안 짐)를 함께 돌려줍니다. `fmtDateShort()`(`12/9`)도 더했습니다.
- **오늘 밤 카드** — 밤새 달이 없으면 `달 출/몰` 대신 **`이 밤 없음 · 다음 12/9 07:54`**.
- **달 상세** — `월출 / 월몰` 대신 **`이 밤 달 없음 · 다음 월출 12월 9일 07:54`**.
- **공유 문구** — `🌙 달: 1% · 삭 (신월) · 오늘 밤 달 없음 (다음 월출 12/9 07:54)`.
- 「달 없는 시간」 줄의 `달이 밤새 떠 있습니다` 판정도 `moonUpAllNight` 기준으로 바꿔, 일몰에 떠서 밤중에 지는 날을 「밤새」로 적지 않게 했습니다.
- **AI 도우미** — 문맥에 `달 출몰(오늘 밤): 이 밤 달 없음 (다음 월출 12/9 07:54)` 줄을 넣었습니다(보통 밤은 `월출 11:37 · 월몰 22:53`). 내장 도우미도 달 질문에 「오늘 밤은 밤새 달이 지평선 아래입니다 — 다음 월출 …」까지 답합니다. 전에는 앱이 계산해 둔 월출·월몰이 문맥에 없어 “사이트 데이터에 없다”로 답하는 자리였습니다.
- 계산(월출·월몰 시각 자체)은 그대로입니다. 표기만 사실에 맞췄습니다.
- `sw.js` `VERSION` **2026-12-08.1**.

### 검증
- `tools/test_v3109.py`(신규) **로컬 28/28 · Vercel 36/36 · GitHub Pages 36/36** — ①밤새 달이 없는 밤(2026-12-08 서울) 카드·상세·공유 문구 ②보통 밤(2026-12-15 · 2026-11-20)은 `HH:MM / HH:MM` 그대로이고 `scanDay` 값과 일치 ③320·360·390px 가로 넘침 0 · 「달 출/몰」 줄 잘림 0 ④AI 문맥 「달 출몰(오늘 밤)」 줄(557자, 1,200자 이하)과 내장 답변 문구 ⑤네 판 버전·sw ⑥README.
- **실서버 AI 실답변**(Vercel, 무료 모델): 「오늘 밤 달은 언제 떠?」 → **“오늘 밤에는 달이 뜨지 않아요. 다음 월출은 12월 9일 오전 7시 54분입니다.”** — 문맥에 넣은 값 그대로.
- 실서버 전 화면(`tools/sweep_v399_live.py`): Vercel 모바일 390 **40/41** · 데스크톱 1280 **38/39** · Pages 모바일 390 **40/41**. 유일한 FAIL 은 외부 뉴스 사진 1장이 `live.staticflickr.com` 에서 429 를 받은 것(배포 전에도 같았음 — 우리 자산 아니고 카드는 사진만 숨김). 콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0.
- 같은 날 계산 대조(서울, 22:00): 수성 −64.08° · 금성 −61.82° · 화성 −13.65° · 목성 −7.25° · 토성 43.47° · 천왕성 64.59° · 해왕성 38.62° — JPL DE421(Skyfield) 값과 **0.01° 이내**. 오늘 최고 고도(토성 53.2° 19:56 · 천왕성 73.1° 23:28 · 화성 64.6° 05:52)와 일출·일몰·천문박명(07:34/17:13 · 18:47/06:00)도 1~2분 이내입니다.
- 회귀: `test_v3108` 28/28 · `test_v3107` 21/21 · `test_v3106` 13/13 · `test_v3105` 11/11 · `test_v3104` 22/22 · `test_v3103` 16/16 · `test_v3102` 17/17 · `test_v3100` 40/40 · `audit_v399_flows` 8/8.

### 도구 고침
- `test_v3107.py`·`test_v3103.py` 가 판 번호(`v3.108`·`v3.103`, sw `2026-12-05.2`, 옛 `별너울지도.html`)를 고정해 두어 배포마다 F/D 검사가 깨지던 것을 **`app.js`·`sw.js` 의 지금 값에서 읽도록** 바꿨습니다.

---

## 2026-12-07 업데이트 (39.19) — 🔗 주소를 「https://parallax-kr.vercel.app」 로 — 공유 카드·QR·og:url

남현님이 GitHub 에서 저장소 이름을 `byeolbam` → **`parallax`** 로 바꾸고 Vercel 에 **`parallax-kr.vercel.app`** 도메인을 붙였습니다. 그 주소로 앱이 내보내는 주소를 맞췄습니다. **옛 Vercel 주소 `byeolneoul.vercel.app` 은 예비로 그대로 살려 둡니다.**

### 무엇이 바뀌었나
- **공유 카드·QR** — `app.js` `SHARE_URL` = `https://parallax-kr.vercel.app/` · `QR_URL` = `https://parallax-kr.vercel.app`. 주소가 41바이트에서 **30바이트**로 짧아져 QR 이 **29×29(버전 3) → 25×25(버전 2)** 로 작아졌습니다(오류정정 L 그대로, 디코더로 읽히는 것 확인). `tools/set_share_url.py` 는 이제 **격자 크기를 주소에 맞춰 정하고 `QR_N` 까지 함께** 고칩니다.
- **`index.html`** — `og:url`·`og:image`·`twitter:image` 가 새 주소. `mobile.html`·`desktop.html`·`패럴랙스지도.html` 은 `build.py` 가 다시 만들었습니다.
- **서버가 없는 곳의 대표 주소** — `deep.js` `API_GAIA_REMOTE`, `sat.js` 폴백 두 곳이 `https://parallax-kr.vercel.app/api/…` 를 부릅니다. `pwa.js` 홈 화면 설치 안내 두 곳도 새 주소.
- `sw.js` `VERSION` **2026-12-07.3**.
- git `origin` → **https://github.com/lucasorange0302/parallax.git** (커밋 `3ff7265`).
- **옛 이름을 일부러 남긴 곳** — `별너울지도.html`·`별밤지도.html` 안내판, `quiz.js` 닉네임 예약어, Hugging Face 저장소(`lucasorange0302/byeolneoul-gaia`), 서비스 워커 캐시 접두사(`byeolneoul-core-*`·`-data-*`·`-assets-*`), 천체 타일 `manifest.json` 의 `dataset` 이름.

### 검증 (실서버)
- **`https://parallax-kr.vercel.app`** — HTTP 200 · **PARALLAX v3.108** · `sw 2026-12-07.3` · 공유 카드·QR 이 `https://parallax-kr.vercel.app` 로 디코드 · `/api/gaia` 200(CORS `*`, 2.06초) · `/api/sat` 200.
- **`https://lucasorange0302.github.io/parallax/`** — HTTP 200 · **PARALLAX v3.108** · `sw 2026-12-07.3` · Pages 최신 빌드 `built`(오류 없음).
- `test_v3108.py` — 로컬 **28/28**, Vercel **34/34**, Pages **34/34**.
- `sweep_v399_live.py` — Vercel **모바일 390 41/41** · **데스크톱 1280 39/39** (콘솔 오류 0 · 가로 넘침 0 · 4xx/5xx 0).
- `test_v3107.py` — Pages **26/26**. 실 Gaia 좌표 조회(반경 1.5° · 200개)가 통과해, **Pages 에서 새 대표 주소의 `/api/gaia` 프록시가 동작**하는 것까지 확인했습니다.
- 옛 Vercel `byeolneoul.vercel.app` 도 같은 커밋을 서빙(`sw 2026-12-07.3`). 옛 Pages 주소 `https://lucasorange0302.github.io/byeolbam/` 는 저장소 이름 변경에 따라 **404** 입니다.

### 도구 고침
- `tools/test_v3107.py` 가 `sw.js` 판을 `2026-12-07.2` 로 고정해 두어 캐시를 올릴 때마다 F2·L1 이 실패하던 것을, **로컬 `sw.js` 의 `VERSION` 을 읽어 비교**하도록 바꿨습니다.

---

## 2026-12-07 업데이트 (39.18) — 🔭 「별너울」 → 「패럴랙스 / PARALLAX」 이름과 주소 · 「v3.108」

남현님이 학교에서 **연주시차(annual parallax)** 를 배우며 "만들었으니 패럴랙스로 하자"고 했고, 이어 **"주소 바꿔줘 그냥"** 이라고 했습니다. 화면의 이름과 사이트 주소를 함께 옮겼습니다.

### 이름 — 두 가지를 나눠 씁니다
- **PARALLAX** — 제목(`<title>`)·헤더 로고·도입화면 큰 글자·앱 이름(manifest `short_name`·홈 화면 아이콘 이름)·공유 카드 제목·버전 표기(`PARALLAX v3.108`). 영문 표식이 필요한 자리입니다.
- **패럴랙스** — 한국어 문장 안(설명서·피드백·AI 도우미 인사·게시판 안내·사진 워터마크의 한국어 줄). 처음 나오는 자리는 `패럴랙스(PARALLAX)`로 병기합니다.
- 도입화면은 `PARALLAX` 아래 `패럴랙스 · 대한민국 천체관측 가이드`, 헤더는 `PARALLAX` / `패럴랙스 · 대한민국 천체관측 가이드`, 푸터는 `PARALLAX` / `패럴랙스 · 대한민국 천체관측 가이드 · 설치 없이 브라우저에서 바로` 입니다.
- 도입화면 큰 글자는 `PARALLAX`(8글자)가 320~390px 폭에서도 한 줄에 들어가도록 크기·자간을 다시 잡았습니다(`clamp(2.5rem, 12vw, 4.4rem)`).
- AI 도우미 지시문(브라우저 직접 호출·`/api/ask` 두 곳)은 `패럴랙스(PARALLAX)`로, 응답 배지는 `패럴랙스 AI` 로 바꿨습니다.

### 주소 — 저장소 이름은 앱 권한 때문에 대기, 지금은 살아 있는 주소 그대로
- 목표는 저장소 `lucasorange0302/byeolbam` → **`lucasorange0302/parallax`** 와 Pages 주소 **https://lucasorange0302.github.io/parallax/** 입니다.
- 그런데 **GitHub 연결 앱에 Administration 권한이 없어 `gh repo rename` 이 `HTTP 403: Resource not accessible by integration` 으로 막혔습니다**(저장소 권한은 admin:true 이지만 앱의 권한 범위 문제). 저장소 이름 변경은 **남현님이 GitHub → Settings → Repository name 에서 `parallax` 로 바꾸고 Rename** 을 눌러야 됩니다.
- 이름을 바꾸기 전에 `/parallax/` 주소로 공유 카드·QR 을 걸어 두면 **링크가 404 가 되므로**, 이번 판은 공유 카드·QR·`og:url`·`og:image` 를 **지금 살아 있는 `https://byeolneoul.vercel.app`** 그대로 두었습니다. 이름을 바꾸신 뒤 주소·QR 격자만 새 주소로 맞춰 한 번 더 올리면 됩니다 — **새 주소 QR(29×29 · 버전 3 · 오류정정 L)은 미리 구워 디코더로 읽히는 것까지 확인해 두었습니다**(주소 41바이트는 오류정정 M 에서 버전 4 가 되어 격자 크기가 달라집니다).
- **Vercel `https://byeolneoul.vercel.app`** 은 그대로 살아 있습니다. 저장소 이름이 바뀌어도 Vercel 프로젝트의 Git 연결이 계속 배포하는지는 이 이름 변경 뒤 확인합니다. Vercel 주소까지 `parallax-…vercel.app` 로 바꾸려면 Vercel 웹 대시보드 → Project → Settings → **Domains** 에서 해야 합니다(`vercel` CLI 는 이 작업 환경에 없습니다).
- 단일 파일판 이름은 `별너울지도.html` → **`패럴랙스지도.html`** 로 옮겼습니다. 옛 이름 `별너울지도.html`·`별밤지도.html` 은 **새 파일로 넘기는 안내판(meta refresh, 1KB 미만)** 만 남겨 예전에 저장해 둔 링크가 404 가 되지 않게 했습니다(옛 3MB 파일을 두 벌로 커밋하지 않으려는 선택 — 저장소 추적 용량이 이미 83MB 입니다).

### 바꾼 파일 (표시 문구)
- `index.html` — 제목·설명·og/twitter·앱 이름·도입화면·헤더·더보기(설명서/공유)·설명서 머리글·오프라인 안내·푸터. `mobile.html`·`desktop.html`·`패럴랙스지도.html` 은 `build.py` 가 다시 만듭니다.
- `manifest.webmanifest` — `PARALLAX · 패럴랙스 천체관측` / `PARALLAX` / 설명문.
- `splash.js`(환영 안내)·`feedback.js`(의견함·내려받기 파일 이름)·`pwa.js`(홈 화면 설치 안내)·`auth.js`(계정 화면)·`mysky.js`(예시 사진·워터마크·파일 이름)·`mypage.js`·`learn-qna.js`·`learn.js`·`space-ui.js`·`api/ask.js`·`sw.js`(오프라인 화면).
- `quiz.js` — 닉네임 예약어에 `패럴랙스`·`parallax` 를 더했습니다(옛 이름 `별너울`·`byeolneoul` 도 그대로 막습니다).

### 검증
- `tools/test_v3108.py`(신규) **28/28 로컬** — 이름(제목·og·도입화면·헤더·manifest)·버전·AI 지시문 두 곳·공유 카드(주소·QR 디코드)·**우리 화면 가시 글자에 「별너울」 0**(390·1280, 오늘 밤·설명서·마이페이지)·가로 넘침 0·단일 파일판·옛 이름 안내판·README.
- 회귀: `test_v3107` 21/21 · `test_v3106` 13/13 · `test_v3105` 11/11 · `test_v3104` 22/22 · `test_v3102` 17/17 · `test_v3100` 40/40 · `audit_v399_flows` 8/8.
- 배포 뒤 실서버 — Vercel **모바일 41/41 · 데스크톱 39/39**, GitHub Pages **모바일 41/41** (콘솔 오류 0 · 넘침 0 · 4xx/5xx 0), `test_v3108` 두 주소 각 34/34, `test_v3107` Vercel 26/26(실 Gaia 조회 포함). 두 곳 모두 `PARALLAX v3.108` · `sw 2026-12-07.2`.
- 게시판·사진첩에는 **예전 이름으로 쓴 글이 남아 있습니다** — 공유 게시판 첫 글(닉네임 `별너울`, 본문에 「별너울에…」)과 사진첩 예시 사진(닉네임 `별너울 예시`)입니다. Supabase 행이라 관리자 계정으로 로그인해야 고칠 수 있어 이번 판에서는 그대로 두었습니다.

---

## 2026-12-07 업데이트 (39.17) — 🌌 「Gaia ID」 조회가 14등보다 밝은 별을 모두 "없다"고 답하던 것 · 「v3.107」

2026-12-07 낮 점검에서 찾은 것입니다. 딥스카이 확장 탭의 **Gaia ID 입력칸은 그 칸의 placeholder 예시조차 찾지 못하고 있었습니다.**

### 증상
- 「확장 성도 · Gaia」 탭에서 입력칸 예시 그대로 **`3209521209381041024`** 를 넣고 「Gaia 조회」를 누르면 **"Gaia DR3 카탈로그에서 … 를 찾지 못했습니다. 번호가 다르거나 아직 공개되지 않은 별일 수 있습니다"** 라고 답했습니다.
- 그런데 그 번호는 실제 Gaia DR3 별입니다(VizieR `I/355/gaiadr3` → RA 83.8164869° · Dec −5.2497045° · G 13.817940등).
- 플레이아데스의 밝은 별 `65222209423382912`(G 8.02등)처럼 **14등보다 밝은 별은 전부** 같은 답이 나왔습니다.

### 원인·고침
- `deep.js` `gaiaById()` 가 VizieR·TAP 응답을 파싱할 때 **등급 범위를 넘기지 않아** 파서 기본값(`GAIA_MAG_MIN 14.0` ~ `GAIA_MAG_MAX 20.8`, 원뿔 조회용 한계 등급)이 그대로 걸렸습니다. 14등보다 밝은 별은 파서가 조용히 걸러 내 0건이 되고, 화면은 "없는 번호"로 읽었습니다.
- ID 조회는 **한 점을 지정한 조회**라 등급으로 거를 이유가 없습니다. `BY_ID_LO 0` · `BY_ID_HI 30` 을 두고 VizieR·TAP CSV·TAP JSON 세 파서 모두에 넘깁니다(원뿔 조회의 14.0~20.8등 하한은 그대로).
- 실패 안내도 사실에 맞게 다듬었습니다 — "번호가 다르거나, **DR4에서만 새로 생겨 아직 DR3 목록에 없는 별**일 수 있습니다".

### 같은 판에 고친 문구 — 라이브 타임랩스 눈금 양 끝
- 라이브 화면 타임랩스 눈금에 **「일몰 16:58」·「일출 07:49」** 라고 적혀 있었는데, 같은 앱의 「오늘 밤」 카드는 **일출 / 일몰 07:34 / 17:13** 입니다. 15분씩 어긋난 이유는 눈금 범위를 실제 일몰·일출에서 **±15분 넉넉히** 잡기 때문입니다(타임랩스가 해 지는 장면부터 시작하도록).
- 동작은 그대로 두고 표기만 **「일몰 전 16:58」·「일출 후 07:49」** 로 바꿔, 그 시각이 일몰·일출 자체가 아니라 그 앞뒤임을 사실대로 적었습니다.

### 검증
- `tools/test_v3107.py`(신규) **로컬 21/21** — ①예시 ID·8등 별 ID가 실제로 조회되고 등급이 카드에 뜬다 ②없는 번호는 여전히 "찾지 못했습니다" ③좌표(원뿔) 조회는 14등부터 그대로 ④눈금 표기 「일몰 전 · 일출 후」이고 눈금 ±15분이 오늘 밤 카드의 일출·일몰과 정확히 맞는다 ⑤네 판 버전·sw 캐시 ⑥콘솔 오류 0.
- 회귀: `tools/test_v3100.py` 40/40 · `tools/audit_v399_flows.py` 8/8 · `tools/test_v3102.py` 17/17 · `test_v3104.py` 22/22 · `test_v3105.py` 11/11 · `test_v3106.py` 13/13 · 실서버 전 화면 `tools/sweep_v399_live.py` Vercel 모바일 41/41 · 데스크톱 39/39 · GitHub Pages 모바일 41/41.

---

## 2026-12-06 업데이트 (39.16) — ☁️ AI 문맥에 「구름·비」 줄 추가 · 「v3.106」

v3.105 를 배포한 뒤 실서버에서 실제로 물어 보다가 찾은 세 번째 것입니다.

### 증상
- AI 에게 「지금 관측지수 몇이야? 구름은?」 이라고 물으면 **"관측지수는 6/100이에요. 구름 정보는 사이트 데이터에 없어 확인할 수 없어요."** 라고 답했습니다.
- 그런데 그 6/100 은 앱이 **구름 86% · 시간당 최대 강수 3.9mm · 강수확률 26%** 로 계산한 값입니다. 답의 근거가 된 자료를 AI 만 몰랐습니다.

### 원인·고침
- `buildContext()` 문맥 줄은 관측지·날짜/시각·달·관측지수·지평선 위/아래 행성·대표 천체·도감뿐이었습니다. **구름·강수 줄이 없었습니다.**
- **`구름·비(관측 시간대): 구름 86% · 시간당 최대 강수 3.9mm · 강수확률 26%`** 한 줄을 관측지수 바로 아래에 넣었습니다(선택한 시각을 보고 있으면 `선택한 시각`, 아니면 `관측 시간대`). 자료가 없으면 `자료 없음`이라고 적어 “없음”과 “모름”을 구분합니다.
- 문맥은 509자(상한 1,200자)로 여유가 큽니다 — 도감 줄까지 그대로입니다.

### 검증
- `tools/test_v3106.py`(신규) **로컬 13/13** — 요청 본문에 구름 %·최대 mm·확률, 관측지수와 모순 없음, 길이 1,200자 이하·도감 줄 유지, 행성 줄 회귀 없음, 네 판 버전.
- 실서버 재질문에서 “구름 86% 로 많아 오늘 밤 관측은 어렵습니다” 형태로 답하는지 확인했습니다.

---

## 2026-12-06 업데이트 (39.15) — 🧭 AI 서랍 「지금 상태」 관측지수가 멈춰 있던 것 · 「v3.105」

같은 날 낮 점검에서 이어서 찾은 것입니다. **v3.104 를 배포한 뒤 실서버에서 AI 에게 「지금 관측지수 몇이야?」를 물어 확인하다가 발견했습니다.**

### 증상과 원인
- 실서버에서 AI 서랍을 열면 맨 위에 **「지금 상태: 서울 · 2026-12-06 지금 · 달 그믐달 8% · 관측지수 73」** 이라고 적혀 있는데, 같은 순간 AI 답과 `state.last.score` 는 **6/100**(구름 86% · 시간당 최대 3.9mm 비)이었습니다. 방문자 입장에서는 “AI 가 숫자를 틀렸다”로 보입니다.
- 원인: 그 줄은 `greetAI()` 가 **페이지 시작 직후 한 번만** 찍었습니다. 그때는 구름·강수 자료(Open-Meteo)가 아직 캐시에 없어 점수가 73 이고, 몇 초 뒤 자료가 도착해 6 으로 떨어져도 **인사말은 그대로** 남았습니다. 반면 AI 문맥(`buildContext()`)은 **보내는 순간** 값을 읽어 6 을 넘깁니다.
- 2026-12-05 회차에 “무료 모델이 71/100 을 4/100 이라고 옮겼다”고 적은 것도 같은 원인일 가능성이 큽니다(화면 값과 문맥 값이 서로 다른 시점). 그래서 지시문만으로는 풀리지 않는 문제였습니다.

### 고침
- `space-ui.js` — 인사말의 그 줄을 `<span id="aiCtxLine">` 로 감싸고 `refreshCtxLine()` 을 두었습니다. **서랍을 열 때(`openAI`)와 보낼 때(`sendAI`)** 다시 찍습니다. 화면에 보이는 관측지수와 AI 가 받는 값이 같은 시점 값이 됩니다.
- 계산·데이터·문맥 내용은 그대로입니다(표시 시점만 고침).

### 검증
- `tools/test_v3105.py`(신규) **로컬 11/11** — 열 때 화면 = `state.last.score`, 점수를 71 로 바꾸면 다시 열 때 화면도 71, 보낼 때 문맥도 71, 인사말·지평선 아래 행성 회귀 없음, 네 판 버전.
- 실서버에서도 같은 방식으로 확인했습니다(아래 이번 회차 기록 참조).

---

## 2026-12-06 업데이트 (39.14) — 🗄️ DR3 폴백 응답이 하루 굳던 것 · 🤖 AI 수치 인용 규칙 · 「v3.104」

2026-12-06 낮 12시 정기 점검에서 두 가지를 고쳤습니다. 화면 구성·계산·카탈로그 데이터는 그대로이고, **서버 캐시 정책과 AI 지시문**이 바뀌었습니다.

### ① `/api/gaia` 가 DR3 로 폴백한 응답을 24시간 캐시하고 있었습니다
- 08:44 아침 스캔에서 `/api/gaia` 가 `rel:"DR3"`, `src:"harvard"` 로 답하는 것을 두 번 보았습니다. 낮 점검에서 원인을 재현했습니다.
  - DR4 원뿔 조회는 `ORDER BY phot_g_mean_mag`(등급 순) 때문에 무겁습니다. 2026-12-06 실측: `TOP 400` · 14~18등 · r 0.55° 에서 **Heidelberg DR4 40초 초과(타임아웃) · ESA DR4 7.8초**. 같은 조건에서 Harvard VizieR DR3 는 3~4초에 답합니다.
  - 그래서 무거운 원뿔(앱의 실시간 조회 `max` 400~900)에서는 **DR4 가 경쟁에서 지고 DR3 가 먼저 답하는 일이 흔합니다.** 실서버 실측 6건 중 5건이 `rel:DR3`(src `harvard`/`harvard-noorder`)이었습니다.
  - 문제는 그 응답이 **`s-maxage=86400`(24시간)** 으로 CDN 에 박힌 것입니다. DR4 상류가 회복돼도 그 구역은 하루 종일 DR3 로 남습니다.
- 고침: `api/gaia.js` 에 **`CACHE_DR3 = 'public, s-maxage=600, stale-while-revalidate=3600'`** 을 두고, 응답의 `rel` 이 DR3 면 10분만 캐시합니다. DR4 는 지금처럼 24시간. `Cache-Control`·`CDN-Cache-Control`·`Vercel-CDN-Cache-Control` 셋 다 같은 값을 씁니다. 502·4xx 는 그대로 `no-store`.
- 클라이언트 `deep.js` `GAIA_API_VER` `'398'` → **`'3104'`** — 예전 주소(`rv=398`)에 박혀 있던 DR3 응답을 건너뛰고 새로 묻습니다(응답 본문 형식은 그대로).
- **남은 한계(정직하게)**: DR4 원뿔 조회가 등급 정렬 때문에 8초 이상 걸리는 근본 원인은 상류(ESA TAP·Heidelberg) 쪽입니다. 오늘 고친 것은 “몇 초 느린 순간의 폴백이 하루 굳는 일”이고, 무거운 원뿔에서 DR4 비율을 확 올리려면 서버가 비동기 TAP 작업으로 미리 채우는 설계가 필요합니다(오늘은 손대지 않음).

### ② AI 도우미가 문맥의 수치를 다른 숫자로 옮겨 적던 것
- 12-05 회차에서 무료 모델(Pollinations)이 문맥의 관측지수 **71/100** 을 **4/100** 이라고 답한 사례가 있었습니다. 값을 새로 계산하거나 다른 숫자를 끌어오는 것입니다.- 지시문 규칙 1(브라우저 직접 호출 `AI_SYSTEM` · 서버 `api/ask.js SYSTEM`)에 **“관측지수·구름·달·고도 같은 수치는 적힌 값을 그대로 인용하고, 반올림하거나 새로 계산하거나 다른 숫자로 바꾸지 않는다(예: 73/100 을 4/100 이라고 쓰지 않는다)”** 를 넣었습니다. ⚙️ 에서 직접 넣은 키로 쓰는 안내문에도 같은 취지를 한 줄 보탰습니다.
- 무료 모델은 여전히 틀릴 수 있습니다 — AI 서랍에는 「지금 상태: … 관측지수 73」가 함께 보이니 그 값과 비교할 수 있습니다.
- ⚠️ 같은 날 더 파고든 결과, 12-05 의 그 사례는 모델이 아니라 **화면의 「지금 상태」 줄이 멈춰 있던 것**이 원인으로 보입니다 — v3.105 에서 고쳤습니다(위 항목).

### ③ 검증
- `tools/test_v3104.py`(신규) **로컬 22/22** — `/api/gaia` 요청 주소에 `rv=3104`·인자(r 0.75 · max 400 · 14.0~20.8) 그대로, 모의 DR4 응답 수용, AI 요청 본문에 새 규칙·관측지수 실값, 서버 코드의 캐시 선택, 네 판 버전·캐시.
- `tools/test_v3100.py` 로컬 **40/40** · `tools/audit_v399_flows.py` 로컬 **8/8** · `tools/test_v3102.py` **17/17**.
- `tools/sweep_v399_live.py`: Vercel 390 **41/41** · 1280 **39/39** · GitHub Pages 390 **41/41**.
- 실서버 `/api/gaia` 캐시 헤더 — DR3 응답은 `s-maxage=600`, DR4 응답은 `s-maxage=86400` (회차 기록의 실측 참조).

---

## 2026-12-05 업데이트 (39.13) — 📘 설명서 「📍 내 위치」 · 🤖 AI 도우미가 지평선 아래 행성도 알게 · 「v3.103」

2026-12-05 낮 12시 정기 점검에서 설명서의 빈자리 하나를 채웠습니다. **화면 코드·데이터·계산은 바뀌지 않았습니다(문구·빌드만).**

### ① `#manual` 「공통 · 편의」에 위치 버튼 항목 (6 → 7)
- v3.100 에서 위치가 「한 번 허용하면 계속」(내 위치 · 자동)으로 바뀌었는데, 설명서 24가지 조작 사전에는 이 버튼이 없었습니다. 아이폰은 「한 번 허용」을 고르면 앱을 열 때마다 다시 묻는데(코드로는 못 막음), 그 이유와 「허용」을 골라야 하는 것을 설명서에서 바로 볼 수 있게 한 줄 넣었습니다.
- 항목 — `📍 내 위치` · **위치 자동 갱신** · “한 번 허용하면 「내 위치 · 자동」으로 켤 때마다 지금 있는 곳에서 다시 계산합니다. 아이폰은 「허용」을 고르세요.”
- 4번 묶음 머리 `라이브 12 · 지도 6 · 공통 6` → **`공통 7`** · 「공통 · 편의」 배지 6 → **7** · 사전 항목 24 → **25**.

### ② AI 도우미 — 낮에 「토성 지금 어디」라고 물으면 “사이트 데이터에 토성 위치가 없다”고 답했습니다
- `space-ui.js` `buildContext()` 가 **지평선 위 행성만** 문맥에 넣고 있었습니다. 낮 12시에는 토성·목성 등이 모두 지평선 아래라 문맥에 없었고, 모델은 규칙(“데이터에 없으면 모른다고 답한다”)대로 모른다고 답했습니다. 앱은 그 값을 이미 계산해 두고 있는데도요.
- 고침: **「지평선 아래 행성: 토성 고도 -21° 오늘 최고 53° / …」** 줄을 문맥에 추가(위로 뜬 행성 5개와 별개로 아래 행성 5개까지, `nightInfo.maxAlt` = 오늘 최고 고도). 지시문(브라우저 직접 호출 `AI_SYSTEM` · 서버 `api/ask.js SYSTEM`)에 “지평선 아래면 그렇다고 밝히고 오늘 최고 고도를 알려 준다”를 한 줄 보탰습니다.
- 검증: Pollinations 요청 본문을 가로채 문맥에 `지평선 아래 행성`·`토성`이 들어가고 전체 문맥이 1,200자 안(도감 줄까지 남음)인지 확인 — `tools/test_v3103.py`. 실서버 재질문에서 “토성은 지금 지평선 아래(고도 -2x°)이고 오늘 최고 53°” 형태로 답하는지도 확인.

### ③ 검사 도구 — 흐름 감사(도감 검색)가 정상 동작을 실패로 찍던 것
- `tools/audit_v399_flows.py` 가 `#objectGrid` 의 첫 120자에서만 검색어를 찾아, 검색 결과가 정상이어도(「지금 1개 표시」 + 오리온 대성운) 필터 줄만 읽고 FAIL 을 냈습니다. 결과 개수 줄 + 카드 텍스트 전체로 판정하도록 고쳤습니다.

### ④ 검증
- `tools/sweep_v399_live.py`: Vercel 390 **41/41** · 1280 **39/39** · GitHub Pages 390 **41/41** (콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0 · 4xx/5xx 0).
- `tools/test_v3100.py` 로컬 **40/40** · 실서버(Vercel) **42/42**.
- `tools/test_v3102.py`(신규) — 설명서 새 항목·개수·320px 읽기·네 판 버전/캐시.
- `tools/test_v3103.py`(신규) — AI 문맥에 지평선 아래 행성 줄·길이 1,200자 이하·문구 회귀.

---

## 2026-12-04 업데이트 (39.11) — 🔤 딥스카이 패널 문구를 실제 동작(DR4)에 맞춤 · 수정판 표기 자동 동기화 · 「v3.101」

2026-12-04 낮 12시 정기 점검에서 두 가지를 고쳤습니다. **화면 코드·데이터·계산은 바뀌지 않았습니다(문구·빌드만).**

### ① 딥스카이 확장 패널이 아직 DR3 로 적혀 있었습니다 (문구)
- v3.98 부터 실시간 Gaia 조회는 **DR4(`gaiadr4.gaia_source`) 먼저, 막히면 DR3** 로 동작하고 화면 카드도 실제 응답의 판을 적습니다. 그런데 패널 안내(2단계·검색칸·출처)와 Gaia ID 조회 상태문구는 「ESA Gaia DR3(약 18억 개)」로 남아 있었습니다.
- `index.html` — 도감 「확장」 탭 개수 `11만 + 18억` → **`11만 + 20억`** · 「딥스카이 확장」 툴팁 · 2단계 설명 `ESA Gaia DR4(약 20억 개) … DR4가 응답하지 않으면 DR3(약 18억 개)로 자동 전환` · 검색칸 `Gaia DR4 ID` · 안내 `Gaia ID·좌표` · 출처 `ESA/Gaia/DPAC — DR4 gaiadr4.gaia_source · DR3 VizieR I/355/gaiadr3`
- 2단계 설명에 **「Gaia ID로 찾을 때는 DR3 카탈로그를 씁니다」** 를 덧붙였습니다 — 실시간 원뿔 조회는 DR4(서버 `/api/gaia`)지만, **ID 한 개 조회는 VizieR `I/355/gaiadr3`(DR3)** 만 쓰기 때문입니다(사실과 문구를 맞춤).
- `app.js` `deepShowSearch()` — 상태·결과 문구는 실제 경로대로 **DR3 카탈로그** 유지, 이름 검색 실패 안내만 `Gaia ID나 좌표` 로 일반화.

### ② 정적 수정판 표기가 v3.99 로 남아 있던 것 (`index.html` 295행)
- 스크립트(`applyAppVersion`)가 v3.100 으로 덮어써서 평소에는 보이지 않지만, 스크립트가 늦게 뜨거나 실행되지 않으면 **한 판 전 번호**가 보였습니다.
- `build.py` 맨 앞에 **`app.js` 의 `APP_RELEASE`·`APP_PATCH` → 정적 표기 자동 동기화**를 넣었습니다. 이제 버전을 올리면 `index.html` 정적 표기도 빌드가 함께 맞춥니다(1곳이 없으면 빌드 실패).
- `APP_PATCH` 10 → **11** (**v3.101**) · `sw.js` 캐시 **`2026-12-04.1`** · 네 판 재생성.

### ③ 검사 도구
- `tools/sweep_v399_live.py` 의 수정판 표기 정규식 `v3\.\d{2}` → `v3\.\d{2,3}` (v3.100 부터 오탐).
- `tools/test_v3100.py` H-1·H-2 가 버전·캐시를 `app.js`·`sw.js` 원본에서 읽어 비교하도록(매 배포 손보지 않게).

### ④ 함께 확인한 것 — 클라이언트 직접 TAP 경로는 지금도 죽어 있습니다 (고치지 않음)
- `deep.js` 의 마지막 폴백(`TAP` → `gaia.ari.uni-heidelberg.de`)은 ① 표 `gaiadr3.gaia_source` 가 Heidelberg 에서 사라졌고(HTTP 400 `Unknown table`), ② **CORS 가 열려 있지 않습니다** — 실서버 출처에서 `fetch` 하면 `TypeError: Failed to fetch`.
- 그래서 지금은 `/api/gaia`(Vercel) 와 VizieR 미러가 실제로 쓰이고, TAP 폴백은 도달해도 실패합니다. 표를 `gaiadr4` 로 바꿔도 CORS 때문에 브라우저에서는 살아나지 않습니다 — **서버(`/api/gaia`)로 넘기거나 VizieR DR4 미러를 찾는 것이 다음 과제**입니다. 이번 판은 문구만 맞추고 코드 경로는 손대지 않았습니다.

### ⑤ 검증
- `tools/test_v3100.py` 로컬 **40/40 PASS**, 지오로케이션 A~J 그대로.
- 실서버 전 화면(`tools/sweep_v399_live.py`): Vercel 390 **41/41** · 1280 **39/39** · GitHub Pages 390 **41/41** (콘솔 오류 0 · 가로 넘침 0 · 깨진 이미지 0 · 4xx/5xx 0).

---

## 2026-12-03 업데이트 (39.10) — 📍 위치 한 번 허용하면 계속 · 「내 위치 · 자동」 · 「v3.100」

**「별너울에서 위치 허용 한 번 하면 계속 허용 상태로 만들어」** — 지금까지 `내 위치` 는 누른 그 순간에만
`getCurrentPosition` 을 불렀습니다. 앱을 다시 열거나 다른 동네에 도착해도 좌표는 그대로였습니다.
이번 판은 **한 번 허용한 위치를 기억하고, 앱을 열 때마다 조용히 다시 잡습니다.**

### ① 어떻게 동작하나 (사실)

| 언제 | 하는 일 |
|---|---|
| `내 위치` 성공 | `ob.site`(gps=true) + `ob.gpsAuto=true` + `ob.gpsFix`(마지막 성공 시각) 저장 → 버튼이 **「내 위치 · 자동」**(초록 점·테두리, `aria-pressed=true`) |
| 앱 시작(`init`) | `navigator.permissions.query({name:'geolocation'})` 가 **`granted`** 일 때만, 팝업 없이 `getCurrentPosition({enableHighAccuracy:false, timeout:8000, maximumAge:180000})` |
| 앱 복귀(`visibilitychange`) | 같지만 **최소 3분 간격** (`ob.gpsFix`·마지막 호출 시각으로 제한) |
| 좌표가 의미 있게 변함 | **100m 이상 이동 또는 시·군·구 변경**일 때만 `renderAll · syncRegionSelects · refreshPresetAfterSiteChange · refreshDeclination` — 토스트 없음 |
| 시·도/시·군·구/명소/위경도 직접 입력 | `ob.gpsAuto=false` → 버튼이 「내 위치」로 복귀(수동 선택을 덮지 않음) |
| 권한 `denied` | 앱 시작 시 `gpsAuto=false` · 버튼에 차단 안내 · `perm.onchange` 로 즉시 동기화 |

- `prompt` 인 브라우저(데스크톱 Chrome·Firefox)에서는 **앱을 열 때 자동 호출하지 않습니다** — 매번 뜨는 권한 창을 막기 위해서입니다.

### ② 아이폰(iOS Safari·WebKit) 예외 — 왜 필요한가
- iOS WebKit 은 위치를 허용한 뒤에도 `navigator.permissions.query({name:'geolocation'})` 가 **늘 `prompt`** 를 돌려줍니다
  (WebKit 버그 [275268](https://bugs.webkit.org/show_bug.cgi?id=275268) · MDN browser-compat-data [#27585](https://github.com/mdn/browser-compat-data/issues/27585), iOS 18.5 실측).
- 그래서 iOS 에서는 **지난번에 실제로 좌표를 받은 기록(`ob.gpsFix`)이 있으면** 앱을 열 때 한 번만 조용히 시도합니다.
  - 허용 상태면 팝업 없이 그대로 지나갑니다.
  - 정말 거부였으면 오류 코드 1로 돌아와 **자동을 즉시 내립니다**(반복 팝업 없음).
- 툴팁에 **「아이폰은 「허용」을 고르세요 — 「한 번 허용」은 다시 묻습니다」** 를 적어 두었습니다.

### ③ 화면·버전
- `#btnGeo` 라벨 `내 위치` ↔ **`내 위치 · 자동`**(`#geoLabel`), 활성 스타일은 민트색 점·테두리, 레드라이트 모드에서는 주황 계열.
- 320px 에서도 잘림 없음(버튼 안쪽 127px · 글자 83px) · 390·1280 가로 넘침 0.
- `APP_PATCH` 9 → **10** · `appVersionLabel()` 이 세부 번호를 두 자리로 이어 붙이도록 확장 (**v3.99 다음 v3.100**, `build.py` 표기 동일) · `sw.js` 캐시 **`2026-12-03.4`** · 네 판 재생성.

### ④ 검증 — `tools/test_v3100.py` (로컬 **40/40 PASS**)
- A 버튼 → `gpsAuto`·`gps`·`aria-pressed`·「내 위치 · 자동」 · B 앱 시작 자동 1회(`maximumAge 180000`·저정밀)·부산 좌표 반영
- C `prompt` → 자동 호출 **0회** · D 시·도/시·군·구 · E 직접 좌표 → `gpsAuto=false` · F 3분 게이트(3분 전 0회 / 후 1회)
- G `denied` → 자동 해제·차단 안내 · J 아이폰 `prompt` 고정 + 지난 기록 → 1회 시도·좌표 반영
- H 버전 `v3.100`·`sw 2026-12-03.4`·네 판 마크업 · I 주요 7화면 콘솔 오류 0·320/390/1280 넘침 0
- 화면: `screenshots/v3100/a-btngeo-auto.png` · `a-mobile-auto.png` · `b-mobile-start-auto.png` · `i-320-auto.png` · `i-desktop-auto.png`

### ⑤ 실서버 검증 (2026-12-03 23:5x KST · 커밋 `6577627`)
- `https://byeolneoul.vercel.app` · `https://lucasorange0302.github.io/byeolbam` 두 곳 모두 **42/42 PASS**
  (위 A~J 전부 + L 실서버: 「내 위치 · 자동」·`ob.gpsAuto=true`·버전 `v3.100`·콘솔 오류 0).
- 양쪽 `sw.js` 캐시 **`2026-12-03.4`** 확인.
- 실기기(아이폰) 확인은 남아 있습니다 — iOS 는 위치 권한 창에서 **「허용」** 을 골라야 다음 실행부터 이어집니다(「한 번 허용」은 다시 묻습니다).

## 2026-12-03 업데이트 (39.9) — 🌌 12~15등 전천 타일을 Gaia DR4 로 다시 추출 · 「v3.99」

**오늘 아침 v3.98 이 실시간 조회를 DR4 로 올렸지만, 지도에 깔려 있는 12~15등 전천 타일은 여전히 DR3 판이었습니다.**
이번 판은 그 타일 두 층을 **DR4 공개본(VOParquet)** 에서 처음부터 다시 뽑아, 화면에 그려지는 별·번호·표기가
모두 DR4 로 맞도록 바꿨습니다.

### ① 어떤 데이터가 들어갔나 (사실)

| 층 | 원천 | 별 수 | 칸 | 용량 |
|---|---|---|---|---|
| 12~14등 (로컬 `assets/data/gaia14/`) | DR4 12 < G ≤ 14 **13,713,756개** | **1,499,980개** (균일 해시 표본 10.94%) | 288칸 (15°×15°) | **32.0MB** |
| 14~15등 (HF `g15/`) | DR4 14 < G ≤ 15 **19,934,047개** | **19,934,047개** (표본 없음, 100%) | **3,405칸** (7.5°→0.9375°) | **425.7MB** |

- 12~14등 층은 **화면에 보이는 별 수와 용량을 v3.2 이후와 똑같이** 두려고 균일 표본을 썼습니다(60.1% → 10.9%).
  표본은 `source_id` 해시라 하늘 어디서나 같은 비율로 빠집니다(칸별 0.102~0.121).
- 14~15등 층은 **칸 키·경계·칸 수(3,405)를 DR3 판과 완전히 같게** 유지했습니다 — 클라이언트 코드는 그대로 두고
  파일 내용만 DR4 로 바뀝니다. 가장 큰 칸도 298.9KB 입니다.

### ② 같이 드러난 것 — 기존 12~14등 층은 실제보다 **5.5배 적었습니다**
- DR4 원천에서 12 < G ≤ 14 는 **1,371만 개**인데, 기존 `gaia14` 는 1,500,008개를 60.12% 표본으로 담아
  **원천이 약 249만 개**였습니다. 288칸 **모두에서 5.2~5.9배** 차이가 났습니다.
- DR4 쪽이 맞다는 근거 세 가지
  1. **DR4 TAP 교차 확인** — (120°, +30°) 반경 0.25° 원뿔에서 DR4 `gaiadr4.gaia_source` 는 12~14등 **37개**,
     14~15등 33개. 우리가 CDN 에서 뽑은 shard 도 **정확히 같은 70개 `source_id`**(빠짐·여분 0)였습니다.
  2. 14~15등 층은 DR3 판과 칸별 비율 **0.995**(p10 0.982 ~ p90 1.003)로 사실상 같습니다 → 등급 눈금은 두 판이 같습니다.
  3. 등급 밀도 함수 — 14~15등 2,000만 개에 12~14등이 250만 개면 등급당 8배씩 줄어드는 셈인데, 실제 항성 분포는 등급당 약 2.3배입니다.
- 그래서 이번 판은 **빠져 있던 별을 채우지는 않고**(용량·GitHub 제한) 원천을 DR4 로 바꾼 뒤 같은 밀도로 다시 표본했습니다.
  더 촘촘히 보고 싶으면 표본 비율만 올려 재빌드할 수 있습니다(300만 개 ≈ 64MB).

### ③ 추출 방법 (재현 가능)
- ESA 공식 CDN `cdn.gea.esac.esa.int/Gaia/gdr4/GaiaSource/` 의 **VOParquet 2,813개(580.7GB)** 에서
  **5개 컬럼만**(`source_id, ra, dec, phot_g_mean_mag, bp_rp`) 내려받아 `12 < G ≤ 15` 만 걸렀습니다
  (파일 하나가 row group 하나라 통계로 건너뛸 수 없어 컬럼 가지치기가 유일한 절약 — 파일당 약 10%).
- 결과 **33,647,803행**(압축 shard 833MB) → 12~14 / 14~15 로 나눠 16바이트 레코드로 bin 화 → 칸별 타일.
- 이어받기 중 한 파일이 두 번 들어간 것을 잡아 **중복 18,450행을 `source_id` 로 제거**했습니다(전체의 0.055%).
- DR4 에서는 이 등급대 별의 `bp_rp` 가 **모두 채워져** 있습니다(DR3 판은 0.44% 가 `255`=색 없음).

### ④ 화면·버전
- 타일에서 꺼낸 별의 표기가 **`Gaia DR4 <source_id>`** 로 바뀝니다(`deep.js decode14`, `app.js gaiaRel`).
- 표기는 **목록 파일(`manifest.json`)의 `source` 를 따라 자동으로** 정해집니다 — 나중에 타일을 DR3 판으로 되돌려도
  화면이 `Gaia DR4` 라고 거짓 표기하지 않습니다(`tileRelOf()`).
  실시간 조회는 그대로 **응답의 `rel`** 을 따릅니다 — DR3 로 폴백된 실시간 별은 여전히 `Gaia DR3` 로 적습니다.
- 카드의 카탈로그 줄: 타일 별은 `Gaia DR4 (약 20억 개) · 전천 타일 12~15등`.
- 확장 성도 안내 문구 `2,006만` → **`1,993만`**.
- `TILE14_VER`·`TILE15_VER` **`20261203.01`** (브라우저·서비스 워커 캐시가 옛 타일을 물지 않게).
- `APP_PATCH` 8 → **9** (「별너울 v3.99」) · `sw.js` 캐시 **`2026-12-03.3`** · 네 판 재생성.

### ⑤ Hugging Face
- `lucasorange0302/byeolneoul-gaia` **main** → 커밋 `60f318e`(타일) · `f71b2f6`(카드) · **426.0MB / 3,408 파일**.
- DR3 판(428.7MB)은 브랜치 **`dr3-2026-11-29`**(`e4edd4c`)에 그대로 남겼습니다 —
  `https://huggingface.co/datasets/lucasorange0302/byeolneoul-gaia/tree/dr3-2026-11-29/g15` 로 언제든 되돌아갈 수 있습니다.

## 2026-12-03 업데이트 (39.8) — 🌌 Gaia DR4 실시간 조회 · DR3 자동 폴백 · 「v3.98」

**Gaia DR4(`gaiadr4.gaia_source`, 약 20억 별)가 2026-12-02 12:00 CET 에 공개됐습니다.**
별너울의 실시간 초고배율 조회를 DR4 로 올리되, 공개 직후의 **ESA TAP 대기열 초과(익명 50건 → HTTP 429)**와 **미러 지연** 때문에 서비스가 끊기지 않도록 **DR4 → DR3 자동 폴백**을 함께 넣었습니다.

### ① 지금 실제로 무슨 일이 있었나 (사실)
- ESA Gaia Archive TAP 은 이 글을 쓰는 동안(2026-12-03 06:30~07:00 KST) **계속 429**였습니다: `User (anonymous) has reached the maximum number of jobs allowed per user in the queue (50)`. 여러 번 재시도해도 같았습니다.
- 같은 시각 **실서버 `https://byeolneoul.vercel.app/api/gaia` 는 502 `upstream`**(16초 뒤)을 돌려주고 있었습니다 — DR4 공개 뒤 상류(TAP·VizieR 미러)가 모두 붐벼 **실시간 Gaia 층이 사실상 멈춰 있던 상태**입니다.
- 그래서 이번 판의 핵심은 "DR4 를 켠다"가 아니라 **"DR4 가 안 될 때 화면이 거짓말하지 않고, 조용히 DR3 로 이어 간다"**입니다.

### ② 서버 — `api/gaia.js`
- **DR4 먼저**: `gaiadr4.gaia_source` 를 ESA TAP 과 ARI Heidelberg TAP 에 **동시에** 묻습니다(6.0s·6.5s 상한).
- **DR3 겹치기**: 0.7초 뒤 Heidelberg `gaiadr3`, 1.0초 뒤 Harvard VizieR, 3.5초 CDS, 5.5초 무정렬 조회를 띄웁니다.
- **판 결정** — DR3 정답이 먼저 와도 **0.9초 유예** 동안 DR4 를 기다렸다가, 그 안에 DR4 가 오면 **DR4 로 답합니다**. 유예가 지나면 DR3 로 먼저 답합니다(멈추지 않음).
- **전체 상한 9초** — 클라이언트가 11초에 끊기 전에 반드시 답이나 502 를 냅니다.
- **429 는 그 상류를 90초, "그런 표 없음"은 20분 쉽니다** — 연타로 대기열을 더 채우지 않습니다.
- 응답에 **`"rel": "DR4"|"DR3"`** 와 헤더 **`X-Gaia-Release`**(·`X-Gaia-Source`)를 넣고, `v·n·src·stars` 형식은 그대로 두었습니다(하위 호환).
- **버그 두 개를 함께 고쳤습니다**
  1. Gaia TAP 의 `FORMAT=json` 은 `data` 가 **행 배열의 배열**인데(v3.98 이전 코드는 `d.source_id` 처럼 객체로 읽음) TAP 경로가 **언제나 0건**이었습니다. 지금은 `metadata` 의 열 이름으로 배열·객체 둘 다 읽습니다. 이 수정이 없으면 DR4(사실상 TAP 전용)는 켜도 빈손이 됩니다.
  2. `source_id` 는 **19자리 정수**라 JSON 숫자로 받으면 2^53 을 넘어 끝자리가 뭉개집니다(실측 `…762752` → `…763000`). 그래서 TAP 요청을 **`FORMAT=csv`** 로 바꿔 번호를 글자 그대로 보존합니다(12~15등 타일과 같은 별을 같은 별로 알아보는 중복 제거가 여기에 걸려 있습니다). CSV 를 무시하고 JSON 으로 답하는 서비스도 받습니다.

### ③ 화면 — `deep.js` · `app.js`
- 응답의 `rel` 을 **행마다** 붙여 HUD·정보 카드·목록·중앙 카드가 `Gaia DR4 …` / `Gaia DR3 …` 로 정확히 갈립니다.
- **12~15등 전천 타일(로컬 `gaia14` · HF `g15`)은 만들 때 쓴 원본이 DR3 이므로 늘 DR3** 으로 적습니다. DR4 응답 속에서도 타일 별은 DR3 입니다.
- DR3 로 폴백된 실시간 별 카드에는 그 사실을 한 줄로 적습니다 — 「Gaia DR3에서 방금 받아 온 별입니다 — DR4가 응답하지 않아 서버가 DR3 카탈로그로 답했습니다.」
- 카탈로그 줄도 판에 맞춰 **약 20억 개(DR4)** / **약 18억 개(DR3)** 로 바뀝니다.
- 요청에 `rv=398` 을 붙여, **CDN 이 v3.97 의 DR3 응답을 하루 동안 물고 있지 않게** 했습니다. 응답 `rel` 이 없는 옛 캐시는 DR3 로 읽습니다(옛 서버는 DR3 만 있었으므로 사실).
- Gaia ID 검색(`gaiaById`)은 지금도 **DR3 카탈로그**입니다 — 찾지 못하면 "DR4 에만 있는 별일 수 있습니다"라고 안내합니다.

### ④ 버전
- `APP_RELEASE 39` · `APP_PATCH 8` → **「별너울 v3.98」** · `sw.js` 캐시 **`2026-12-03.2`** · 네 판 재생성.

### 🧪 검증 — `tools/test_v398.py` (신규)
- **A 서버 함수(실제 `api/gaia.js` 를 브라우저에서 그대로 호출, 상류는 fetch 목)**
  DR4 성공(rel DR4 · 헤더 · src esa-dr4 · **19자리 ID 그대로**) · ESA 429 → Heidelberg DR4 · DR4 전멸 → VizieR DR3(폴백, 본문·헤더 어디에도 DR4 없음) · 전부 실패 502(no-store, 헤더 없음) · **DR3 가 먼저 와도 0.9초 안의 DR4 를 씀** · **DR4 가 4초 늦으면 0.9초 유예 뒤 DR3 로 답**(2.0초) · 429 상류 90초 쉼 · ADQL 이 `gaiadr4` → `gaiadr3` · JSON 객체 행(ARI 형식)도 읽음 · 좌표 오류 400 · OPTIONS 204 · 노출 헤더
- **B/C 클라이언트(390px 실브라우저, 0.3°)** — rel DR4 면 HUD·카드가 「Gaia DR4」(약 20억 개) / rel DR3 면 「Gaia DR3」(약 18억 개)로만 적고, 폴백 카드에 사유 한 줄
- **D 타일** — 14~15등 타일 별 이름은 DR4 응답 속에서도 「Gaia DR3 …」, rel 이 서로 새지 않음
- **E 버전** — 39.8 · 네 판 v3.98 · sw `2026-12-03.2` · 단일 파일판 인라인 유지

**결과: 로컬 39/39 통과** · 스크린샷 `screenshots/v398/gaia-dr4-390-card.png` · `gaia-dr4-390-live.png` · `gaia-dr3-fallback-390-card.png`
- 회귀: `test_gaia_v34` **7/7** · `test_gaia_v35` **8/8** (버전 문자열만 v3.98 로 맞춤) · `test_v397` **58/58** · `test_v396` **52/52** · `test_v394` **25/25** · `test_v393` **44/44** · `test_v392` **64/64** · `test_skymap_clean` **15/15** · `test_v395` **33/34**(A2 는 이 시각 남쪽 하늘이 지평선 아래라 실패 — **같은 시각 v3.97 배포본에서도 똑같이 실패**해 회귀 아님을 확인)

### 🚀 배포 뒤 실서버 확인 (2026-12-03 07:10 KST)
- Vercel `byeolneoul.vercel.app` · Pages `lucasorange0302.github.io/byeolbam` 모두 **「별너울 v3.98」 · sw `2026-12-03.2`** 서빙.
- `/api/gaia` → **502 `upstream` · `Cache-Control: no-store` · `x-vercel-cache: MISS` · 9.2초**(새 9초 상한이 동작). 반복 호출에도 캐시되지 않음 — **상류가 회복되면 바로 다시 살아납니다.**(예전 `vercel.json` 의 `/api/gaia` 헤더가 `cdn-cache-control: s-maxage=86400` 을 덮어써 **실패 응답이 CDN 에 하루 박힐 수 있던 것**을 없앴습니다.
- 실서버 라이브 화면(390px, 0.3°): HUD 는 **「Gaia — 이 구역 응답 없음(로컬 확장 성도만)」** — 판을 지어내지 않습니다. 콘솔 오류 0.
- **상류 상태(같은 시각, 사실)**
  · ESA TAP → 계속 **429** (익명 큐 50건 초과).
  · ARI Heidelberg TAP → **DR4 `gaiadr4.gaia_source` 는 응답함**(200, 실제 DR4 행 3건 확인 · 컬럼 `source_id·ra·dec·phot_g_mean_mag·bp_rp·parallax` 일치) **다만 25~32초**라 6.5초 상한을 넘고, 번갈아 **503 "TAP service too busy"**. 같은 서버에 `gaiadr3.gaia_source` 는 지금 **"Incorrect ADQL: Unknown table"** 로 400 — 미러의 DR3 창구가 이번 공개로 바뀐 것으로 보입니다(확인 필요).
  · VizieR(Harvard/CDS) → **"Too many requests were received from your IP"** — 서버(Vercel) 공용 IP 가 속도 제한에 걸렸습니다. 사용자 브라우저는 각자 IP 로 직접 부르므로 이 제한과 별개입니다(클라이언트가 1.2초 뒤 VizieR 로 직접 넘어가는 길은 그대로).

### ⚠️ 남은 것 / 확인이 필요한 것
- **DR4 실응답이 프로덕션에서 아직 안 나옵니다.** DR4 자체는 살아 있으나(Heidelberg 200 확인) (a) ESA 는 429, (b) Heidelberg 는 25~32초로 클라이언트 11초 예산을 넘습니다. ESA 대기열이 풀리면 `/api/gaia` 가 곧바로 `X-Gaia-Release: DR4` 를 돌려줄 것으로 봅니다(코드·시험 완료). 그때까지는 DR3 폴백(또는 502)입니다.
- **DR3 상류가 지금 전멸**입니다(Heidelberg 표 이름 오류·VizieR IP 제한·ESA 429). 서버 쪽 DR3 대안(예: ESA `gaiadr3` 를 DR4 와 같은 큐로)은 ESA 가 풀려야 의미가 있어 넣지 않았습니다.
- DR4 의 위치 기준 시점은 **J2017.5**(DR3 는 J2016.0)입니다. 고유운동이 큰 별은 1~2년치만큼 어긋나 보일 수 있습니다(1′ 시야). 필요하면 `pmra/pmdec` 로 현재 시점까지 옮기는 보정을 다음 판에 넣습니다.
- DR4 `source_id` 는 DR3 와 독립적으로 다시 매길 수 있습니다(문서 명시). Gaia ID 검색은 아직 **DR3 카탈로그**입니다.
- DR4 `source_id` 는 DR3 와 독립적으로 다시 매길 수 있습니다(문서 명시). ID 로 찾은 별과 화면의 별이 같은 천체가 아닐 수 있습니다.

## 2026-12-03 업데이트 (39.7) — 🎮 버튼 & 제스처 조작 사전 · 라이브 12 · 지도 6 · 공통 6 · 「v3.97」

남현님 요청 **「버튼 조작 방법을 더 추가해줘 — 예를 들면 라이브뷰에서 추적 기능을 켜도 가로축 회전이 된다든가」**.
`#manual` 4번 묶음을 「알아두면 좋은 조작 팁」 4줄에서 **버튼·제스처 24가지 사전**으로 넓혔습니다. 긴 문단 없이 `kbd` 배지 + 한 줄 설명 그대로라, 찾는 버튼만 눈으로 훑으면 됩니다.

### ① 라이브 뷰 12가지
| 버튼·제스처 | 하는 일 |
|---|---|
| `🧭 추적` | 폰을 든 그대로 하늘 추적. 한 번 더 누르면 꺼짐 |
| `🧭 추적` + `↔ 드래그` | **추적이 켜진 채로도 좌우 드래그 = 방위(수평 회전) 미세 보정** — 고도·기울기는 센서가 유지 |
| `＋` `－` `✌️ 핀치` | 시야 **1′ ~ 180°** |
| `🕒 시각` | 지금 · 일몰 · 20시 · 22시 · 자정 · 새벽 2시 프리셋 |
| `▶ 앞으로` `◀ 뒤로` | 시간 감기·역재생, 배속 **1 · 5 · 10 · 30분/초** |
| `⭐` | 로그인해 담아 둔 즐겨찾기 목록 → `🎯 조준`으로 그 천체로 이동 |
| `🎯 방향 맞추기` | 폰이 향한 방향으로 나침반 오차 0 (정확도 낮으면 8자 흔들기 안내) |
| `⚙ 조작` | 나침반 자동 보정 · 자북 편각 자동 보정 · 센서 원시값(α β γ) |
| `🛰` `🔭` | ISS·톈궁·허블 통과 예보 · 장비 화각 가이드 |
| `별 터치` | 상세 정보 카드 + 사진 갤러리 |
| `북` `동` `남` `서` `천정` | 그 방향(고도 30°, 천정 90°)으로 즉시 |
| `민감 · 보통 · 부드럽게` | 센서가 따라오는 정도 |

### ② 전천 지도 6가지
`✌️ 핀치` 확대·축소(최대 3.5×) · `👆 드래그` 확대 후 이동 · `1× · 원래대로` · `별 터치` 그 자리 고도·방위·출몰 · `시각 다이얼`(일몰·자정·일출) · `▶` `◀ 뒤로` 밤하늘 타임랩스.

### ③ 공통·편의 6가지
`◀ 뒤로 가기`(모달·서랍·조작 시트·상세 카드를 먼저 닫음) · `🔴 레드`/`R` · `🍪 쿠키`(빼기: 더보기 → 빠른 실행) · `☰ 더보기` · `A−`/`A+` · `/` `?` `Esc`.

### ④ 요청서와 다르게 적은 값 — 코드에 맞춤
요청서 초안에는 앱에 없는 값·없는 기능이 섞여 있어, **실제 동작을 확인해 사실대로** 적었습니다.
- 시야 하한은 20°가 아니라 **1′**(`LIVE_FOV_MIN = 1/60`) — 달·행성 표면 배율까지 들어갑니다.
- 배속은 1×~1000×가 아니라 **1·5·10·30분/초**입니다.
- 전천 지도에는 **회전(360° 드래그)과 성도 레이어 토글이 없습니다**. 대신 실제 조작인 핀치 확대(3.5×)·확대 후 이동·별 터치·시각 다이얼·타임랩스를 적었습니다. (별자리 선·그림은 지도에 항상 그려집니다.)

### ⑤ 디자인
- 전천 지도·공통은 2열, 라이브는 한 줄 전체를 쓰고 **안에서 2열(6행)**. ≤720px는 모두 1열.
- 색은 `var(--text/--muted/--accent)` 토큰 + `kbd` 배지. `body.red`에서 배지·범례 바탕만 붉은 반투명으로 덮어 레드라이트에서도 읽힙니다.
- 요약 범례 4칩(👆 한 손가락 · ✌️ 두 손가락 · ✨ 별 탭 · ◀ 뒤로)을 사전 위에 두었습니다.
- 기존 「야외에서 알아 두면 좋은 것」 4줄(홈 화면 설치 · 딥스카이 OFF · 계획 공유 · 오프라인 한 파일)은 사전과 겹치지 않게 새로 골랐습니다.
- **떠다니는 우주 쿠키는 이 화면에서만 숨깁니다** (`html[data-screen="manual"] .cookie-float`) — 한 줄씩 읽는 글자 위로 쿠키가 지나가 가리던 것을 막았습니다. 다른 화면에서는 그대로 보입니다.

### 🧪 검증 — `tools/test_v397.py` (신규)
- **A** 구성 — 제목·범례 4 · 카드 3(12/6/6) · 항목 24 · 모든 항목에 배지+제목+한 줄(70자 이내·제목 24자 이내) · 「추적 중에도 가로 회전」이 라이브 2번째 · 야외 팁 4줄 · 설명서에서 쿠키 숨김
- **B** 사전 == 실제 동작 — 시야 버튼으로 180°·1′ 끝값 · `＋/－` 표시 · **추적 켠 채 가로 드래그 → 방위만 변하고 고도 불변 · 센서 유지 · 토스트** · 시간 프리셋 6 · 배속 4 · 방향 2 · ⚙ 조작 시트 열림 · 방위 버튼 5 · 민감도 3 · ⭐/🛰/🔭 카드 · 별 탭 정보 카드 · 라이브에서 쿠키 다시 보임
- **C** 레드라이트(배지·본문 색) · 320/390/1280 가로 넘침 0 · 1280 라이브 2열 / 390 1열 · 콘솔 오류 0
- **D** 버전 — APP_RELEASE 39 · APP_PATCH 7 · 네 판 v3.97 · sw `2026-12-03.1` · README 39.7 · 단일 파일판 외부 script 0

**결과: 로컬 58/58 · 실서버(Vercel) 58/58 · GitHub Pages 58/58** (배포 커밋 `c1b1a72` · 쿠키 보완 `26afc12`)
- 회귀: `test_v396` **52/52** · `test_v395` **34/34** · `test_v394` **25/25** · `test_v393` **44/44** · `test_v392` **64/64** · `test_v391` **57/57** · `test_skymap_clean` **15/15** (버전 문자열만 v3.97 로 맞춤)
- 모바일 390×844 스크린샷: `/workspace/screenshots/v397/live-390-top.png` · `live-390-op.png` · `live-390-op2.png` · `live-390-op3.png` · `live-390-red.png` / 데스크톱 `live-1280-op.png`

### 바뀐 파일
- `index.html`(4번 묶음 → 버튼 & 제스처 조작 사전) · `styles.css`(`op-` 규칙) · `views.js`(설명서 화면 설명) · `app.js`(APP_PATCH 7) · `sw.js`(`2026-12-03.1`)
- `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v397.py`(신규) · `tools/test_v39x.py`(버전 문자열) · `README.md`

## 2026-12-02 업데이트 (39.6) — 📘 별너울 사용 설명서 「30초면 시작」 · ☰ 더보기 맨 위 첫 항목 · 「v3.96」

남현님 요청 **「기능이 너무 많다」 · 「간단하게, 가독성 높게」**. 기능을 줄이는 대신 **찾는 길**을 만들었습니다 — 긴 문단 없이 카드·칩·한 줄 설명만으로 된 안내 화면 하나와, ☰ 더보기 맨 위의 한 항목입니다.

### ① ☰ 더보기 맨 위 — 📘 별너울 사용 설명서
- 메뉴 **첫 그룹**에 `📘 별너울 사용 설명서 · 한눈에 보는 기능 안내 · 30초 시작`(`href="#manual"`)을 넣었습니다. 노란 테두리·배경으로 다른 항목과 구분됩니다.
- 모바일판·데스크톱판은 `layout.js` 가 「화면 버전(모바일판/데스크톱판/자동 선택)」 묶음을 메뉴 맨 위에 끼워 넣고 있었습니다. 설명서가 맨 위에 오도록 **그 묶음을 설명서 바로 아래로** 옮겼습니다.
- 좁은 화면(≤560px)은 메뉴 항목의 설명 줄(`.mi-txt small`)을 숨기는데, **설명서 항목의 「30초 시작」만은 남깁니다**(`.more-item-lead .mi-txt small`).

### ② `#manual` — 30초 시작 · 5탭 · 4묶음 · 팁 4줄
한 화면에 네 묶음, 모두 **1줄 설명**입니다(단계 50자 · 항목 46자 · 탭 30자 이내로 검사).

| 묶음 | 내용 |
|---|---|
| **1 · 30초 시작하기** | ① 오늘 밤(시간·구름·추천 천체) ② 라이브(폰을 하늘로 · 최대 180° 시야 · 시간 감기) ③ 지도·도감(밤하늘 한 장 · 상세·난이도) — 카드 전체가 그 화면 링크 |
| **2 · 하단 5개 탭** | 오늘 밤 · 지도 · 라이브 · 도감 · 더보기 — 각 1줄 + 바로 이동. 「더보기」 카드는 ☰ 메뉴를 그대로 엽니다 |
| **3 · 더보기 주요 기능** | 🔭 관측 준비(달력·명소 34곳·계산기·화각/위성) · 📸 사진·소통(내가 찍은 하늘·게시판·자료관·기록관) · 📖 배우기·소식(학습관·가이드/용어사전·뉴스) · ✨ 편의(우주 쿠키·AI 도우미·로그인/마이페이지) — 14줄 |
| **4 · 조작 팁** | 시야 ＋/−·시간 감기 / ⭐ 즐겨찾기 조준 / 레드라이트·홈 화면 추가 / 우주 쿠키 숨기기 — 4줄 |

- **넓은 여백 · 큰 제목 · 카드 위주**: `styles.css` 에 `mn-` 접두사 규칙을 더했습니다. 3단계 3열(≤720px 1열) · 5탭 5열(≤1080px 3열 · ≤860px 2열 · ≤359px 1열, 2열일 때 「더보기」가 한 줄 전체) · 4묶음 2×2(≤720px 1열).
- **레드라이트**: 색은 모두 `var(--text/--muted/--accent)` 토큰이라 `body.red` 에서 자동으로 붉게 바뀝니다. 흰색 반투명 바탕 두 곳만 붉은 반투명으로 덮었습니다.

### ③ 바로가기 — 설명서에서 그 화면으로
- 화면 링크 **15곳**(3단계 3 · 5탭 4 · 4묶음 12 중 중복 제외)이 모두 `views.js` 의 화면 전환을 그대로 씁니다. `#manual` 을 `VIEWS`·`META`·`MAP` 에 등록해 **주소 직접 입력·새로고침·뒤로 가기**가 모두 동작하고, 데스크톱 좌측 레일에도 「📘 사용 설명서」가 생깁니다.
- 「우주 쿠키」「AI 도우미」 카드는 그 자리에서 서랍을 엽니다(`SkyHist` 기록 → 뒤로 가기 한 번에 닫힘).
- 「더보기」 카드는 헤더의 ☰ 버튼을 눌러 메뉴를 엽니다. **같은 클릭**을 app.js 의 「바깥을 누르면 메뉴 닫기」 감시가 보고 방금 연 메뉴를 닫아 버려서, 이 클릭만 `stopImmediatePropagation()` 으로 멈춥니다(탭바 「더보기」와 같은 이유의 처리).

### 🧪 검증 — `tools/test_v396.py` (신규, 52항목)
- **A** 진입 — 더보기 첫 그룹·맨 위 여백 20px 이내·화면 버전 묶음이 아래로 밀림 · 클릭 → `#manual`·메뉴 닫힘·맨 위 · 주소 직접 진입 · 새로고침 유지 · `#calendar`→뒤로 가기→설명서 · 라이브→설명서→뒤로 가기→라이브
- **B** 구성 — 3단계(제목·링크·칩) · 5탭(4링크+1버튼) · 4묶음 4/4/3/3=14줄 · 팁 4줄 · 제목 4개 · **모든 설명이 한 줄**
- **C** 바로가기 — 링크 19개 전부 그 화면·그 주소 · 쿠키 카드 → 서랍 → 뒤로 가기 · AI 카드 → 창 · 더보기 카드 → ☰ 메뉴 · Escape
- **D** 레드라이트 — 본문 `rgb(234,133,103)` · 보조 `rgb(176,85,64)` · 강조 `rgb(255,106,61)` · 넘침 0
- **E** 320·390·1280 — 가로 넘침 0 · 화면 밖 카드 0 · 본문 13.9px · 항목 설명 12.2px · 줄 높이 36px 이상
- **F** 버전 — APP_RELEASE 39 · APP_PATCH 6 · 네 판 v3.96 · sw `2026-12-02.7` · 단일 파일판 외부 script 0 · views.js 등록

**결과: 로컬 52/52 · 실서버(Vercel) 52/52 · GitHub Pages 52/52** (배포 커밋 `e6879af`)
- 주소로 바로 `https://byeolneoul.vercel.app/#manual` — 자동 라우터를 거쳐 `mobile.html#manual`·`desktop.html#manual` 로 해시가 그대로 이어집니다. 단일 파일판(`별너울지도.html#manual`)도 같은 화면이 열립니다.

### 회귀 — 두 검사 도구의 시각 의존을 걷어냄
- `test_v395` A2 — 제보 화면(157°·−53°·69°)에서 **실행 시각에 따라** 소마젤란은하가 화면 밖으로 나가 실패했습니다. 두 은하가 함께 보이는 쪽(적경 3h · 적위 −71°)으로 시선을 옮겨 확인하도록 바꿨습니다.
- `test_v393` B9 — `setView` 가 다음 프레임에 그리는데 곧바로 픽셀을 읽어 **이전 화면**을 재고 있었습니다(rAF 두 번 대기 추가). 또 「글자가 있다」를 절대 밝기(합 330)로 봤는데, rank 3 이름은 알파 0.78·9.5px 라 실측 합이 188(끈 화면 20)이라 구조적으로 실패했습니다 → **켠 프레임이 더 밝은 픽셀**로 판정.
- 결과: `test_v395` **34/34** · `test_v394` **25/25** · `test_v393` **44/44** · `test_v392` **64/64** · `test_v391` **57/57** · `test_skymap_clean` **15/15** (버전 문자열만 v3.96 으로 맞춤)

### 바뀐 파일
- `index.html`(v3.96 · 더보기 첫 항목 · `#manual` 화면) · `views.js`(VIEWS·META·MAP 에 manual · 설명서 카드 처리) · `styles.css`(`mn-` 규칙 · `.more-group-lead`) · `layout.js`(화면 버전 묶음을 설명서 아래로)
- `app.js`(APP_PATCH 6 · 주석) · `sw.js`(`2026-12-02.7`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성)
- `tools/test_v396.py`(신규) · `tools/test_v395.py`·`tools/test_v393.py`(시각 의존 보정) · `tools/test_v391~395.py`(버전 문자열) · `README.md`

## 2026-12-02 업데이트 (39.5) — ✨ 라이브 하늘에 주요 별·성운·성단 이름 · 시야 최대 180° · 「v3.95」

남현님이 보낸 화면(IMG_2658 — 방위 157° 남동 · 고도 −53° · 시야 69°)에는 **별자리 이름 16개만 뜨고, 밝은 별 이름과 성운·성단 이름은 하나도 없었습니다.** 그 화면을 그대로 재현해 고친 판입니다. 같은 날 추가 요청 「라이브뷰의 최소 각을 180도로 해줘」도 함께 넣었습니다.

### ① 주요 별 이름 — 고정 20개 → 화면에 있는 밝은 별까지
- **원인** — 별 이름은 `labelStars` 20개(시리우스·베텔게우스…)만 그렸고, 그 별들은 모두 **지평선 위**일 때만 이름이 붙었습니다(`starByName`). 남쪽 하늘을 발밑(−53°)으로 내려다보면 20개 중 어느 것도 화면에 없어 **이름이 0개**였습니다.
- **고친 것** — 고정 20개는 그대로 두고, 지금 화면 안의 밝은 별 중 **한국어 고유 이름이 있는 별**을 밝은 순으로 더 그립니다. 시야에 따라 후보가 달라집니다.

| 시야 | 등급 한계 | 최대 | 바이어 표기 |
|---|---|---|---|
| 180~110° | 1.6등 | 12개 | — |
| 110~55° | 2.3등 | 20개 | — |
| 55~25° | 3.2등 | 30개 | — |
| 25° 이하 | 4.0등 | 40개 | α Cen·π4 Ori 등 허용 |

- 화면 밖(여백 16·24px)·겹침은 `drawLabel` 이 거르고, 겹치면 **위·아래로 한 번 비켜** 그립니다(격자 고도 이름 「30°」이 베텔게우스 자리를 막던 문제). 같은 별을 두 번 그리지 않도록 이번 프레임에 붙인 이름을 기억합니다.
- **결과** — 제보 화면과 같은 조건에서 **0개 → 5개**(카노푸스·아케르나르·레고르·아비오르·알세피나). 겨울밤 오리온·황소(65°)에서는 베텔게우스·리겔·알데바란 + 벨라트릭스·엘나스·알닐람·알니타크·사이프·민타카.

### ② 성운·성단·은하 이름 — 69° 에서도, 지평선 아래에서도
- **원인 세 가지** — ① `dsoIndex()` 가 **적위 −28° 아래를 통째로 제외**해 대·소마젤란은하·타란툴라 성운·에타 카리나 성운·오메가 센타우리가 목록에 아예 없었습니다. ② 두 블록 모두 **`지평선 아래`(고도 < 0)를 건너뛰어**, 발밑 남쪽 하늘에서는 대표 도감(오리온 대성운·안드로메다 은하…)도 사라졌습니다. ③ 확대 단계가 **48° 이하에서만** 켜져 기본·약간 넓은 시야(65~69°)에서는 성운·성단이 하나도 나오지 않았습니다.
- **고친 것** — 적위 제한과 지평선 제한을 없애고(카메라 앞이면 그립니다), **48~85° 에 5.5등 한 단계**를 더했습니다. 이 단계는 **한국어 이름이 있는 대표 천체만** 마커 20개·이름 12개까지(막은 하늘을 위해). 이름표 상한도 62° → 80°.
- **이름 보강** — OpenNGC 목록에는 NGC 번호만 있어 「NGC0292」로 나오던 것에 한국어 이름을 붙였습니다: **소마젤란은하**(NGC0292) · **47 투칸 구상성단**(NGC0104) · **에타 카리나 성운**(NGC3372) · **타란툴라 성운**(NGC2070) · **오메가 센타우리**(NGC5139). 목록에 은하 자체가 없던 **대마젤란은하**(LMC, 적경 5h23.6m · 적위 −69.76° · 0.9등)는 좌표를 직접 넣어 라이브 하늘·정보 창에 나오게 했습니다(「도감에서 보기」는 상세 카드로).
- 「오리온 대성운」을 「오리온」으로 줄여 버리던 표기 규칙도 고쳤습니다(성단 이름만 「… 성단」을 덜어 냄).
- **결과** — 제보 화면과 같은 조건에서 **0개 → 3개**(대마젤란은하·소마젤란은하·47 투칸 구상성단). 겨울밤 65°에서 오리온 대성운·플레이아데스, 확장(대표 도감)을 꺼도 같은 이름이 나옵니다.

### ③ 시야 최대 180° — 하늘 반구를 한 화면에
- `LIVE_FOV_MAX` 115° → **180°**. 입체 투영은 `kS = (H/2)/tan(fov/4)` 이므로 180°에서 `tan(45°) = 1` → **kS = H/2**, 중심에서 90° 떨어진 곳이 정확히 화면 위·아래 가장자리에 옵니다(반구 전체가 한 원 안에).
- 시야를 130°로 자르던 세 곳(`liveProjector`·`liveDraw`·`liveSkyRadius`)을 180°까지 열고, **별자리 이름을 125° 넘으면 숨기던 제한을 없앴습니다** — 180°에서도 1·2등급 큰 별자리 이름 22개가 남습니다.
- 슬라이더(로그 눈금)·－ 버튼·핀치가 모두 180°까지 도달하고, 180°에서 더 눌러도 그대로입니다. 시야 표시는 「180°」.

### 🧪 검증 — `tools/test_v395.py` (신규)
- **A** 제보 화면 그대로(157°·−53°·69°) — 별 이름 4개 이상 · 대마젤란은하·소마젤란은하 · 별자리 10개 이상 · 이름표 화면 안 · 중복 0
- **B** 겨울밤 오리온·황소(22:00, 65°) — 베텔게우스·리겔·알데바란 · 오리온 대성운·플레이아데스
- **C** 확대(25°) — 3~4등성 이름 · 바이어 표기(π4 Ori 등) · 8.5등 딥스카이 이름
- **D** 확장 OFF — 5.5등 wide 단계만으로 플레이아데스·오리온 대성운
- **E** 180° — 도달·표시·슬라이더 · **투영식과 2px 이내**(중심에서 θ 떨어진 별의 화면 거리 = (H/2)tan(θ/2)) · 별자리 22개 · 별 769개 · 콘솔 오류 0
- **F** 320·1280 — 180°에서 별자리 22개 · 가로 넘침 0 · 콘솔 오류 0
- **G** 버전 — APP_RELEASE 39 · APP_PATCH 5 · 네 판 v3.95 · sw `2026-12-02.6` · 단일 파일판 외부 script 0

**결과: 로컬 34/34 · 실서버(Vercel) 34/34 · GitHub Pages 34/34** (배포 커밋 `d20b05e`)
- 회귀(버전 문자열만 v3.95 로 맞춤): `test_v394` **25/25** · `test_v393` **44/44** · `test_v392` **64/64** · `test_v391` **57/57** · `test_skymap_clean` **15/15**
- `test_v393` C2(전천 지도 rank 3 이름)는 실행 시각의 하늘에 따라 3~6개로 달라져 실패하던 검사였습니다 — **밤 22:00 시각으로 고정**해 매번 같은 하늘을 재도록 바꿨습니다.

### 바뀐 파일
- `app.js`(APP_PATCH 5 — 별 이름 후보·딥스카이 단계·남반구 이름·시야 180°·은하수 이름표 순서)
- `index.html`(v3.95 · 시야 슬라이더 aria-label 180°) · `sw.js`(`2026-12-02.6`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성)
- `tools/test_v395.py`·`tools/shots_v395.py`(신규) · `tools/test_v391~394.py`(버전 문자열·C2 시각 고정) · `README.md`

## 2026-12-02 업데이트 (39.4) — 🔍 320px 검색 돋보기 아이콘이 사라지던 문제 · 검사 도구 정리 · 「v3.94」

낮 12시 정기 점검에서 찾은 것들입니다. 이번 판은 **사용자에게 보이는 수정 1건**과, 앞으로의 점검에서 **빨간 줄을 잘못 띄우던 검사 도구 2건**을 고쳤습니다.

### ① 좁은 화면(320px)에서 도감·용어사전 검색칸의 돋보기 아이콘이 사라짐
- **원인** — `.search-box` 가 `display:flex` 인데 아이콘 `<svg>` 에 `flex-shrink` 기본값(1)이 걸려 있었습니다. 화면이 좁아지면 입력칸(placeholder 가 길다)이 폭을 요구하고, 줄어들 수 있는 유일한 요소인 **아이콘이 폭 0까지 찌그러져** 돋보기가 보이지 않았습니다.
- **실측** — 320px 에서 `<svg>` 18×18 → **0×18**. 360·390·1280 에서는 18×18(정상)이라 넓은 화면에서는 보이지 않던 문제입니다. `getBoundingClientRect()` 로 확인.
- **고친 것** — `.search-box > svg { flex: 0 0 auto; }` + 입력칸 `min-width: 0`(줄어드는 몫은 입력칸이 가져감). 320·360·390 모두 **18×18** 로 돌아오고, 용어사전 검색칸은 16×16 그대로입니다.

### ② 검사 도구 — 코드는 그대로인데 빨간 줄이 뜨던 두 곳
- **`test_v393` C2** — 전천 지도의 rank 3 이름을 **손으로 고른 7개 이름**(사냥개자리·작은사자자리…)으로만 세어, 하늘에 따라 그중 몇 개가 뜨는지가 달라져 **12:00 실행에서 2개 → 실패**(아침 배포 때는 3개 이상). 데이터의 rank 3 전체(42종)와 견주고 **4개 이상**으로 판정하도록 바꿨습니다.
- **`sweep_v385_live`** — ① 버전 표기를 `별너울 v3.8x` 정규식으로만 받아 v3.9x 에서 실패 → `v3.\d{2}` ② 구름칸 0을 무조건 실패로 보아, **Open-Meteo 에 닿지 않는 실행 환경**에서 매번 빨간 줄 → 칸이 있으면 그대로 보고, 없으면 「기상 예보를 받지 못했어요 + ↻ 다시 시도」 대체 안내(`.cc-empty`·`#cloudRetry`)가 떠 있는지로 판정.

### 🧪 검증 — `tools/test_v394.py` (신규)
- **A** 320·360·390 — 도감·용어사전 돋보기 18×18/16×16 · 입력칸 120px 이상 · 가로 넘침 0 · 콘솔 오류 0
- **B** 1280 — 회귀 없음(도감 18×18 · 용어사전 16×16)
- **C** 고친 자리가 코드에 실제로 남아 있는지(다음 회차에 되돌아가지 않게) — CSS 2항목 · C2 동적 rank 3 · sweep 버전 정규식·예보 없음 판정
- **D** 버전 — APP_RELEASE 39 · APP_PATCH 4 · 네 판 v3.94 · sw `2026-12-02.5` · README 39.4 · 단일 파일판 외부 script 0

**결과: 로컬 25/25 · 실서버(Vercel) 25/25** (배포 커밋 `6cd9d4e`, 도구 정리 `8711152`)
- 회귀(버전 문자열만 맞춤): `test_v393` **44/44 로컬 · 54/54 실서버(Vercel·Pages)** · `test_v392` **64/64** · `test_v391` **57/57**
- 전 화면 실브라우저(`sweep_v385_live`): Vercel 320 **40/40** · 390 **40/40** · 1280 **38/38** · GitHub Pages 390 **40/40** — 16개 화면 콘솔 오류 0 · 가로 넘침 0 · 지역 서울 기본값 · 부산 금정구 Bortle 6 · 구름칸 13 · 명소 34 · 학습관 · 게시판 · 사진첩 · 뉴스 30 · 퀴즈 · AI 도우미 모두 정상

### 바뀐 파일
- `styles.css`(검색칸 아이콘 `flex: 0 0 auto` · 입력칸 `min-width: 0`)
- `app.js`(APP_PATCH 4) · `index.html`(v3.94) · `sw.js`(`2026-12-02.5`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성)
- `tools/test_v394.py`(신규) · `tools/test_v393.py`(C2) · `tools/sweep_v385_live.py`(버전·기상 판정) · `README.md`

## 2026-12-02 업데이트 (39.3) — 🌌 별자리 선을 스텔라리움 기본 서양식으로 · 라이브 하늘 별자리 이름 표시 · 「v3.93」

「스텔라리움이랑 너랑 별자리 모양이 다르고 / 너는 이름이 안 보여」 — 큰부리새자리를 보고 알았다는 제보에 대한 답입니다. 두 가지 모두 **별너울이 일부러 다르게 하고 있던 것**이 아니라, 선 데이터의 출처와 이름 표시 조건이 스텔라리움과 어긋나 있던 문제였습니다.

### ① 별자리 연결선 — Stellarium **기본 서양식(modern)** 으로 다시 생성
- **원인** — `tools/gen_sky_data.py` 가 스텔라리움의 **신규 IAU 스틱 피겨**(`skycultures/modern_iau`)를 쓰고 있었습니다. 스텔라리움 앱·웹의 **기본 화면은 전통 서양식**(`skycultures/modern`)입니다. 그래서 같은 별자리도 이어지는 별이 달랐습니다.
  · 큰부리새자리(Tuc) — `modern_iau` 는 **여섯 별의 고리**(2484–1599–118322–110838–110130–114996), `modern` 은 **두 줄**(110130–114996–1599 / 114996–2484). 남현님이 나란히 놓고 본 차이가 이것입니다.
- **고친 것** — 생성기의 URL 을 `skycultures/modern/index.json` 으로 바꾸고, `tools/source/stellarium-modern.json` 을 그 파일로 새로 내려받아 `python3 tools/gen_sky_data.py` 를 실행했습니다. `data.js` 는 **별·별자리 블록만** 다시 썼고(앞뒤 블록 바이트 동일 확인), 관측지·명소·도감·이벤트·용어·메타는 그대로입니다.
- **결과** — 별 **1,643 → 1,665개**(연결선이 가리키는 별 22개가 늘어남) · 별자리 88종 · **선분 695개**가 스텔라리움 `modern` 과 **한 개씩 전부 일치**(테스트 A4).
- **덤으로 고친 생성기 버그 둘** — ① 「기존 한국어 이름 이어받기」 정규식이 지금 저장 형식(5칸 `['이름',ra,dec,mag,bv]`)을 한 줄도 못 잡고 있어, 재생성하면 **아르크투루스→아크투루스**처럼 38개 이름이 d3-celestial 표기로 바뀌고 앱이 이름으로 찾는 밝은 별을 못 찾아 초기 화면 고르기에서 오류가 났습니다. ② 새로 들어온 별이 d3 표기로 기존 이름(예: 알 샤라시프)을 먼저 가져가 원래 별이 「²」가 되던 것도 막았습니다.
- 작은 별자리 8종(CVn·For·Ant·CMi·Vul·Sex·Men·Tel)은 **스텔라리움 modern 자체가 한 줄**입니다 — 앱에서도 한 줄로 보이는 것이 정상입니다(스텔라리움과 같은 그림).

### ② 라이브 하늘 별자리 이름 — 왜 안 보였나
다섯 가지가 겹쳐 있었습니다.
1. **`rank === 3 && fovDeg > 70` → 통째로 숨김** — rank 3 은 88종 중 **42종**입니다. 시야를 조금만 넓히면(70° 초과) 작은 별자리 이름이 한 개도 안 나왔습니다.
2. **화면 밖 이름 자리도 `drawn++`** — `drawLabel` 이 실패해도 개수를 세어, 화면 안에 보이는 별자리 이름 자리를 빼앗았습니다.
3. **`frac < 0.34` 제한** — 별자리 일부만 화면에 걸치면 이름이 사라졌습니다.
4. **지평선 아래 = 이름 없음** — 이름 자리를 `lh.u > 0`(지평선 위)일 때만 투영해서, 발밑 하늘을 내려다보면 **늘 지평선 아래에 있는 별자리**(큰부리새자리·센타우루스 등)는 선만 보이고 이름은 보이지 않았습니다. 화면 밖 이름 자리가 잡히면 그 좌표로 찍어 이름이 화면 밖으로 나갔습니다.
5. **(추가 발견)** 화면에 아무것도 없는 별자리도 **화면 가운데 좌표**로 후보에 들어가, 이름 개수와 겹침 판정을 잡아먹었습니다.
- **고친 것** — ① rank 제한 삭제(FOV **125°** 까지 rank 1·2·3 모두) ② 실제 뷰포트 안(여백 16·24px)일 때만 그리고 그때만 셈 ③ `frac` 하한 삭제(보이는 선분이 있으면 후보) ④ 이름 자리는 **지평선 아래라도 카메라 앞이면 그대로 투영**, 화면 밖이면 화면 안 선분 중심으로 폴백 ⑤ 화면에 아무것도 없는 별자리는 후보에서 제외 ⑥ 이름 개수 **45/32/22**(45° 이하/80° 이하/그 밖) ⑦ 이름 자리가 고도 링 이름(「−60°」)이나 다른 글자와 겹치면 **16·30px 비켜 놓기**.
- 검증용 `LiveSky.conLabels()` — 이번 프레임에 캔버스에 **실제로 쓴** 이름 목록(약자·이름·좌표·rank).

### ③ 전천 지도 이름 상한
- 상한 24 → **36**, rank 3 은 10개에서 끊기던 것을 **24개**까지. 겹침은 `putLabel` 이 직접 거르므로 화면에 들어가는 만큼 채웁니다(390px 화면에서 24개 · rank 3 이름 7개 확인).

### 🧪 검증 — `tools/test_v393.py` (신규)
- **A** 별자리 선 — 큰부리새자리 선분 3개·α·γ·ζ·β1 네 별(여섯 별 고리 아님) · **88종 선분 수가 스텔라리움 modern 과 전부 일치(695개)** · 큰곰·오리온 대조 · 별 1,665개·이름 18개 그대로·중복 0 · 관측지/도감/이벤트/메타 그대로 · 콘솔 오류 0
- **B** 라이브 이름 — 지평선 아래(고도 −60°) 큰부리새자리 FOV 65°/85° 이름 표시 · rank 3 이름 12개(85°) · FOV 115° 에서도 표시 · 이름 22개 전부 화면 안 · 오리온 회귀 · 이름 끄면 0개 · **캔버스 픽셀 차이로 글자가 실제로 그려졌는지 확인**(1440px 중 320px 변화) · 프레임 3.4ms
- **C** 전천 지도 — 이름 24개 · rank 3 7개 · 도형 밖 0개
- **D/E/F** 버전(APP_RELEASE 39 · APP_PATCH 3 · 네 판 v3.93 · sw `2026-12-02.4` · README 39.3) · 320/390/1280 이름 표시·넘침 0·콘솔 오류 0 · 실서버(Vercel·Pages) 서빙

**결과: `tools/test_v393.py` 로컬 44/44 · Vercel·GitHub Pages 54/54**(배포 뒤 실서버 검증 F 10항목 포함)
- 회귀(버전 문자열만 v3.93/`2026-12-02.4` 로 맞춤): `test_v392` **64/64** · `test_v391` **57/57** · `test_v388` **71/71**(배포 뒤) · `test_skymap_clean` **15/15** · `test_v390` **23/24** — A1 은 이 환경에서 **v3.93 이전 코드로도 똑같이 실패**하는 기존 문제(합성 표본 0.64초로 20° 를 다 못 따라감, 옛 app.js 로 되돌려 재현 확인).
- **정직한 기록** ① 큰부리새자리는 **한국(위도 37.2°)에서 늘 지평선 아래**입니다(최고 고도 약 −12°). 이름 표시 검증은 발밑 하늘(고도 −60°)을 내려다보는 상태에서 했습니다. ② 스텔라리움과의 비교는 **선 데이터(modern)** 기준이고, 색·굵기·이름 글꼴은 별너울 자체 규칙입니다. ③ 실기기(아이폰) 확인은 남현님 몫입니다.
- 스크린샷(실서버 · `tools/shots_v393.py`): `screenshots/v393/live-tuc-320-fov65.png` · `-fov85.png` · `live-tuc-390-fov65.png` · `-fov85.png` · `live-tuc-1280-fov65.png` · `-fov85.png` · `skymap-390.png`

### 바뀐 파일
- `tools/gen_sky_data.py`(URL `modern` · 기존 이름 이어받기 정규식 · 이름 우선순위) · `tools/source/stellarium-modern.json`(새로 받음) · `data.js`(별·별자리 블록 재생성)
- `app.js`(별자리 이름 후보·뷰포트 판정·비켜 놓기·`LiveSky.conLabels`·전천 지도 상한·APP_PATCH 3)
- `index.html`(v3.93) · `sw.js`(`2026-12-02.4`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v393.py`·`tools/shots_v393.py`(신규) · `tools/test_v388~v392.py`(버전 문자열) · `README.md`

## 2026-12-02 업데이트 (39.2) — 🌐 지역별 자북 편각 자동 보정 · 🧭 나침반 정확도 낮음 자동 안내(8자) · 「v3.92」

「아무것도 모르는 사용자는 수정 못할 텐데 / 너가 다 해주면 안 되는 거야?」에 대한 답입니다. 지난 판(v3.91)은 **직접 드래그해서 방위를 맞추는 법**을 열어 두었지만, 그건 이미 방위가 틀렸다는 걸 아는 사람의 이야기입니다. 이번 판은 **아무 조작 없이도** 진북에 맞고, 안 맞을 때는 **폰이 먼저 알려 주는** 쪽으로 두 가지를 넣었습니다.

### ① 🌐 자북 편각(Magnetic Declination) 자동 보정 — `magDeclination(lat, lon)`
- 아이폰 사파리의 `webkitCompassHeading` 은 **자북(magnetic north)** 기준입니다. 별너울의 하늘은 **진북(true north)** 기준이라, 한국에서는 자북이 진북보다 약 **9° 서쪽**에 있어 화면이 그만큼 돌아가 있었습니다.
  → **진북 방위 = 자북 방위 + 편각**. 서울/오산(2026년) **-9.03° / -8.93°** → 자북 89.0° 가 진북 80.0° 로 맞습니다.
- **NOAA/NCEI WMM2025**(세계자기모델, 2025.0~2030.0) 12차 구면조화식과 계수 90개를 그대로 옮겨, **관측지 어디서든** 그 자리의 편각을 계산합니다(해수면·세속변화 포함). 표를 미리 계산해 두는 대신 매번 계산하되, 같은 자리(0.01°·연도)는 캐시해 표본마다 불려도 부담이 없습니다(200회 0.3ms 수준).
- 정확도: 같은 계수의 NOAA 원본 구현(pygeomag)과 **서울·오산·런던·시드니·뉴욕·키토·케이프타운·레이캬비크에서 소수 셋째 자리까지 일치**했습니다(±0.002°). 브리프의 **-8.7°** 는 WMM2020 값이고, WMM2025 로 계산하면 **-9.0°** 입니다.
- 적용은 **iOS 나침반 표본에만** 합니다(`if (iosOk && magDeclOn)`). 안드로이드의 `alpha` 기반 방위는 브라우저마다 기준이 달라 건드리지 않았습니다.
- 관측지를 바꾸면(내 위치·지역 고르기·좌표 직접 입력) 그 자리의 편각으로 다시 계산합니다 — 카드의 값·나침반 기준·화면이 함께 갱신됩니다(`refreshDeclination`).
- ⚙ 조작 카드(`#liveOptCard`)에 **`🌐 자북 편각 자동 보정`** 스위치(`#liveMagDecl`, `role="switch"`)를 넣었습니다 — **기본 ON**, 상태 줄에 그 자리의 편각이 **「-9.0° 적용」** 처럼 보입니다. 끄면 **「-9.0° 꺼짐」** 이고 들어온 값을 그대로 씁니다. 설정은 `localStorage['bw.magDecl']` 에 남습니다.
- 스위치를 켜고 끄면 화면은 **즉시** 그만큼(9°) 달라집니다 — 나침반 기준이 자북↔진북으로 바뀌는 것이니 당연한 변화인데, 드리프트 보정은 9° 를 따라가는 데 30초쯤 걸립니다. 그래서 `setMagDecl` 이 `track.q`(기기 자세)와 `track.comp`(나침반 기준)을 **같은 만큼 한 번에** 옮깁니다(`shiftTrackAz`).
- 센서 원시값 줄도 **`나침반 89° (정확도 6°) → 진북 80° · α 280° β 107° γ 0° · 자이로 연결`** 처럼 **자북 값과 진북 변환값을 함께** 보여 줍니다(무엇이 적용됐는지 투명하게).

### ② 🧭 나침반 정확도가 낮을 때 — 「8자로 흔들어 주세요」 자동 안내 (`#liveCompHint`)
- 실내 자기 간섭으로 방위가 크게 틀어지면, 초보자는 **이유를 모른 채** 화면만 들여다봅니다. 이제 폰이 먼저 말합니다.
- `live.sensor === true` 이고 iOS 정확도(`webkitCompassAccuracy`)가 **< 0(미보정) 또는 > 25°** 인 상태가 **2.5초** 이어지면, 하늘 위쪽에 작은 띠 배너가 스르르 나타납니다.
  **🧭 나침반 정확도가 낮아요 · 폰을 8자로 천천히 흔들어 주세요** + **정확도 44°** + **닫기**
- 정확도가 **0~20°** 로 회복되면 **저절로 사라집니다**(20~25° 는 애매 구간이라 표시 상태를 유지).
- **닫기**를 누르면 그 페이지 세션에서는 다시 뜨지 않습니다(`COMP_HINT.dismissed`). 센서를 끄면 즉시 내려갑니다.
- 자리 — HUD 칩 줄 바로 아래·오른쪽 「확장」 칩을 비켜 왼쪽(`left:10px; right:96px`), z 100(첫 방문 「지역을 골라 주세요」 z 96 보다 위, 시트·서랍 z 120 보다 아래). 화면 가운데(하늘 중심)는 덮지 않고, `pointer-events` 는 닫기 버튼에만 있습니다.

### 🧪 검증 — `tools/test_v392.py` (신규)
- **A** 편각 계산 — 서울/오산 -9.0±0.4° · 세계 8곳 NOAA 기준값과 0.2° 안쪽 · 부호(런던·시드니 +, 뉴욕·케이프타운 −) · 같은 좌표 캐시 일정 · 200회 50ms 미만
- **B** 자동 보정 — 자북 표본 → 진북 80°·215° · OFF 면 들어온 값 그대로(9° 어긋남) · 다시 켜면 복귀 · `localStorage` 유지 · 원시값 줄의 「→ 진북」 · **관측지를 런던으로 바꾸면 편각 +1.2° 로 라벨·화면이 그 차이(≈10.3°)만큼 즉시 이동**
- **C** 스위치 UI — `#liveOptCard` 안 · role=switch · 기본 ON · 「-9.0° 적용/꺼짐」 · 설명 문구 · 44px · v3.91 자동 보정 스위치와 공존
- **D** 정확도 안내 — 1.6초엔 안 뜸 · 2.5초에 뜸 · 문구·정확도 숫자 · 12° 회복 시 자동 소멸 · 미보정(-1) · 닫기 뒤 재발 없음 · 20~25° 애매 구간 · 센서를 끄면 내려감
- **E/F/G** 버전(APP_RELEASE 39 · APP_PATCH 2 · 네 판 v3.92 · sw `2026-12-02.3` · README 39.2) · 320/390/1280 넘침·콘솔 오류 0 · 배너가 하늘 가운데·「확장」 칩을 덮지 않음 · 실서버(Vercel·Pages) 서빙

**결과: `tools/test_v392.py` 로컬 64/64 · Vercel·GitHub Pages 각 72/72**(배포 뒤 실서버 G 8항목 포함)
- 회귀(배포 뒤 실서버 확인 포함): `test_v391` 57/57 · `test_v390` 24/24 · `test_v389` 53/53 · `test_v388` 71/71 · `test_v387` 90/90 · `test_v386` 18/18 · `test_v385` 90/90 — **버전 문자열만 v3.92/`2026-12-02.3`** 으로 맞추고, 나침반 표본 규약이 바뀐 스위트는 `open_page`/`JS_PRELUDE` 에 **자북 변환 shim** 을 넣었습니다.
- 합성 센서: `test_orientation` 8/8 · `test_alt90_v363` 31/31 · `test_quat_zenith_v371` 11/11 · `test_live_motion` **A~H 통과**(I 천정 왕복은 v3.88 부터의 기존 실패).
- **정직한 기록** ① 물리 아이폰에서는 이 환경으로 직접 돌려 볼 수 없습니다(합성 센서로만 확인) — **실기기 확인은 남현님 몫**입니다. ② iOS 가 주는 `webkitCompassHeading` 이 빌드에 따라 이미 진북일 가능성은 배제할 수 없습니다(Apple 문서 표기는 'magnetic north'). 실기기에서 스텔라리움이나 실제 나침반과 **9° 차이**가 보이면 ⚙ 조작의 🌐 스위치를 끄면 됩니다. ③ v3.89·v3.90·v3.91 회귀는 표본의 `heading` 을 **진북 방위**로 넣는 옛 규약을 쓰므로, 각 스위트의 `open_page` 가 `LiveSky.feed` 를 감싸 **자북 방위로 바꿔 넣습니다**(편각 경로 자체는 `test_v392` 가 검증). ④ `test_v390` A1 은 이 환경에서 v3.90 코드로도 똑같이 실패하는 **기존 환경 문제**입니다.
- 스크린샷: `screenshots/v392/live-declcard-320.png` · `live-declcard-390.png` · `live-declcard-1280.png` · `live-declcard-off-390.png` · `live-comphint-320.png` · `live-comphint-390.png` · `live-comphint-1280.png` · `ver-392.png`

### 바뀐 파일
- `app.js`(`WMM`·`magDeclination`·`siteDeclination`·`shiftTrackAz`·`setMagDecl`/`paintMagDecl`/`loadMagDecl`·`COMP_HINT`·`showCompHint`/`hideCompHint`/`accWatchSample`/`accWatchTick`·`onOrientation` 편각 적용·`paintSensorRaw` 진북 표시·`LiveSky.declination/magDecl/compHint`·APP_PATCH 2)
- `index.html`(`#liveMagDecl`·`#liveMagDeclState`·`#liveMagDeclNote`·`#liveCompHint`·`#liveCompHintAcc`·`#liveCompHintX`·v3.92)
- `styles.css`(`.lo-head-decl`·`.live-comp-hint`·`.lch-*`)
- `sw.js`(`2026-12-02.3`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v392.py`(신규) · `tools/shots_v392.py`(실서버 스크린샷) · `tools/test_v385~v391.py`·`test_alt90_v363.py`·`test_quat_zenith_v371.py`·`test_live_motion.py`(버전 문자열·자북 표본 shim) · `README.md`

## 2026-12-02 업데이트 (39.1) — 🧭 스텔라리움식 자이로 추적 · 추적 중 좌우 드래그로 방위 맞추기 · 센서 원시값 · 「v3.91」

스텔라리움(iOS 네이티브)은 CoreMotion 의 `xTrueNorthZVertical` — 자이로·가속도·**3축 원시 자기장 벡터**를 함께 퓨전합니다. 그런데 웹(Safari)은 3축 자기장을 주지 않고 `webkitCompassHeading` 한 각도만 줍니다. 그 값이 실내 자기 간섭이나 기울기 때문에 150~180° 틀어지면, 자이로가 아무리 정확해도 `trackCorrect()` 가 **멈출 때마다 화면을 틀린 방향으로 되돌렸습니다.** 이번 판은 그 구조를 스텔라리움처럼 **「사용자가 방위를 잡고, 자이로가 그 방향을 지킨다」** 쪽으로 바꿨습니다.

### ① 🖐 추적 중 좌우 드래그 — 방위 맞추기 (`trackCalDrag`)
- 실시간 추적(`live.sensor === true`) 중 **한 손가락 가로 이동(dx)** 만큼 화면 방위가 1:1로 돌아갑니다. 세계 수직축 둘레로 기기 자세(`track.q`)를 **증분** 회전하고 **같은 만큼 `calAz` 를 옮깁니다** — 둘을 함께 움직여야 나침반 보정이 방금 맞춘 방위를 도로 끌어당기지 않습니다.
- 세로 이동(dy)은 쓰지 않습니다 — **고도·롤은 중력·자이로 그대로**입니다(스텔라리움에서 하늘을 끌어 방위만 맞추는 것과 같습니다).
- 증분 회전이라 드래그 중에도 중력·자이로가 반영한 고도·롤 변화를 덮어쓰지 않습니다.
- 처음 움직이면 `track.manualCal = true` 로 **나침반 끌려감이 멈추고**, 손을 뗄 때 토스트 **「방위를 맞췄어요 · 자이로가 이 방향을 유지합니다」**. ⚙ 조작 카드의 상태 줄도 「방위 고정됨 · 자이로 유지」로 바뀝니다.
- 예전에는 추적 중 8px 만 움직여도 **센서가 꺼졌습니다**. 이제 드래그가 방위 보정으로 이어지고, 센서가 아직 정렬되지 않았을 때(`track.ready` 전)만 예전처럼 끕니다.
- 부호는 수동 드래그와 같습니다(`yawSign`) — 기기를 뒤집거나 옆으로 기울인 자세에서도 손가락을 따라갑니다.

### ② 🧭 「나침반 자동 보정」 스위치 — 자이로 우선 (`#liveOptCard`)
- ⚙ 조작(`#liveControls`) 안에 **`#liveOptCard`** 를 새로 두고, 그 안에 **`🧭 나침반 자동 보정`** 스위치(`#liveCompAuto`, `role="switch"`)를 넣었습니다.
  - **켜짐(기본)** — 지금까지처럼 멈출 때·느릴 때 나침반이 방위를 천천히 당깁니다.
  - **꺼짐** — **처음 한 번만** 나침반으로 방위를 잡고, 그 뒤로는 **자이로+중력만**으로 추적합니다. 실내에서 나침반이 180° 틀어질 때 가장 안정적입니다.
- 설정은 `localStorage['bw.compassAuto']` 에 저장돼 새로 열어도 유지됩니다.
- 스위치는 **「지금 화면을 자이로가 지키고 있는가」** 를 보여 줍니다 — 좌우 드래그로 방위를 잡아 둔 상태에서 누르면 자동 보정을 다시 켜고(고정 해제), 켜져 있으면 끕니다.
- **`🎯 방향 맞추기`**(`#liveCalBtn`·`#liveCalBtnQ`)는 지금 보는 방위로 `calAz` 를 다시 잡고 **고정을 풉니다**(자동 보정을 스스로 꺼 두었다면 그 설정은 그대로).
- 나침반 당김 조건은 한 곳 — `compassPullOn()` = `autoComp && !manualCal`. `trackCorrect()` 의 방위 보정·자이로가 끊겼을 때의 오일러 추종(`!usingGyro`)·**창 복귀 재정렬의 방위**까지 이 조건을 따릅니다. (재정렬은 `comp+calAz` 로 자세를 다시 세우므로 방위를 잡아 둔 오프셋은 유지됩니다.)

### ③ 📊 센서 원시값 진단 줄 (`#liveRawRow`)
- `#liveOptCard` 아래에 **`센서 원시값`** 한 줄을 4Hz 로 갱신합니다 — iOS 가 실제로 넘기는 값을 가공 없이(반올림만) 보여 줍니다.
  `나침반 48° (정확도 15°) · α 120° β 125° γ -3° · 자이로 연결`
- 정확도가 음수(**미보정**, `webkitCompassAccuracy < 0`)면 `정확도 미보정 -1° · 안 씀` 으로 알리고, 그 표본이 화면을 돌리지 않는지(`used:false`)도 함께 드러납니다. 센서를 끄면 `나침반 — 센서 꺼짐`.
- 실기기에서 스텔라리움과 나란히 놓고 **어느 값이 틀어지는지** 바로 확인하는 용도입니다.

### 🧪 검증 — `tools/test_v391.py` (신규)
- **A** 카드·스위치(`#liveControls #liveOptCard` · role=switch · 기본 켜짐 · 끄기/켜기 · `localStorage` 유지 · 안내 문구)
- **B** 추적 중 드래그 — 오른쪽 100px → 방위가 `dx × fov/화면높이` 만큼 1:1 감소 · `calAz` 동시 이동 · 센서 유지 · `manualCal` · 안내 토스트 · 세로 드래그 무시 · 되밀기 · 고도 −30°·+80° 자세
- **C** 나침반 고정 — 켜짐이면 15° 따라감 / 잡은 뒤 15°·180° 흔들림에 끌려감 0 / 꺼짐이면 초기 1회만 / 다시 켜면 복귀 / 🎯 로 고정 해제
- **D** 원시값 줄 — 방위·정확도(6°·15°)·αβγ(부호 유지)·자이로 연결·미보정 표시·센서 꺼짐
- **E/F/G** 버전(APP_RELEASE 39 · APP_PATCH 1 · 네 판 v3.91 · sw `2026-12-02.2` · README 39.1) · 320/390/1280 넘침·콘솔 오류 0 · 시트를 닫고 드래그 → 다시 열면 「방위 고정됨」 · 실서버(Vercel·Pages) 서빙

**결과: `tools/test_v391.py` 로컬 57/57 · Vercel·GitHub Pages 63/63**(배포 뒤 실서버 확인 6항목 포함)
회귀: `test_v390` · `test_v389` · `test_v388` · `test_v387` · `test_v386` · `test_v385` — 버전 문자열만 v3.91/`2026-12-02.2` 로 맞춰 다시 통과시켰습니다.
- `test_v389` 53/53 · `test_v388` 71/71 · `test_v387` 90/90 · `test_v386` 18/18 · `test_v385` 90/90 · `test_v390` 30/30(실서버 포함 29/30 — 아래 A1)
- 합성 센서: `test_orientation.py` 8/8 · `test_alt90_v363.py` 31/31 · `test_quat_zenith_v371.py` 11/11 · `test_live_motion.py` A~H 통과 — **I(천정 왕복)는 v3.88 부터의 기존 실패**입니다.
- **정직한 기록** ① 물리 아이폰에서는 이 환경으로 직접 돌려 볼 수 없습니다(합성 센서로만 확인) — 실기기 확인은 남현님 몫입니다. ② `test_v390` 의 A1 은 이 환경에서 **v3.90 코드로도 똑같이 실패**합니다(합성 `devicemotion` 표본이 들어와 `motionSeen` 이 켜지면 오일러 추종 대신 느린 나침반 당김만 남아, 0.64초 표본으로는 20° 차이를 다 못 따라감) — 이번 변경과 무관합니다. ③ `test_v385` 의 `test_moderation` 은 두 번에 한 번 정도 시간 초과로 실패합니다(다시 돌리면 90/90, 기존 목 모의 인증 타이밍 문제). ④ 나침반 고정 상태에서 앱을 백그라운드에 다녀오면 창 복귀 재정렬은 `나침반+calAz` 로 자세를 다시 세웁니다 — 방위 오프셋은 유지되지만, 그 사이 나침반 값 자체가 달라졌다면 그만큼은 반영됩니다.
스크린샷(모두 실서버 Vercel 촬영): `screenshots/v391/live-optcard-320.png` · `live-optcard-390.png` · `live-optcard-pinned-390.png` · `live-optcard-1280.png` · `live-optcard-pinned-1280.png` · `ver-391.png`(☰ 더보기 「별너울 v3.91」)

### 바뀐 파일
- `app.js`(`compassPullOn` · `trackCalDrag` · `track.autoComp/manualCal/raw` · `trackCorrect` 가드 · `onOrientation` 가드·원시값 · `calibrateLive` 고정 해제 · `setCompassAuto`·`paintCompassAuto`·`paintSensorRaw` · 추적 중 드래그 분기 · `LiveSky.state/autoCompass/paintRaw`) · `index.html`(`#liveOptCard`·`#liveCompAuto`·`#liveRawRow`·v3.91) · `styles.css`(`.live-opt-card`·`.lo-switch`·`.lo-raw`) · `sw.js`(`2026-12-02.2`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v391.py`(신규) · `tools/test_v385~v390.py`(버전 문자열) · `README.md`

## 2026-12-02 업데이트 (39.0) — 🧭 나침반 180° 반전 긴급 복구(v3.89 보정 되돌림) · iOS 미보정 나침반 값 차단 · 「v3.90」

긴급 핫픽스입니다. v3.89 에서 넣은 나침반 보정이 **실기기에서 방위를 정반대로** 뒤집었습니다.

### ① 🧭 방위가 180° 반대 — 원인과 복구
제보: 아이폰(`IMG_2638`) **고도 17° · β≈107°**(폰을 세워 하늘로 젖힌 자세)에서 실제로는 **80°(동)** 쪽 하늘을 보는데 화면 방위가 **260°(서)**.
- **원인**: v3.89 는 `webkitCompassHeading` 을 '화면 위(+Y, 상단 가장자리)' 방위로 보고, 이번 표본의 자세에서 +Y·−Z 방위 차이(Δ)를 계산해 카메라 기준으로 옮겼습니다(`카메라방위 = h + Δ`, `compassToCamAz`). 그런데 이 자세(β≈107°)에서는 +Y 가 사용자 쪽으로 넘어가 **Δ 가 정확히 180°** 가 됩니다. iOS 가 실제로는 카메라 방위(80°)를 주는데 코드가 180°를 더해 260°로 뒤집은 것입니다 — 되돌려야 할 값을 오히려 180° 만든 셈입니다.
- **복구**: `compassToCamAz`(와 그 보조 `azOf`)를 **삭제**하고, 들어온 나침반 값을 **자세로 옮기지 않고 그대로**(`A.mod(heading, 360)`) `track.comp` 에 쌓습니다. `track.compK`(β≈90° 앞뒤에서 쓰던 마지막 yaw 보정·coasting)도 함께 삭제 — 값이 넘김 구간에서 끊기지 않으므로 따로 보정할 구간이 없습니다.
- `pushCompass` 의 중앙값(5표본)·이상치 차단(45° 초과 12표본)은 그대로라, 순간적인 180° 튐은 여전히 걸러집니다.
- `🕹️ 방향 맞추기`(`calAz = track.az − track.comp`)도 그대로라 의미가 바뀌지 않습니다.

### ② 🧭 iOS 나침반 미보정 값이 화면을 돌리지 않게
- `webkitCompassAccuracy < 0` 은 Core Location 의 **'나침반 미보정'** 표시이고, 그때 방위 값은 통째로 틀릴 수 있습니다(v3.89 이전 제보 "가끔 180° 반대"의 한 원인).
- 이제 이런 표본은 **이미 기준이 잡힌 뒤(`track.comp != null`)에는 버립니다** — 화면이 획 돌지 않고 자이로 적분·마지막 정상 값으로 이어 갑니다. 기준이 아예 없는 **처음 1회만** 받아들여 화면이 뜨게 하고, 보정된 값이 오면 이상치 차단(12표본) 뒤 새 기준으로 갈아탑니다.
- `trackCorrect` 는 이미 `acc < 0 || acc > 25` 를 보정에서 빼고 있었으니, 이번 변경으로 **초기 정렬까지 같은 기준**을 따릅니다.

### 🧪 검증 — `tools/test_v390.py` (신규)
- **A** 실기기 재현 — 고도 17°(β 107°)에서 80°(동)를 보면 화면 80°(260° 아님) · 방위 0·80·180·260° · 고도 5·17·40·60° · β 20~170° 전 구간 · γ −40·0·+40° · 그 자세의 화면 위(+Y) 방위(260°)를 쓰지 않음
- **B** 미보정(`accuracy −1`) 180°·260° 틀린 값 40표본 → 화면·`comp` 그대로(오차 0.00°) · 보정값(`accuracy 10`)의 같은 편차는 12표본 뒤 새 기준으로 수용 · 세션 첫 표본이 미보정이어도 화면은 뜸(그때만 수용) · 콘솔 오류 0
- **C/D** 코드·버전(`compassToCamAz`·`compK` 없음 · `pushCompass(heading, now)` · `compGood` 가드 · APP_RELEASE 39/APP_PATCH 0 · 네 판 v3.90 · sw `2026-12-02.1` · README 39.0) · 실서버(Vercel·Pages) 서빙·`app.js` 확인

**결과: `tools/test_v390.py` 30/30 — 로컬 24/24 · Vercel 30/30(실서버 확인 포함) · GitHub Pages 30/30**
회귀(배포 후): `test_v389.py` **57/57**(로컬 53 · 실서버 포함) · `test_v388.py` **71/71** · `test_v387.py` **90/90** · `test_v386.py` **18/18** · `test_v385.py` **90/90**
합성 센서 회귀: `test_orientation.py` **8/8** · `test_alt90_v363.py` **31/31** · `test_live_motion.py` A~H 통과 — **I(천정 왕복)는 v3.88 부터의 기존 실패**입니다(극점에서 표시 방위 숫자만 한 프레임 180°, 그려지는 하늘은 고정 — 이번 변경과 무관).
스크린샷: `screenshots/v390/ver-390.png`(실서버 390 · ☰ 더보기 하단 「별너울 v3.90」)

### ⏪ v3.89 의 나침반 관련 테스트 입력도 복원
- `tools/test_orientation.py`(`top_az` → `cam_az`) · `tools/test_alt90_v363.py`(`__poseH`) · `tools/test_live_motion.py`(`__compass`) · `tools/test_v389.py` — v3.89 에서 '화면 위(+Y) 방위 + β>90° 면 +180°' 로 바꿔 두었던 나침반 입력을 **카메라 방위(= `webkitCompassHeading` 그대로)** 로 되돌렸습니다. `test_v389.py` 에는 **C10**(미보정 값 차단)·**C11**(보정된 값은 수용)을 더했습니다.

### 바뀐 파일
- `app.js`(`compassToCamAz`·`azOf`·`compK` 삭제 · `pushCompass` · `onOrientation` 나침반 정확도 가드 · `appVersionLabel` v3.90) · `index.html`(v3.90) · `sw.js`(`2026-12-02.1`) · `build.py`(버전 출력) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v390.py`(신규) · `tools/test_v389.py`·`test_v385~v388.py`(버전 문자열·나침반 입력) · `tools/test_orientation.py`·`test_alt90_v363.py`·`test_live_motion.py`(나침반 입력 복원) · `README.md`

## 2026-12-01 업데이트 (38.9) — ⏪ 시간 역재생(라이브·전천 지도) · 🧭 iOS 나침반 180° 반전 보정 · 🍪 떠다니는 쿠키 클릭 통과·떨림 제거 · 「v3.89」

남현님 제보 세 가지를 넣었습니다.

### ① ⏪ 라이브 하늘 & 전천 지도 — 시간 역재생 (`◀ 뒤로`)
- 라이브 하늘 시간 카드(`#liveTimeCard`)에 **`▶ 앞으로 | ◀ 뒤로` 두 칸 방향 토글**(`#ltcDir`)을 넣었습니다. 재생 중에도 방향을 바꾸면 **그 자리에서** 반대로 흐릅니다.
- 전천 지도·라이브 하늘의 타임머신 도크에도 같은 토글(`[data-tm-dir]`)을 넣었습니다 — `일몰부터`·`지금` 옆의 칩 하나로 `▶ 앞으로` ↔ `◀ 뒤로` 를 오갑니다.
- 재생 속도는 **크기 그대로** 두고 부호만 바꿉니다(30분/초 → 초당 −30분). 라벨·스크린리더 값을 함께 갱신합니다.
  - 시간 카드: `역재생 중 · -30분/초` · 카드 머리글 `… · 역재생 중` · 🕒 버튼 `⏸`
  - 타임머신: 시계 `07:12 · 역재생` · 속도 다이얼 `◀ 30분/초` · `aria-valuetext="역재생 30분/초"` · 재생 버튼 아이콘 `◀`
  - 방향 토글은 `aria-pressed` 로 켜짐/꺼짐을 알립니다(`▶ 앞으로`=`true` 기본).
- **별·행성·달·태양·황도·지평선·고도/방위·시각**은 모두 같은 시뮬레이션 시각(`state.simJd`)에서 계산되므로, 역재생하면 **과거 시각의 하늘**이 그대로 그려집니다(시각 칸·요약 날짜·🕒 버튼도 함께 거꾸로).
- 라이브 뷰에서는 **날짜 경계 없이** 계속 과거로 흐릅니다(기존 정방향과 같은 `free` 재생). 타임머신 도크는 그 밤 창(일몰~일출) 안에서 움직이고, `◀ 뒤로` 로 시작하면 **일출 직전(0.98)에서 거슬러 올라가** 일몰에서 멈춥니다(정방향은 일출에서 멈춤).

### ② 🧭 iOS 실시간 추적 나침반 180° 반전 — 원인과 수정
제보: **"아직도 gps(나침반/방위)가 180도 반대로 잡히는 경우가 있어"**.
- **원인**: iOS 의 `webkitCompassHeading` 은 WebKit 이 Core Location(`CLHeading.magneticHeading`) 값을 그대로 넘기는 값이고, Core Location 의 방위는 **기기 상단 가장자리(+Y, 화면 위)** 를 수평면에 투영한 방향입니다(카메라 −Z 가 아님). 폰을 세워(β≈90°) 하늘 쪽으로 젖히면 **+Y 가 사용자 쪽으로 넘어가 방위가 180° 뒤집히는데 카메라는 같은 방향을 계속 봅니다.** 기존 코드는 `qAlignNorth` 로 `camDir(q)`(−Z)를 이 값에 맞춰, 그 순간 하늘 전체가 180° 돌아갔습니다. (`pushCompass` 의 12표본 뒤 새 기준 수용도 이 180° 를 '진짜 회전'으로 받아들였습니다.)
- **수정** (`app.js` `compassToCamAz` 신설): 나침반 값을 **이번 표본의 자세에서 계산한 +Y·−Z 방위 차이(Δ)** 로 옮겨 **카메라 기준 방위**로 바꿔 `track.comp` 에 넣습니다 — `카메라방위 = h + Δ`. β가 90°를 지날 때 `h` 와 `Δ` 가 정확히 반대로 움직여 **합은 연속**입니다(180° 튐 없음). 기기를 옆으로 기울인 자세(γ≠0)에서 화면 위와 카메라의 수평 방향이 90° 가까이 벌어져도 정확합니다(단순히 180°만 더하던 방식과 다릅니다).
- 화면 위가 수직에 가까운 구간(β 90°±약 9°, 수평 성분 0.15 미만)은 방위 값 자체가 1/수평성분 만큼 요동쳐 나침반으로 yaw 를 정할 수 없습니다. 이 구간은 **마지막 yaw 보정을 그대로 적용(coasting)** 해 화면이 획 돌지 않게 하고, 수평 성분이 돌아오면 다시 잡습니다. 카메라가 수직인 자세(폰을 눕힘)에서는 이전 값을 유지합니다(자이로 적분이 주축).
- `pushCompass` 는 이렇게 **카메라 기준으로 옮긴 값**에 대해 중앙값·이상치 차단(45°·12표본)을 적용합니다. 180° 반전은 더 이상 '이상치'로 보이지 않습니다.
- `🕹️ 방향 맞추기`(`calAz`)는 `track.az − track.comp` 그대로라 의미가 바뀌지 않습니다.

### ③ 🍪 떠다니는 우주 쿠키 — 클릭 통과 & 경계 떨림 제거
제보 2건: **"쿠키가 버튼 위를 지나갈 때 불투명해지지만 눌리긴 눌려"** · **"쿠키를 버튼이랑 애매하게 걸쳐놓으면 너무 떨려"**.
- **클릭 통과** — `.cookie-float.is-over .cookie-float-btn { pointer-events: none; }`. 흐려진(반투명) 상태에서는 쿠키가 포인터를 아예 받지 않아 **아래 버튼·입력칸이 그대로 눌립니다**(검증: 그 자리 `elementFromPoint` 가 `liveTimeBtn`, 실제 클릭으로 시간 카드가 열림).
- **떨림 제거**
  - `.cookie-float-btn` 의 `transition` 에서 **`transform` 제거**(`box-shadow`·`opacity` 만). 매 프레임 `rotate()` 를 CSS 160ms 전환이 따라가며 359°→0° 감김에서 튀던 원인을 없앴습니다. `:active` 눌림은 **내부 `span`** 의 `scale(.9)` 로 옮겼습니다.
  - `cfApplyPos()` 가 `Math.round()` 대신 **소수 둘째 자리**(`translate3d(76.82px, 718.27px, 0px)` · `rotate(146.73deg)`)로 씁니다. 회전은 **누적 각도 그대로**(360° 로 감지 않음).
  - `cfCheckOver()` 는 회전 중인 DOM 의 `getBoundingClientRect()` + `elementsFromPoint()` 를 180ms 마다 다시 재지 않습니다. **움직이는 좌표(CFM.x·y)의 40×40 박스**와 버튼·입력칸 목록(`cfBlocks()`)으로만 판정하고, **진입은 즉시 · 해제는 10px 여유 마진 + 350ms 유지**(빠져나간 뒤 350ms 동안은 흐림 유지)로 경계에 걸쳐도 깜빡이지 않습니다.

### 🧪 검증 — `tools/test_v389.py` (신규, 55항목)
- **A** 라이브 카드 역재생 — 방향 토글 마크업·aria-pressed · 라벨 `역재생 중 · -30분/초` · 과거로 흐르는 시각(1초 −30분) · 재생 중 방향 전환 · 일시정지 · **행성이 앞으로 재생의 반대 방향으로 움직임**(계산 시각이 거꾸로)
- **B** 전천 지도 타임머신 역재생 — 두 도크 토글 · 다이얼 라벨 `◀ 5분/초`/`aria-valuetext` · `frac`·`simJd` 감소 · 일몰에서 멈춤 · 다시 앞으로
- **C** 나침반(합성 센서 `LiveSky.feed`, 실제 처리 경로) — **β 30·60·90·120·150° × γ 0·±30°**(자세마다 수렴) · β 20→170° 연속 · β·γ 동시 이동 · **β 84↔96° 왕복 20회** · alpha 180° 회전 · 180° 튐 6표본 — 모두 **180° 반전 0**
- **D** 쿠키 — transform 전환 없음 · 흐림 상태 pointer-events none · 클릭 통과 · 소수 좌표 · 걸친 채 1.2초 흔들어도 `is-over` 토글 0회 · 350ms 유지 뒤 해제 · 측정 방식(좌표 박스) 확인
- **E/F** 버전(APP_PATCH 9 · sw `2026-12-01.8` · 네 판 v3.89 · README 38.9) · 390/1280 넘침·콘솔 오류 0 · 스크린샷 4장
- **G** 실서버 — Vercel·GitHub Pages 의 desktop/mobile 판이 v3.89 · `#ltcDir` · `data-tm-dir` 서빙

**결과: `tools/test_v389.py` 55/55 — 로컬 51/51 · Vercel 55/55 · GitHub Pages 55/55**
회귀(배포 후): `test_v388.py` **71/71** · `test_v387.py` **90/90** · `test_v386.py` **18/18** · `test_v385.py` **90/90** (버전 문자열만 v3.89 로 갱신)
합성 센서 회귀: `test_orientation.py` **8/8** · `test_alt90_v363.py` **31/31** · `test_quat_zenith_v371.py` **11/11** · `test_live_motion.py` F/G/H 통과
- **주의(정직한 기록)** — 오래된 합성 센서 테스트 3종(`test_orientation.py` · `test_alt90_v363.py` · `test_live_motion.py`)은 `heading` 을 **카메라 방위**로 넣고 있었습니다(예전 코드의 가정). 이제 iOS 정의대로 **화면 위(+Y) 방위**를 넣도록 고쳤고(β=90+alt 이므로 alt>0 이면 +180°), 그래서 같은 기대값(카메라 방위·롤)으로 v3.89 가 통과합니다. v3.88 코드에 같은 테스트를 돌리면 C/D(롤·방위 복귀)와 F/G/H(복귀 정렬)가 실패합니다 — 이번에 고친 180° 문제를 그대로 잡아냅니다.
- `test_live_motion.py` 의 **I(천정 왕복)** 항목은 v3.88 에서도 똑같이 실패합니다(하강 중 표시 방위가 한 프레임에 180° — 화면 기준틀(`right`)은 0.00° 로 고정, 즉 그려지는 하늘은 안 돌고 방위 숫자만 극점에서 뒤집힘). 이번 변경과 무관한 기존 항목이라 손대지 않았습니다.
스크린샷: `screenshots/v389/live-reverse-390.png` · `skymap-reverse-390.png` · `live-reverse-1280.png` · `skymap-reverse-1280.png` · `live-card-320.png`(참고) — 실서버(390·1280)에서 촬영

### 바뀐 파일
- `app.js`(tmDir·setTmDir·tmSignedSpeed·역재생 playStep·compassToCamAz·pushCompass·paintTmDir) · `index.html`(`#ltcDir`·`[data-tm-dir]`·v3.89) · `styles.css`(.ltc-dir · .tm-dir · 쿠키 클릭 통과·전환) · `space-ui.js`(cfApplyPos·cfCheckOver·overT/clearT) · `sw.js`(`2026-12-01.8`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v389.py`(신규) · `tools/test_v385~v388.py`(버전 문자열) · `README.md`

## 2026-12-01 업데이트 (38.8) — ⭐ 라이브 하늘 즐겨찾기 목록·원터치 조준 · ⬅️ 브라우저 「이전(뒤로 가기)」이 사이트 전체에서 창을 먼저 닫음 · 「v3.88」

남현님 요청 두 가지를 함께 넣었습니다.

### ① ⭐ 라이브 하늘 안의 즐겨찾기 (`#liveFavBtn` · `#liveFavCard` · `live-fav.js` 신설)
- 라이브 하늘 오른쪽 확대 열에 `🛰`·`🔭` 와 나란히 **`⭐` 버튼**(`#liveFavBtn`)을 두었습니다. 누르면 그 자리에서 **저장한 천체 목록 카드**(`#liveFavCard`)가 펼쳐집니다.
- **비로그인** — 「로그인하면 저장한 천체 즐겨찾기를 바로 불러와 조준할 수 있어요.」 + **`로그인 · 회원가입`**. `SkyAuth.requireLogin({ then })` 로 로그인을 마치면 카드가 **곧바로 목록으로** 바뀝니다.
- **로그인 · 0개** — 안내 문구 + **`🔭 도감에서 담기`**(`#catalog` 로 이동).
- **목록** — 각 줄에 천체 **이름 · 부제/분류**, **`🎯 조준`**, **`☆ 해제`**. 담기·빼기·로그인 변경은 `SkyFav.onChange` 로 **자동 갱신**됩니다(`favorites.js` 에 구독 추가).
- 카드는 `max-height: min(62%, 430px)` · 목록만 **내부 스크롤**이라 390px 에서도 화면을 넘지 않습니다.
- 같은 자리를 쓰는 **🕒 하늘 시각 · 🔭 화각 · 🛰 위성 · ⚙ 조작** 카드는 서로 하나만 열립니다(열 때 다른 카드 닫힘).

### ② 🎯 조준 — 움직이는 천체는 **지금 위치**로
- `OneulBam.aimSaved(entry)` (신설) 이 `aimRaDec` 로 조준합니다.
- `kind` 가 **`sun` · `moon` · `planet`**(또는 `planet:<key>`, 그리고 행성·달·태양인 도감 항목)이면 저장 당시 좌표가 아니라 **지금 라이브 뷰 시각(`state.last.jd`)의 실제 적경·적위**를 계산해 조준합니다. 계산이 안 되면 저장 좌표로, 좌표조차 없으면 버튼을 잠급니다(`disabled` · 안내).
- 센서 추적 중이든 수동이든 `aimRaDec` 가 **유도 화살표(`#liveGuideBar`·`#liveGuideBeacon`)** 를 켜고 시선을 그 방향으로 돌립니다. 조준하면 카드는 닫힙니다.

### ③ ⬅️ 브라우저 「이전(뒤로 가기)」 — 사이트 전체 통합 (`hist.js` 신설)
제보: **"우주 쿠키를 들어갔다 이전 기능을 써도 안 먹혀"**.
- 원인: 창(모달·서랍)은 열릴 때 기록을 쌓지 않고 `popstate` 에서도 닫지 않았습니다(사진 라이트박스만 `LB_HIST` 로 따로 처리). 그래서 뒤로 가기를 누르면 **창은 그대로인 채 뒤쪽 화면만 바뀌거나 사이트를 나갔습니다**.
- **`window.SkyHist`** 한 곳으로 모았습니다 — `open(key, close)` · `dismiss(key)` · `dismissTop(keys)` · `takeForNav()` · `onPop()`.
  - **열기** — `history.pushState({ __bwLayer: n })` 로 한 칸 쌓습니다.
  - **뒤로 가기** — `views.js` 의 `popstate` 가 **화면 전환보다 먼저** `SkyHist.onPop()` 을 부릅니다. 창을 하나 닫았으면 **보던 화면 그대로**(`true`), 아니면 탭 이동(`false`). 우리가 부른 `back()` 이 만든 popstate 는 `selfBack` 으로 세어 삼킵니다.
  - **✕·배경·Escape 로 직접 닫기** — 바로 `back()` 하지 않고 **한 틱 미룹**니다. 「창을 닫고 다음 창 열기」(☰ 더보기 → 쿠키, 위성 → 화각, 게시판 상세 → 글쓰기)에서 방금 만든 기록 칸을 다음 창이 `replaceState` 로 이어받아 **뒤로 가기가 두 번 필요 없습니다**. 아무것도 열리지 않으면 예약된 `back()` 이 그 칸을 정리합니다.
  - **화면 이동 중** — `takeForNav()` 가 창을 조용히 닫고, `views.js` 는 `pushState` 대신 `replaceState` 로 그 칸을 새 화면이 차지하게 합니다(뒤로 가기 한 번이면 원래 화면).
- 적용한 창: **우주 쿠키(`#cookieDrawer`)** · **사용자 피드백(`#feedbackDrawer`)** · **AI 천문 도우미(`#aiDrawer`)** · **전체 도감·사진 라이트박스(`#spaceModal`)** · **도감 상세(`#modal`)** · **로그인/회원가입/개발자 로그인(`#authModal`)** · **공유 게시판 상세·글쓰기(`#bdModal`·`#bdForm`)** · **내가 찍은 하늘 상세·올리기(`#msModal`·`#msForm`)** · **뉴스 상세(`#newsModal`)** · **전천 지도 인스펙터(`#skyInspector`)** · **라이브 카드(`#liveFavCard`·`#satCard`·`#fovCard`·`#liveTimeCard`·`#liveControls`)** · **`☰ 더보기`(`#moreMenu`)**.
- 학습관 단원 펼치기·탭 전환처럼 **같은 화면 안의 접기/펼치기**는 기록을 쌓지 않습니다(뒤로 가기는 화면 사이를 오갑니다).

### 🤖 함께 다듬은 것
- 위성·화각·시각 카드가 열릴 때 **⭐ 즐겨찾기 카드도 함께 닫히도록** 서로 연결했습니다.
- 쿠키 서랍의 **전체 목록에서 항목을 고르면** 바로 `crackCookie()` 로 이어져 **결과(`#ckResult`)가 그 자리에서 열립니다**(`a === 'item'`).
- **🐞 「오늘 밤」 요약 카드를 눌러도 움찔하던 문제**(남현님 제보 IMG_2637) — `styles.css` 의 눌림 효과 규칙에서 **누를 수 없는 정보 카드**(`.summary-card` · `.result-card` · `.site-card`)를 뺐습니다. 버튼이 아닌 빈 곳·글자를 눌러도 카드가 흔들리지 않고, 도감·자료관·뉴스처럼 **누르면 열리는 카드**(`.obj-card` ·`.sa-card` ·`.c2-card` ·`.con-card` ·`.news-card` ·`.ms-card`)만 약한 눌림을 유지합니다.

### ✅ 검증 결과
- **`tools/test_v388.py` 71/71** — 로컬(정적 서버) 69/69 · **Vercel 69/69** · **GitHub Pages 69/69**
- 회귀: `test_v387.py` **90/90** · `test_v385.py` **90/90** · `test_v386.py` **18/18**
- 전 화면 훑기 `tools/sweep_v388.py`: 390×844·1280×800 **17개 화면 모두 가로 넘침 0 · 콘솔 오류 0**
- 단일 파일판(`별너울지도.html`): ⭐ 카드 · 쿠키 서랍이 **뒤로 가기로 닫힘**(실측)
- 실서버 화면: `screenshots/v388/live-vercel-fav-390.png` · `live-vercel-fav-1280.png`

### 🧪 검증 — `tools/test_v388.py` (신규)
- **A** ⭐ 버튼·카드(비로그인 안내 → 로그인 모달 → 로그인 뒤 목록 · 0개 안내 · 목록 줄 구성 · `☆ 해제` · `🎯 조준` · 행성은 **지금 위치**로 조준(저장 좌표와 다름) · 좌표 없는 항목 잠금 · 다른 카드와 하나만 열림)
- **B** 뒤로 가기 — 쿠키 · 피드백 · AI · 전체 도감 · 도감 상세 · 로그인 · 게시판 · 내 사진 · 뉴스 · 전천 지도 인스펙터 · 라이브 카드 · 더보기 메뉴 각각 `page.go_back()` → **닫힘 + 보던 화면 유지**
- **C** ✕ 로 닫으면 **뒤로 가기가 한 번만** 필요(중복 기록 없음) · 창을 바꿔 열어도 기록이 쌓이지 않음 · 쿠키 목록에서 고른 쿠키의 **결과가 바로 열림**
- **D** 버전(APP_PATCH 8 · sw `2026-12-01.7` · 네 판 v3.88 · README 38.8)
- **E** 390×844 · 1280×800 가로 넘침 0 · 콘솔 오류 0 · **요약 카드를 눌러도 눌림 효과 없음**(`transform: none` · `opacity: 1`), 누를 수 있는 카드는 그대로

### 바뀐 파일
- `live-fav.js`(신규) · `hist.js`(신규) · `favorites.js`(onChange) · `index.html`(⭐ 버튼·카드·스크립트) · `styles.css`(즐겨찾기 카드) · `app.js`(aimSaved·savedAimable·모달/더보기/시각 카드 기록) · `auth.js` · `space-ui.js`(LB_HIST → SkyHist) · `feedback.js` · `board.js` · `mysky.js` · `news.js` · `sat.js` · `fov.js` · `views.js`(popstate·replaceState·조작 시트) · `build.py` · `sw.js`(`2026-12-01.7`) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v388.py`(신규) · `README.md`

## 2026-12-01 업데이트 (38.7) — 🛡️ 개발자 입구를 ☰ 더보기 버전 글자로 · 👤 마이페이지 & 내 계정 · ⭐ 천체 즐겨찾기 · 🍪 떠다니는 쿠키 새 단장 · 확장 성도 밝기 위계 · 「v3.87」

남현님 요청 일곱 가지를 한 번에 넣었습니다.

### ① 🛡️ 개발자 입구 — 푸터 → ☰ 더보기 맨 아래 「별너울 v3.87」
- 푸터 오른쪽 아래의 글자 없는 투명 영역(`#auSecret`)을 **없앴습니다**. 이제 `☰ 더보기` 맨 아래 **버전 글자**를 2초 안에 15번 누르면 `🛡️ 개발자 로그인` 모달이 열립니다(`auth.js` `mountSecret`).
- v3.86 의 빠른 연타 규칙(touchend 에서 바로 세고, 따라오는 click 은 400ms 무시)은 그대로입니다. 버전 글자는 `user-select:none`·`-webkit-touch-callout:none` 이라 연타 중 글자가 선택되거나 콜아웃이 뜨지 않습니다. 15번째에 메뉴가 닫히고 모달이 또렷이 뜹니다.
- 모바일(390×844)은 하단 탭 `더보기`, 데스크톱(1280×800)은 헤더 `☰`, 단일 파일판(`별너울지도.html`)도 같은 글자로 열립니다. 좁은 화면에서 메뉴 맨 아래가 하단 우주 도크에 가리지 않도록 메뉴를 도크 위(z 130)로 올리고 높이를 줄였습니다.

### ② 👤 ☰ 더보기 「내 계정」
- **비로그인** — 「로그인 · 회원가입」 버튼(누르면 auth.js 모달, 더보기는 닫힘)
- **로그인** — 닉네임 · 이메일 · 🛡️ 개발자 배지 · **로그아웃**을 더보기 안에서 바로. `auth.js` `paint()` 가 `#moreAccount` 를 같은 세션 상태로 그립니다.

### ③ 👤 마이페이지 (`#mypage` 화면 신설)
- **내 계정** — 닉네임을 그 자리에서 변경(`PUT /auth/v1/user { data:{ nick } }` → 로컬 세션 즉시 갱신), 이메일, 역할(일반 회원 / 🛡️ 개발자), 로그아웃.
- **⭐ 즐겨찾기한 천체** — 계정에 저장된 목록. 누르면 **도감 상세** · **🎯 라이브 조준** · **☆ 해제**.
- **📚 내가 남긴 것** — `board_posts` · `sky_photos` · `board_comments` 를 `user_id=eq.<내 id>` 로 받아 게시글·사진·댓글 탭으로 모읍니다. **⏳ 검토 대기 중** 인 글도 내 계정에서는 보이고, 누르면 게시판/사진첩의 그 글이 바로 열립니다(`ShareBoard.openById` · `SkyBoard.openById` 신설).
- **📊 내 활동 요약** — 이 기기의 `ob.logs`(관측 기록) · `ob.checklist` · `bw.quiz.best2`(퀴즈 최고 기록) · `bw.mysky.posts.v1` · 관측지를 로그인 없이도 보여 줍니다.
- `views.js` 화면 목록에 `mypage` 를 추가해 데스크톱 좌측 레일에도 들어갑니다.

### ④ ⭐ 천체 즐겨찾기 (`favorites.js` 신설)
- 별도 표를 만들지 않고 **Supabase Auth `user_metadata.favorites`** 에 저장합니다(`PUT /auth/v1/user`). 항목은 `{ id, name, sub, kind, ra, dec, addedAt }` 이고 `id` 로 중복을 막습니다(`cat:`·`wide:`·`star:`·`planet:`·`moon:`…).
- 버튼은 **도감 상세**(`#modal`) · **라이브 하늘 정보 카드** · **전천 지도 인스펙터**(`#skyInspector`) · **전체 도감**(`#spaceModal`) 네 곳에 같은 모양으로 들어갑니다.
- **비로그인**에서 `☆` 를 누르면 「로그인하면 천체 즐겨찾기를 계정에 저장할 수 있어요」 토스트와 로그인 모달이 열리고, 로그인을 마치면 **누르려던 천체를 그대로 이어서** 담습니다(`SkyAuth.requireLogin({then})`).
- `auth.js` 에 `updateProfile()` 을 두어 저장 성공 시 이 기기의 세션(`bw.auth.session.v1`)도 바로 맞춥니다 — 새로고침해도, 같은 계정의 다른 기기에서도 그대로입니다.

### ⑤ 🍪 떠다니는 우주 쿠키 — 무중력 부유 · 벽 튕김 (`space-ui.js`)
- 48px → **40px**, 은은한 반투명(0.92). 화면 가장자리에 살짝 걸친 채 `requestAnimationFrame` 으로 **초당 14~20px** 로 흐르고, 초당 5~11° 로 돕니다.
- 헤더 아래 ~ 하단 탭바 위, 좌우 화면 끝에 부딪히면 속도 벡터를 **반전해 튕겨** 나옵니다(튕길 때 각도·회전 방향도 조금씩 바뀜).
- 버튼·입력칸 위를 지나가면 `is-over` 로 **opacity 0.42** 까지 흐려져 조작을 덜 가립니다(누르기는 그대로). 처음 자리는 겹치지 않는 가장자리 높이를 골라 잡습니다.
- **숨기기 / 다시 켜기** — 쿠키 서랍의 「🍪 떠다니는 쿠키 숨기기」 와 `☰ 더보기` 의 「떠다니는 우주 쿠키 켜짐/꺼짐」 스위치. 상태는 `localStorage('bw.cookie.hidden.v1')` 에 남습니다.
- `prefers-reduced-motion: reduce` 이면 움직이지 않고, 버튼과 겹치지 않는 자리에 서 있습니다.
- 남현님 요청으로 **쿠키 창에서 전체 개수·번호 문구를 없앴습니다** — 「2,000개 중 하나」·「#12 / 2,000」·「보고 있는 쿠키 200 / 2,000」·「2,000개 모두 보기」 같은 총량 표시를 걷어냈습니다.

### ⑥ 🌌 확장 성도 밝기 위계 (`app.js` `deepStarShape`)
- 제보 「라이브 뷰에서 확장 성도의 밝기가 종종 대표 별들보다 밝아」.
- 원인: 예전에는 `mag ≤ 7.5` 이면 시야 한계와 무관하게 `r 1.55~2.6px · a 0.92~1.0 · 후광 3.2~5.8px` 을 주었습니다. 대표 별은 4.2~6.5등이 `r 1.05px · a 0.70` 이라 5.5~7.5등 확장 성도 별이 더 크고 밝았습니다.
- 이제 위계를 **등급만으로** 정합니다 — 5등 0.98px·0.60 · 6등 0.90px·0.52 · 8등 0.78px·0.42 · 10등 0.60px·0.30 · 12등 0.42px·0.20. 사이는 선형 보간이라 **등급이 어두워질수록 단조 감소**합니다. 후광은 6등보다 밝은 별에만, 대표 별 광휘(2.2~2.8px)보다 작은 2.0px 이하로. 시야 한계에 막 들어온 별(dm≈0)은 78%/72% 로 더 작고 어둡게.

### ✅ 검증 — `tools/test_v387.py` (신규, 90항목)
- **A** 입구 이동(푸터 없음 · 더보기 버전 글자 · 120ms×14 닫힘 · 2초 초기화 · 15번 열림 · 모바일/데스크톱/단일 파일판)
- **B** 더보기 내 계정(비로그인 버튼 → 모달 · 로그인 닉네임/이메일/🛡️/로그아웃 · 마이페이지 링크)
- **C** 마이페이지(계정 카드 · 닉네임 변경 PUT · 내 글·사진·댓글 + ⏳ · 활동 요약 · 글 → 게시판 상세)
- **D** 즐겨찾기(비로그인 토스트+모달 → 로그인 뒤 이어서 저장 · 도감/라이브 카드/인스펙터 토글 · 마이페이지 목록·조준·해제 · 새로고침 유지)
- **E** 버전·빌드·실서버 · **F** 390/1280 넘침 0 · 콘솔 오류 0
- **G** 쿠키(40px · 부유 · 속도 · 울타리 · 벽 튕김 · 버튼 위 흐려짐 · 숨기기/새로고침 유지/다시 켜기 · reduced-motion · 쿠키 창에 총량 없음)
- **H** 확장 성도 위계(대표 별보다 작고 어두움 · 단조 감소 · 후광 제한 · 1.2° 라이브에서 그린 확장 성도 122개의 최대 알파 0.567)
- **결과: 90/90 통과** — 로컬(정적 서버) 90/90 · 실서버 Vercel 90/90. 회귀: `test_v385.py` 90/90 · `test_v386.py` 18/18 · `test_skymap_clean.py` 15/15.
- 전 화면 훑기 `tools/sweep_v387.py`: 390×844·1280×800 에서 17개 화면 모두 가로 넘침 0 · 콘솔 오류 0.

### 실서버 확인 (`tools/live_v387.py`, 두 주소 20/20)
- **Vercel · GitHub Pages 20/20** — 390px 마이페이지 · 버전 글자 120ms×15 → `🛡️ 개발자 로그인` · 도감 상세 ☆ · 비로그인 ☆ → 로그인 안내 모달 · 쿠키 창에 총량·번호 없음 + 숨기기 버튼 · 1280px 마이페이지(좌측 레일 포함) + 마우스 15번 → 개발자 로그인 · 콘솔 오류 0.
- 로그인·글쓰기는 하지 않았습니다(모달이 열리는 것까지만). 계정·즐겨찾기 저장·내 글 목록은 `test_v387.py` 가 모의 Supabase(`PUT /auth/v1/user`·REST)로 검증했습니다.
- 화면 기록: `screenshots/v387/` — `live-vercel-mypage-390.png` · `live-vercel-more-bottom-390.png`(맨 아래 `별너울 v3.87`) · `live-vercel-admin-390.png` · `live-vercel-catalog-fav-390.png` · `live-vercel-cookie-390.png` · `live-vercel-mypage-1280.png` · `1280-mypage.png` 등.

### 바뀐 파일
- `auth.js`(입구 이동·`updateProfile`·더보기 내 계정) · `favorites.js`(신규) · `mypage.js`(신규) · `app.js`(APP_PATCH 7·즐겨찾기 버튼 3곳·`deepStarShape`·메뉴 예외) · `space-ui.js`(쿠키 부유·숨기기·전체 개수 제거·전체 도감 즐겨찾기) · `board.js`/`mysky.js`(`openById`) · `views.js`(mypage) · `index.html`(마이페이지 화면·내 계정·쿠키 스위치·스크립트) · `styles.css`(마이페이지·즐겨찾기·쿠키·좁은 화면 메뉴) · `sw.js`(`2026-12-01.6`) · `build.py` · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v387.py`(신규) · `tools/test_v385.py`·`tools/test_v386.py`·`tools/test_skymap_clean.py`(갱신) · `README.md`

## 2026-12-01 업데이트 (38.6) — 🛡️ 개발자 입구 「2초 안에 15번」이 빠른 연타에서 안 열리던 문제 · 🍪 떠다니는 쿠키가 버튼을 가리던 문제 · 「v3.86」

오늘 12:00 정기 점검에서 찾은 문제입니다.

### 원인 (`auth.js` `mountSecret`)
- 푸터의 글자 없는 투명 영역은 탭 한 번에 `touchend` 와 `click` 이 **둘 다** 들어옵니다. 그래서 150ms 안에 들어온 두 번째 이벤트를 "같은 탭의 중복"으로 보고 버렸습니다.
- 그런데 사람이 빠르게 두드리면 탭 간격이 130~140ms 라, **절반이 중복으로 오인되어 버려졌습니다.** 화면 안내대로 15번을 눌러도 열리지 않았습니다.
- 실측(실서버 390×844·1280×800): 간격 **120ms × 15번 → 열리지 않음** · 간격 **160ms × 15번 → 열림**.

### 수정
- 탭은 **`touchend` 에서 바로 셈**니다. 그 탭에 따라오는 `click` 만 400ms 안에서 무시합니다(`lastTouch`). 같은 순간(40ms 안)에 겹친 이벤트만 중복으로 봅니다.
- 결과: 120ms 간격(초당 8번)으로 두드려도 15번이면 열립니다. 한 탭이 두 번 세어지지 않는 것은 그대로입니다(8번 탭 → 닫힘).

### 함께 고친 것 — 🍪 떠다니는 쿠키가 스크롤 뒤 버튼을 가리던 문제 (`space-ui.js`)
- 쿠키는 자리를 **화면 기준**으로 잡는데, 내용은 그 밑으로 스크롤됩니다. 그래서 「지금」 버튼·입력칸 위에 쿠키가 걸린 채 남아 탭이 쿠키로 들어가는 경우가 있었습니다(320px 실측: 「지금」 버튼 가운데를 `elementFromPoint` 로 보면 `#cookieFloat` 가 나옴 · `test_v382` I1 이 간헐 실패한 원인).
- 스크롤이 멈춘 뒤 260ms 에 한 번, 쿠키 밑이 버튼·입력칸·조작 줄이면 **다른 빈 자리로 옮깁니다**. 너무 자주 움직이지 않도록 1.5초에 한 번만 움직입니다.

### ✅ 검증 — `tools/test_v386.py` (신규)
- **A** 실제 터치(touchscreen.tap) 120ms×15 → `🛡️ 개발자 로그인` 열림 · **B** 14번 → 닫힘 · **C** 2초가 지나면 초기화(7 + 2.3초 + 7 → 닫힘)
- **D** 한 탭의 touchend+click 이 겹쳐도 한 번으로 샘(8번 → 닫힘 · 이어서 15번째 → 열림)
- **E** 데스크톱 마우스 120ms×15 → 열림 · **F** 버전(APP_PATCH 6 · sw `2026-12-01.5` · 네 판 v3.86 · README 38.6)
- **G** 390px 넘침 0 · 콘솔 오류 0 · **H** 쿠키를 버튼 위에 강제로 두면 가려짐 → 스크롤 뒤 빠져 버튼을 누를 수 있고 쿠키는 그대로(48px)
- **결과: 17/17 통과**(로컬 · H 검사는 화면을 강제로 겹치게 만들어 재현한 뒤 확인). 회귀: `test_v385.py` 90/90(모의 Supabase) · `test_v384.py` 26/26 · `test_v382.py` 21/21.

### 실서버 확인 (`tools/live_v386.py`)
- **Vercel · GitHub Pages 18/18** — `app.js` patch 6 · `sw.js` `2026-12-01.5` · `auth.js` 고친 탭 집계 · `space-ui.js` `cfKeepClear` · 화면 표기 v3.86.
- **실서버 390px 에서 실제 터치(touchscreen.tap) 로 120ms×15 → 🛡️ 개발자 로그인 열림**(두 주소 모두) · 가로 넘침 0 · 콘솔 오류 0. 로그인·가입은 하지 않았습니다(모달이 열리는 것까지만).
- 전 화면 재점검: Vercel 모바일 **40/40** · 데스크톱 **38/38** · GitHub Pages 모바일 **40/40** (`tools/sweep_v385_live.py`).

### 바뀐 파일
- `auth.js`(탭 집계) · `space-ui.js`(쿠키가 스크롤 뒤 조작 요소를 가리지 않게) · `app.js`(APP_PATCH 6) · `sw.js`(캐시 `2026-12-01.5`) · `index.html`(표기) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성) · `tools/test_v386.py`·`tools/live_v386.py`·`tools/sweep_v385_live.py`·`tools/check_sites_urls_1201.py`(신규) · `tools/test_v385.py`(버전 검사는 '5 이상'으로) · `README.md`

## 2026-12-01 업데이트 (38.5) — 🔐 로그인(글쓰기만) · 본인 글·댓글·사진 수정/삭제 · 개발자(관리자) 모드 · 사전 검토 · 「v3.85」

남현님 요청 (2026-12-01 아침):
- **"모든 부분은 비로그인으로도 작동 가능하되, 글쓰기를 원하면 로그인 하게 만들어줘"**
- **"글 수정 삭제도 되게"**
- **"이메일로 바로 가입했다면 사용자 피드백에서 자동으로 답장 오게 해"**
- 추가 요청: 푸터의 **글자 없는 빈 영역을 2초 안에 15번** 누르면 열리는 **🛡️ 개발자(관리자) 로그인**
- 추가 요청: **올리기 전에 검토 후 공개** — 새 글·댓글·사진은 `pending`, 개발자가 승인하면 전체 공개

세부 수정판 **「별너울 v3.85」**(APP_RELEASE 38 · **APP_PATCH 5** · sw `2026-12-01.4`)로 배포합니다.

### 1) 읽기는 그대로, 쓰기만 로그인 (`auth.js` 신설)
- 라이브 하늘·전천 지도·도감·자료관·학습관·기록관·우주 쿠키·AI 도우미는 예전처럼 **로그인 없이 100%** 동작합니다. 게시판·「내가 찍은 하늘」의 **읽기·검색·공감**도 로그인 없이 그대로입니다.
- **글쓰기·댓글·사진 올리기**를 누른 순간에만 로그인 모달이 뜹니다. 모달은 `로그인` / `바로 회원가입` 탭으로 나뉘고, 회원가입은 **이메일·비밀번호·닉네임**만 받습니다(Supabase Confirm email OFF → 가입 즉시 로그인).
- 로그인하면 **하려던 동작이 그대로 이어집니다** — 새 글 쓰기 → 글쓰기 폼, 댓글 → 적어 둔 내용 그대로 등록, 사진 올리기 → 올리기 폼. 게시판·사진첩 위에는 `닉네임 · 이메일 · 로그아웃` 배지가 작게 붙습니다.
- 세션(`access_token`·`refresh_token`·만료·`user`)은 `localStorage`(`bw.auth.session.v1`)에만 두고, 만료 1분 전부터 조용히 `refresh_token` 으로 갱신합니다. **쓰기 요청에는 반드시 `Authorization: Bearer <access_token>`** 을 붙여 `auth.uid()` 가 인식되게 했습니다(읽기는 anon 키).

### 2) 본인 글·댓글·사진 수정/삭제
- `board_posts`·`board_comments`·`sky_photos` 의 `user_id` 와 로그인 사용자를 비교해 **내 것에만** `✏ 수정` · `🗑 삭제` 버튼이 보입니다.
- 글: 제목·분류·닉네임·본문 수정(PATCH), 확인 후 삭제(DELETE). 댓글: 그 자리에서 고치고 지웁니다. 사진: 제목·관측 정보·소감 수정, 삭제하면 **Storage(`sky-photos`)의 사진 파일까지** 함께 지웁니다.
- 남의 글에는 버튼이 보이지 않고, 서버 RLS 도 본인 행만 고칠 수 있게 막습니다.

### 3) 🛡️ 개발자(관리자) 모드 — 남현님 전용
- 푸터 오른쪽 아래의 **글자·아이콘 없는 투명 영역**을 **2초 안에 15번 연속** 누르면 `🛡️ 개발자 로그인` 모달이 열립니다(일반 방문자에게는 보이지 않음).
- **`lucasorange@naver.com`** 으로 로그인했을 때만 `isAdmin = true` — 상단 헤더·게시판·사진첩에 `🛡️ 개발자` 배지가 붙고, **다른 사람의 글·댓글·사진도** 수정·삭제할 수 있습니다. 비밀번호는 코드에 넣지 않습니다(모달에서 입력 → Supabase Auth 확인).
- 서버 쪽 RLS 에 `auth.jwt() ->> 'email' = 'lucasorange@naver.com'` 예외를 넣으면 그 권한이 실제로 적용됩니다.

### 4) 사전 검토(`status`) — 올리면 바로 공개되지 않습니다
- 새 글·댓글·사진은 **`status = 'pending'`** 으로 저장되고, 올린 사람에게는 `⏳ 검토 대기 중` 으로 보입니다. 안내 문구: **"등록되었습니다! 검토 후(최대 5분 이내) 전체 공개됩니다."**
- 다른 이용자·비로그인 방문자에게는 `approved` 된 항목만 보입니다(내가 쓴 `pending` 은 나에게만).
- 개발자는 `pending` 까지 모두 보고, `⏳ 승인 대기` 옆의 **`✅ 승인`** 버튼(PATCH `status='approved'`)으로 바로 공개합니다.

### 5) 사용자 피드백 회신 이메일 자동 채움 (`feedback.js`)
- 로그인한 상태로 `💬 사용자 피드백` 서랍을 열면 `회신받을 연락처` 에 **로그인한 이메일이 자동으로** 채워지고, 그 아래에 안내가 붙습니다. 지우거나 고쳐도 됩니다.
- (Formspree 무료 플랜은 자동 즉시 답장 메일을 지원하지 않아, 대신 답변받을 주소가 자동으로 접수 창구에 전달되게 했습니다.)

### 6) 작은 다듬기
- 390px 우주 쿠키 서랍 하단 **「전체 쿠키 모아보기」** 버튼이 두 줄로 접히던 문제를 `white-space: nowrap` · `flex-wrap` 조정으로 고쳤습니다.

### ✅ 검증 — `tools/test_v385.py` (신규 · Supabase 전부 모의)
실서버에는 어떤 계정·글도 남기지 않도록 **Auth·REST·Storage 요청을 전부 가로채 모의 응답**으로 검증합니다.
- **A** 비로그인: 게시판·사진첩 읽기, 로그인 배지, 콘솔 오류 0
- **B** 「새 글 쓰기」 → 로그인 모달 → 바로 회원가입 → 글쓰기 폼이 이어서 열리고, `POST /rest/v1/board_posts` 에 `Authorization: Bearer tok-…` 가 붙음
- **C** 내 글 수정(PATCH)·삭제(DELETE) 반영, 남의 글에는 버튼 없음
- **D** 댓글 쓰기·수정·삭제, 내 댓글에만 버튼
- **E** 사진 올리기(로그인 필요) → 정보 수정 → 삭제(Storage + 표)
- **F** 로그인 시 피드백 회신 이메일 자동 채움
- **G** 푸터 투명 영역: 14번은 닫힘 · 2초 지나면 초기화 · **2초 안 15번 → 개발자 로그인** · 개발자면 타인 글·댓글·사진 삭제 버튼과 `🛡️` 배지 · 일반 계정에는 없음
- **J** 사전 검토: 새 글·사진 `pending` 저장 → 올린 사람만 `검토 대기 중` → 비로그인에게 안 보임 → 개발자 `⏳ 승인 대기` + `✅ 승인` → 전체 공개
- **H** 390px 가로 넘침 0 · 로그인 모달이 화면 안 · 쿠키 서랍 버튼 한 줄
- **I** 버전: APP_PATCH 5 · sw `2026-12-01.4` · 네 판 「별너울 v3.85」 · `auth.js` 코어 캐시 포함

**결과** — 로컬 **90/90 통과**(390px 실브라우저). 회귀: `test_v384.py` 26/26 · `test_v383.py` 62/62 · `test_v382.py` 21/21 · `test_v38.py` 86검사(A~G) 통과.
(v3.38·v3.83·v3.84 의 버전 검사는 `APP_PATCH 4 이상`·「별너울 v3.x」로 완화하고, 사진 올리기 전 로그인 세션을 미리 넣도록 고쳤습니다 — 동작 변경을 반영한 것입니다.)

### 실서버 확인 (`tools/live_v385.py` · Vercel · GitHub Pages)
- **22/22 통과** — `app.js` patch 5 · `sw.js` 2026-12-01.4 · `auth.js` 배포(`lucasorange@naver.com` 있고 비밀번호 없음) · `mobile.html` 「별너울 v3.85」.
- 390px 실서버: 게시판 배지 `로그인 · 회원가입` → 「새 글 쓰기」 → **로그인 모달**, 푸터 숨은 입구(글자 없음·투명 52×52), 화면 버전 v3.85, 가로 넘침 0, 콘솔 오류 0. 실서버에서 숨은 입구 15번 → `🛡️ 개발자 로그인` 모달도 확인.
- 실서버 스키마 확인 — `board_posts`·`board_comments`·`sky_photos` 에 `status` 컬럼이 이미 있고 기존 시드 행은 `approved`. 클라이언트가 쓰는 필터(`status=eq.approved`, `or=(status.eq.approved,user_id.eq.…)`)가 실서버 PostgREST 에서 200 으로 동작함을 확인했습니다.
- 실서버에 **계정·글을 만들지 않았습니다.** 로그인 시도(존재하지 않는 계정)만으로 Auth 엔드포인트·오류 문구가 정상 동작함을 확인했습니다.

### 바뀐 파일
- **새 파일** — `auth.js`(계정·세션·로그인 모달·개발자 모드·숨은 입구) · `tools/test_v385.py`
- `board.js`(로그인 연동·본인 글/댓글 수정·삭제·개발자 관리·사전 검토) · `mysky.js`(같은 흐름 + Storage 삭제) · `feedback.js`(이메일 자동 채움)
- `index.html`(auth.js 스크립트·사진첩 안내·버전 표기) · `styles.css`(계정·배지·검토 대기·쿠키 버튼) · `app.js`(APP_PATCH 5) · `sw.js`(캐시 `2026-12-01.4`) · `build.py`(auth.js 포함) · `README.md` · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성)

## 2026-12-01 업데이트 (38.4) — 🍪 우주 쿠키 서랍을 다시 열면 새 쿠키 · 「v3.84」

남현님 제보 (2026-12-01 아침):
- **"🍪 우주 쿠키 재열기 시 새 쿠키 뽑기"** — 서랍을 닫았다 다시 열어도 같은 쿠키가 또 나옵니다

세부 수정판 **「별너울 v3.84」**(APP_RELEASE 38 · **APP_PATCH 4** · sw `2026-12-01.3`)로 배포합니다.

### 원인 (`space-ui.js`)
1. `openCookie()` 가 `STATE.cookie == null` 일 때만 `pickCookie()` 를 불러, 한 번 뜯은 쿠키가 그대로 남아 다시 열면 같은 쿠키가 또 나왔습니다.
2. 처음 페이지를 열 때 `loadCookieManifest()`(2,000개 목록)가 끝나기 전에 `renderCookie()` 가 내장 63개(0~62) 범위에서 먼저 뽑아 두어, 목록이 도착해도 첫 쿠키가 늘 앞 63개 안에 머물렀습니다.

### 수정 (`space-ui.js`)
- **`openCookie()` — 열 때마다 새 쿠키.** 뽑기 화면(`CK.view = 'draw'`)으로 돌아가 `STATE.cookie = pickCookie()` 로 새 쿠키를 뽑습니다. 목록이 이미 준비됐으면 2,000개 전체에서 바로 뽑습니다(「전체 모아보기」를 보다 닫아도 뽑기 화면으로 돌아옴).
- **목록이 늦게 와도 63개에 갇히지 않음.** 목록을 받는 중이면 내장 63개로 먼저 보여 주고, `CK.freshOnReady` 로 목록이 도착하는 순간 2,000개 전체에서 한 번 더 뽑습니다(`loadCookieManifest` · `init`).
- **「쿠키 뜯기」·「다른 쿠키 뜯기」가 묶음을 받는 중이어도 이어서 열림.** 고른 쿠키가 든 200장 묶음을 아직 받는 중이면 결과 카드가 열리지 않던 문제를 `CK.pendingCrack` 으로 고쳤습니다 — 다 받아 그려진 뒤 바로 결과가 열립니다.
- 「다른 쿠키 뜯기」는 예전처럼 새 쿠키를 뽑아 결과 카드를 바로 보여 줍니다.

### ✅ 검증 (`tools/test_v384.py` 신규)
- **390px 실브라우저** — 열기 → 닫기 → 다시 열기 6회: **여섯 개 모두 다른 쿠키**, 모두 2,000개 중에서 뽑힘(첫 63개에 갇히지 않음), 다시 열면 결과는 접힌 상태.
- **뜯기 동작** — 「쿠키 뜯기」 → 결과 카드·출처 표시 / 「다른 쿠키 뜯기」 두 번 → 매번 다른 쿠키 + 결과 유지 / 「전체 모아보기」 → 닫기 → 다시 열면 뽑기 화면.
- **목록을 2.8초 늦춰 받는 상황** — 열 때 `#10 / 63` → 목록 도착 뒤 `#1355 / 2,000` 로 다시 뽑힘 → 다시 열어도 새 쿠키.
- **회귀** — `test_v382.py` 21/21 · `test_v38.py` 86/86 통과. `test_v383.py` 61/62 — 유일한 실패 F1(전천 지도 은하수 픽셀)은 **이번 수정 전 v3.83 트리에서도 같은 값**(밴드 B−R 22.4 > 기준 21)으로 실패하는 기존 검사로, 쿠키 수정과 무관합니다(검사 기준이 v3.82의 21.7 대비 0.7 만 여유를 두고 있어 시간대에 따라 살짝 넘습니다).
- **페이지 세 판 확인** — `별너울지도.html`(단일 파일) · `mobile.html` · `desktop.html` 모두 「별너울 v3.84」 표시, 쿠키 서랍을 두 번 열어 `#1,074 → #803` 처럼 다른 쿠키가 나오고 콘솔 오류 0.

## 2026-12-01 업데이트 (38.3) — 🛰️ 자료관 1만 장 · 🏆 기록관 28종 · 💬 공유 게시판 · 📸 사진 공유 · 🔭 난이도 기준표 · 「v3.83」

남현님 요청 (2026-12-01 새벽):
- **"별너울 v3.83 자료관 1만 장·기록관·공유 게시판"** (계획서 5개 항목)
- **"은하수 더 고쳐 — 지도에서 색차이가 너무 심해"** · **"파란색 검은색"** (전천 지도 은하수)
- **"도감의 관측 난이도가 많이 이상한데 손 봐줘"**
- **"우주 쿠키를 아무 페이지나 랜덤으로 측면에서 회전하며 둥둥 떠다니게 해줘"**

세부 수정판 **「별너울 v3.83」**(APP_RELEASE 38 · **APP_PATCH 3** · sw `2026-12-01.2`)로 배포합니다.

### 1) 🛰️ 자료관 — 실제 우주기관 사진 10,000장 (`assets/data/archive/`, `space-ui.js`, `tools/collect_archive.py`)
- 168장(24장 × 7페이지) → **10,000장**으로 확장. NASA Image & Video Library API(`images-api.nasa.gov`)에서 성운·은하·행성·달·태양·JWST·허블·찬드라·화성 로버·아폴로·ISS·혜성·로켓·SpaceX·ESA·JAXA 등 90여 개 주제를 훑어 **NASA ID 중복을 제거**해 모았습니다(기관 분포: NASA 8,742 · ESA·ESO 720 · SpaceX 496 · JAXA 33 · KARI 9). 기존 큐레이션 168장(한국어 제목·설명)은 맨 앞 묶음에 그대로 남겼습니다.
- **100장씩 100묶음(`c000.json`…) + 색인(`index.json`)** — 처음에는 두 묶음(200장)만 받고, 화면 아래 sentinel이 보이거나 **[사진 더 보기]**를 누르면 다음 묶음을 이어 받습니다(`IntersectionObserver`). 묶음 하나는 약 50~80KB입니다.
- **열 때마다 섞기** — 묶음 순서를 seed 난수로 섞어 매번 다른 사진이 먼저 보이고, 상단 **[🔀 새로 섞기]**를 누르면 즉시 새 seed로 다른 묶음부터 다시 받습니다.
- **기관 필터**(NASA·SpaceX·한국(KARI)·ESA·ESO·JAXA·기타)와 **키워드 검색**은 1만 장 전체 색인(`[id, 제목, 기관, 묶음, 주제, 날짜, 큐레이션 URL, 설명 앞 100자]`)에서 찾습니다. 제목이 사진 번호뿐인 NASA 자료는 설명 첫 문장을 제목 자리에 보여 주고, 그래도 없으면 `주제 · 임무`로 적습니다.
- 사진 원본 링크·설명(영어 원문)·기관·촬영일은 카드를 눌렀을 때 그 묶음을 받아 라이트박스에 보여 줍니다. 서비스 워커는 `assets/data/**` 를 전용 데이터 캐시에 담아 사진 캐시를 밀어내지 않습니다.

### 2) 🏆 우주 최고 기록관 — 15종 → 28종 (`records.js`)
- 남현님이 고른 13가지 극한 기록을 더했습니다: ❄️ **부메랑 성운**(1 K) · 🌌 **알키오네우스**(전파 로브 1,630만 광년) · **IC 1101** · 🕸️ **헤르쿨레스자리-북쪽왕관자리 장성**(약 100억 광년) · 🕳️ **가이아 BH1**(1,560광년) · 📸 **M87\***(EHT 첫 사진) · 🏔️ **마리네리스 협곡** · 🔥 **이오** · 🛰️ **보이저 1호** · 🧲 **SGR 1806−20** · 💨 **S4714** · ✨ **타란툴라 성운** · 🪐 **토성**(274개).
- 수치는 NASA·ESA·논문 원문 기준으로 적고, 측정이 갈리는 값은 **「확실히 알아 두세요」**에 함께 남겼습니다(알키오네우스 vs IC 1101, 헤르쿨레스 장성의 선택 효과 반론, SGR 자기장 추정 오차 등).
- 보이저 1호는 **2026-11-18 1광일(약 259억 km·173 AU) 도달**(NASA 2026-11-19 보도자료), 토성 위성은 **2025-03-11 128개 추가 확인 → 274개**(IAU MPC 2025-E154)로 최신 값입니다.
- 하늘 좌표가 있는 천체(부메랑·IC 1101·가이아 BH1·M87·SGR 1806−20·Sgr A*·타란툴라)에는 **🎯 조준**을, 토성에는 행성 조준을 연결했습니다.

### 3) 📸 「내가 찍은 하늘」 — Supabase 실시간 공유 (`mysky.js`)
- 같은 Supabase 프로젝트의 **`public.sky_photos`** 표와 **`sky-photos` 공개 버킷**에 연결했습니다. 목록은 `GET /rest/v1/sky_photos?select=…&order=created_at.desc&limit=60` 으로 받아 최신 60장을 보여 줍니다.
- 올리기는 **1280px JPEG로 줄인 뒤** `POST /storage/v1/object/sky-photos/<uuid>.jpg` → `POST /rest/v1/sky_photos`(image_path = `<uuid>.jpg`) 순서입니다. 사진 주소는 `…/storage/v1/object/public/sky-photos/<image_path>` 로 만듭니다.
- 실제 표 구조는 계획서와 조금 달랐습니다 — 컬럼은 `id, created_at, title, target, shot_date, shot_time, place, gear, nick, memo, image_path(NOT NULL), w, h` 입니다(계획서의 `date`·`time`·`img_url` 없음). 실서버에서 업로드 200 → 행 저장 201 → 공개 URL 200 을 확인했고, 안내용 첫 사진 한 장(「영월 들판의 은하수」)을 실제로 올려 두었습니다.
- 인터넷이 없거나 업로드가 실패하면 예전처럼 **이 기기(localStorage)에만 저장**하고, 화면에 그 사실을 알려 줍니다. 공유 사진은 카드에 **「공유」** 배지를 달고, 남의 글에는 삭제 버튼을 두지 않습니다.

### 4) 💬 이용자 공유 게시판 신설 (`board.js`, `#board`, `views.js`)
- `public.board_posts`(id·created_at·category·title·body·nick·likes) · `public.board_comments`(id·post_id·created_at·nick·body) · `rpc/like_board_post(p_id)` 를 그대로 씁니다.
- **분류 필터**(전체·관측후기·질문·자유·장비·팁) + **검색**(제목·본문·닉네임, `ilike`) + **새 글 쓰기**(분류·제목·닉네임·본문).
- 글 상세 모달: 본문(줄바꿈 유지) · **👍 공감**(RPC, 누른 값으로 갱신) · **댓글 목록·작성**. 모든 입력값은 `esc()` 로 이스케이프해 XSS 를 막고(검증: `<img src=x onerror=…>` 가 글자로만 표시, 삽입된 img 0개), 모바일 390/320px 에서 입력칸 16px·터치 44px·가로 넘침 0을 지킵니다.
- `더보기` 메뉴와 데스크톱 좌측 레일에 **💬 공유 게시판** 항목을 넣었습니다.

### 5) 🔭 관측 난이도 기준표 하나로 (`app.js` `ObsGrade`, `data.js`, `space-ui.js`)
- **기준표** — ① 한국(북위 37.5°)에서 뜨지 않는 천체(적위 < −52.5°)는 ★5·관측 불가 ② 외계행성계 ★5 ③ 태양계는 등급이 아니라 찾기 쉬운가로(달·금성·목성·토성·화성 ★1, 수성 ★3(박명), 천왕성 ★3, 해왕성 ★4, 태양 ★1·태양 전용 필터 필수) ④ 그 밖에는 등급 ≤3 ★1 · ≤6 ★2 · ≤9 ★3 · ≤11 ★4 · 그 이상 ★5 ⑤ 크기 30′ 이상·등급 4.5 이하(오리온 대성운·안드로메다·플레이아데스)는 ★1 ⑥ 은하는 표면 밝기(SB = 등급 + 2.5·log₁₀ 면적)로 한두 단계 보정, 성단·성운은 보정하지 않음(중심이 밝고 크기 측정이 넓어 실제보다 어둡게 계산됨).
- **도감 41종 전수 감사 → 19종 수정**: 안드로메다 ★2→★1, 토성 장비 쌍안경→맨눈, 태양 ★5·사진→★1·맨눈(필터 필수 안내 유지), 수성 ★4→★3, 천왕성 ★4→★3, 해왕성 ★5→★4, 화성 ★2→★1, 북극성 ★2→★1, 삼열성운 ★4→★2, 아령성운 ★2→★3, 야생오리·쌍둥이자리 성단·헤르쿨레스 구상성단 ★2→★3, 알비레오 ★1→★2, 프록시마·버나드별 장비 4, K2-18 b 관측 불가 5 등.
- **하늘 전체 도감 23,129종**에는 카드마다 `★N · 필요 장비`를 계산해 보여 주고, 상세 카드에 `관측 난이도 · 필요 장비 · 참고` 행을 넣었습니다. 이를 위해 색인에 **적위(dec)** 를 더해 남반구 천체를 목록에서 바로 구분합니다.

### 6) 🌌 전천 지도 은하수 색·밝기 완화 (`app.js` MW.paintMap·renderSkyMap)
- 남현님 아이폰 스크린샷 제보 **"파란색 검은색"** — 은하수 띠가 밤하늘 배경보다 밝고 푸르게 떠 보였습니다.
- 텍스처 알파 0.96 → **0.44 → 최종 0.44·곡선 1.65**(밝은 곳만 남기는 smoothstep), 푸른 기운(+12) → **+4 중성 회백색**, 헤일로 44px·16px 두 겹의 세기 0.13/0.14 → **0.038/0.04**, 미세 잔별 0.38 → **0.10**, 4~6등급 잔별 0.62/0.8 → **0.3/0.5**, 배경 그라데이션 `rgba(30,48,90,.55)` → **`rgba(20,29,48,.5)`**.
- 결과(390px 원본 픽셀): 은하수 띠 평균 밝기 **37.8/45.4/59.5 → 31.7/37.8/50.6**(약 15% 낮아짐), 띠와 배경의 차이도 줄었습니다. `tools/out/v383_skymap_before.png`(v3.82) ↔ `v383_skymap_map_390.png`(v3.83) 비교.

### 7) 🍪 둥둥 떠다니는 우주 쿠키 버튼 (`space-ui.js`, `styles.css`)
- 어느 화면에서나 화면 가장자리(왼쪽/오른쪽 무작위) 56px 버튼이 **7.5초 주기로 위아래로 떠다니며 26초에 한 바퀴 천천히 회전**합니다. 누르면 기존 「오늘의 우주 쿠키」 서랍이 열립니다.
- 라이브 상단 HUD·하단 조작 줄·입력칸을 피해 세로 28~62%에 두고, 전천 지도에서는 원을 가리지 않도록 지도 카드 위쪽(10~16%)으로 올립니다. 화면을 바꾸면 다른 자리로 옮겨 가고, `prefers-reduced-motion` 에서는 회전·부유를 끕니다. 320/390px 가로 넘침 0.

### 8) ✅ 검증
- **`tools/test_v383.py`(신규)** — 자료관 1만 장·묶음 수·섞기·검색·기관 필터, 기록관 28종·좌표 조준, 게시판(모킹) 목록·상세·공감·댓글·새 글·XSS, 내가 찍은 하늘(모킹) 업로드 경로·공유 목록, 난이도 기준표(불변식 + 41종 일치), 전천 지도 색 대비, 쿠키 버튼 배치, 버전·레이아웃.
- **회귀** — `test_v382.py` · `test_v38.py` · `test_v373.py` · `test_v372.py` · `audit_v381.py` 통과.
- **스크린샷** — `tools/out/v383_skymap_390.png` · `v383_skymap_map_390.png` · `v383_archive_390.png` · `v383_records_390.png` · `v383_board_390.png` · `v383_mysky_390.png` · `v383_cookie_390.png`.

## 2026-12-01 업데이트 (38.2) — 🌐 수동 드래그 천정·천저 통과 · 화면 전환 스크롤 · 기본 지역 서울 · 「v3.82」

남현님 요청 (2026-12-01 새벽, 아이폰 실사용 중):
- **"트래킹 모드를 사용하지 않는 수동 상태에서도 천정(+90°)과 천저(−90°)를 막힘 없이 지나갈 수 있게"**
- **"창을 막 넘길 때 가끔 화면이 아래에 최대한 내려가 있는 상태로 열려(주로 라이브뷰)"**
- **"관측 명소나 메인 페이지나 기본 도시를 오산으로 해놓는 경우가 많은데 다 없애줘"** · **"이거 위치 개인정보 다 빼줘"**
- **"기본 지역은 서울이고, 메인 페이지 오늘밤에서 바꾸면 다른곳도 싹다 바뀌게"**
- **"시각의 지금 버튼이"**(삐져나와 보임) · **"전천지도 은하수 더 자연스럽게"**

세부 수정판 **「별너울 v3.82」**(APP_RELEASE 38 · **APP_PATCH 2** · sw `2026-12-01.1`)로 배포합니다.

### 1) 🧭 수동 드래그·관성이 천정·천저를 지나갑니다 (`app.js`)
- 원인 — v3.71 이 **센서 추적**은 기기 자세(쿼터니언)로 ±90° 특이점을 없앴지만, 손으로 미는 **수동** 시선은 아직 `camBasis(방위·고도·롤)` 에 고도 `clamp(−90, 90)` 이라 천정·천저에서 벽에 걸렸습니다.
- 이제 수동 시선도 **쿼터니언(`manualQ`) 한 개가 주인**입니다. 그리기는 `manualBasis(manualQ)`(특이점 없음), 드래그는 **가로 = 세계 수직축 / 세로 = 화면 오른쪽 축** 둘레 회전, 관성도 같은 규칙으로 한 프레임씩 돌립니다.
- 천정을 넘으면 방위가 180° 뒤집히고 롤이 180° 가 되는데, **화면 기준틀(fwd·right·up)은 한 프레임도 끊기지 않고** 이어집니다(검증: 프레임당 변화 = 손가락 이동량, 점프 0, 직교 오차 < 1e-6).
- 가로 드래그는 세계 수직축 회전이라 **지평선이 기울지 않고**, 뒤집힌 자세에서는 화면 오른쪽이 방위가 줄어드는 쪽이라 부호를 뒤집어(`yawSign`) **손가락이 가는 쪽으로 하늘이 따라갑니다**.
- `LiveSky.setView(az, alt, fov, roll)` 에 롤 인자를 더했고(기존 호출 그대로 동작), `basis()` 에 `manual`(수동 쿼터니언 경로) 표시를 추가했습니다. 슬라이더·방위 버튼·천체 조준은 절대 위치 지정이라 예전처럼 ±90° 안에서 동작하며, 뒤집힌 자세에서 조준하면 `levelView()` 가 0.7초에 걸쳐 화면을 똑바로 세웁니다.

### 2) 📜 화면을 넘길 때 맨 아래로 내려가던 문제 (`views.js`)
- 원인 — 화면을 바꾸면 문서 높이가 확 줄거나(라이브 하늘 = `100dvh`) 늘어나는데, iOS Safari 는 **리플로우 뒤에 `scrollY` 를 새 문서 높이에 맞춰 다시 물립니다**. 전환 직후 한 번 `scrollTo(0,0)` 해 두면 그 클램프가 덮어써 맨 아래에 남습니다.
- 그래서 `history.scrollRestoration = 'manual'` + 전환 순간·다음 두 프레임·140ms 뒤에 한 번 더 0 으로 못박고, 손으로 스크롤을 시작하면(touchstart·wheel·keydown) 즉시 포기합니다. 화면 안 앵커 딥링크(`#glossary`)만 예외로 그 자리로 내려갑니다.

### 3) 🏙️ 기본 지역 서울 — 그리고 지역을 바꾸면 사이트 전체가 따라 바뀝니다
- `defaultSite` 를 **서울(37.5665, 126.9780, Bortle 8)** 로, 첫 방문 배너도 **「지금은 서울 기준으로 계산했어요 / 서울로 계속」**.
- **개인 위치 표기 전수 제거** — `오산`·`세마동`·`세교동`·`양산동`·`금암동`·`신장동`·개인 좌표(`37.1969, 127.0343` 등)를 `*.js/html/css/json` 전수 grep 으로 0건으로 정리(전국 시·군·구 행정구역 데이터 `regions-kr.js` 의 `오산시` 항목만 유지).
- 관측 명소 34곳 — `fromOsan`(오산에서 행) 필드·표시 제거, `access` 의 「오산에서 1시간 30분」 같은 출발 소요 시간 문구 삭제(주소·주차·교통 안내는 유지), `tags` `'오산·화성 근교'` → `'수도권 근교'`, 팁 문구도 전국 기준으로.
- 예시·도해 — 북극성 설명 `(서울 37.5°, 부산 35.2°)`, 학습관 「북위 37.5°(서울)」, 게시판 예시 「영월 들판의 은하수 · 강원 영월 · 경기 양평」, 퀴즈 기준 위도 37.5665.
- 지역 전파 — `applySite()` → `renderAll()` 로 오늘 밤(일출·일몰·박명·행성)·전천 지도·도감(지금 고도·방위)·관측 일정·계산기·위성 통과 예보(`siteKey` 캐시)·AI 도우미 문맥(`space-ui.js` `관측지: …`)이 모두 같은 `state.site` 를 읽습니다. 서울 → 부산 해운대구 → 제주 서귀포시로 바꿔 가며 자동 검증했습니다.

### 4) 🕒 「지금」 버튼 정렬 · 🌌 전천 지도 은하수
- v3.81 의 40px 히트 타겟이 시각 입력칸(44px) 안의 작은 「지금」 버튼에도 붙어 위아래로 삐져나오고 오른쪽 테두리를 덮었습니다 → 입력칸 안쪽 높이(32px)·`bottom 6px`·`min-height: 0` 으로 못박아 390·320px 모두 입력칸 안에 정확히 들어갑니다.
- 전천 지도 은하수는 텍스처 이미지의 24° 띠 끝이 칼로 자른 리본처럼 보였습니다 → ①은하 적도에서 멀어질수록 `smoothstep` 으로 스며드는 날개 ②지평선 원 가장자리 페이드 ③알파만 두 번 블러(픽셀 계단 제거) ④**은하 적도를 따라 그린 두 겹의 넓은 빛번짐(SVG `feGaussianBlur`, `filterUnits="userSpaceOnUse"`)** 을 뒤에 깔아 라이브 뷰처럼 번지게 했습니다.

### 5) ✅ 검증
- **`tools/test_v382.py`(신규) 21/21** — 수동 드래그 천정·천저 통과(A1·A2·B1), 관성 통과(C1·C2), 좌우 드래그 감각(D1·D2), 수동↔오일러 기준틀 일치(E1), 화면 전환 스크롤(F1~F3), 기본 지역·지역 전파(G1~G6), 개인 지역 0건(H1), 「지금」 버튼 정렬(I1), 콘솔 오류 0(J1).
- **회귀** — `test_v38.py` 86/86 · `test_alt90_v363.py` 31/31(E1·E2 는 「±90°에서 멈춤」 → 「±90°를 지나 반대편까지」로 의도에 맞게 갱신) · `test_v373.py` · `test_v372.py`.
- **스크린샷** — `tools/out/v382_skymap_final2.png`(전천 지도 은하수) · `v382_mwmap_{before,after}.png`(지도 은하수 텍스처) · `v382_now_{390,320}.png`(시각+지금).

## 2026-11-30 업데이트 (38.1) — 📱 iOS 화면 고정 · 손끝 터치·조작감 전면 다듬기 · 「v3.81」

남현님 요청 (2026-11-30 저녁, 아이폰 실사용 중):
- **"지금 화면 크기가 너무 왔다갔다 하거든? 사이트라 그런것 같긴한데"** → 화면이 확대·축소되거나 들썩이는 원인을 전부 막기
- **"좀 더 다듬어봐"**
- **"전체적으로 점검하고 모든 터치를 부드럽고 조작하기 편하게 해"**
- **"흐르듯이"** → 전환·눌림·스크롤이 딱딱 끊기지 않고 물 흐르듯(150~260ms)

같은 묶음의 세부 수정판이라 **「별너울 v3.81」**(APP_RELEASE 38 · **APP_PATCH 1**)로 배포합니다.

### 1) 📱 화면 크기가 왔다갔다 하던 원인 — 네 가지를 모두 막았습니다

| 원인 | 아이폰에서 보이던 증상 | v3.81 처리 |
|---|---|---|
| 페이지 자체의 두 손가락 확대 | 카드를 만지다 화면 전체가 커지고, 다시 원래대로 돌아오지 않음 | `viewport` 에 `maximum-scale=1.0, user-scalable=no` + `html/body { touch-action: pan-x pan-y }` + `app.js` 에서 `gesturestart·gesturechange·gestureend` 차단 |
| 입력칸 포커스 시 자동 확대 | 검색·지역·계산기 칸을 누르면 화면이 확대된 채 고정 | 폰(≤768px)에서 모든 `input`·`select`·`textarea` 글자를 **16px 이상**으로(자동 확대 임계값 16px 미만 제거) |
| 더블탭 확대 | 같은 곳을 두 번 누르면 확대 | 모든 누름 요소에 `touch-action: manipulation` |
| `100vh` + 주소창 접힘 | 스크롤하면 주소창이 접히며 시트·모달 높이가 들썩 | 남은 `100vh` **24곳을 `100dvh`** 로(모바일 라이브 무대 포함), `100vh` 잔여 0 |

**중요 — 하늘 확대는 그대로 됩니다.** 라이브 하늘·전천 지도 캔버스는 `pointer` 이벤트로 두 손가락 화각/배율을 직접 계산하므로, 브라우저 제스처를 막아도 핀치 확대·축소·관성이 이전과 똑같이 동작합니다(전천 지도는 원래부터 캔버스 위에서 제스처를 막고 직접 확대했습니다).

### 2) 👆 손끝 감각 — 누르면 즉시, 떼면 흐르듯
- **탭 지연·회색 깜빡임 제거** — `-webkit-tap-highlight-color: transparent`, `touch-action: manipulation`. 300ms 지연 없이 바로 반응합니다.
- **눌림 피드백은 손가락 기기에서만** (`@media (hover: none), (pointer: coarse)`) — 버튼·칩·탭·아이콘은 `scale(.955)` + 불투명도 0.78, 큰 카드·게시글은 더 약하게(`.988`). 닫기(×)는 `.9`. 라이브 하늘을 끄는 동안에는 눌림 효과를 꺼 드래그가 끊겨 보이지 않습니다.
- **터치 기기의 `:hover` 잔류 제거** — iOS 는 탭한 요소에 `:hover` 를 붙여 둡니다. 기존 `:hover` 규칙 **82개**를 `@media (hover: hover) and (pointer: fine)` 로 감싸 마우스에서만 색이 남게 했습니다(레드라이트 모드 규칙 포함).
- **흐르는 전환** — 버튼·칩·카드에 `transition` 150ms(색)/210ms(이동·불투명도), 곡선 `cubic-bezier(.22,.75,.24,1)`. 모달·시트는 210ms `translateY(12px)+scale(.99)` 로 떠오릅니다. `prefers-reduced-motion` 기기에서는 즉시 전환.

### 3) 🎯 히트 타겟 — 폰에서 40~44px 급으로
- 닫기(×)·확대/축소(＋－)·전천 지도 화살표·시트 이전/다음: **44×44px 이상**(예전 34~38px).
- 칩·탭·D-Day·학습관 탭·명소 카드·더보기 항목: 최소 40~44px, 칩 좌우 여백 확대.
- 입력칸(검색·지역·계산기·AI·게시판·로그): 높이 44px, 검색창 48px.
- 헤더 아이콘은 **자리(레이아웃)를 키우지 않고** `::after` 로 손가락 닿는 면만 넓혀, 320px 폭에서도 헤더가 한 줄에 유지됩니다.
- 라이브 조작 시트 슬라이더(방위·고도·시야): 손잡이 26px, 손가락 닿는 높이 30px — **트랙은 `::-webkit-slider-runnable-track` 으로 따로 그려** 두께(6px)는 그대로입니다(요소 배경을 `background-clip: content-box` 로 자르면 Chromium 에서 트랙이 사라지는 것을 확인하고 되돌렸습니다).

### 4) 🌊 스크롤·관성
- 가로 레일(칩 행·D-Day·썸네일·표·탭 줄): `-webkit-overflow-scrolling: touch`, `overscroll-behavior-x: contain`, `scroll-behavior: smooth`, `scroll-padding-inline`.
- 모달·시트 안쪽(자료관 정보·라이브 카드·게시판 모달/폼·설치 안내·더보기 메뉴·모달 본문): `overscroll-behavior: contain` — 안쪽을 끝까지 굴려도 뒤 화면이 같이 끌려가지 않습니다.
- 문서: `overflow-x: clip`(가로 스크롤 통을 만들지 않음) + `overscroll-behavior-y: none`.

### 5) ✅ 검증 — `tools/test_v38.py` 확장 · `tools/audit_v381.py`(신규)
- **새 검사(8개)** — F8 viewport 확대 잠금 · F9 생성 페이지(모바일·단일파일)도 유지 · **F10 `styles.css` 에 `100vh` 잔여 0** · F11 16px·touch-action·overscroll 규칙 존재 · **G4 390/320px 에서 입력칸 글자 16px 미만 0** · **G5 touch-action·탭 하이라이트·viewport 실측** · **G6 짧은 변 32px 미만 누름 요소 0**.
- **전수 점검(`tools/audit_v381.py`)** — **15개 화면 전부**(라이브·오늘 밤·전천 지도·도감·자료관·내가 찍은 하늘·관측 일정·명소·계산기·가이드·원리·학습관·기록관·뉴스·체크리스트) × **390×844·320×568·1280×800** — 가로 넘침 0 · 화면 밖 요소 0 · 콘솔 오류 0 · 입력칸 16px 미만 0(수정 전: 13.44~15.04px 15종) · 32px 미만 누름 요소 0.
- **수정 전/후 스크린샷** — `tools/out/v381_{before,after}_{390x844,320x568,1280x800}_<화면>.png` (15장 × 3크기 × 2판). 터치 요소 확대판: `v381_touch_controls.png`(라이브 조작 시트·슬라이더) · `v381_touch_fov.png` · `v381_touch_sat.png` · `v381_touch_dday.png` · `v381_touch_mysky.png` · `v381_touch_mysky_form.png` · `v381_touch_sim.png` · `v381_touch_modal.png`.
- **회귀** — `test_v373.py` 23/23 · `test_v372.py` 56/56 · `test_alt90_v363.py` 31/31(버전 기대값만 v3.81·release 38·patch 1·sw 2026-11-30.4 로 정리). B7 화각 프레임 픽셀 검사는 하늘 밝기에 따라 흔들려(밤하늘에서 반투명 청록이 배경과 합성되어 g≈191) **프레임 색 계열** 기준으로 고쳐 다시 판정합니다 — 실측 1,440px. A5·A6 위성 기하 검사도 시각에 따라 흔들려(±24시간 창에 60° 이상 통과가 없는 날이 있음 — 오늘 최고 47.5°) **A5는 45° 기준**, **A6은 거리·고도각의 기하 관계**(`(R+h)² = R² + d² + 2Rd·sin E`)로 고쳐 0.1km 오차로 확인했습니다(416.4 vs 416.5km).
- **작업 중 발견해 고친 것** — 화면 전환 페이드(섹션 `opacity` 애니메이션 + `both`)를 넣었더니 섹션이 스태킹 컨텍스트가 되어 **게시판 업로드 모달(z-index 120)이 다른 카드 아래로 깔렸습니다.** 섹션 애니메이션은 넣지 않고(카드·시트 자체 전환만 유지) 해결했습니다.

### 6) 🔖 버전·파일
- `APP_RELEASE = '38'` + `APP_PATCH = '1'` → **「별너울 v3.81」** · `sw.js VERSION = '2026-11-30.4'` · 오프라인 안내 화면도 16px·`100dvh`·확대 잠금.
- **바뀐 파일** — `index.html`(viewport·버전 표기) · `build.py`(데스크톱판 viewport 를 정규식으로 치환 — 확대 잠금 속성이 붙어도 1280px 판이 유지) · `styles.css`(`100dvh` 24곳 · `:hover` 82개를 hover 기기로 한정 · v3.81 손맛 블록) · `layout-mobile.css`(라이브 무대 `58dvh`) · `app.js`(`initViewportLock` — 제스처 차단 · APP_PATCH) · `sw.js` · `README.md` · `tools/test_v38.py`(새 검사 8개·버전 기대값) · `tools/test_v373.py`·`test_v372.py`·`test_alt90_v363.py`(버전 기대값) · **새 파일 2개**(`tools/audit_v381.py` 전수 점검, `tools/shots_v381.py` 터치 화면 촬영) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성).
- **남현님 확인이 필요한 것** — ①아이폰에서 페이지가 더 이상 확대되지 않고, 라이브 하늘 두 손가락 확대는 그대로 되는지 ②입력칸을 눌러도 화면이 확대되지 않는지 ③버튼을 눌렀을 때 손맛(눌림·복귀)이 자연스러운지. 헤드리스 Chromium 으로는 iOS Safari 의 실제 제스처·관성 감각까지 재현하지 못합니다.

## 2026-11-30 업데이트 (38) — 🛰️ 실시간 인공위성 · 🔭 장비 화각 · 🌗 D-Day 타임머신 · 🧪 인터랙티브 실험실 · 📸 「내가 찍은 하늘」 · 「v3.8」

남현님 요청 (2026-11-30, 다섯 가지 한 묶음):
- **"실시간 ISS·주요 인공위성 궤적 추적"** — 라이브 뷰에 지금 위치·진행 궤적, 오늘 밤/며칠 내 맨눈 통과 시각·방향·최대 고도
- **"라이브 뷰 장비 화각(FOV) 시뮬레이터"** — 고른 망원경·쌍안경·카메라 렌즈의 실제 시야각 프레임
- **"주요 천문 이벤트 D-Day & 타임머신 점프"** — 다가오는 이벤트 카운트다운, 누르면 그날 밤 하늘로
- **"학습관 인터랙티브 시뮬레이션 실험실"** — 별의 질량→수명/최후, 케플러 타원, 도플러·적색편이
- **"3번은 내가 찍은 하늘 게시판 만들어서 자료관처럼 만들어줘"** + **"날짜, 시각, 무엇을 관측했는지 등등"**

큰 묶음 작업이라 소수 첫째 자리를 올려 **「별너울 v3.8」**(APP_RELEASE 38 · APP_PATCH 0)로 배포합니다.
이번 회차는 앱 본체(`app.js`)에 연결 훅만 넣고, 기능은 새 파일 다섯 개로 나눠 담았습니다 — 다음에 한 기능만 고쳐도 다른 기능을 건드리지 않습니다.

| 새 파일 | 하는 일 | 크기 |
|---|---|---|
| `satellite.min.js` | SGP4 궤도 전파 라이브러리 **satellite.js 5.0.0** (MIT, 원본 그대로 · 수정 없음) | 23KB |
| `data-sat.js` | 내장 TLE 스냅샷 5기 + 위성 소개·겉보기 밝기 범위 | 5KB |
| `sat.js` | 위성 위치·궤적·통과 예보·상세 카드·패널 (`window.SatSky`) | 26KB |
| `fov.js` | 장비 화각 가이드 (`window.FovGuide`) | 15KB |
| `events.js` | D-Day 레일·타임머신 점프 (`window.DDay`) | 9KB |
| `lab-sims.js` | 학습관 실험 3종 (`window.LabSims`) | 24KB |
| `mysky.js` | 「내가 찍은 하늘」 게시판 (`window.SkyBoard`) | 21KB |
| `api/sat.js` | CelesTrak TLE 프록시(Vercel 함수, CORS 허용 · CDN 6시간 캐시) | 3KB |

### 1) 🛰️ 실시간 ISS·주요 인공위성 궤적 추적 (`sat.js`)
- **무엇을 보여 주나** — 라이브 하늘 캔버스에 위성 **5기**의 현재 위치(본체 + 태양전지판 아이콘)와 **앞뒤 6분 궤적**(2분 간격 점선)을 그리고, 지평선 위에 있을 때만 이름·고도를 붙입니다. 2초마다 다시 그립니다.
  - **ISS(국제우주정거장)** `25544` · **톈궁(CSS 톈허)** `48274` · **허블 우주망원경** `20580` · **블루워커 3** `53807` · **NOAA 19** `33591`
- **계산** — `satellite.js`의 `twoline2satrec` + `propagate`(SGP4)로 ECI 위치·속도를 얻고, 관측지(위경도·고도 50m)를 같은 ECI 로 옮겨 **ENU 기준틀**으로 고도·방위·거리를 계산합니다. 위성 벡터는 반드시 ECI→ECEF 회전 후 ENU 로 폅니다(경도 127°를 그대로 쓰면 시간각만큼 틀어집니다 — 이번에 구현하며 잡은 함정).
- **TLE 2단 구조** — ① `/api/sat`(Vercel 함수가 CelesTrak `gp.php?CATNR=`을 서버에서 대신 호출, CORS `*`, CDN 6시간 캐시) → ② 실패하면 **내장 스냅샷**(`data-sat.js`, 2026-11-30 CelesTrak 값). CelesTrak은 `Access-Control-Allow-Origin`을 주지 않아 **브라우저에서 직접 호출할 수 없습니다**(2026-11-30 확인) — 그래서 프록시를 두었고, `file://`·GitHub Pages·단일 파일판은 대표 주소 `https://byeolneoul.vercel.app/api/sat`를 씁니다. 둘 다 막히면 내장 TLE로 그대로 동작합니다.
- **통과 예보** — 지금부터 **3일**, 60초 간격으로 훑어 상승/최대/하강을 찾고 최대 고도 무렵은 5초 간격으로 다시 좁힙니다(출몰 ±1분). 카드에 **날짜·시각(상승~하강)·상승방위→최대방위·최대고도·지속분**을 적습니다.
- **"맨눈" 판정은 진짜 조건으로** — ①위성이 태양빛을 받고(지구 그림자 밖: 태양 반대쪽에서 지구 반지름 6,371km 원통 안이면 그림자) ②관측지 태양 고도 −6° 이하(어두운 하늘) ③최대 고도 10° 이상일 때만 `맨눈` 배지. 낮 통과는 `낮`, 그림자 속은 `그림자`로 구분합니다.
- **누르면** 고도(km)·속도(km/s, 시속)·거리·지금 햇빛 여부·궤도 아래 지점·TLE 기준일 + **다음 맨눈 통과 3회**가 카드로 열립니다. 「통과 예보 전체 보기」는 위성별 통과 패널을 엽니다.
- **통과 카드를 누르면** 하늘 시각을 그 통과 시각으로 옮기고 그 방향으로 시선을 맞춘 뒤 라이브 뷰로 이동합니다. (ISS는 최대 고도 무렵 1초에 1° 가까이 움직여, 분 단위로 맞춘 하늘 시각의 위치로 시선을 다시 계산합니다.)
- **한계** — TLE가 오래되면 위치 오차가 커집니다(ISS는 하루 15.5바퀴). 화면에 늘 TLE 기준일을 적고, 실제 밝기는 위성 자세·반사각에 따라 크게 달라집니다. 통과 시각은 ±1분 차이가 날 수 있습니다.

### 2) 🔭 라이브 뷰 장비 화각(FOV) 시뮬레이터 (`fov.js`)
- 라이브 캔버스 오른쪽 **🔭 버튼** → 카드에서 장비를 고르면, 하늘 가운데에 그 장비의 **실제 시야각 크기**로 원형/사각 프레임이 겹쳐 그려집니다. 프레임 크기는 화면 세로 시야(`live.fov`)와 **같은 입체 투영식**으로 계산해, 넓은 시야에서도 정확한 비율로 커지고 작아집니다.
- **프리셋 8종** — 맨눈 60° · 10×50 쌍안경 6.5° · 입문 굴절 70/700+25mm **1.79°** · 8인치 돕소니언+10mm **0.65°** · 풀프레임 50mm **39.6°×27.0°** · 200mm **10.3°×6.9°** · 400mm **5.2°×3.4°** · 스마트폰 메인(24mm 환산) 73.7°×53.1°.
- **계산기 탭과 양방향 연동** — 프리셋을 고르면 계산기(`#fovFocal`·`#fovEyepiece`·`#fovAfov`/`#fovCamFocal`·`#fovSensor`)의 값이 함께 바뀌고, 「계산기 값 그대로」를 누르면 계산기에 넣은 내 장비 값이 가이드로 옵니다.
- **「이 화각으로 맞춤」** — 0.46초 동안 부드럽게 그 화각(×1.35 여유)으로 확대합니다. 프레임이 화면보다 넓으면 안내 문구가 뜹니다.

### 3) 🌗 주요 천문 이벤트 D-Day & 타임머신 점프 (`events.js`)
- **오늘 밤 화면**과 **관측 일정(달력) 화면** 위쪽에 D-Day 레일(카드 8장, 가로 스크롤)을 넣었습니다. 카드마다 **D-9 / 오늘** 배지, 유형(☄️유성우·🌘월식·🌞일식·🪐행성·🌕달·🍂계절), 제목, 날짜(요일)·달 밝기, **"그날 21:00 하늘로 →"** 버튼이 있습니다.
- **자료는 사이트가 이미 쓰는 검증된 천문력**(`D.events` — KASI 월별 천문현상 · IMO 유성우 달력 · NASA GSFC 일식/월식 · NAOJ · AstroPixels, 항목마다 출처 표기)을 그대로 씁니다. 새 날짜를 지어내지 않았습니다.
- **카드를 누르면** 하늘 시각을 그 날짜·시각으로 옮기고 → 유성우는 **복사점**(쌍둥이자리 112°/+32° 등 IMO 값), 월식·보름달은 **달**, 행성 이벤트는 **그 행성** 방향으로 시선을 돌린 뒤 라이브 뷰로 이동합니다. 시각은 본문·제목에 적힌 KST 시각(17~05시일 때)을 쓰고, 없으면 유성우 23:00·그 외 21:00입니다.
- 달력 화면의 기존 목록·필터·'다음 천문 이벤트'는 그대로입니다.

### 4) 🧪 학습관 인터랙티브 시뮬레이션 실험실 (`lab-sims.js`)
학습관 **4번째 탭 「🧪 인터랙티브 실험실」** — 슬라이더를 움직이는 순간 캔버스와 수치가 함께 바뀝니다.
1. **⭐ 별의 질량 → 수명 · 최후** (0.5~40 M☉) — 주계열 근사식 `L≈M^3.5`, `R≈M^0.8`, `T=T☉(L/R²)^0.25`, 수명 `10 Gyr×M^-2.5`. HR도 위에 별의 위치(색 = 흑체 온도)를 찍고, **최후 단계**(8 M☉ 미만 백색왜성 / 8~25 중성자별 / 25 이상 블랙홀)와 진화 경로, 수명 막대를 보여 줍니다. 1 M☉에서 5,772 K · 10 Gyr · 백색왜성(태양과 같은 값)이 나오는지 검증했습니다.
2. **🪐 케플러 타원 궤도 · 면적속도 일정** (e 0~0.8) — 태양을 **초점**에 두고 궤도를 그리고, 근일점/원일점에서 **같은 시간 동안 쓸고 간 면적**을 나란히 칠해 보여 줍니다. 행성은 편심근을 시간에 비례해 돌려 근일점에서 실제로 빨라지고, 속도 화살표와 근/원 속도가 함께 바뀝니다. e=0.8에서 근일점 0.2 AU 89.4 km/s · 원일점 1.8 AU 9.9 km/s(9배)를 확인했습니다.
3. **🌈 도플러 효과 · 우주 적색편이** (v/c 0~0.95) — 380~900nm 스펙트럼 위에 흡수선 6개(Ca K·Hβ·O III·Mg b·Na D·Hα)를 그리고, 후퇴 속도에 따라 **관측선이 붉은 쪽으로 밀리는 것**을 실시간으로 보여 줍니다. `z=√((1+β)/(1−β))−1`, `λ_obs=λ(1+z)`, 가까운 우주(z<0.3)에서만 허블 근사 거리 `cz/H₀`(H₀=70).

### 5) 📸 「내가 찍은 하늘」 게시판 (`mysky.js`)
- **☰ 더보기 → 📸 내가 찍은 하늘**(`#mysky`, 데스크톱 좌측 레일에도) — 자료관과 같은 카드 격자 + 큰 사진 모달입니다.
- **올리는 항목** — **사진**(파일 선택·미리보기) · **제목** · **무엇을 관측했는지**(관측 대상, 칩 필터·검색에 쓰임) · **관측 날짜·시각** · **촬영지** · **장비/촬영 설정** · **닉네임** · **한 줄 소감**. 카드에는 대상 태그·제목·날짜/시각·촬영지·작성자가 한눈에 보이고, 모달에는 6개 항목이 모두 나옵니다.
- **사진 자동 축소** — 긴 변 1280px·JPEG q82로 브라우저에서 줄여 저장합니다(원본 전송 없음). 30MB 초과 파일·이미지가 아닌 파일은 거부하고 이유를 알려 줍니다.
- **저장 위치** — 지금은 **이 기기의 localStorage**입니다(오프라인·단일 파일판 포함 어디서나 동작). 저장 한도(약 3.4MB)를 넘으면 방금 올린 것만 되돌리고 예전 글은 건드리지 않은 채 안내합니다. 예시 카드 3장(은하수·M42·상현달, AI 생성 이미지)은 처음 열 때 한 번만 넣습니다.
- **라이브 하늘 인증 카드** — 라이브 뷰 ⚙ 조작 → **📸 하늘 인증 카드**(지금 화면 + 관측지·날짜·시각·방위/고도·시야를 찍어 JPEG로 저장) · **📤 게시판에 올리기**(그 사진을 올리기 폼에 미리 채워 게시판으로 이동).
- **안전** — 모든 글자는 이스케이프(`<img src=x onerror=…>`·`<script>` 주입 무력화 확인), 사진은 `data:image/(png|jpeg|webp);base64` 값만 허용.
- **공유 게시판으로 넓히기(아직 미연결)** — 퀴즈 랭킹이 쓰는 Supabase 프로젝트에 **`sky_photos` 테이블이 없고**, anon 키에는 테이블을 만들 권한이 없어 코드에서 임의로 만들지 않았습니다. 준비된 SQL은 아래 「내가 찍은 하늘 — 공유 게시판으로 넓히기」.

#### 「내가 찍은 하늘 — 공유 게시판으로 넓히기」 (Supabase SQL — 남현님이 실행)

```sql
-- ① 사진 표 (이미지는 Storage에 두고, 글에는 경로만 저장합니다)
create table if not exists public.sky_photos (
  id           uuid primary key default gen_random_uuid(),
  created_at   timestamptz not null default now(),
  title        text not null check (char_length(title) between 1 and 60),
  target       text not null check (char_length(target) between 1 and 40),
  shot_date    date not null,
  shot_time    text check (shot_time ~ '^[0-2][0-9]:[0-5][0-9]$'),
  place        text not null check (char_length(place) between 1 and 40),
  gear         text check (char_length(gear) <= 70),
  nick         text not null check (char_length(nick) between 1 and 16),
  memo         text check (char_length(memo) <= 80),
  image_path   text not null,          -- 예: '<uuid>.jpg'  (bucket: sky-photos)
  w            int, h int
);
alter table public.sky_photos enable row level security;

-- ② 누구나 읽고, 누구나 새 글만 쓸 수 있습니다(수정·삭제는 금지)
create policy "sky read"   on public.sky_photos for select using (true);
create policy "sky insert" on public.sky_photos for insert with check (
  char_length(title) between 1 and 60 and char_length(target) between 1 and 40
  and char_length(nick) between 1 and 16 and shot_date between '2020-01-01' and now()::date
);
-- ③ Storage 버킷(공개 읽기·익명 업로드 제한)
insert into storage.buckets (id, name, public) values ('sky-photos','sky-photos', true)
  on conflict (id) do nothing;
create policy "sky photo read"   on storage.objects for select using (bucket_id = 'sky-photos');
create policy "sky photo upload" on storage.objects for insert with check (
  bucket_id = 'sky-photos' and (storage.foldername(name))[1] is not null
);
```

연결할 때는 `mysky.js`의 `load()/save()`를 `fetch(RANK.url + '/rest/v1/sky_photos?select=*')`로 바꾸고, 올리기는 Storage `POST /storage/v1/object/sky-photos/<uuid>.jpg` → 표에 한 줄 insert 순서로 바꾸면 됩니다(퀴즈 랭킹과 같은 anon 키·같은 방식). 악성 사진·욕설 필터와 신고 기능은 그때 함께 붙이는 것이 좋습니다.

### 6) ✅ 검증 — `tools/test_v38.py` (신규)

- **A 위성(13)** 내장 TLE 5기 로드 · TLE 기준일 · **ISS 고도 415 km · 속도 7.67 km/s**(400~440km·7.5~7.8km/s 범위) · 톈궁·허블·블루워커·NOAA 고도 · 관측자 시점 최고 76° 상승/지평선 아래 −88° · **머리 위 거리 428km ≈ 고도 416km** · 통과 예보(3일, 지속 2~13분) · 맨눈 판정식 일치 · 캔버스 그리기·터치 등록 · 상세 카드 · 패널 · 콘솔 오류 0.
- **B 화각(9)** 프리셋 8종 각도(6.5°·1.79°·0.65°·39.6×27.0°·5.2×3.4°) · 계산기→가이드 · 가이드→계산기(700/25/50) · 「이 화각으로 맞춤」 0.8775° 도달 · **캔버스 청록 프레임 픽셀 실측** · 끄기.
- **C D-Day(10)** 카드 8장 · **카드 제목·순서가 천문력 자료와 완전 일치** · D-Day 표기 · 출처 표기 · 유성우 카드 → 라이브 뷰 + **쌍둥이자리 복사점 조준** + 23:00 · 달 카드 → 달 조준 · 행성 카드 → 행성 조준 · 달력 화면 동일.
- **D 실험실(13)** 3종 렌더 · 1 M☉ → **5,772 K · 10 Gyr · 백색왜성** · 질량↑ 수명↓ 단조 · 8/25 M☉ 최후 단계 경계 · 표면온도 경향 · 케플러 e=0 **1 AU 29.78 km/s** · e=0.8 **0.2/1.8 AU · 속도비 9배** · 슬라이더 반응 · 적색편이 z(0.03c→0.0305, 0.5c→0.732) · Hα 이동·허블 거리 · 애니메이션 · 오류 0.
- **E 게시판(15)** 예시 3장 로드 · 모달 6항목(대상·날짜/시각·촬영지·장비·작성자·소감) · 사진 선택→자동 축소(1200×1200·92KB) · 올리기 4장 · 카드 요약 · 대상 칩 필터 · 검색 · **XSS 주입 무력화** · 글 삭제 · 인증 카드 PNG · 라이브→게시판 바로 올리기 · 오류 0.
- **F 버전(7)** APP_RELEASE 38 · APP_PATCH 0 · sw 2026-11-30.3 · **네 판 모두 「별너울 v3.8」** · 단일 파일판에 새 모듈 5종 포함 · build.py 인라인 목록 · sw 코어 목록.
- **G 넘침·오류(9)** 390·320·1280px 에서 today·live·mysky·learn·calendar — **가로 넘침 0 · 화면 밖 요소 0 · 콘솔 오류 0**.
- **합계 76/76 통과** (로컬). 실행: `python3 tools/test_v38.py` (A~G) · `python3 tools/test_v38.py live` (H 실서버).
- **독립 구현 대조(위성)** — 같은 TLE로 파이썬 `sgp4` 2.27(다른 구현)로 다시 계산해 비교: ISS 상승 **18:08:15 az 314°** · 최대 **18:13:30 alt 49.0° az 35°** — 사이트의 SGP4·관측자 계산과 **최대 고도 49°·방위 35°로 일치**했습니다(2026-11-30). 실제 통과 시각에 라이브 하늘을 열어 위성이 궤적 위에 찍히는 것도 확인했습니다.
- **회귀** — `test_v373.py` **23/23**(A·C·D) + 클릭 스윕 390/320/1280 **각 3/3**(220·220·252회 실클릭, 넘침 0) · `test_v372.py` 56/56 · `test_sites_links_v37.py` 48/48 · `test_alt90_v363.py` 31/31 · `test_quat_zenith_v371.py` 11/11 · `test_orientation.py` 8/8. 버전 기대값만 v3.8·release 38·patch 0·sw 2026-11-30.3 으로 맞췄습니다.
- **스크린샷**(`tools/out/`) — `v38_A_sat_sky.png`(위성+궤적) · `v38_A_sat_info.png`(위성 카드) · `v38_A_sat_panel.png`(통과 패널) · `v38_B_fov.png`(화각 가이드) · `v38_C_dday_jump.png`(D-Day 점프) · `v38_D_lab.png`(실험실) · `v38_E_board_modal.png` · `v38_E_board_from_live.png` · `v38_m_*`/`v38_d_*`(모바일 390·데스크톱 1280 8장씩).

### 7) 🔖 버전·파일
- `APP_RELEASE = '38'` + `APP_PATCH = '0'` → **「별너울 v3.8」** · `sw.js VERSION = '2026-11-30.3'` · `build.py` 가 `v3.8 (38번째)` 를 찍습니다.
- **바뀐 파일** — `app.js`(연결 훅 3곳: liveDraw·openLiveInfo·LiveSky.redraw + 버전) · `index.html`(스크립트 6개·라이브 버튼 2개·카드 2개·D-Day 패널 2곳·게시판 화면·학습관 탭) · `views.js`(mysky 화면) · `learn.js`(실험실 탭) · `styles.css`(v3.8 블록) · `sw.js` · `build.py` · `README.md` · `tools/test_v38.py`(신규) · **새 파일 8개**(`satellite.min.js`·`api/sat.js`·`data-sat.js`·`sat.js`·`fov.js`·`events.js`·`lab-sims.js`·`mysky.js`) · `assets/mysky/sample-*.jpg` 3장(AI 생성 예시, 158KB+103KB+91KB) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성).
- **남현님 확인이 필요한 것** — ①아이폰 실기기에서 위성 궤적이 실제 하늘과 겹쳐 보이는지(센서 추적과 함께) ②게시판 사진 올리기가 아이폰 사진 앱(HEIC)에서도 되는지 — HEIC는 브라우저가 못 읽으면 "사진 형식을 읽지 못했습니다"로 안내합니다(JPEG로 변환해 올리면 됩니다).

## 2026-11-30 업데이트 (37.4) — 🏕️ 관측 명소 34곳 공식 사이트 전수 점검 · 합천 황매산 링크 복구 · 수정판 「v3.74」

12:00 정기 점검 회차.

### 1) 🐞 발견 — 합천 황매산 공식 사이트 링크가 '오류 페이지'로 넘어가고 있었음
- `D.sites`의 합천 황매산은 `https://www.hc.go.kr/hwangmaesan.web` 를 가리키고 있었습니다. 그런데 이 주소는 **200 OK 를 돌려주면서 본문이 88바이트짜리 안내 한 줄** 뿐입니다.
  ```html
  <meta http-equiv="refresh" content="0;url=http://www.hc.go.kr/program/error/error.html">
  ```
  즉 **합천군 홈페이지의 오류 페이지로 즉시 넘어가** 방문자는 '황매산 군립공원' 페이지를 볼 수 없었습니다.
- 원인은 합천군 사이트 쪽입니다. 같은 도메인의 **https 응답이 도메인 전체에서 이 오류 페이지로 넘어가고**(`https://www.hc.go.kr/` 루트도 동일), **http 주소는 정상**입니다 — `http://www.hc.go.kr/hwangmaesan.web` 는 「황매산 군립공원」 페이지 35KB 를 그대로 돌려줍니다(CSS·JS 모두 상대 경로라 http 로도 온전히 뜹니다).
- 지금까지의 점검(『404·타임아웃 0건』)이 이 주소를 통과시킨 이유는 **상태 코드가 200 이었기 때문**입니다.

### 2) 🔧 고침
- `data.js` — 합천 황매산 `siteUrl` 을 `https://…` → **`http://www.hc.go.kr/hwangmaesan.web`** 로. (합천군이 https 를 고치면 그때 다시 https 로 되돌리면 됩니다.)
- `tools/test_sites_links_v37.py` — **B6 검사 신설**: 200 으로 응답해도 ①`<meta http-equiv="refresh">` 로 다른 곳으로 넘기거나 ②본문이 200바이트 미만이거나 ③`error.html`·`/error/` 를 가리키면 실패로 잡습니다. 이번 사고를 다음 회차부터 자동으로 잡아냅니다.
- `app.js` `APP_PATCH` 3 → 4, `sw.js` `VERSION` 2026-11-30.1 → **2026-11-30.2**, `index.html` 의 정적 버전 표기 v3.74.
- 명소 화면의 **「정보 최종 확인일」 2026-11-29 → 2026-11-30** — 오늘 34곳을 전수 다시 확인했으므로 날짜를 사실대로 올렸습니다.

### 3) ✅ 검증
- `tools/test_sites_links_v37.py` — **48/48 통과**(A 데이터 6 · B 접속 6 · C/D/S 렌더·넘침·오류 36). B6 로 새 주소와 옛 주소를 대조: 옛 https = `meta_refresh: true · 88 bytes`, 새 http = `ok · 3,836 bytes`.
- 실서버 실브라우저(모바일 390×844 · 데스크톱 1280×800) 14개 화면·하단 탭·더보기·지역 2단계·도감 검색/상세/사진 넘김·구름 차트·자료관 24장·명소 34카드·Bortle 필터·AI 도우미·계산기·시각 다이얼·라이브 캔버스 — **68/68 통과**, 콘솔 오류 0 · 4xx/5xx 0 · 가로 넘침 0 · 깨진 이미지 0.

---

## 2026-11-30 업데이트 (37.3) — 🧹 전 사이트 전수 점검 · 구조 조정 · 수정판 「v3.73」

남현님 요청 (2026-11-29 밤, 새벽 4시 작업 예약):
- **"내일 4시에 전체적인 구조 조정 들어간다. 모든 버튼, 다이얼, 폴더 다 눌러보고 자이로센서까지 창을 왔다갔다 해도 항상 100%인지 확인해"**
- **"내일 아침 8시 전까지 애매한 표현, 버그, 글자 겹침, 허위사실 다 잡아내고 뜯어고쳐"**

### 1) 🐞 실제 버그 — 관측지를 바꾸면 콘솔 오류 (app.js)
- **증상**: 시·도 → 시·군·구를 바꾸거나 「내 위치」·위경도 직접 입력으로 관측지를 적용하면 `ReferenceError: refreshWeekendAfterSiteChange is not defined` 가 3곳에서 발생했습니다. 오류가 나면 그 뒤 코드가 멈춰, 이번 주말 추천·가장 어두운 밤 추천이 새 관측지로 다시 계산되지 않았습니다.
- **원인**: 함수 이름이 바뀌었는데(→ `refreshPresetAfterSiteChange`) 호출부 3곳이 예전 이름 그대로였습니다.
- **고침**: `applySite()` · 위경도 적용 · 내 위치 3경로 모두 `refreshPresetAfterSiteChange()` 로. 390/320/1280px 전 화면 클릭 스윕에서 콘솔 오류 0건.

### 2) 🔢 도감 숫자 표기 통일 — 「내장 2,571종」과 「확장까지 2만 3천여 종」 (`splash.js` · `views.js` · `index.html` · `space-ui.js`)
- 사이트의 도감은 **내장 2,571종**(오프라인)과 **온라인 확장 목록 23,129종**(지연 로딩) 두 층이고, 합치면 중복을 빼고 **23,677종**입니다(화면 배지 실측과 일치).
- 그런데 같은 화면에서 `2,571종`(필터 줄)과 `23,677종`(전체 도감 제목)이 설명 없이 같이 나오고, 사이드 메뉴에는 `천체 2.3만`이 적혀 있어 어느 숫자가 무엇인지 모호했습니다.
- 모든 자리에 범위를 붙여 통일했습니다: 도입 환영 `내장 천체 2,571종, 확장 성도까지 2만 3천여 종` · 사이드 메뉴 `천체 2,571 · 별자리 88` · 도감 소개 `내장 도감 2,571종 … 확장 성도(온라인 2만 3천여 종)까지 검색` · 전체 도감 안내문 `내장 2,571종은 인터넷 없이도, 온라인 확장까지는 2만 3천여 종` · 배지 `전체 23,677종`.

### 3) 📐 사실 오류·모호한 표현 정리
| 어디 | 바뀐 내용 | 근거 |
|---|---|---|
| 가이드 1단계·박명 안내 | "여름 1시간 30분, 겨울 1시간 20분" → **여름 1시간 55분, 겨울 1시간 30분**(서울 기준) · 출발 기준 "일몰 + 1시간 30분(여름엔 2시간)" | 사이트 계산 엔진 실측: 6/21 114분 · 1/15 92분 · 11/30 93분 |
| 주말·가장 어두운 밤 카드 | "구름 예보 전" → **"구름 예보 없음"**(3곳) | '전(前)'으로 읽혀 뜻이 반대로 읽히던 표기 |
| 달 14일 표 | 캡션 **"앞으로 14일 · 매일 밤 11시 기준 달 밝기"** 추가 | 선택 시각(예: 04:05) 66%와 같은 날 23시 57%가 설명 없이 함께 보이던 문제 |
| 북두칠성 | 분류 `성좌` → **`성군`** | 본문에 이미 "큰곰자리의 일부일 뿐 별자리 자체는 아닙니다"라고 적혀 있어 표기가 모순이었음 |
| 사이트 전역 | `refreshPreset…` 등 구조 점검 | 중복 함수·중복 id 0건, CSS/이벤트 리스너 중복 0건 |

### 4) 🧭 센서 권한 — 크롬 계열 'prompt' 대응 (`enableSensor`)
- `DeviceOrientationEvent.requestPermission()` 이 `'prompt'` 를 돌려주는 브라우저(크롬 계열)에서 곧바로 "센서 권한을 허용하지 않았습니다"로 막히던 것을, `'denied'` 일 때만 실패로 처리하고 나머지는 시도하도록 바꿨습니다. 실제로 표본이 오지 않으면 2.4초 뒤 기존 안내가 뜹니다. 아이폰 사파리(허용/거부) 동작은 그대로입니다.

### 4-1) 🌐 실시간 Gaia — 콘솔에만 남던 CORS 오류 제거 (`deep.js`)
- 15등보다 어두운 별을 실시간으로 받을 때 TAP 목록 1순위였던 ESA `gea.esac.esa.int` 는 브라우저 요청에 `Access-Control-Allow-Origin` 을 주지 않아 **성공할 수 없고 콘솔에 CORS 오류만 남깁니다**(2026-11-30 확인). 목록에서 빼고 CORS 가 열린 Heidelberg TAP 만 남겼습니다. 1280px 전수 클릭에서 이 오류가 사라졌습니다.

### 4-2) 🏕️ 관측 명소 소개 문구 — 실제 카드 구성과 맞춤 (`index.html`)
- "34곳 전부 운영시간·요금·예약 방식·오산 소요 시간까지 정리"라고 적혀 있었지만, 실제로는 시설 18곳만 그 항목을 갖고 공원·산 16곳은 주차·화장실·계절 요령으로 구성돼 있었습니다. 소개 문구를 두 갈래로 나눠 정확히 적었습니다.

### 5) ✅ 검증 — `tools/test_v373.py` (신규)
- **A 문구·수치**: 2,571/23,677/52/88/34/89/30/15 실데이터 대조 · 구버전 표기 0건 · 박명 길이 값 · 달 표 캡션 · 북두칠성 분류.
- **B 전수 클릭**: 모바일 390·320, 데스크톱 1280 에서 14개 화면의 버튼·탭·칩·아코디언·셀렉트·슬라이더를 실제 클릭/조작 — 콘솔·페이지 오류 0, 가로 넘침 0, 잘림 0, 카드 머리 겹침 0.
- **C 자이로 + 창 전환 100%**: 센서 추적을 켠 채 13개 화면 × 3바퀴(39회) 왕복, 창 숨김→복귀 5회, 천정 78~96°·천저 −90° 통과(화면 전환 포함), 가로↔세로, 확대·시간 재생 유지 — 자세 유지·쿼터니언 투영·NaN 0·점프 0.
- **U 다이얼·슬라이더·접이식**: 시각 원형 다이얼 드래그·키보드(→), 방위·고도·시야 슬라이더, 학습관 단원 펼치기, 더보기 빠른 도구(우주 쿠키·AI 도우미·피드백·공유) 열림 확인 — 오류 0.
- **실행**: `python3 tools/test_v373.py`(A·C·D) · `... sweep 390|320|1280`(B) · `... ui`(U) · `... live`(E). 합계 A 9 · C 11 · D 3 · B 3×3 · U 5 · E 7 = **44항목**.
- **회귀**: `test_alt90_v363.py` 31/31 · `test_orientation.py` 8/8 · `test_quat_zenith_v371.py` 11/11 · `test_v372.py` 56/56(버전 기대값만 v3.73으로). `test_v372.py` C(지금/일몰 강조)는 실행 시각과 무관하게 재현되도록 시계를 2026-11-30 17:15 KST로 고정했습니다.

### 6) 🔖 버전·파일
- `APP_RELEASE = '37'` + `APP_PATCH = '3'` → **「별너울 v3.73」** · `sw.js VERSION = '2026-11-30.1'` · `build.py` 가 `v3.73 (37번째· 세부 3)` 를 찍습니다.
- 바뀐 파일: `app.js` · `data.js` · `index.html` · `styles.css` · `splash.js` · `views.js` · `space-ui.js` · `sw.js` · `README.md` · `tools/test_v373.py`(신규) · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성).

## 2026-11-29 업데이트 (37.2) — 🤖 AI 천문 도우미 실제 무료 AI 연결 · 라이브 자전이 며칠이고 이어짐 · 자료관·시각·학습관 다듬기 · 수정판 「v3.72」

남현님 요청 (내일 학교 선생님께 보여드리기 전, 2026-11-29 17:2x~18:5x):

- **"시간이 흐르다가 한 하루쯤 지난 시점에서 / 지구의 자전이 끊겨"**
- **"자료관에 사진 24장이라고만 써놓은거 지워"**
- 학습관 **"25 태양질량은 뭘 의미하는거야"** → 처음 봐도 알게 풀어 쓰기
- **🤖 AI 천문 도우미에 실제 무료 AI 연결**

### 1) 🤖 AI 천문 도우미 — 실제 무료 AI (`/api/ask`)

**먼저 알려야 할 사실 — GitHub Models 는 2026-07-30 에 완전 종료되었습니다.**
`https://models.github.ai/inference/chat/completions` 는 지금 **어떤 요청에도 HTTP 200 · `text/plain` · 본문 `OK` 4바이트**만 돌려줍니다(토큰 없음·엉뚱한 토큰·GET·POST 모두 동일). 이 작업 환경·**Vercel 실서버 함수 안에서의 fetch**·제3자 리더(`r.jina.ai`) 세 경로에서 똑같이 확인했습니다. 공식 문서도 같은 내용입니다(docs.github.com/en/github-models). 그래서 오늘 오전에 확인했다던 "GitHub Models AI 응답 OK"는 **이 4바이트 본문을 성공으로 읽은 것**이었습니다 — 토큰(93자)은 Vercel 에 그대로 두었지만 그 토큰으로는 답이 오지 않습니다.

그래서 답을 실제로 주는 무료 AI 로 바꿨습니다.

| 순서 | 제공자 | 조건 | 비고 |
|---|---|---|---|
| 1 | **Pollinations** `text.pollinations.ai/openai` | **키·비용 없음** | 한국어 답변 실측. IP당 약 45초에 1회 무료 |
| 2 | GitHub Models | `GITHUB_MODELS_TOKEN` 이 있을 때 | 지금은 `OK` 만 와서 실패. **서비스가 되살아나면 자동으로 다시 씀** |
| 3 | 내장 천문 도우미 | 언제나 | 위가 모두 실패하면 즉시 |

- `api/ask.js` — 질문 **400자**·관측 컨텍스트 **1200자** 로 잘라 보내고, **방문자 IP + 한국 날짜마다 15회**(429). 빈 답변·일시 오류는 **한 번 더 시도**, `busy`(무료 한도)는 곧바로 다음 제공자로. 실패하면 **쓴 횟수를 돌려줍니다**. 함수 상한 30초(`vercel.json`).
- `space-ui.js` — 질문을 보내면 **브라우저 직접 호출 → `/api/ask` → 내장 도우미** 순서로 내려갑니다(아래 표). 답변 아래에 `🤖 AI 답변 · 오늘 14회 남음`, 폴백이면 한 줄 안내. 배지는 `별너울 AI` / `기본 도우미` / `오늘 한도 초과`. ⚙️에 직접 넣은 Gemini·OpenAI 키는 예전처럼 그대로 우선합니다.
- AI 답변·안내 줄이 말풍선 옆 좁은 칸에 끼지 않도록 봇 메시지를 세로로 쌓았습니다(`.ai-msg.bot`).

**누가 물어도 서로 기다리지 않게 — 브라우저가 먼저 직접 부릅니다(2026-11-29 추가).**
`Vercel 서버 IP 하나`로 Pollinations 무료 한도(약 45초에 1회)를 나눠 쓰면 여러 사람이 동시에 물을 때 줄을 서게 됩니다. 그래서 순서를 이렇게 바꿨습니다.

| 순서 | 경로 | 언제 |
|---|---|---|
| ① | **방문자 브라우저 → `text.pollinations.ai/openai` 직접** | 기본. 방문자 IP마다 자기 한도를 씁니다(CORS 허용 실측: 실브라우저 200·한국어 답변, 콘솔 오류 0) |
| ② | `/api/ask` | ①이 CORS·한도(402)·시간 초과로 막히면 서버가 대신 |
| ③ | 내장 천문 도우미 | ①② 모두 실패하면 즉시(안내 한 줄과 함께) |

- **이 기기 일일 15회 카운터** — `localStorage('ob.ai.usage')` 에 KST 날짜와 횟수를 함께 저장합니다. 브라우저 직접 호출로 답을 받아도 서버를 거치지 않으므로, 화면의 `🤖 AI 답변 · 오늘 14회 남음` 은 이 카운터를 씁니다. 15회를 다 쓰면 호출 없이 내장 도우미가 답하고 한도 안내를 띄웁니다(서버의 IP별 15회 제한은 그대로 이중으로 남아 있습니다).
- 서버와 같은 지시문(`AI_SYSTEM`)을 브라우저에도 두어, 직접 호출과 `/api/ask` 답변의 말투·규칙이 같습니다.

### 1-1) 🤖 AI 도우미 화면 다듬기 (같은 날 추가 요청)
- **예시 질문 버튼 4개(오늘 밤 뭐 보지? · M42 찾는 법 · 달 상태 · 유성우) 삭제** — `.ai-suggest`/`#aiSuggest` 마크업·CSS·클릭 처리를 모두 걷어냈습니다.
- 입력 칸 안내 문구: `천문 질문을 적어 주세요 (예: 토성이 지금 어디 있어?)` → **`천문 질문을 적어 주세요`**.
- **입력 칸과 「보내기」 버튼을 같은 44px 높이로 정렬** — `box-sizing: border-box`, `line-height: 21px`, 위아래 패딩 10.5px 로 한 줄일 때 글자와 버튼의 위·아래가 정확히 맞습니다(390px 실측: 둘 다 top 786 · height 44 · bottom 830). 여러 줄이면 입력 칸만 최대 120px까지 늘어나고 버튼은 아래에 붙습니다.
- 머리글 안내가 좁은 폰에서 `답합니/다`처럼 끊기지 않게 `word-break: keep-all`.

### 2) 라이브 뷰 시간 연속 재생 — 일출·날짜에서 끊기던 자전 (`app.js`)

- **원인**: `playStep()` 이 `nightWindow()`(일몰~일출) 안의 `tmFrac` 을 `0~1` 로 자르고, `tmFrac >= 0.999`(일출)에서 `stopPlay()` 했습니다. 하루가 지나기 전에 재생이 멈춘 것처럼 보였습니다.
- **고침**: 라이브 뷰에서 시작한 재생은 **`state.simJd += (speedMin × dt) / 1440`** 으로 날짜를 그대로 흘려보냅니다. 일출도 자정도 넘어 **며칠이고 지구가 계속 자전**합니다(`playFree`). 재생 중 스크롤로 잠깐 화면을 벗어나도 같은 방식으로 이어집니다.
- **시작점**: 라이브 뷰에서는 `state.simJd == null` 일 때 **지금(선택 시각)부터** 바로 이어서 흐릅니다. (전천 지도·히어로의 밤하늘 타임랩스는 예전처럼 그 밤 일몰에서 시작하고 일출에 멈춥니다 — 그 화면의 뜻이 '한 밤'이기 때문입니다.)
- **날짜 라벨**: `jdToKstDateStr(jd)` 를 새로 두어, 며칠이 지나도 상단 요약(`12월 3일 (목) 08:51 (타임랩스)`)·시간 카드 날짜 칸·카드 머리글이 **simJd 의 실제 KST 날짜**를 가리킵니다.
- `syncLiveTimeCard`·`paintPlayClocks` 가 재생 중에도 날짜·시각 칸을 함께 갱신합니다.

### 3) 하늘 시각 카드 — `지금` 을 고르면 `일몰` 도 같이 켜지던 것
`syncLiveTimeCard()` 에서 `지금` 상태(`!sim && dateStr === today && !timeStr`)일 때는 **`지금` 버튼만** `is-active` 가 되고, 현재 시각이 일몰과 5분 안이어도 `일몰`·시간 프리셋은 강조되지 않습니다(`isNow` 면 다른 칩은 모두 끔). `일몰` 을 직접 고르면 `일몰` 만 켜집니다.

### 4) 자료관 — `24장` 부분 장수 표기 삭제 (`space-ui.js`)
- `#saCount`: `24장 · 눌러서 사진과 설명 보기` → **`눌러서 큰 사진과 설명 보기`**(기관 필터 중이면 `고른 기관의 사진만 보는 중 · …`).
- `#saMoreNote`: `지금까지 N장 · 24장 더 있습니다` → **`사진이 더 있습니다 — 사진 더 보기를 눌러 이어서 보기`**, 다 보면 `모든 사진을 보았습니다`. 화면 어디에도 `N장` 숫자가 남지 않습니다(사진 카드 24장은 그대로).

### 5) 학습관 — `25 태양질량` → `태양 질량의 25배(25 M☉)` (`learn.js` · `learn-figs.js`)
- 표 제목: **`태양 질량의 25배(25 M☉)인 별의 연소 단계`**
- 본문: **`…태양 질량의 25배(25 M☉)인 별에서는 수소 700만 년…`**
- 그림 제목·설명도 같은 표기로 바꾸고, 길어진 제목이 그림 폭(320)을 넘지 않게 글자 크기를 8.3 으로 맞췄습니다(실측 폭 215.5px).

### 6) ✅ 검증 — `tools/test_v372.py` (신규)
로컬 `python3 tools/test_v372.py` **56/56** · 실서버 `--live` **69/69**(Vercel·GitHub Pages 포함).

| 묶음 | 검사 내용 | 결과 |
|---|---|---|
| A (15) | `/api/ask` — 1순위 Pollinations 200 · 규격(모델·max_tokens·temperature·[사이트 데이터]) · 질문 400자 · 컨텍스트 1200자 · GET 405 · 무료 한도 402→`busy` · 종료된 GitHub `OK`→`empty-answer` · GitHub 복구 시 자동 사용 · 토큰 없으면 건너뜀 · IP 15회→16번째 429 · 실패 시 횟수 반환 · 잘못된 JSON 400 · 빈 답변 503 | 15/15 |
| B (9) | 라이브 재생 — 지금부터 시작 · 30분/초에 36분/1.2초 · 일출 넘어도 계속 · +1일·+3일 계속 · 날짜 라벨 = simJd KST 날짜 · 시각 칸 일치 · 캔버스 계속 갱신 · 멈춤 고정 | 9/9 |
| C (3) | 일몰과 현재 시각이 5분 안인 위치를 찾아 재현 — `지금` 만 켜짐 · `일몰` 동시 강조 0 · `일몰` 고르면 `일몰` 만 | 3/3 |
| D (4) | 자료관 — `N장` 0건 · 안내 문구 · 사진 카드 24장 그대로 | 4/4 |
| E (4) | 학습관 — 표 제목 · 본문 · `25 태양질량` 0건 · 그림 제목 폭 | 4/4 |
| F (14) | AI 모달 — 직접·서버 모두 실패 시 내장 폴백 · 직접 호출 시도 확인 · 서버 429 안내·배지 · **브라우저 직접 200 → AI 답변·「오늘 N회 남음」·배지** · 기기 카운터 +1 · 직접 호출 본문(질문 400자·컨텍스트 1200자) · 직접 실패 → `/api/ask` 폴백 · 기기 한도 15회면 호출 없이 내장 · 예시 질문 버튼 0개 · 안내 문구 · 44px 정렬 | 14/14 |
| G (6) | 버전 — APP_RELEASE 37 / PATCH 2 · sw 2026-11-29.12 · v3.72 네 판 · README (37.2) · api 규격 | 6/6 |
| H·I (13) | 실서버 — Vercel `/api/ask` GET 405 · **POST 200 실제 AI 답변**(`provider: pollinations`) · 컨텍스트 반영 · 두 사이트 v3.72 · **실브라우저 → Pollinations 직접 호출 CORS 200·한국어 답변·오류 0** · Vercel 페이지에서 직접 호출 AI 답변 표시 · Pages 는 `/api/ask` 404 · 콘솔 오류 0 | 13/13 |
| J (1) | 로컬 콘솔·페이지 오류 0건 | 1/1 |

- **GitHub Pages·단일 파일판도 브라우저 직접 호출로 실제 AI 답변** (실측): `https://lucasorange0302.github.io/byeolbam/` 와 `별너울지도.html` 에서 각각 "지금은 안드로메다은하(M31)를 추천해요…" · 배지 `별너울 AI` · `오늘 14회 남음` · 콘솔 오류 0 — 서버 함수가 없는 곳에서도 AI 가 답합니다(스크린샷 `v372-ai-pages.png` · `v372-ai-singlefile.png`).
- 스크린샷: `tools/out/v372-ai-live-mobile.png` · `v372-ai-live-desktop.png`(실서버에서 실제 AI 답변) · `v372-ai-form-390.png`(입력 칸·보내기 44px 정렬) · `v372-ai-direct-cors.png`(직접 호출) · `v372-ai-pages.png` · `v372-ai-singlefile.png` · `v372-archive-note.png` · `v372-live-mobile.png` · `v372-archive-desktop.png` · `v372-archive-more-desktop.png`
- **회귀**: `test_alt90_v363.py` **31/31** · `test_roll.py` **ALL OK** · `test_orientation.py` **8/8** · `test_quat_zenith_v371.py` 11/11. 버전 표기 기대값(`v3.71`→`v3.72`, 캐시 `.11`→`.12`)만 맞췄습니다.
- `test_live_motion.py` 의 **I(천정 최고 각도)** 는 v3.71 에서 **의도적으로 바뀐 동작**(천정을 지나면 방위가 180° 뒤집힘) 때문에 예전 기대값 그대로면 실패합니다. 나머지 8개(A~H)는 통과합니다.

### 7) 🔖 버전·파일
- `APP_RELEASE = '37'` + `APP_PATCH = '2'` → **「별너울 v3.72」** · `sw.js VERSION = '2026-11-29.12'` · `build.py` 가 `v3.72 (37번째· 세부 2)` 를 찍습니다.
- 바뀐 파일: `api/ask.js`(신규) · `space-ui.js`(직접 호출·기기 카운터·예시 질문 제거) · `app.js` · `learn.js` · `learn-figs.js` · `styles.css` · `vercel.json` · `sw.js` · `index.html`(표기) · `README.md` · `tools/test_v372.py`(신규) · `tools/shot_ai_v372.py`(신규) · `mobile.html`/`desktop.html`/`별너울지도.html`/`별밤지도.html`(재생성).

## 2026-11-29 업데이트 (37.1) — 🧭 스텔라리움식 3D 쿼터니언 직접 투영 · 천정·천저에서 빙빙 돌던 화면 해결 · 수정판 「v3.71」

남현님 제보 (iPhone 실기기 · v3.63): **"천정이랑 천저랑 / 계속 빙빙돌아 / 스텔라리우처럼 / 자연스럽게 안돼? / 내가 90도를 닿지도 못하게 화면이 돌아가"**

라이브 하늘의 화면 기준틀을 **(방위·고도·롤) 오일러로 되돌렸다가 다시 만드는 방식 → 기기 자세(3D 쿼터니언)에서 직접 만드는 방식**으로 바꿨습니다. 천정·천저에 짐벌락 특이점이 없어져 화면이 돌지 않고, 90°를 지나 반대편으로 자연스럽게 넘어갑니다.

### 1) 원인 — 두 가지가 겹쳐 있었습니다
- **오일러 왕복** — `live.sensor === true` 인데도 `liveDraw()` 가 `live.az·live.alt·live.roll` (쿼터니언을 오일러로 푼 값)로 `camBasis()` 를 만들어 그렸습니다. 시선이 수직에 가까워지면 방위가 정의되지 않고(수평 성분 0), 90°를 살짝 넘으면 수평 성분의 부호가 뒤집혀 방위가 180° 튑니다.
- **극점 고정(`POLE_KEEP = 85`)** — `|rawAlt| > 85°` 가 되면 `track.q = setCamAzAlt(track.q, track.az, rawAlt)` 로 자이로 자세를 **오일러 값으로 덮어썼습니다.** v3.7 에서 "천정을 넘을 때 방위가 180° 뒤집히는 것"을 막으려고 넣은 장치인데, 그 덮어쓰기 자체가 85°를 지나는 순간 화면을 돌려 버렸습니다 — 남현님이 90°에 닿기 전에 화면이 도는 직접 원인입니다.

### 2) 고침 — `quatBasis()` · `liveBasis()` (`app.js`)
센서 추적 중이고 자세(q)가 준비됐으면 오일러를 거치지 않고 q 에서 세 벡터를 바로 뽑습니다.

| 벡터 | 식 |
|---|---|
| `fwd` (시선) | `Q.rot(q, [0, 0, −1])` — 기기 후면 카메라 축. `camDir(q)` 와 같은 축 |
| 화면 위 | `Q.rot(q, [sin S, cos S, 0])` — `S = screenAngleDeg()` (세로 0° → 기기 +Y) |
| `up` | '화면 위' 에서 `fwd` 성분을 뺀 단위벡터 |
| `right` | `fwd × up` |

- **특이점이 없습니다** — 기기 Y축은 카메라 축(−Z)과 언제나 수직이라 `up` 이 0 으로 줄어드는 자리가 없습니다. 천정·천저는 물론 그 너머도 그대로 이어집니다.
- **기존 화면과 100% 일치** — `camDir(q)` 로 방위·고도를, `rollFromQuat(q, az, alt)` 로 롤을 읽으면 `camBasis(az, alt, roll)` 과 같은 `up`·`right` 가 나옵니다(`right = fwd × up` 는 모든 롤에서 `camBasis` 의 right 와 같습니다). 실측: 고도 0·20·40·60·78° 에서 fwd·right·up 오차 **0.0000°**, 25° 기울였을 때 화면 위가 기기 위와 일치(오차 **0.00°** — 기존 0.80°).
- `liveProjector()` 가 `liveBasis()` 를 씁니다 — **지평선·격자·별·은하수·터치 히트·조준 유도**가 모두 같은 기준틀을 씁니다. 시야 중앙 좌표(`liveCenterAltAz()`)도 자세에서 읽어, 깊게 확대해도 확장 성도 타일이 그림과 어긋나지 않습니다.
- **`POLE_KEEP` 제거** — `trackCorrect()` 의 극점 덮어쓰기·경계 고정 블록을 지웠습니다(`track.pinned` 는 늘 false). 자이로 적분 자세를 그대로 씁니다.
- **극점 통과 시 방위 칩** — 고도 78° 위에서 60° 넘는 방위 변화는 손떨림이 아니라 극점을 넘은 것이므로 저역통과·속도 제한을 건너뛰고 그 프레임에 실제 방위로 맞춥니다. 하늘은 자세에서 직접 그리므로 화면은 그대로이고 칩·타일 좌표만 정확해집니다(예전에는 300°/s 로 180°를 쫓아가며 화면이 빨려 들어갔습니다).
- **센서→수동 인계** — 센서를 끌 때 시선·롤을 자세(q)에서 정확히 한 번 읽어 넘깁니다. 수동은 `camBasis(live.az, live.alt, live.roll)` 이므로 그 직전 그림과 같고(실측 인계 오차 **0.00°**), `easeRollOut` 이 0.7초에 걸쳐 수평으로 돌려놓습니다.

### 3) ✅ 검증 — `tools/test_quat_zenith_v371.py` 로컬 11/11
| # | 검사 | 결과 |
|---|---|---|
| A1 | 0°~78° — 쿼터니언 기준틀 = 기존 오일러 기준틀 | fwd·right·up 오차 **0.0000°** (5개 고도) |
| A2 | 25° 기울이기 — 화면 위가 기기 위와 일치 · 시선 고정 | up 오차 **0.000°** · 시선 이동 **0.000°** |
| B1 | 센서 0°→85°→90°→반대편 80° — fwd 프레임당 1:1 | 프레임당 **1.000° 고정**(최소=최대) · 역전 **0** · 1.6° 넘는 점프 **0** · 기준틀 직교 오차 0 |
| B2 | 90°를 지나쳐도 갇히지 않음 | 반대편 **80.03°** · 방위 **300°**(180° 뒤) 도달 · 극점 고정 0회 |
| C1 | 천정(+90°)에서 수직축 360° | 시선 천정 고정(흔들림 **0.000°**) · right/up **1.000°/프레임** · 역전 0 · 누적 **360.0°** |
| D1 | 천저(−90°)에서 수직축 360° | 같은 조건 통과 |
| E1 | 가로↔세로(`screenAngleDeg`) 전환 | 시선 고정 **0.00°** · 화면 위만 **90°** · 하늘 점이 화면에서 **90°** 회전 · 반경 유지(오차 0%) · 복귀 정확 |
| F1 | 센서→수동 인계 | 시선·화면 위·오른쪽 모두 **0.00°** 점프 |
| F2 | 천정(88°)에서 센서 끄기 | **0.00°** |
| F3 | 수동 복귀 · ±90° | 롤 0.7초 수평 복귀 · `fwd=(0,0,±1)` · 직교·NaN 없음 |
| G1 | 콘솔·페이지 오류 | **0건** |

- **회귀**: `test_alt90_v363.py` **31/31**(프레임 비용 p50 **4.5ms**·p90 8.7ms 그대로) · `test_sites_links_v37.py` **47/47** · `test_roll.py` **ALL OK** · `test_orientation.py` **8/8**. 버전 표기 기대값(`v3.7`→`v3.71`, 캐시 `.10`→`.11`)만 맞췄습니다.
- 스크린샷: `tools/out/quat-v371-zenith-strip.png`(80° → 89° → 90° → 반대편 80° 네 장 이어붙임) · `quat-v371-080-before.png` · `quat-v371-089-nearpole.png` · `quat-v371-090-zenith.png` · `quat-v371-080-after.png` — 천정 표식과 격자·별자리(카시오페이아·안드로메다·페르세우스·페가수스)가 이어지고, 네 번째 장은 화면 위가 뒤로 넘어간 실제 기울기를 그대로 보여 줍니다.

### 4) 🔖 버전·파일
- `APP_RELEASE = '37'` + `APP_PATCH = '1'` → **「별너울 v3.71」** · `sw.js VERSION = '2026-11-29.11'` · `build.py` 가 `v3.71 (37번째· 세부 1)` 을 찍습니다.
- 바뀐 파일: `app.js`(quatBasis·liveBasis·liveCenterAltAz·POLE_KEEP 제거·극점 통과·센서→수동 인계·검증 훅) · `sw.js` · `index.html`(표기) · `README.md` · `tools/test_quat_zenith_v371.py`(신규) · `tools/shot_quat_zenith_v371.py`(신규) · `mobile.html`/`desktop.html`/`별너울지도.html`/`별밤지도.html`(재생성).

## 2026-11-29 업데이트 (37) — 🌐 관측 명소 34곳 공식 사이트 연결 · 카드마다 🌐 공식 사이트 / 📅 예약·안내 · 🗺️ 지도 버튼 · 수정판 「v3.7」

남현님 요청: **"그 별 관측 명소 있잖아 / 그것들에 / 사이트를 달아두는건 어때"**

전국 관측 명소 카드 34장 각각에 **공식 홈페이지(또는 지자체·공원 공식 안내 페이지) 링크**와 **카카오맵 좌표 지도 링크**를 달았습니다. 34곳 모두 링크가 있고, 그중 11곳은 예약·관람 안내 성격의 페이지라 **📅 예약·안내** 로 표시합니다. 모든 주소는 2026-11-29 에 실제 접속해 확인했습니다.

### 1) `data.js` — 명소마다 `siteUrl` · `siteKind`
- 34곳 전부 `siteUrl`(공식 URL) + `siteKind`(`site` = 공식 사이트 / `book` = 예약·안내) 를 가집니다. 카드 렌더링은 이 두 값만 읽습니다.
- 독립 홈페이지가 없는 자연 포인트(고개·해변·오름 등)는 **그 시·군·공원의 공식 문화관광 안내 페이지**로 연결했습니다. 예: 성삼재·향적봉 → 국립공원공단 탐방코스 안내, 용눈이오름·1100고지·산방산 → 비짓제주(제주관광공사), 육백마지기 → 평창문화관광, 매봉산 → 태백관광.
- 지도는 이름·좌표로 바로 열리는 카카오맵 링크(`https://map.kakao.com/link/map/이름,위도,경도`)를 씁니다.

| # | 명소 | 성격 | 주소 |
|---|---|---|---|
| 1 | 양평 중미산천문대 | 📅 예약 | http://www.astrocafe.co.kr/ |
| 2 | 가평 연인산 도립공원 | 🌐 공식 | https://www.gptour.go.kr/tour/tour_view.jsp?menu=tour&paramidx=TL0000152 |
| 3 | 강화 마니산 | 🌐 공식 | https://www.ganghwa.go.kr/manisan/ |
| 4 | 화성 남양만 일대 | 🌐 공식 | https://tour.hscity.go.kr/NEW/1tour/nature11.jsp |
| 5 | 강릉 안반데기 | 🌐 공식 | https://bf.gn.go.kr/home/kor/M118973891/tourist/place/edit.do?act=detail&idx=cb00d1a0008a85e71a41b8741facbffe9a9f5c62813e8b4bc5862df47e48bb93 |
| 6 | 화천 조경철천문대 | 📅 예약 | http://www.apollostar.kr/main.php |
| 7 | 태백 매봉산 바람의 언덕 | 🌐 공식 | https://tour.taebaek.go.kr/tour/together/promotion?articleSeq=41931 |
| 8 | 평창 육백마지기 | 🌐 공식 | https://tour.pc.go.kr/Home/H20000/H20200/placeDetail?place_no=231&place_type=12 |
| 9 | 영양 반딧불이천문대 | 📅 예약 | https://www.yyg.go.kr/np/observatory |
| 10 | 합천 황매산 | 🌐 공식 | https://www.hc.go.kr/hwangmaesan.web |
| 11 | 경주 보문호·첨성대 | 🌐 공식 | https://www.gyeongju.go.kr/tour/page.do?cmd=2&con_uid=156&mnu_uid=4715 |
| 12 | 지리산 성삼재 | 🌐 공식 | https://www.knps.or.kr/front/portal/visit/visitCourseGuide.do?parkId=120100&vcursId=120100V016 |
| 13 | 무주 덕유산 향적봉 | 🌐 공식 | https://www.knps.or.kr/front/portal/visit/visitCourseGuide.do?parkId=120800&vcursId=120800V003 |
| 14 | 신안 증도·천사대교 | 🌐 공식 | https://www.shinan.go.kr/home/tour/theme_tour/healing/healing_01 |
| 15 | 단양 소백산 | 🌐 공식 | https://danyang.go.kr/sobaeksan/669 |
| 16 | 서산 간월도 | 🌐 공식 | https://www.seosan.go.kr/tour/guideView.do?guidanceNo=133&key=6202&langSe=KOR&lclas=TRRSRT&sclas=BEACH |
| 17 | 제천 옥순봉·청풍호 | 🌐 공식 | https://tour.jecheon.go.kr/tour/base/tour/contents/view?clturCntntsNo=14&menuLevel=3&menuNo=52&siteId=base |
| 18 | 제주 1100고지 휴게소 | 🌐 공식 | https://www.visitjeju.net/kr/detail/view?contentsid=CNTS_000000000021772 |
| 19 | 서귀포 산방산·사계해안 | 🌐 공식 | https://www.visitjeju.net/kr/detail/view?contentsid=CONT_000000000500285 |
| 20 | 구좌 용눈이오름 | 🌐 공식 | https://www.visitjeju.net/kr/detail/view?contentsid=CONT_000000000500466 |
| 21 | 국립과천과학관 천문대 | 📅 예약 | https://www.sciencecenter.go.kr/gnsm/exhibit/observatory |
| 22 | 안성맞춤천문과학관 | 📅 예약 | https://www.anseong.go.kr/tourPortal/astro/contents.do?mId=0203000000 |
| 23 | 영월 별마로천문대 | 📅 예약 | https://www.ywfmc.or.kr/home.do |
| 24 | 양구 국토정중앙천문대 | 📅 예약 | https://www.ygtour.kr/HotPlace/P70000/html |
| 25 | 대전시민천문대 | 🌐 공식 | https://djstar.kr/ |
| 26 | 서산 류방택천문기상과학관 | 🌐 공식 | https://www.seosan.go.kr/public/contents.do?key=840 |
| 27 | 충주 고구려천문과학관 | 📅 예약 | http://www.gogostar.kr/ |
| 28 | 무주반디별천문과학관 | 🌐 공식 | https://tour.muju.go.kr/star/index.do |
| 29 | 정남진천문과학관 (장흥) | 🌐 공식 | https://jares.jangheung.go.kr/star |
| 30 | 영천 보현산천문과학관 | 📅 예약 | https://www.yc.go.kr/toursub/starsm/main.do |
| 31 | 김해천문대 | 📅 예약 | https://astro.ghct.or.kr/home/main |
| 32 | 부산시민천문대 (금련산) | 🌐 공식 | https://www.busan.go.kr/youth/index |
| 33 | 제주별빛누리공원 | 🌐 공식 | https://www.jejusi.go.kr/star/main.do |
| 34 | 서귀포천문과학문화관 | 📅 예약 | https://eticket.seogwipo.go.kr/contents?bmcode=sky |

### 2) `app.js` · `styles.css` — 카드 하단 링크 영역
- `renderSites()` 가 카드 맨 아래에 `.site-links` 를 그립니다 — **🌐 공식 사이트**(또는 **📅 예약·안내**) + **🗺️ 지도**, 둘 다 `target="_blank" rel="noopener noreferrer"`, `title` 에 명소 이름을 넣어 새 탭에서 열립니다.
- 버튼은 최소 높이 34px(손가락), 카드 폭을 넘으면 다음 줄로 접히고(`flex-wrap`), 넘칠 때는 말줄임(`text-overflow: ellipsis`)로 잘립니다. 320px 에서도 두 버튼이 한 줄에 들어갑니다(공식 99px · 지도 74px).
- 레드라이트 모드에서는 공식 버튼이 적갈색 면 + `#ffb08a` 글자, 지도 버튼은 `--text` 로 바뀌어 카드와 대비를 유지합니다.
- 명소 섹션 안내 문구도 「카드 아래 🌐 공식 사이트 / 📅 예약·안내 와 🗺️ 지도 버튼으로 바로 이동합니다」로, 확인일은 2026-11-29 로 고쳤습니다.

### 3) ✅ 검증 — `tools/test_sites_links_v37.py` 로컬 47/47
- **A** 34곳 전부 `siteUrl` 보유·중복 0·http(s) 절대 주소·`siteKind` 값 검사.
- **B** 주소 전수 접속 — **직접 HTTP 200 30곳**, 나머지 4곳(영양군청·영천시 보현산·김해천문대·부산 금련산수련원)은 이 실행 환경(해외 데이터센터 회선)에서 TCP 가 막혀 **원격 Chromium 브라우저로 직접 열어 정상 로드·페이지 제목까지 확인**했습니다(근거를 테스트 안에 기록). 404·500·DNS 실패 0건.
- **C/D** 카드 34장 × 링크 2개, `target/rel` 규격, `data.js` 순서와 주소 일치, 지도 링크에 이름·좌표 포함.
- **E** 320·390·1280px 문서·카드·링크 가로 넘침 **0px**, 버튼 폭이 카드 안에 들어옴.
- **F** 레드라이트에서 링크가 적색 계열로 바뀌고 카드와 대비 유지(Δ190)·넘침 0.
- **G** 데스크톱판·단일 파일판(`별너울지도.html`) 카드 34장 링크 렌더·넘침 0.
- **H** 모바일 320·390, 데스크톱, 단일 파일판 **콘솔·페이지 오류 0건**.
- 스크린샷: `tools/out/sites-v37-mobile-390.png` · `sites-v37-mobile-390-card2.png` · `sites-v37-mobile-320.png` · `sites-v37-desktop-view.png` · `sites-v37-desktop-1280.png` · `sites-v37-red-m390.png` · `sites-v37-red-m320.png`.
- **회귀**: `test_alt90_v363.py` **31/31** · `test_center_star_v362.py` **11/11** · `test_deep_fade_v361.py` **17/17** · `test_learn_qna_v36.py` **59/59** · `test_gaia_v35.py` **8/8** — 로직 검사는 그대로 두고 버전 표기 기대값(`v3.63`→`v3.7`, release 36→37, 캐시 `.09`→`.10`)만 맞췄습니다.

### 4) 🔖 버전·파일
- `APP_RELEASE = '37'` + `APP_PATCH = '0'` → 더보기·공유 카드 **「별너울 v3.7」** · `sw.js VERSION = '2026-11-29.10'` · `build.py` 가 `v3.7 (37번째)` 를 찍습니다.
- 바뀐 파일: `data.js`(34곳 siteUrl/siteKind) · `app.js`(카드 링크·`siteMapUrl`·버전) · `styles.css`(site-links·레드라이트) · `index.html`(섹션 안내 문구·확인일·표기) · `sw.js` · `README.md` · `tools/test_sites_links_v37.py`(신규) · `mobile.html`/`desktop.html`/`별너울지도.html`/`별밤지도.html`(재생성).

## 2026-11-29 업데이트 (36.3) — 🌐 라이브 뷰 고도 ±90° 완전 해제 · 걸림 없는 전환 · 프레임 균일성 · 시간 연속 흐름 · 수정판 「v3.63」

남현님 요청: **"하늘이랑 바닥을 90도 각도까지 회전시키자 / 제한 없애는 대신 / 오류 없고 매끄럽게"** · **"라이브 뷰 각도 전환이 조금이라도 걸리지 않게"** · **"매끈하게 미세 조정까지 해줘"** · **"지금 프레임이 조금씩 끊기는 단위가 있어"** · **"라이브 뷰에서 시간 연속 흐름 / 재생버튼"**

라이브 하늘의 시선 고도를 **−85°·+89° → −90°·+90°** 로 완전히 열고, 그 극점(천정·천저)에서 방위·롤이 튀거나 화면이 홱 도는 문제를 막은 배포입니다. 같은 작업에서 프레임이 끊기던 원인(별 좌표 재계산·매 프레임 배열 생성·측정/문자열 반복·DOM 쓰기)을 프로파일로 찾아 고쳤고, `🕒 시간 카드` 안에 **시간 연속 흐름 재생/일시정지 · 배속**을 붙였습니다.

### 1) 고도 한계를 ±90°로 (`app.js` · `index.html`)
- `ALT_MIN = -90, ALT_MAX = 90` (예전 −85 / +89). 고도 슬라이더 `min="-90" max="90"`, `⚙ 조작`의 **천정** 버튼도 정확히 `+90°`.
- 그리기 한계 `UNDER = -90`, 격자 세로선도 **천저(−90°)에서 천정(+90°)까지** 2° 간격으로 이어집니다.
- **천정·천저 표식** — `✛ 천정 90°` / `✛ 천저 -90°` 를 그 자리가 화면 안에 들어올 때만 그립니다(격자 세로선이 한 점으로 모이는 자리를 눈으로 확인).
- `camBasis` 의 87.4° 기준틀 전환은 v3.6 에서 이미 없앴습니다 — 고도를 0→90°로 올려도 `up`·`right` 벡터가 프레임당 1°씩만 움직입니다(실측 최대 1.00°).

### 2) 극점에서 생기던 문제를 막음
- **`camDir(q, fallbackAz)`** — 시선이 수직에 가까워지면(수평 성분 < 1e-4) `atan2` 가 float 잡음만 남겨 방위가 0~360°로 튀었습니다. 이제 그 자리에서는 **마지막 방위를 유지**합니다. 천정에서 방위를 120°→300°로 돌려도 시선은 같은 한 점(오차 1.2e-16)입니다.
- **`setCamAlt`** — 두 방향이 같을 때 180° 돌리던 분기를 고쳤습니다(천정에서 하늘이 뒤집히던 원인). 정반대(천정↔천저)일 때만 시선에 수직인 축으로 180° 돕니다.
- **천정을 넘길 때의 180° 뒤집힘** — 고도 한계를 90°로 열자, 폰을 살짝 더 젖히면 `asin` 이 90°에서 막혀 회전이 **반대편 방위(az+180°)** 로 넘어갔습니다(이전 −85/89 한계에서는 닿지 않던 자리). 그 상태로 화면이 최대 300°/s로 180°를 쫓아가 하늘이 홱 돌아 보였습니다.
  → **극점 5° 안(`POLE_KEEP = 85`)** 에서는 자이로의 방위 적분 대신 **'지금 보는 방위 + 기기의 고도'** 로 자세를 다시 세웁니다. 그리고 극점 1° 안에서는 중력(고도) 보정도 쉬고, 화면 방위는 0.5° 안에서 고정됩니다. 실측: 80°→90°→80° 왕복에서 방위·화면축 변화 **0.00°**, −80°→−90°→−80° 도 **0.00°**.
- 한계: 천정을 **완전히 넘겨** 반대편으로 내려오는 동작은 방위를 유지합니다(화면이 돌지 않는 대신, 넘어간 뒤에는 `🎯 방향 맞추기` 로 다시 맞춰 주세요).
  → **v3.71 에서 해결** — 화면을 기기 자세(3D 쿼터니언)에서 직접 그리게 바꿔 극점 고정(`POLE_KEEP`)을 없앴습니다. 지금은 천정을 지나 반대편으로 자연스럽게 넘어가고 방위도 실제 값으로 바뀝니다(위 37.1 항목).

### 3) 매끄러움 — 데드존 계단·걸림 제거
- **부드러운 데드존(`softGate`)** — 예전에는 |오차| < tol 이면 0, 넘으면 오차 전체를 넘겨서 느린 이동에서 "툭툭" 계단이 생겼습니다. 이제 0~tol 구간에서 이득을 smoothstep 으로 키웁니다(0에서 기울기도 0, tol 이상은 1:1 그대로 — 지연 없음).
- **`polarGain` 60°→80° smoothstep** — 나침반·롤 보정을 60°부터 부드럽게 줄여 **80° 위에서는 완전히 0**(자이로 적분 자세만 사용). 예전에는 68°→84° 선형이라 80°에서도 25%가 남아 자이로를 잡아당겼습니다. 실측: 고도 85°에서 나침반이 20° 틀려도 화면 방위 이동 **0.00°**(고도 30° 대조군은 7.57° — 보정 살아 있음).
- **미세 이동** — 0.3°/s 방위 이동에서 프레임당 최대 **0.005°**, 반대로 되돌아간 프레임 0, 전체 이동 −0.995°(기대 −0.995°)로 그대로 따라갑니다. 0.1°/s 도 0.004°/프레임으로 끊김 없이 반영.
- **`liveTick` 종료 임계 0.12° → 0.02°** — 버튼 이동이 끝날 때 목표에 정확히 붙습니다.
- **방위 경계 0°/360°** — 355↔5°(0.25° 간격), 359.5↔0.5°(0.05° 간격) 왕복에서 프레임당 변화가 이동량과 같습니다(점프 없음).

### 4) 프레임이 끊기던 원인 제거 (프로파일 실측)
CDP CPU 프로파일로 라이브 뷰 한 프레임(390×844·DPR2·fov 70)을 재 보니 `equatorialToHorizontal` 1.22ms · `clipLine` 0.63ms · `project` 0.63ms · `measureText`+`fillText` 0.77ms · 은하수 `paintLive` 1.48ms · GC 1.8ms 였습니다.
- **항성 좌표 커널** — 별마다 gmst/lst(mod 2회)+sin·cos 3회+asin+acos+다시 sin·cos 로 **삼각함수 8개**를 쓰던 것을, 프레임마다 LST·위도의 sin/cos 만 준비하고 **적도 단위벡터를 회전행렬로 옮기는 방식**(삼각함수 0회)으로 바꿨습니다. 별 좌표는 한 번만 계산해 `Float64Array` 에 캐시하고, 화면 좌표는 `projectVec()` 으로 바로 구합니다(asin·atan2 없음). **값은 기존 식과 동일**(별 1,643개 전수 비교: 고도 1.7e-13° · 방위 7.3e-9°).
- **은하수** — 픽셀마다 하던 입체투영 역변환(나셈 3회 × 20,000픽셀)을 **화면 광선 테이블**로 한 번만 계산해 재사용합니다(크기·시야가 바뀔 때만 갱신).
- **`clipLine`** — 화면 밖 별자리 선을 자를 때 배열을 하나 더 만들던 `filter` 를 없애고 첫·끝 점만 고릅니다.
- **`measureText` 캐시** — 글꼴+글자로 폭을 캐시(프레임마다 40여 회 측정 제거).
- **DOM 쓰기 가드** — 매 프레임 `#liveAz`·`#liveAlt`·`#liveFov` 슬라이더 값과 칩 글자를 다시 쓰던 것을 **값이 바뀔 때만** 쓰도록 했습니다(스타일 재계산·레이아웃 리플로우 제거).
- **딥스카이 목록 캐시** — 매 프레임 `D.catalog.filter(...)`·`forEach` 로 만들던 대표 DSO 목록과 이름표를 한 번만 만들어 재사용.
- 결과(같은 헤드리스 소프트웨어 렌더·같은 조건): `liveDraw` **p50 6.9ms → 4.6ms**, p90 14.8ms → 5.4ms. 천정(+89.5°) 4.5ms, 천저(−89.5°) 3.2ms.

### 5) 🕒 시간 카드 — 시간 연속 흐름 재생 (`index.html` · `styles.css` · `app.js`)
- `🕒 하늘 시각` 카드 안에 **▶/⏸ 재생 버튼 + 배속 칩(1·5·10·30분/초)** 을 넣었습니다(기존 타임랩스 다이얼과 같은 `state.tmSpeed`).
- 재생 중에는 `🕒` 버튼이 **`⏸ 22:45`** 로 바뀌고 카드 머리글에 「재생 중」이 표시됩니다. 다시 누르면 그 자리에서 멈춥니다.
- **라이브 뷰 최적화** — 예전 `playStep` 은 7Hz 로 `renderAll({fast:true})`(히어로·타임라인·전천 지도·행성표까지)를 다시 그려 한 프레임이 수십 ms 튀었습니다. 지금은 라이브 뷰가 떠 있을 때 **하늘만**(`computeNight` + `liveDraw` + 시계 글자) 그리고, 하늘이 0.05°(약 0.3px) 이상 움직였을 때만 그립니다(그래도 240ms 마다 한 번은 갱신).
- 실측: 5분/초에서 1.3초에 6.5분 진행, 30분/초로 바꾸면 1.1초에 33.5분 — 배속이 실제로 반영되고, ⏸ 후에는 시각이 고정됩니다.

### 6) ✅ 검증
- **신규 `tools/test_alt90_v363.py` — 로컬 31/31**: A 한계·슬라이더·천정 버튼 · B ±90° 기준틀(직교·NaN 없음·천정 방위 무관) · C −90→+90 1° 연속 이동 · D 방위 0/360 경계 · E 관성 경계 정지 · F/G 센서 80↔90·−80↔−90 왕복 · H 극점 나침반 무간섭 · I 미세 이동 · J ±90° 렌더·천정 표식 · K 격자·항성 커널 · L 프레임 비용 · M 시간 재생(🕒 카드 ▶/⏸·배속·전천 지도 재생) · D1~D4 데스크톱·단일 파일판.
  - 스크린샷: `tools/out/alt90-v363-local-{top,bottom,play}.png`, `alt90-v363-desktop-top.png`, `alt90-v363-single-bottom.png`.
- **회귀**: `test_live_motion.py` **ALL OK**(E 한계 기대값 −85→−90 갱신) · `test_live_inertia.py` F(+90/−90) 포함 통과 · `test_live_sun.py` **17/17**(−85→−90 갱신) · `test_live_top_safe.py` **26/26** · `test_live_handoff.py` **15/15** · `test_deep_fade_v361.py` **17/17** · `test_center_star_v362.py` **11/11** · `test_learn_qna_v36.py` **59/59** · `test_learn_v33.py` **120/120** · `test_gaia_v35.py` **8/8** · `test_orientation.py` **8/8** · `test_roll.py` ALL OK · `test_live_guide.py` ALL OK · `test_milkyway.py` **22/22**(프레임 p50 6.3ms).
  - 환경 요인으로 원래부터 실패하던 항목(같은 검사를 v3.62 배포본 `5d02066` 에서 돌려 재현): `test_live_inertia.py` 의 H-320·H-1280·단일 파일판(관성 0°)과 `test_live_ground_grid.py` 의 핀치 1건.
- **실서버 (Vercel · GitHub Pages 각 4/4)**: `별너울 v3.63` · release 36 · `sw.js 2026-11-29.09` · 고도 `-90..90` · +90/−90 화면 렌더 · 🕒 카드 재생 동작 · **콘솔·페이지 오류 0건**.
  - 스크린샷: `tools/out/alt90-v363-{top,bottom}-{vercel,pages}.png`.
- **Edge 캐시 재워밍** (`tools/warm_gaia_edge.py`, `WARM_GAP=0.25`) — 30구역 × r 0.75/0.70 = **60건 중 59건 성공**, 2차 확인 **HIT 12/12**. 남은 1건(M8 석호성운)은 상류 TAP 502 → 같은 주소를 다시 부르면 `n=0` 정상 응답(이전 배포와 같은 동작).

### 7) 🔖 버전·파일
- `APP_RELEASE = '36'` + **`APP_PATCH = '3'`** → 더보기·공유 카드 **「별너울 v3.63」** · `sw.js VERSION = '2026-11-29.09'` · `build.py` 가 `v3.63 (36번째·세부 3)` 을 찍습니다.
- 바뀐 파일: `app.js`(고도 ±90·극점·부드러운 데드존·항성 커널·재생·버전) · `index.html`(슬라이더·천정 버튼·시간 카드 재생 줄·표기) · `styles.css`(재생 줄) · `sw.js` · `README.md` · `tools/test_alt90_v363.py`(신규) · `tools/probe_{perf,cost}_v363.py`(측정용) · 회귀 4종 표기 기대값 · `mobile.html`/`desktop.html`/`별너울지도.html`/`별밤지도.html`(재생성).

## 2026-11-29 업데이트 (36.2) — 🎯 시야 중앙 별자리 별 인식 · 수정판 「v3.62」

남현님 제보: **"시야 중앙에 화성이나 목성, 은하 등 주요 천체가 있을 때는 괜찮은데 확장성도도 별까지도 잘 인식하거든? 근데 별자리 별을 화면 중앙에 두면 안 떠"**
라이브 하늘에서 별자리를 이루는 기본 성도 별을 초록 조준원 한가운데에 두어도 「시야 중앙」 카드가 켜지지 않던 문제를 고친 배포입니다. 화성·목성·은하·확장 성도 별의 인식은 그대로이고, 「이 방향 시야에 밝은 천체」 목록의 품질도 바꾸지 않았습니다.

### 1) 원인 — 기본 성도 별만 중앙 후보에서 빠져 있었습니다 (`app.js`)
- 라이브 하늘은 매 프레임 천체를 두 곳에 모읍니다. **`live.hits`**(캔버스 터치 판정)와 **`inView`**(중앙 카드·시야 목록 후보)입니다.
- 행성·달·태양·도감 천체·확장 성도(`deepstar`)·Gaia 별은 둘 다에 들어가는데, **기본 성도 `D.stars`(1,643개 · 별자리 연결선이 가리키는 별 745개 포함)만 `live.hits` 에만 들어가고 `inView.push` 가 없었습니다.**
- 그래서 별을 정확히 중앙(0px)에 두어도 `nearest` 가 없어 카드가 `시야 중앙 — … (천체를 중앙 원에 맞춰 보세요)` 그대로였습니다. 수정 전 재현 측정: 베가·시리우스·알페라츠 모두 `d=0px`, `live.hits` 에는 별이 있는데 카드 `is-hit=false`.

### 2) 고친 것
- **별도 중앙 후보에 추가** — 별 루프에서 화면 중앙 60px 안의 별만 `starCand` 로 모아 `inView` 에 합칩니다(등급·고도·방위 포함, 매 프레임 1,643개를 다 담지 않음).
- **고유명 없는 연결선 별의 표기** — θ Oct·30 Psc 처럼 고유명이 없는 별은 소속 별자리를 앞에 붙여 `시야 중앙 고니자리 ι Cyg · 북서 19°` 처럼 뜹니다(연결선 기준, 연결선에 없는 별은 카탈로그 표기 끝 IAU 약자로 별자리를 찾음 — θ Oct → 팔분의자리). 고유명이 있는 별은 그대로 `시야 중앙 베가 · 북서 3°`.
- **정보 창은 기존 경로 그대로** — 카드 이름 버튼 → `openCenterObject` → `openLiveInfo` → `skyInfo('star')`. 항성·별자리·적경·적위·등급과 `🎯 라이브 뷰로 조준` 이 그대로 뜹니다.
- **「이 방향 시야에 밝은 천체」 목록은 그대로** — 기본 성도 별은 중앙 카드 후보에만 쓰고 목록에는 넣지 않았습니다(행성·달·도감 천체 중심의 기존 품질 유지).
- **검증용 API** — `LiveSky.centerHit()`(중앙 판정 반경 20px) · `LiveSky.inView()`(이번 프레임 중앙 후보) 추가, `LIVE_CENTER_HIT` 를 함수 밖으로 올려 카드와 API 가 같은 값을 씁니다.

| 별 | 중앙 카드 표기 |
|---|---|
| 베가(거문고자리 · 고유명) | `시야 중앙 베가 · 북서 3°` |
| 시리우스(큰개자리 · 고유명) | `시야 중앙 시리우스 · 남동 11°` |
| ι Cyg(고니자리 · 연결선 별) | `시야 중앙 고니자리 ι Cyg · 북서 19°` |
| δ Cet(고래자리 · 연결선 별) | `시야 중앙 고래자리 δ Cet · 남 53°` |
| θ Oct(연결선에 없는 무명 별) | `시야 중앙 팔분의자리 θ Oct · 남 -27°` |

### 3) ✅ 검증
- **신규 `tools/test_center_star_v362.py` — 로컬 11/11 · Vercel 8/8 · GitHub Pages 8/8**: 판정 반경 20px · 이름 있는 별 4종·고유명 없는 연결선 별 4종 중앙 0px 인식 · 카드 버튼과 캔버스 탭 모두 정보 창(제목·항성·별자리) · 경계(9.6px 안 hit / 40.2px 밖 off, 8° 시야) · 목록에 `star:` 0건 · 목성 인식 유지 · 중앙 후보의 `named`/등급 구분 · 콘솔 오류 0.
  - 스크린샷: `tools/out/center-star-v362-local-{nameless,nameless-info,named-info,planet}.png`, `center-star-v362-{byeolneoul,pages}-{mob,desk}[-vega|-icyg-card].png`.
- **회귀 전부 통과**: `test_deep_fade_v361.py` **17/17**(F8 프레임 중간값 17.0ms — v3.61 16.7ms) · `test_learn_qna_v36.py` **59/59** · `test_learn_v33.py` **120/120** · `test_gaia_v35.py` **8/8**(표기 v3.62) · `test_gaia_fill.py` **18/18**(표기 v3.62) · `test_orientation.py` **8/8** · `test_hybrid_gaia.py` **53/54**.
  - `②-f Gaia 별이 캔버스에 실제로 찍힘(금빛 픽셀)` 은 이번 변경과 무관한 환경 요인입니다. 같은 검사를 v3.61 배포본(`183cb07`)에서 돌려도 **53/54·같은 항목 실패**(금빛 픽셀 0 vs 이번 13, 기준 20)로 재현됐고, `②-e`(Gaia 요청·그리기 15개)는 통과합니다.
- **실서버**: `sw.js 2026-11-29.08` 확인 후 Vercel·Pages 모바일 390·데스크톱 1280에서 더보기 「별너울 v3.62」·release 36, 별 4종 중앙 인식, 카드 버튼 정보 창(δ Cet · 별자리 고래자리), 콘솔 오류 0.
- **Edge 캐시 재워밍** (`tools/warm_gaia_edge.py`) — 30구역 × r 0.75/0.70 = **60건 중 58건 성공**, 2차 확인 **HIT 34/36**. 실패 2건은 M8 석호성운 두 원뿔로, 상류 TAP 이 같은 원뿔에서 502 를 돌려주는 기존 문제입니다(클라이언트는 로컬 타일로 폴백).

### 4) 🔖 버전·파일
- `APP_RELEASE = '36'` + **`APP_PATCH = '2'`** → 더보기·공유 카드 **「별너울 v3.62」** · `sw.js VERSION = '2026-11-29.08'` · `build.py` 가 `v3.62 (36번째·세부 2)` 를 찍습니다.
- 바뀐 파일: `app.js`(별 중앙 후보·표기 도우미·검증 API·버전) · `index.html`(정적 표기) · `sw.js` · `README.md` · `tools/test_center_star_v362.py`(신규) · `tools/probe_single_v362.py`·`tools/shot_center_star_v362.py`(측정용) · 회귀 3종 표기 기대값 · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성, 단일 파일판도 중앙 별 인식 확인).

## 2026-11-29 업데이트 (36.1) — ✨ 확장 성도 6.6등급 부드러운 페이드인 · 수정판 「v3.61」

남현님 제보: **"6.6등급부터의 확장성도가 그 전부터 그 뒤까지 천천히 진해지면서 올라오게 해줘 / 확대하면 너무 팍 나와."**
라이브 하늘에서 60°를 넘어 확대하는 순간 확장 성도 5~6.6등 별이 한꺼번에 30~90% 알파로 나타나던 **팝인(pop-in)** 을 없앤 배포입니다. 회귀 검사에서 시야 곡선·Gaia 경계·알파 위계는 그대로입니다.

### 1) 원인 — 두 가지가 겹쳐 있었습니다
- **시야 문턱** — 확장 성도는 `fov ≤ 60°`에서 켜지고, 그 순간 한계 등급이 이미 **6.64등**이었습니다. 60°에서 바로 6.6등까지의 별 188개가 **알파 0.18~0.92** 로 한 프레임에 나타났습니다(예전 측정: 60° 188개 → 65° 0개).
- **알파 양자화 0.1** — `Math.round(a * 10) / 10` 이라 투명도가 10계단으로만 움직여, 확대하며 진해지는 과정이 뚝뚝 끊겨 보였습니다.
- **페이드 폭 1.45등** — 한계 등급에서 1.45등 안쪽 별은 이미 절반 이상 밝아, 문턱을 넘는 순간 밝은 별부터 툭 튀어나왔습니다.

### 2) 고친 것 — 층 전체의 진입 페이드를 새로 넣었습니다 (`app.js`)
- **시야 진입 페이드 (0% → 100%)**: 60°에서 층이 켜지지만 알파는 **0%**, 51° 이하에서 100%. 그 사이 `smoothstep` 으로 올라갑니다. 확장 별은 "그 전 시야에서 0%부터, 그 뒤 시야에서 100%까지" 천천히 진해집니다.
- **진입 애니메이션 480ms**: 확대 버튼처럼 시야가 65°→51°로 **한 번에 건너뛰어도** 0%에서 480ms 동안 올라옵니다(핀치처럼 연속으로 줄일 때는 위의 시야 페이드가 이어받습니다).
- **페이드 폭 1.45 → 2.4등**: 60°(한계 6.64등)에서 5.0등 별 73%, 6.0등 18%, 6.6등 0.1% 로 시작해, 확대하며 한계가 깊어지는 만큼 위에서부터 차례로 밝아집니다.
- **알파 양자화 0.1 → 0.02** (`Math.round(a * 50) / 50`): 52°에서 서로 다른 알파가 **39단계**(예전 최대 10단계). 알파 버킷은 52°에서 132개, 프레임 간격 중간값 **16.6ms** 로 60fps를 유지합니다.
- **기본 성도와 겹침 0건** — 기본 성도 `D.stars` 1,643개는 5.0등까지(가장 어두운 별 6.47등), 확장 타일은 5.01등부터입니다. 45°에서 5.4등보다 밝은 확장 별 14~15개를 기본 성도와 0.05° 안에서 대조한 결과 **같은 자리 중복 0건** — 두 번 밝아지는 별이 없습니다.

### 3) 시야각별 측정 (로컬 타일 · 모바일 390×844 · 2026-11-29 22:40 밤하늘 · 1° 간격)
| 시야 | 80~61° | 60° | 59° | 58° | 55° | 52° | 48° | 45° | 42° | 40° |
|---|---|---|---|---|---|---|---|---|---|---|
| 확장 별 | 0 | **0** | 0 | 52 | 188 | 237 | 265 | 307 | 350 | **355** |
| 총 알파 합 | 0 | **0** | 0 | 3.5 | 36.7 | 75.6 | 94.5 | 111.7 | 132.5 | **144.5** |
| 가장 밝은 별 알파 | 0 | **0** | 0 | 0.09 | 0.46 | 0.82 | 0.91 | 0.92 | 0.92 | 0.92 |
| 한계 등급 | — | 6.64 | 6.69 | 6.74 | 6.89 | 7.06 | 7.30 | 7.49 | 7.69 | 7.84 |

- 6.6등 별 하나의 알파: 60° **0** → 57° 0.004 → 55° 0.022 → 52° 0.085 → 48° 0.188 → 45° 0.284 → 40° **0.481**.
- 인접 1° 칸에서 총 알파 합이 한 번에 **최대 13.7**(전체 증가분의 10%)씩만 올라가 계단 점프(예전 60° 한 칸 188개)가 사라졌습니다. (같은 측정을 낮 12시 하늘에서 하면 58° 65개 → 40° 381개 · 알파 합 153.9 — 시야에 뜬 하늘 구역에 따라 개수만 다릅니다.)

### 4) ✅ 검증
- **신규 `tools/test_deep_fade_v361.py` — 로컬 17/17**: 설계값(60/51/2.4등/480ms) · 시야 페이드 곡선(80~60° 0, 51° 이하 1, 단조) · 6.6등 알파 곡선 · 실제 캔버스 1° 스윕(60→40°) 단조 증가와 점프 없음 · 알파 0.02 양자화(39단계) · 65°→50° 진입 애니메이션(90ms 11% → 1초 100%) · 기본 성도 중복 0건 · 성능(16.7ms·버킷 108) · 확장 OFF 요청 0건 · 콘솔 오류 0.
- **회귀 전부 통과**: `test_hybrid_gaia.py` **54/54** · `test_gaia_v35.py` **8/8**(수정판 표기 v3.61) · `test_learn_qna_v36.py` **59/59** · `test_learn_v33.py` **120/120** · `test_orientation.py` **8/8** · `test_gaia_fill.py` **18/18**(페이드 폭 기대값 1.45→2.4등·표기 v3.61).
- **실서버 검증** (`tools/test_deep_fade_v361.py <주소>`) — **Vercel·GitHub Pages 각 6/6**(모바일 390·데스크톱 1280): 더보기 「별너울 v3.61」·`release 36`·`sw.js 2026-11-29.07`, **62°·60° 확장 별 0개(알파 0)** → 58° 52개 → 55° 188개 → 52° 237개 → 48° 265개 → 45° 307개(모바일), 데스크톱은 186→662→864→974→1077개로 같은 곡선, 콘솔 오류 0건. 스크린샷 `tools/out/fade-v361-{byeolneoul,pages}-{mob,desk}-{60,52,45}.png`.
- **Edge 캐시 재워밍** (`tools/warm_gaia_edge.py`) — 인기 30구역 × r 0.75/0.70 = **60건 중 58건 1차 성공**, 나머지 2건(M8 석호성운 두 원뿔)은 상류 TAP 이 같은 원뿔에서 502 를 돌려주어 이번 세션에서 실패(클라이언트는 로컬 타일로 폴백, 오류는 캐시하지 않음). 성공한 구역의 2차 확인은 전부 **HIT 0.05~0.08초**.
- 기대치를 고친 곳: `test_gaia_v35.py` 표기 v3.6→v3.61, `test_gaia_fill.py` I-3 페이드 중간값(한계−1.2등)·표기 v3.61, `test_hybrid_gaia.py` ②-g(1′ 화면에는 Gaia 별이 들어오지 않는 날이 있어 별이 확실한 1°에서 누르도록 — v3.6 배포본에서도 0건이던 검사).

### 5) 🔖 버전·파일
- `APP_RELEASE = '36'` + **`APP_PATCH = '1'`** → 더보기·공유 카드 **「별너울 v3.61」** · `sw.js VERSION = '2026-11-29.07'` · `build.py` 가 `v3.61 (36번째·세부 1)` 을 찍습니다.
- 바뀐 파일: `app.js`(진입 페이드·페이드 폭·양자화·버전) · `index.html`(정적 표기) · `sw.js` · `build.py` · `README.md` · `tools/test_deep_fade_v361.py`(신규) · `tools/probe_fade.py`·`tools/probe_fade_overlap.py`(측정용) · 회귀 3종 기대값 · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성).

## 2026-11-29 업데이트 (36) — 🤔 학습관 「왜 그럴까? 천문 Q&A」 30문항 · 올베르스의 역설 · 수정판 「v3.6」

"우주는 왜 별로 둘러싸여 있는데 밤하늘은 어두울까" 같은 **단순하지만 한 번쯤 궁금한 질문**을 모아, 학습관 안의 새 코너로 넣은 배포입니다. 질문 30개를 **한 줄 결론 → 쉬운 이유 2~3가지 → 더 알아보기(관련 학습 단원·도감·관련 질문) + 오개념 짚기** 구조로 정리했습니다.

### 1) 🧩 학습관 세 번째 코너 — `learn-qna.js` (신규 파일)
- 학습관 상단 탭이 **교육과정 · 🤔 왜 그럴까? 천문 Q&A · 빅뱅부터 지금까지** 세 개가 됐습니다. 기존 초등·중등·고등·대학 심화 단원의 번호와 `#lu-…` 앵커 주소는 **그대로**입니다.
- 코너 안에는 **질문 검색**(질문·태그·결론·이유·본문 전체를 훑음), **분류 칩 6개**, **아코디언 카드 30개**, **모두 펼치기/접기**가 있습니다. 분류와 검색은 함께 걸립니다.
- 카드마다 **🔗 링크 복사**(`?qna=qa-olbers#learn`)가 있어 특정 질문을 주소로 바로 보낼 수 있습니다. 그 주소로 들어오면 Q&A 탭이 열리고 그 카드가 펼쳐집니다.
- 「📚 단원」 버튼은 `learn.js` 의 새 `window.Learn.openByTitle()` 로 **교육과정 탭을 열고 해당 단원을 펼칩니다**. 「🔭 도감」 버튼은 기존 천체 상세 창(`OneulBam.openObject`)을 그대로 씁니다.
- Q&A는 처음 탭을 열 때 그립니다(초기 로딩에 30문항 HTML을 미리 만들지 않음).

### 2) 📚 질문 30개 — 분류별
- **은하·우주 6**: 올베르스의 역설(우주는 왜 별로 둘러싸였는데 밤하늘은 어두울까) · 우주는 무엇으로 이루어졌나(암흑물질 27%·암흑에너지 68%) · 우주에서 소리가 안 들리는 이유 · 행성들이 한 평면에서 도는 이유 · 블랙홀 근처에서 시간이 느려지는 이유 · 우주 끝은 어디인가(관측 가능한 우주 465억 광년).
- **밤하늘 6**: 하늘은 왜 파랗고 노을은 붉은가(레일리 산란) · 보름달에 별이 안 보이는 이유 · 북극성이 안 움직이는 이유 · 은하수가 띠로 보이는 이유 · 별 밝기가 다른 이유(등급) · 지구 자전을 못 느끼는 이유.
- **달·태양 7**: 달이 늘 같은 면만 보이는 이유(조석 고정) · 낮에도 달이 보이는 이유 · 지평선 달이 커 보이는 착각 · 계절이 거리 때문이 아닌 이유 · 일식·월식이 매달 생기지 않는 이유 · 태양의 수명 · 토성 고리가 납작한 이유.
- **별 4**: 별은 반짝이는데 행성은 안 반짝이는 이유 · 별똥별이 타면서 빛나는 이유 · 별 색이 다른 이유(표면 온도) · 별의 일생.
- **관측 7**: 우주정거장이 안 떨어지는 이유 · 도시에서 별이 적은 이유(광공해) · 혜성 꼬리가 태양 반대쪽인 이유 · 망원경은 배율보다 구경 · 사진 속 성운 색이 눈에 안 보이는 이유 · 오로라가 극지방에서 보이는 이유 · 무지개가 태양 반대쪽에 생기는 이유.
- 필수 항목인 **올베르스의 역설**은 ① 빛의 속도가 유한해 138억 년보다 먼 곳의 빛이 아직 닿지 못함 ② 우주 팽창으로 먼 빛의 파장이 늘어(적색편이) 에너지가 줄어듦 — 3,000K였던 우주배경복사가 2.7K로 보이는 것 ③ 별의 수명이 유한함(태양 같은 별 약 100억 년) — 세 가지로 설명하고, "먼지가 빛을 가려서 어둡다"는 오개념을 따로 짚었습니다.

### 3) ✅ 검증
- **신규 `tools/test_learn_qna_v36.py` — 로컬 59/59**: 탭 3개 전환 · 올베르스 키워드(138억·빛의 속도·팽창·적색편이·우주배경복사·2.7K·수명) · 30개 전부 펼침(이유 2~3가지·더 알아보기 1개 이상) · 검색 6종 · 분류 6종(30/6/7/4/6/7)과 검색 조합 · 모두 펼치기/접기 · 관련 단원 이동(`#lu-college-…` 그대로) · 도감 모달 · 레드라이트 본문 대비 ≥ 4.5:1 · 390/1280 넘침 0px · `?qna=` 딥링크 · 콘솔 오류 0.
- **실서버 검증** (`tools/test_learn_qna_v36.py <주소>`) — Vercel·GitHub Pages 각각 **59/59**, 콘솔 오류 0건.
- 회귀: `test_learn_v33.py` **120/120** · `test_gaia_v35.py` **8/8**(수정판 표기 v3.6으로 갱신) · `test_hybrid_gaia.py` **54/54** · `test_orientation.py` **8/8**.
- **Edge 캐시 재워밍** (`tools/warm_gaia_edge.py`) — 인기 30구역 × r 0.75/0.70 = **60/60 성공**, 2차 확인 전부 **HIT 0.05~0.07초**.
- 스크린샷: `astronomy-site/tools/out/qna-v36-{local,byeolneoul,pages}-{list,olbers,to-unit,red,desktop}.png`.

### 4) 🔖 버전·파일
- `APP_RELEASE = 36`(별너울 v3.6) · `sw.js VERSION = '2026-11-29.06'` · `sw.js` 코어 목록에 `learn-qna.js` 추가 · `build.py` 목록에도 추가.
- 바뀐 파일: `learn-qna.js`(신규) · `learn.js`(탭 3종·`openByTitle`·`?qna=` 진입) · `index.html`(탭·패널·소개 문구) · `styles.css`(Q&A 스타일) · `layout-mobile.css`(분류 칩 줄바꿈) · `app.js`(release 36) · `sw.js` · `build.py` · `README.md` · `mobile.html`/`desktop.html`/`별너울지도.html`(재생성).

# 별너울 — 대한민국 천체관측 가이드

## 2026-11-29 업데이트 (35) — 🌌 14~15등 Gaia DR3 타일 2,006만 별(Hugging Face) 연결 · 12~14등→14~15등→15등 이상 3단 사다리 · 수정판 「v3.5」

12~14등 타일(150만)과 실시간 Gaia(14등 이상) 사이에 비어 있던 **14.0~15.0등 2,006만 별**을 채운 배포입니다. 별너울 전천 타일을 Hugging Face 공개 저장소(`lucasorange0302/byeolneoul-gaia`)에 올려 두고, 화면에 걸치는 칸만 그때그때 받아 씁니다.

### 1) 🗂️ 14~15등 전천 타일 — `g15/` 3,405칸 · 428MB
- 별 하나 **16바이트**(ra 3바이트·dec 3바이트·G등급 1바이트·BP−RP 1바이트·source_id 8바이트, base64) — 12~14등 타일과 같은 형식이고, 등급 기준만 파일에 적힌 `mo: 14` 를 읽습니다(`decode14()` 가 `(doc.mo || 12) + byte/100`).
- 칸 크기는 하늘 밀도에 따라 **7.5°(775칸) / 3.75°(1,178) / 1.875°(1,276) / 0.9375°(176)** — 한 칸이 11KB~298KB(중간값 109KB)라, 시야가 넓을 때 받으면 한 번에 수 MB가 됩니다. 그래서 **반경 3.6° 이하**(필요 등급 14.05등 이상 = 시야 4.4° 이하)에서만, 화면에 걸치는 칸을 **가까운 것부터 6칸씩** 받습니다.
- 받은 칸은 메모리에 **32칸**까지 들고 있습니다(LRU). 메모리 상한을 넘을 때 **지금 시야에 걸치지 않는 칸부터** 놓아, 가까운 칸이 먼저 밀려나지 않습니다.
- 목록(`manifest.json`, 318KB)은 필요해질 때 **한 번만** 받고, 실패하면 60초 쉽니다(프레임마다 재시도하지 않음). 주소에 `?v=20261129.02` 를 붙이고 `cache: 'default'` 로 HF CDN 캐시를 그대로 씁니다(CORS 열려 있음).

### 2) 🪜 3단 사다리 — 12~14등 → 14~15등 → 15등 이상(실시간)
- **로컬 12~14등**(`assets/data/gaia14`, 288칸) → **HF 14~15등**(3,405칸) → **실시간 `/api/gaia`** 순서로 이어집니다. 등급 경계(14.00)에서는 12~14등 타일과 14~15등 타일이 같은 별을 담을 수 있어, **`source_id` 로 한 번만** 담습니다.
- 실시간 조회의 등급 하한을 **15.0등**(14~15등 타일을 받았을 때)으로 올렸습니다 — 타일이 15등까지 맡으므로 실시간은 그 위만 봅니다. 타일 목록을 못 받았거나 타일이 계속 실패하면 **14.0등으로 돌아갑니다**(빈 구간이 생기지 않게).
- 화면에서는 타일이 그린 별의 `source_id` 를 모아 두고, 실시간 조회 결과에 같은 별이 있으면 **두 번 그리지 않습니다**(겹침 0).
- 한계 등급 아래 첫 띠(**0.25등**)는 지금 화면에 아직 그려지지 않지만 함께 받아 둡니다 — 조금 더 확대했을 때 네트워크 대기가 없습니다.
- 화면 한계 곡선은 그대로입니다: 60° 6.4등 → 10° 12.0등 → 4.4°에서 14.05등(HF 타일 시작) → 3° 15.0등(타일 한계). 실시간 Gaia 곡선은 1.2°에서 14.0등으로 시작해 1′ 20.8등까지이므로, 타일 위(15등 이상)는 **시야 1.2° 아래에서 서서히** 떠오릅니다.

### 3) 🔒 확장 OFF — 요청 0건
- 딥스카이 확장을 끄면 HF 목록·타일 요청도 **한 건도** 나가지 않습니다(0.8°·0.3° 로 확대해도 동일). 받아 둔 타일은 메모리에만 남고 다시 그리지 않습니다.

### 4) ✅ 검증
- **실서버 검증** (`tools/test_gaia_v35.py <주소>`) — Vercel·GitHub Pages 각각 **6/6**:
  · 모바일 3.0° — 목록 20,060,005개 + 타일 2칸 → 14~15등 **644~686개** 표시
  · 데스크톱 3.0° (1280px 라이브 카드 576×324, 화면 대각 반경 3.54°) — 타일 5칸 → 14~15등 **2,477~2,485개**
  · 0.8° — 12~15등 타일만으로 시야가 차고(14~15등 **55~191개**), 실시간은 `lo=15.0` 만(14등 요청 0건)
  · 콘솔 오류 0건 · `starsIn()` **1.4~3.5ms**(3,405칸 목록, 반경 1.8° 기준)
  · 스크린샷 `tools/out/gaia-v35-{byeolneoul,pages}-{mob,desk}-{0.8,3.0}.png`
- **Edge 캐시 워밍** (`tools/warm_gaia_edge.py`) — 인기 30구역 × r 0.75/0.70 = **60건 성공**, 2차 확인 전부 **HIT 0.05~0.09초** (M42·M45·M31·M33·북극성·북천극·시리우스·베가·데네브·알타이르·카시오페이아·베텔게우스·리겔·알데바란·오리온의 허리·아크투루스·안타레스·카펠라·M13·M51·M8·M7·M44·M104·M57·M27·M15·M22·Sgr A*·σ Ori).
- **튜닝 값** — `TILE15_RMAX = 3.6°`(데스크톱 3°의 화면 대각 반경 3.54°를 덮음) · `TILE15_HELD = 32칸` · `TILE15_MAXREQ = 6칸`. 가장 빽빽한 은하 중심·데스크톱 3° 에서 한 화면이 **4.6MB**(가까운 칸부터 6칸씩 순차, 그 뒤는 HTTP 캐시).
- **실서버 전수 점검** (`tools/sweep_v35.py`) — Vercel 모바일 390·데스크톱 1280 **각 24/24**: 수정판 표기 · 오늘 밤 · 라이브 하늘 · 전천 지도 · 도감(천체 52/별자리 88/확장 성도 80 — 상태줄에 「+ 14~15등 20,060,005개 · 받은 타일 16칸」) · 우주 최고 기록관 · 학습관 · 뉴스 · 자료관 · 관측 일정 · 관측 명소 · 계산기 · 원리 · 용어사전 · 더보기 · 공유 QR · 모달 3종 — **콘솔·페이지 오류 0건 · 가로 넘침 0px · 크기 0인 요소 0 · NaN/undefined 0**.
- 회귀: `tools/test_gaia_v34.py` **7/7** · `tools/test_gaia_fill.py` **18/18** · `tools/test_hybrid_gaia.py` **54/54** · `tools/test_learn_v33.py` **120/120** · `tools/test_orientation.py` **8/8**.
- 기대치 정리: v3.5 에서 로컬 타일 한계가 14→15등으로 올라간 것에 맞춰 `test_hybrid_gaia.py` 의 한계 등급 기대값(②-e2·②-e5)과 세 테스트의 수정판 표기(v3.5)를 갱신했습니다.

## 2026-11-29 새벽 업데이트 (34) — ⚡ Gaia 초고배율 체감 0초 · `/api/gaia` Edge 캐시 · 시선 중앙 선로딩 · 영구 캐시 · 수정판 「v3.4」

1.2° 이하 초고배율 Gaia DR3(14.0~20.8등) 조회를 **체감 0초**로 만든 배포입니다. 조회 경로를 서버(Edge 캐시)로 옮기고, 1.2° 아래로 들어가기 전에 시선 중앙을 미리 받아 두고, 받은 구역은 브라우저 영구 저장소에 남깁니다.

### 1) ⚡ `/api/gaia` — Vercel Serverless + Edge 캐시 프록시 (`api/gaia.js` · `vercel.json` 신규)
- 1순위였던 VizieR asu-tsv 는 CORS 가 열려 있지만 **2~13초로 흔들리고**, 빠른 ARI Heidelberg TAP(실측 0.5° 원뿔 1.16초)은 `Access-Control-Allow-Origin` 이 없어 브라우저가 직접 부를 수 없었습니다.
- 이제 서버 함수가 **Heidelberg TAP 과 Harvard VizieR 을 동시에 띄워 먼저 온 정답**을 쓰고(둘 다 3.5초 넘게 조용하면 CDS 미러까지), 응답을 Edge CDN 에 하루 캐시합니다: `Cache-Control: public, s-maxage=86400, stale-while-revalidate=604800` · `CDN-Cache-Control` 동일 · `Vercel-CDN-Cache-Control` 동일.
- 실서버 실측: **캐시 미스 2.54초(harvard)** → **Edge 캐시 히트 0.048~0.19초** (`x-vercel-cache: HIT`, `age: 2~3`). 응답은 350개 **20.2KB** 압축 배열 `{"v":1,"n":350,"src":"harvard","stars":[[ra,dec,mag,bp_rp,id],…]}`.
- 인자 검증 — `ra 0~360 · dec −90~90 · r 0.02~1.0 · max 10~400 · lo 6~21 · hi ≤ 21`. 잘못된 좌표는 **400**, 상류가 모두 실패하면 **502 + `Cache-Control: no-store`** (장애를 하루 캐시하지 않음).
- CORS `*` — GitHub Pages(`lucasorange0302.github.io/byeolbam`)에서는 `https://byeolneoul.vercel.app/api/gaia` 를 그대로 부릅니다. `file:` 단일 파일판처럼 서버가 없는 곳은 기존 VizieR 경로로 갑니다.
- `deep.js` 조회 순서: **`/api/gaia` → (1.2초 안에 답이 없거나 실패하면) VizieR 미러 경쟁 → TAP 순차**. `/api` 가 404·차단이면 **5분간** 이 경로를 건너뜁니다(요란한 재시도 없음).

### 2) 🔭 시선 중앙 선로딩 — 1.2° 아래로 들어서는 순간 0초 (`deep.js` `preloadGaia` · `app.js`)
- `1.2° < fov ≤ 3.5°` 로 보는 동안, 시선 중앙을 **0.05° 격자**로 맞춘 `r = 0.75°` · `TOP 400` · `14.0~20.8등` 원뿔 **한 건만** 조용히 미리 받습니다.
- 디바운스 **450ms**(드래그·이동 중에는 계속 미뤄져 나가지 않음), 예열 중 시선이 **0.35° 넘게** 떠나면 진행 중인 요청을 끊습니다. 같은 자리·이미 덮는 캐시가 있으면 보내지 않습니다.
- 1.2° 아래로 확대하면 `findCover()` 가 그 원뿔을 **즉시 채택** — 실측 확대 후 **첫 프레임 27~36ms**, 네트워크 대기 0.
- v3.2 정책 유지: **3.7°·6° 에서는 예열 요청 0건**(경계를 3.5° 로 잡아 12~14등 타일 구간의 0초를 건드리지 않음).

### 3) 💾 영구 캐시 — 앱을 새로고침해도 0ms (`deep.js`)
- 받은 원뿔을 **Cache API**(`byeolneoul-gaia-v1`)에 압축 배열로 담고, `localStorage` 색인(`bw.gaia.disk.v1`)으로 **최대 40구역**을 관리합니다(구역당 ~25KB, 상한 약 1.2MB). 넘치면 오래된 것부터 지웁니다.
- 페이지를 열면 **최근 18구역**을 메모리 LRU 로 되살립니다. 새로고침 뒤 0.8° 확대가 **네트워크 0건**으로 그려지는 것을 테스트로 고정했습니다.
- 저장이 막힌 브라우저(사생활 보호 모드)에서는 조용히 메모리 캐시만 씁니다.

### 4) 🧩 서비스 워커 — `/api/*` 는 가로채지 않음 (`sw.js`)
- 기존 SW 는 같은 출처 GET 을 `cacheFirst`(검색어 무시)로 처리해, 좌표만 다른 `/api/gaia` 요청에 **다른 구역의 별**을 돌려줄 수 있었습니다. `/api/` 경로는 즉시 네트워크로 넘깁니다.

### 5) ✅ 검증
- 신규 `tools/test_gaia_v34.py` — **7/7**: 3.0° 예열 1건(r 0.750·max 400·14.0~20.8등) · 6° 요청 0건 · 0.8° 확대 첫 프레임 31ms에 Gaia 별 · 새로고침 뒤 영구 캐시 복원(네트워크 0건) · v3.4 표기 · 콘솔 오류 0.
- 회귀: `tools/test_gaia_fill.py` **18/18**(v3.4 표기로 기대치 정리) · `tools/test_hybrid_gaia.py` **54/54** · `tools/test_learn_v33.py` **120/120** · `tools/test_orientation.py` **8/8** · `tools/test_quiz_live.py` 통과.
- `api/gaia.js` 단위 검증(`tmp/gaia_fast/test_api_js.py`) — 정상 200 · 압축 배열 · s-maxage 86400 · CORS · Heidelberg 실패 시 VizieR 답 · 잘못된 좌표 400 · 상류 전패 502.
- **실서버 전수 점검** (`tools/sweep_v34.py`) — Vercel **모바일 390 · 데스크톱 1280**, GitHub Pages **모바일 390** 세 번 모두 **24/24**:
  수정판 표기 · 오늘 밤 · 라이브 하늘 · 전천 지도 · 도감(천체 52 / 검색 / 별자리 88 / 확장 성도 80 / 퀴즈) · 우주 최고 기록관 · 학습관(+도해 SVG) ·
  뉴스 · 자료관 · 관측 일정 · 관측 명소 · 계산기 · 원리 · 용어사전 · 더보기 · 공유 QR · 모달 3종 — **콘솔·페이지 오류 0건 · 가로 넘침 0px · 크기 0인 요소 0 · NaN/undefined 0**.
  라이브 하늘 실측: 3.0° 에서 선로딩 1건 → 0.8° 첫 프레임 **29ms(모바일) / 19ms(데스크톱)** 에 Gaia 별, 6° 에서 네트워크 **0건**.
- **Edge 캐시 워밍** (`tools/warm_gaia_edge.py`) — M42·M45·M31·M33·북극성·북천극·시리우스·베가·데네브·알타이르·카시오페이아·베텔게우스·리겔·알데바란·오리온의 허리·아크투루스·안타레스·카펠라·M13·M51·M8·M7·M44·M104·M57·M27·M15·M22·Sgr A*·σ Ori **30구역 × r 0.75/0.70** 을 미리 받아 둡니다(히트 0.05~0.2초).

## 2026-11-29 새벽 업데이트 (33) — 🎓 학습관 심화 11단원 · 직접 그린 도해 18종 · 수정판 「v3.3」

학습관 대학 심화 단계에 **천체물리·우주론 심화 11단원**을 새로 넣고, 단원마다 **손으로 그린 SVG 도해 18종**을 붙였습니다. 외부 이미지 없이 인라인 SVG라 오프라인·단일 파일판에서도 그대로 뜨고, 색은 CSS 변수를 써서 레드라이트 모드에서도 대비가 유지됩니다.

### 1) 새 단원 11개 (`learn.js` · `learn-figs.js`)
| 단원 | 핵심 | 도해 |
|---|---|---|
| 🔥 별의 핵융합과 원소의 기원 | p-p 연쇄·CNO 순환·삼중알파, 양파껍질 연소, 철에서 멈추는 이유, r-과정 | `onion-shell` · `binding-energy` |
| 🌑 암흑물질 · 암흑에너지 · 우주의 팽창 | 에너지 수지 68.5/26.5/4.9, 회전곡선·중력렌즈·총알 은하단, Ia형 초신성, 허블 텐션 | `cosmic-budget` · `scale-factor` · `hubble-tension` |
| 🕳️ 블랙홀 | R_s = 2GM/c², 광자구·ISCO, 중력 시간 지연, M87*·Sgr A*, 호킹 복사 | `blackhole` |
| 💫 중성자별 · 펄서 · 킬로노바 | 찬드라세카르·TOV 한계, 축퇴압, 각운동량 보존, 등대 빔, r-과정 | `pulsar-kilonova` |
| 💥 급팽창(인플레이션) | 지평선·편평도·자기홀극 문제, N ≥ 60 e-folds, 양자 요동 → CMB 요동 | `inflation` |
| 🔍 중력렌즈와 아인슈타인 고리 | α = 4GM/(c²b), 아인슈타인 반지름, 강한·약한·미세 렌즈 | `lens-geometry` |
| 🔭 제임스 웹(JWST) | 적색편이와 적외선, L2 150만 km, 5겹 차광막 383 K → 36 K | `jwst-l2` |
| 🛸 페르미 역설 · 드레이크 · 카르다쇼프 | N = R*·f_p·n_e·f_l·f_i·f_c·L, 대여과기, I·II·III형 | `drake` · `kardashev` · `great-filter` |
| ⭐ 항성의 진화 | t ∝ M^−2.5, 8 M☉ 분기, 행성상성운·백색왜성 vs 초신성·중성자별·블랙홀 | `stellar-branch` |
| 🌀 은하의 생성과 진화 | 암흑물질 헤일로 → 원반, 계층적 병합, AGN 피드백, 허블 분류, 안드로메다 충돌 | `galaxy-merge` · `hubble-fork` |
| 🌫️ 성운과 성단 | 진스 불안정성·파편화, 산개 vs 구상성단, 발광·반사·암흑성운, 물질 순환 | `nebula-cycle` · `nebula-types` |

- 단원마다 **한 줄 정의 · 원리 · 핵심 수식 · 더 깊이(3항목) · 수치 표 · 오개념 3개 · 탐구 질문 3개 · 관측 연결**을 갖췄습니다. 두 단원(암흑물질·급팽창)에는 **시간대별 타임라인**도 넣었습니다.
- 대학 심화 단계는 **「관측·측정·항성물리」(기존 16단원) + 「천체물리·우주론 심화」(11단원)** 두 묶음으로 나눴습니다. 기존 단원의 번호·앵커 주소(`#lu-college-1`~)는 그대로입니다.

- **기존 단원 6개에도 새 도해를 연결**했습니다(기존 내용 심화): 「별의 진화와 무거운 원소의 생성」→ 양파껍질, 「H-R도와 별의 진화」→ 항성 진화 분기, 「허블-르메트르 법칙과 우주 팽창」→ a(t) 감속·가속, 「항성 핵융합과 원소의 탄생 — E=mc²」→ 결합에너지 곡선, 「ΛCDM 우주 모형」→ 에너지 수지, 「은하의 구조와 암흑물질」→ 중력렌즈 기하.

### 2) 도해 18종 — 직접 그린 인라인 SVG
- 좌표·수치를 손으로 계산해 그렸고, `viewBox` 밖으로 글자가 넘치지 않는지 테스트가 검사합니다.
- 결합에너지 곡선은 실제 핵 데이터(He-4 7.07 → Fe-56 8.79 → U-238 7.57 MeV/핵자)를 보간해 그렸습니다.
- 허블 텐션 도해는 Planck 67.4±0.5 · DES+BAO+BBN 67.4±0.5 · TRGB 69.8±1.6 · SH0ES 73.0±1.0 을 오차 막대로 표시합니다.
- 블랙홀 도해는 r = 10R_s(5.4% 느림) · 3R_s(22%) · 1.01R_s(10배)의 시간 지연을 함께 보여 줍니다.
- 도해는 모두 `role="img"` + `aria-label` + `figcaption`을 갖습니다.

### 3) 🔢 수정판 표기 `v3.3`
- `APP_RELEASE` 32 → **33**, 화면 표기 `별너울 v3.3`. `sw.js` 캐시 `2026-11-29.03`, `build.py`로 `mobile.html`·`desktop.html`·`별너울지도.html` 재생성.

### 4) ✅ 검증
- **신규** `tools/test_learn_v33.py` **120/120** — 도해 18종 등록·기존 17종 유지, 두 묶음 구조, 11단원 접힘·도해·본문·수치표·오개념, 도해 글자 넘침 없음, 개념 검색 11종, 앵커 주소, 글자 크기, 레드라이트 대비, 기존 단원 6개 도해 연결, 단계별 단원 수(5/6/15/10/25), 콘솔 오류 0.
- 기존 회귀: `tools/test_learn_units.py` · `tools/test_quiz_live.py` · `tools/test_quiz_offline.py` · `tools/test_roll.py` · `tools/test_milkyway.py` · `tools/test_skymap_clean.py` · `tools/test_hybrid_gaia.py` · `tools/test_live_top_safe.py` 통과.
- 단일 파일판(`별너울지도.html`, file://)에서도 도해 18종이 그대로 그려지는 것을 확인했습니다.

### 5) ✅ 실서버 검증 · 배포
- `python3 build.py` 재빌드(수정판 v3.3 (33번째) · 캐시 `2026-11-29.03`) 후 커밋 `876534a`(학습관 확장) · `285820b`(☰ 수정판 표기 기본값) · `05303de`(a(t) 라벨 정리)를 main 에 푸시해 Vercel(`https://byeolneoul.vercel.app`)·GitHub Pages(`https://lucasorange0302.github.io/byeolbam`) 두 곳에 반영했습니다.
- 두 곳 모두 `sw.js VERSION 2026-11-29.03` · `APP_RELEASE 33` · 「별너울 v3.3」, `tools/test_learn_v33.py <주소>` **120/120**(모바일·데스크톱·앵커·검색·레드라이트·도해 포함), `tools/test_learn_units.py` **29/29** 를 실서버에서 확인했습니다.
- 스크린샷: `screenshots/learn33/` — `final-vercel-m-unit.png` · `final-vercel-d-unit.png` · `final-vercel-scale-factor.png` · `final-pages-*` · 단원별 도해 `fig-*-390.png` · `fig-*-1280.png`

## 2026-11-29 새벽 업데이트 (32) — 🌌 12~14등 Gaia 전천 타일(150만) · 2°~12° 대기 0초 · 가로모드 각도 · 중앙 천체 인식 · 수정판 「v3.2」

### 1) 🌌 12~14등 Gaia DR3 전천 타일 — `assets/data/gaia14/` 288칸 · 별 1,500,008개 (`deep.js` · `app.js`)
- ARI Heidelberg TAP(`gaia.ari.uni-heidelberg.de/tap/sync`)에 **ADQL 폴리곤 + `random_index` 표본**으로 전천을 받았습니다. `phot_g_mean_mag > 12.0 AND <= 14.0`, 24×12 = **288칸(15°×15°)**, 타일당 평균 5,208개(중앙값 2,706 · 최대 45,364 = 은하 중심).
- 실측: 12~14등 Gaia 별은 전천 **약 1,190만 개**(표본 100여 곳 밀도 측정). 그래서 `random_index` 로 **18.3% 표본**을 받고(source_id 해시로 균일하게 다시 60% 추림) 최종 **150만 개 / 32.1MB** 로 맞췄습니다 — 한 칸 중앙값 57KB, 최대 968KB(은하 중심).
- 파일 형식 `{"k","ra0","ra1","d0","d1","n","v":1,"enc":"b16","s":"<base64>"}` — 별 하나 **16바이트**(ra 3 · dec 3 = 0.0001°=0.36″, 등급 1 = 0.01등, BP−RP 1 = 0.02등, source_id 8). `atob` 으로 풀어 `[ra, dec, mag, bp_rp, 'Gaia DR3 <id>', 'g:<id>', id]` 로 만들어 기존 타일과 같은 모양으로 그립니다(BigInt 없이 16비트 림브로 64비트 → 십진 문자열).
- `deep.js`: 1단계(HYG 5~12등 144칸)와 **별도 층**으로 `ensure14`·`loadTile14`·`decode14`. 한계 등급이 12.2등을 넘을 때만(시야 ≲ 10°) 요청하고, `?v=20261129.02` 캐시 버스터를 붙였습니다. `starsIn()` 은 두 층을 합쳐 등급순으로 돌려줍니다.
- `app.js`: 12~14등 타일 별은 **Gaia 위계(0.30~0.85px)** 로 그리고 1.2등 smoothstep 페이드인 — 실시간 Gaia(14등 아래)와 한 카탈로그처럼 이어집니다. 누르면 `Gaia DR3 <id>` 카드가 열립니다.
- **효과**: 2°~12° 구간에서 네트워크 대기가 **0초**(로컬 타일), 3.7°/6° 시야에서 화면 위아래·좌우 끝까지 채워집니다.

### 2) ⏱ 실시간 Gaia 는 **1.2° 이하 초고배율 전용**으로 (`deep.js` · `app.js`)
- 예전에는 20°(그리고 fov ≤ 12° 넓은 배경 원뿔 r 5°·900개)에서 실시간 조회를 걸어 **7~8초** 대기가 2°~12° 구간을 덮었습니다. 이제 `LIVE_GAIA_FOV = 1.2`, 조회 반경 상한 `GAIA_R_MAX = 0.7°`, 등급 범위 **14.0~20.8등**뿐입니다.
- 넓은 배경 원뿔 예열(`warmGaia`)은 **폐지**(`GAIA_WARM_FOV = 0`) — 요청 0건을 테스트로 고정했습니다.
- 한계 등급 곡선: **1.2° = 14.0등 → 0.6° 15.1 → 0.1° 17.95 → 1′ 20.8등**(1.2° 아래에서만).

### 3) 🌌 전천 지도 은하수 — 해상도 2배·알파 곡선 완화 (`app.js` `mapTexPx` · `mapTexture`)
- 제보 `IMG_2600` "3.5× 확대하면 뭉개지고 하얀 얼룩·구름 덩어리 같다". 지도는 CSS `scale(3.5)` 로 확대되므로 지름 **R×4.4(최대 880px)** 로 샘플링합니다(390px 폰에서 818px, 이전 160~460px).
- 알파를 선형 `(lum−4)/12` → **smoothstep(2.5~20)** 으로 넓혀 밝은 매듭의 계단 경계를 없애고, 흰색 +15 대신 **푸른 기운(+3/+5/+9)** 만 얹어 띠가 하얗게 뜨지 않게 했습니다. 픽셀마다 ±1.5 디더로 띠(banding)를 지웁니다.
- 비용: 첫 생성 123ms · 452KB PNG(캐시 8장, 같은 시간대는 0ms). `test_milkyway.py` 22/22.

### 4) 🧭 가로↔세로 전환·트래킹 중 롤 (`app.js` `screenAngleDeg` · `syncScreenAngle` · `trackApply`)
- `screenAngleDeg()` 를 **0/90/180/270 정규화**(−90·0.0 표기 대비)로 바꾸고, `orientationchange`·`screen.orientation change`·`resize` 에서 `syncScreenAngle()` 이 **롤을 즉시** 새 화면 기준으로 맞춥니다(기존 저역통과만 기다리면 90° 기운 채 수 초 동작).
- 트래킹 중 롤 드리프트: 멈춰 있을 때(`gate > 0.5`)는 **중력에서 얻은 오일러 자세의 롤**을 기준으로 삼아 자이로 적분에 쌓인 시선축 오차를 같은 저역통과·데드존으로 걷어냅니다.
- 검증: 신규 `tools/test_orientation.py` **8/8** — 세로 롤 0 · 화면만 90° 회전 시 롤 즉시 90°(방위·고도 불변) · 기기까지 90° 돌린 실제 가로 전환에서 롤 0.16° · 세로 복귀 롤 0 · 정지 4분 롤 드리프트 0.06°(최대 0.23°) · 콘솔 오류 0.

### 5) 🎯 「시야 중앙」이 태양·금성·목성만 천체로 인식하던 문제 (`app.js`)
- 제보 "천체를 중앙 원에 맞춰보세요가 태양 금성 목성과 같은 주요 천체들만 천체라 하니 이상해". 원인은 중앙 판정 후보(`inView`)에 **행성·달·태양·도감·주별만** 들어가고 확장 성도·12~14등 타일·Gaia 별은 빠져 있던 것.
- 이제 `live.hits` 에 들어온 모든 확장/Gaia 별(중심 60px 이내)을 후보로 넣고, 확장 별에는 `gaia:<id>` / `deep:ra/dec` 키를 붙여 **누르면 바로 정보 창**이 열립니다. 겹치면 ① 이름 있는 천체(태양·달·행성·도감·이름 있는 별) ② 밝은 천체 순. 카드에는 `Gaia DR3 …4567890` 처럼 줄인 이름을 씁니다.

### 6) 🔢 도감 52 · 퀴즈 48 로 갈리던 표기 (`app.js` · `quiz.js` · `index.html`)
- 제보 "도감에서 전체 수가 52개라 하는거 이상해" / "퀴즈엔 대표 천체 48개래". 필터 결과만 `52개 천체` 로 보여 전체 도감으로 오해하게 했고, 퀴즈는 `48종` 이 하드코딩돼 있었습니다(실제 대표 도감은 **52종**, 전체 도감 **2,571종**).
- 도감 탭: **`대표 52종 · (지금 N개 표시) · 전체 도감 2,571종 · 등급이 밝은 순`**. 퀴즈 범위 칩도 같은 원본(`SKY_DATA.catalog`)에서 세어 **52종 / 2,571종** 으로 표기(둘 다 52종으로 일치).

### 7) 📝 페이지 머리글 문구를 v3.2 기능에 맞게 (`index.html`)
- 오늘 밤·라이브·전천 지도·도감 머리글을 짧고 정확하게 다듬었습니다(도감: "대표 천체 52종과 하늘 전체 도감 2,571종, IAU 별자리 88종… 천체·별자리·퀴즈·확장 도감", 전천 지도: 은하수·별·행성·달 클릭 → 고도·방위·출몰 + 밤새 재생).

### 8) ✅ 검증 (로컬)
- `tools/test_gaia_fill.py` **18/18**(v3.2 로 개편: 3.7°/6° 타일 채움·네트워크 0건, 0.8° 실시간 Gaia 반경 0.5037°, 12° 한계 11.4등, 1.2°=14.0→1′=20.8등, r 5° 예열 0건, v3.2 표기)
- `tools/test_hybrid_gaia.py` **54/54** · `tools/test_milkyway.py` **22/22** · `tools/test_skymap_clean.py` **15/15** · `tools/test_roll.py` 4/4 · `tools/test_orientation.py` **8/8**
- 회귀: `tools/test_quiz_offline.py`·`tools/test_live_*` 등 기존 세트 그대로.

### 9) 🔢 수정판 표기 `v3.2`
- `APP_RELEASE` 31 → **32**, 캐시 `2026-11-29.02`, `mobile.html`·`desktop.html`·`별너울지도.html` 재생성.

## 2026-11-29 새벽 업데이트 (31) — 🏆 퀴즈 온라인 랭킹(Supabase) · 폰을 기울여도 지평선 고정 · 전천 지도 은하수 텍스처 · 수정판 「v3.1」

### 1) 🏆 퀴즈 — 종목별 온라인 전체 랭킹 + 내 기기 최고 기록 (`quiz.js` · `styles.css` · Supabase)
- Supabase 무료 프로젝트 **`byeolneoul-quiz`**(프로젝트 ID `plwiefzmfqsfsriohzpd`, 리전 서울 `ap-northeast-2`)에 `quiz_scores` 테이블을 만들고 **RLS 를 켰습니다**. 프론트엔드에는 **anon(publishable) 키만** 들어가고 `service_role` 키는 레포·화면 어디에도 넣지 않았습니다.
- **종목(mode_key) = 범위 × 난이도 × 문제 수** — 3×3×5 = **45종목**을 따로 매깁니다(예 `basic|easy|10`, `all|hard|20`). 범위는 `basic`(대표 도감) · `catalog`(도감+88별자리) · `all`(전체 도감), 난이도는 `easy` · `medium` · `hard`, 문제 수는 5·10·20·50·100.
- **순위 = 점수 높은 순 → 풀이 시간 짧은 순 → 먼저 등록한 순.** DB 인덱스 `(mode_key, score desc, duration_ms asc, created_at asc)` 그대로 씁니다.
- **퀴즈 인트로**: 지금 고른 종목의 **내 기기 최고 기록(점수 · 걸린 시간 · 등록일)** 과 **온라인 TOP 20**(↻ 새로고침) 을 함께 보여 줍니다. 범위·난이도·문제 수를 바꾸면 카드가 그 종목으로 바로 바뀝니다.
- **결과 화면**: 점수·걸린 시간·문제당 시간 + **닉네임 입력 → 랭킹에 등록**. 등록하면 그 자리에서 내 순위(전체 100위 안까지)와 TOP 20 이 갱신되고 내 행이 강조됩니다. 같은 설정의 최고 기록도 결과 화면에 그대로 표시됩니다.
- **서버 쪽 방어(RLS + CHECK)** — 닉네임 1~16자, `0 ≤ score ≤ total`, `total ∈ {5,10,20,50,100}`, `duration_ms ≥ total × 300`, `scope ∈ (basic,catalog,all)`, `difficulty ∈ (easy,medium,hard)`, `mode_key = scope|difficulty|total`, `created_at ≤ now() + 2분`. 조건을 어긴 INSERT 는 **401 `row-level security policy` 위반**으로 거부됩니다(실측 확인).
- **화면 쪽 방어** — 닉네임 검사(빈 값·17자 이상 거부, 공백 정리, 부적절한 말·초성 욕설·운영자 사칭 필터), **한 판에 한 번만 등록**, 같은 점수·시간은 10분 동안 중복 차단, 등록 중 버튼 잠금.
- **오프라인·단일 파일판(file://)·서버 장애**: 네트워크를 아예 건드리지 않고 랭킹 영역만 안내 문구로 바뀝니다. **퀴즈 진행과 내 기기 최고 기록은 그대로** 동작합니다.
- 문제 범위 「전체 도감」 칩에 **`확장 성도·Gaia 미포함`** 을 작은 글씨로 적어, 퀴즈 문제가 기본 도감 2,571종에서 나온다는 것을 분명히 했습니다.
- 검증: `tools/quiz_rank_check.py` **21/21**, `tools/test_quiz_offline.py` **7/7**.

### 2) 🧭 폰을 옆으로 돌려도 지구의 지평선이 같이 돌아가던 문제 (`app.js` `camBasis` · `rollFromQuat`)
- 실기기 제보 "핸드폰을 옆으로 돌릴때 지구의 지평선이 같이 돌아가". 원인은 화면 기준틀이 **방위·고도만으로** 만들어져, 기기의 롤(화면 기울기)이 하늘에 전혀 반영되지 않은 것이었습니다(수동 드래그에서는 그것이 맞지만, 센서 추적에서는 틀립니다).
- `camBasis(az, alt, roll)` 로 **시선(fwd) 둘레 회전**을 받게 하고, 센서 추적 중에는 `track.q`(기기 자세)에서 **화면 위 벡터**를 뽑아 `rollFromQuat()` 으로 실제 기울기를 계산합니다. `screen.orientation.angle` 도 반영해 가로로 눕혀도 맞습니다.
- 방위·고도와 같은 **데드존(0.3°)·저역통과·프레임당 최대 각속도(5°)** 로 부드럽게 따라가고, **천정·천저 근처에서는 방위와 같이 롤도 재웁니다**(`polarGain`) — 그 자리에는 지평선이 없고 방위가 특이점이라 롤 기준도 함께 흔들리기 때문입니다.
- 센서를 끄면 **롤이 부드럽게 0으로 돌아와**(약 0.35초) 지평선이 다시 수평이 됩니다. 수동 드래그는 늘 roll 0.
- 검증: `tools/test_roll.py` 4/4 (기준 자세 롤 0° · 50° 기울이면 화면 위가 기기 위와 0.8° 안쪽으로 일치 · 시선 이동 0.00° · 센서를 끄면 롤 0 복귀), `tools/test_live_motion.py` **10/10**(천정 급변 0.00° 포함).

### 3) 🌌 전천 지도의 은하수를 라이브 뷰와 같은 텍스처로 (`app.js` `MW.paintMap` · `mapTexture`)
- 제보 "전천지도는 아직 은하수가 가식적이네". 라이브 뷰는 `.19` 에서 은하좌표 파노라마 텍스처를 픽셀 샘플링해 그리는데, 전천 지도만 **10겹 반투명 SVG 다각형 띠**를 겹쳐 그려 경계선이 인위적으로 보였습니다.
- 지도도 같은 텍스처를 **천정 중심 방위각·거리 투영의 역변환**으로 오프스크린 캔버스(지름 픽셀, 160~460)에 픽셀 샘플링해 `toDataURL()` 한 장으로 만들고, `<g clip-path="url(#mwClip)">` 안에 `<image>` 로 넣습니다. 팽대부·별구름·먼지 띠·암흑대가 라이브 뷰와 같은 결로 나옵니다.
- SVG `<image>` 는 `lighter`(더하기) 합성을 못 하므로, 밝은 곳은 불투명·아주 옅은 가장자리만 알파로 부드럽게 사라지게 해 라이브와 같은 세기로 얹었습니다(빨간 야간 모드도 붉은 텍스처).
- 성능: `위도|경도|10분 단위 jd|색 모드|크기` 키로 캐시(최대 8장). 첫 생성 **31~39ms**, 같은 시간대 재렌더는 캐시 적중(0ms). 미세 잔별 path 는 그대로 유지.
- 검증: `tools/test_milkyway.py` **22/22**(지도 은하수 = 텍스처 이미지 + 픽셀 5만여 개, 띠 밝기·암흑대·줄무늬 없음), `tools/test_skymap_clean.py` 통과, 실서버 스크린샷.

### 4) 🔢 수정판 표기 `v3.1`
- `APP_RELEASE` 30 → **31**, 화면 표기는 `별너울 v3.1`(10으로 나눈 소수 한 자리 — 32 → v3.2 …). `sw.js` 캐시 `2026-11-29.01`, `mobile.html`·`desktop.html`·`별너울지도.html` 재생성.

### 5) ✅ 검증 (로컬 · 실서버)
- **신규** `tools/quiz_rank_check.py` **21/21** — 인트로 최고 기록·랭킹 카드, 종목 전환, 확장 성도·Gaia 고지, 걸린 시간, 내 기기 최고 기록 저장, 부적절 단어·빈 값·17자 거부(서버 요청 0건), 등록 → 내 순위·내 행 강조 → 새로고침 유지, 콘솔 오류 0.
- **신규** `tools/test_quiz_offline.py` **7/7** — 단일 파일판(file://)에서 랭킹만 안내 문구, 네트워크 요청 0건, 퀴즈·최고 기록 정상.
- **신규** `tools/test_roll.py` 4/4 · `tools/test_live_motion.py` **10/10**(천정 급변 0.00°).
- `tools/test_milkyway.py` **22/22**(지도 은하수 = 텍스처 이미지·픽셀 5.5만) · `tools/test_skymap_clean.py` **15/15** · `tools/test_hybrid_gaia.py` **54/54** · `tools/test_live_top_safe.py` **26/26**.
- 실서버 `tools/test_quiz_live.py` — Vercel·GitHub Pages 두 곳 모두 **11/11**(등록 → 현재 순위 → 새로고침 뒤 TOP 20 유지, 콘솔 오류 0).
- DB 실측: `score > total` INSERT 는 **401 `row-level security policy` 위반**으로 거부. 검증용으로 넣었던 행은 모두 지워 표를 비워 두었습니다.
- 스크린샷: `screenshots/quiz-rank/` (`live_intro_rank.png` · `live_result_form.png` · `live_map_mobile.png` · `live_map_desktop.png`).

### 6) ✅ 배포
- `python3 astronomy-site/build.py` 재빌드(수정판 v3.1 (31번째) · 캐시 `2026-11-29.01`) 후 커밋 `c2022c8` 을 Vercel(`https://byeolneoul.vercel.app`)·GitHub Pages(`https://lucasorange0302.github.io/byeolbam`)에 반영, 두 곳 모두 `sw.js VERSION 2026-11-29.01`·`별너울 v3.1` 확인.

## 2026-11-29 새벽 업데이트 (30) — 🌌 Gaia 축소 빈 공간·가운데 섬 · 조회 속도(포괄 캐시·미러 경쟁·예열) · 별빛 순차 표시 · 수정판 표기 「v3.0」

### 1) 🌌 `1°` 에서 `3.7°` 로 갑자기 축소하면 **가운데 작은 원 안에만** Gaia 별이 뭉치고 주변이 비던 문제 (`deep.js`, `app.js`)
- 실기기 제보(`IMG_2597`, `3.7°`·"Gaia DR3 조회 중…"): 화면 중앙 반지름 0.5~0.8° 원 안에만 별이 모이고 나머지는 텅 비었습니다.
- 원인은 세 겹이었습니다.
  1. `gi.list` 가 **직전 고배율에서 받은 좁은 원뿔 하나**만 들고 있어, 넓은 원뿔 응답이 올 때까지 옛 원뿔이 가운데 섬처럼 그려졌습니다(값: 그때 0.63° 원뿔).
  2. 조회 반경이 **화면 대각보다 작았습니다**. 세로 폰(390×844)에서 세로 반화각은 `fov/2`, 대각 반경은 `fov×0.55` — `3.7°` 면 2.04° 가 필요한데 2.5° 상한이 붙어 있었고, 게다가 예전 식 `fov×1.15` 는 세로 폰에서 필요한 것의 2배를 받아 별이 얇게 퍼졌습니다.
  3. 확장 성도(로컬 타일)도 `fov×1.35`(≈5°) 반경의 타일을 **이름 순서대로 8장**만 받아, 화면 밖 타일부터 채우느라 화면 안이 23개뿐이었습니다.
- 고친 것:
  - **화면 대각 반경** `liveSkyRadius(fov)` — 입체 투영 `r = kS·tan(θ/2)` 에서 화면 네 귀통이의 θ 를 정확히 풀어 10% 여유를 더합니다(`3.7°` 2.24° · `1°` 0.60° · `6°` 3.71°). Gaia 조회 반경 상한도 2.5° → **6°** 로 넓혔습니다.
  - **넓은 배경 원뿔 예열** — `fov ≤ 12°` 로 들어오는 순간 `r 5°·11.5~15등·최대 900개` 원뿔을 백그라운드로 받아 둡니다(`warmGaia`). 화면용 목록과 분리된 요청이라 지금 보이는 별을 건드리지 않습니다.
  - **덮는 캐시를 먼저 깔기** — 지금 그리는 원뿔이 화면 반경의 0.55배보다 좁으면, 현재 시야를 **완전히 포함하는** 더 넓은 캐시를 찾아 즉시(0ms) 깝니다. 그래서 축소하는 그 프레임에 화면이 이미 고르게 차 있습니다.
  - 캐시가 아직 없을 때만, 좁은 원뿔을 **가장자리 30%에서 부드럽게 지워**(smoothstep) 딱딱한 원형 '섬'으로 보이지 않게 했습니다.
  - 로컬 타일은 **가까운 타일부터** 받도록 거리순으로 정렬했습니다(`deep.js ensure`).
  - Gaia 응답이 도착하면 70ms 디바운스를 거치지 않고 **바로 한 프레임** 다시 그립니다(`emit('gaia')` → `kickLive()`).

### 2) ⚡ Gaia DR3 조회를 더 빠르게 — 0ms 포괄 캐시 · 1.2초 미러 경쟁 · 예열 (`deep.js`)
- **0ms 포괄 캐시**: 이미 받은 구역은 물론, **현재 시야를 완전히 덮고 필요 등급 상한도 충분한** 캐시가 있으면 네트워크 요청 없이 그 캐시로 바로 그립니다. (축소→확대를 오가도 즉시. 지난 시야의 원뿔이 남아 있던 문제도 함께 고쳤습니다 — 캐시 확인을 '실패 쿨다운'보다 먼저 하도록 순서를 바꿨습니다.)
- **1.2초 미러 경쟁(Hedged request)**: 1순위 VizieR(`vizier.cfa.harvard.edu`)가 1.2초 조용하면 2순위(`vizier.cds.unistra.fr`)도 **병렬로** 띄우고 먼저 성공한 응답을 채택, 진 요청은 즉시 끊습니다. 서버가 붐벼 2~13초로 흔들리는 날 체감 대기가 절반 가까이 줄어듭니다(검증에서 1.79초).
- 요청 컬럼은 이미 최소였습니다 — `Source,RA_ICRS,DE_ICRS,Gmag,BP-RP,Plx`(ID·좌표·등급·색·시차)만 받습니다. 여기에 **반경별 상한**을 두어 좁게 볼수록 촘촘하게(≤0.8° 400개 · ≤1.6° 600개 · 그 밖 900개) 받습니다.
- 예열은 `fov ≤ 12°`(Gaia 표시 경계 `10°`보다 한 박자 먼저)에서 시작합니다.

### 3) 🌟 확대할수록 별이 **등급 순서대로** 서서히 — 경계 10° = 11.5등 (`app.js`)
- 남현님 제보 "확장된 별들이 일정 각도에서 확 나타나기보단 밝기 등급에 맞춰 순차적으로" · "스텔라리움도 확대할수록 별의 투명도를 점점 진하게".
- 예전 Gaia 한계 등급은 65° 기준 로그 곡선을 그대로 써서 **경계 10° 에서 이미 11.9등** — 들어서는 순간 11.5~13등이 우르르 떴습니다. 이제 **경계 10° 에서 정확히 11.5등**에서 시작해 시야가 절반이 될 때마다 +1등: `10° 11.5 · 6° 12.2 · 3.7° 12.9 · 1° 14.8 · 15′ 16.8 · 1′ 20.7`.
- 각 별의 알파에 **smoothstep 페이드**를 곱했습니다 — Gaia 는 한계 등급 아래 `1.2등` 폭, 로컬 확장 성도는 `1.45등` 폭(예전 1.0~2.0등 선형). 한계에 막 걸린 별은 알파 0에서 시작해 확대할수록 진해지고, 알파 0.03 미만은 그리지도 세지도 않습니다.
- 경계에서 응답이 왔는데 보이는 별이 없을 때 "응답 없음"으로 잘못 안내하던 문구도 "한계 11.5등(확대하면 떠오릅니다)"으로 고쳤습니다.

### 4) 🏷️ 지금 보고 있는 수정판 표기 — `별너울 v3.0`
- `☰ 더보기` 맨 아래(공유 영역 아래)와 공유 카드(QR·주소 아래)에 **`별너울 v3.0`** 을 작게 표시합니다. 값은 `app.js` 의 `APP_RELEASE`(누적 배포 번호 30) 하나로 관리하고 `v3.0` 처럼 `앞자리.끝자리` 로 찍습니다(30 → v3.0, 31 → v3.1). `build.py` 가 빌드할 때 `수정판 v3.0 (30번째) · 서비스 워커 캐시 2026-11-28.21` 을 함께 찍어 두 번호가 같은 배포인지 확인합니다.

### 5) ✅ 검증 (로컬 · 실제 브라우저 · 신규 `tools/test_gaia_fill.py` 18/18)
- 균일한 **합성 Gaia 카탈로그** 목(300개/제곱도)으로 답하게 해 화면 끝까지의 분포를 수치로 쟀습니다.
  - `A-1` 라이브 1° — Gaia 148~164개가 세로 100%·가로 102% 덮음(예전에는 0.5~0.8° 원).
  - `A-2` **1° → 3.7° 갑자기 축소 0.26초** — 넓은 배경 원뿔(r 5°, 900개)이 곧바로 이어 받아 세로 96~98%를 채움. **가운데 섬 없음**.
  - `A-3` 3.7° 조회 완료 — 380~410개·세로 101%·가로 103%. `B-1` 6° — 383~404개·세로 100%(조회 반경 3.71°).
  - `C-1` 이미 받은 원뿔 재요청 — 새 네트워크 요청 **0건**, 캐시 히트로 즉시.
  - `D-1` 1순위 미러가 답하지 않아도 **1.79초**에 2순위가 응답(경쟁 간격 1.2초).
  - `E-1` `fov ≤ 12°` 예열 요청(`-c.rd=5.0000`) 발생.
  - `I-1~3` 한계 등급 11.5 → 12.24 → 12.93 → 14.82, 경계 10° 에서 **0개**, 한계 근처 페이드 0.0→0.5→1.0.
  - `F-1~2` 더보기 하단·공유 카드 **`별너울 v3.0`**. `G` 콘솔 오류 0.
- 회귀: `test_hybrid_gaia.py` **54/54**, `test_skymap_clean.py` **15/15**, `test_live_top_safe.py` **26/26**, `test_milkyway.py` **22/22**, `test_live_extras.py` 27/29 — 실패 2건은 배포본(`.20`)에서도 같은 결과인 기존 실패(48° 전체 도감 후보 수가 시각에 따라 달라짐)와 이 환경에서 `vizier.cds.unistra.fr` 가 막혀 생기는 CORS 콘솔 오류입니다. `test_live_inertia.py` 의 320/1280·단일 파일판 실패도 배포본에서 동일(헤드리스 터치 환경).
- 스크린샷: `tools/out/gaia-fill-1deg.png` · `gaia-fill-37-mid.png`(축소 0.25초) · `gaia-fill-37-done.png` · `version-more-menu-bottom.png` · `version-share-card.png`.

### 6) ✅ 배포
- 서비스 워커 캐시 `2026-11-28.20` → **`2026-11-28.21`**, `python3 astronomy-site/build.py` 재빌드(모바일판·데스크톱판·단일 파일판 동기화) 후 Vercel·GitHub Pages 두 곳에 반영.

## 2026-11-29 새벽 업데이트 (29) — 🗺️ 전천 지도 초록 딥스카이 제거 · Gaia 별 크기 위계 · 추적 OFF 2건 · 시야 중앙 반경

### 1) 🗺️ 전천 지도에서 초록 딥스카이(성운·은하·성단) 표시를 뺐습니다 (`app.js` `renderSkyMap`)
- 실기기 3.5× 스크린샷(`IMG_2594`)에서 지도가 **초록 타원·원·점 600여 개와 이름표**로 덮여 별·별자리를 가렸습니다. 남현님 요청 "전천지도에서는 이거 너무 복잡하니까 초록색으로 표시된거 다 생략하자".
- 지도에서 지운 것: 대표 딥스카이 마커(`mag ≤ 6.5` 원), 확대 단계(1.5×/2.4×/3.2×)별로 더 그리던 **타원·점선원·십자원·사각형**(최대 12.5등, 632+2,571종), 딥스카이 이름표 10개, `data-sky="dso:"`·`data-sky="wide:"` **클릭 히트 영역**.
- 남긴 것: **은하수(텍스처 띠·팽대부·암흑대) · 별 1,643개의 실제 색·크기 · 별자리 선 88종과 이름 · 행성 · 달 · 천정점 · 방위 눈금 · 30°/60° 고도선**. 별·별자리·행성·달을 눌러 정보를 보는 동작은 그대로입니다.
- **딥스카이는 라이브 뷰(`drawLive`)에만** 있습니다(확장 성도·Gaia 포함, 이번에도 그대로). 지도 머리글 설명 문구에서도 `성운` 언급을 빼("모든 별과 행성·달을 누르면") 지도에 없는 것을 안내하지 않게 했습니다(`index.html`).
- 덤으로 성능: 지도는 확대해도 내용이 같아졌으므로 **배율이 바뀔 때마다 SVG 1,600여 개를 다시 그리던 경로를 없앴습니다** — 확대·이동은 CSS transform 만으로 처리합니다(`smz.layer` 재렌더 제거).

### 2) 🌌 Gaia DR3 별이 너무 크고 기존 별과 비슷하게 보이던 문제 (`app.js` `drawDeepLive`)
- 실기기 제보 "가이아 별들 크기가 너무 크고 기존 별들이랑 너무 비슷하게 보여" / "조금 옅게 만들거나 더 작게 실제 크기 비율만큼 줄여도 될것같아".
- 원인: Gaia 별이 로컬 확장 별과 **같은 `deepStarShape()`** 를 썼습니다. 1° 시야에서 한계 15~18등이면 12~13등 Gaia 별이 `dm≥3.5` 에 걸려 **코어 1.55~2.6px + 후광** — 1~4등 주별(3.0px)과 구분이 안 됐습니다.
- **Gaia 전용 `gaiaStarShape(mag)`** 를 새로 만들어 **후광 없이 0.30~0.85px · 알파 0.22~0.58** 의 등급 비율 점으로만 그립니다(확대해도 커지지 않음):
  - `11.5~14등` 0.85~0.78px · α 0.58~0.52 / `14~17등` 0.55~0.45px · α 0.40~0.34 / `17~20.8등` 0.40~0.30px · α 0.30~0.22. 한계 등급 0.8등 이내는 추가로 0.7~1배 옅게.
- 로컬 확장 별(≤12등)도 1° 이하 초고배율에서 무한정 커지지 않게 **2.4px 상한**(`DEEP_LOCAL_R_MAX`)을 뒀습니다. 이제 위계가 분명합니다 — **1~4등 주별 1.05~3.0px > 로컬 확장(≤12등) ≤2.4px > Gaia ≤0.85px**.
- 검증용 `LiveSky.deepShape(kind, mag)` 를 열어 등급별 반지름·알파를 그대로 확인할 수 있습니다.

### 3) 🧭 실시간 추적 OFF — 버튼 불빛 잔류 · 시야 점프 (`app.js`, `styles.css`)
- 실기기 제보(`IMG_2595`) "센서를 껐습니다 토스트는 뜨는데 🧭 추적 버튼 불빛이 안 꺼짐" + "추적을 끄면 예전에 손으로 보던 위치로 시야가 튐".
- **시야 점프 원인**: 추적 중에는 `trackCorrect/trackApply` 가 `live.az/alt` 만 움직이고, `liveTick` 이 부드럽게 따라가는 `live.targetAz/targetAlt` 는 **마지막 수동 드래그 위치에 그대로** 남아 있었습니다. 센서를 끄면 `kickLive()` → `liveTick` 이 그 옛 좌표로 시선을 끌어당겼습니다. 이제 `trackStop()` 과 `disableSensor()` 에서 **`targetAz/Alt = 지금 az/alt`** 로 맞춰, 끄는 순간 보던 하늘이 그대로 유지됩니다.
- **불빛 원인**: `setSensorUi()` 는 두 버튼(`#liveTrackBtnQ`·`#liveSensorBtn`)을 함께 맞추고 있었지만, (a) `disableSensor()` 가 `live.sensor` 가 이미 false 면 즉시 빠져나가 상태를 안 맞췄고, (b) iOS 는 **탭한 버튼에 `:hover` 를 붙여 둬서** `.lq-btn:hover` 의 금색 테두리가 켜짐처럼 남았습니다. 이제 `disableSensor()` 가 버튼 클래스·`aria-pressed` 를 직접 한 번 더 맞추고 `blur()` 로 포커스도 풀며, `:hover` 색은 **`@media (hover: hover) and (pointer: fine)`** 안으로 넣어 터치 기기에서 남지 않게 했습니다.

### 4) 🎯 '시야 중앙' 판정 반경이 중앙 초록 원보다 훨씬 넓던 문제 (`app.js`)
- 실기기 제보(`IMG_2596`) "90° 시야에서 화성이 초록 조준원 밖 멀리 있는데도 시야 중앙 [화성]".
- 원인: 후보 판정이 `nearest.d < Math.min(W, H) * 0.42` — 390px 폰에서 **반지름 164px** 까지 '중앙'이었습니다. 실제 중앙 조준원은 반지름 9px(눈금 15px)입니다.
- 이제 **`LIVE_CENTER_HIT = 20px`**(조준원 + 손가락 여유) 안에 들어온 천체만 `시야 중앙 [이름]` 으로 표시하고, 원 안이 비면 `시야 중앙 — 남서 47° (천체를 중앙 원에 맞춰 보세요)` 안내로 돌아갑니다.

### 5) ✅ 검증 (로컬 · 실제 브라우저)
- **신규 `tools/test_skymap_clean.py` 15/15** — ①전천 지도 1×·3.5× 에서 초록 DSO 마커·이름표·히트 0개(별 이름 10·별자리 이름 18·행성 6은 그대로) ②라이브 1° 에서 Gaia 58개·확장 별 그대로, Gaia 0.30~0.85px·α≤0.58·후광 없음, 로컬 확장 > Gaia ③중앙 8px→시야 중앙, 30px→아님 ④추적 ON/OFF 불빛·`aria-pressed` 동기화, 방위·고도 유지(200°/40° 로 안 돌아감) ⑤콘솔 오류 0.
- 회귀: `test_hybrid_gaia.py` **54/54**, `test_live_top_safe.py` **26/26**, `test_milkyway.py` **22/22**, `test_live_extras.py` 28/29, `test_skymap_allstars.py` 21/29, `test_skymap_dynamic.py` — 실패 항목은 **배포본(Vercel)에서도 같은 결과**로 이번 변경과 무관한 기존 실패입니다(5등급 이하 별 탭 좌표·태양이 지평선 아래일 때 유도등).
- 스크린샷: `screenshots/skymap-clean/skymap-1x.png` · `skymap-3.5x.png` · `live-1deg.png`.

### 6) ✅ 배포
- 서비스 워커 캐시 `2026-11-28.19` → **`2026-11-28.20`**, `python3 astronomy-site/build.py` 재빌드 후 Vercel·GitHub Pages 두 곳에 반영.

## 2026-11-29 새벽 업데이트 (28) — 🌌 은하수 파노라마 텍스처(줄무늬 제거) · 별 실제 색·원근감 · 달/행성 비율 · QR 공유 · 날씨 400

### 1) 🌌 은하수 — '얼룩말 줄무늬'를 없애고 스텔라리움처럼 은은한 구름결로 (`app.js`)
- 실기기 비교 사진(`IMG_2584` 별너울 / `IMG_2585` 스텔라리움)에서 **43겹 위도 띠의 경계가 날카로운 일자 줄무늬**로 드러났습니다. 경계를 지우려고 쓰던 `ctx.filter='blur()'` 를 iOS Safari 가 무시해 계단이 그대로 남은 탓입니다. 밝기도 스텔라리움보다 훨씬 밝았습니다(띠−띠밖 휘도차 99).
- **직선 폴리곤·블러를 완전히 버리고 은하좌표 파노라마 텍스처로 바꿨습니다.** 앱을 열 때 한 번만 `1536×384`(은하경도 0.234°/px · 위도 0.469°/px) 텍스처를 굽습니다:
  - **① 밑바탕** — `PROFILE(b)`(좁고 밝은 핵 + 넓게 번지는 날개 두 항) × `lonBright(l)` 에 은하경도로 길게 늘인 fBm(값 잡음 3옥타브)을 곱한 저해상도 필드를 부드럽게 확대.
  - **② 빛덩이·별구름** — 모델의 1,227개 빛덩이 + 1,298개 별구름 알갱이를 실제 은하경도·위도에 `lighter` 로 얹습니다(중심부는 따뜻한 205,185,160 · 원반은 푸른 145,175,225).
  - **③ 암흑대** — 큰 틈(Great Rift) 8줄을 `multiply` 로 깎아 은하수를 두 갈래로 가릅니다.
  - **④ 구름 결** — `overlay` 로 밝기의 곱셈 무늬를 얹어 사진의 거친 입자를 만듭니다(암흑대 뒤에 얹어 먼지 띠 가장자리도 입자로 풀어 줍니다).
  - **⑤ 레드라이트** — 같은 텍스처를 붉은 톤으로 옮겨 둡니다(푸른 빛이 섞이지 않아 암순응이 유지됩니다).
- 매 프레임은 **1/4 해상도(98×211) 픽셀마다 화면 광선을 적도 단위벡터로 되돌리고 은하좌표로 바꿔 이중선형 보간으로 읽은 뒤 한 번에 확대**해 얹습니다(굽기 70~85ms 1회 · 프레임 1.8~2.3ms). 지평선 아래·낮·확대(<25°) 감쇠도 픽셀 단위로 적용됩니다.
- 결과: **띠−띠밖 휘도차 99 → 30**(예전의 약 30%), **일자 줄무늬(선 경계) 6,200px → 120px**(별자리·격자 선 제외). 미세 잔별 7,200개는 크기 0.45~0.9px·알파 0.10~0.40 으로 낮춰 하얀 점박이처럼 뜨지 않습니다.
- 전천 지도의 은하수도 같은 감각으로 30% 낮추고 거친 먼지 선을 가늘고 옅게 다듬었습니다.

### 2) ✨ 확장 성도·Gaia 별 — 실제 색(B−V·BP−RP) + 원근감 (`app.js`)
- 116,006개 확장 별을 **전부 흰색**, Gaia 를 **전부 노란색**으로 그리던 것을 **7묶음 분광형 색**으로 바꿨습니다: 푸른 O/B `#a8ccff` · A `#d8e6ff` · F `#edf4ff` · G `#fff6e3` · K `#ffe3ad` · M `#ffbe78`/`#ff9460` · 색 미상 `#dce8ff`. 확장 성도는 `s.ci`(B−V), Gaia 는 `bp_rp` 를 `(BP−RP−0.15)×0.72` 로 B−V 로 옮겨 같은 묶음에 넣습니다. 레드라이트에서는 붉은 계열로 바꿔 그립니다.
- **원근감**: 시야 한계 등급과의 차이 `dm = lim − mag` 로 세 층을 나눕니다 — 밝은 별(dm≥3.5 또는 7.5등보다 밝음)은 코어 1.55~2.6px + 은은한 후광(가운데가 밝고 사라지는 스프라이트), 중간(dm 1.5~3.5) 0.85~1.3px, 한계 근처(dm<1.5) 0.45~0.75px 에 낮은 알파로 뒤쪽 깊이에 깔립니다. 시야가 좁을수록(`fovK`) 조금씩 커집니다.

### 3) 🌙 달·해 vs 행성·별 크기 비율 — "목성·폴라리스가 달보다 크다" (`app.js`)
- 달·해는 **시지름 그대로**(달 0.518°·해 0.533°) 화면 픽셀로 환산하고(최소 반지름 6px), 행성은 밝기로 정한 점 크기와 **실제 시지름** 중 큰 쪽을 쓰되 **달 원반의 55%(광채 62%)를 넘지 않게** 했습니다. 밝은 별의 광휘도 달 원반의 72% 로 제한합니다.
- 확대 배율별 실제 값: 달 반지름 62° 6.0 → 25° 7.9 → 10° 19.8(지름 39.7px = 0.52° 정확) → 3° 66.1 → 1° 93.6px. 같은 시야에서 금성 3.3~8px — **언제나 달보다 작습니다.**
- 덤으로 **차오르는 달의 위상**이 반대로 그려지던 버그를 고쳤습니다(캔버스 각도 방향 — 초승/상현의 경계 타원 방향이 뒤집혀 있었습니다).

### 4) 🌦 00:00~09:00 KST 마다 뜨던 날씨 HTTP 400 (`sky-weather.js`)
- Open-Meteo 의 `end_date` 상한은 **UTC 날짜 기준 오늘+15일**인데, KST(+9h) 날짜로 +15일을 세어 매일 00:00~08:59 KST 에 하루 앞선 날짜를 물어 **HTTP 400** 이 났습니다(2026-11-29 00:23 KST 확인: 허용 상한 `2026-12-13`, 요청한 값 `2026-12-14`). `maxEndDate()` 를 UTC 기준으로 새로 만들고, 범위 예보(`fetchRange`)도 같은 상한으로 막았습니다.

### 5) 🔭 `Gaia DR3 — 이 구역 응답 없음` 이 계속 뜨던 두 번째 원인 (`deep.js`)
- 화면을 움직이거나 확대하면 이전 요청이 `AbortController` 로 취소되는데, 그 `AbortError` 도 **'이 서버 실패'로 기록**해 정상 서버(`vizier.cfa.harvard.edu`)가 **6시간 동안 블랙리스트**에 올랐습니다. 이제 취소(AbortError)는 기록하지 않고, 사용자가 끊은 경우 즉시 멈춥니다. 서버 기억 키를 `bw.gaia.ep` → **`bw.gaia.ep.v2`** 로 올려 이미 오염된 기기 기록을 초기화했고, 쿨다운도 6시간 → **60초**로 줄여 곧 다시 시도합니다.

### 6) 🔗 공유 카드에 QR (`app.js`·`styles.css`)
- 「더보기 → 별너울 공유하기」가 곧바로 공유 시트를 열던 것을, **링크 복사 버튼 아래에 QR** 이 있는 카드로 바꿨습니다. QR 은 외부 CDN·라이브러리 없이 동작하도록 **미리 구운 29×29 모듈 격자**(버전 3 · 오류정정 M)를 내장해 선명한 SVG 로 그립니다. 다크 모드·레드라이트에서도 카메라가 읽도록 **흰 바탕 + 검정 모듈 + 조용한 여백 4모듈 + 카드 여백 12px** 을 유지합니다. (렌더 결과를 온라인 디코더로 읽어 `https://byeolneoul.vercel.app` 로 확인)

### 7) 🏆 기록관 거리 자 — JADES 134억이 100억 눈금에 겹쳐 있던 문제 (`records.js`)
- `Math.min(1, Math.log10(l)/10)` 으로 100억(10^10)에서 잘라 134억(1.34e10)이 **100억과 같은 x** 에 찍혔습니다. 눈금 끝을 134억(`log10=10.127`)에 맞추고 자르기를 없애, JADES 점이 100억 눈금 **오른쪽(눈금 끝)** 에 제 위치로 서고 끝 눈금에 `134억` 을 적었습니다. 카드 문구도 "빅뱅 후 약 2.9억 년"으로 맞췄습니다.

### 8) ⏳ 도입 배너를 조금 더 (`splash.js`)
- 스플래시 유지 1.5초 → **2.8초**(reduced-motion 1.5초). 화면을 누르면 예전처럼 바로 닫힙니다.

### 9) ✅ 검증 (모두 로컬 · 실제 네트워크)
- `test_milkyway.py` **22/22** — 띠 45.9 vs 띠밖 16.0, 팽대부 40.9 vs 반대 10.0, **줄무늬 선 경계 117px**, 텍스처 1536×384, 프레임 p50 8.0ms.
- `test_body_sizes.py` **14/14**(신규) — 62/25/10/3/1° 에서 행성·별 반지름 < 달 원반, 10° 달 지름 39.7px(0.518° 비례), 확대할수록 달이 커짐.
- `test_live_guide.py` **ALL OK**(콘솔 오류 0건 — 날씨 400 소멸), `test_weather_range.py` **7/7**(신규, 요청 상한 2026-12-13 확인).
- `test_gaia_live_real.py` **18/18**(신규 ⑥: 화면을 6번 흔들어 취소해도 실패 기록 0개 · v2 키), `test_hybrid_gaia.py` **54/54**, `test_live_top_safe.py` **26/26**.
- `test_share_qr.py` **14/14**(신규) — 다크·레드라이트에서 QR 박스 256×256·SVG 232×232, 흰 바탕·검정 모듈·조용한 여백 4모듈, 링크 복사 버튼이 QR 아래.
- `test_records.py` **55/55**(신규 3건: JADES x=300 > 100억 눈금 x=294.5, 눈금 끝 134억).
- 회귀 없음: `test_records.py`·`test_live_guide.py`·`test_hybrid_gaia.py`·`test_live_top_safe.py` 모두 통과, 콘솔 오류 0건.

### 10) ✅ 배포
- 서비스 워커 캐시 `2026-11-28.18` → **`2026-11-28.19`**, `python3 astronomy-site/build.py` 재빌드 후 Vercel·GitHub Pages 두 곳에 반영.

## 2026-11-28 밤 업데이트 (27) — 🔭 Gaia DR3 원뿔 조회 반경 단위 버그(`-c.rs`→`-c.rd`) · 확장 타일 판 번호 · 실기기 제보 3건 수정

### 1) 🐞 `Gaia DR3 — 이 구역 응답 없음` 의 진짜 원인 — 반경 단위(`deep.js`)
- `vizierUrl()` 이 VizieR asu-tsv 에 **도(degree) 반경 `-c.rd=`** 대신 **각분(arcmin) 반경 `-c.rs=`** 를 보내고 있었습니다. `0.35°` 자리에 `0.35각분`(≈0.0058°)을 물으니 `vizier.cfa.harvard.edu` 는 **HTTP 200 · 0건**을 돌려주고, `queryCone()` 은 그 0건을 “이 구역에 별이 없다”는 정답으로 읽어 다른 서버로 넘어가지 않았습니다. 그래서 어떤 시야에서도 Gaia 별이 한 개도 오지 않고 `이 구역 응답 없음` 만 떴습니다.
- `-c.rd=` 로 고친 뒤 같은 서버에 직접 조회: **400개 즉시 반환**(`Access-Control-Allow-Origin: *` 확인). `-c.rd=0.03`(1′ 시야용)은 19~21개.
- **`-sort=Gmag`** 를 붙였습니다 — `-out.max=400` 에 걸릴 때 밝은 별부터 받아야 화면에 보이는 별이 됩니다(정렬 없이는 임의의 400개, 즉 대부분 아주 어두운 별이 왔습니다).
- `parseVizier()` 가 **점검·차단 HTML(HTTP 200, `<!doctype html>`)을 0건으로 읽던 문제**도 고쳤습니다. 이제 HTML 이거나 표 헤더(`Source|…`)가 없으면 예외를 던져 다음 서버(ARI Heidelberg TAP)로 넘어갑니다. (`gea.esac.esa.int` 는 지금도 TAP 요청에 HTML 안내 페이지를 200으로 돌려줍니다 — 조용히 빈 배열이 되던 자리입니다.)

### 2) 🌌 확대할수록 가장자리 별이 사라지던 문제 (`app.js`)
- Gaia 조회 반경이 `clamp(fov × 0.35, 0.02, 2.5)` 였습니다. 세로로 긴 폰 화면의 반각은 `fov/2`, 대각 반각은 `fov × 0.55` 라 **조회 원이 화면보다 작아**, 1°·3° 처럼 좁히면 가운데만 별이 있고 위아래 가장자리는 비었습니다(실기기 제보 “일정 시야보다 더 가면 별들이 사라지고”).
- **`clamp(fov × 1.15, 0.03, 2.5)`** 로 넓혀 화면 네 귀퉁이까지 덮게 했습니다. 1′ 시야에서는 0.03°(1.8′)을 묻습니다.
- `deep.js` `gaiaKey()` 의 `Math.round(rDeg × 10)/10` 이 0.03° 를 0.0 으로 뭉개던 것도 **`toFixed(2)`** 로 고쳤고, 반경이 작을수록 중심 격자를 촘촘히(0.25° → 0.05° → 0.01°) 나눠 1′ 시야에서 화면을 조금 밀어도 새 별을 받아 옵니다.
- 새 조회가 0건·실패로 끝나도 **직전 목록이 현재 중심에서 2° 안이면 그대로 그립니다**(`gi.stale`) — 확대·이동 중에 별이 갑자기 증발하지 않습니다(2분 쿨다운 뒤 다시 조회).

### 3) 🏷 아직 `확장 성도 별` 이라는 이름이 뜨던 문제 — 타일 판 번호 (`deep.js`, `sw.js`)
- `.16` 에서 타일을 72칸 → **144칸**으로 쪼갰지만 파일 이름(`d-00-00.json` …)이 예전과 겹쳤고, `loadTile()`·`loadNames()` 가 `{ cache: 'force-cache' }` 로 요청해 **iOS Safari 디스크 캐시가 예전 번호 없는 타일**을 계속 돌려주고 있었습니다(그래서 `s[4]`·`s[5]` 가 없어 폴백 이름이 떴습니다).
- **`TILE_VER = '20261128.18'`** 을 `manifest.json`·타일·`names.json` 주소에 `?v=` 로 붙이고 `cache: 'default'` 로 바꿨습니다. 서비스 워커의 `dataFirst()` 도 `ignoreSearch` 대신 **주소를 그대로 맞춰** 보게 해서, 판이 바뀌면 예전 타일을 재사용하지 않습니다(오프라인일 때만 판 번호 무시 폴백).
- 144칸 타일 **116,006개 전부 `s[4]`(이름) 또는 `s[5]`(HIP/HD/HR/HYG 번호) 보유** 확인 — 판 번호만 새로 받으면 `확장 성도 별` 은 사라집니다.

### 4) ⏱ Gaia 조회 제한 9초 → 15초 (`deep.js`)
- 고친 뒤 실제로 재 보니 VizieR 응답이 **2~13초**로 흔들렸습니다(같은 주소를 4번 부르면 8.0·13.5·8.2·7.9초). 9초에서 끊으면 느린 날 `이 구역 응답 없음`이 되살아나므로 **15초**로 늘렸습니다. 기다리는 동안에는 지난 목록이 그대로 보이고(`gi.stale`), 실패한 서버는 6시간 쉽니다(`bw.gaia.ep`).

### 5) ✅ 검증 (목 없이 실제 VizieR 응답으로)
- **신규 `tools/test_gaia_live_real.py` 16개 통과(로컬) · 32개 통과(Vercel·GitHub Pages)** — 실제 네트워크로 라이브 뷰 10° / 1° / 1′:
  - 10° **Gaia 256개** 그리기(`-c.rd=2.5`, `Gmag` 11.5~11.9), 1° **54개**(조회 400개, 화면 위 13·아래 8·좌 15·우 8 — 가장자리까지 참), 1′ **2개**(조회 반경 0.03°, 조준한 별이 화면에).
  - 1° 에서 **중심 0.35° 밖의 별 26개**가 화면에 — 예전 반경이었다면 비어 있던 자리입니다.
  - 원뿔 조회 주소에 `c.rd` 만 있고 `c.rs` 는 0건, 타일 요청 6/6 이 `?v=20261128.18`, `확장 성도 별` 0건, 콘솔 오류 0건. 스크린샷 `screenshots/gaia-live-fix/`.
- **신규 `tools/probe_deep_fov.py`** — 시야별 확장 별 수 측정 도구(로컬 타일만/실제 Gaia).
- 회귀: `test_hybrid_gaia.py` **54**(로컬)·**108**(두 실서버), `test_live_top_safe.py` **26**(로컬)·**52**(두 실서버), `test_milkyway.py` **21**, `test_live_guide.py` **ALL OK** — 모두 통과, 콘솔 오류 0건.
- 남은 것: 70° 이상 넓은 시야에서는 설계대로 확장 별을 그리지 않습니다(`test_hybrid_gaia` ②-e4). 1′ 시야는 실제 하늘 밀도대로 화면에 1~3개만 보입니다(0.03° 원에 17~21개).

### 6) ✅ 배포
- 서비스 워커 캐시 `2026-11-28.17` → **`2026-11-28.18`**, `python3 astronomy-site/build.py` 재빌드 후 Vercel·GitHub Pages 두 곳에 반영(커밋 `f719fb1` → `2777a9e`).

## 2026-11-28 밤 업데이트 (26) — 🌌 은하수 실사화 · 미세 별 구름 4,600개 · 먼지 띠(암흑대) · 전천 지도 은하수

### 1) 🌌 은하수 모델을 새로 만들었습니다 — 은하좌표(l, b) 구조 모델 `MW` (`app.js`)
- 예전 은하수는 **띠 하나를 굵은 선 3겹으로** 칠한 수준이었습니다. 이제는 은하 중심(l=0°, b=0° = 궁수자리 A*, RA 17h45m40s · Dec −28°56′)과 은하 북극(RA 12h51m26s · Dec +27°08′)으로 만든 **직교 기저에 (l, b)를 넣어 적도 단위벡터를 한 번만** 만들어 두고, 매 프레임은 **카메라 행렬(3×4)만 곱합니다** — 은하수 한 점마다 `equatorialToHorizontal`+`project`를 다시 세던 삼각함수 계산이 사라졌습니다.
- **적도→지평 변환의 실제 버그를 찾아 고쳤습니다.** 은하 북극을 지평 좌표로 옮기는 행렬의 **북(north)·천정(up) 줄에 sinφ·cosφ가 뒤바뀌어** 있어, 은하수 띠가 화면에서 **8~16° 어긋난 자리**에 그려지고 있었습니다(위도 37°에서 특히 크게). 이제 은하 중심을 보면 은하수가 **정확히 화면 한가운데**를 지납니다(검증 A: 오차 0.00px, 고도 일치 0.000°).

### 2) 띠의 세로 밝기 곡선 — 위도 띠 40겹 (`app.js`)
- 밝기 곡선 `P(b) = 0.68·exp(−(|b|/4.6)^1.35) + 0.003` 을 따라, 알파가 0.0075 넘게 변하지 않도록 **위도 경계 44개**를 잡고 **겹치지 않는 띠 43겹**으로 채웁니다(중심 0.68 → 4.6°에서 1/e → 12° 0.09 → 24° 0.005).
- 고리를 **겹쳐** 칠하면 경계마다 밝은 줄이 생겨 띠가 줄무늬처럼 보였습니다. 띠를 **겹치지 않게** 나눠 칠하고 확대하며 살짝 흐리게(blur) 얹어, 사진처럼 매끄러운 세로 그라데이션이 됩니다.
- 색온도: 중심 2°는 **따뜻한 황금빛**(255,238,206), 6°까지 흰빛, 그 밖은 **푸른 은하 원반**(182,208,255).

### 3) 🕳 암흑대(먼지 띠) — 은하수를 두 갈래로 가릅니다 (`app.js`)
- 백조자리(l≈97°)에서 독수리자리·방패자리·궁수자리(l≈0°)를 지나 남쪽 먼지 띠(l≈306°)로 이어지는 **큰 틈(Great Rift)을 폴리라인 8줄**로 그립니다. 폭을 3겹(1배·1.9배·3.1배)으로 넓혀 그어 가장자리가 부드럽고, 굽이는 사인+지터로 흔들어 곧은 줄무늬가 되지 않게 했습니다.
- 암흑대는 띠의 빛을 **`destination-out`으로 깎아** 만듭니다 — 띠 밖 하늘은 어두운 채로 남고, 띠만 실제 사진처럼 갈라집니다. 석탄자루(Coalsack)·뱀주인자리 ρ Oph·파이프 성운은 덩이로 따로 얹었습니다.

### 4) ✨ 팽대부·별구름·미세 알갱이 (`app.js`)
- **은하 중심 팽대부**(l 0°, b −0.6°, 반경 9°)와 **큰/작은 궁수자리 별구름**(l 6°/15.5°), **방패자리**(l 26.5°), **백조자리**(l 78°), **독수리자리**(l 45°), **용골자리**(l 287.5°), **돛자리**·**노름자리**·**전갈자리** 별구름을 실제 은하경도·위도에 놓았습니다.
- **별구름 알갱이 1,298개**(반경 0.28~1.0°)와 **결 알갱이**(반경 0.4~1.4°)를 띠를 따라 촘촘히 깔아, 매끈한 그라데이션이 아니라 **거친 입자**로 보이게 했습니다.
- 빛은 모두 **`lighter`** 합성으로 더해 겹치는 곳이 더 밝아집니다(팽대부가 가장 밝고, 은하 반대 방향은 1/3 수준 — 검증 B-2: 83.8 vs 34.7).

### 5) 🌟 미세 별 구름 4,600개 — "별도 많은데" (`app.js`)
- 시드 고정 난수로 **4,600개**의 아주 어두운 잔별(14~18등 느낌)을 은하좌표 정규분포(|b|≤26°, 띠 두께를 따름)로 만들고, 12%는 띠 밖 하늘에도 뿌렸습니다. 서로 다른 5가지 색온도(푸른빛~주황빛)와 2가지 크기로, **색·크기·밝기 묶음마다 path 하나**로 찍습니다.
- 매 프레임 삼각함수 없이 카메라 행렬만 곱해 지평선 위·시야 안의 것만 그립니다(62° 시야에서 한 프레임에 **881개**). 확대하면 더 또렷해지고, 지평선 아래·낮에는 자연스럽게 사라집니다.

### 6) 🔴 레드라이트 · ☀️ 낮 (`app.js`)
- 레드라이트 모드에서는 은하수 빛도 **붉은 톤(168,74,56 ~ 250,156,120)만** 씁니다 — 푸른·흰 빛이 섞이면 암순응이 깨지기 때문입니다(검증 F-1: 더한 빛 R 79.6 > G 46.2 > B 35.4).
- **해가 뜨면 은하수를 아예 그리지 않습니다**(`mwFade = clamp(1.06 − dayF×1.12)`; 낮에는 띠·잔별·구름 0개 — 검증 E-1).

### 7) 🗺 전천 지도에도 은하수 (`app.js`)
- 지도(SVG)에 **은하수 띠 8겹**(중심은 따뜻한 황금빛) + **팽대부 그라디언트** + **별구름 타원**(띠의 접선 방향으로 늘임) + **먼지 띠 선** + **암흑성운 덩이** + **미세 잔별 2,540개**를 그립니다. 지평선 원(`#mwClip`)으로 잘라 지도 밖으로 나가지 않습니다.

### 8) ✅ 검증
- **신규 `tools/test_milkyway.py` 21개 전부 통과** — 은하 중심 정렬(오차 0.00px), 띠 밝기(띠 114 vs 밖 14.3), 팽대부 vs 은하 반대(83.8 vs 34.7), 잔별 881·빛덩이 234·알갱이 287개, 위도 띠 43겹·먼지 띠 8줄, 띠 안 암흑대, 낮 0개, 레드라이트 붉은 톤, 지도 띠 8겹·잔별 2,540개, 320/390/1280 넘침 0px, 콘솔 오류 0건, 프레임 p50 9.5ms(헤드리스 소프트웨어 렌더).
- 회귀: `tools/test_live_top_safe.py` **26개**, `tools/test_hybrid_gaia.py` **54개**, `tools/test_live_guide.py` **ALL OK** — 모두 통과, 콘솔 오류 0건.
- 스크린샷: `tmp/shots/milkyway/` (모바일 넓게·20° 확대·백조자리 암흑대·방패자리·레드라이트·낮·데스크톱·전천 지도).

### 9) ✅ 배포
- 서비스 워커 캐시 `2026-11-28.16` → **`2026-11-28.17`**, `python3 astronomy-site/build.py` 재빌드 후 Vercel·GitHub Pages 두 곳에 반영.

## 2026-11-28 밤 업데이트 (25) — 📐 라이브 상단 안전영역 · 시야 중앙 천체 버튼 · 1′ 확대 · 확장 성도의 실제 카탈로그 번호 · 전천 지도 확장 제거

### 1) 📐 라이브 뷰 상단 — 배경은 그대로, 글자·칩만 상태바 아래로 (`layout-mobile.css`, `styles.css`, `app.js`)
- 아이폰 홈 화면 앱(PWA)에서 밤하늘 캔버스는 **여전히 화면 맨 위(y=0)** 부터 차고, 상태바 블러·다이나믹 아일랜드 안에 걸려 있던 **딥스카이 확장 칩(`확장 ON`)** 과 **캔버스 좌상단 깊이 문구(`확장 성도 … · Gaia DR3 …`)** 를 안전영역 아래로 내렸습니다.
- 방위·고도·센서 HUD 칩은 `top: calc(10px + env(safe-area-inset-top))` — 안전영역 59px 기기에서 **y=69px**.
- 확장 칩과 깊이 문구는 하드코딩(44px·52/66px)을 버리고 **화면에서 잰 HUD 칩 줄의 실제 아래쪽 끝**(`#liveStage` 의 `--live-hud-b`, 호출은 `liveHudBottom()`)을 기준으로 `+8px` 에 앉힙니다. 칩이 줄바꿈되는 좁은 화면에서도 겹치지 않습니다.
- 같은 기준선으로 **🎯 조준 안내 바**(`#liveGuideBar`)·**첫 방문 지역 안내 카드**·조작 시트를 열었을 때 올라오는 **확대/축소 열**도 내려 서로 겹치지 않게 했습니다.
- 검증(390×844): 일반 모바일 HUD y=10·확장 칩 y=43·깊이 문구 y=52 / standalone(59px) HUD y=69·확장 칩 y=102·깊이 문구 y=111·조준 바 y=130 — **겹침 0, 캔버스 y=0 유지**.

### 2) 🔘 시야 중앙 카드 — 강조된 천체 이름을 누르면 그 천체 정보가 바로 (`app.js`, `styles.css`)
- `시야 중앙 [천체이름] · 남서 56°` 에서 **천체 이름이 `<button class="lc-name">`** 이 되어, 누르면 캔버스에서 그 천체를 직접 누른 것과 **같은 경로**(`openLiveInfo`)로 `#liveInfo` 카드가 열립니다(사진·출몰·🎯 조준까지 동일).
- 카드는 `pointer-events: none`, 이름 버튼만 `pointer-events: auto` — 천체가 잡히지 않은 기본 안내(`… (천체를 눌러 보세요)`)일 때는 예전처럼 하늘 드래그·터치를 막지 않습니다.
- 버튼임이 보이도록 은은한 배경 칩 + 밑줄을 넣었습니다(레드라이트 모드는 붉은 톤).

### 3) 🌌 전천 지도에서 딥스카이 확장을 뺐습니다 (`index.html`, `app.js`, `styles.css`)
- 전천 지도 머리글의 `확장 ON/OFF` 토글과 `skyDeepSvg`·`scheduleSkyDeep`(11.6만 로컬 타일·Gaia 실시간) 경로를 **삭제**했습니다. 지도는 가볍게 유지됩니다 — 기본 별 1,643개 + 확대 시 메시에·NGC(2,571종)만 그립니다.
- 확장 토글은 **라이브 뷰 칩 · 데스크톱 헤더 · 확장 도감 탭 · ☰ 더보기** 네 곳에 그대로 있습니다(전천 지도만 제외).
- 검증: 전천 지도 3.5× 확대에서 **확장 타일 요청 0건·Gaia 0건·확장 점 0개**, 메시에·NGC 점 632개는 그대로.

### 4) 🔭 확장 성도의 별 이름 — `확장 성도 별` 대신 실제 카탈로그 번호 (`tools/gen_deep.py`, `deep.js`, `assets/data/deep/`)
- HYG v4.1 원본에서 이름(고유명·바이어/플램스티드)이 없는 별도 **`HIP → HD → HR → HYG` 순서의 실제 번호**로 보여 줍니다. 타일에는 짧은 토큰(`H12345`/`D123456`/`R1234`/`Y1234567`)으로 담고, `deep.js` 가 읽을 때 `HIP 12345` 처럼 펴서 `s.name` 에 넣습니다(용량 절약).
- `확장 성도 별`/`확장 별` 은 번호조차 없는 극소수 예외의 폴백으로만 남았습니다.
- 번호를 담느라 타일을 **적경 60°→30° 칸(72 → 144칸)** 으로 잘게 나눴습니다. 한 칸 최대 **56KB**(전체 4.4MB), 칸 수는 늘었지만 한 번에 받는 양은 그대로입니다.
- 라이브 뷰에서 그 별을 누르면 정보 창 제목·카탈로그 줄에, 확장 도감 카드 목록에도 같은 번호가 뜹니다.

### 5) 🔍 시야를 1′(1각분)까지 — 로그 슬라이더 · ′ 표시 (`app.js`, `index.html`, `deep.js`)
- `LIVE_FOV_MIN = 1/60`(0.0167°). ＋/－ 버튼과 핀치는 **비율**(`×0.78`/`×0.82`, `×1.22`/`×1.28`)로 움직여 115°에서 1′까지 끊김 없이 이어집니다.
- `#liveFov` 슬라이더는 **로그 눈금 0~1000**(왼쪽 115° ↔ 오른쪽 1′, 시야가 절반이 될 때마다 같은 폭). 1° 아래는 **각분(`30′`·`1′`)**, 10° 아래는 소수 한 자리로 표시합니다.
- Gaia DR3 조회 반경도 시야에 맞춰 좁아집니다 — `clamp(fovDeg × 0.35, 0.02°, 2.5°)`, `deep.js` 의 `ensureGaia` 하한도 0.5° → **0.02°**.

### 6) 🌌 확대할수록 열리는 딥스카이 — 로그 곡선 + 등급대별 페이드 (`app.js`)
- 각도 선형 보간(60→55°에서 1.7등 급등)을 버리고 **배율(2배) 곡선**으로 바꿨습니다 — `6.4등 + 2.05 × log₂(65 / fov)`, 65°에서 6.4등(기본 성도와 자연스럽게 이어짐), 시야가 절반이 될 때마다 +2.05등. 로컬 타일은 12.0등(약 10° 이하)에서 멈추고, 그 아래는 **Gaia DR3가 20.8등까지** 이어받습니다(`GAIA_MAG_MAX` 18.0 → 20.8, Gaia는 10° 이하에서 조회).
- 왜 2.05인가: 시야가 절반이 되면 하늘 **면적은 1/4** — 별 밀도가 유지·증가하려면 한계 등급이 약 2등 올라야 합니다. 1.45로 두었을 때는 40°→17°에서 별이 31개까지 줄어 화면이 비어 보였습니다(실기기 제보). 17°에서 351개, 20° 480개, 28° 714개로 유지됩니다.
- 확장 성도를 고르는 반경도 `clamp(fov × 1.35, 0.25°, 48°)` 로 넉넉히 — 세로로 긴 폰 화면의 위아래 끝까지 담습니다.
- 페이드 폭도 등급대별로 다릅니다 — 밝은 별(≤9등) 1.0등, 중간(≤11등) 1.5등, 어두운 별 2.0등. 크기·최대 알파도 등급 톤(1.5px·0.78 → 0.8px·0.36)으로 낮춰 **어느 배율에서도 별이 우수수 쏟아지지 않습니다**.
- 시야별 한계 등급(실측): 60° 6.64 · 40° 7.84 · 28° 8.89 · 20° 9.89 · 10° 11.94 · 10° 이하 12.0(로컬 포화) · 3° Gaia 15.5 · 1° Gaia 18.8 · 1′ Gaia 20.8.

### 7) ✅ 검증
- **신규 `tools/test_live_top_safe.py` 26개 전부 통과(로컬·두 실서버 52개)** — 일반/standalone 상단 안전영역(겹침 0·캔버스 y=0), 시야 중앙 버튼→`#liveInfo`, 1′ 확대·로그 슬라이더·′ 표시, 전천 지도 확장 없음(요청 0), 320/390/1280 넘침 0px.
- `tools/test_hybrid_gaia.py` **54개 전부 통과** — 전천 지도 확장 제거 단언, 2배마다 +1.45등 사다리(60→1°), 1′ 확대, HIP/HD 카탈로그 이름(라이브 터치·확장 도감 카드), 144칸 타일.
- 회귀: `tools/test_live_guide.py` **ALL OK**(레이아웃 5종 포함), `tools/test_live_sun.py` **17**, `tools/test_live_ground_grid.py` **36/37**(세로 띠 검사 1건은 이 실행 환경의 헤드리스 렌더링에서 이전 배포본에서도 동일하게 실패 — 코드와 무관), 콘솔 오류 0건.

### 8) ✅ 배포 · 실서버 검증
- 서비스 워커 캐시 `2026-11-28.15` → (딥스카이 곡선 보정) `2026-11-28.16`, `python3 astronomy-site/build.py` 재빌드, `assets/data/deep/`(144칸·4.4MB) 함께 배포. 커밋 `a064568`(본 작업) → `f391452`(딥스카이 곡선 보정) → `main` 푸시.
- **https://byeolneoul.vercel.app** · **https://lucasorange0302.github.io/byeolbam/** 두 곳 모두:
  - `sw.js` **2026-11-28.16**, `assets/data/deep/manifest.json` 144칸·116,006개 확인.
  - `tools/test_live_top_safe.py` **26개 통과**(서버별) — 상단 안전영역·시야 중앙 버튼·1′ 확대·전천 지도 확장 없음·레이아웃.
  - `tools/test_hybrid_gaia.py` **54개 통과**(서버별) — 전천 지도 확장 제거 · 2.05등 사다리 · 1′ · HIP/HD 이름 · 144칸 타일.


## 2026-11-28 밤 업데이트 (24) — 🌌 딥스카이 확장 ON/OFF · 하이브리드 카탈로그(로컬 11.6만 + Gaia DR3) · 시야에 따라 단계적으로 깊어지는 성도

### 1) 「🌌 딥스카이 확장 ON/OFF」 — 한 스위치로 두 단계를 함께 (`index.html`, `deep.js`, `styles.css`, `app.js`)
- 같은 상태를 쓰는 토글 — **데스크톱 헤더**(`🌌 딥스카이 ON`), **라이브 화면 오른쪽 위 칩**(`확장 ON`), **확장 도감 탭 스위치**, **☰ 더보기 › 🌌 딥스카이**(모바일). 어느 것을 눌러도 `aria-pressed`·글자·점 색이 즉시 함께 바뀝니다. (전천 지도 머리글 토글은 업데이트 (25)에서 지도에서 확장을 빼면서 없앴습니다.)
- 상태는 `localStorage('bw.deepExt')`에 저장하고 **기본값 ON**입니다. 새로고침·앱 재실행에도 유지됩니다.
- **OFF 이면 확장 타일(`assets/data/deep/…`)과 Gaia API 요청이 0건**입니다. 이미 받아 둔 타일·Gaia 캐시가 있어도 그리지 않고, 기본 별 1,643개와 대표 천체만 그립니다(검증: OFF 상태에서 라이브 15°·전천 지도 3.5×·확장 도감 검색까지 해도 네트워크 요청 0건).
- 켜면 상단에 `확장 ON`, 끄면 `확장 OFF` + 안내 문구가 뜹니다.

### 2) 1단계 — 로컬 확장 성도 **11만 6,006개** · 72칸 지연 로딩 (`assets/data/deep/`, `tools/gen_deep.py`)
- 원본: **HYG Database v4.1**(CC BY-SA 2.5)에서 태양·다중성 중복 항목을 빼고 **5~12등급 116,006개**. 좌표는 J2000 적경·적위, 밝기·색지수(B−V)는 원본 값 그대로입니다.
- 하늘을 **적경 60° × 적위 15° = 72칸**으로 나눠 `d-<RA칸>-<적위띠>.json`(한 칸 7~69KB, 전체 3.2MB)로 담았습니다. 화면(중심 좌표·반지름)에 걸치는 칸만 `fetch` 하고, 받은 칸은 LRU 36칸까지 메모리에 둡니다. 서비스 워커가 `/assets/data/` 를 전용 캐시(`byeolneoul-data-*`)에 담아 오프라인·PWA에서도 다시 씁니다.
- `names.json` — 이름 있는 확장 별 1,817개(바이어·플램스티드) 색인. 확장 도감 이름 검색에 씁니다.

### 3) 시야에 따라 **단계적으로** 깊어지는 성도 — 넓게 볼 땐 밝은 별만, 좁힐수록 어두운 별이 서서히 (`app.js`)

| 라이브 시야(fov) | 보이는 한계 등급 | 전천 지도 배율 | 보이는 한계 등급 |
|---|---|---|---|
| 70° (기본 65°) | 확장 없음 | 1× | 확장 없음 |
| 60° | 6.8등 | 1.5× | 7.6등 |
| 55° | **8.5등** | 2.0× | 8.5등 |
| 40° | **9.5등** | 2.4× | 9.5등 |
| 28° | **10.5등** | 3.0× | 10.5등 |
| 20° 이하 | **12.0등** + Gaia 15등 | 3.5× | 12.0등 + Gaia |

- 단계 사이 값은 **선형 보간**해 확대하는 동안 등급이 이어서 깊어지고, **한계에 가까운 별은 알파 0 → 1**(1.15등 폭)로 서서히 떠오릅니다. 그래서 한꺼번에 우르르 나타나지 않습니다.
- 그리기는 **알파 5단계 × 크기 3종 버킷**으로 묶어 한 경로에 담습니다 — 1만 6천 개가 보이는 55°에서도 한 프레임 **약 5ms**입니다(390px 헤드리스 측정).
- 전천 지도는 핀치가 **멈춘 뒤 220ms**에 한 번만 다시 그려 60fps를 지키고, 그때 깊이가 맞춰집니다.
- 라이브 화면 왼쪽 위에 지금 깊이를 한 줄로 알려 줍니다 — `확장 성도 1,631개 · 8.5등급까지`.

### 4) 2단계 — Gaia DR3(약 18억 개) 실시간 조회 (`deep.js`)
- 라이브 시야 **20° 이하**이거나 전천 지도 **3.2× 이상**이면, 화면 중심(적경·적위) 반경의 어두운 별을 실시간으로 받아 옵니다. 한계 등급은 **20° 15등 → 15° 18등**으로 함께 깊어집니다.
- 조회 순서(앞이 실패하면 다음): **① VizieR asu-tsv (I/355/gaiadr3, `Access-Control-Allow-Origin: *` 확인)** → ② ESA Gaia TAP(ADQL, JSON) → ③ ARI Heidelberg TAP(ADQL, JSON). 응답한 서버는 기기에 **6시간 기억**해, 막힌 서버를 매번 다시 두드리지 않습니다.
- **디바운스 420ms · 이전 요청 AbortController 취소 · 구역 LRU 캐시 20 · 실패하면 조용히 로컬 확장 성도만** 남깁니다(앱은 멈추지 않습니다).
- 받아 온 별을 누르면 **Gaia DR3 ID · G등급 · BP−RP 색지수 · 시차와 거리(pc·광년) · 지금 고도/방위·출몰**이 뜨고 **🎯 조준**도 됩니다.
- 12등보다 밝은 별은 로컬 타일이 이미 그리므로 Gaia는 **11.5등보다 어두운 별만** 받습니다(중복 방지).

### 5) 🌌 확장 성도 · Gaia 탭 (`#panelDeep`) + 기본 도감 검색 확장
- 도감의 네 번째 탭 **`🌌 확장 성도 · Gaia`**. 구역 칩 7곳(은하수 중심·오리온·북두칠성·플레이아데스·안드로메다·백조·남쪽 하늘)에서 **밝은 순 80개**를 카드로 보여 주고, 누르면 상세 카드(적경·적위·등급·색지수·SkyView 사진·🎯)가 열립니다.
- 검색창 하나로 **① Gaia DR3 ID**(예: `3209521209381041024`) ② **좌표** `RA Dec`(예: `83.8 -5.4`, 반경 1.5°) ③ **이름**(확장 성도 1,817개 색인)을 조회합니다.
- **기본 도감 검색 보강** — 대표 도감(52종)에서 찾은 뒤, 하늘 전체 도감(**2,571종**)에서 더 찾은 결과를 아래에 따로 보여 줍니다(`NGC 891`처럼 대표 도감에 없는 천체도 카드를 눌러 전체 도감 상세가 열립니다). 카탈로그 번호는 `NGC 891` = `NGC0891` 로 같은 번호로 봅니다.
- **퀴즈·기본 도감과 완전 분리** — 확장·Gaia 별은 `D.catalog`·`SPACE_CATALOG` 에 들어가지 않습니다. 퀴즈 범위(대표 52 / +별자리 88 / 전체 2,571)와 출제 풀은 그대로입니다.

### 6) ✅ 검증 — 신규 `tools/test_hybrid_gaia.py` **50개 확인 전부 통과**(로컬·실서버)
- **① OFF**: 로드·라이브 15°·전천 3.5×·확장 도감 검색까지 **확장 타일 0건·Gaia 0건**, 라이브 확장 별 0개, 지도 확장 점 0개, 안내 문구 표시, 콘솔 오류 0건.
- **② ON**: 기본 시야(70°)에서 **요청 0건**(게으른 로딩) → 30°에서 로컬 타일 지연 로딩(8~14칸·2.4만 별) → 15°에서 **Gaia 300개 실시간 그리기**(금빛 픽셀 223) → **Gaia 별을 눌러 ID·색지수·거리 카드** 확인.
- **② 사다리**: 라이브 60°→20° 한계 등급 **6.8 → 8.5 → 9.17 → 9.92 → 10.33 → 11.06 → 12.0**, 전천 지도 1.5×→3.5× **7.6 → 8.5 → 9.5 → 10.5 → 12.0**, 70°에서는 확장 별 0개.
- **③ 분리**: 기본 도감 52·전체 도감 2,571 불변(타일을 받은 뒤에도), 퀴즈 9조합 × 20문제에 Gaia·확장 별 0건.
- **④ 레이아웃**: 320 / 390 / 가로 844×390 / 1280 / 단일 파일판 모두 **넘침 0px**, 화면마다 토글 보임(모바일은 더보기 포함), 확장 도감 카드 렌더.
- **⑤ 저장**: OFF 로 저장 → 새로고침해도 OFF, 다시 ON → 네 토글 동기화.
- **⑥ 전체 도감 검색**: `NGC 891` → 전체 도감 1건, 카드를 누르면 전체 도감 상세(NGC0891)가 열림, 검색을 지우면 숨김.
- 회귀: `tools/test_live_extras.py` **30**, `tools/test_live_guide.py` **A~I + 레이아웃 5종**, `tools/test_live_inertia.py` **18**, `tools/test_live_handoff.py` **15**, `tools/test_weekend_preset.py` **113**, `tools/test_catalog_search.py` **12**, `tools/test_quiz_v2.py` **67**, `tools/check_live_quick.py` **ALL OK** — 콘솔 오류 0건.
- Gaia 응답은 **VizieR asu-tsv(I/355/gaiadr3) 형식 그대로 되돌려 주는 목**으로 검증했습니다. 목 안의 300개 별 값은 **실제 ESA Gaia DR3**(ARI Heidelberg TAP, 2026-11-28 조회)에서 받은 표본 `tools/fixtures/gaia_dr3_sample.json` 을 요청 좌표 주변으로 옮겨 쓴 것입니다.

### 7) ✅ 배포 · 실서버 검증
- 서비스 워커 캐시 `2026-11-28.14`(`deep.js` 코어 목록 추가), `python3 astronomy-site/build.py` 로 모바일판·데스크톱판·단일 파일판 재빌드, `assets/data/deep/`(72칸·3.2MB) 함께 배포. 커밋 `02266f5` → `main` 푸시.
- **https://byeolneoul.vercel.app** · **https://lucasorange0302.github.io/byeolbam/** 두 곳 모두:
  - `sw.js` **2026-11-28.14**, `deep.js` 200, `assets/data/deep/manifest.json` 200 확인.
  - `tools/test_hybrid_gaia.py` **50개 확인 전부 통과**(두 서버 각각) — OFF 0요청 · ON 단계 로딩 · Gaia 300개 그리기·터치 · 시야/배율 사다리 · 분리 · 레이아웃 5종 · 단일 파일판 · 저장 · 전체 도감 검색.
  - 목 없이 실서버 그대로 확인: 라이브 15°에서 `DeepSky.stats()` — 확장 타일 4칸(7,948개) 정상, Gaia 요청 1회, **콘솔 오류 0건**. 확장 도감에서 실제 Gaia DR3 ID `3209521209381041024` 를 조회하니 **`05h 35m · −5° 15′ · 13.82등`** 실데이터가 VizieR(I/355/gaiadr3)에서 그대로 돌아왔습니다.
  - 이 실행 환경에서는 그 VizieR 미러의 **원뿔(좌표 반경) 검색**이 0건을 돌려줍니다(ID 검색은 정상). 앱은 이를 「이 구역 응답 없음 — 로컬 확장 성도만」으로 조용히 처리하며, 다른 서버로 넘어가 콘솔 경고를 만들지 않습니다.


## 2026-11-28 밤 업데이트 (23) — 🌟 퀴즈 문제 수 · 라이브 확장(별자리·마커·클리핑·확대 딥스카이)

### 1) 🌟 퀴즈 문제 수 선택 — 5 · 10 · 20 · 50 · 100 (`quiz.js`, `styles.css`, `index.html`)
- 시작 화면에 **③ 문제 개수** 칩(`5문제 · 10문제(기본) · 20문제 · 50문제 · 100문제`)을 추가했습니다.
- 고른 수만큼 **중복 없이** 출제됩니다(문제 키를 `유형:천체`로 바꿔 유형이 달라도 같은 천체가 다른 문제로 인정). 진행 표시 `1 / N`, 결과 `k / N`, 다시 풀기, 최고 기록도 **`범위:난이도:문제수`** 로 따로 저장합니다(예전 8문제 기록은 8문제에서만 이어받음).
- **100문제도 0.2초 안에** 만들어집니다 — 유형 계획을 돌려 가며 막히면 다음 유형으로 넘어가고, 큰 풀(2,571종)에서는 보기 몇 개만 표본으로 뽑습니다(`sample`). 같은 문장이 반복되지 않도록 앞 80%는 문장당 4회까지만 허용합니다.
- 9개 조합(범위 3 × 난이도 3) × 5·10·20·50·100 전부 `N`문제가 채워지고, 같은 문제(문장+보기) 중복 0건임을 확인했습니다.

### 2) 🔭 라이브 하늘 · 전천 지도 — 별·별자리·딥스카이 (`app.js`)
- **별을 누르면 소속 별자리**: `starConOf()`가 별자리 연결선(`con.lines`)에서 별→별자리를 찾아, 부제(`항성 · 오리온자리 · 적경 …`)와 사실 칸(`별자리 오리온자리`), 그리고 **`✨ 오리온자리` 버튼**(별자리 상세로 이동)까지 보여 줍니다.
- **어두운 별도 「도감에서 보기」가 항상**: 대표 도감에 없으면 전체 도감(2,571종)에서 좌표 0.15° 이내·이름으로 짝을 찾아(`wideMatch`) 전체 도감 카드를 열고, 그마저 없으면 **그 별만의 상세 카드**(`openSkyCard` — 적경·적위·출몰·오늘 밤 최고 고도·NASA SkyView 사진·🎯 조준)를 띄웁니다.
- **조준 마커**: 기본 성도에 없는 천체(전체 도감의 어두운 NGC/IC 등)를 `🎯 조준`하면 `drawLive()`가 그 자리에 **다이아몬드 마커 + `🎯 이름 · 등급` 라벨**을 그리고 `live.hits`에도 넣어, 눌러서 정보 카드(전체 도감 연결)를 열 수 있습니다.
- **별자리 선 클리핑**: 한쪽 별이 화면 밖/시야 뒤로 넘어가도 선을 건너뛰지 않고, 두 별의 카메라 좌표를 이어 **시야 평면(z>0.04)에서 잘라** 보이는 쪽에서 화면 가장자리까지 그립니다(등 뒤에서 튀는 선은 깔끔히 잘림).
- **확대할수록 더 어두운 딥스카이**(스텔라리움식): 라이브 뷰는 **fov 48° 이하 → 8.5등급 / 28° → 10.5등급 / 14° → 12.5등급**, 전천 지도는 **1.5× / 2.4× / 3.2×** 단계로 전체 도감의 은하·성운·산개/구상성단을 더 그립니다. 유형별 기호(은하 타원·성단 점선 원·구상성단 십자 원·성운 점선 사각)와 겹치지 않는 이름표, 터치 시 정보 카드·도감 연결까지 됩니다. 확대 단계가 바뀔 때만 전천 지도를 다시 그려 60fps를 지킵니다.

### 3) ✅ 검증
- 신규 `tools/test_live_extras.py` **30개 확인 전부 통과**(로컬·실서버): 별자리 표시·✨ 이동, 도감 밖 별 카드, 조준 마커 생성·터치, 별자리 선 클리핑(클리핑 827구간·선 픽셀 4,496), 라이브 확대 딥스카이(65° 0개 → 48° 17개), 전천 지도(1× 0개 → 2.5× 226개 → 3.4× 597개) 및 터치 정보 창, 퀴즈 5·20·50·100문제 완주.
### 4) ✅ 배포 · 실서버 검증
- 서비스 워커 캐시 `2026-11-28.13`. 커밋 `f5dc90f`(퀴즈 문제 수·라이브 확장) → `3529bbe`(README) → `main` 푸시.
- https://byeolneoul.vercel.app · https://lucasorange0302.github.io/byeolbam/ 두 곳 모두:
  - `tools/test_live_extras.py` **30개 전부 통과**(별자리·도감 밖 별 카드·조준 마커·선 클리핑·확대 딥스카이·퀴즈 5/20/50/100 완주).
  - `tools/test_quiz_v2.py` **67개 통과**, `tools/test_catalog_search.py` **12개 통과**, `tools/test_weekend_preset.py` **113개 통과**, `tools/check_live_quick.py` **ALL OK · 콘솔 오류 0건**.
- - `tools/test_quiz_v2.py` **67개 전부 통과**(기본 10문제·조합별 `범위:난이도:10` 키·문제 수 5/20/50/100 완주 포함), `tools/test_catalog_search.py` **12개**, `tools/test_weekend_preset.py` **113개**, `tools/test_live_guide.py` **A~I + 레이아웃 5종**, `tools/test_live_handoff.py` **15개**, `tools/test_live_inertia.py` **18개** 모두 통과 · 콘솔 오류 0건.

## 2026-11-28 밤 업데이트 (22) — 🎯 도감 검색 순위(달 → 달) · 태양·달·북극성 도감 추가 · 퀴즈 탭 이름

### 1) 🎯 도감 검색 — 이름이 설명문보다 항상 먼저 (`app.js`)
- 문제: `'달'`을 검색하면 **금성**이 1순위였습니다. 금성 설명문에 "달 다음으로 밝은 천체", "초승달 같은 위상" 같은 문구가 있어 **설명문 부분 일치**로 걸렸고, 정렬이 '밝은 순'이라 금성(-4.2등)이 맨 위로 올라왔습니다. 대표 도감에는 **달·태양 항목 자체가 없었습니다.**
- 순위를 여섯 단계로 나눴습니다(대표 도감과 전체 목록이 같은 `searchRank()` 사용).
  - **0 이름 완전 일치**(`달` = `달`, 괄호 앞 이름 포함) → **1 이름 앞부분**(`해` → `해왕성`) → **2 이름 포함**(별칭·카탈로그 번호: `M42`, `NGC 1976`, `Venus`) → **3 종류·별자리 이름** → **4 설명문 일치**(brief·detail·science·tips·myth·find)
  - 같은 단계 안에서는 기존 정렬(밝은 순·높은 순·쉬운 순·이름 순)을 그대로 씁니다.
  - 검색어는 **공백을 지우고 비교**합니다(`오리온 대성운` = `오리온대성운`), 이름 표기는 `M42 / NGC 1976`처럼 `/`·`·`·`,`로 나눠 각각을 별칭으로 봅니다.
  - 검색 중에는 결과 수 옆에 **「이름이 맞는 순」**이라고 표시합니다.
- **도감에 `태양`·`달`·`북극성`·`북두칠성`을 추가**했습니다(`data.js`). 태양·달은 실시간 위치 계산(`dynamic: 'sun' | 'moon'`)으로 뜨고, 카드를 누르면 위상·거리·출몰·오늘 밤 최고 고도가 뜨며 **🎯 조준**도 됩니다(태양 카드에는 필터 없이 보면 실명한다는 경고를 넣었습니다). 계기에 맞춰 `dynPos()` 하나로 행성·달·태양 위치를 모아, 정렬·추천·상세 창이 같은 값을 씁니다.

### 2) 🎯 「하늘 탐험」 → 「퀴즈」 (`index.html`, `quiz.js`, `styles.css`)
- 도감 세 번째 탭 이름을 **`🎯 퀴즈`**(8문제)로 바꾸고, 섹션 안내 문구(`천체·별자리·퀴즈`)와 퀴즈 첫 화면 머리글(`🎯 오늘 밤 하늘 퀴즈`)도 함께 맞췄습니다.

### 3) ✅ 검증 — 신규 `tools/test_catalog_search.py` **12개 확인 전부 통과**(로컬·실서버)
- **`달` → 1순위 `달`** (2순위부터 금성·수성), `금성`이 1순위로 오지 않음.
- **주요 천체 41개 전부 1순위가 자기 자신**: 태양·달·수성·금성·화성·목성·토성·천왕성·해왕성·북극성·북두칠성·시리우스·베가·알타이르·데네브·베텔게우스·리겔·알데바란·레굴루스·알비레오·프록시마·버나드별·오리온 대성운·플레이아데스·안드로메다·삼각형자리 은하·게성운·벌집성단·소용돌이·솜브레로·보데·시가·고리성운·아령성운·석호성운·삼열성운·야생오리·헤르쿨레스·페가수스·쌍둥이자리 산개성단·K2-18 b 등.
- **카탈로그 번호·영문 이름 12개**: `M31`·`M42`·`M45`·`M1`·`M13`·`M57`·`NGC 1976`·`ngc1976`·`Venus`·`Moon`·`Sun`·`Polaris` 모두 1순위.
- 설명문 검색(`샛별` → 금성, `터미네이터` → 달)도 결과가 나오고, 한 글자 `해` → **해왕성**(이름 앞부분)이 설명문 일치보다 먼저.
- 달·태양 카드를 눌러 상세 창(겉보기 등급 −12.7 / −26.7, 거리, 크기, 적경·적위, 출몰)이 뜨고 **🎯 조준**이 `moon`·`sun` 목표로 동작하는 것도 확인했습니다.
- 회귀: `tools/test_quiz_v2.py` **52개 전부 통과**(탭 이름 변경 뒤에도), `tools/test_live_guide.py` **A~I + 레이아웃 5종 통과**, `tools/test_weekend_preset.py` **113개 통과**, 콘솔 오류 0건.

## 2026-11-28 밤 업데이트 (21) — 📅 이번 주말 금·토·일 자동 선택 · 🌟 별 보기 좋은 날 · 관성 손 떼는 순간 0프레임

### 1) 📅 「이번 주말」 — 금·토·일 밤을 비교해 더 좋은 밤으로 (`app.js`, `index.html`, `styles.css`, `layout-mobile.css`)
- 예전에는 토요일 한 밤만 계산했습니다. 이제 주말 후보 밤을 **금·토·일**로 잡고, 그중 **관측 지수가 가장 좋은 밤을 자동 선택**합니다.
  - **월~금(주중)**: 이번 주 **금·토·일** 세 밤(`금 MM/DD · 토 MM/DD · 일 MM/DD`)을 비교 — 금요일이면 오늘이 기준입니다.
  - **토요일**: 지난 금요일은 빼고 남은 **토·일** 두 밤만.
  - **일요일**: 아직 오늘(일) 밤이 남아 있으므로 **오늘 일요일이 기본** 선택이고, 다음 주 토요일은 참고 칩입니다.
- 비교 기준은 `observingScore`(달 위상·어두운 시간·광공해 + 구름·강수)입니다.
  - 후보 밤 **모두**에 시간별 예보가 있으면 **구름·강수까지** 넣고,
  - 한 밤이라도 예보가 없거나 예보 범위(16일) 밖이면 **한쪽만 유리해지지 않게 달빛·어두운 시간만**으로 견줍니다.
  - 후보 밤 예보는 `SkyWeather.fetch`로 미리 받아 오고, 도착하면 추천을 다시 계산합니다(직접 칩을 고른 뒤에는 날짜를 빼앗지 않음).
- **토/일 전환 칩 바 `#weekendSwitch`** — `#quickActions` 바로 아래에 「이번 주말」 프리셋일 때만 뜹니다.
  - 작은 칩 `금 12/4 (추천)` · `토 12/5` · `일 12/6`, 누르면 그 밤 **22:00**로 즉시 전환(`dateInput`·요약·달/행성/관측 지수 함께).
  - 아래 한 줄에 이유: `구름 금 10% · 토 45% · 일 85% — 금요일 밤이 가장 좋아요` / 예보가 없으면 `구름 예보 전 · 달빛 …`.
  - 다른 프리셋(오늘 밤·별 보기 좋은 날·쌍둥이자리·사분의자리)이나 날짜 직접 변경에서 **깔끔히 숨김**, 관측지를 바꾸면 점수·이유만 새로 계산.
- 320px 3칩 한 줄(높이 28~29px)·390·가로·1280·레드라이트에서 **가로 넘침 0px**, 빠른 버튼 줄과 겹침 0.

### 2) 🌟 「별 보기 좋은 날」 — 달빛만 보던 것을 실제 관측 지수로 (`app.js`, `index.html`, `sky-weather.js`)
- 이름을 사용자 요청대로 바꿨습니다: 상단 버튼 `🌑 가장 어두운 밤` → **`🌟 별 보기 좋은 날`**, 30일 패널 제목 → **`앞으로 30일, 별 보기 좋은 날`**, 부제는 `오늘부터 30일 · 같은 관측지 기준 · 달 밝기·어두운 시간·(예보 구간 구름·강수)으로 계산`.
- 문제: 예전에는 30일 중 **달 위상만** 보고 골라, 비·구름이 심해 관측이 불가능한 삭(예: 12/7)을 추천했습니다.
- 이제:
  - **예보 범위 16일**은 `SkyWeather.fetchRange`로 **한 번의 요청**으로 받아 구름·강수까지 점수에 넣습니다. **비(0.1mm 초과 또는 확률 60%↑)·짙은 구름(60%↑)** 밤은 크게 감점(12점 상한)합니다.
  - 범위 안에 **맑은 밤이 하나라도 있으면** 그중 관측 지수가 가장 좋은 밤을 고르고, **16일이 전부 흐리거나 비일 때만** 16~29일 중 달이 가장 어두운 밤으로 넘어갑니다.
  - 예보가 아직 없으면 예전처럼 달이 가장 어두운 밤을 먼저 보여 주고, **예보가 도착하면 더 좋은 밤으로 자동 재선택**합니다. 안내 문구에 **구름 %·달 %** 를 함께 표시합니다.
- **앞으로 30일 카드(`#bestNights`)도 같은 함수(`darkPlan`)로 계산**합니다 — 비·흐린 밤은 빼고 실제 관측 지수 TOP 3(날짜순 정렬), `달 %·위상·구름 %·어두운 시간` 표시, 예보 도착 시 자동 갱신, 「이 밤으로 보기」는 그 밤 23:00으로 이동.
- 30일 계획은 30번 하늘 스캔이라 무겁습니다 → **관측지·날짜·예보 스탬프가 같으면 캐시**(`darkPlanCached`)하고 30일 스캔은 8분 간격(coarse)으로. 프리셋 클릭 체감 시간 **89ms → 41~47ms**(390px 헤드리스 기준).
- 겸사겸사 **예보 요청 400 버그**도 고쳤습니다 — 마지막 밤의 새벽 시간을 받으려고 `end_date`를 하루 더 보내는데, 예보 범위 마지막 날(오늘+15)에서는 그게 범위를 넘어 400이 났습니다. `clampEnd()`로 **오늘+15일을 넘지 않게** 잘라, 16일 범위 예보가 한 번에 정상으로 들어옵니다(12/7 구름 100% → 후보 제외 확인).

### 3) 🌀 라이브 뷰 관성 — 손을 떼는 순간의 1프레임 걸림 제거 (`app.js`)
- 원인: `inertStart()`가 `requestAnimationFrame(step)`을 걸고, `step()`이 방위·고도를 바꾼 뒤 `kickLive()`를 불러 **그리기가 다음 rAF(1프레임 뒤)** 에 이뤄졌습니다. 손을 떼면 16~33ms 멈칫한 뒤 관성이 시작되는 것처럼 보였습니다.
- 수정:
  - `step()`이 **같은 프레임에서 바로 `liveDraw()` + `syncLiveInputs()`** 를 호출합니다(이중 rAF 제거).
  - 첫 스텝의 `dt` 기준을 `performance.now()`가 아니라 **마지막으로 손가락이 실제 움직인 시각(`dragVel().t`)** 으로 잡고, `dt`는 `Math.max(1, Math.min(32, …))`로 다듬어 0·음수·큰 틈에서도 튀지 않게 했습니다.
  - 관성 파라미터(τ 380ms · 정지 1°/s · 1.3배 · 안전 상한 2.8s)와 취소 조건은 그대로입니다.

### 4) ✅ 검증
- 신규 `tools/test_weekend_preset.py` — **113개 확인 전부 통과**(로컬). 가짜 시계로 평일(화 12/1)·토·일을 재현하고 예보를 주입해 확인했습니다.
  - **A 토요일**: 칩 2개(토·일), 금요일 없음, 더 좋은 밤(일 11/29) 자동 선택, 22:00 전환.
  - **B 화요일(구름 10/45/85%)**: 금·토·일 3칩 → 관측 지수 **금 67 > 토 48 > 일 25**, 금요일 자동 선택, 이유 `구름 금 10% · 토 45% · 일 85%`.
  - **C 예보 없음**: 달빛 기준(금 18% · 토 11% · 일 6% → 일요일), **D 일부만 예보**: 구름 빼고 공정 비교.
  - **E 칩 전환**: 금 → 일 → `dateInput` 12/6·요약 `12월 6일 (일)`·달 `18%→6%`·지수 `67→25`, 직접 고른 뒤 추천이 날짜를 빼앗지 않음.
  - **F 숨김**: 오늘 밤·별 보기 좋은 날·날짜 직접 변경 → 전환 바 숨김. **G 일요일**: 오늘 일 11/29 기본 → 다음 주 토 12/5 전환.
  - **I·J 별 보기 좋은 날**: 12/7(구름 95%·비 1.2mm) 대신 **12/4(구름 5%·달 18%)** 선택, 12/7은 12점으로 감점, 카드 3장에서 12/7 제외·1위 12/4, 예보 없음이면 달이 가장 어두운 12/8, 16일 전부 흐리면 범위 밖 12/30.
  - **H 레이아웃**: 320 / 390 / 320 레드라이트 / 가로 844×390 / 1280 / 단일 파일판 모두 **넘침 0px**, 칩 1줄(28~32px), 빠른 버튼 줄과 겹침 0, 콘솔 오류 0.
- 신규 `tools/test_live_handoff.py` — **15개 확인 전부 통과**. 손을 떼면 **첫 프레임에 이미 그려짐**(first_move_idx 1, draws +1), 관성 프레임마다 **정확히 1.00회** 그리기, 46~76° 더 돌고 스스로 정지(마지막 프레임 0.000°), 390·320·단일 파일판 모두 통과.
- 회귀: `tools/test_live_inertia.py` **18개 전부 통과**(A 33.2°/1678ms · 플릭 160.9°/2217ms · A5 정체 프레임 유지), `tools/check_live_quick.py` **10개 전부 통과**(빠른 줄 4개·넘침 0), `tools/test_live_guide.py` **A~I + 레이아웃 5종 전부 통과**.
- 이 실행 환경의 시계가 2026-11-28이라 Open-Meteo가 예보 범위를 거절(HTTP 400)합니다 — 앱은 「예보 없음」으로 정상 폴백하며, 콘솔 오류는 그 리소스 실패뿐입니다(앱 오류 0건).

### 5) ✅ 배포 · 실서버 검증
- 서비스 워커 캐시 `2026-11-28.13`, `python3 astronomy-site/build.py`로 모바일판·데스크톱판·단일 파일판 재빌드.
- 커밋 `a32bbd5`(이번 주말·별 보기 좋은 날·관성 0프레임 · 캐시 .13) + `91551cf`(README · 예보 요청 400 수정) → `main` 푸시.
- **https://byeolneoul.vercel.app** · **https://lucasorange0302.github.io/byeolbam/** 두 곳 모두:
  - `app.js`(`darkPlanCached`·`weekendSwitch`)·`sky-weather.js`(`clampEnd`)·`sw.js` **.13** 제공 확인.
  - `tools/test_weekend_preset.py` **113개 전부 통과**(주말 3칩·전환·숨김·별 보기 좋은 날·레이아웃 6종), `tools/test_live_handoff.py` **15개 전부 통과**(첫 프레임 그리기·프레임당 1.00회), `tools/check_live_quick.py` **ALL OK · 콘솔 오류 0건**, `tools/test_live_inertia.py` **ALL OK · 콘솔 오류 0건**.
- 실시간(오늘 토 11/28 20시) 화면 확인 — 주말 칩 **`토 11/28(추천)` · `일 11/29`**, 이유 `구름 토 14% · 일 35% — 토요일 밤이 가장 좋아요`, 22:00 전환·넘침 0px.
  - **🌟 별 보기 좋은 날 → 12/9**(구름 8% · 달 0% · 73점). 사용자가 지적한 **12/7은 구름 100%로 후보에서 제외**(10점)됐고, 30일 카드도 `12/9 73점 · 12/14 62점 · 12/15 59점`으로 바뀌었습니다.

## 2026-11-28 저녁 업데이트 (20) — 🌀 라이브 뷰 관성 — 「더 굴러가게」 길고 부드럽게

### 1) 관성 감쇠를 크게 늘렸습니다 (`app.js` · `INERT`)
- 피드백: 실기기에서 밀어 보니 **"아직 좀 뻑뻑해"** → **"더 굴러가게 해줘"**. 감쇠 시간상수·정지 임계값·속도 상한을 한꺼번에 늘려 **스텔라리움처럼 한참 미끄러지다 서서히 잦아드는** 손맛으로 바꿨습니다.
- **감쇠 시간상수 τ `120ms` → `380ms`** — 빠른 스와이프가 **1.6~2.2초** 동안 이어집니다(예전 0.3~0.5초).
- **정지 임계값 `4°/s` → `1°/s`** — 끝에서 뚝 끊기지 않고 마지막 프레임이 0.02~0.05°로 잘게 잦아든 뒤 멈춥니다.
- **안전 상한 `1.6s` → `2.8s`**, **시작 속도 상한 `900°/s` → `1000°/s`**.
- **뗄 때 속도 1.3배(가벼운 가속감)** — 손가락이 민 만큼보다 조금 더 굴러가 '밀었다'는 느낌을 살립니다(상한은 1000°/s 그대로).
- **속도 표본 계산을 손봤습니다** — 손을 떼기 직전에 **같은 자리 표본이 한두 개 끼는 iOS 터치(합쳐진 이동)나 미세 정체 프레임**을 120ms 창에 넣으면 속도가 뚝 떨어져 관성이 죽었습니다. 이제 **실제로 움직인 마지막 표본을 기준으로** 창을 재고(작은 변화 0.004° 미만·최대 3표본은 건너뜀), 그 앞 120ms 변화량으로 속도를 냅니다.
- **그대로 지킨 안전장치**: 손을 뗀 뒤 **110ms 넘게 멈춰 있었으면 관성 0**(대고 있다가 뗌), **단순 탭 → 천체 카드 열림**(관성 없음), 새 터치·핀치·`🧭 추적`·방위 버튼·슬라이더·확대/축소·🎯 조준·화면 이동·창 내림에서 **즉시 취소**, 고도 **−85°~+89°** 경계 클램프, 천정(68° 위)에서 관성 방위 성분 감쇠.

### 2) ✅ 검증 — `tools/test_live_inertia.py` **18개 확인 전부 통과**
- 기대치를 새 파라미터에 맞게 고쳤습니다(정지 시간 1.0~2.5초·빠른 플릭 1.6~2.7초·거리 하한 15°).
- **A** 빠른 스와이프: 뗀 뒤 **33.2° 더** 돌고 **1690ms** 만에 정지(시작 0.086°/ms) · **A2** 앞 140ms 10.9° → 마지막 프레임 **0.02°** 로 지수 감속.
- **A3** 센 스와이프 **53.7°(1871ms)** > 약한 스와이프 **19.0°(1494ms)** — 힘에 비례.
- **A4** 아주 빠른 플릭(6ms 간격 합성 포인터): **121.2° · 2138ms** 시원하게 미끄러짐.
- **A5 (신규)** 손을 떼기 직전 **같은 자리 표본 2개**를 섞어도 **0.358°/ms·163.3°** 로 정상(0.351°/ms·154.3°)과 같음 — iOS 정체 프레임에 관성이 죽지 않습니다.
- **B** 170ms 멈췄다 뗌 → **관성 0°** · **C** 단순 탭 → 천체 카드 정상(「α Mic」) · **C2** 빈 하늘 탭 → 시선 그대로.
- **D** 관성 중 `🧭 추적` ON → 즉시 정지 · **E1** 새 터치 → 즉시 정지 · **E2** 관성 중 🎯 조준 → 즉시 정지하고 목표로 이동.
- **F** 천정 **+89.00°** · 발밑 **−85.00°** 경계 유지 · **G** 관성 중 조준 유도 각거리 72.1°→27.5° 가 샘플 간 3.65° 이하로 연속.
- **H** 방위·고도 슬라이더 동기화(233/232.8 · 39/38.9) · 넘침 0 · 캔버스 정상, **320px 35.9°(1725ms) / 1280px 129.8°(2210ms) / 단일 파일판 58.6°(1912ms)** 도 같은 관성.
- 회귀: `tools/check_live_quick.py` **10개 확인 전부 통과**, `tools/test_live_guide.py` **A~I + 레이아웃 5종 전부 통과**, `tools/test_live_motion.py` **10개 장면 전부 통과**, 콘솔 오류 0건.
- **`tools/test_live_guide.py` H-1280 한 곳 보정(앱 동작 아님, 시험지 쪽)** — 금성이 지평선 아래(고도 −46°)일 때 방위 70° 차가 실제 각거리로는 47°로 줄어, 1280px 넓은 무대에서는 유도등 대신 「시야 안」이 맞는 상태였습니다. 배포본(`.11`)에서도 같은 결과임을 확인하고, **방위 차를 고도 cos 로 나눠** 목표가 확실히 시야 밖(64.5°)이 되도록 고쳤습니다 — 시각에 따라 목표 고도가 달라져도 같은 확인이 됩니다.

### 3) ✅ 배포 · 실서버 검증
- 서비스 워커 캐시 `2026-11-28.12`, `python3 astronomy-site/build.py` 로 모바일판·데스크톱판·단일 파일판(`별너울지도.html`) 재빌드.
- 실서버(헤드리스) 검증 — `https://byeolneoul.vercel.app`·`https://lucasorange0302.github.io/byeolbam/` 두 곳 모두:
  - `app.js` `tau 380 / stop 0.001 / boost 1.3 / maxT 2800`, `sw.js` **.12** 제공 확인.
  - `tools/test_live_inertia.py` **18개 확인 전부 통과** — Vercel A 31.5°(1661ms)·플릭 167.1°(2251ms)·A5 0.335→0.325°/ms, Pages A 33.2°(1672ms)·플릭 156.1°(2197ms)·A5 0.375→0.335°/ms, 320/1280/단일 파일판 모두 통과, **콘솔 오류 0건**.
  - `tools/check_live_quick.py` **10개 확인 전부 통과**, `tools/test_live_guide.py` **A~I + 레이아웃 5종 전부 통과**(H-1280 시야 밖 64.3°) — 두 곳 모두 콘솔 오류 0건.
- 커밋 `eaaa230` (관성 「더 굴러가게」 · 캐시 2026-11-28.12).

## 2026-11-28 오후 업데이트 (19) — 🌀 라이브 뷰 관성 드래그 회전 · 「🌙 밤 22시」 빠른 버튼 정리

### 1) 스텔라리움식 **관성 드래그 회전** (`app.js`)
- 실시간 트래킹(🧭 센서)이 **꺼져 있을 때**, 하늘을 손으로 밀고 떼면 민 힘(속도)만큼 **조금 더 부드럽게 감속하며 돌아갑니다**. 스텔라리움에서 하늘을 끌어 던진 느낌입니다.
- **속도는 드래그 그 자체에서 잽니다** — 손가락이 움직이는 동안 최근 120ms 의 방위·고도 변화량을 표본으로 쌓고, 방위는 드래그가 이미 쓰는 감도(`live.fov ÷ 화면 높이`, 도/px)로 계산된 값이라 **시작 감도가 손가락과 정확히 같습니다**. 표본은 0.6 비율로 이어 받아 손떨림을 덜어냅니다.
- **손을 뗀 뒤 110ms 넘게 멈춰 있었으면 관성이 생기지 않습니다** — 단순 탭(천체 정보 카드 열기)이나 손가락을 대고 있다가 떼는 동작에서 하늘이 미끄러지지 않습니다.
- 감속은 **지수 감쇠**(시간상수 120ms)입니다. 빠른 플릭이면 0.4~0.7초에 자연히 멈추고, 4°/s 아래로 줄면 끝납니다(안전 상한 1.6초). 시작 속도는 900°/s 로 제한합니다.
- 고도는 기존 한계 **−85°~+89°** 를 그대로 지킵니다. 경계에 닿으면 그 축의 속도만 0이 되어 하늘이 멈추고, 방위는 계속 미끄러집니다.
- 천정(68° 이상)에서는 방위 회전이 화면에서 '돌기'로 보이므로 **관성의 방위 성분만 90°에서 40%까지** 부드럽게 줄입니다(드래그 감도 자체는 그대로).
- **즉시 취소되는 순간**: 새 터치(pointerdown) · 두 손가락 핀치 · `🧭 추적`(실시간 트래킹) 켜기 · 방위 버튼/방위·고도·시야 슬라이더 · 확대/축소 · 도감·기록관의 🎯 조준(`aimAt`·`aimRaDec`) · 다른 화면으로 이동 · 창을 내릴 때. 트래킹이 켜지면 매 프레임 검사해 바로 양보합니다(폰이 시선의 주인).
- 관성 중에도 하늘 캔버스와 **목표 천체 방향 화살표·남은 각도·조준 링이 같은 프레임에 함께** 움직입니다(`kickLive()` 가 같은 rAF 에서 그립니다).

### 2) 라이브 뷰에서 「🌙 밤 22시」 빠른 버튼을 뺐습니다 (`index.html`, `app.js`, `styles.css`, `layout-mobile.css`)
- 빠른 줄(`⚙ 조작 · 🕒 시각 · 🎯 방향 맞추기 · 🧭 추적`)의 **`🌙 밤 22시` / `☀️ 지금` 칩**(`#liveNightBtnQ`)과 무대 아래 낮 안내 줄의 **`🌙 밤 22시 하늘 보기`** 버튼(`#liveNightBtn`)을 없앴습니다.
- 원하는 시각은 **🕒 시각 카드**가 맡습니다 — 프리셋 `지금 · 일몰 · 20시 · 22시 · 자정 · 새벽 2시`, 0~24시 슬라이더, 날짜·시각 입력. 시뮬레이션에서 **지금으로 돌아오는 길도 그 카드의 「지금」** 입니다.
- 낮 안내 줄 문구는 버튼 대신 **`🕒 시각`에서 밤으로 바꿔 보세요** 로 바꿨습니다(데스크톱 무대 아래 `.live-foot`, 모바일은 무대 안내 칩으로 같은 정보를 봅니다).
- 버튼이 다섯 개에서 네 개로 줄어 **320px 에서도 한 줄**이며, 여백을 5px→6px, 글자를 한 단계 키워(0.64→0.66rem) **더 여유 있게** 정리했습니다. 가로모드·1280px·레드라이트도 한 줄입니다.
- **「오늘 밤」 탭의 `#dayNote` 안 「🌙 오늘 밤 22:00로 보기」 버튼은 그대로** 둡니다(오늘 밤 화면의 기능입니다).

### 3) ✅ 검증
- 신규 `tools/test_live_inertia.py` — 실제 화면에서 드래그→뗌을 재현해 **16개 확인 전부 통과**.
  - **A** 빠른 스와이프: 뗀 뒤 **8.1° 더** 돌고 **318ms** 만에 정지(시작 0.067°/ms) · **A2** 앞 140ms 5.8° → 마지막 프레임 0.36° 로 지수 감속.
  - **A3** 센 스와이프 12.2° > 약한 스와이프 3.9° — **힘에 비례**.
  - **A4** 아주 빠른 플릭(6ms 간격 합성 포인터): **38.5° 더** 돌고 **444ms** 만에 정지.
  - **B** 스와이프 후 170ms 멈춘 채 뗌 → **관성 0°** · **C** 단순 탭 → 관성 없음 + 천체 정보 카드 정상(「ψ1 Lup」) · **C2** 빈 하늘 탭 → 시선 그대로.
  - **D** 관성 중 `🧭 추적` ON → 즉시 정지 · **E1** 새 터치 → 즉시 정지 · **E2** 관성 중 🎯 조준 → 즉시 정지하고 목표로 이동.
  - **F** 천정 **+89.00°** · 발밑 **−85.00°** 경계를 넘지 않음 · **G** 관성 중 조준 유도 각거리 61.2°→64.3° 가 샘플 간 0.27° 이하로 연속 이동.
  - **H** 방위·고도 슬라이더가 관성 위치와 동기화(202/202.4 · 34/34.1) · 넘침 0 · 캔버스 정상, **320px 9.2° / 1280px 34.6° / 단일 파일판 14.6°** 도 같은 관성.
- 신규 `tools/check_live_quick.py` — 빠른 줄 **10개 확인 전부 통과**: 390·360·320·320 레드라이트·가로모드(844×390) 모두 **버튼 4개·한 줄·32~38px**, `🌙 밤 22시` 요소 없음, 넘침 0px, 1280px(36px)·단일 파일판도 통과. 낮 안내 줄은 버튼 0개 + `🕒 시각` 안내, **시각 카드 「22시」로 밤하늘 이동**도 정상.
- 회귀: `tools/test_live_guide.py` **A~I + 레이아웃 5종 전부 통과**(빠른 줄 이제 4개, 겹침 0), `tools/test_live_motion.py` **10개 장면 전부 통과**, 콘솔 오류 0건.
- 스크린샷: `screenshots/live-inertia/quick-320.png`·`quick-390.png`·`quick-landscape.png`·`quick-1280.png`(빠른 줄 네 개), `inertia-flick-390.png`·`inertia-320.png`·`inertia-single-390.png`.

### 4) ✅ 배포
- 서비스 워커 캐시 `2026-11-28.11`, `python3 astronomy-site/build.py` 로 모바일판·데스크톱판·단일 파일판(`별너울지도.html`) 재빌드.
- 실서버(헤드리스) 검증: `https://byeolneoul.vercel.app`·`https://lucasorange0302.github.io/byeolbam/` 두 곳 모두 관성 16개 확인 전부 통과, 빠른 줄 10개 확인 전부 통과, 단일 파일판도 통과, 콘솔 오류 0건. `tools/test_live_guide.py` 도 실서버에서 A~I + 레이아웃 5종 통과(빠른 줄 네 개).
- 커밋 `9fe73e8` (관성 회전 · 「🌙 밤 22시」 정리 · 캐시 2026-11-28.11).

## 2026-11-28 오후 업데이트 (18) — 🎯 라이브 뷰 조준 유도: 방향 화살표·유도등 · 조준 링 · 도착 강조

### 1) 「조준」이 라이브 뷰에 **목표를 남깁니다** (`app.js`)
- 도감(대표 48종·전체 2,571종·88별자리)·우주 최고 기록관·퀴즈·행성표의 🎯 조준은 모두 `aimAt()`·`aimRaDec()` 를 지나갑니다. 이제 그 끝에서 `aimSet()` 이 목표를 **`aim` 상태**에 담아 둡니다.
  - 목표는 **이름 + (행성·달·별자리·별은 kind/key, 도감·자료관은 적경·적위)** 로 보관하고, 그때그때 현재 시각으로 방위·고도를 다시 계산합니다. 시각 카드로 하늘 시각을 바꿔도 목표가 하늘에 붙어 있습니다.
  - **실시간 트래킹(🧭 센서)을 켜 둔 채 폰을 돌려도, 드래그·방위 버튼·슬라이더·「처음 시선」으로 시선을 옮겨도 목표가 지워지지 않습니다.** 해제는 안내 바의 **✕** 하나로만 됩니다(예전에는 드래그·버튼이 `state.follow` 를 지워 유도가 사라졌습니다).
- 센서를 끈 상태에서 조준하면 기존처럼 시선이 목표 쪽으로 부드럽게 돌아가고, 센서 추적 중에는 **폰이 시선의 주인**입니다(시선을 빼앗지 않음).

### 2) 시야 밖 — 화면 가장자리 **방향 화살표(유도등) · 목표 이름 · 남은 각도**
- 목표가 화면 밖이면 화면 가장자리에 **은은한 펄스 유도등**(금색 원 + 방향 화살표)을 띄우고, 옆에 **목표 이름 · 남은 각도(예: `62°`)** 알약을 붙입니다. 목표가 지평선 아래면 **`지평선 아래`** 표시가 함께 나옵니다.
- 화살표 방향은 투영 기준틀로 계산합니다 — `θ = atan2(화면 오른쪽 성분, 화면 위 성분)` 이라 넓은 시야·천정 근처에서도 목표가 있는 쪽을 정확히 가리킵니다. 정확히 등 뒤(투영이 발산하는 자리)에서는 방위 차의 부호로 좌우를 정해 화살표가 사라지지 않습니다.
- **남은 각도**는 화면 중심 방향과 목표 방향의 구면 각거리(0~180°)입니다.
- 유도등은 **HUD 칩 줄·상단 안내 바·하단 ⚙ 조작 줄·확대/축소 열을 피한 안전 사각형**의 타원 위를 돕니다(반지름 22px만큼 줄여 44px 유도등이 밖으로 나가지 않음). 알약은 오른쪽·왼쪽·위·아래 네 자리 중 **HUD·버튼과 겹치는 넓이에 벌점을 매겨** 가장 덜 부딪히는 자리를 골라 놓습니다.

### 3) 시야 안 — 조준 유도 링 · 중앙 진입 시 **도착 강조**
- 목표가 화면 안에 들어오면 유도등이 사라지고 **천체 자리에 조준 링**(금색 원 + 네 방향 눈금 + 바깥 펄스)이 그려집니다.
- 화면 중심에서 **4° 이내**로 들어오면 **도착 강조** — 링이 커지고 안쪽 링·은은한 발광과 함께 **`🎯 찾았어요!`**, 천체 이름이 표시되며 안내 바도 「찾았어요!」로 바뀝니다.
- 링은 하늘 캔버스 위에 겹친 **전용 캔버스**(`#liveGuideCanvas`)에 25fps로 다시 그립니다 — 별·은하수를 매 프레임 다시 그리지 않아 펄스가 부드럽고 배터리 소모가 적습니다.
- 상단 안내 바에는 **목표 이름 · 상태(시야 밖/시야 안/찾았어요! · 남은 각도 · 지평선 아래) · ✕** 가 항상 있습니다. 유도 레이어는 `pointer-events: none` 이라 도감 카드 열기·천체 누르기·드래그를 막지 않습니다(✕ 버튼과 안내 바만 클릭 가능).
- 하늘 투영식은 `liveProjector()` 로 묶어 **하늘 그리기와 유도가 같은 화면 좌표**를 쓰도록 했습니다(동작은 기존과 동일).

### 4) ⚙ 조작 밖 — 「🧭 추적」 버튼으로 실시간 트래킹 바로 켜기/끄기 (`index.html`, `app.js`, `styles.css`, `layout-mobile.css`)
- 라이브 무대 아래 떠 있는 컨트롤 줄(`⚙ 조작 · 🕒 시각 · 🎯 방향 맞추기`)에 **`🧭 추적`** 버튼을 넣었습니다. 이제 센서 시트를 열지 않고도 한 번에 실시간 트래킹(`track.on`)을 켜고 끌 수 있습니다.
- **상태는 ⚙ 조작 안의 「🧭 센서로 하늘 비추기」와 100% 같습니다.** 둘 다 같은 `enableSensor()`·`disableSensor()` 를 부르고, 단일 갱신 함수 `setSensorUi()` 가
  - `aria-pressed`(켜짐 true / 꺼짐 false), **활성 스타일**(금색 배경·테두리 + 은은한 펄스), **오류 상태**(권한 거부·센서 없음 → 빨간 테두리), `aria-label`(켜기/끄기), `title` 을 **동시에** 바꿉니다. 한쪽을 누르면 다른 쪽도 즉시 같은 상태가 됩니다(실시간 동기화).
  - iOS 센서 권한 요청(`DeviceOrientationEvent.requestPermission`)도 같은 함수를 지나므로 **두 버튼의 동작·권한 흐름이 완전히 동일**합니다.
  - HUD 의 「센서 연결됨/나침반 모드/센서 차단됨」 칩도 같은 함수가 갱신합니다.
- **좁은 화면을 위해**: 400px 이하에서 빠른 줄 버튼의 여백·글자를 한 단계 줄이고, 360px 이하에서는 「🎯 방향 맞추기」를 「🎯 조준」으로 짧게 씁니다(버튼에는 `aria-label="지금 보는 방향으로 나침반 맞추기"` 를 그대로 두어 읽기 프로그램에는 뜻이 남습니다). 그래서 **320px 에서도 다섯 버튼(⚙ 조작 · 🕒 시각 · 🎯 조준 · 🧭 추적 · 🌙 밤 22시)이 한 줄(32px)** 에 앉고, 가로모드(844×390)·1280px 에서도 한 줄입니다. (이후 업데이트 (19)에서 `🌙 밤 22시` 를 빼 **네 버튼**이 되었습니다 — 위 (19) 참고.)

### 5) ✅ 검증 · 배포
- 신규 `tools/test_live_guide.py` — 실제 화면에서 **A~H 12개 확인 전부 통과**.
  - **A** 도감 대표 카드 → 조준: 목표 유지·라이브 화면 전환·안내 바 이름 일치.
  - **B** 전체 도감(2,571종) 카드 → 🎯: 적경·적위 목표로 진입.
  - **C** 최고 기록관 → 🎯, **D** 행성표 → 🎯 (행성 종류·키까지 확인).
  - **E** 트래킹 ON + 70° 돌린 상태: 왼쪽 θ **−73°** / 오른쪽 θ **+78°**, 남은 각도 **62°**·**46°**, 유도등·알약 표시, **목표 유지** — HUD·버튼과 겹침 0.
  - **F** 목표 쪽으로 돌리기: 중앙 **0.2°** → 도착 `True`, 링 픽셀 81, 「찾았어요!」, 유도등 숨김.
  - **F2** 적위 −85°(지평선 아래) 목표: 고도 **−37.5°** 에서 `지평선 아래` 표시.
  - **G** ✕ 해제: 목표·안내 바·링 픽셀 0.
  - **H** 390 / 320 / 320 레드라이트 / 가로모드 844×390 / 1280px: 가로 넘침 **0px**, 유도등·알약·안내 바가 무대 안, HUD·버튼·중앙 카드와 겹침 **0**, 빠른 줄 한 줄(32~38px)·버튼 5개·「🧭 추적」 존재.
  - **I** 빠른 트래킹 토글: 「🧭 추적」 클릭 → 센서 켜짐·두 버튼 `aria-pressed=true`·HUD 칩 변경 → ⚙ 조작 패널의 센서 버튼 클릭 → 둘 다 `false`. 단일 파일판에서도 유도등·넘침 0 확인.
- 회귀: `tools/test_live_motion.py` **시나리오 9개(A~I) + 대조군 전부 통과**, `tools/test_live_ground_grid.py` **37건**, `tools/test_live_sun.py` **17건** 통과, 콘솔 오류 0건.
- 스크린샷: `screenshots/live-guide/guide-edge-390.png`(시야 밖 유도등), `guide-arrived-390.png`(도착 강조), `guide-track-on-390.png`(🧭 추적 켜짐), `guide-320.png`, `guide-844x390.png`, `guide-1280.png`.
- 서비스 워커 캐시 `2026-11-28.10`, `build.py` 로 모바일판·데스크톱판·단일 파일판(`별너울지도.html`) 재빌드.
- 실서버(헤드리스) 검증: `https://byeolneoul.vercel.app`·`https://lucasorange0302.github.io/byeolbam/` 두 곳 모두 A~I 전부 통과, 단일 파일판(`별너울지도.html`)도 통과, 콘솔 오류 0건. 커밋 `dd52f7f`(조준 유도) · `9b84f1d`(🧭 추적 버튼).

### 6) 남은 것
- iOS 실기기 자이로에서 유도등이 손떨림 없이 따라오는지는 제가 직접 볼 수 없습니다 — 남현님 아이폰에서 한 번 봐 주세요(특히 폰을 크게 돌릴 때).
- 지평선 아래 목표는 화면을 −85°까지 내려야 링이 보입니다. 유도등은 그 방향(아래)을 가리키고 각도를 알려 줍니다.

## 2026-11-28 오후 업데이트 (17) — 🧭 라이브 하늘: 창 복귀 시 각도 재정렬 · 천정(+88°) 각도 급변 수정

### 1) 창을 내렸다 돌아오면, 이전 각도가 아니라 지금 폰이 향한 방향으로 (`app.js`)
- **증상(남현님 제보)**: 라이브 뷰에서 🧭 센서 추적을 켜 둔 채 앱/브라우저를 내렸다가, 폰을 다른 방향으로 돌려 다시 열면 화면이 **내리기 직전 각도에 머물러** 있었습니다(그 뒤로도 좀처럼 따라오지 않음).
- **원인**: 자이로(`devicemotion`) 표본은 화면을 보고 있는 동안만 옵니다. 백그라운드에서 돈 회전은 통째로 사라지는데, 복귀 뒤에도 `track.q` 를 그대로 두고 **그 자리에서 적분을 이어 붙였습니다**. 기존 복귀 처리도 ① `>25°` 차이일 때만 ② 나침반 중앙값·이상치 차단(45° 넘는 변화는 12표본 연속一致까지 무시)을 통과해야 ③ 움직임 게이트(`track.gate`)가 0인 동안은 보정이 아예 꺼져 있어, 90°/180° 회전은 사실상 재정렬되지 않았습니다.
  - 특히 `eabd858`에서 들어온 움직임 게이트·정지 수렴 로직이 복귀 직후에도 "움직이는 중"으로 판단해 방위 보정을 막았습니다.
- **수정**: `trackRealign()` 을 두고, ① 창 숨김(`visibilitychange: hidden`) ② 복귀(`visible`) ③ `pageshow`(뒤로 가기 캐시) ④ 표본이 끊긴 `focus` ⑤ 자이로가 0.6초 넘게 끊겼다 돌아온 순간 — 에 복귀 직후 **들어오는 오일러(alpha·beta·gamma)·나침반 표본으로 `track.q` 와 화면 방위·고도를 한 번에 재정렬**합니다.
  - 재정렬할 때 낡은 자이로 델타(`track.rot`)·움직임 게이트·각속도를 비우고, 나침반은 **회전을 '이상치'로 버리지 않도록 새 기준으로** 받습니다(`compReset`).
  - 정렬 뒤 **0.9초**는 오일러·나침반 자세를 그대로 따라가, 백그라운드 큐에서 몰려온 낡은 표본이 섞여도 마지막 실제 자세로 수렴합니다.
  - 백그라운드 중에 도착한 표본은 적분하지 않습니다(`document.hidden` 이면 무시).
  - 90°/180° 같은 큰 차이는 **한 프레임에**, 몇 도 차이는 몇 프레임에 걸쳐 옮겨 화면이 예전 각도에서 미끄러져 오지 않게 했습니다.
- 검증 훅: `LiveSky.realign(reason)`(직접 부르기). 실기기에서는 위 다섯 경로가 자동으로 부릅니다.

### 2) 천정(+88°) 최고 각도에서 각도가 급변 (`app.js`)
- **증상(남현님 제보)**: "라이브뷰에서 최고 각도 높이로 올라가면 각도가 자꾸 급변해".
- **원인 ①(결정적)**: 하늘을 그리는 기준틀이 고도 **87.4°**(`|fwd.z| > 0.999`)를 넘는 순간 기준 벡터를 `[0,0,1]` → `[0,1,0]` 으로 바꿔 오른쪽 벡터를 다시 만들었습니다. 그 전환이 방위축 둘레 **80~97° 회전**이라, 천정을 보려고 고도를 올리면 하늘 전체가 홱 돌아 보였습니다(측정: 상향 80.0°, 하강 96.6°).
- **원인 ②**: 시선이 수직에 가까워지면 방위는 **고도 오차 ÷ cos(고도)** 만큼 증폭됩니다 — 85°에서 3.4배, 89°에서 17배. 0.3° 손떨림이 방위 5~17° 로 보이고, 나침반 보정이 그 흔들림을 따라가며 화면이 떨렸습니다. 또 오일러 각도는 beta≈0·180(천저·천정)에서 특이점이라 그 근처의 alpha·gamma 로 방위·롤을 만들면 믿을 수 없습니다.
- **수정**:
  1. 기준틀을 `camBasis(방위, 고도)` 로 뽑아 **고도 ±90°에서도 끊김 없는** 오른쪽 벡터(항상 `(cosA, −sinA, 0)` = 방위가 정하는 수평 방향)를 씁니다. 기준 벡터 전환을 없앴습니다.
  2. `polarGain()` — 고도 **68° → 84°** 사이에서 방위를 나침반·오일러로 끌어당기는 힘을 부드럽게 0으로 줄입니다(자이로 자세만 유지). 경계 고정·복귀 시 오일러 자세 재구성도 84° 위에서는 쓰지 않습니다.
  3. `azTol()` — 방위 손떨림 판정폭을 `0.25° ÷ cos(고도)` 로 넓혔습니다(85°에서 2.9°, 89°에서 14°). 폰을 안 돌렸는데 화면 방위만 흔들리지 않습니다.
  4. 자이로가 없는 기기(나침반 모드)에서도 천정·천저 근처는 **고도만** 오일러에서 따라가고 방위는 지키도록 했습니다.
- 남현님이 요청한 **지평선 아래 −85° 클램프와 복귀 로직은 그대로**입니다(회귀 D·E 통과).

### 3) ✅ 검증 · 배포
- `tools/test_live_motion.py` **시나리오 9개(A~I) + 대조군(A0) 전부 통과** (가상 시계 + `LiveSky.feed()` 실제 처리 경로).
  - **F** 숨김 → **90° 회전** → 복귀: `+100.0°` → 복귀 첫 표본 `+190.0°`(카메라 +190.0°) — 예전엔 `+100.0°` 그대로.
  - **G** 숨김 → **180° 회전 + 25° 상향** → 복귀: `+100.0°` → `+280.0°`·고도 `+35.0°`.
  - **H** 복귀 직후 백그라운드 큐의 **낡은 표본 4개** 뒤 새 자세: 첫 표본 `+190.0°`, 0.5초 뒤 `+190.0°`·`+35.0°`.
  - **I** **천정(+88°) 진입·3초 체류·하강**: 화면 기준축 회전 최대 **상향 0.00° · 체류 0.00° · 하강 5.00°**(하강 5°는 300°/s 한계 안의 실제 방위 이동) · 방위 최대 0.00/0.00/5.00°. 예전엔 상향 80.0°, 하강 96.6°가 튀었습니다.
  - 기존 A·A0·B·C·D·E(움직이는 중 잡음 무시·정지 수렴·큰 나침반 오차 무시·−80°·−85° 복귀)도 그대로 통과.
- 라이브 회귀: `tools/test_live_ground_grid.py` **37건**, `tools/test_live_sun.py` **17건** 전부 통과, 콘솔 오류 0건.
- 새 검증 훅: `LiveSky.basis()`(화면을 그릴 때 쓰는 fwd·right·up 기준틀), `LiveSky.realign()`.
- 서비스 워커 캐시 `2026-11-28.9`, `build.py` 로 모바일판·데스크톱판·단일 파일판(`별너울지도.html`) 재빌드.
- 실서버(헤드리스) 검증: `https://byeolneoul.vercel.app`·`https://lucasorange0302.github.io/byeolbam/` 두 곳 모두 위 시나리오 전부(A~I + 대조군) 통과, `test_live_ground_grid.py` 37건·`test_live_sun.py` 17건 통과, 단일 파일판(`별너울지도.html`)도 F·G·I 통과, 콘솔 오류 0건. 커밋 `24adacc`.

### 4) 남은 것
- iOS 실기기에서 창을 내렸다 올리기·천정 보기는 제가 직접 확인할 수 없습니다 — 남현님 아이폰에서 한 번 봐 주시면 좋습니다(특히 홈 화면 앱으로 열었을 때).
- 나침반 모드(자이로 없는 기기)는 천정·천저 근처에서 방위를 일부러 멈춥니다. 그 구간에서 제자리에서 몸을 돌리면 방위 표시가 늦게 따라올 수 있습니다(화면 자체는 고도·자이로로 유지).

## 2026-11-28 오후 업데이트 (16) — 🎯 퀴즈 「문제 범위 × 문제 난이도」 분리 · 색다른 유형 8종

### 1) 문제 범위와 문제 난이도를 **따로** 고릅니다 (`quiz.js`)
- **무엇을**: 기존의 단일 3단계(초급·중급·도전)를 없애고, 성격이 다른 두 축을 독립 선택으로 나눴습니다. 3×3 = **9가지 조합**이고 조합마다 8문제를 냅니다.
  - **① 문제 범위** — `대표 도감`(48종 · 사진·설명 카드) / `도감 + 88별자리`(48종 + IAU 별자리 88) / `전체 도감`(내장 2,571종 전체)
  - **② 문제 난이도** — `쉬움` / `보통` / `어려움`
- **화면**: 인트로에 `① 문제 범위` 세 버튼, `② 문제 난이도` 세 버튼을 세로로 놓았습니다. 390px 이하에서는 범위가 한 줄씩(이름 + 설명), 난이도는 3칸 세그먼트로 남습니다. 문제 화면 진행 줄 가운데에 지금 조합(`전체 도감 · 어려움`)이 계속 보입니다.
- **기록**: `localStorage('bw.quiz.best')`를 **`범위:난이도` 키**로 저장합니다(`1:1` … `3:3`, 9칸). 인트로의 최고 기록 줄과 결과 화면 모두 지금 조합의 기록만 보여 줍니다. 결과 버튼은 `같은 설정 다시` / `범위·난이도 바꾸기`.
- **유형 안내**: 인트로 오른쪽(모바일은 아래)의 `이 난이도에서 나오는 유형` 목록이 선택한 난이도에 따라 바뀝니다.

### 2) 2,571종 전체가 실제로 문제 재료가 됩니다
- 전체 도감 범위는 `SPACE_CATALOG`의 **2,571종 전부**(은하·성운·성단 2,024 / 항성 514 / 태양계 25 / 블랙홀·펄서 등 8)와 대표 도감 48종을 합쳐 씁니다. 한국어 이름·설명이 없는 항목도 **종류·별자리·카탈로그 번호·적위·계절** 문제로 나옵니다.
- 항목별로 문제 대상이 될 수 있는지 전수 계산했습니다 — **제외 0종**. 종류 문제 2,558종 · 별자리 문제 2,249종 · 적위(한국 관측) 문제 2,538종 · 계절 문제 1,834종 · 카탈로그 번호 문제 2,010종.
- 실제 출제 확인: 범위 3(보통·어려움) 1,000회 = 8,000문제에서 **전체 도감 1,917종**이 실제로 등장했습니다(나머지도 후보로 남아 있어 회차를 늘리면 모두 나옵니다).
- **단, 설명→이름 유형은 한국어 설명이 있는 항목에서만**, **등급 문제(가장 밝은·어두운·맨눈 한계·배수)는 손으로 검수한 대표 도감 48종의 등급에서만** 냅니다. 전체 도감 원본에는 근사·대체 등급이 섞여 있기 때문입니다.

### 3) 난이도가 올라갈수록 색다른 유형 (문제는 전부 데이터에서 자동 생성 · 해설 포함)
- **쉬움 — 기본 4유형 위주**: 별자리 · 천체 종류 · 한 줄 설명→이름 · 가장 밝은 것. 보기 차이를 크게 잡습니다(밝기 문제는 1등급 이상 차이, 눈에 익은 대표 도감 위주). 범위 ②③은 별자리 이름·약자 문제 1개가 섞입니다.
- **보통 — 기본 + 중급 변별**: 위 4유형 + **카탈로그 번호**(M42 ↔ NGC 1976) · **소거형**(속한 별자리가 다른 하나) · **관측 계절** · (범위 ②③) **별자리 이름·약자 / 별자리의 밝은 별**.
- **어려움 — 색다른 유형 8종을 한 판에**: 아래 여섯 가지를 새로 만들고 소거형·짝짓기를 더했습니다.
  1. **카탈로그 번호 ↔ 이름** — `이름→M번호`, `M번호→NGC·IC`, `NGC번호→이름`, `NGC번호→M번호` 4방향. 대표 도감의 `sub`(예: `M42 / NGC 1976`)와 전체 도감의 M·NGC 값을 그대로 씁니다.
  2. **소거형 — 다른 하나 고르기** — `속한 별자리가 다른 하나는?`(같은 별자리 3 + 다른 별자리 1), `천체 종류가 다른 하나는?`(같은 종류 3 + 다른 종류 1).
  3. **어두운 천체 / 맨눈 한계** — `가장 어두운(숫자가 큰) 천체는?`, `맨눈 한계 6등급으로 볼 수 없는 천체는?`(5.4등 이하 3 + 7.2등 이상 1). 도시 하늘 4등급 이야기도 해설에 넣었습니다.
  4. **밝기 차이·배수** — 두 천체의 등급 차(Δm)를 정수로 반올림해 `2.512^Δm` 배수를 고릅니다(Δm 2~5, 0.15등 이내일 때만 출제). 해설에 `5등급 차 = 정확히 100배`를 함께 적습니다.
  5. **적위 → 한국 관측 가능성** — 적위로 `한국(북위 37.2°)에서 한 번도 못 보는 천체`(적위 < −58°, 최고 고도 음수)와 `지는 일 없는 주극성`(적위 > +58°)을 가립니다. 해설에 각 천체의 적위와 최고/최저 고도를 계산해 적습니다.
  6. **계절 추론** — 대표 도감은 `months`(관측 시기)의 다수 계절, 전체 도감은 적경으로 `자정 남중 계절`(적경 10h=봄 … 22h=가을)을 계산합니다.
  7. **짝짓기** — `천체 — 별자리`, `천체 — 종류` 중 바르게 짝지은 것 고르기(나머지 세 개는 다른 천체의 별자리·종류를 섞어 만듭니다).
  8. **별자리 면적** — 88별자리 면적 순위(`areaRank`)로 가장 넓은 별자리 고르기.
- 어려움은 위 유형이 **한 판에 6종 이상** 섞이도록 계획표(`PLANS`)를 두고, 유형이 계속 안 나오면 다른 유형으로 자동 대체합니다(8문제는 항상 채웁니다).

### 4) 정확성 안전장치 (기존 것 유지 + 보강)
- **이름 누설 차단**: `오리온 대성운`·`쌍둥이자리 산개성단`처럼 이름에 답(별자리)이 들어 있는 천체는 별자리·짝짓기 문제에서 빼고, `Zet Oph`처럼 약자가 이름에 든 항목도 제외합니다. `벌집성단 (M44)`처럼 이름에 M 번호가 있으면 `이름→M번호` 문제에서 뺍니다.
- **보기 안전**: 보기 4개는 항상 서로 다르고, 서로를 품는 이름(`헤르쿨레스 구상성단` vs `…(M13)`)은 오답에서 제외합니다. 정답이 보기에 없거나 해설이 빈 문제는 버리고 다시 만듭니다.
- **분류 모호성 차단**: `초신성 잔해`·`행성상성운` 정답에 `성운`을, `행성` 정답에 `왜소행성·위성`을, `항성` 정답에 `변광성·이중성`을 오답으로 쓰지 않습니다(`TYPE_BLOCK`).
- **숫자는 데이터 그대로**: 등급은 소수 한 자리, 적위·고도는 계산값, 면적은 데이터의 `deg²`·순위. 조사는 받침·숫자 읽기까지 계산해 `은(는)` 같은 괄호 표기를 쓰지 않습니다.
- **결과 화면 연결**: 대표 도감 카드는 `도감 · 🎯 조준`, 전체 도감 항목은 전체 도감 카드(`SpaceUI.openCatalogObject`)와 적경·적위 조준(`aimRaDec`), 별자리 문제는 **별자리 카드**(`OneulBam.openConstellation`, 새로 export)와 `aimAt('con', 약자)`로 이어집니다. 문제 피드백 화면에서도 같은 버튼이 나옵니다.

### 5) ✅ 검증 · 배포
- 새 검증 스크립트 **`tools/test_quiz_v2.py` 52개 항목 전부 통과** — 범위·난이도 버튼 3+3과 `aria-pressed`, 조합을 바꾸면 최고 기록 줄·유형 안내가 따라 바뀜, **9개 조합 전부 8문제 완주·8/8 저장**, `bw.quiz.best`에 `1:1…3:3` 9개 키가 따로 저장, 난이도별 유형 구성(쉬움 4종 / 보통 7~8종 / 어려움 8종), 어려움에 `cat·ratio·dim·dec·season·pair·conarea` 실제 출제, 결과 화면에서 **별자리 카드·전체 도감 카드·🎯 조준(라이브 화면 전환)**, 320·390·1280px 가로 넘침 0px, 단일 파일판 동작, **콘솔 오류 0건**. 스크린샷은 `tmp/shots/quiz-v2/`.
- 문제 생성 자체도 전수 점검: 9개 조합 × 120회 = **1,080판 8,640문제**에서 보기 중복 0 · 정답 미포함 0 · 해설 없음 0 · 8문제 미달 0.
- 실서버(헤드리스) 검증: `https://byeolneoul.vercel.app`·`https://lucasorange0302.github.io/byeolbam/` 두 곳 모두 같은 52개 항목 통과(조합 9종 완주·색다른 유형·카드/조준·넘침 0·콘솔 0). 커밋 `d7262c4`.
- 서비스 워커 캐시 `2026-11-28.8`, `build.py` 로 모바일판·데스크톱판·단일 파일판(quiz.js 인라인 포함) 재빌드.

### 6) 남은 것
- 어려움의 적위·계절 문제는 천체의 좌표를 알아야 풀 수 있는 유형입니다(문제 자체가 그것을 묻습니다). 해설에 적위·고도·계산식을 적어 학습으로 이어지게 했습니다.
- 전체 도감 원본 등급에는 근사값이 있어, 등급 문제는 계속 대표 도감 48종으로만 냅니다. 원본 등급을 검수해 넓히려면 별도 데이터 작업이 필요합니다.

## 2026-11-28 오후 업데이트 (15) — 🏆 우주 최고 기록관 신설 (어린이용 카드 15장 · 직접 그린 축척 도해 4종)

### 1) 🏆 「우주 최고 기록관」 새 화면 (`records.js`, `#records`)
- **무엇을**: 어린이가 흥미로워할 우주 최고 기록 15가지를 큰 글씨 카드로 모은 화면입니다. 제일 큰 블랙홀·제일 큰 별·밤하늘에서 제일 밝은 별을 먼저 놓고, 태양계와 은하·우주 기록을 이어 붙였습니다.
- **진입 경로 3가지**: ① `☰ 더보기 → 배움 · 소식 → 🏆 우주 최고 기록관` ② 학습관(`🎓`) 상단의 노란 바로가기 카드 ③ 주소 `#records`(모바일·데스크톱·단일 파일판 공통). 데스크톱 왼쪽 화면 목록에도 '최고 기록관'이 들어갑니다.
- **카테고리 필터**: 전체(15) · ⭐ 별·블랙홀(8) · 🪐 태양계(4) · 🌌 은하·우주(3). 필터를 바꿔도 펼친 카드는 항상 1장이라 화면이 어수선해지지 않습니다.
- **카드 구성**(아코디언, 기본은 첫 카드만 펼침): 한 줄 소개 → **🤯 얼마나 대단할까?**(어린이 눈높이 비유) → 직접 그린 도해 → **관측 수치 카드**(4~5개) → **짧은 Q&A**(접이식) → **확실히 알아 두세요**(측정이 갈리는 값·논쟁 표기) → 🎯 조준 / 📖 도감 버튼 → 자료 출처.
- **🎲 오늘의 기록 뽑기**: 보이는 카드 중 하나를 무작위로 펼쳐 그 자리로 스크롤합니다.

### 2) 📐 직접 그린 SVG 도해 4종 — 외부 이미지 없이 '같은 축척' 비교
- **블랙홀 지평선**: TON 618의 사건의 지평선(지름 약 2,600 AU)과 해왕성 궤도(지름 60 AU)를 같은 축척으로 그리면 해왕성 궤도는 점(4px)만 해집니다. 그 점을 오른쪽 아래에 **확대 원**으로 따로 그려 "실제로는 이만큼 작다"를 한눈에 보이게 했습니다.
- **별 크기**: 태양 자리에 UY 스쿠티(2023년 값 909 R☉, 예전 값 1,708 R☉ 점선)와 스티븐슨 2-18(2,150 R☉)을 놓고, 수성~토성 궤도를 같은 축척으로 겹쳤습니다. 스티븐슨 2-18의 표면이 토성 궤도 바로 밖까지 오는 것이 그림으로 확인됩니다.
- **밝기**: 태양=1 기준 시리우스(25배)·R136a1(약 500만 배)을 **로그 눈금 막대**로 비교합니다(막대 길이가 배수를 그대로 뜻하지 않는다는 캡션 포함).
- **거리**: 프록시마(4.24광년)·시리우스(8.6)·R136a1(16만)·안드로메다(254만)·JADES-GS-z14-0(134억)을 로그 눈금 자 위에 표시했습니다.
- 모두 `role="img"` + `aria-label` + 캡션, 색은 CSS 변수만 써서 레드라이트 모드에서도 대비가 유지되고 320px에서 넘침이 없습니다.

### 3) 🔭 하늘로 이어지는 기록 — 🎯 조준 · 📖 도감
- 시리우스·프록시마·안드로메다(도감 카드 있음), 금성·화성·해왕성·목성(행성 계산), TON 618·스티븐슨 2-18·R136a1·PSR J1748−2446ad·JADES-GS-z14-0(적경·적위)까지 **모든 기록에 조준 버튼**이 있습니다. 누르면 라이브 하늘 화면이 그 방향으로 돌아가고, 지평선 아래면 그 사실을 알려 줍니다.
- 시리우스·금성·화성·해왕성·목성·안드로메다·프록시마는 **📖 도감 카드**(사진·찾는 방법·촬영 팁)로도 이어집니다.

### 4) 🔢 수치의 출처와 '논쟁 중' 표기
- TON 618 660억 배(2004 Hβ) / 407억 배(2019 C IV), 사건의 지평선 1,300 AU(지름 2,600 AU, 빛 15일), 은하 별 전체 무게 640억 태양 질량.
- 스티븐슨 2-18 2,150 R☉(거리 오차 50% 이상, 이론 한계 1,500 R☉ 초과 논쟁) · UY 스쿠티 909 R☉(2023 Gaia DR3, 2012년 값 1,708) · R136a1 광도 470만~720만 L☉, 질량 200~300 M☉ · 시리우스 −1.46등·8.6광년·25 L☉ · 프록시마 4.24광년 · PSR J1748−2446ad 716 Hz(1.396 ms, 적도 0.24 c) · JADES-GS-z14-0 z=14.18(빛 134억 년, 현재 338억 광년) · J1407b 고리 반지름 9,000만 km(200~640배로 연구마다 다름, 2025년 재관측 미검출).
- 측정이 갈리는 항목에는 **확실히 알아 두세요** 상자를 붙였습니다.

### 5) ✅ 검증 · 배포
- 새 검증 스크립트 `tools/test_records.py` **52개 항목 전부 통과**: 진입 경로 3종(해시·더보기 메뉴 실제 클릭·학습관 링크), 카드 15장, 필터 4종 개수(15/8/4/3), 아코디언 1장만 펼침, 도해 4종 렌더(높이·도형 수·캡션·화면 밖 넘침 0), 시리우스·스티븐슨 2-18·금성 조준 → 라이브 화면 전환, 시리우스 도감 카드 열림, 390·320 가로 넘침 0px, 레드라이트 대비 ≥4.5:1, 데스크톱 1280 좌측 레일·도해 폭 910px, 단일 파일판(`별너울지도.html`) 동일 동작.
- 콘솔 오류 **0건**. 서비스 워커 캐시 `2026-11-28.7`, `build.py`로 모바일판·데스크톱판·단일 파일판 재빌드.

### 6) 남은 것
- '가장 큰 별'과 '가장 무거운 블랙홀'은 측정 방법이 갈리는 값이라, 새 논문이 나오면 수치와 '논쟁 중' 표기를 함께 갱신해야 합니다.
- 기록 카드의 '우리 하늘에서는 지금 몇 도' 같은 실시간 고도 표시는 넣지 않았습니다(조준을 누르면 바로 확인됩니다).

## 2026-11-28 낮 업데이트 (14) — 도전 난이도 '전체 도감' 문제도 카드·조준 연결 · 첫 방문 안내 CTA 수리

### 1) 🎯 도감 퀴즈 '도전' 난이도 — 하늘 전체 도감 천체도 결과에서 도감 카드·조준이 열립니다 (`quiz.js`, `space-ui.js`)
- **무엇이 문제였나**: 초급·중급은 대표 도감 카드 id가 있어 결과 화면에 '도감 / 🎯 조준'이 나왔지만, **도전 난이도의 하늘 전체 도감(2,571종) 항목은 카드 id가 없어 이름·해설만** 보였습니다.
- **바뀐 것**:
  - `fromWide()`가 전체 도감 항목의 **id(`i`)·적경(`ra`)·적위(`dec`)** 를 함께 넘깁니다. 같은 천체가 대표 도감(카드·사진·설명)에도 있으면 그 카드 id를 먼저 찾아 이어 줍니다(`id` 일치, 또는 `sub`의 메시에 번호 일치 — M13·M82 등).
  - 대표 카드가 없는 항목은 결과 화면에 **'도감'** 버튼이 붙어 **전체 도감 상세 카드**(`SpaceUI.openCatalogObject`)를 열고, **'🎯 조준'** 버튼은 그 항목의 적경·적위로 라이브 하늘을 조준합니다(`OneulBam.aimRaDec`).
  - 조준 뒤에는 기존과 같이 라이브 하늘 화면으로 넘어가고, 그 방향의 시야 중앙 천체 안내가 갱신됩니다.
- **검증**(390×844, 로컬 빌드·단일 파일판 각각): 도전 난이도에서 전체 도감 문제를 강제로 넣어 결과 화면 버튼 2종을 확인 — `M97 부엉이성운` 카드 열림('부엉이성운 · NGC3587'), `M97` 조준 시 방위 315.7°·고도 36.9°로 이동, `M76 작은아령성운`도 카드('작은아령성운 · NGC0650')·조준(방위 23.6°·고도 5.4°) 정상. 대표 카드가 있는 `M13`·`M82`는 기존 대표 카드로 열림. 콘솔 오류 0.

### 2) 🧭 첫 방문 환영 안내의 '하늘 보러 가기'가 아무 일도 하지 않던 문제 (`splash.js`)
- **원인**: 버튼이 `#today` 로 `scrollIntoView` 만 했는데, 화면 구조(뷰) 모드에서는 비활성 화면이 `hidden` 이라 스크롤할 상자가 없어 그대로 라이브 화면에 머물렀습니다.
- **수정**: 뷰 모드에서는 `__views.go('today')` 로 '오늘 밤' 화면으로 전환하고, 뷰 모드가 아니면 기존 스크롤을 씁니다.
- **검증**: 390×844·1280×800에서 버튼을 누르면 `data-screen` 이 `today` 로 바뀌고 '오늘 밤' 요약이 열립니다.

### 3) ✏️ 문구 — 전체 도감 카드의 '같은 가스云에서' → '같은 가스 구름에서' (`space-ui.js`)

## 2026-11-28 오전 업데이트 (13) — 도감 퀴즈 '하늘 탐험' 신설 · 모바일 레드라이트 진입 · 5인 가상 사용자 전수 점검

### 1) 🎯 도감 퀴즈 「하늘 탐험」 신설 (`quiz.js`, 도감 섹션 세 번째 탭)
- **무엇을**: 도감에서 배운 별자리·천체 종류·밝기 개념을 8문제로 확인하는 퀴즈. 결과에서 틀린 천체를 바로 **도감 카드**로 열거나 **라이브 하늘에서 조준**할 수 있어, 놀이가 관측으로 이어집니다.
- **문제는 데이터에서 만들어집니다** — 정답표를 따로 두지 않아 도감이 바뀌면 문제도 함께 바뀝니다. 네 가지 유형:
  1. **별자리** — '이 천체를 찾아갈 수 있는 별자리는?' (`catalog.con`, 하늘 전체 도감은 `SPACE_CATALOG.c` 약자를 88 별자리 한글 이름으로 변환)
  2. **종류** — '이 천체는 어떤 종류일까?' (성운·은하·항성·산개/구상성단·행성상성운·초신성잔해)
  3. **설명** — 한 줄 소개(`brief`/`x`)만 보고 이름 맞히기
  4. **밝기** — 네 천체 가운데 겉보기 등급이 가장 밝은(숫자가 가장 작은) 것
- **난이도 3단계**: 초급(맨눈·쌍안경 천체, 도감 48종 중 쉬운 것) · 중급(도감 전체 + 별자리) · 도전(내장 2,571종 하늘 전체 도감까지). 도전은 한국어 이름과 설명이 있는 천체만 씁니다.
- **채점·기록**: 문제마다 즉시 정답/오답과 해설, 진행 바, 맞힌 수. 8문제를 마치면 점수·격려 문구·**난이도별 최고 기록**(localStorage `bw.quiz.best`)·다시 볼 천체 목록.
- **정확성 안전장치**: ① 하늘 전체 도감의 카탈로그 안내문(좌표·출처 문구)과 이름이 'NGC…/IC…'뿐인 항목은 문제에서 제외, ② 밝기 문제는 손으로 검수한 대표 도감(48종)에서만 출제(원본 카탈로그에 섞인 근사·대체 등급 배제), ③ 보기 이름이 서로를 포함하는 경우('헤르쿨레스 구상성단' vs '…(M13)')는 오답 보기에서 제외.
- **접근성**: 보기 버튼 최소 높이 50px(모바일 44px 이상), 진행 바 `role="progressbar"`, 해설 영역 `aria-live="polite"`, 레드라이트 모드에서는 CSS 변수만 써서 대비 유지, 320px에서 넘침 0.

### 2) 🔴 모바일 레드라이트 진입 — 점검 결과와 접근성 보강
- **점검**: 모바일 레이아웃은 헤더 도구 버튼을 숨기므로(`layout-mobile.css` 의 `.header-tools > *:not(.more-wrap) { display:none }`) `#btnRed` 가 사라지지만, `layout.js` 가 ☰ 더보기 안에 **'화면 · 공유' 그룹(레드라이트 모드·플랜 공유·글자 크기)** 을 만들어 넣고 있어 실제로는 **하단 탭 '더보기' → 레드라이트** 로 두 번이면 닿았습니다(390×844 실서버에서 확인). 처음 점검에서 이 항목을 `#btnRed` 문자열로만 찾다가 놓쳤고, 잘못 진단해 더보기에 같은 항목을 한 번 더 넣었습니다 — **중복이라 되돌렸습니다.**
- **보강(실제 수정)**: 그 항목이 켜짐/꺼짐 상태를 화면 낭독기에 알리지 않던 것을 `role="menuitemcheckbox"` + `aria-checked` 로 바꾸고, 라벨('켜기/끄기')과 상태가 함께 갱신되도록 `syncRed` 에서 함께 맞춥니다. 헤더 버튼·본문 인라인 링크·키보드 `R` 어느 경로로 바꿔도 메뉴 표시가 따라옵니다.

### 3) 🧭 도감 탭이 3개가 되며 모바일 2열 그리드가 어색하던 문제
- 모바일 `.cat-tabs` 를 2열 → **3열**로 바꾸고, 좁은 폭에서는 탭 안의 숫자 배지(2,571종 등)를 숨겨 '천체 도감 · 별자리 88 · 하늘 탐험' 세 이름이 320px에서도 한 줄에 들어가게 했습니다.

### 4) 👥 가상 사용자 5인(A~E) 점검에서 나온 것과 반영
- **A 초·중등 입문자** — “배운 걸 확인할 게 없다” → **퀴즈 신설**(위 1). 용어는 '겉보기 등급이 작을수록 밝다'처럼 문제·해설 안에서 바로 풀어 씁니다.
- **B 고등·심화** — 개념 검색·앵커·도해·수식은 그대로 정상(단원 29건 검증 통과). 퀴즈 '도전'은 하늘 전체 도감까지 범위를 넓혀 심화 학습의 확인 도구로 쓸 수 있게 했습니다.
- **C 주말 야외 관측자** — 레드라이트는 모바일에서 '더보기 → 화면 · 공유'로 이미 닿았고(점검에서 확인), 그 항목에 켜짐/꺼짐 상태를 추가로 붙였습니다(위 2). 라이브 하늘·지평선 −85°·시각 다이얼·핀치·격자·PWA 경로는 회귀 검사에서 그대로 통과.
- **D 천체사진·장비** — 계산기 4종 입력 예외(0·음수·과대값)에서 NaN/Infinity 표기 없음, 로그·체크리스트·내보내기 경로 정상. 퀴즈 결과의 '🎯 조준'이 촬영 대상 찾기로 이어집니다.
- **E 소형 화면·접근성** — 320×568·844×390에서 가로 넘침 0px, 콘솔 오류 0건. 새 퀴즈도 같은 기준으로 확인했습니다.

### 5) ✅ 검증·배포
- 퀴즈 자체 검증(헤드리스, 390×844 · 320×568 · 1280×800): 탭 전환 → 난이도 3 → 8문제 진행 → 결과·최고 기록 저장 → 같은 난이도 다시 → 더보기 레드라이트 켜기/끄기. **콘솔 오류 0, 가로 넘침 0px**, 세 화면 모두 통과.
- 기존 회귀: `tools/test_learn_units.py` 29/29 · `tools/test_live_sun.py` 17/17 · `tools/test_live_ground_grid.py` 37/37 · `tools/test_live_motion.py` A~E ALL OK · `tools/audit_learn.py` 오류 0 · 넘침 0 · 도해 14.
- 서비스 워커 캐시 `2026-11-28.5`, `build.py` 로 모바일판·데스크톱판·단일 파일판(quiz.js 인라인 포함) 재빌드.

### 6) 남은 것
- 도전 난이도의 하늘 전체 도감 항목은 결과 화면에서 '도감/조준' 버튼이 나오지 않았습니다(이름·해설만) — **2026-11-28 낮 업데이트 (14)에서 전체 도감 카드·적경/적위 조준으로 연결해 해결했습니다.**
- 레드라이트가 모바일에서 '더보기 → 화면 · 공유' 두 단계입니다. 라이브 화면 안에 상시 버튼을 두는 안은 화면 폭(320px)에서 조작 줄이 붐벼 보류했습니다.
- 퀴즈 최고 기록은 브라우저(localStorage)에만 남습니다(로그인·서버 저장 없음).

## 2026-11-28 아침 업데이트 (12) — 학습관 3단원 마저 · 라이브 태양 · 지평선 아래 −85° · 낮 땅 투명도

### 1) 📚 학습관 미수록 단원 3개 추가 (도해 3종 포함)
- **성단과 나이 — 색등급도 전향점이 알려 주는 것**(고등 지구과학Ⅰ·Ⅱ, 케플러 다음·H-R도 뒤에 배치): 같은 성간운에서 태어난 별을 한 장에 늘어놓으면 질량이 큰 별부터 주계열을 떠나므로, 끊기는 자리(전향점)가 곧 나이. 주계열 수명 t ≈ 10¹⁰년 × (M/M☉)^−2.5, 전향점 질량 ↔ 나이 계산, 거리·소광 보정(A_V ≈ 3.1 E(B−V)), 주계열 맞추기, 구상성단 120억~130억 년과 우주 나이 138억 년의 정합까지 담았습니다.
- **태양계 소천체 — 소행성·카이퍼벨트·혜성**(지구과학Ⅰ·Ⅱ): 소행성대 2.1~3.3 AU와 목성 공명이 만든 커크우드 간극(3:1 = 2.50 AU, 5:2 = 2.82, 7:3 = 2.95, 2:1 = 3.27), 트로이군·힐다군, 카이퍼벨트 30~50 AU·산란원반·오르트 구름, 혜성의 핵·코마·이온 꼬리(태양 반대)·먼지 꼬리(궤도 뒤), 명왕성 재분류 3조건, NEO와 DART(디모르포스 주기 32분 단축).
- **쌍성·항성계 — 별의 질량을 직접 재는 유일한 방법**(대학 심화): M₁+M₂ = a³/P², q = K₁/K₂, L ∝ M^3.5, 식쌍성 광도곡선의 주극소·부극소 깊이 차(알골 2.87일), 분광쌍성 시선속도 곡선, 알골 역설(로슈엽·질량 이동), Ia형 초신성·중력파원과의 연결.
- 새 도해 3종을 직접 그린 SVG 로 넣었습니다(`learn-figs.js`): ① 산개성단·구상성단 색등급도 2패널(전향점·적색거성 가지·범례) ② 로그 거리축 위 소행성대·카이퍼벨트 + 혜성의 두 꼬리 ③ 식쌍성 광도곡선과 분광쌍성 시선속도 곡선(진폭 K₁·K₂). 모두 `role="img"`·`aria-label`·캡션·CSS 변수 색(레드라이트 대비 유지), 320px 폭에서 넘침 0.
- 단원마다 한 줄 정의·배지·관측 연결을 붙였고, 개념 검색(전향점·카이퍼벨트·알골)과 앵커 공유 링크, 기본 닫힘 아코디언, 글자 크기 조절이 그대로 동작합니다. 고등 지구과학 묶음 배지는 4단원 → 6단원으로 고쳤습니다.

### 2) ☀️ 라이브 하늘에 해(태양)
- 현재/선택 시각의 태양을 그립니다. 지평선 위에서는 지금까지처럼 빛무리와 함께, **지평선 아래에서는 반투명 땅 너머로** 보이며 깊이 내려갈수록 빛무리를 줄여(0.28 하한) 화면을 압도하지 않게 했습니다.
- 태양을 누르면 정보 카드가 열립니다: 방위·고도, **겉보기 등급 −26.7등**, 오늘 일출/일몰, 남중(정오) 고도, 지구까지 거리(AU), 시지름 약 32′, 표면 온도 5,800 K, 그리고 **태양 직시·광학기기 관측 금지 + ISO 12312-2 태양 필터** 경고 상자. 사진은 NASA SDO·GSFC 실사진 4장(기존 `assets/space/ps-sun-*.jpg`).
- 기존 `skyInfo('sun')` 에 등급·거리를 채우고, 카드에서만 1자리 등급 표기(−26.7)로 다듬었습니다.

### 3) 🔭 지평선 아래 −85°까지 (짐벌락 여유)
- 고도 하한 `ALT_MIN` −30° → **−85°**, 슬라이더 `min` 도 −85°. 센서 자세(`track.q`)·드래그·`setCamAlt`·보정 목표가 모두 같은 경계를 씁니다. −88°는 발밑에서 방위축이 흐려지는 짐벌락에 가까워 −85°에서 멈춥니다.
- 렌더링 범위 `UNDER` −45° → **−90°**: 별·행성·달·태양은 물론 격자도 지평선 아래 −88°까지 이어 그립니다. 아래를 볼 때 −30°·−60°·−80° 고리와 각도 레이블이 함께 나옵니다.
- **발밑에서 올라올 때 표시가 −85°에 멈추던 문제**를 찾아 고쳤습니다. 원인은 두 가지였습니다. ① `setCamAlt` 가 `up × 시선` 축이 흐려지면 기기 x축으로 대체했는데, 그 축이 시선과 수직이 아니어서 −89° 자세를 −85°로 붙이지 못했습니다. → 목표 방향과 현재 시선의 **최소 회전축(dir × target)** 으로 다시 썼습니다. ② 경계에 붙들어 둔 자세의 롤이 뒤집혀 자이로 끄덕임 축이 반대로 작용했습니다. → 범위 밖에서는 **오일러 자세에서 고도·롤을 가져오고 방위만 자이로 값**을 지키며, 경계로 돌아오는 순간 한 번 실제 자세로 맞춥니다(부동소수 0.05° 여유).
- `tools/test_live_motion.py` 에 **E 장면(−88° 요청 → −85° 고정 → 복귀)** 을 추가하고 D 장면을 −80°로 갱신했습니다. 결과: 아래에서 표시 −84.8°, 복귀 끝 오차 0.40°, D −79.8°·복귀 최대 오차 0.53°. 기존 A·A0·B·C 도 그대로 통과.

### 4) 🌤 낮에도 지평선 아래가 뚜렷하게 — 땅을 두 겹으로
- 낮 땅은 이제 **어두운 바탕(0.80~0.88)을 천체보다 먼저** 깔고, 천체를 다 그린 뒤 **옅은 베일(0.10~0.20)** 만 덮습니다. 예전에는 밝은 회색 땅(0.55~0.85)을 나중에 덮어 아래쪽이 안개처럼 밝아지고 별이 묻혔습니다.
- 효과: 10:00·14:00 에 −60°를 내려다보면 지평선 아래 평균 밝기 42(이전 81)·별자리선 픽셀 1,680개 이상, 별 점도 또렷합니다. 지평선 위 하늘과의 경계(밝은 파랑 ↔ 어두운 남색)도 한눈에 구분됩니다.

### 5) ✨ 별·별자리 시인성 (라이브 + 전천 지도)
- **라이브**: 별 코어 반지름 2.6/1.8/1.3/0.9 → **3.0/2.1/1.5/1.05**, 밝은 별(3.2등급까지)에 은은한 광휘 추가, 어두운 별 불투명도 하한 0.36 → 0.42. 지평선 아래 별은 1.35배 크게 + 더 밝게(underFade). 낮에도 별이 0.28 수준으로 남습니다(이전 0.08).
- **별자리 선**: 라이브 굵기 1.15/0.85 → **1.7/1.3**, 불투명도 상한 0.46 → 0.78(낮 감쇠도 0.7 → 0.45). 별자리 이름 불투명도 0.85/0.68/0.52 → 1/0.9/0.78, 라벨 색 #93a9d4 → #c3d4f5(레드라이트 팔레트도 함께 밝힘).
- **전천 지도(SVG)**: 별 점 1.8/1.35/1 → 2.2/1.7/1.3, 불투명도 0.82/0.6/0.4 → 0.95/0.8/0.62, 1등성 반지름 +0.5. 별자리 선 불투명도 상한 0.42 → 0.62·굵기 1.5/1.15, 별자리 이름 9.2/7.8/6.9px·0.66/0.48/0.36 → 10.5/9.2/8.2px·0.9/0.74/0.6, 별 이름 8.5px → 9.5px(굵게, 배경 테두리로 가독성).

### 6) ✅ 검증·배포
- `tools/test_live_sun.py` 신설(17건): 낮 10:00 태양 그리기·카드(등급 −26.7·일출/일몰·필터 경고·NASA 사진), 슬라이더 −85°, 지평선 아래 별·격자, 10:00·14:00 아래쪽 별/별자리선 픽셀, 밤/낮 시인성, 콘솔 0건.
- `tools/test_learn_units.py` 신설(29건): 새 단원 3개 위치·기본 닫힘·도해 키·더 깊이/표/포인트·검색·결과 클릭·앵커·글자 크기·레드라이트 대비(≥4.5:1).
- 기존 회귀: `tools/test_live_motion.py` A·A0·B·C·D·E 전부 OK(콘솔 0건), `tools/test_live_ground_grid.py` 37건 전부 OK, `tools/audit_learn.py --vp 320x568` 오류 0·넘침 0·도해 14.
- 서비스 워커 캐시 `2026-11-28.4`, `build.py` 로 모바일판·데스크톱판·단일 파일판 재빌드.

## 2026-11-28 새벽 업데이트 (11) — 움직이는 중 재조정 방지 · 나침반 정렬 방향 수정

### 1) 🧭 폰을 돌리는 동안 화면이 되돌아가고 출렁이던 문제
- 제보: "실시간 위치 추적이 움직이는 동시에 움직여도 다시 재조정을 하는데 이걸 안 하고 깔끔하게 처리해줘".
- 원인: `trackCorrect` 가 폰이 **돌고 있는 중에도** 매 프레임 나침반(방위)·중력(고도) 보정을 `τ 2.2s` 로 계속 당겼습니다. 움직이는 동안 나침반은 자이로보다 10~30° 늦게·흔들려 도착하므로, 그 늦은 값을 기준으로 자세를 당기면 자이로가 그린 궤적이 **거꾸로 끌려** 화면이 되돌아가고 고도가 출렁입니다.
- 수정 ① **움직임 게이트** — `devicemotion` 의 세 축 각속도 크기(`hypot(alpha,beta,gamma)`, °/초)를 지수평활해 `7°/s` 를 넘으면 '움직이는 중'으로 보고, 멈춘 뒤 **0.35초**까지는 그대로 둡니다. 그동안 보정 이득(`track.gate`)은 **0** — 순수 자이로만 따라갑니다(끄는 데는 0.04초, 움직임이 시작되면 즉시 멈춤).
- 수정 ② **정지 중에만 아주 느린 드리프트 보정** — 멈추면 이득이 0.45초에 걸쳐 1로 차오르고, `τ 7s`·프레임당 최대 **0.25°** 로만 당깁니다(예전 τ 2.2s·1.4°). 오차 20° 안쪽만 자동 보정, 20~35°는 이득이 0으로 줄어듦, **35° 초과는 자동으로 당기지 않습니다**.
- 수정 ③ **`COR.redo` 제거** — 예전에는 45° 넘는 오차가 1.2초 지속되면 0.55°씩 '툭' 당겨 재조정이 눈에 띄었습니다. 이제 큰 방향 오차는 사용자가 **🎯 방향 맞추기**로 맞춥니다. 대신 자이로 표본이 **0.6초 넘게 끊겼다 돌아오면**(화면을 다시 열었거나 다른 앱을 다녀왔을 때) 그 사이 사라진 회전을 한 번만 오일러 자세로 다시 맞춥니다.
- 수정 ④ **나침반 정렬 방향이 반대였던 버그** — `qAlignNorth` 가 `(목표 − 현재)` 만큼 지구 Z축을 돌려, 방위 100°를 130°로 맞추려는데 **70°(거울상)** 로 밀어냈습니다. 이 좌표계(X 동·Y 북·Z 위)에서 +Z 회전은 방위를 줄이므로 회전량은 `(현재 − 목표)` 가 맞습니다. 이 버그 때문에 센서를 켠 직후 방위가 한 번 반대쪽으로 튄 뒤 보정으로 천천히 돌아왔고(예전 τ 2.2s 라 1~2초), τ 를 7s 로 늘리면 그 복귀가 30초로 늘어날 자리였습니다.

### 2) 🔬 검증 (`tools/test_live_motion.py`, `window.LiveSky.feed()` 합성 센서 + 가상 시계)
- **빠른 회전 2초(150°/s)** — 나침반이 10~20° 늦고 ±3° 흔들리며 중력값이 ±6° 흔들려도: 방위는 자이로 궤적 그대로(−297.5°), **되돌아간 프레임 0**, **고도 흔들림 0.00°**, 게이트 0. 같은 잡음을 **정지** 상태에서 주면 같은 시간에 0.85° 끌려갑니다(보정이 살아 있다는 대조군).
- **이전 빌드(a6ccbfd)와 같은 시퀀스 비교** — 이전: 방위가 11.9° 덜 돌아(끌려감) 고도가 1.94° 출렁임 / 이번: 방위 −297.5°·고도 0.00°. 느린 팬(40°/s, 나침반 15° 지연)에서도 이전 3.8° 끌려감 → 이번 0.7°(표시 필터 몫).
- **멈춘 뒤 수렴** — 8° 오차에서 4초에 2.57°, 프레임당 최대 이동 0.146°(점프 없음), 게이트 1 도달 76프레임.
- **나침반 50° 급변 3초+복귀** — 방위 이동 0.000°(자동 재조정 없음).
- **지평선 아래 −80° 로 내렸다 올리기** — 아래에서 표시 −29.8° 고정, 복귀 중 최대 오차 0.53°, 끝 오차 0.53°(직전 커밋의 경계 고정과 충돌 없음).
- 기존 라이브 회귀검사(`tools/test_live_ground_grid.py`) 37건 전부 통과, 콘솔 오류 0건.

### 3) 🧾 배포
- 서비스 워커 캐시 버전 `2026-11-28.3`, `build.py` 로 모바일판·데스크톱판·단일 파일판 재빌드.

## 2026-11-28 새벽 업데이트 (10) — 학습관 실험실 전수 점검 · 개념 도해 · 우주배경복사

### 1) 🔬 실험 11종 수치를 독립 계산과 590건 대조 (불일치 0)
- 새 검증 도구 `tools/audit_lab2.py` 로 실험마다 readout 을 파이썬 독립 계산과 비교했습니다. 이전 판(`audit_lab.py`)은 캔버스 글자를 페이지 전체에서 모아 실험별 판정이 되지 않았고, 계절 기준식도 월 중순 기준이 아니어서 어긋났습니다.
- 고친 것: ① 달 위상각 정의(삭에서 0° → **180°**, 태양–달–지구 각) ② 달 궤도 기울기가 그림에 전혀 반영되지 않던 문제(β = i·sin u 로 계산해 황도면 위 높이·그림자 빗나감을 그림) ③ 삭망월 상수를 29.53 으로 통일 ④ 태양 적위를 월 중순 황경으로 계산(δ = asin(sin ε sin λ)) ⑤ 적색편이 거리를 평탄 ΛCDM 으로 계산해 z=1 에서 6,700 Mpc(이전 v/H₀ 근사는 2,570 Mpc) ⑥ 트랜짓 깊이를 원 겹침 면적으로 계산(그레이징 b>1−k 에서 k² 보다 작아짐), 표시 창이 식 지속 시간보다 짧아 곡선이 평평하게 보이던 문제 ⑦ H-R도 질량–광도·반지름을 구간 근사로 바꿔 0.1 M☉(2,700 K)·30 M☉(4만 K)까지 타당하게 ⑧ 흑체곡선 파장축을 온도에 맞춰 늘려 1,000 K 에서도 최대 파장이 화면 안에 ⑨ 시선속도 곡선을 케플러 방정식으로 계산 ⑩ 다이얼 값이 카드 밖으로 나가던 2px 넘침(range 기본 margin).

### 2) 🌗 중학 심화 실험 `moonMid` 신설 (초등 `moon` 은 그대로)
- 삭망월 29.53일 vs 항성월 27.32일(2.21일 차이)을 한 줄 타임라인으로, 달의 황위 β = i·sin(교점에서의 각) 을 한 달 곡선으로 보여 줍니다. 경사 i 를 0°로 두면 매달 식, 5.145°면 교점 근처에서만(일식 |β|<1.5°, 월식 |β|<1.0°) 일어납니다. 사로스 18년 11일(6,585.3일), 개기일식 최대 7분 32초·금환일식도 함께 표시합니다.

### 3) 🖼 개념 도해 14종 — 직접 그린 SVG (외부 이미지 없음)
- 연주시차(1 AU 기선·2p·d=1/p), 일·월식 3장면, 계절과 황도 경사, **남·북·동·서 4방위 하늘(위도 37°에서 적경·적위→방위·고도를 실제 계산해 화살표 방향 결정)**, H-R도 진화 경로, 허블-르메트르, 분광형 OBAFGKM, 세페이드 주기-광도, 우주 거리 사다리, **우주배경복사 3장(재결합·2.7255 K 흑체 스펙트럼·음향 피크)**, 태양 흑점 11년 주기, 중력렌즈.
- 모두 `role="img"` + `aria-label` + 캡션, 레드라이트 모드에서 CSS 변수로 대비 유지, 320px 폭에서 넘침 0.

### 4) 📚 새 단원 4개 + 모든 단원에 한 줄 정의·관측 연결·난이도
- 새 단원: 우주배경복사(고1), 태양 활동과 흑점 주기(융합), 은하 구조와 암흑물질(대학), 중력파 천문학(대학). 각 단원은 한 줄 정의 → 원리 → 수식·단위 → 실제 수치 → 오개념 → 관측 연결 → 더 깊이 구조입니다.

### 5) 🔎 개념 검색 · 단원 링크 · 읽기 편의
- 제목·키워드·수식 기호로 검색(결과에서 누르면 그 단원이 바로 열림), 단원마다 앵커 공유 링크(`?lu=lu-middle-1#learn`), 글자 크기 작게/보통/크게(localStorage), 본문 16px·행간 1.75·줄 길이 62ch·표 가로 스크롤+첫 열 고정.

### 6) ✅ 검증
- 수치 590건 불일치 0 · 캔버스 글자 잘림/겹침 0 · 가로 넘침 0 (390×844 · 320×568 · 1280×800 · 844×390) · 콘솔 오류 0 · 레드라이트 본문 대비 7.97:1 · Vercel·GitHub Pages 실서버 확인. 캐시 2026-11-28.2.

## 2026-11-28 새벽 업데이트 (9) — 라이브 센서 고도·상단 파란 선·낮 반투명 땅

### 1) 🧭 지평선 아래로 내렸다 올리면 고도가 틀어지던 문제
- 원인은 **표시 고도와 자세(쿼터니언)의 경계가 서로 달랐던 것**입니다. 화면 표시는 `ALT_MIN(−30°)`에서 잘랐지만 자세 `track.q`는 그 아래로 계속 내려가 `−80°`까지 쌓였고, 보정 목표(`altTarget`)는 `ALT_MIN−4 = −34°`에 묶여 있어 **폰을 아래로 향한 채 1~2초만 있어도 보정이 자세를 위로 30~45° 끌어올렸습니다.** 그 상태에서 폰을 올리면 표시 고도가 실제 방향과 어긋난 채 천천히(약 33°/s) 따라붙었습니다.
- 수정: ① 화면 표시와 자세의 경계를 **같은 `ALT_MIN·ALT_MAX`로 통일**하고, ② `track.alt`가 아니라 **자이로 적분이 끝난 자세 `track.q`의 고도를 매 프레임 경계에 고정**(`setCamAlt`)합니다. 기기가 범위 밖을 보는 동안에는 넘어간 만큼의 회전이 자세에 쌓이지 않으므로, **경계를 다시 지나는 순간부터 1:1로 따라옵니다.** ③ 보정 목표도 `clamp(rawAlt, ALT_MIN, ALT_MAX)`로 잘라 경계에서 보정과 자이로가 서로 당기지 않게 했습니다.
- 검증(수치): `app.js`의 자세 파이프라인을 그대로 옮긴 시뮬레이션에서 **−70°를 2.5초 머문 뒤 복귀** 시, 수정 전에는 폰이 −24.8°일 때 표시가 −2.1°(22° 틀어짐)였고 지평선으로 돌아와도 2° 안에 들지 못했지만, 수정 후에는 표시 −26.7°로 2° 안, 복귀 후 **0.05초**에 정확히 일치했습니다. 방위 0°·90°·180°·270° 네 방향 모두 같습니다.

### 2) ➖ 상단 칩 아래 파란 가로선 제거
- 정체는 **지평선 고리를 그리던 선이 화면을 가로지른 자국**이었습니다. `hzPts`를 만들 때 시선 뒤쪽(`den < 0.12`)이라 `project()`가 `null`을 준 점을 **그냥 버려서**, 잘려 나간 양 끝(화면 밖 멀리, 같은 높이)이 **직선으로 이어져** 화면 위쪽을 가로지르는 얇은 파란 선이 됐습니다(색이 `pal.horizon`과 같은 이유).
- 수정: `null`을 그대로 `strokePts`에 넘겨 그 자리에서 선을 끊습니다. 시야 70°·고도 2°·방위 215°에서 화면 y≈91px에 그어지던 선이 사라지고, 고도 0~10°의 여러 방위에서 **가로지르는 가짜 선분 0개**를 확인했습니다. 실제 고도 0° 지평선과 방위선은 그대로입니다.

### 3) 🌤 낮에도 지평선 아래가 은은하게 비침
- 밤에는 `rgba(3,6,14,.55)`로 반투명인데, 낮(`dayF > 0.02`)에는 `mixHex()`가 **알파 없는 `rgb()`** 를 돌려주어 땅이 100% 불투명하게 덮였습니다.
- 수정: `mixRGBA()`를 더해 낮 땅도 **알파 0.55 → 0.85** 그라데이션으로 깔았습니다. 낮에도 지평선 아래 행성·달·별자리선이 땅 너머로 비칩니다. 또 행마다 `fillRect`를 따로 하던 것을 **한 경로에 모아 한 번에 채우도록** 바꿔, 겹치는 1px이 두 번 칠해지며 생기던 가로줄도 없앴습니다.

### 4) 🧭 북쪽 지평선 끊김
- 지평선 고리를 `az 0~358°`까지만 그려 **358°→0°(북) 구간 2°가 비어** 있었습니다. 북쪽을 보면 그 틈이 화면 한가운데(약 22px)에 있었습니다.
- 수정: `az 0~360°`까지(끝점을 0°로 닫아) 그립니다. 북·동·남·서 네 방향 모두 화면 좌우 끝까지 끊김 없는 지평선을 확인했습니다.

### 5) 🧾 배포·검증
- 서비스 워커 캐시 버전 `2026-11-28.1`로 갱신, `build.py`로 모바일판·데스크톱판·단일 파일판 재빌드.
- `window.LiveSky.feed()`(합성 센서 표본을 실제 처리 경로에 넣고 한 프레임 진행하는 검증 훅)를 추가해, 실기기 없이도 '지평선→아래→복귀' 시퀀스를 같은 코드 경로로 재현할 수 있게 했습니다.

## 2026-11-27 밤 업데이트 (8) — 라이브 투명도·원근·핀치확대·뉴스번역·격자

### 1) 🌍 라이브 하늘 — 지평선 아래 반투명 땅
- 지평선 아래 천체가 보이지 않던 두 가지 원인을 고쳤습니다. 별을 `alt < −2°`에서 자르던 조건을 **−45°**까지 넓히고, 땅(`ground`) 채우기를 거의 불투명(`rgba(3,6,14,.92)`)에서 **반투명**(`rgba(3,6,14,.55)` → 아래로 갈수록 `.88`로 짙어지는 세로 그라데이션, 레드라이트는 `rgba(26,4,2,.55)`)로 낮췄습니다.
- 그리는 순서를 바꿨습니다: 하늘·별·별자리·딥스카이·행성·달·태양을 **먼저** 다 그린 뒤, 땅을 반투명하게 덮습니다. 그래서 지평선 아래의 별과 별자리 선이 땅 너머로 은은하게 비치고, **지평선 경계선(2px, 불투명도 .8)과 동·서·남·북 방위 표시**는 그 위에 또렷하게 그어집니다.
- 땅의 경계는 화면 **행마다 지평선(고도 0°)과 만나는 x 를 2차식으로 정확히 풀어** 계산합니다(입체 투영의 역변환 `dx=2u/(1+t)`, `dy=(1−t)/(1+t)`, `dz=2w/(1+t)`). 그래서 지평선이 곡선이 되어도, 위를 보아 한 행이 지평선을 두 번 지나는 경우에도 세로 띠 같은 얼룩이 생기지 않습니다.
- 터치 판정도 그대로입니다: 화면에 그려진 별은 지평선 위·아래 모두 `live.hits`에 들어가 눌러서 정보를 볼 수 있습니다(정보 창의 '지금 고도'가 −값으로 나옵니다).

### 2) 🥽 라이브 하늘 — 구면(입체) 투영이 기본
- 예전에는 `fov > 85°`일 때만 입체 투영, 기본 60~70°에서는 평면(gnomonic)이라 지평선이 항상 일직선이었습니다. 이제 **모든 시야에서 입체(stereographic) 투영**을 씁니다. 화면 거리 = `tan(θ/2)`이라 시야 가장자리 왜곡이 완만하고, 위아래로 기울이거나 줌 아웃하면 **지평선이 완만한 곡선으로 휘어** 하늘 돔·지구의 둥근 느낌이 살아납니다. 시야 절반이 화면 가장자리에 정확히 오도록 배율을 잡아, 고도 30°·60° 고리와 방위선도 끊김 없이 매끄럽게 이어집니다.
- 시선 뒤(θ≳152°)는 값이 무한대로 발산하므로 그리지 않습니다(선은 자연스럽게 끊깁니다).

### 3) 🤏 두 손가락 핀치 확대·축소
- **라이브 하늘**: 두 손가락 거리로 시야(화각)를 **15°~115°**에서 부드럽게 조절합니다. 벌리면 확대, 오므리면 축소이며, 핀치 중에는 한 손가락 드래그 회전을 멈추고, 핀치가 끝나면 화각이 그대로 유지됩니다(슬라이더 값도 함께 갱신). 핀치 뒤의 손가락 뗌은 '탭'으로 보지 않아 엉뚱한 정보 창이 열리지 않습니다.
- **전천 지도**: 두 손가락으로 **1×~3.5×** 확대·축소하고, 확대한 상태에서는 한 손가락으로 이동합니다. 확대는 손가락 사이 지점을 중심으로 이루어지고, 지도 밖으로 나가지 않게 이동 범위를 제한합니다. 오른쪽 위 **「2.4× · 원래대로」** 버튼으로 1× 복귀. 확대 상태에서도 별·행성·달을 누르면 그 천체 정보가 열립니다(화면 좌표 변환은 `getBoundingClientRect` 기준이라 배율과 무관하게 정확). 모바일 브라우저의 페이지 확대와 충돌하지 않도록 `touch-action`(1× `pan-y` / 확대 `none`)과 iOS `gesturestart` 차단을 넣었습니다. 데스크톱에서는 트랙패드 핀치(ctrl+휠)도 같은 확대·축소로 동작합니다.

### 4) 🌐 격자 보이기/숨기기 + 진하기 슬라이더
- 라이브 하늘 `⚙ 조작`(모바일 시트·데스크톱 조작 바 공통)에 **「🌐 격자 숨기기 / 🌐 격자 보이기」** 버튼과 **「격자 진하기 0~100%」** 슬라이더를 넣었습니다.
- 켜면 구면 투영을 따라 휘어진 **고도 30°·60° 고리**(진할 때는 15°·45°·75° 점선 보조선)와 **방위 30° 간격 세로선**(북·동·남·서는 더 밝게), 그리고 **고도 각도 레이블(30°·60°)** 이 또렷하게 그려집니다. 방위 표시는 `남 180°`처럼 각도를 함께 적어 격자를 꺼도 위치를 알 수 있습니다.
- 버튼은 **끔(0%) ↔ 이전 밝기(기본 55%)** 로 빠르게 전환하고, 슬라이더로 0~100% 미세 조절합니다. 설정은 `localStorage`(`ob.liveGrid`)에 저장되어 다시 열어도 그대로입니다. 100%에서는 선 굵기와 밝기가 함께 올라가 매우 선명하고, 0%에서는 완전히 사라집니다.

### 5) 📰 뉴스 카드 — 「🌐 번역」
- 영어 뉴스 카드 하단 액션 줄에 **「🌐 번역」** 버튼을 넣었습니다. 누르면 Google 번역의 공개 엔드포인트(`translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=ko&dt=t`)로 **제목·요약을 즉시 한국어로** 바꿔 카드에 보여 주고, `🌐 기계 번역` 배지를 답니다.
- 번역이 되면 버튼이 **「🌐 원문 보기」↔「🌐 한국어로 보기」** 토글로 바뀌어 언제든 오갈 수 있고, 상세 창도 번역본으로 열립니다(기계 번역 안내 문구 포함).
- 네트워크·CORS·한도(429)로 실패하면 **`translate.google.com/translate?sl=en&tl=ko&u=원문`을 새 창으로** 열고, 팝업이 막힌 환경에서는 카드에 **「🌐 새 창에서 번역 ↗」** 링크를 남깁니다. 이미 한국어인 소식(폴백 12건)에는 버튼을 달지 않습니다.
- 카드 마크업을 `button` → `div[role=button]`으로 바꿔 안쪽 번역 버튼과 충돌하지 않게 했고, Enter/Space 로도 상세 창이 열립니다.

### 6) 🎛 학습관 달 실험 다이얼 — 「삭망 주기」 라벨과 카드 안으로 들어온 값
- `🌙 달의 위상과 일·월식` 다이얼의 라벨을 **「삭망 주기」**로 바꿨습니다(`sub`: `삭망월 29.53일`). 값 표의 항목 이름도 「삭망 주기」로 맞추고 값은 `삭에서 7.4일 지남 · 29.5일 주기`처럼 풀어 썼습니다. "한 달마다 돌아오는 것"을 '달의 나이'라 부르면 오해가 생기기 때문입니다.
- 다이얼 값이 **카드 밖으로 벗어나던 문제**를 고쳤습니다. 원인은 좁은 화면용 `.sim-ctrl` 2단 그리드(`grid-template-areas: "label val"`)가 다이얼 카드에서는 1단(`grid-template-columns`)만 덮어써, 값 출력이 두 번째(암시적) 열에 놓인 것이었습니다. `.sim-ctrl.is-dial { grid-template-areas: none }` + 자식 `grid-area: auto`로 바로잡았습니다.
- 다이얼 폭을 `min(126px, 100%)`로 유동화해 **320px 화면에서도** 카드 안에 들어오고, 긴 값(`29.5일`·`12개월`·`360°`)은 `clamp()` 글자 크기와 `overflow-wrap`으로 카드 안에서 줄어듭니다. 주기 표기(`12개월`, `삭망월 29.53일`, `한 바퀴 = 한 공전`)는 다이얼 안이 아니라 **라벨 아래**에 두어 작은 다이얼에서도 겹치지 않습니다.
- 달·계절(12개월)·공전 위치(360°)·연주시차를 포함해 다이얼 카드 4종을 390×844·320×568·1280×900과 단일 파일판에서 재어 **카드 밖으로 나간 요소 0개**를 확인했습니다.

### 7) 🧾 배포·검증
- 서비스 워커 캐시 버전 `2026-11-27.23`로 갱신, `build.py`로 모바일판·데스크톱판·단일 파일판 재빌드.
- 검증 스크립트: `tools/test_live_ground_grid.py`(반투명 땅·구면 투영·핀치·격자, 로컬·실서버 공용), `tools/test_news_translate.py`(뉴스 번역 — API·번역 응답을 가짜로 대체), 기존 `tools/test_skymap_allstars.py`·`tools/audit2.py` 회귀.


## 2026-11-27 밤 업데이트 (7) — 오늘 밤 화면 「지금」 시각이 칸에 보이게

### 🕒 「지금」을 눌러도 시각 칸이 비어 보이던 문제
- 원인: `지금` 버튼(`#btnNow`)과 첫 진입이 `state.timeStr = ''`로 두고 `#timeInput.value = ''`까지 비웠습니다. 아이폰 사파리는 값이 빈 `<input type="time">`을 `--:-- --`(또는 빈 칸)로만 그려서, **시각을 되돌린 것이 아니라 시각이 사라진 것처럼** 보였습니다. 화면 위 요약도 `11월 27일 (금) 지금`처럼 시각 없이 표시됐습니다.
- 수정: 시각 칸에는 늘 **실제로 계산에 쓰이는 시각(HH:MM)**을 채웁니다(`timeFieldValue()`). 상태의 뜻은 그대로입니다 — `state.timeStr === ''`·`state.simJd == null`이면 오늘은 지금 추적, 다른 날짜는 22:00, 타임랩스·하늘 시각 카드는 그 시각.
- `지금` 추적 중에는 5초마다 시계를 확인해 **분이 바뀌면 시각 칸·요약·하늘을 같은 시각으로 다시 그립니다**(`tickLiveClock`). 직접 시각을 고르면(`state.timeStr` 채움) 그 시각으로 고정되고 자동 갱신이 멈춥니다. 탭으로 돌아오면(`visibilitychange`) 바로 한 번 맞춥니다.
- 자정을 넘기면 따라가던 날짜도 새 오늘로 옮깁니다(날짜 칸·요약 함께). 다른 날짜를 골라 둔 상태는 건드리지 않습니다.
- 표시 보강: 요약은 `11월 27일 (금) 23:09 (지금)`, 전천 지도 쪽은 `23:09 KST (지금)`. `지금` 버튼은 추적 중일 때 눌린 모양(`aria-pressed="true"`, 금색 테두리)으로 보입니다. `nowClockStr()`은 시계에서 바로 읽어 23:59:30이 `00:00`으로 반올림돼 보이던 30초 틈도 없앴습니다.
- 칸 모양 점검: `styles.css`·`layout-mobile.css`에 시각 칸 글자를 숨기거나 자르는 규칙은 없었습니다(색 `rgb(238,242,251)`·불투명·`text-indent:0`). 320px 폭에서도 칸 129px·글자 32px로 잘리지 않고 `지금` 버튼도 칸 안에 들어옵니다.
- 검증(로컬 57개 항목 통과 · 콘솔 오류 0): 모바일 390×844·데스크톱 1440×900·320×568·단일 파일판에서 첫 진입/`지금` 클릭 때 날짜·시각이 모두 표시되고, 직접 22:30 입력 뒤에는 그 시각으로 고정, `이 밤으로 보기`(다른 날짜)는 22:00 표시, 하늘 시각 카드에서 20시를 고르면 오늘 밤 칸에 20:00 표시, 레드라이트 모드에서도 값·색 정상. 가짜 시계로 23:59:30 → 00:00 자동 갱신과 자정 날짜 넘김까지 확인했습니다. 전 버튼 감사(`tools/audit2.py`, 4환경 890클릭)에서도 오류·죽은 클릭 0. 검증 스크립트 `tools/test_nowfield.py`(로컬·실서버 공용).

### 🧾 배포
- 서비스 워커 캐시 버전 `2026-11-27.21`로 갱신, `build.py`로 모바일판·데스크톱판·단일 파일판 재빌드.

## 2026-11-27 밤 업데이트 (6) — 전천 지도 모든 별 터치 정보

### 🌌 전천 지도 — 지도에 그려진 모든 별을 눌러 정보 보기
- 원인: 전천 지도(`skymap`)는 별을 SVG로 그리면서도 탭 영역(`data-sky="star:…"`)을 **대표 18개 별에만** 두고 있어, 나머지 별은 눌러도 아무 반응이 없었습니다.
- 수정: 별을 그리는 같은 반복문에서 **지평선 위로 그려진 모든 별**(오산 22:50 기준 785개, 카탈로그 최어두운 별 미라 6.47등급까지)의 화면 좌표를 터치 목록(`svg._skyHits`)에 담고, 지도 전체에 위임 클릭 리스너 하나로 판정합니다.
  - 그려지지 않은 별(지평선 아래)은 목록에 들어가지 않으므로 보이지 않는 별이 잡히지 않습니다.
  - 별 800여 개가 빽빽한 지도라 판정 반경은 라이브 뷰보다 좁게 잡았습니다: **18px(≤2.5등급) · 14px(≤4등급) · 11px(≤5.2등급) · 9px(그 이하)**, 6px 이내로 정확히 짚으면 밝기와 무관하게 그 별이 선택됩니다. 조금 벗어나면 '가까운 별 → 밝은 별' 순.
  - 좌표 변환은 `getBoundingClientRect()`로 화면 크기에 맞춰 계산해 모바일(지도 334px 폭)과 데스크톱(430px 폭) 모두 같은 물리 크기로 판정됩니다.
- 기존 동작 보존: `data-sky`가 붙은 달·행성·딥스카이는 예전처럼 우선하되, 그 마커 위에 있는 별 점을 **5px 이내로 정확히** 짚었을 때만 별이 우선합니다(마커의 나머지 둘레는 그대로). 별자리 선은 별 위를 지나므로 반경 8px 이내로 별을 짚었을 때만 별이 우선하고, 선을 따라 누르면 지금처럼 별자리 정보가 열립니다. 대표 별 18개의 투명 원(반경 11)은 옆 별을 덮으므로, 그 원을 눌렀을 때도 좌표로 찾은 별을 우선해 알데바란·베가 같은 밝은 별이 이웃을 가로채지 않게 했습니다.
- 지도에서 2px 이내로 겹치는 쌍성 88쌍(예: 스헤드/HIP 4151, 카스툴라/υ1 Cas)은 화면에서 구분할 수 없어 가까운 쪽이 열립니다. 8px 남짓 떨어진 별끼리는 정확히 짚은 별이 선택되고, 크롬 안드로이드의 터치 보정(누른 점을 대상 중심으로 수 px 옴기는 동작)이 겹치면 이웃이 열릴 수 있습니다.
- 터치 목록은 매 렌더마다 새 객체를 만들지 않고 svg에 붙인 풀을 재사용합니다(별 1,600여 개 수준에서 프레임 부담 없음).
- 검증(로컬 29개 항목 통과 · 콘솔 오류 0): 모바일 390×844·데스크톱 1440×900에서 3.49 · 4.49 · 5.07 · **6.47등급(미라)** 별을 실제 좌표로 눌러 정보 창(이름·적경/적위·등급·지금 고도/방위·출몰)이 열리는 것을 확인했습니다. 이웃 별과 붙은 별도 정확히 선택되고, 빈 하늘 탭은 아무것도 열지 않으며, 딥스카이(북아메리카 성운)·달(기우는 달 88%)·행성(천왕성)·별자리(시계자리) 정보 창은 모두 그대로 동작합니다. 추가 검사(`tools/test_skymap_dynamic.py`): 무작위 30개 별 전부 자기 정보, 레드라이트 재렌더 뒤 10개, 타임랩스로 하늘을 옮긴 뒤 8개, 가로 844×390에서도 모두 열렸습니다. 단일 파일판(`별너울지도.html`)에서도 동일. 검증 스크립트 `tools/test_skymap_allstars.py`(로컬·실서버 공용).

### 🧾 배포
- 서비스 워커 캐시 버전 `2026-11-27.20`으로 갱신, `build.py`로 모바일판·데스크톱판·단일 파일판 재빌드.


## 2026-11-27 밤 업데이트 (5) — 라이브 하늘 모든 별 터치 정보 · 더보기 앱 공유

### 1) 🌌 라이브 하늘 — 화면에 그려진 모든 별을 눌러 정보 보기
- 원인: 별을 그릴 때 터치 목록에 **2.3등급 이하 밝은 별만** 넣고 있어, 그보다 어두운 별은 눌러도 반응이 없었습니다. 별 1,643개 중 터치되던 것은 79개뿐이었습니다.
- 수정: 화면에 실제로 그려지는 별(지평선 위·화면 안·낮이 아닌 때)을 **전부** 터치 목록에 넣었습니다. 390×844 현재 시야에서 98개, 1280×900에서 265개가 모두 잡힙니다.
- 터치 판정: 밝은 별은 기존대로 32px, 어두운 별은 그려진 크기에 맞춰 27px(≤4등급)·21px(≤5.2등급)·16px(그 이하)로 줄였습니다. 별을 7px 이내로 정확히 누르면 밝기와 상관없이 그 별이 잡히고, 조금 벗어나면 가까운 별 → 밝은 별 순으로 고릅니다. 별이 없는 빈 하늘을 누르면 지금처럼 선택만 풀립니다.
- 매 프레임 별마다 새 객체를 만들지 않고 D.stars 순번별 객체 하나를 재사용합니다(별 1,600여 개를 모두 담아도 프레임 부담 증가 없음).
- 데이터 점검: D.stars 1,643개의 이름은 **빈 값 0건 · 중복 0건**이라 이름으로 그대로 찾을 수 있습니다(별도 색인 불필요).
- 실클릭 검증(모바일·데스크톱): 3.31 · 3.60 · 3.78 · 4.41 · 4.80 · 4.97 · 4.99등급 별을 실제 좌표로 눌러 정보 창(이름·적경/적위·등급·지금 방위/고도)이 열렸고, 어두운 별의 NASA SkyView 사진 2장이 실제로 로드됐습니다. 밝은 별 바로 옆(8~30px)의 어두운 별을 눌러도 누른 별이 잡혔고, 콘솔 오류 0건.
- 전천 지도(`skymap`)의 같은 제한은 다음 업데이트(6)에서 해결했습니다 — 지도에 그려진 모든 별이 눌립니다.

### 2) 🔗 더보기 메뉴 — 별너울 공유하기
- 모바일 더보기 시트와 데스크톱 더보기 드롭다운 맨 아래(사용자 피드백 아래)에 **「🔗 별너울 공유하기」**를 넣었습니다.
- `navigator.share`가 있으면 제목·소개·주소로 OS 공유 시트를 엽니다(iPhone Safari 등). 사용자가 공유를 취소한 `AbortError`는 아무 안내 없이 넘어갑니다. 지원하지 않거나 실패하면 `https://byeolneoul.vercel.app/` 링크를 클립보드에 복사하고 **"공유 링크를 복사했어요!"** 토스트를 띄웁니다.
- 검증: 공유 호출 인자(제목·문구·주소), 취소 시 토스트 없음, 미지원 시 클립보드 값과 토스트 문구를 모두 확인했습니다.

### 3) 🧾 배포
- 서비스 워커 캐시 버전 `2026-11-27.18`로 갱신, `build.py`로 모바일판·데스크톱판·단일 파일판 재빌드. 검증 스크립트는 `tools/test_allstars_share_final.py`(로컬·실서버 공용).


## 2026-11-27 밤 업데이트 (4) — 2시간 보안 점검 · 15대 발전 (전 버튼 실클릭 · 교과 심화 · 자료관 자동 로드)

### 1) 🖱️ 전 버튼·전 탭·전 모달 실클릭 감사 (4환경)
- 390×844(모바일) · 1280×800(데스크톱) · 844×390(가로) · standalone(display-mode 모사) 4환경에서 13개 화면의 버튼·탭·칩·카드·접이식 머리를 **실제 마우스·터치 좌표로 클릭**했습니다. 합계 **682회**(모바일 204 · 데스크톱 170 · 가로 155 · standalone 153)에서 **콘솔 오류 0 · 페이지 예외 0 · 4xx/5xx 0 · 가로 넘침 0px**였습니다.
- 넘침 검사는 문서 폭과 뷰포트 폭을 비교하고, 가로 스크롤 컨테이너 안의 내용은 제외했습니다. 남은 항목은 장식용 발광 레이어(`.hero-glow`) 하나로, 문서 폭을 늘리지 않습니다.
- 감사 스크립트는 `astronomy-site/tools/audit2.py`에 남겨 두어 다음 배포 뒤에도 같은 검사를 돌릴 수 있습니다.

### 2) 🛡️ 보안·입력 검증 (공격 페이로드 실제 주입)
- 도감 검색 · AI 질문 · 관측 로그(장소·대상·메모) · 피드백 내용에 `<img src=x onerror=…>`, `"><svg/onload=…>`, `<script>…</script>`, `javascript:` 페이로드를 넣고 **스크립트 실행 여부와 DOM 잔존 태그를 확인**했습니다. 다섯 경로 모두 실행 0건(출력은 전부 `esc()`로 이스케이프).
- `localStorage` 6개 키(`ob.state`, `ob.log`, `ob.feedback.queue` 등)에 깨진 JSON·HTML 페이로드를 넣고 새로고침 → 화면 정상 기동(라이브 하늘), XSS 0건. 저장값 읽기는 모두 try/catch로 감싸 기본값으로 되돌립니다.
- `target="_blank"` 링크 중 `rel` 누락 **0건**. 외부 API 응답(뉴스 제목·요약·이미지 URL)은 모두 이스케이프되어 렌더링됩니다.
- Formspree 주소 외에 이메일·키를 코드에 넣지 않았고, AI 키는 사용자가 넣은 경우에만 `localStorage`에 남습니다(서버 전송 없음).

### 3) 🎓 교과 개념 대폭 보강 (단원 28 → 43)
- **초등 +1**: 계절마다 보이는 별자리(사계절 대표 별자리, 북극성과 일주 운동). 기존 단원에 태양 고도·근일점 설명 추가, 행성 크기·거리 비교표.
- **중등 +2**: 금성의 위상과 최대이각(갈릴레이 증거, 내행성/외행성 비교표), 겉보기·절대 등급과 거리(거리지수 계산 예제). 달 단원에 삭망월·항성월 차이, 교점 5.1°와 사로스 주기, 개기일식 7분 30초 한계 추가.
- **고등 공통과학 +4**: 분광형 OBAFGKM(온도·색·대표 별 표), H-R도 위의 진화 경로(태양 질량/무거운 별, 성단 주계열 꺾임점), 세페이드 변광성과 거리 사다리(주기-광도 계산, 허블 상수 논쟁), 지구의 탄생과 지질 기록(운석 연대·대산소화·K-Pg 경계 표).
- **기존 고등 단원 심화**: 빅뱅 3분 핵합성 계산과 원소 비, CMB 흑체 스펙트럼·요동 10⁻⁵, 허블 상수로 우주 나이 어림, 주계열 수명·철에서 멈추는 핵융합.
- **융합 +1, 심화 4**: 볼츠만 분포·사하 방정식(선이 온도에 따라 달라지는 이유, 압력 확대), p-p 연쇄·CNO 순환·삼중알파·r-과정과 원소 기원표, 행성 대기 화학(복사 평형 255K·온실효과 +33K, 산화철·메테인 색), 골디락스 존 0.95~1.37 AU·얼음 위성 바다·바이오시그니처.
- **대학 심화 +7**: 유체정역학 평형(dP/dr, 태양 중심 압력·온도 어림), 비리얼 정리(2K+U=0, 성단·은하단 질량), 복사이동과 광학적 깊이(광구 τ≈2/3, 림 다크닝, 성간 소광), 찬드라세카르 한계(1.44 M☉, Ia형 표준촛불), 21cm 중성수소선(1,420.4 MHz, 회전곡선 측정), 은하 회전곡선과 암흑물질(v=√(GM/r), 220 km/s), ΛCDM(ΩΛ 0.685·H₀ 67.4·138억 년, 네 가지 관측 근거).
- 새 블록: **더 깊이 — 원리와 계산**(문단형 심화), **핵심 수치 비교표**, **내신·수능 포인트**.

### 4) 🔧 점검 중 찾아 고친 오류
- **같은 실험을 쓰는 단원에서 캔버스가 비어 있던 문제**: 실험을 문서 전체에서 첫 번째 host로만 찾아, H-R도·허블 법칙·계절 등 6개 단원이 빈 상자를 보여 주었습니다. 이제 연 단원 안에서 host를 찾아 **23개 실험 캔버스 전부 정상 표시**.
- **자료관 필터가 빈 화면이던 문제**: 한국(KARI)·ESA·ESO·JAXA 사진은 뒷묶음에 있어 필터를 먼저 누르면 0장이었습니다. 이제 필터를 고르면 그 기관 사진이 나올 때까지 다음 묶음을 **자동으로 이어 받아** KARI 8 · ESA·ESO 7 · JAXA 8 · NASA 141장이 바로 보입니다(167장, 깨진 이미지 0).
- **전체 도감 번호 검색 정렬**: `IC 434`처럼 부분 일치가 많은 번호는 정확히 같은 번호를 앞에 두도록 정렬을 보강했습니다.

### 5) ✅ 실험실·다이얼·오프라인
- 학습관 실험 10종(달·계절·연주시차·케플러·H-R도·적색편이·흑체복사·트랜짓·시선속도·성운)이 5단계 23개 캔버스에서 모두 그려지고, 글자 잘림·가로 넘침 0건입니다.
- 하늘 시각 다이얼의 `자정` 프리셋이 11월 28일 00:00으로 넘어가며 날짜 칸도 함께 바뀌는 것을 확인했습니다(자정·연말 경계).
- 네트워크를 끊고 새로고침해도 화면이 뜨고(라이브 하늘), 예외 0건. 서비스 워커 버전을 `2026-11-27.17`로 올려 `learn-plus.js`까지 캐시에 담습니다.



설치·서버·계정 없이 브라우저에서 바로 열리는 정적 천체관측 사이트입니다.
수익화·광고·회원가입 요소는 없습니다.

## 2026-11-27 밤 업데이트 (3) — 라이브 하늘 상단 여백 제거 (화면 맨 위부터 꽉 차게)

### 1) 🔭 라이브 하늘 — 상단 여백 없이 화면 맨 위(y=0)부터
- 아이폰 홈 화면 앱(standalone)에서 라이브 화면이 **상태바 높이만큼 두 번 밀려** 있었습니다. 라이브 섹션 `padding-top`(`env(safe-area-inset-top)`)에, 첫 방문 안내 감싸개(`.first-visit-wrap`)의 상태바 여백(`:has(.first-visit[hidden])`)까지 더해져 하늘 위에 빈 띠가 남았고, 그만큼 무대 높이(`--live-top`)가 줄어 하늘이 작게 보였습니다.
- 라이브 화면에서는 라이브 섹션 `padding-top: 0`, `--live-top: 0`으로 두어 **밤하늘 캔버스가 화면 맨 위(y=0)부터** 탭 바 바로 위까지 꽉 찹니다(390×844에서 무대 높이 766px, 위 0 / 아래 766).
- 캔버스가 상태바 자리까지 올라온 만큼, 노치·다이나믹 아일랜드와 겹치지 않도록 **HUD 칩(방위·고도·센서)만** `top: calc(10px + env(safe-area-inset-top))`로 내렸습니다(아이폰 노치 47px → 칩 상단 57px, 59px 노치 → 69px). 조작 시트를 열 때 오른쪽 위로 올라가는 `＋/－` 열도 같은 높이를 지킵니다.
- 상태바 자리 불투명 띠(`body::before`)는 라이브 화면에서만 감춥니다(`html[data-screen="live"]`). 다른 화면(오늘 밤·도감·학습관…)은 예전처럼 상태바 아래에서 시작하고 띠도 그대로입니다.
- 첫 방문 지역 안내(`📍 지금은 오산 기준으로 계산했어요`)는 라이브 화면에서 **문서 흐름에서 빠져 하늘 위에 떠 있는 카드**가 됩니다(HUD 칩 바로 아래, 상태바 아래). 하늘을 아래로 밀지 않으면서 칩·하단 버튼을 가리지 않고, 답을 고르면 사라집니다. ⚙ 조작 시트가 열려 있는 동안에는 시트가 화면을 덮으므로 안내를 잠시 걷어 확대/축소 열과 겹치지 않게 했습니다. 레드라이트 모드에서는 어두운 적갈색 카드로 바뀝니다.
- 확인: 390×844 · 393×852 · 360×740 · 가로 844×390, 브라우저 탭/홈 화면 앱, 첫 방문 안내 표시·닫힘, 화면 전환 후 복귀, 시간 카드·조작 시트 열림 상태에서 무대 위 0px · 하단 버튼 탭 바 위 29px · 가로 넘침 0.

## 2026-11-27 밤 업데이트 (2) — 도입화면 별똥별 꼬리 방향 · 라이브 하늘 하단 조작 버튼

### 1) ☄️ 도입화면 별똥별 — 꼬리가 진행 방향의 반대로
- 머리는 왼쪽 아래로 흐르는데(`dx = -0.22W, dy = +0.18H`) 꼬리는 왼쪽 위로 뻗어, 유성이 거꾸로 가는 것처럼 보이던 문제를 고쳤습니다.
- 꼬리를 진행 벡터의 **정반대 방향 단위벡터**(오른쪽 위)로 뻗게 하고, 길이는 화면 크기에 비례(`min(W,H) × 0.22`)하게 했습니다. 꼬리와 진행 방향의 기울기는 정확히 같습니다(합성 검사에서 두 벡터의 각도차 0.00°).
- 꼬리는 머리 쪽이 밝고 끝으로 갈수록 사라지며(3단 그라데이션), **머리 끝에 작은 빛점(광채)**을 더했습니다. 화면 위·오른쪽으로 나가지 않도록 길이를 잡았습니다.
- `astronomy-site/` 안에서 별똥별·유성 애니메이션은 `splash.js` 한 곳뿐임을 확인했습니다(`app.js`의 히어로 별은 점만 그립니다).

### 2) 📱 라이브 하늘 — 하단 조작 버튼이 탭 바 위로 나오게
- 무대 높이가 `100dvh - 64px - 안전영역`으로 고정되어 있어, 탭 바(실제 61px)와 8px 겹쳤고 `⚙ 조작 · 🕒 시각 · 🎯 방향 맞추기 · 🌙 밤 22시` 줄과 `＋/－` 확대 버튼이 탭 바에 가려졌습니다.
- 하단 탭 바 높이(`--tabbar-h: 62px`)와 여유(`--live-gap: 16px`)를 변수로 두고, 무대 높이를 `100dvh - 탭바 - 안전영역 - 여유 - 무대 위쪽 오프셋(--live-top)`으로 계산합니다. 이제 무대 아래와 탭 바 사이가 **17px**, 조작 버튼 줄은 탭 바 위로 **29px** 벌어집니다(390×844·360×740·393×852·가로 844×390, 브라우저 탭·홈 화면 앱 모두 같은 값).
- 첫 방문 지역 안내가 떠 있으면 그 높이(약 138px)만큼 무대가 아래로 밀려 버튼이 화면 밖으로 나가던 문제도 고쳤습니다. `layout.js`가 무대가 실제로 시작하는 위치를 재어 `--live-top`으로 넘기고, 안내가 닫히거나 화면이 회전·글자 크기 변경으로 다시 그려질 때(ResizeObserver·MutationObserver·resize) 자동으로 다시 잽니다.
- 가로모드처럼 화면이 낮을 때 380px 최소 높이를 강제해 버튼을 덮던 규칙을 없앴습니다. `⚙ 조작` 시트도 탭 바 위(`--tabbar-h + 2px`)에서 열립니다.
- 화면 크기 4종 · 홈 화면 앱 모드 · 안내 표시/닫힘 상태에서 재어 확인했습니다.

## 2026-11-27 밤 업데이트 — 도입화면 · 순환 다이얼 · 자료관 확장 · 고등 공통과학 · 화면 문구 정리

### 1) 🎬 도입화면(스플래시)과 첫 방문 환영 안내
- `index.html`·`mobile.html`·`desktop.html`·`별너울지도.html` 모두 **첫 페인트부터** `#bwSplash`가 화면을 덮습니다(머리에 인라인 스타일). 밤하늘 그라데이션 위로 별 130개가 잔잔히 반짝이고, '너울' 별자리 선이 왼쪽에서 오른쪽으로 그려진 뒤 로고와 "오늘 밤, 내 머리 위 하늘을 읽다"가 떠오릅니다.
- 약 **1.5초** 뒤 페이드아웃되고, 화면을 누르거나 키를 누르면 즉시 건너뜁니다. `prefers-reduced-motion`에서는 애니메이션 없이 0.8초 만에 사라집니다.
- 처음 온 사람에게는 스플래시 뒤 **한 장짜리 환영 안내**(오늘 밤 요약 · 라이브 하늘 · 도감·학습관 + `하늘 보러 가기`)가 한 번만 뜨고, 닫으면 `bw.welcome.seen`에 기록되어 다시 뜨지 않습니다.

### 2) 🎛 끝없이 도는 원형 다이얼 (`dial.js`)
- 24시간·12개월·0~360°처럼 **한 바퀴 돌면 처음으로 이어지는 값**은 직선 슬라이더 대신 원형 다이얼로 바꿨습니다. 포인터 드래그(`pointerdown/move/up`, `touch-action:none`)와 키보드(←→↑↓, PageUp/Down, Home/End)를 모두 지원합니다.
- 적용: **라이브 하늘 `🕒 하늘 시각`**(24시간, 자정을 지나면 날짜 칸이 다음 날로 함께 넘어가고 반대로 돌리면 전날 밤으로 이어짐), **타임랩스 시각**(일몰→일출 한 바퀴), **학습관 실험실**의 삭망 주기(29.53일) · 지구의 공전 위치(12개월) · 공전 위치(0~360°, 케플러).
- 거리(pc)·기울기·온도·질량처럼 물리적 상한/하한이 있는 값은 **직선 슬라이더를 그대로** 둡니다. 라벨이 잘리지 않도록 캔버스 상단 안내 문구도 폭에 맞춰 줄바꿈·자동 축소합니다.

### 3) 🛰️ 자료관 — 세계 우주기관 사진 167장, 24장씩 더 보기
- 이름을 **`🛰️ 자료관`**으로 통일했습니다(메뉴·섹션·모달). 기관 필터: `전체 / NASA / SpaceX / 한국(KARI) / ESA·ESO / JAXA·기타`.
- 처음에는 **첫 묶음 24장만** 보이고 `사진 더 보기`를 누를 때마다 24장씩 늘어납니다. 사진은 NASA 공개 이미지 아카이브와 위키미디어 공용의 공식 촬영본에서 모았고, **모든 이미지 URL을 실제로 확인**해 200 응답·이미지 형식·20KB 이상인 것만 넣었습니다.
- 항목마다 기관·미션, 촬영·공개일, 대상, 한국어 해설, 원제, 원본·출처 링크가 붙고, 카드를 누르면 기존 라이트박스가 큰 사진과 함께 엽니다.
- 데이터는 `assets/data/archive/manifest.json` + `p0~p6.json`(24장씩)으로 나뉘어 있습니다.

### 4) 🎓 고등 공통과학(통합과학) 천문 4단원
- 고등 단계를 **`공통과학(통합과학) · 천문 영역`**(4단원)과 **`지구과학Ⅰ·Ⅱ`**(4단원) 두 묶음으로 나눴습니다.
- 공통과학: ① 우주의 시작과 빅뱅 우주론 ② 별의 진화와 무거운 원소의 생성 ③ 태양계와 지구의 형성 ④ 별빛을 읽는 법 — 흑체복사와 스펙트럼. 각 단원에 원리·핵심 수식·오개념·탐구 질문을 담고 적색편이·H-R도·흑체복사 실험과 연결했습니다.
- 새 실험 **`☁️ 성운의 수축 — 태양계와 지구의 형성`**(`sim=nebula`)을 추가했습니다. 회전하는 성운이 각운동량 보존으로 납작한 원반이 되고, 미행성 충돌로 원시 행성이 자라는 과정을 단계 다이얼로 재생합니다.

### 5) ⚛️ 물리·화학·생명 융합 단계 (8단원)
- 단계 칩에 **`⚛️ 물리·화학·생명 융합`**을 넣었습니다(초등·중등·고등·대학 사이). 모두 기본 닫힘입니다.
- 단원: 빛과 원자의 스펙트럼 · 항성 핵융합과 원소의 탄생(E=mc²) · 흑체복사·도플러와 궤도 역학 · 우주의 시작(입자·핵·원자) · 태양계·성간분자운의 우주화학 · 생명가능지대와 액체 물 · 극한생물과 얼음 위성 바다 · 자기장·오존층과 바이오시그니처.
- **초기 우주 타임라인**을 단원 안에 표로 넣었습니다: 10⁻¹²~10⁻⁶초(약 10¹² K) 쿼크→양성자·중성자 · 1초(10¹⁰ K) 중성미자 분리 · 3분(10⁹ K) 빅뱅 핵합성(²H→³He→⁴He, ⁷Li, 수소:헬륨 3:1) · 38만 년(3,000 K) 재결합과 우주배경복사 · 첫 별의 C·O 생성 · 초신성 r-과정(Au·U). 고등 공통과학 빅뱅 단원에도 같은 흐름의 요약 타임라인을 넣었습니다.

### 6) 🧹 화면 문구 정리
- 쿠키 하단 `200개씩 나눠 불러옴`, 도감 `지연 로딩`, AI `로컬 도우미·localStorage·CORS`, 뉴스 `API`, 피드백 `화면·상황(자동)` 등 **개발자용·내부 구현 설명을 제거**하고 일반 사용자 문구로 바꿨습니다(출처 표기와 AI 키 입력 안내는 유지).
- 학습관을 비롯한 접이식 목록은 모두 **기본 닫힘**으로 바꿔, 단계를 고르면 단원 제목이 먼저 한눈에 보입니다.
## 2026-11-27 오후 업데이트 — 라이브 하늘 시간 조정 카드 · 명소 광공해 필터 · 별자리 사진 · 이전 버튼 · 아이폰 상단 여백

### 1) 라이브 하늘 — 원하는 날짜·시각으로 바로 가는 '🕒 하늘 시각' 카드
- 라이브 무대 아래 빠른 버튼 줄에 **🕒 22:00** 칩(현재 하늘이 몇 시 기준인지 표시)을 넣었습니다. 누르면 무대 위에 시간 카드가 열립니다. 모바일·데스크톱 모두 같은 카드입니다.
- 카드 구성: **0~24시 슬라이더(5분 단위)**, 빠른 프리셋 **지금 · 일몰 · 20시 · 22시 · 자정 · 새벽 2시**, **날짜** 입력, **시각** 입력(5분 단위). 오른쪽 위 ✕ 또는 Esc로 닫습니다. 기본은 닫혀 있어 무대 시야를 가리지 않습니다.
- 시간을 바꾸면 `state.simJd`(실제 관측 시각)가 바뀌고, 라이브 캔버스·전천 지도·상단 요약 카드·행성표·타임랩스 도크가 모두 같은 계산 경로로 함께 갱신됩니다. 기존 `🌙 밤 22시` / `☀️ 지금` 칩도 그대로 동작하고, 시간 카드는 그 상태와 같은 값을 보여 줍니다.
- **0~11시는 '그 밤의 다음 날 새벽'으로 계산**합니다. 그래서 '새벽 2시'를 골라도 그 밤 이어지는 새벽 2시 하늘이 나옵니다(카드 머리말에 `11월 28일 02:00 · 시뮬레이션`처럼 실제 날짜·시각이 표시됩니다).

### 2) 전국 관측 명소 — 광공해(Bortle) 등급 필터
- 명소 목록 위에 **광공해 등급** 칩 줄을 넣었습니다. 34곳의 실제 분포(2등급 1 · 3등급 7 · 4등급 9 · 4.5등급 2 · 5등급 5 · 6등급 6 · 7등급 1 · 8등급 3)에 맞춘 구간입니다.
  - `전체 34` · `2~3등급 최상 8` · `4~4.5등급 어두움 11` · `5등급 보통 5` · `6등급+ 도심권 10`
- 칩의 숫자는 **지금 고른 권역·'예약 없이 가는 곳만' 안에서의 건수**라, 제주를 고르면 `2~3등급 1`처럼 함께 바뀝니다. 오른쪽에 `Bortle 4~4.5등급 · 11곳 · 제주`처럼 결과 요약이 나옵니다.
- 권역 필터·검색·가까운 순 정렬·레드라이트 모드와 함께 동작합니다(모바일은 칩 줄을 옆으로 밀어 봅니다).

### 3) 아이폰 앱 모드(standalone) 상단 상태바 여백
- 지금까지는 첫 화면(`.section-hero`)만 상태바 높이만큼 내려서, **지도·도감·명소 화면의 제목이 상태바 블러에 걸려** 흐릿하게 보였습니다.
- 이제 standalone에서 **모든 화면**이 `env(safe-area-inset-top)`만큼 내려오고, 라이브 하늘 무대 높이에서도 그만큼 빼서 하단 탭 바와 겹치지 않습니다. 상태바 자리에는 같은 색(#070b14, 레드라이트는 #0b0201)의 불투명 띠를 둬 스크롤할 때 내용이 비쳐 보이지 않습니다.
- 일반 브라우저 탭에서는 안전영역이 0이라 여백이 생기지 않습니다.

### 4) 도감 → 별자리 88 — 카드를 누르면 실제 사진 5~8장
- 별자리 카드를 누르면 **상세 모달**이 열리고, 위쪽에 사진 갤러리가 붙습니다. (예전에는 카드가 그 자리에서 설명만 펼쳐졌습니다)
- 사진 순서: ① 별자리 안 대표 천체의 **NASA·허블·제임스웹 실제 촬영본**(예: 오리온 대성운, 북아메리카 성운, 고리성운) → ② **CDS HiPS 광시야 실제 하늘**(Mellinger 은하수 · DSS2 컬러 · 2MASS K · DSS2 적색/청색판, 별자리 중심 좌표로 잘라 옴) → ③ NASA SkyView.
- 신뢰성 규칙은 그대로입니다. 별자리 이름 자체로는 NASA 텍스트 검색을 하지 않고(`Orion`→오리온 우주선, `Cygnus`→시그너스 화물선), 일러스트·아티스트 컨셉·지명·다른 천체 번호가 섞인 사진은 버립니다. 항성 이름도 텍스트 검색에서 제외합니다.
- 모달에는 가장 밝은 별·면적·중심 좌표·잘 보이는 때·지금 고도·오늘 밤 최고 고도가 함께 나오고, 대표 천체를 누르면 그 천체의 상세 모달로 이어집니다. 라이브 하늘 정보 시트에도 `📷 사진 · 상세` 버튼을 넣었습니다.
- 데스크톱 모달은 사진을 왼쪽 열에 고정(sticky)해 두고 오른쪽에 설명을 놓습니다(예전 사진 카드와 같은 자리).

### 5) '이전' 버튼 전수 점검
- 아이폰은 화면 왼쪽 가장자리에서 조금만 끌어도 '뒤로 가기'로 처리해, 가장자리에 붙어 있던 `‹` 버튼의 탭을 삼키는 일이 있었습니다. 사진 갤러리(`.sg-arrow`)·자료관 라이트박스(`.sm-nav`)의 이전/다음 버튼을 **안쪽으로 들이고(8→12~16px) 44×44 이상으로 키웠으며**, `touch-action: manipulation`과 진한 배경을 줘 눌리는 영역이 분명해졌습니다.
- 화살표를 누른 손가락은 스와이프로 처리하지 않아, 한 번에 두 칸씩 넘어가던 문제도 막았습니다.
- 사진 모달을 브라우저 기록에 한 칸 올려 두어, **뒤로 가기(또는 아이폰 가장자리 스와이프)가 페이지를 떠나지 않고 사진 창을 닫습니다**.
- 자료관 라이트박스는 사진 영역을 좌우로 밀어도 넘어갑니다.
- 점검한 곳: 자료관 라이트박스 `‹/›`, 도감 상세·별자리 상세·라이브 하늘 정보 시트의 사진 갤러리 `‹/›`, 하늘 전체 도감(2,571종) `← 이전` 페이지 버튼, 우주 쿠키 `← 뽑기로`, 화면 전환 뒤로 가기. 모바일 390×844·데스크톱 1280×800에서 실제 탭으로 확인했습니다.

## 2026-11-27 저녁 업데이트 — 🎓 학습관 · 📰 뉴스 · 🌌 도감 2.3만 종 · 🍪 쿠키 2,000개 · 💬 피드백

### 1) 🎓 천문 학습관 (`☰ 더보기 → 천문 학습관`)
- **교육과정 · 단계별 실험실**: 초등 → 중등 → 고등(지구과학Ⅰ·Ⅱ) → 대학 심화 4단계, 단계마다 4단원. 각 단원에 원리 설명, 핵심 수식·비례 관계, 자주 하는 오개념, 탐구 질문을 담았습니다.
- **직접 조작하는 실험 9종** (캔버스, 외부 라이브러리 없음):
  달의 위상과 일·월식(기울기 조절) · 계절과 태양 고도 · **연주시차로 거리 재기**(p = 1/d pc) · 케플러 3법칙(T² = a³) · H-R도(L ≈ M^3.5) · 적색편이와 허블-르메트르 법칙 · 플랑크 흑체복사(빈의 법칙) · 외계행성 트랜짓 광도곡선 · 시선속도법(도플러).
- **빅뱅부터 지금까지**: 27개 사건의 천문학사 타임라인(우주 초기 · 고대·중세 · 근대·현대 · 오늘)과 시대 필터.

### 2) 📰 우주·천문 뉴스 (`☰ 더보기 → 우주·천문 뉴스`)
- Spaceflight News API v4(`https://api.spaceflightnewsapi.net/v4/articles/`)에서 최신 30건을 불러와 **천문학·관측 / 로켓·우주탐사**로 나눕니다.
- 기사를 누르면 **상세 요약·원문 링크**가 열립니다. API가 막히거나 오프라인이면 **검증된 한국어 소식 12건**으로 자동 전환됩니다.

### 3) 🌌 하늘 전체 도감 23,129종 (지연 로딩)
- OpenNGC **NGC/IC 전체**(13,969) + HYG **6등급보다 밝은 별**(5,495) + **NASA 외계행성 모항성**(4,812, 좌표는 NASA/IPAC 아카이브에서 2026-11-27 조회) = **23,129종**(내장 2,571종과 합쳐 화면에는 **23,677종**).
- `assets/data/catalog/index.json`(검색·필터·정렬용 압축 색인)은 도감이 화면에 가까워질 때, 상세 정보는 `c00~c28.json`(800개씩)에서 **카드를 누를 때 필요한 묶음만** 받아 메모리 캐시합니다. 서비스 워커는 이 JSON을 전용 캐시(`byeolneoul-data-*`)에 담아 사진 캐시를 밀어내지 않습니다.
- 기존 상세 모달·NASA/CDS 사진 갤러리·`🎯 조준`·유형/별자리/정렬 필터와 그대로 연동됩니다.

### 4) 🍪 오늘의 우주 쿠키 2,000개 (지연 로딩)
- 실제 수집 자료만으로 만든 **중복 없는 한국어 문장 2,000개**: OpenNGC 천체, HYG 별(광년 = 빛이 떠난 햇수), NASA 외계행성, SpaceX 발사 기록, NASA NSSDC 행성 팩트시트, IMO 유성우, 관측 팁·천문학사.
- `assets/data/cookies/k00~k09.json`(200개씩)에서 **뽑은 쿠키가 든 묶음만** 받아 옵니다. 전체 모아보기는 200개씩 더 불러오거나 한 번에 2,000개를 받을 수 있습니다.

### 5) 💬 사용자 피드백 (`☰ 더보기` 맨 아래)
- 버그 제보 · 기능 제안 · 칭찬·기타 / 내용(필수) / 화면·상황(현재 화면 자동) / 연락처(선택).
- **Formspree**(`https://formspree.io/f/xeagdddj`)로 실제 전송합니다. 코드에 이메일 주소는 넣지 않았습니다.
- 네트워크·API 오류 시 이 기기에 저장하고 **다시 보내기·복사·파일 내보내기**를 제공합니다.

### 6) 실용 개선 7건
- 첫 화면 계산 전 **부드러운 준비 표시**, `<noscript>` 안내를 화면 맨 위로.
- 구름 예보(Open-Meteo) 실패 시 **이유 + `↻ 다시 시도`**, NASA·SkyView 사진 실패 시에도 `↻ 사진 다시 시도`.
- 첫 접속자에게 **지역 선택 안내 배너**(내 위치 사용 · 지역 고르기 · 오산으로 계속, 기기에만 저장).
- 개발자용 표현 정리(`단일 HTML 배포본`, `file://`, `localStorage` → 쉬운 말).
- 관측 명소·캘린더에 **최종 확인일(2026-11-26)** 표기, 캘린더 상단에 **다음 천문 이벤트 자동 표시**(오늘 기준 D-day).
- `og:title/description/image`, `twitter:card` 메타태그 추가(Vercel·GitHub Pages 공유 미리보기).
- AI 도우미 키는 **사용자 브라우저 localStorage에만** 저장되고 코드에 하드코딩된 키가 없음을 재확인했습니다.

### 7) 아이폰 홈 화면 앱(standalone) 상단 여백
- `pwa.js`가 홈 화면 앱 실행을 감지해 `<html data-standalone="1">`을 달고, `layout-mobile.css`가 **더보기 시트·우주 쿠키/AI/피드백 드로어·모든 모달/시트·모든 화면**에 `env(safe-area-inset-top)`을 적용합니다. 상태바 자리에는 불투명 띠(z-index 140)를 둡니다.

### 8) 새 파일
| 파일 | 역할 |
|---|---|
| `learn.js` | 학습관(교육과정 4단계 · 실험 9종 · 천문학사 타임라인) |
| `news.js` | 우주·천문 뉴스(Spaceflight News API + 검증된 한국어 폴백) |
| `feedback.js` | 사용자 피드백(Formspree 연동 · 로컬 보관 · 재전송) |
| `assets/data/catalog/` | 도감 확장 색인·상세 청크 29개 |
| `assets/data/cookies/` | 우주 쿠키 2,000개 청크 10개 |
| `tools/gen_catalog.py` · `tools/gen_cookies.py` | 위 데이터를 원본 자료에서 다시 만드는 생성기 |

## 라이브 사이트 (HTTPS)

- 메인: **https://parallax-kr.vercel.app/** (Vercel) · 예비 **https://byeolneoul.vercel.app/**
- GitHub Pages: https://lucasorange0302.github.io/parallax/
- 단일 파일판: https://lucasorange0302.github.io/parallax/패럴랙스지도.html
- 저장소(공개): https://github.com/lucasorange0302/parallax (브랜치 `main`, 루트)
- HTTPS이므로 아이폰 나침반·자이로 센서(라이브 하늘 모드)가 동작하고, **홈 화면 설치(PWA)** 도 됩니다.
- 수정 반영: `astronomy-site/` 파일을 고친 뒤 아래 배포 사본에 복사하고 `git push` 하면 1분 안에 다시 배포됩니다.
  ```bash
  cd astronomy-site && python3 build.py && python3 tools/make_icons.py
  cp index.html mobile.html desktop.html styles.css layout-*.css *.js manifest.webmanifest README.md 패럴랙스지도.html 별너울지도.html 별밤지도.html ../deploy/astronomy--pickle/
  mkdir -p ../deploy/astronomy--pickle/assets/icons && cp assets/icons/* ../deploy/astronomy--pickle/assets/icons/
  cd ../deploy/astronomy--pickle && git add -A && git commit -m "업데이트" && git push
  ```

## 실행 방법

1. `astronomy-site` 폴더를 내려받습니다.
2. `index.html`을 더블클릭해 엽니다(크롬·엣지·사파리·삼성 인터넷).
   - `file://`로 열어도 동작하도록 모든 스크립트를 일반 `<script src>`로 불러옵니다. `fetch`·ES module을 쓰지 않습니다.
3. 휴대폰에서는 폴더를 iCloud/드라이브에 올려 브라우저로 열거나, PC에서 연 뒤 화면을 공유하세요.

> 위치 권한(내 위치)은 브라우저·운영체제에 따라 `file://`에서 막힐 수 있습니다.
> 그때는 관측지 목록에서 도시·명소를 고르거나 위경도를 직접 입력하면 됩니다.

> 시간별 구름양(Open-Meteo)과 좌표 기반 실제 하늘 사진(NASA SkyView)은 인터넷이 필요합니다.
> 오프라인이거나 예보 범위 밖이면 각각 "기상 예보 미제공(맑음 기준 추정)", "성도 미리보기"로 자동 폴백하고 오류로 멈추지 않습니다.

## 파일 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 페이지 구조(9개 섹션 + 모달 + 안내) |
| `styles.css` | 다크 테마·레드라이트 모드·반응형·인쇄 스타일 |
| `data.js` | 관측지·명소·천체 도감·별 목록·캘린더·용어·원리 |
| `data-extra.js` | 도감 심화(찾는 방법·장비별 조견·촬영 팁) + 신규 천체 6종 + 유성우 5종 |
| `data-catalog.js` | 공개 카탈로그 2,571종(OpenNGC·HYG·d3-celestial) 좌표·등급 |
| `space-data.js` | 우주 쿠키·NASA/SpaceX 관측 자료관 데이터 |
| `catalog-photos.js` | 도감 천체 ↔ NASA·허블·제임스웹·탐사선 사진 매칭표 |
| `regions-kr.js` | 전국 16개 시·도 → 230개 시·군·구 좌표·추정 Bortle (`tools/gen_regions_kr.py`가 생성) |
| `gallery.js` | 도감·라이브 하늘 공통 사진 갤러리(로컬 → NASA Image Library → SkyView, 5~8장) |
| `sky-weather.js` | Open-Meteo 시간별 구름양·강수량·강수확률(18→06시) 수집·캐시·요약 |
| `learn.js` | 천문 학습관(교육과정·실험 9종·천문학사) |
| `records.js` | 🏆 우주 최고 기록관(기록 카드 15장 · 직접 그린 축척 도해 4종 · 조준/도감 연결) |
| `news.js` | 우주·천문 뉴스 |
| `feedback.js` | 사용자 피드백 |
| `astro.js` | 천문 계산 엔진(태양·달·행성·박명·출몰·위상·관측지수) |
| `app.js` | 화면 렌더·추천 엔진·계산기·검색/필터·저장·공유·목차/탭·라이브 하늘 뷰 |
| `space-ui.js` | 우주 쿠키·자료관·전체 하늘 도감·AI 도우미 |
| `photo-ui.js` | 자료관 사진 카드(로컬 사진 → NASA SkyView DSS2 → 성도 폴백) + 성도 SVG |
| `pwa.js` | 홈 화면 설치 연결 — 서비스 워커 등록, 설치 버튼 상태, iOS/Chrome/삼성 안내 시트 |
| `manifest.webmanifest` | 웹 앱 매니페스트(이름·아이콘·standalone·테마 색) |
| `sw.js` | 서비스 워커 — 같은 출처 정적 파일만, HTML/JS/CSS 네트워크 우선 + 이미지 캐시 |
| `assets/icons/icon.svg`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` | 앱 아이콘(`tools/make_icons.py`로 생성) |
| **`별너울지도.html`** | **단일 파일 배포본** — 위 CSS·JS를 모두 인라인으로 합친 HTML. 이 파일 하나만 있으면 외부 파일 없이 100% 동작합니다. |

## 2026-11-27 업데이트 — 낮에 열었을 때의 혼동 정리 · 문구·접근성 다듬기

### 1) 낮에 열면 '낮'이라고 말합니다 (정오에 모든 천체가 '박명 중'이던 문제)
- 추천 카드의 상태 표시가 `if (sunAlt > -12) → '박명 중'`이라 **해가 30° 넘게 떠 있는 정오에도 모든 대상이 '박명 중'** 으로 나왔습니다. 이제 태양 고도 > 0°면 **'낮'**, -12°~0°일 때만 '박명 중'입니다.
- 같은 이유로 추천 카드의 상태 배지도 낮에는 **'낮 하늘'**(기본값 '지금 좋음' 대신)로 바뀝니다.
- '오늘 밤 행성' 표의 관측 배지: 해가 떠 있는 동안 지평선 위에 있는 행성은 초록색 '좋음'이 아니라 **'낮'**(title: 시각을 밤으로 바꾸면 밤 기준으로 보여 줍니다)으로 표시합니다. 그동안 정오에 '금성 좋음(남서 32°)'을 보고 밤에 나가면 금성이 지평선 아래인 일이 있었습니다.
- '오늘 밤' 화면 위에 낮에만 뜨는 안내 줄(`#dayNote`)을 넣었습니다. "☀️ 지금은 낮입니다 — 아래 고도·추천은 지금 하늘 기준이에요" + **🌙 오늘 밤 22:00로 보기** 버튼 한 번으로 시각을 22:00로 바꾸고 전체를 밤 기준으로 다시 계산합니다(시각 입력과 같은 경로).
- AI 도우미의 '오늘 뭐 보지' 답변에도 낮이면 같은 안내를 한 줄 붙입니다.

### 2) 사실과 맞지 않던 문구
- **'이번 달, 가장 어두운 밤' → '앞으로 30일, 가장 어두운 밤'**. 계산은 처음부터 오늘부터 30일을 훑는데 제목이 '이번 달'이라, 11월 27일 기준으로 12/7~12/9를 '이번 달'로 보여 주고 있었습니다. 패널 설명도 '오늘부터 30일'을 명시합니다.
- 하늘 전체 도감에서 **결과가 0건일 때 '0종 중 1–0 표시'** 로 나오던 문구를 '조건에 맞는 천체가 없습니다'로 고쳤습니다.
- 구름 차트의 **'가장 맑은 관측 시간 06시 – 06시'** → 한 시간만 좋으면 '06시'로, '밤새 구름이 적습니다 18시 – 06시'는 실제 예보 구간(예: 18시 – 04시)을 쓰도록 고쳤습니다.
- 추천 카드의 '16:36 월출/출'처럼 별·행성에도 '월출'이 붙던 표기를 **'16:36 뜸'** 으로 통일했습니다.

### 3) 접근성
- 모바일 하단 탭바에 **`aria-current="page"`** 를 붙였습니다(지금까지 클래스만 바뀌어 화면 낭독기에서 현재 화면을 알 수 없었습니다).
- 날짜·시각 입력과 시·도/시·군·구 선택 상자가 키보드 포커스에서 `outline: none` 이라 **포커스 표시가 테두리 색 변화뿐**이었습니다. `:focus-visible`에 2px 금색 링을 추가했고, 검색 상자에도 `:focus-within` 테두리와 포커스 링을 넣었습니다.

### 4) 검증
- 폭 9종(360~1920) × 화면 11종 × 모바일·데스크톱 판에서 콘솔 오류·가로 넘침·깨진 이미지 0건, 단일 파일판(외부 참조 0) 정상, 지역 변경·도감 65쪽·AI 도우미·라이브 하늘·우주 쿠키 동작 확인.
- 낮 12:00 / 밤 21:00 / 새벽 03:00 가짜 시계로 배지·안내 줄·표 값이 바뀌는지 확인.

## 2026-11-27 업데이트 — 홈 화면 설치(PWA) · 오프라인

### 1) 홈 화면에 앱처럼 설치
- `manifest.webmanifest`: `별너울 · 한국 밤하늘 관측` / `별너울`, `start_url: ./index.html`(자동 라우터가 모바일·데스크톱 판을 고름), `display: standalone`, 배경·테마 `#070b14`.
- 아이콘 3종 — `assets/icons/icon-192.png`(192), `icon-512.png`(512), `apple-touch-icon.png`(180, 불투명).
  - `assets/icons/icon.svg`가 원본이고 `tools/make_icons.py`가 Chromium으로 정확한 픽셀 크기로 렌더링합니다.
  - 밤하늘 `#070b14` 바탕 가운데에 금빛 별자리(연결선 4개)와 은빛→금빛 너울(파도)을 그렸습니다. 모든 그림 요소가 중심 반지름 190px 안에 있어 **maskable 잘라내기(안전 영역 204.8px)** 에서도 잘리지 않습니다.
- HTML 메타(`index.html` → `build.py`가 `mobile.html`·`desktop.html`에도 반영): `manifest`, `apple-touch-icon 180×180`, `apple-mobile-web-app-capable`, `apple-mobile-web-app-status-bar-style=black-translucent`, `apple-mobile-web-app-title=별너울`, `theme-color=#070b14`.
- iOS 홈 화면 앱은 상태 표시줄이 화면을 덮으므로, `display-mode: standalone`에서만 첫 화면·앵커 위치를 `env(safe-area-inset-top)` 만큼 내립니다.

### 2) 서비스 워커 — 오프라인 캐시
- `sw.js`는 `http:`/`https:`에서만 등록되고(`pwa.js`), `file://`로 연 단일 파일판은 등록하지 않습니다.
- **같은 출처의 정적 파일만** 다룹니다. `open-meteo.com`·`images-api.nasa.gov`·`skyview.gsfc.nasa.gov` 등 외부 API·CDN 요청은 `fetch` 핸들러에서 곧바로 `return` 해 브라우저에 그대로 넘깁니다(가로채지 않음).
- 전략: **HTML/JS/CSS/manifest = Network-first**(서버에 먼저 물어보고 실패할 때만 캐시) → 새 배포가 새로고침 한 번에 반영. **이미지(assets/) = Cache-first**(한 번 본 사진은 오프라인에서도).
- `CACHE_NAME`은 `byeolneoul-core-<VERSION>`(현재 `2026-11-27.1`) + `byeolneoul-assets-v1`. 배포 때 `VERSION`을 올리면 install에서 코어 캐시를 새로 받고, activate에서 지난 버전 캐시를 지웁니다. 사진 캐시는 160개로 자동 정리합니다.
- 첫 설치 때 코어 27개 파일(HTML 3 + CSS 3 + JS 17 + manifest + 아이콘 3)을 미리 받아, 비행기 모드에서도 화면과 계산 기능이 뜹니다.

### 3) 설치 안내 — ☰ 더보기 › 📲 앱
- 메뉴 위쪽(화면 버전·화면 공유 다음)에 **📲 앱 → 앱으로 설치** 항목. 상태에 따라 문구가 바뀝니다.
  - 이미 `standalone`으로 실행 중 → **앱으로 실행 중** 배지, 누르면 "이미 앱으로 실행 중입니다" 안내.
  - 방금 설치를 마친 상태(지금 탭은 브라우저 탭) → **설치됨** 배지, "홈 화면의 별너울 아이콘으로 여세요" 안내.
  - Chrome/Edge가 `beforeinstallprompt`를 잡아 둔 경우 → 누르는 즉시 설치 창(`prompt()`).
  - iOS Safari → "Safari 공유(□↑) → 홈 화면에 추가" 4단계 안내 시트. 그 밖의 브라우저는 Chrome(⋮ → 앱 설치)·삼성 인터넷(≡ → 페이지 추가 → 홈 화면)·PC(주소창 설치 아이콘) 안내를 띄웁니다.
- 설치해도 저장한 관측 기록(localStorage)은 그대로이고, 앱을 지우면 함께 지워진다는 점을 시트에 적었습니다.

### 4) 검증
- `tools/verify_pwa.py <주소>` — manifest·sw.js·아이콘 HTTP 200과 PNG 픽셀 크기, `navigator.serviceWorker.ready`, 콘솔 오류, 기존 기능(요약·행성표·도감·라이브·지역 선택) 회귀, 오프라인 재방문까지 확인합니다.
- `tools/test_pwa_paths.py <주소>` — Android 프롬프트·iOS 시트·PC 시트·standalone 상태·외부 API 미가로채기를 확인합니다.

## 2026-11-27 업데이트 — 2단계 지역 선택 · 사진 5~8장 갤러리 · 모바일 상단 바 제거 · 강수량

### 1) 오늘 밤 — 시·도 → 시·군·구 2단계 지역 선택
- `regions-kr.js`: **16개 시·도 · 230개 시·군·구**의 대표 좌표(시청·군청·구청 소재지)와 인구를 담았습니다.
  - 2026-07-01 시행 행정구역 기준입니다. 광주광역시·전라남도가 **전남광주통합특별시**로 통합(5개 자치구 + 22개 시·군)되고, 인천광역시가 **2군 9구**(제물포·영종·서해·검단구 신설)로 개편된 내용을 반영했습니다. 그래서 시·도는 17개가 아니라 **16개**입니다.
  - 좌표·인구는 Wikidata 행정구역 항목(CC0)에서 받아 `tools/regions_src.json`에 보관하고, `tools/gen_regions_kr.py`로 `regions-kr.js`를 생성합니다.
- **추정 Bortle**: 측정값이 아니라 인구와 도시까지의 거리로 하늘 밝기를 근사한 값입니다(`Σ 인구/(거리+9km)^2.6`). 사이트에 이미 있던 관측지 46곳(도시 26 + 명소 20)의 Bortle 값으로 회귀해 눈금을 맞췄고, 평균 오차는 약 0.5등급입니다.
- UI: 1단계 `시·도`를 고르면 2단계 `시·군·구`가 그 시·도 것만 남습니다(경기도 31개, 전남광주 27개 …). 고르는 즉시 좌표·Bortle·구름·별자리·관측 지수가 갱신됩니다.
- 1단계 마지막 항목 **🏕️ 전국 관측 명소(34곳)** 를 고르면 2단계가 기존 명소 목록(권역별)으로 바뀝니다.
- **📍 내 위치**는 GPS 좌표로 계산하면서 가장 가까운 시·군·구를 찾아 "오산시 근처 · 내 위치"처럼 표시하고, 1·2단계 선택 상자도 그 지역으로 맞춥니다. **위경도 직접 입력**은 그대로입니다.
- 모바일 390px에서 두 셀렉트가 카드 밖으로 나가지 않도록 `min-width: 0; max-width: 100%`를 적용했고, 실측 넘침은 0px입니다.

### 2) 사진 갤러리 — 천체마다 5~8장
- `gallery.js` 하나를 **도감 상세 모달 · 하늘 전체 도감(메시에/NGC) 모달 · 라이브 하늘 정보 시트**가 함께 씁니다.
- 사진 순서: ① `assets/space/` 로컬 사진(photo-sets.js의 천체별 여러 장 + catalog-photos.js 대표 사진) → ② **NASA Image and Video Library**(`images-api.nasa.gov`, CORS 허용)에서 이름·번호로 검색한 관련 사진 → ③ **NASA SkyView** 실제 하늘 탐사 사진(DSS2 적색·청색·적외선, 2MASS-K, WISE 3.4, ROSAT X선).
- 실제로 로드된 사진(`naturalWidth > 0`)만 세고, 중복 URL·깨진 URL은 버립니다. 모두 실패하면 성도 SVG로 대체합니다.
- 1/6 카운터 · 썸네일 · 좌우 화살표 · 손가락 스와이프 · 키보드 ←/→ 를 지원하고, 30분 동안 결과를 캐시합니다.
- **사진 신뢰성 규칙(2026-11-27 보강)** — 실사진만 나오게 아래를 강제합니다.
  - **항성은 NASA 텍스트 검색을 아예 쓰지 않습니다.** `type` 이 비어 있는 라이브 하늘 객체(kind: star)까지 잡도록 이름·Bayer 명칭(α Lyrae)·별 목록(`SKY_DATA.stars`, `catalog-photos.js` 의 `star: true`)으로 판별합니다. 'Vega' 검색이 라스베가스(Vegas)·록히드 베가·베가 로켓을, 'Sirius' 가 위성을, 'Orion' 이 오리온 우주선을 물어 오던 문제 때문입니다.
  - **NASA 결과는 제목+설명+키워드를 모두 검사**합니다. `las vegas`, `artist concept`, `illustration`, `concept`, `artwork`, `diagram`, `chart`, `infographic`, `poster`, `rocket`, `launch`, `spacecraft`, `astronaut`, `crew`, `logo`, `banner`, `rendering`, `simulation`, 도시·미국 지명 등이 하나라도 있으면 버립니다.
  - 천문 근거 단어가 없거나, 천체 이름이 **단어 단위**로 제목(또는 키워드+번호)에 확인되지 않으면 채택하지 않습니다. 본문에 다른 메시에/NGC 번호가 적힌 항목(예: 'Southern Ring Nebula'=NGC 3132)도 제외합니다.
  - 망원경·관측소 촬영 근거(Hubble·Webb·Spitzer·Chandra·ESO·observatory 등)가 있는 항목을 앞에 놓습니다.
  - 2MASS-K 는 기본 스케일에서 새까맣게 나와 빈 사진처럼 보이므로 `Scaling=HistEq` 로 밝기를 폅니다. SkyView 는 한 번 실패 시 한 번 재시도하고, 행성상성운(M57·M27)이 태양계로 오인돼 SkyView 가 빠지던 버그도 고쳤습니다.

### 3) 모바일 상단 바 제거
- `mobile.html` / `layout-mobile.css`에서 상단 헤더를 접어(높이 0) 화면 전체를 콘텐츠와 라이브 하늘에 씁니다. 탐색은 하단 5탭 바가 담당합니다.
- 헤더에 있던 **레드라이트 모드 · 플랜 공유 · 글자 크기**는 하단 **☰ 더보기** 메뉴 안 "화면 · 공유" 그룹으로 옮겼습니다. 더보기 메뉴는 하단 탭 바 위에 시트처럼 뜹니다.
- 라이브 하늘 뷰 높이를 `100dvh − 하단 탭 바`로 다시 계산해 세로 화면을 꽉 채웁니다. 데스크톱판은 그대로입니다(헤더 63px 유지).

### 4) 강수량 — 시간별 구름양 차트와 관측 지수
- Open-Meteo 호출에 `precipitation`(강수량 mm)을 추가해 `cloud_cover, precipitation, precipitation_probability`를 한 번에 받습니다.
- 차트의 각 시간 칸에 **강수량을 파란 막대**로 겹쳐 그렸고, 비·눈이 오는 칸은 💧 표시와 함께 시간 라벨 색이 바뀝니다. 툴팁에는 `22시 · 구름 85% · 강수확률 90% · 강수량 2.1mm`처럼 모두 나옵니다.
- 차트 아래 **☔ 비·눈 예보** 줄에 시간별 강수량·확률을, 패널 하단에 밤 평균 구름·평균 강수확률·밤 합계 강수량을 적었습니다.
- 관측 지수는 한 시간 최고 강수량(`mmMax`)과 평균 강수확률로 추가 감점합니다(강수확률 30%부터, 강수량 0.2mm부터). 예: 같은 조건에서 비 없음 44점 → 3.4mm/시·95% 8점.
- 공유 텍스트와 요약 카드 배지에도 강수 정보가 들어갑니다.

## 기능 전체 목록

### 0. 목차(내비게이션)
- 상단 바에 핵심 4개만 한 줄: **오늘 밤 · 전천 지도 · 라이브 하늘 · 도감** (스크롤 위치에 따라 활성 표시)
- 오른쪽 구석 **☰ 더보기** 드롭다운 — 역할별 그룹으로 정리
  - 관측 계획·현장: 관측 일정(2026~2027) · 전국 관측 명소
  - 도구·자료: 촬영·광학 계산기 · NASA·SpaceX 자료관
  - 입문·학습: 초보자 가이드 & 용어사전 · 용어사전 바로 보기 · 원리 깊이 보기
  - 빠른 실행: 🍪 오늘의 우주 쿠키 · 🤖 AI 천문 도우미
- 항목을 누르면 부드럽게 이동하고 창이 자동으로 닫힘. 모바일 390px에서는 핵심 4개가 헤더 2행에 그대로 보이고, `#constellations`·`#glossary` 같은 기존 앵커도 탭 자동 전환으로 계속 동작합니다.

### 1. 오늘 밤 대시보드
- **관측지**: 전국 26개 도시 + 관측 명소 20곳 + 브라우저 GPS + 위경도 직접 입력
- **날짜/시각**: 날짜 선택, 시각 선택(비우면 "지금"), "지금" 버튼
- **시간별 구름양(Open-Meteo)**: 선택 관측지의 오늘 18시→내일 06시 구름양(%)·강수확률을 받아 **관측 지수에 가중 반영**하고, 13칸 미니 막대 차트로 표시. 맑음/조금/구름 많음/흐림 색 구분, 가장 맑은 시간대 추천. 예보 범위(16일) 밖·오프라인이면 "기상 예보 미제공(맑음 기준 추정)"으로 폴백
- **10초 요약**: 동적 달 위상 SVG, 밝기·월령, 완전히 어두운 시간, 관측 지수(0~100)와 **산출 근거 배지(구름 n% · 달 n% · Bortle n)**, 맨눈 추천 TOP 3, 일몰/박명/월출몰/지방항성시/밤 평균 구름
- **밤 타임라인**: 일몰→시민→항해→천문박명→완전한 어둠 구간과 달이 떠 있는 시간을 시각적으로 표시
- **전천 지도(SVG)**: 별 1,665개(5등급까지 + 별자리 연결선에 쓰인 별), **IAU 별자리 88종 연결선과 이름**, 딥스카이 주요 대상, 행성 7개, 달, 고도 링·방위 눈금
- **달과 태양**: 위상·밝기·월령·거리·현재 고도·월출/월몰, 앞으로 14일 달 위상 스트립, 일출·일몰·3단계 박명
- **행성 표**: 수성~해왕성의 겉보기 등급·고도·방위·시지름·출/남중/몰·관측 가능 배지(좀이/낮음/새벽/초저녁/밤중)
- **시간대별 계획**: 박명이 끝난 뒤부터 새벽까지 매 정시에 가장 잘 보이는 대상 1개
- **앞으로 30일, 별 보기 좋은 날**: 30일 중 관측 지수 상위 3일(예보 구간은 구름·강수까지 반영, 비·흐린 밤 제외) + 그 밤으로 바로 이동
- **장비 단계별 추천**: 맨눈/쌍안경/망원경/스마트폰 탭. 지금 고도·최고 고도·달빛 주의·지평선 근처·박명 플래그 표시
- **플랜 복사**: 카카오톡·문자에 붙여넣을 요약 텍스트 생성, 인쇄/PDF 버튼

### 2. 천체 도감 (2,571종) + 별자리 88 — 한 섹션, 두 탭
- **탭 1 · 천체 도감**: 대표 40여 종 카드 + 하늘 전체 도감 2,571종(메시에 110 + 밝은 NGC/IC + 항성·변광성·태양계). 검색·유형·별자리·정렬, 조준 버튼
- **탭 2 · 별자리 88**: IAU 88개 별자리 카드, 계절 필터, 라이브 하늘 조준
- **상세 모달 사진**: 카드를 누르면 상단에 **NASA·허블·제임스웹·탐사선 공개 사진**(M42·M31·M16·M1·M45·행성·달 등 30여 종, 사이트에 내려받아 둔 로컬 파일) 또는 **실제 하늘 탐사 사진(DSS2, NASA SkyView, RA/Dec 좌표 기반)**을 표시. 로딩 스켈레톤 → 실패 시 성도 미리보기로 폴백해 깨진 이미지가 보이지 않음. 사진 출처·원본 링크·레드라이트 필터 적용
- 검색 + 유형(항성·성운·성단·은하·유성우·행성·외계행성) + 장비 + 계절 필터, 정렬 4종, "오늘 밤 뜨는 것만" 토글
- **유성우 5종**(쌍둥이자리·사분의자리·페르세우스·사자자리·오리온자리): 활동 기간·극대까지 남은 날짜·ZHR·모천체·복사점 고도를 계산해 추천에 반영
- 카드에 현재 고도/방위, 달빛 주의, 난이도 표시
- 상세 모달: 좌표(적경/적위)·등급·거리·크기·난이도·필요 장비·최적 시기, **찾는 방법(별자리 길잡이)**, 관측 포인트, **장비별 조견표**, 과학적 배경, **촬영 팁**, 신화, 실전 팁, 원리 접이식
- 행성 7종은 위치를 실시간 계산(카탈로그 고정 좌표 아님)
- 프록시마 센타우리·버나드별·K2-18 b — 한국 관측 가능 여부를 근거와 함께 서술

### 3. 촬영·계산 랩
- **별 점상 노출**: 500 법칙·NPF 법칙·픽셀 피치·픽셀당 화각·번짐 길이(픽셀), 카메라/센서/화소/적위 입력, **계산 해설과 실패 조건**
- **망원경 광학**: 배율·실시야·사출동공·광속비·한계등급·다우스 한계·집광력·최대 유효 배율·과배율 경고·달 크기 비교, **해설**
- **등급·거리**: m·M·거리(광년/파섹/AU/천광년/백만광년) 상호 계산, 태양 대비 광도, **거리 지수 해설·주의**

### 4. 초보자 가이드
- 7단계 관측 입문, 장비 사다리 4단계
- **스마트폰 은하수·성운 촬영 가이드**(준비물·설정·스태킹·어댑터·실패 이유)
- **적위 한계 계산기**: "내 위치에서 이 천체가 보일까?" — 최고 고도·주극성·불가 판정
- 용어사전 29개(점선 용어 클릭 시 쉬운 풀이 + 상세 설명)

### 5. 전국 관측 명소
- Bortle 1~9 등급 설명과 등급별 관측 가능 대상
- 권역 필터(수도권·강원·영남·호남·충청·제주), 20곳의 해발·좌표·교통·시설·추천 계절·실전 팁
- "현재 관측지에서 가까운 순" 정렬(하버사인 거리)

### 6. 체크리스트 · 관측 로그
- 체크리스트 22항목(출발 전/복장/장비/안전), 진행률, localStorage 저장, 초기화
- 관측 로그: 날짜·장소·장비·대상·시상·투명도·결과(성공/부분 성공/실패)·메모
- 목록(최신순), 삭제, **JSON 내보내기 / 가져오기**, localStorage 저장

### 7. 2026~2027 천문 캘린더
- 30건: 유성우·월식·일식·행성 충/최대이각·보름달·동지
- 유형 필터, 지난 일정 숨기기, 한국 관측 가능 여부 배지, 달 조건, 출처 표기
- KASI·IMO·NASA·NAOJ에서 확인한 날짜·시각만 단정 표기

### 8. 원리 깊이 보기
- 암순응과 적색광, 500/NPF 유도, 구경·집광력·분해능, 한계등급, 스태킹 SNR, 시상, 달빛과 대비, 점광원과 원반 — 8편 접이식

### 접근성·편의
- 건너뛰기 링크, 키보드 포커스 링, 카드/목록 Enter·Space 동작, 모달 포커스 트랩·ESC·포커스 복귀
- 글자 크기 조절(14~21px, 저장됨), 레드라이트 모드(저장됨)
- 단축키: `R` 레드라이트 · `/` 천체 검색 · `?` 도움말 · `Esc` 창 닫기
- 인쇄용 스타일, `prefers-reduced-motion` 존중

## 정확도와 한계

- 태양 위치: NOAA 저정밀(오차 ±0.01°). 달·행성: Schlyter 저정밀 궤도 요소(행성 ±1~2′).
  → 행성 위치는 전문 성도 앱과 수십 분각 차이가 날 수 있습니다.
- 일출·일몰·박명·월출·월몰: 2분 간격 고도 표본화 → **±1~2분** 오차. 30일 스캔은 8분 간격(±4분).
- 관측지 좌표는 지도 기반 근사값이며, Bortle 등급은 위성 광공해 추정을 참고한 근사값입니다.
- 구름·미세먼지·기상은 다루지 않습니다(별도 예보 확인 필요).
- 달 위상은 황경차 기반 근사(밝기 오차 수 %), 관측 지수는 경험적 가중치입니다.
- 정밀 계획에는 Stellarium Web, KASI 천문우주정보를 함께 쓰세요.

## 검증 기록

`data.js`·`data-extra.js`·`astro.js`를 JS 엔진(QuickJS)에서 실행하고, `app.js`는 DOM 스텁으로 초기화·상호작용을 실행해 확인했습니다.

- 보름달 2026-12-24 10:28 KST → 밝기 100%, 황경 92.1°, 거리 356,923 km
- 삭 2026-12-09 09:52 KST → 0%, 2027-02-21 08:12 → 100%(반영월식 날)
- 오산 2026-11-26 → 일몰 17:16 / 일출 07:22 / 천문박명 18:47~05:50 (KASI와 일치)
- 2026-12-14 월몰 21:53 (KASI·IMO 자료 21:52와 일치)
- 목성 충 2027-02-11 → −2.6등, 45.2″ / 화성 충 2027-02-20 → −1.2등, 13.8″ / 토성 충 2026-10-04 → 19.7″
- 금성 최대이각 2027-01-03 → 47.0° / 프록시마 최고 고도 −9.9°(한국 관측 불가) / 폴라리스 고도 = 위도
- 계산기: 50mm f/2.8 24MP 풀프레임 → 픽셀 6.0µm·NPF 5.6초·500법칙 10초 / 200mm f/6 + 10mm 82° → 120배·0.68°·사출동공 1.67mm
- 앱: 초기화, 날짜 변경, 장비 탭, 검색·정렬·필터('뜨는 것만' → 48종 중 47종), 상세 모달 5종, 로그 저장, 공유 텍스트, 글자 크기, 적위 계산기 — 예외 없음
- 유성우 로직: 2026-12-14 추천 1위가 쌍둥이자리 유성우(복사점 동 36°→자정 60°), 시간대별 계획도 21시 이후 유성우로 전환
- HTML 구조 검사: 중복 id 0, 닫히지 않은 태그 0, CSS 중괄호 균형 일치

### 검증하지 못한 것
- 실제 브라우저 렌더링 스크린샷: 이 작업 환경에서 브라우저 실행 파일 다운로드가 차단되어, 레이아웃은 CSS 규격과 구조 검사로만 확인했습니다.
- 모바일 실기기 확인: 390px 기준 미디어쿼리를 넣었으나 실기기 렌더는 확인하지 못했습니다.

## 시간이 더 있었다면

1. 실제 브라우저·실기기에서 레이아웃 스크린샷 검증(가장 우선)
2. 기상 API 연동(구름량·미세먼지)으로 관측 지수에 반영
3. 도감 각 항목의 관측 사진 자리(직접 촬영 가이드 예시) 추가
4. 위성 통과(Iridium·ISS) 예측, 혜성 목록(현재 밝기) 추가
5. 다국어(영어) 및 PWA 오프라인 설치 지원


---

## 2026-11-26 업데이트 — 검증본 반영 · 라이브 하늘 뷰 · 단일 파일

### 새 파일: `별너울지도.html`
- `styles.css` + `data.js` + `data-extra.js` + `astro.js` + `app.js`를 인라인 `<style>`·`<script>`로 합친 **단일 HTML**(약 582KB).
- 외부 요청 0건(아이콘도 data URI). 폰이나 PC에서 이 파일만 열면 모든 기능이 동작합니다.
- 인라인 스크립트 안의 `</script>` 문자열은 이스케이프해 HTML 파싱이 깨지지 않게 했습니다.
- 다시 만들 때: `index.html` 등을 수정한 뒤 빌드 스크립트로 재생성(작업 기록 참조).

### 새 기능 — 스텔라리움 라이브 하늘 뷰 (`#live`)
- Canvas에 현재 관측지·시각의 하늘을 실제 방위·고도로 투영(시야 90° 이상은 스테레오그래픽, 그 아래는 노모닉).
- 별 1,665개(등급·B−V 색지수로 밝기와 색을 구분)·**별자리 88종 연결선**·행성 7개·달(위상)·주요 딥스카이·태양을 그립니다. 태양 고도에 따라 하늘 밝기와 별 보임을 실제처럼 바꿉니다(낮에는 별이 거의 보이지 않음).
- 시야(FOV)와 별자리 중요도(rank)·보이는 비율에 따라 연결선 진하기와 이름 개수를 자동으로 조절해, 88종이 모두 켜져도 라벨이 겹치지 않습니다.
- 조작: 드래그·터치 스와이프, **북/서/천정/동/남** 원탭 버튼, 방위·고도·시야 슬라이더, ＋/－ 줌, 이름·딥스카이 토글.
- 센서: `DeviceOrientationEvent.requestPermission()`(iOS 13+) → `webkitCompassHeading`(없으면 `360 − alpha`)로 방위, `beta·gamma`로 고도(`asin(−cosβ·cosγ)`, ±180 뒤집힘에서도 연속).
- 센서 융합(2026-11-27 수정): 주축은 `devicemotion.rotationRate`의 쿼터니언 적분입니다. **축 이름은 기기 축 기준 — alpha=X(위아래 끄덕임), beta=Y(좌우 돌리기), gamma=Z(화면 비틀기)**. 사파리·크롬 모두 이 규약이라, alpha를 Z축에 넣으면 세로로 든 폰의 위아래 움직임이 '화면 비틀기'로 들어가 고도가 거의 따라오지 않습니다.
- 보정: 방위는 나침반(원형 중앙값·45° 튐 차단), 고도는 중력(beta) 목표를 **같은 게이트·같은 상수**로 당깁니다. **폰이 움직이는 동안(각속도 7°/s 초과)과 멈춘 뒤 0.35초는 이득 0** — 순수 자이로로만 따라가고, 정지 중에만 τ 7초·프레임당 최대 0.25° 로 드리프트를 잡습니다(20°까지 100%·35°에서 0, 35° 초과는 자동 보정 없음 — 🎯 방향 맞추기). 출력은 데드존 0.25°·저역통과 30ms·최대 300°/s로 방위·고도가 1:1입니다. 고도 범위 −30°~89°.
- HTTPS가 아니거나 권한이 없으면 **정직한 안내 문구**를 띄우고 드래그·버튼으로 대체합니다.
- 별·행성·달·성운을 탭하면 인스펙터 카드(현재 고도·방위·등급·출/남중/몰·해설)가 열리고, **🎯 라이브 뷰로 조준**으로 그 방향에 시선을 맞춥니다.

### 새 기능 — 천체 인스펙터 & 조준
- 전천 지도(SVG)에서도 밝은 별·딥스카이·행성·달·**별자리 연결선**을 탭하면 같은 인스펙터가 열립니다.
- 도감 카드·행성표·추천 목록의 **🎯 조준** 버튼 → 라이브 하늘 뷰가 해당 천체의 현재 방위·고도로 이동(지평선 아래면 그 사실을 알림).

### 새 기능 — IAU 별자리 88종
- 별자리 데이터를 19종 → **88종**으로 확장. 한국 위도 33~38°N에서 뜨는 별자리를 빠짐없이 포함합니다.
- 좌표는 공개 카탈로그(d3-celestial의 HYG 기반 J2000 항성 목록), 연결선은 **Stellarium 현대 IAU 별자리 그림**(HIP 번호 기반 843개 구간)을 변환해 넣었습니다. 좌표를 임의로 만들지 않았습니다.
- 별자리마다 한국어/영문 이름·IAU 약자·중요도(rank)·면적 순위(경계 다각형의 구면 면적 계산)·가장 밝은 별·가장 잘 보이는 달·설명을 함께 담았습니다.
- 별자리 이름을 탭하면 인스펙터에 가장 밝은 별, 면적 순위, 잘 보이는 때, 지금 고도가 뜨고 **🎯 라이브 뷰로 조준**이 됩니다.
- **별자리 88 도감**(`#constellations`): 이름·영문·약자 검색, 계절 필터, 카드를 누르면 설명이 열리고 🎯로 라이브 하늘 뷰에서 바로 확인할 수 있습니다.

### 새 기능 — 밤하늘 타임랩스 (하늘 뷰 밀착형)
- **전천 지도 바로 아래**와 **라이브 하늘 캔버스 바로 아래**에 같은 조작 도크를 두었습니다. 스크롤 없이 하늘이 움직이는 모습을 보며 ▶·슬라이더·속도를 조작합니다.
- **회전식 속도 다이얼**: 0.5분/초 ~ 30분/초를 로그 눈금으로 연속 조절. 드래그·터치·휠·방향키·Home/End 지원, 게이지 바늘과 눈금으로 현재 속도를 보여 줍니다.
- 재생 중에는 시각 표시·슬라이더·전천 지도·라이브 뷰·행성 고도·달 위치·요약 카드가 같은 틱에서 함께 갱신되고, 관측 시각 입력칸도 실제 시뮬레이션 시각을 따릅니다. 날짜/시각을 직접 바꾸면 시뮬레이션이 해제됩니다.
- 모바일 390px에서 캔버스와 도크가 한 화면에 들어오도록 2행 그리드로 접힙니다.
- 상단 **빠른 날짜 프리셋**: 오늘 밤 / 이번 주말(금·토·일 비교 + 전환 칩) / 별 보기 좋은 날(앞으로 30일 관측 지수) / 12·14 쌍둥이자리 / 1·4 사분의자리.

### 새 기능 — 시야(FOV) 시뮬레이터
- 망원경+아이피스 또는 카메라+센서를 넣으면 실시야를 계산하고, 보름달·목성(현재 시지름)·M42·M31을 실제 크기로 프레임에 그립니다.
- 시야보다 큰 대상은 "(시야보다 큼)"으로 표시하고, 네 대상의 상대 크기를 % 막대로 함께 보여 줍니다.

### 검증본(content/) 반영
- **좌표 수정**: 중미산천문대 37.5817, 127.4593 / 영양 반딧불이천문대 36.8304, 129.2694.
- **관측 명소 34곳**: 검증본의 시설 14곳(과천·안성맞춤·별마로·국토정중앙·대전·류방택·충주·무주·정남진·보현산·김해·부산·제주별빛누리·서귀포) 추가. 운영시간·요금·예약·오산 기준 소요시간(T-MAP)·주의사항 표기, Bortle은 모두 **추정**으로 명시.
- **별마로천문대 경고**: 봉래산 정상 공사로 개인차량·도보 진입 불가, 예약자만 셔틀 탑승.
- **안성맞춤천문과학관**: 공식 안내(화~일·월 휴관)와 일부 후기(수~일)가 달라 "공식 안내 기준 + 방문 전 전화 확인"으로 보수적 표기.
- **2026~2027 이벤트 37건**: KST 날짜·ZHR 검증, 2027년 월식 3회가 모두 반영식이라 **한국에서 볼 만한 월식 없음** 안내 + 다음 기회(2028-12-31 개기월식 → 2029-01-01 01:53 KST).
- **용어사전 89개**(9개 분류, 검색·분류 칩), **실패 원인 14가지 표**, **박명 3단계 카드**.

---

## 2026-11-26 추가 — 🍪 우주 쿠키 · 🛰️ 관측 자료관 · 🌌 전체 도감 · 🤖 AI 도우미

### 새 파일
| 파일 | 역할 |
|---|---|
| `space-data.js` | 우주 쿠키 63개(카테고리·핵심 수치·출처) + 관측 자료관 사진 24장의 메타데이터 |
| `data-catalog.js` | 공개 카탈로그에서 만든 **2,571종** 도감 (OpenNGC 은하 1,300 + 성단·성운·행성상성운 등 720 + 메시에 110 전체 + HYG 항성 525 + 태양계·블랙홀 등) |
| `space-ui.js` | 플로팅 독, 쿠키 드로어, 자료관 섹션·라이트박스, 전체 도감 UI, AI 도우미 |
| `assets/space/*.jpg` | NASA 공개 이미지 24장 (1400px, JPEG q82, 약 3.7MB) |

### 🍪 오늘의 우주 쿠키
- 오른쪽 아래 플로팅 버튼(모바일은 하단 바)으로 언제든 열립니다. 쿠키를 누르면 바삭 갈라지는 연출과 함께 사실 하나가 나옵니다.
- 카테고리(NASA·SpaceX·태양계·심우주·관측꿀팁) · **핵심 수치** · 설명 · **출처 링크** · 관련 천체 **🎯 조준** · 다른 쿠키 뜯기 · 전체 63개 모아보기(카테고리 필터).
- 모든 수치는 2026-11-26에 내려받은 NASA 팩트시트·NASA/IPAC 외계행성 아카이브·JPL·NOAA·IMO·Launch Library 2 원문에서 확인한 값입니다. 원본은 `downloads/space-archive/space-cookies.md`.

### 🛰️ NASA·SpaceX 관측 자료관 (`#spacearchive`)
- 제임스 웹(우주 절벽·SMACS 0723), 허블(안드로메다·게성운·오리온·창조의 기둥), SDO·SOHO·EPIC, 퍼서비어런스·큐리오시티, 카시니·주노, 아르테미스 I, SpaceX 팰컨 9 착륙·크루 드래곤 — 24장.
- 카드를 누르면 **사진 + 촬영 장비/미션·촬영일·대상·거리·해설·Credit·공식 원본 링크**가 한 화면에 열립니다. 이전/다음(←/→), ESC, 모바일 390px 대응.
- 이미지 로드 실패 시 NASA 공식 URL로 자동 폴백, 그래도 실패하면 카드 레이아웃은 유지됩니다.

### 🌌 하늘 전체 도감 2,571종 (`#cat2`)
- 메시에 110종 전체 + 밝은 NGC/IC 은하·성운·성단 + 항성·변광성 + 태양계 천체.
- 검색 · 유형 칩(은하/성운/산개성단/구상성단/항성/변광성/태양계/블랙홀·특이) · 별자리 필터 · 정렬(메시에 우선/밝은 순/이름 순/큰 순) · **40개 단위 페이지**.
- 카드를 누르면 적경·적위·등급·거리·지금 고도 + 해설 + 🎯 조준. 좌표는 OpenNGC·HYG·d3-celestial 원본 값 그대로입니다.

### 🤖 AI 천문 도우미
- **기본은 키 없이 동작하는 로컬 도우미**: 도감 2,571종·우주 쿠키 63개·현재 밤하늘 계산값을 검색·조합해 답합니다.
- ⚙️ 설정에서 **Google Gemini / OpenAI / OpenAI 호환(로컬 Ollama·프록시)** 선택, 모델·엔드포인트·키 입력, **연결 테스트**, 키 삭제.
- 키는 **브라우저 localStorage에만** 저장되고 공개 저장소·서버로 보내지 않습니다(화면에 명시). 질문 시 선택한 제공자 API로 직접 전송됩니다.
- 질문마다 관측지·위경도·날짜/시각·달 위상·지평선 위 행성·대표 천체를 시스템 프롬프트에 자동 주입합니다.

### 검증
- 헤드리스 Chromium(1280px·390px): 콘솔 오류 0, 페이지 오류 0, 렌더 텍스트 NaN 0, 가로 넘침 0.
- 쿠키 열기·뜯기·다른 쿠키·전체 목록, 자료관 24장·라이트박스 이전/다음·ESC, 도감 검색/칩/페이지/상세/조준, AI 로컬 답변 3종, 레드라이트 모드 확인.
- `별너울지도.html` 단일 파일 1.06MB(외부 요청 0). 사진은 `assets/space/` 상대경로 → 없으면 NASA 공식 URL 폴백.
