/* =========================================================================
   news.js — 📰 우주·천문 뉴스 (2026-11-27)
   · Spaceflight News API v4 (CORS 허용 공개 API)로 최신 기사를 불러옵니다.
   · 오프라인·API 실패 시에도 바로 읽을 수 있는 '검증된 한국어 소식' 폴백을 둡니다.
   · 기사를 누르면 요약과 원문 링크가 담긴 상세 창이 열립니다.
   ========================================================================= */
(function () {
  'use strict';

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var API = 'https://api.spaceflightnewsapi.net/v4/articles/';
  var CACHE_KEY = 'ob.news.cache.v1';
  var TTL = 15 * 60 * 1000;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function fmtDate(iso) {
    if (!iso) return '';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso.slice(0, 10);
    var now = new Date();
    var diff = (now - d) / 1000;
    var kst = new Date(d.getTime() + 9 * 3600 * 1000);
    var y = kst.getUTCFullYear(), m = kst.getUTCMonth() + 1, day = kst.getUTCDate();
    var hh = kst.getUTCHours(), mm = String(kst.getUTCMinutes()).padStart(2, '0');
    /* v3.188 — 한 자리 달·날을 0으로 채우고, 시각 앞 마침표를 걷어 다른 화면(게시판·공지
       「2026.12.18」)과 같은 꼴로. 전에는 「2026.1.5. 07:42」·「2026.12.18. 07:42」였습니다. */
    var label = y + '.' + String(m).padStart(2, '0') + '.' + String(day).padStart(2, '0') + ' ' + String(hh).padStart(2, '0') + ':' + mm;
    if (diff < 3600) return Math.max(1, Math.round(diff / 60)) + '분 전 · ' + label;
    if (diff < 86400 * 2) return Math.round(diff / 3600) + '시간 전 · ' + label;
    return label;
  }

  /* ------------------------------------------------------------- 분류 */
  var ASTRO = ['telescope', 'astronom', 'james webb', 'jwst', 'hubble', 'nebula', 'galaxy', 'galaxies',
    'star', 'stellar', 'exoplanet', 'planet', 'asteroid', 'comet', 'eclipse', 'supernova', 'black hole',
    'cosmic', 'cosmos', 'milky way', 'apod', 'astro', 'observatory', 'sky', 'moon', 'mars', 'jupiter',
    'saturn', 'venus', 'mercury', 'neptune', 'uranus', 'solar system', 'dark matter', 'dark energy',
    'gravitational wave', 'pulsar', 'quasar', 'meteor', 'aurora', 'heliophysics', 'sun', 'solar wind',
    'spectrum', 'infrared', 'radio telescope', 'lunar', 'venus', 'pluto', 'kuiper', 'interstellar'];
  var SPACE = ['launch', 'rocket', 'falcon', 'starship', 'soyuz', 'ariane', 'long march', 'electron',
    'spacex', 'nasa', 'esa', 'jaxa', 'roscosmos', 'iss', 'space station', 'satellite', 'starlink',
    'crew', 'dragon', 'orion', 'sls', 'artemis', 'cargo', 'docking', 'mission', 'probe', 'lander',
    'rover', 'spaceflight', 'space force', 'faa', 'fcc', 'orbit', 'reentry', 'booster', 'payload',
    'astronaut', 'cosmonaut', 'blue origin', 'rocket lab', 'ula', 'firefly', 'isro', 'cnes', 'dlr'];

  function classify(a) {
    var text = ((a.title || '') + ' ' + (a.summary || '') + ' ' + (a.news_site || '')).toLowerCase();
    var astro = 0, space = 0;
    ASTRO.forEach(function (k) { if (text.indexOf(k) >= 0) astro += 1; });
    SPACE.forEach(function (k) { if (text.indexOf(k) >= 0) space += 1; });
    // NASA APOD 은 천문 사진 소식으로 봅니다.
    if (/apod/i.test(a.title || '')) astro += 3;
    return astro > space ? 'astro' : 'space';
  }

  var CAT_LABEL = { astro: '🔭 천문학·관측', space: '🚀 로켓·우주탐사' };

  /* ------------------------------------------------ 검증된 한국어 폴백 */
  var FALLBACK = [
    {
      date: '2026-12-31', cat: 'astro', site: 'arXiv (preprint) · NASA 로먼 · 제임스 웹',
      title: '로먼·제임스 웹 합동, 용골자리 성운 1만 459개 천체의 고유운동을 쟀다',
      ko: 'NASA 낸시 그레이스 로먼 우주망원경이 2026년 10월 23일 시운전 중 찍은 용골자리 성운(NGC 3324 「우주 절벽」과 원시성단 G286.21+0.17) 영상을, 2022·2024년 제임스 웹 NIRCam 영상과 Gaia DR4에 이어 붙여 10,459개 천체의 고유운동을 측정했습니다(arXiv:2612.50144, 2026-12-31 preprint, Astronomical Journal 투고). 우주 절벽의 중앙 오차는 4.4년 기준 0.56 mas/yr(거리 2.43 kpc에서 약 6.5 km/s)이고, 발표된 어린 별 후보 84개 중 60%가 NGC 3324와 함께 움직입니다. 주변 중성수소 껍질이 11 km/s로 퍼지는 듯한 바깥 흐름은 보이지 않았습니다.',
      url: 'https://arxiv.org/abs/2612.50144'
    },
    {
      date: '2026-12-31', cat: 'astro', site: 'NASA 제트추진연구소(JPL)',
      title: '2027년 1월 하늘 — 1월 3일 금성과 초승달, 사분의자리 유성우, 엔케 혜성',
      ko: 'NASA 「What’s Up: January 2027」. 1월 3일 해 뜨기 전 남동쪽에서 초승달 곁의 밝은 금성을 볼 수 있고, 그날 금성은 서방 최대이각(약 47°)에 듭니다. 1월 3~4일 밤 사분의자리 유성우가 극대를 맞으며 그믐달이 밤하늘을 대부분 어둡게 둡니다. 1월 22일에는 2027년 가장 가까운 보름달(수퍼문)이 뜨고, 1월 23~25일 저녁에는 해 진 뒤 서쪽 낮은 하늘에서 망원경으로 2P/엔케 혜성을 찾아볼 수 있습니다.',
      url: 'https://science.nasa.gov/solar-system/skywatching/skywatching-tips/whats-up-january-2027-skywatching-tips-from-nasa/'
    },
    {
      date: '2026-06-10', cat: 'astro', site: 'The Astrophysical Journal Letters · 텍사스대 오스틴',
      title: '제임스 웹 ‘작은 붉은 점(LRD)’, 초대질량 별을 품은 초기 구상성단일까',
      ko: '텍사스대 오스틴 Chisholm 등은 제임스 웹이 발견한 「작은 붉은 점」(LRD)을 구상성단이 태어나는 모습으로 보는 가설을 ApJL에 발표했습니다(10.3847/2041-8213/ae6dae, arXiv:2602.15935). 자외선은 아주 어린 별 무리가, 가시광은 짧게 사는 초대질량 별(>10⁴ M☉)이 낸다는 설명으로, LRD의 적색편이 분포와 수밀도(≈0.3 Mpc⁻³)가 국소 구상성단과 맞습니다. 다만 저자들은 「결정적 증거는 아직 없다」고 밝혔습니다.',
      url: 'https://doi.org/10.3847/2041-8213/ae6dae'
    },
    {
      date: '2026-11-23', cat: 'astro', site: 'NASA 제임스 웹 · ApJL',
      title: '제임스 웹, 카시오페이아 A 먼지 지도 — 별 내부 껍질이 폭발 직전 합쳐졌다',
      ko: 'NASA 제임스 웹 우주망원경이 중적외선 MIRI로 카시오페이아 A 초신성 잔해의 먼지 성분을 낱개 덩어리 단위로 지도로 만들었습니다. 아르곤이 밝은 역충격 껍질은 규소(SiO₂) 먼지, 네온이 밝은 일산화탄소(CO) 영역은 탄소 먼지, 그린 몬스터는 마그네슘 규산염(Mg₂SiO₄)이 지배합니다. 이 조성은 탄소–산소 껍질이 폭발 직전에 합쳐졌을 수 있다는 시나리오를 뒷받침합니다(2026-11-23, The Astrophysical Journal Letters).',
      url: 'https://science.nasa.gov/missions/webb/nasas-webb-shows-how-supernova-dust-chronicles-star-evolution/'
    },
    {
      date: '2026-12-31', cat: 'astro', site: 'Phys.org · arXiv (preprint)',
      title: '우주 새벽 z=4.05 거대 은하 RUBIES-166691, 고리에서 별을 만든다',
      ko: '제임스 웹 NIRCam·MIRI와 ALMA 관측을 분석한 preprint(arXiv:2612.30053)에 따르면 적색편이 4.05의 거대 은하 RUBIES-166691은 폭 약 15 kpc 고리 구조를 가집니다. 바깥 푸른 고리가 전체 별 생성의 약 46%, 안쪽 먼지 고리 약 44%를 맡고 중심핵은 질량의 약 35%지만 별 생성은 8%에 그칩니다. 약 23 kpc 옆 동반 은하와의 충돌 고리일 가능성이 제시됐으며, 아직 동료 심사 전입니다.',
      url: 'https://arxiv.org/abs/2612.30053'
    },
    {
      date: '2026-12-30', cat: 'space', site: 'Sky & Telescope',
      title: '2027년 우주 계획 — PLATO 4월 · COSI 8월 · 아르테미스 3 · MMX 화성 도착',
      ko: 'Sky & Telescope가 2026-12-30 정리한 2027년 주요 우주 임무입니다(각국 우주기관 발표 기준, 일정은 유동적). ESA PLATO(26대 카메라, 태양–지구 L2)가 4월, NASA COSI 감마선 망원경이 8월 발사를 앞두고, Artemis III는 2027년 중 지구 저궤도에서 착륙선 도킹 시험을 합니다. JAXA MMX는 8월 화성에 도착하고 NASA ESCAPADE는 9월 화성에 도착할 예정입니다.',
      url: 'https://skyandtelescope.org/astronomy-news/top-spaceflight-missions-to-watch-in-2027/'
    },
    {
      date: '2026-12-29', cat: 'astro', site: '한국천문연구원(KASI)',
      title: '국산 분광기 IGRINS-2, 초고온 외계행성 WASP-12 b의 산소 풍부한 대기 입증',
      ko: '한국천문연구원이 제미니 8.1m 망원경의 국산 적외선 고분산 분광기 IGRINS-2로 WASP-12 b 낮면 대기에서 수증기와 일산화탄소 신호를 구분했습니다. 산소 원자 100개당 탄소 원자가 약 72개로 산소가 더 많은 것으로 확인됐습니다(2026-12-29).',
      url: 'https://www.kasi.re.kr/kor/publication/post/newsMaterial/32528'
    },
    {
      date: '2026-12-28', cat: 'astro', site: '한국천문연구원(KASI)',
      title: '2027년 주목할 천문현상 — 1월 4일 새벽 사분의자리 유성우, ZHR 약 80',
      ko: '한국천문연구원이 2027년 주요 천문현상을 발표했습니다. 사분의자리 유성우 극대는 1월 4일 12시 25분(한국 시각)이고, 그믐달이 새벽 4시 48분에 뜨기 전인 1월 4일 새벽이 관측 최적기입니다. 2027년 가장 큰 보름달은 1월 22일입니다.',
      url: 'https://www.kasi.re.kr/kor/publication/post/newsMaterial/32526'
    },
    {
      date: '2026-12-28', cat: 'astro', site: '한국천문연구원(KASI)',
      title: '2027년 새해 첫 해 — 독도 07:26, 울산 간절곶·방어진 07:31',
      ko: '한국천문연구원은 2027년 1월 1일 일출시각을 발표했습니다. 독도에서 07:26에 가장 먼저 해가 뜨고, 울산 간절곶과 방어진이 07:31입니다. 2026년 마지막 해는 신안 가거도에서 17:40에 집니다.',
      url: 'https://www.kasi.re.kr/kor/publication/post/newsMaterial/32527'
    },
    {
      date: '2026-11-18', cat: 'space', site: 'NASA 보이저 미션',
      title: '보이저 1호, 인류 물체로 처음 ‘1광일’ 거리를 넘었다',
      ko: '1977년 발사된 보이저 1호가 2026년 11월 18일 지구에서 빛이 하루 동안 가는 거리(약 259억km)를 넘어섰습니다. 49년 넘는 비행 끝의 기록입니다.',
      url: 'https://science.nasa.gov/mission/voyager/'
    },
    {
      date: '2026-11-27', cat: 'astro', site: 'NASA APOD',
      title: '오늘의 천문사진 — The Moon Watchers',
      ko: 'NASA의 오늘의 천문사진(APOD) 2026년 11월 27일 자는 달을 지켜보는 장면을 담았습니다. APOD는 1995년부터 매일 천문 사진과 해설을 올리고 있습니다.',
      url: 'https://science.nasa.gov/apod/'
    },
    {
      date: '2026-11-26', cat: 'space', site: 'NASASpaceflight · SpaceNews',
      title: 'FCC, SpaceX의 ‘스타마인드’ 데이터센터 위성 최대 100만기 배치 승인',
      ko: '미국 연방통신위원회(FCC)가 SpaceX가 2040년까지 최대 100만기의 ‘스타마인드’ AI 데이터센터 위성을 배치하도록 승인했습니다. 대규모 위성 군집 시대의 규제 기준이 될 전망입니다.',
      url: 'https://www.nasaspaceflight.com/'
    },
    {
      date: '2026-11-26', cat: 'space', site: 'European Spaceflight',
      title: '탈레스 알레니아 스페이스, 화물 귀환 전담 법인 설립',
      ko: '탈레스 알레니아 스페이스가 우주 화물의 지구 귀환 서비스를 전담하는 회사를 세웁니다. 우주정거장 이후의 상업 화물 수송 시장을 겨냥한 움직임입니다.',
      url: 'https://europeanspaceflight.com/'
    },
    {
      date: '2026-11-26', cat: 'astro', site: 'NASA/IPAC 외계행성 아카이브',
      title: '확정된 외계행성 6,473개 — 30년 만의 기록',
      ko: 'NASA/IPAC 외계행성 아카이브의 확정 행성 수는 2026년 11월 26일 기준 6,473개입니다. 1995년 첫 외계행성 확인 이후 30여 년 만에 6,000개를 넘어섰습니다.',
      url: 'https://exoplanetarchive.ipac.caltech.edu/'
    },
    {
      date: '2026-11-13', cat: 'space', site: 'SpaceX',
      title: '스타십 15차 시험비행 성공',
      ko: '스타십이 2026년 11월 13일 15번째 시험비행을 성공으로 마쳤습니다. 세계에서 가장 큰 로켓을 반복 재사용하는 시험이 이어지고 있습니다.',
      url: 'https://www.spacex.com/'
    },
    {
      date: '2026-11-26', cat: 'astro', site: 'NASA APOD',
      title: '오늘의 천문사진 — Eye in the Sky: The Milky Way over Lençóis',
      ko: '브라질 렌소이스의 밤하늘을 가로지르는 은하수를 담은 사진입니다. 은하수는 우리은하를 안쪽에서 바라본 모습입니다.',
      url: 'https://science.nasa.gov/apod/'
    },
    {
      date: '2026-10-01', cat: 'space', site: 'NASA',
      title: '크루-13, 팰컨 9으로 ISS로 향하다',
      ko: 'NASA 크루-13 임무가 2026년 10월 1일 팰컨 9과 크루 드래곤으로 발사되었습니다. 국제우주정거장(ISS) 장기 체류 임무입니다.',
      url: 'https://www.nasa.gov/spacex/'
    },
    {
      date: '2026-11-26', cat: 'astro', site: 'IMO 국제유성기구',
      title: '2026년 유성우 — 페르세우스·쌍둥이자리 극대는 달 없는 밤',
      ko: 'IMO 2026 유성우 달력에 따르면 페르세우스자리(8월 12일)와 쌍둥이자리(12월 14일) 유성우 극대는 달빛 방해가 없는 밤입니다. 사분의자리 유성우는 보름달과 겹칩니다.',
      url: 'https://www.imo.net/files/meteor-shower/cal2026.pdf'
    },
    {
      date: '2026-11-26', cat: 'space', site: 'NASA 파커 태양탐사선',
      title: '파커 태양탐사선, 태양 표면 620만 km까지 접근',
      ko: '파커 태양탐사선은 7년 동안 태양 주위를 24바퀴 돌며 가장 가까울 때 태양 표면에서 약 620만 km까지 접근합니다. 어떤 우주선보다 가까운 거리입니다.',
      url: 'https://science.nasa.gov/mission/parker-solar-probe/'
    },
    {
      date: '2026-11-26', cat: 'space', site: 'NASA 아르테미스',
      title: '아르테미스 II — 사람이 다시 달로',
      ko: 'NASA 아르테미스 프로그램은 우주비행사를 달에 보내는 계획입니다. 아르테미스 I(2022)은 무인으로 달 궤도를 돌았고, 아르테미스 II는 우주비행사가 달 궤도를 도는 임무입니다.',
      url: 'https://science.nasa.gov/mission/artemis/'
    },
    {
      date: '2026-11-26', cat: 'astro', site: '한국천문연구원(KASI)',
      title: 'KASI 천문우주지식정보 — 매일의 천문현상',
      ko: '한국천문연구원은 음양력, 일출·일몰, 월별 천문현상, 관측 정보를 공개합니다. 이 사이트의 박명·달 위상 계산도 KASI 값과 맞춰 검증했습니다.',
      url: 'https://astro.kasi.re.kr/'
    }
  ];

  /* ------------------------------------------------------------- 상태 */
  var N = { items: [], cat: '', fallback: false, loaded: false, error: '', offset: 0, detail: null,
    loading: false, refreshFail: false, gen: 0 };   /* v3.255 — 새로고침 진행·실패 안내 · 늦은 응답 구분 */

  function getCache() {
    try {
      var raw = sessionStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      var d = JSON.parse(raw);
      if (!d || !d.at || !d.items) return null;
      if (Date.now() - d.at > TTL) return null;
      return d;
    } catch (e) { return null; }
  }
  function setCache(items) {
    try { sessionStorage.setItem(CACHE_KEY, JSON.stringify({ at: Date.now(), items: items })); } catch (e) { }
  }

  function goodImage(u) {
    if (!u) return '';
    if (/\.(png|svg|gif)(\?|$)/i.test(u)) return '';      // 로고·아이콘은 카드 사진으로 쓰지 않습니다
    if (/logo/i.test(u)) return '';
    return u;
  }

  /* --------------------------------------------- 본문 정리 (v3.153) */
  /* 바깥 뉴스 API의 요약에는 그 사이트의 메뉴·안내문이 함께 실려 옵니다.
     NASA APOD 은 「APOD Science APOD APOD: 2026 December 13 –… Today’s APOD Archive
     Submissions Index Search Calendar RSS Education About Discuss  APOD Astronomy Picture of the
     Day Discover the cosmos! Each day a different image …Geminiid Meteors over […]」처럼
     내비게이션과 소개문이 본문 앞뒤에 붙고, 기사 끝에는 「The post … appeared first on …」이
     따라붙습니다. 카드와 상세 창에는 그런 안내문을 빼고 읽을 내용만 남깁니다. */
  var NAV_WORD = { apod: 1, science: 1, archive: 1, submissions: 1, index: 1, search: 1,
    calendar: 1, rss: 1, education: 1, about: 1, discuss: 1, today: 1 };
  var APOD_BOILER = /Discover the cosmos!\s*Each day a different image or photograph of our fascinating universe is featured, along with a brief explanation written by a professional astronomer\.?/i;
  var POST_FIRST = /\s*(?:…|\.\.\.)?\s*The post .{0,240}? appeared first on .{1,120}\.\s*$/i;
  var MONTHS = { january: 1, february: 2, march: 3, april: 4, may: 5, june: 6,
    july: 7, august: 8, september: 9, october: 10, november: 11, december: 12 };

  function isApod(a) {
    return /^APOD\b/i.test(a.title || '') || /Today['’]s APOD/i.test(a.summary || '');
  }

  /* NASA 학습 자료(항공학 입문 시리즈)는 기사가 아니라 교재 쪽입니다 — 뉴스 목록에서 뺍니다.
     주소가 「/aeronautics/aeronautics-stem/」인 페이지와 「BEGINNER'S GUIDE …」로 시작하는 요약. */
  function isNonNews(a) {
    if (/\/aeronautics\/aeronautics-stem\//i.test(a.url || '')) return true;
    var s = String(a.summary || '').replace(/^\s+/, '');
    return /^BEGINNER['’]S GUIDE/i.test(s);
  }

  function cleanSummary(raw) {
    var s = String(raw == null ? '' : raw).replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim();
    if (!s) return '';
    s = s.replace(POST_FIRST, '').trim();
    /* 메뉴 띠는 APOD 요약에만 붙습니다 — 일반 기사의 첫 낱말을 떼지 않도록 그때만 걷어 냅니다. */
    if (/Today['’]s APOD|^APOD\b/i.test(raw || '')) {
      for (var guard = 0; guard < 26; guard++) {
        var before = s;
        s = s.replace(/^(?:…|\.\.\.|–|—|−|-|:|\||,)\s*/, '');                       /* 남은 구분 기호 */
        s = s.replace(/^\d{4}\s+[A-Za-z]+\s+\d{1,2}\s*(?:[–—−-]\s*)?/, '');        /* 「2026 December 13 –」 제목 되풀이 */
        s = s.replace(/^Astronomy Picture of the Day\s*/i, '');
        var m = s.match(/^([A-Za-z][A-Za-z’'.:]*)\s+([\s\S]*)$/);
        if (m) {
          var w = m[1].replace(/[’']s$/i, '').replace(/[.:’']+$/, '').toLowerCase();
          if (NAV_WORD[w]) s = m[2];
        }
        if (s === before) break;
      }
      s = s.replace(APOD_BOILER, ' ');
    }
    s = s.replace(/\s*\[…\]\s*/g, ' … ');      /* 잘린 자리는 「[…]」 대신 말줄임표로 */
    s = s.replace(/\s+([.,])\s*$/, '$1');
    return s.replace(/\s+/g, ' ').trim();
  }

  /* APOD 요약은 사진 이름만 남아 설명이 없습니다 — 날짜를 붙인 안내 한 줄로 바꿉니다. */
  function apodLine(a) {
    var m = String(a.title || '').match(/^APOD:\s*(\d{4})\s+([A-Za-z]+)\s+(\d{1,2})/);
    var when = (m && MONTHS[m[2].toLowerCase()]) ? (' ' + m[1] + '년 ' + MONTHS[m[2].toLowerCase()] + '월 ' + (+m[3]) + '일') : '';
    return 'NASA 오늘의 천문사진' + when + ' — 사진과 전문가 해설은 원문에서 볼 수 있습니다.';
  }

  function normalize(a) {
    var apod = isApod(a);
    var body = cleanSummary(a.summary);
    var out = {
      id: a.id, title: a.title || '', summary: body, url: a.url || '',
      image: goodImage(a.image_url), site: a.news_site || '', date: a.published_at || '',
      cat: classify(a)
    };
    if (apod) {
      out.apod = true;
      if (body.length < 60) { out.summary = ''; out.sumKo = apodLine(a); }
    }
    return out;
  }

  /* ------------------------------------------------ 받아 오기 (v3.153) */
  /* 한 곳(Spaceflight News 통합 목록)이 NASA 학습 자료 같은 비(非)기사 페이지로 덮이면
     기사를 내는 곳에서 더 받아 와 합칩니다 — 목록이 교재로 채워지지 않게. */
  var SUPP_SOURCES = ['SpaceNews', 'Arstechnica', 'NASASpaceflight', 'Spaceflight Now', 'European Spaceflight'];
  var SUPP_LIMIT = 12;
  var MAIN_MAX = 30;
  var LIST_MAX = 30;
  var KEEP_MIN = 18;      /* 이보다 적으면 출처별로 더 받아 옵니다 */
  var MAIN_TIMEOUT = 8000;
  var SUPP_TIMEOUT = 4500;
  var SUPP_DEADLINE = 12000;   /* 보충 받기는 12초에서 끊습니다(느린 곳 하나가 화면을 붙잡지 않게) */

  function pull(url, timeoutMs) {
    var ctrl = null;
    var opts = { headers: { Accept: 'application/json' } };
    var t = null;
    if (window.AbortController) {
      ctrl = new AbortController();
      opts.signal = ctrl.signal;
      t = setTimeout(function () { try { ctrl.abort(); } catch (e) { } }, timeoutMs || MAIN_TIMEOUT);
    }
    return fetch(url, opts).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (d) {
      if (t) clearTimeout(t);
      return (d && d.results) || [];
    }).catch(function (e) {
      if (t) clearTimeout(t);
      throw e;
    });
  }

  /* 여러 쪽을 id·주소로 겹침 없이 합치고 최신순으로 */
  function mergePages(pages) {
    var seen = {}, out = [];
    pages.forEach(function (arr) {
      (arr || []).forEach(function (a) {
        if (!a || !a.title || isNonNews(a)) return;
        var k = a.id != null ? 'i' + a.id : 'u' + (a.url || a.title);
        if (seen[k]) return;
        seen[k] = 1;
        out.push(a);
      });
    });
    out.sort(function (x, y) {
      return String(y.published_at || '').localeCompare(String(x.published_at || ''));
    });
    return out;
  }

  function fetchNews(force) {
    if (!force) {
      var c = getCache();
      if (c) { N.items = c.items; N.loaded = true; N.fallback = false; render(); return; }
    }
    var gen = ++N.gen;                                  /* v3.255 — 늦게 온 옛 응답이 새 결과를 덮지 않게 */
    var keep = N.items.length > 0 && !N.fallback;       /* 보던 목록이 있으면 새로고침 실패 시 지우지 않습니다 */
    N.error = ''; N.refreshFail = false; N.loading = true;
    render();
    var fails = [];
    var got = false;
    var safe = function (u, ms) {
      return pull(u, ms).catch(function (e) { fails.push(e); return []; });
    };
    var show = function (raw, saveCache) {
      if (gen !== N.gen) return;
      var items = raw.slice(0, LIST_MAX).map(normalize).filter(function (x) { return x.title; });
      if (!items.length) return;
      got = true;
      N.items = items;
      N.loaded = true;
      N.fallback = false;
      if (saveCache) setCache(items);   /* 덜어 낸 목록은 담지 않습니다(다음에 다시 채움) */
      render();
    };
    safe(API + '?limit=' + MAIN_MAX, MAIN_TIMEOUT).then(function (main) {
      if (gen !== N.gen) return null;
      var kept = mergePages([main]);
      /* 받은 게 있으면 먼저 보여 주고(기다리지 않음), 모자랄 때만 한 곳씩 더 받아 합칩니다.
         한꺼번에 여러 곳에 물으면 느린 곳 하나에 걸려 목록이 비어 보이기 쉬워, 차례로 받습니다. */
      if (kept.length) show(kept, kept.length >= KEEP_MIN);
      if (kept.length >= KEEP_MIN) return null;
      var pages = [main];
      var t0 = Date.now();
      var step = function (i) {
        if (gen !== N.gen) return null;
        if (i >= SUPP_SOURCES.length || Date.now() - t0 > SUPP_DEADLINE) {
          show(mergePages(pages), true);
          return null;
        }
        return safe(API + '?limit=' + SUPP_LIMIT + '&news_site=' + encodeURIComponent(SUPP_SOURCES[i]), SUPP_TIMEOUT).then(function (arr) {
          if (gen !== N.gen) return null;
          pages.push(arr);
          var all = mergePages(pages);
          if (all.length > kept.length) { kept = all; show(all, false); }
          return step(i + 1);
        });
      };
      return step(0);
    }).then(function () {
      if (gen !== N.gen) return;
      if (!got) {
        throw new Error(fails.length && fails[0] && fails[0].message ? fails[0].message : '빈 목록');
      }
      N.loading = false;
      render();                          /* 버튼을 「↻ 새로고침」으로 되돌립니다 */
    }).catch(function (err) {
      if (gen !== N.gen) return;
      N.loading = false;
      N.loaded = true;
      N.error = (err && err.name === 'AbortError') ? '시간 초과' : (err && err.message ? err.message : '연결 실패');
      if (keep) {
        /* v3.255 — 새로고침이 실패해도 보던 목록은 그대로 두고, 실패 사실을 알려 줍니다. */
        N.refreshFail = true;
        render();
        if (window.OneulBam && window.OneulBam.toast) window.OneulBam.toast('새 소식을 받아오지 못했습니다. 지금 목록을 그대로 보여 드립니다.');
        return;
      }
      N.fallback = true;
      N.items = FALLBACK.map(function (f, i) {
        return { id: 'fb-' + i, title: f.title, summary: f.ko, url: f.url, image: '',
          site: f.site, date: f.date + 'T00:00:00Z', cat: f.cat, ko: true };
      });
      render();
    });
  }

  /* ------------------------------------------------------------- 번역 */
  /* Google 번역의 무료 공개 엔드포인트(키 없이 쓰는 경로)로 제목·요약을 한국어로 바꿉니다.
     · 기사 객체에 번역 결과를 붙여 두어, 분류 칩을 눌러 다시 그려도 번역이 유지됩니다.
     · 네트워크·CORS·한도 문제로 실패하면 Google 번역 페이지를 새 창으로 열게 안내합니다. */
  var TR_API = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=ko&dt=t&q=';

  function hasHangul(s) { return /[가-힣]/.test(String(s || '')); }
  function needsTranslation(a) {
    if (!a || a.ko) return false;                 // 이미 한국어로 정리한 소식
    var t = a.title || '';
    return !(hasHangul(t) && hasHangul(a.summary || ''));
  }

  function gtranslate(text) {
    var q = String(text || '').replace(/\s+/g, ' ').trim();
    if (!q) return Promise.resolve('');
    return fetch(TR_API + encodeURIComponent(q.slice(0, 1800)), { mode: 'cors' })
      .then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      })
      .then(function (d) {
        var out = '';
        var seg = (d && d[0]) || [];
        for (var i = 0; i < seg.length; i++) if (seg[i] && seg[i][0]) out += seg[i][0];
        out = out.trim();
        if (!out || !hasHangul(out)) throw new Error('빈 번역');
        return out;
      });
  }

  function translateUrl(a) {
    return 'https://translate.google.com/translate?sl=en&tl=ko&u=' + encodeURIComponent(a.url || '');
  }

  function translateCard(a, after) {
    if (!a) return;
    var done = function () { render(); if (after) after(); };
    if (a.koTitle) {            // 이미 번역됨 → 원문/번역 토글
      a.showKo = a.showKo === false;
      done();
      return;
    }
    if (a.trBusy) return;
    a.trBusy = true;
    a.trFail = false;
    done();
    Promise.all([
      gtranslate(a.title),
      a.summary ? gtranslate(a.summary) : Promise.resolve('')
    ]).then(function (res) {
      a.trBusy = false;
      a.koTitle = res[0] || a.title;
      a.koSum = res[1] || '';
      a.showKo = true;
      done();
    }).catch(function () {
      a.trBusy = false;
      a.trFail = true;
      done();
      var w = null;
      try { w = window.open(translateUrl(a), '_blank', 'noopener'); } catch (e) { w = null; }
      // 팝업이 막혔으면 카드에 '새 창에서 번역' 링크가 남습니다(render 가 그려 줍니다).
      void w;
    });
  }

  function trButtonHtml(a, i) {
    if (!needsTranslation(a)) return '';
    if (a.koTitle) {
      return '<button class="nc-tr" type="button" data-news-tr="' + i + '" aria-pressed="' + (a.showKo !== false) + '">' +
        (a.showKo !== false ? '🌐 원문 보기' : '🌐 한국어로 보기') + '</button>';
    }
    if (a.trFail) {
      return '<a class="nc-tr nc-tr-link" href="' + esc(translateUrl(a)) + '" target="_blank" rel="noopener noreferrer">🌐 새 창에서 번역 ↗</a>';
    }
    return '<button class="nc-tr" type="button" data-news-tr="' + i + '"' + (a.trBusy ? ' disabled' : '') + '>' +
      (a.trBusy ? '번역 중…' : '🌐 번역') + '</button>';
  }

  function listFor() {
    var list = N.items;
    if (N.cat) list = list.filter(function (x) { return x.cat === N.cat; });
    return list;
  }

  function render() {
    var app = $('#newsApp');
    if (!app) return;
    var grid = $('#newsGrid');
    var status = $('#newsStatus');
    if (!grid) return;

    /* v3.255 — 새로 받아오는 동안 버튼에 진행을 보여 주고 잠시 막습니다 */
    var rb = $('#newsRefresh');
    if (rb) {
      /* v3.259 — 새로고침을 누른 버튼은 불러오는 동안 disabled 가 되며 초점이 BODY 로 떨어졌습니다.
         다 받으면 같은 버튼으로 초점을 되돌립니다(사용자가 다른 곳으로 옮겼으면 건드리지 않음). */
      var hadRb = document.activeElement === rb;
      if (hadRb && N.loading) N.rbFocus = true;
      rb.disabled = !!N.loading;
      rb.textContent = N.loading ? '불러오는 중…' : '↻ 새로고침';
      if (N.rbFocus && !N.loading) {
        N.rbFocus = false;
        var aeRb = document.activeElement;
        if (!aeRb || aeRb === document.body) { try { rb.focus({ preventScroll: true }); } catch (e0) { } }
      }
    }

    if (status) {
      if (!N.loaded) {
        status.className = 'news-status';
        status.innerHTML = '<span class="dot"></span>최신 소식을 불러오는 중…';
      } else if (N.fallback) {
        status.className = 'news-status is-fallback';
        status.innerHTML = '<span class="dot"></span>지금은 새 소식을 받아오지 못해 <b>확인된 한국어 소식</b>을 보여 드립니다';
      } else if (N.refreshFail) {
        status.className = 'news-status is-fallback';
        status.innerHTML = '<span class="dot"></span>새 소식을 받아오지 못했습니다 — 지금 목록을 그대로 보여 드립니다';
      } else {
        status.className = 'news-status';
        status.innerHTML = '<span class="dot"></span>Spaceflight News · ' + N.items.length + '건 · 최신순 (한국 시간)';
      }
    }

    var list = listFor();
    if (!N.loaded) {
      grid.innerHTML = '<p class="news-status">불러오는 중…</p>';
      return;
    }
    if (!list.length) {
      grid.innerHTML = '<p class="news-status">이 분류의 기사가 없습니다. 다른 분류를 골라 보세요.</p>';
      return;
    }
    grid.innerHTML = list.map(function (a, i) {
      var img = a.image
        ? '<img class="nc-img" src="' + esc(a.image) + '" alt="" loading="lazy" decoding="async" onerror="this.style.display=\'none\'">'
        : '';
      var ko = !!a.koTitle && a.showKo !== false;    // 지금 한국어 번역을 보여 주는 중
      var title = ko ? a.koTitle : a.title;
      var sum = ko ? (a.koSum || a.summary || a.sumKo) : (a.summary || a.sumKo);
      /* v3.235 — 영어 원문에는 lang="en" — 화면 읽기가 한국어 규칙으로 읽지 않게 */
      var tLang = hasHangul(title) ? '' : ' lang="en"';
      var sLang = (sum && !hasHangul(sum)) ? ' lang="en"' : '';
      var badge = a.ko ? '<span class="nc-ko">한국어 요약</span>'
        : (ko ? '<span class="nc-ko nc-ko-mt">🌐 기계 번역</span>' : '');
      /* v3.238 — 제목을 진짜 <button class="nc-open-btn">으로 두고 ::after 로 카드 전체를 덮습니다.
         카드가 role=button 이면 안쪽 「🌐 번역」 버튼이 중첩 조작 요소(axe nested-interactive)가 됩니다. */
      return '<div class="news-card" data-news="' + i + '" aria-label="' + esc(title) + ' 상세 보기">' +
        img +
        '<span class="nc-body">' +
        '<span class="nc-meta"><span class="nc-cat">' + (CAT_LABEL[a.cat] || '') + '</span>' +
        '<span>' + esc(a.site) + '</span><span>' + esc(fmtDate(a.date)) + '</span></span>' +
        '<button class="nc-title nc-open-btn" type="button"' + tLang + '>' + esc(title) + '</button>' +
        badge +
        (sum ? '<span class="nc-sum"' + sLang + '>' + esc(sum) + '</span>' : '') +
        '</span>' +
        '<span class="nc-actions">' + trButtonHtml(a, i) +
        '<span class="nc-open">자세히 ›</span></span>' +
        '</div>';
    }).join('');
    /* v3.259 — 「🌐 번역」을 누르면 render() 가 목록을 다시 그려 초점이 BODY 로 떨어졌습니다.
       같은 기사로 초점을 이어 줍니다(번역 중이면 제목 → 끝나면 새 번역 버튼). */
    if (N.trFocus != null) {
      var tCard = grid.querySelector('[data-news="' + N.trFocus + '"]');
      if (tCard) {
        var tBtn = tCard.querySelector('.nc-tr');
        var tTgt = (tBtn && !tBtn.disabled) ? tBtn : tCard.querySelector('.nc-open-btn');
        if (tTgt && tTgt.focus) {
          try { tTgt.focus({ preventScroll: true }); } catch (e0) { try { tTgt.focus(); } catch (e1) { } }
        }
        if (tBtn && !tBtn.disabled) N.trFocus = null;
      } else {
        N.trFocus = null;
      }
    }
    grid.querySelectorAll('.news-card').forEach(function (b) {
      b.addEventListener('click', function (ev) {
        var tr = ev.target && ev.target.closest ? ev.target.closest('[data-news-tr]') : null;
        if (tr) {
          ev.preventDefault(); ev.stopPropagation();
          var tIdx = +tr.getAttribute('data-news-tr');
          N.trFocus = tIdx;
          translateCard(list[tIdx]);
          return;
        }
        if (ev.target && ev.target.closest && ev.target.closest('a')) return;   // 번역 실패 링크는 그대로 엽니다
        var idx = +b.getAttribute('data-news');
        openDetail(list[idx]);
      });
      b.addEventListener('keydown', function (ev) {
        if (ev.key !== 'Enter' && ev.key !== ' ' && ev.key !== 'Spacebar') return;
        if (ev.target !== b) return;      // 안쪽 번역·열기 버튼은 자기 키 입력을 씁니다(v3.238)
        ev.preventDefault();
        openDetail(list[+b.getAttribute('data-news')]);
      });
    });
  }

  /* v3.127 — 상세 창에서도 바로 번역/원문을 오갈 수 있게(전에는 목록 카드에서만 됐습니다). */
  function detailTransBtn(a) {
    if (!needsTranslation(a)) return '';
    if (a.koTitle) {
      return '<button class="btn btn-ghost btn-sm" type="button" data-news-dtr="1">' +
        (a.showKo !== false ? '🌐 원문 보기' : '🌐 한국어로 보기') + '</button>';
    }
    if (a.trFail) {
      return '<a class="btn btn-ghost btn-sm" href="' + esc(translateUrl(a)) + '" target="_blank" rel="noopener noreferrer">🌐 새 창에서 번역 ↗</a>';
    }
    return '<button class="btn btn-ghost btn-sm" type="button" data-news-dtr="1"' + (a.trBusy ? ' disabled' : '') + '>' +
      (a.trBusy ? '번역 중…' : '🌐 번역') + '</button>';
  }
  /* 같은 곳(Spaceflight News · NASA · ESA …)의 다른 소식 3건 — 창을 닫고 목록을 다시 뒤지지 않게 */
  function relatedHtml(a) {
    var rel = [], i;
    for (i = 0; i < N.items.length && rel.length < 3; i++) {
      var x = N.items[i];
      if (x === a || x.site !== a.site || !x.title) continue;
      rel.push(x);
    }
    if (!rel.length) return '';
    return '<div class="nd-rel"><p class="nd-rel-head">' + esc(a.site) + '의 다른 소식</p>' +
      rel.map(function (x) {
        var idx = N.items.indexOf(x);
        var rt = x.koTitle && x.showKo !== false ? x.koTitle : x.title;
        return '<button class="nd-rel-item" type="button" data-news-rel="' + idx + '">' +
          '<span' + (hasHangul(rt) ? '' : ' lang="en"') + '>' + esc(rt) + '</span>' +
          '<small>' + esc(fmtDate(x.date)) + '</small></button>';
      }).join('') + '</div>';
  }

  var detailPrev = null;      /* v3.204 — 뉴스 상세를 닫으면 연 기사 카드로 초점을 되돌립니다 */
  function openDetail(a) {
    if (!a) return;
    var m = $('#newsModal');
    if (!m) return;
    if (m.hidden) detailPrev = (window.SkyDialog ? SkyDialog.remember() : document.activeElement);
    m.hidden = false;
    document.body.classList.add('space-lock');
    N.detail = a;
    var ko = !!a.koTitle && a.showKo !== false;
    var dTitle = ko ? a.koTitle : a.title;
    var dSum = ko ? (a.koSum || a.summary || a.sumKo || '이 기사에는 요약이 없습니다. 원문에서 확인해 주세요.')
      : (a.summary || a.sumKo || '이 기사에는 요약이 없습니다. 원문에서 확인해 주세요.');
    $('#newsModalBody').innerHTML =
      '<p class="nd-meta"><span class="nc-cat">' + (CAT_LABEL[a.cat] || '') + '</span>' +
      '<span>' + esc(a.site) + '</span><span>' + esc(fmtDate(a.date)) + '</span></p>' +
      '<h3 id="newsModalTitle"' + (hasHangul(dTitle) ? '' : ' lang="en"') + '>' + esc(dTitle) + '</h3>' +
      '<p class="nd-sum"' + (hasHangul(dSum) ? '' : ' lang="en"') + '>' + esc(dSum) + '</p>' +
      (a.sumKo ? '<p class="nd-note">오늘의 천문사진(APOD) 안내는 NASA APOD 페이지를 바탕으로 이 사이트에서 정리했습니다.</p>'
        : a.ko ? '<p class="nd-note">한국어 요약은 공식 자료를 바탕으로 이 사이트에서 정리한 것입니다.</p>'
        : ko ? '<p class="nd-note">제목·요약의 한국어는 Google 번역의 기계 번역입니다. 정확한 내용은 원문에서 확인하세요.</p>'
          : '<p class="nd-note">요약은 Spaceflight News가 제공한 원문 요약(영어)입니다. 자세한 내용은 원문에서 확인하세요.</p>') +
      '<div class="nd-links"><a class="btn btn-primary btn-sm" href="' + esc(a.url) + '" target="_blank" rel="noopener noreferrer">원문 열기 ↗</a>' +
      detailTransBtn(a) +
      '<button class="btn btn-ghost btn-sm" type="button" data-news-close="1">닫기</button></div>' +
      relatedHtml(a);
    if (window.SkyHist) SkyHist.open('newsModal', closeDetail);   /* v3.88 — 뒤로 가기로 닫힘 */
    var c = $('.modal-close', m);
    if (c) c.focus();
  }

  function closeDetail(fromHistory) {
    var m = $('#newsModal');
    if (!m) return;
    var wasOpen = !m.hidden;
    var opener = detailPrev;
    detailPrev = null;
    m.hidden = true;
    document.body.classList.remove('space-lock');
    if (wasOpen && fromHistory !== true && opener) {
      if (window.SkyDialog) SkyDialog.restore(opener);
      else if (opener.focus) { try { opener.focus({ preventScroll: true }); } catch (e) { /* ignore */ } }
    }
    if (fromHistory !== true && window.SkyHist) SkyHist.dismiss('newsModal');
  }

  function init() {
    var app = $('#newsApp');
    if (!app) return;
    app.innerHTML =
      '<div class="news-head">' +
      '  <div class="chip-row" id="newsChips" role="group" aria-label="뉴스 갈래">' +
      '    <button class="chip is-active" data-news-cat="" aria-pressed="true">전체</button>' +
      '    <button class="chip" data-news-cat="astro" aria-pressed="false">🔭 천문학·관측</button>' +
      '    <button class="chip" data-news-cat="space" aria-pressed="false">🚀 로켓·우주탐사</button>' +
      '  </div>' +
      '  <button class="mini-btn" type="button" id="newsRefresh">↻ 새로고침</button>' +
      '</div>' +
      '<p class="news-status" id="newsStatus"><span class="dot"></span>최신 소식을 불러오는 중…</p>' +
      '<div class="news-grid" id="newsGrid"></div>' +
      '<p class="news-sub-note">기사는 <b>Spaceflight News API</b>에서 실시간으로 받아옵니다. 제목·요약·원문 링크만 보여 주며 <b>기사 저작권은 각 언론사</b>(NASASpaceflight·SpaceNews·Ars Technica 등). <b>🌐 번역</b>은 Google 번역 기계 번역. 사이트 안내문·NASA 학습 자료는 덜어 냈습니다. <button class="src-link" type="button" data-lic-open="guide">출처·라이선스 전체</button></p>';

    var chips = $('#newsChips');
    chips.addEventListener('click', function (e) {
      var b = e.target.closest('[data-news-cat]');
      if (!b) return;
      $$('.chip', chips).forEach(function (x) { x.classList.toggle('is-active', x === b); x.setAttribute('aria-pressed', String(x === b)); });
      N.cat = b.getAttribute('data-news-cat');
      render();
    });
    $('#newsRefresh').addEventListener('click', function () { fetchNews(true); });

    var m = $('#newsModal');
    if (m) {
      m.addEventListener('click', function (e) {
        var dtr = e.target.closest('[data-news-dtr]');
        if (dtr) {
          var cur = N.detail;
          if (cur) translateCard(cur, function () { openDetail(cur); });
          return;
        }
        var rel = e.target.closest('[data-news-rel]');
        if (rel) {
          var item = N.items[+rel.getAttribute('data-news-rel')];
          if (item) openDetail(item);
          return;
        }
        if (e.target.closest('[data-news-close]') || e.target.classList.contains('modal-backdrop')) closeDetail();
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && !m.hidden) closeDetail();
      });
    }
    fetchNews(false);
  }

  window.NewsUI = { init: init, refresh: function () { fetchNews(true); },
    /* v3.88 — 검증·딥링크용: 기사 하나를 상세 창으로 엽니다. */
    open: openDetail, close: closeDetail };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
