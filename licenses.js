/* =========================================================================
   licenses.js — 📜 자료 출처 및 라이선스 (v3.166)
   -------------------------------------------------------------------------
   남현님 요청(2026-12-15 08:09):
     「비상업적 포트폴리오 목적으로 만들었긴 한데 외부 자료의 출처를 다시 한번 명백히 해줘」

   이 창은 **화면에 실제로 쓰고 있는 외부 자료 전부**를 한 곳에 모아 보여 줍니다.
   · 무엇을(어느 화면에서) 쓰는지 · 어느 기관·저작자의 것인지 · 어떤 라이선스인지 ·
     원문은 어디인지 — 네 가지를 항목마다 적습니다.
   · 쓰지 않는 자료는 넣지 않습니다(과장·가짜 출처 금지). 코드에서 실제로 부르는
     주소·파일만 근거로 적었습니다 — astronomy-site/*.js · index.html · README.md.
   · 라이선스가 출처 표기를 요구하는 자료(CC BY, CC BY-SA, CC BY-NC, Free Art License,
     GPL, KOGL)는 화면의 해당 자리(도감 하단 · 달력 「자료 출처와 오차」 · 사진 카드 ·
     자료관 카드 · 뉴스 원문 링크)에도 함께 적혀 있습니다.

   여는 곳: ☰ 더보기 → 📜 자료 출처 및 라이선스 · 사용 설명서 5번 · 달력 「자료 출처와 오차」
            · 도감 하단 · 뉴스 · 자료관 발치의 「출처·라이선스 전체」 버튼
   자료를 고칠 때는 아래 DATA 만 고치면 됩니다(화면은 여기서 그립니다).
   ========================================================================= */
window.Licenses = (function () {
  'use strict';

  var CHECKED = '2026-12-22';       // 마지막으로 코드와 대조한 날

  /* 라이선스 원문·안내 링크 */
  var LIC = {
    'CC BY-SA 2.5': 'https://creativecommons.org/licenses/by-sa/2.5/',
    'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0/',
    'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/',
    'CC BY-NC 3.0 IGO': 'https://creativecommons.org/licenses/by-nc/3.0/igo/',
    'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/',
    'CC BY 2.0': 'https://creativecommons.org/licenses/by/2.0/',
    'BSD 3-Clause': 'https://opensource.org/license/bsd-3-clause',
    'MIT': 'https://opensource.org/license/mit',
    'GPL-2.0-or-later': 'https://www.gnu.org/licenses/old-licenses/gpl-2.0.html',
    'Free Art License 1.3': 'https://artlibre.org/licence/lal/en/',
    'KOGL 제1유형': 'https://www.kogl.or.kr/info/licenseType1.do',
    'NASA 공개 자료': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
    '미국 정부 저작물': 'https://www.usa.gov/government-copyright'
  };

  /* ======================== 자료 목록 ========================
     n 이름 · u 이 사이트에서 쓰는 곳 · l 라이선스(없으면 '') · h 원문 주소
     c 표기 문구(있으면 화면에 그대로 요구되는 credit) */
  var DATA = [
    {
      id: 'sky', ico: '🔭', title: '하늘 · 천체 데이터',
      note: '도감 13만 5,772종 · 확장 성도 11.6만 별 · 별자리 88/312의 좌표와 등급',
      items: [
        { n: 'HYG Database v4.1', h: 'https://www.astronexus.com/projects/hyg',
          u: '확장 성도 116,006별(5~12등) 타일 · 별 검색 색인 112,608별 · 도감 별의 좌표·등급·색지수',
          l: 'CC BY-SA 2.5' },
        { n: 'OpenNGC', h: 'https://github.com/mattiaverga/OpenNGC',
          u: '은하·성단·성운 2,589종의 좌표·종류·크기·등급(NGC/IC/메시에 번호)',
          l: 'CC BY-SA 4.0' },
        { n: 'd3-celestial (Olaf Frohn)', h: 'https://github.com/ofrohn/d3-celestial',
          u: '메시에 목록 · 서양 별자리 연결선 · 별 좌표(J2000) · 동양 성좌의 HIP 좌표 대조',
          l: 'BSD 3-Clause' },
        { n: 'ESA Gaia — DR4 · DR3 (Gaia DPAC)', h: 'https://www.cosmos.esa.int/web/gaia-users/license',
          u: '라이브·지도에서 20° 아래로 확대할 때 실시간 원뿔 조회(최대 20.8등). DR4(gaiadr4.gaia_source) 우선, DR3(VizieR I/355/gaiadr3) 폴백',
          l: 'CC BY-NC 3.0 IGO', c: 'ESA, Gaia DPAC' },
        { n: 'Stellarium skycultures — modern (서양)', h: 'https://github.com/Stellarium/stellarium/tree/master/skycultures/modern',
          u: '서양 별자리 그림 85종과 별자리 선. 그림 PNG는 원본 회색조를 투명 PNG(320px)로 바꾸고 구면 접평면 3점 정합으로 다시 투영해 씁니다(모양·위치 수정)',
          l: 'Free Art License 1.3', c: '그림: Johan Meuris / Stellarium Project (수정: PARALLAX) · 정렬 기준점 index는 CC BY-SA 4.0' },
        { n: 'Stellarium skycultures — korean (동양)', h: 'https://github.com/Stellarium/stellarium/tree/master/skycultures/korean',
          u: '동양 312성좌(삼원 3 · 28수 28 · 나머지)의 이름·한자·연결선·소속. 천상열차분야지도(1396) 체계',
          l: 'GPL-2.0-or-later' },
        { n: 'NASA/IPAC Exoplanet Archive', h: 'https://exoplanetarchive.ipac.caltech.edu/',
          u: '외계행성 항목(질량·공전주기·발견 방법) 확인 자료',
          l: 'NASA 공개 자료' },
        { n: 'NASA NSSDC Planetary Fact Sheet', h: 'https://nssdc.gsfc.nasa.gov/planetary/factsheet/',
          u: '행성·달의 반지름·질량·자전·온도 등 물리량 대조',
          l: 'NASA 공개 자료' },
        { n: '《보천가》 계열 성관 체계', h: '',
          u: '동양 성좌 이름의 한자 뜻과 맡은 일을 풀이할 때 참고한 전통 천문 문헌(원문 전재 없음)',
          l: '' }
      ]
    },
    {
      id: 'almanac', ico: '📅', title: '천문력 · 날씨 · 자기장',
      note: '관측 일정 · 밤하늘 달력 · D-Day · 자북 편각 · 구름 예보',
      items: [
        { n: '한국천문연구원(KASI) 천문우주지식정보', h: 'https://astro.kasi.re.kr/',
          u: '월별 천문현상 · 「2026년도/2027년 주목할 천문현상」 — 유성우 극대, 월식·일식, 보름달 시각',
          l: '' },
        { n: '국제유성기구(IMO) 유성우 달력', h: 'https://www.imo.net/files/meteor-shower/cal2026.pdf',
          u: '유성우 극대 시각(UT)·ZHR·복사점 좌표·달 조건 (2026·2027)',
          l: '' },
        { n: 'NASA GSFC Eclipse Web Site', h: 'https://eclipse.gsfc.nasa.gov/',
          u: '2026~2027 일식·월식의 종류와 가시 지역',
          l: 'NASA 공개 자료' },
        { n: 'NAOJ (일본국립천문대) 천문현상 표', h: 'https://www.nao.ac.jp/',
          u: '행성 충·최대이각 시각 대조',
          l: '' },
        { n: 'AstroPixels — Fred Espenak Almanac', h: 'https://astropixels.com/almanac/almanac.html',
          u: '달 위상·박명 시각 대조',
          l: '' },
        { n: 'Open-Meteo', h: 'https://open-meteo.com/',
          u: '선택한 관측지의 오늘 18시 ~ 내일 06시 시간별 구름양(%)·강수확률(%) · 16일 예보 · 명소 34곳·시·도 17곳 한 번 조회',
          l: 'CC BY 4.0', c: '값이 보이는 자리에 Open-Meteo 링크를 둡니다' },
        { n: 'NOAA/NCEI WMM2025 세계자기모델', h: 'https://www.ncei.noaa.gov/products/world-magnetic-model',
          u: '관측지의 자북 편각(12차 구면조화식, 2025.0~2030.0 · 해수면·세속변화) — 아이폰 나침반(자북)을 진북 기준 성도에 맞출 때',
          l: '미국 정부 저작물' }
      ]
    },
    {
      id: 'photo', ico: '🖼️', title: '사진 · 영상',
      note: '도감 사진 · 라이브 상세 사진 · 관측 자료관 10,000장',
      items: [
        { n: 'NASA Image and Video Library', h: 'https://images.nasa.gov/',
          u: '도감·자료관 사진의 대부분(허블·제임스웹·탐사선·지구·발사 장면). 사진마다 촬영 기관과 원본 링크(PIA·GSFC 번호)를 표시',
          l: 'NASA 공개 자료', c: 'NASA 미디어 이용 지침 — 대부분 퍼블릭 도메인, 공동 제공 사진은 그 기관과 함께 표기' },
        { n: 'NASA SkyView (DSS2 · 2MASS · WISE · ROSAT)', h: 'https://skyview.gsfc.nasa.gov/',
          u: '좌표만 있으면 어떤 천체든 실제 하늘 사진 — DSS2 적색/청색/적외선, 2MASS-K, WISE 3.4µm, ROSAT X선(RASS)',
          l: 'NASA 공개 자료', c: 'DSS2: STScI · 2MASS: UMass/IPAC · WISE: NASA/JPL · ROSAT: MPE' },
        { n: 'CDS HiPS / hips2fits', h: 'https://alasky.cds.unistra.fr/hips-image-services/hips2fits',
          u: '컬러 하늘 사진 — DSS2 컬러(STScI) · Pan-STARRS1 DR1(IfA·GPC1) · 2MASS(UMass/IPAC) · unWISE(NASA/JPL) · Mellinger All-Sky Panorama',
          l: '', c: '사진 카드에 「CDS HiPS · <탐사 이름>」으로 표기' },
        { n: 'ESA (유럽우주국)', h: 'https://www.esa.int/',
          u: '자료관 사진 706장(로제타·유클리드·허블 공동 등). 카드에 ESA credit 표기',
          l: 'CC BY-SA 3.0 IGO 등 사진별 조건', c: '사진별 credit 그대로 표기' },
        { n: 'JAXA (일본우주항공연구개발기구)', h: 'https://www.jaxa.jp/',
          u: '자료관 사진 33장(하야부사 2 등). 카드에 JAXA credit 표기',
          l: '', c: '사진별 credit 그대로 표기' },
        { n: '한국항공우주연구원(KARI)', h: 'https://www.kari.re.kr/',
          u: '자료관 사진 — 누리호·다누리 등',
          l: 'KOGL 제1유형', c: '한국항공우주연구원 · KOGL Type 1' },
        { n: 'Wikimedia Commons', h: 'https://commons.wikimedia.org/',
          u: '자료관 사진 일부(원본 파일 페이지로 연결). 파일마다 저작자와 라이선스가 다릅니다',
          l: 'CC BY 2.0 · CC BY-SA 3.0/4.0 등 파일별', c: '파일별 저작자·라이선스를 카드에 표기' },
        { n: 'Flickr (GSFC 등 공개 계정)', h: 'https://www.flickr.com/photos/gsfc/',
          u: '자료관 설명문에 원본 Flickr 주소가 있는 사진',
          l: '사진별 조건', c: '카드 credit 표기' },
        { n: 'SpaceX 공개 사진', h: 'https://www.spacex.com/',
          u: '자료관의 팰컨 9·스타십 발사 사진(NASA 이미지 라이브러리에 공개된 것)',
          l: '', c: '카드 credit 표기' }
      ]
    },
    {
      id: 'map', ico: '🗺️', title: '지도 · 지역 · 관측 명소',
      note: '전국 시·도 17곳 · 명소 34곳 · 지역 좌표',
      items: [
        { n: 'Wikidata 행정구역', h: 'https://www.wikidata.org/',
          u: '시·도 → 시·군·구 좌표·인구(2026년 7월 1일 시행 기준). 전남광주통합특별시·인천 2군 9구 개편 반영',
          l: 'CC0' },
        { n: '통계청 2013 시·도 경계(단순화 공개본)', h: 'https://sgis.kostat.go.kr/',
          u: '전국 관측 지수 지도의 시·도 윤곽(울릉도 포함, 독도는 점으로 표시) — 지도 타일을 쓰지 않고 직접 그립니다',
          l: '' },
        { n: '관측 명소 34곳 공식 안내', h: '',
          u: '각 시설의 운영 시간·요금·예약 방식·주차·화장실 — 공식 홈페이지와 전화 안내로 확인(정보 최종 확인 2026-11-30)',
          l: '', c: '명소 카드마다 공식 안내 링크' },
        { n: '카카오맵', h: 'https://map.kakao.com/',
          u: '명소까지 길찾기 링크로만 연결합니다(지도 그림·타일을 가져오지 않음)',
          l: '' }
      ]
    },
    {
      id: 'news', ico: '📰', title: '뉴스 · 우주 소식',
      note: '우주 소식 화면 · 기사 상세 · 검증된 한국어 소식',
      items: [
        { n: 'Spaceflight News API v4', h: 'https://api.spaceflightnewsapi.net/v4/articles/',
          u: '기사 제목·요약·원문 링크·사진 주소를 받아 옵니다(15분 캐시)',
          l: '' },
        { n: '기사 원문 언론사', h: 'https://www.nasaspaceflight.com/',
          u: 'NASASpaceflight · SpaceNews · Ars Technica · European Spaceflight · Spaceflight Now 등 — 기사 저작권은 각 언론사에 있고, 이 사이트는 제목·짧은 요약·원문 링크만 보여 줍니다',
          l: '각 언론사 저작권' },
        { n: 'Google 번역', h: 'https://translate.google.com/',
          u: '영어 제목·요약을 한국어로 볼 때만 호출합니다. 결과는 기계 번역이라 화면에 「🌐 기계 번역」으로 표시합니다',
          l: '' },
        { n: '검증된 한국어 소식(오프라인 폴백)', h: '',
          u: 'KASI·IMO 등 공개 자료를 보고 이 사이트가 직접 정리한 글 — API가 막혔을 때 보여 줍니다',
          l: '' }
      ]
    },
    {
      id: 'sat', ico: '🛰️', title: '위성 · 우주기상',
      note: 'ISS·톈궁 통과 예보 · 태양활동',
      items: [
        { n: 'CelesTrak GP (TLE)', h: 'https://celestrak.org/',
          u: '인공위성 궤도요소(TLE) — /api/sat 프록시가 하루 한 번 새 값, 없으면 내장 스냅샷(2026-11-30)',
          l: '' },
        { n: 'satellite.js 5.0.0', h: 'https://github.com/shashwatak/satellite-js',
          u: 'SGP4 궤도 전파 — 위성의 지금 위치·앞뒤 6분 궤적·3일 통과 예보',
          l: 'MIT', c: '(c) 2013 Shashwat Kandadai and UCSC' },
        { n: 'Launch Library 2 (The Space Devs)', h: 'https://ll.thespacedevs.com/',
          u: 'SpaceX 발사 기록 집계 — 우주 쿠키의 발사 횟수 근거',
          l: '' },
        { n: 'NOAA 우주기상예측센터(SWPC)', h: 'https://services.swpc.noaa.gov/',
          u: '태양활동지수(흑점수·F10.7) 공개 자료 — 우주 쿠키의 태양 주기 설명 근거',
          l: '미국 정부 저작물' },
        { n: 'NASA SDO · EPIC(DSCOVR)', h: 'https://sdo.gsfc.nasa.gov/',
          u: '태양 전면 · 지구 전면 사진',
          l: 'NASA 공개 자료' }
      ]
    },
    {
      id: 'svc', ico: '⚙️', title: '서비스 · 플랫폼',
      note: '로그인·게시판·사진첩·AI 도우미·호스팅',
      items: [
        { n: 'Supabase', h: 'https://supabase.com/',
          u: '게시판·댓글·사진첩 저장, 계정 로그인, 비밀번호 재설정 메일(SMTP)',
          l: '' },
        { n: 'Vercel', h: 'https://vercel.com/',
          u: '사이트 호스팅과 서버 함수 세 개 — /api/gaia(가이아 조회) · /api/ask(AI 도우미) · /api/sat(TLE)',
          l: '' },
        { n: 'Pollinations AI', h: 'https://pollinations.ai/',
          u: 'AI 천문 도우미의 실제 답변 생성(무료·키 없음, 방문자 IP당 하루 15회)',
          l: '' },
        { n: 'Google Gemini API · OpenAI API', h: 'https://ai.google.dev/',
          u: '방문자가 마이페이지에 자기 키를 넣었을 때만 그 키로 호출합니다(키는 이 기기에만 저장)',
          l: '' },
        { n: 'Hugging Face', h: 'https://huggingface.co/datasets/lucasorange0302/byeolneoul-gaia',
          u: '이 사이트가 만든 Gaia 15등 타일 데이터셋 보관(외부 자료를 받아 오는 곳이 아닙니다)',
          l: '' }
      ]
    },
    {
      id: 'own', ico: '✍️', title: '패럴랙스가 직접 만든 것',
      note: '위 자료를 빼고 나면 화면의 나머지는 모두 이 프로젝트에서 만든 것입니다',
      items: [
        { n: '계산', h: '',
          u: '행성 위치(VSOP87 계열 근사) · 일출·일몰·박명·월출·월몰 · 달 위상 · 관측 지수(0~100) · 노출·화각·배율·한계등급 계산기',
          l: '' },
        { n: '글', h: '',
          u: '도감 135,772종의 한국어 설명·관측 난이도·찾는 방법, 학습관·용어사전 89개·퀴즈·관측 원리·초보자 가이드, 우주 쿠키 63개 문장, 뉴스 요약',
          l: '' },
        { n: '그림', h: '',
          u: '직접 그린 도해, 그림 파일이 없는 동양 성좌 267개의 문양(반짝임·고리·연꽃·구름·물결·매달린 패), 「오늘 밤 카드」(1080×1350), QR 격자(미리 계산해 내장)',
          l: '' },
        { n: '화면', h: '',
          u: 'UI·디자인·모션·레드라이트 모드. 외부 CSS·JS·폰트를 쓰지 않습니다(satellite.js 하나만 예외)',
          l: '' }
      ]
    }
  ];

  var CSS_ID = 'licStyle';
  var overlay = null;

  /* ---------------------------------------------------------------- 그리기 */
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function licHtml(l) {
    if (!l) return '';
    var href = LIC[l];
    var txt = '<span class="lic-tag">' + esc(l) + '</span>';
    return href ? '<a class="lic-tag lic-tag-l" href="' + href + '" target="_blank" rel="noopener noreferrer">' + esc(l) + ' ↗</a>' : txt;
  }
  function itemHtml(it) {
    var name = it.h
      ? '<a class="lic-n" href="' + esc(it.h) + '" target="_blank" rel="noopener noreferrer">' + esc(it.n) + ' ↗</a>'
      : '<span class="lic-n">' + esc(it.n) + '</span>';
    return '<li class="lic-item">' +
      '<p class="lic-line1">' + name + licHtml(it.l) + '</p>' +
      '<p class="lic-u">' + esc(it.u) + '</p>' +
      (it.c ? '<p class="lic-c">' + esc(it.c) + '</p>' : '') +
      '</li>';
  }
  function sectionHtml(s) {
    return '<section class="lic-sec" id="lic-' + s.id + '">' +
      '<h3 class="lic-h"><span aria-hidden="true">' + s.ico + '</span> ' + esc(s.title) +
      (s.note ? '<small>' + esc(s.note) + '</small>' : '') + '</h3>' +
      '<ul class="lic-list">' + s.items.map(itemHtml).join('') + '</ul>' +
      '</section>';
  }
  function tocHtml() {
    /* views.js 가 document 캐치 단계에서 a[href^="#"] 를 가로채므로(화면 이동),
       목차는 앵커가 아니라 버튼으로 둡니다 — 그래야 이 창의 클릭 처리가 살아 있습니다. */
    return '<nav class="lic-toc" aria-label="자료 갈래">' + DATA.map(function (s) {
      return '<button type="button" data-lic-jump="lic-' + s.id + '">' + s.ico + ' ' + esc(s.title) + '</button>';
    }).join('') + '</nav>';
  }

  function bodyHtml() {
    return '' +
      '<p class="lic-kicker">자료 출처 및 라이선스</p>' +
      '<h2 class="lic-title" id="licTitle">비상업적 학습·포트폴리오 프로젝트입니다</h2>' +
      '<p class="lic-lead">패럴랙스는 <b>비상업적 학습·포트폴리오 목적</b>으로 만드는 개인 프로젝트입니다. ' +
        '광고·구독·유료 판매가 없고, 어떤 외부 자료도 재판매하거나 유료로 제공하지 않습니다. ' +
        '아래는 화면이 실제로 쓰고 있는 외부 자료의 <b>전부</b>이며, 저작권은 각 원 제공자에게 있습니다. ' +
        '라이선스가 요구하는 출처 표기는 해당 화면(도감 하단 · 달력 「자료 출처와 오차」 · 사진 카드 · 자료관 카드 · 뉴스 원문 링크)에도 함께 적혀 있습니다.</p>' +
      tocHtml() +
      DATA.map(sectionHtml).join('') +
      '<section class="lic-sec lic-sec-note" id="lic-note">' +
      '<h3 class="lic-h"><span aria-hidden="true">📌</span> 함께 알아 두실 것<small>표기 원칙과 오차</small></h3>' +
      '<ul class="lic-list lic-list-txt">' +
      '<li>라이선스가 <b>출처 표시</b>를 요구하는 자료는 화면에 기관·저작자를 적습니다. CC BY-SA 자료(HYG·OpenNGC)에서 파생한 목록은 같은 조건(CC BY-SA)을 따릅니다.</li>' +
      '<li>Gaia 자료는 <b>CC BY-NC 3.0 IGO</b>라 <b>비상업적 이용</b>만 합니다. 상업적 이용 계획이 생기면 ESA의 사전 허가(data.licences@esa.int)가 필요합니다.</li>' +
      '<li>Stellarium 별자리 그림은 <b>Free Art License 1.3</b>입니다 — 원저작자(Johan Meuris / Stellarium Project)와 수정 사실(투명 PNG 변환·구면 재투영), 원본 위치를 이 창과 README에 적었습니다.</li>' +
      '<li>계산값(행성 위치·박명·관측 지수·Bortle)은 <b>근사·추정</b>입니다. 분 단위 정밀 계획에는 KASI 천문우주지식정보나 Stellarium을 함께 확인하세요.</li>' +
      '<li>사진·기사의 저작권은 원 기관·언론사에 있습니다. 권리자가 내려 달라고 하면 <b>바로 내립니다</b> — 아래 「사용자 피드백」으로 알려 주세요.</li>' +
      '</ul></section>' +
      '<p class="lic-foot">최종 확인 <b>' + CHECKED + '</b> · 근거: 이 사이트의 소스 코드와 README · 자료를 새로 쓰면 이 목록에 함께 적습니다.</p>' +
      '<div class="lic-actions">' +
        '<button class="btn btn-primary btn-sm" type="button" data-lic-feedback>💬 잘못된 표기 알려 주기</button>' +
        '<button class="btn btn-ghost btn-sm" type="button" data-lic-close>닫기</button>' +
      '</div>';
  }

  /* ---------------------------------------------------------------- 창 열기 */
  function build() {
    if (overlay) return overlay;
    overlay = document.createElement('div');
    overlay.className = 'lic';
    overlay.id = 'licOverlay';
    overlay.hidden = true;
    overlay.innerHTML =
      '<div class="lic-backdrop" data-lic-close></div>' +
      '<div class="lic-card" role="dialog" aria-modal="true" aria-labelledby="licTitle" tabindex="-1">' +
        '<button class="lic-x" type="button" data-lic-close aria-label="닫기">✕</button>' +
        '<div class="lic-body" id="licBody">' + bodyHtml() + '</div>' +
      '</div>';
    document.body.appendChild(overlay);
    overlay.addEventListener('click', function (e) {
      var t = e.target;
      if (t === overlay || (t.closest && t.closest('[data-lic-close]'))) { close(); return; }
      if (t.closest && t.closest('[data-lic-feedback]')) {
        close();
        if (window.Feedback) { try { window.Feedback.open({ from: 'licenses' }); } catch (e2) { window.Feedback.open(); } }
        return;
      }
      var jump = t.closest && t.closest('[data-lic-jump]');
      if (jump) {
        e.preventDefault();
        var el = document.getElementById(jump.getAttribute('data-lic-jump'));
        var card = overlay.querySelector('.lic-card');
        if (el && card) {
          /* scrollIntoView 는 뒤에 깔린 문서를 움직여 창이 그대로인 경우가 있어(실측),
             스크롤되는 카드의 위치를 직접 계산해 옮깁니다. */
          var top = el.getBoundingClientRect().top - card.getBoundingClientRect().top + card.scrollTop - 6;
          try { card.scrollTo({ top: top, behavior: 'smooth' }); }
          catch (e3) { card.scrollTop = top; }
        }
      }
    });
    return overlay;
  }

  var lastFocus = null;
  function open() {
    build();
    lastFocus = document.activeElement;
    overlay.hidden = false;
    document.body.classList.add('lic-lock');
    var card = overlay.querySelector('.lic-card');
    if (card) { card.scrollTop = 0; try { card.focus(); } catch (e) { /* ignore */ } }
    if (window.SkyHist) SkyHist.open('licGuide', close);
  }
  function close(fromHistory) {
    if (!overlay || overlay.hidden) {
      if (fromHistory === true && window.SkyHist) SkyHist.dismiss('licGuide');
      return;
    }
    overlay.hidden = true;
    document.body.classList.remove('lic-lock');
    if (fromHistory !== true && window.SkyHist) SkyHist.dismiss('licGuide');
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus(); } catch (e) { /* ignore */ } }
    lastFocus = null;
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && overlay && !overlay.hidden) close();
  });

  /* 어디서든: [data-lic-open] → 이 창, [data-share-open] → 더보기의 공유 버튼 */
  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    var sh = e.target.closest('[data-share-open]');
    if (sh) {
      e.preventDefault();
      var btn = document.querySelector('#moreMenu [data-open="share"]');
      if (btn) btn.click();
      return;
    }
    var lic = e.target.closest('[data-lic-open]');
    if (lic) {
      e.preventDefault();
      open();
    }
  });

  return {
    open: open, close: close, sections: DATA, licenses: LIC,
    html: bodyHtml, checked: CHECKED,
    isOpen: function () { return !!(overlay && !overlay.hidden); }
  };
})();
