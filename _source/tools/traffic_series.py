# 교통사고 후유증 홈페이지 연재 페이지 만들기 (traffic-series-N.html)
# 실행: 저장소 루트에서  python3 _source/tools/traffic_series.py
# 새 편 추가: 아래 SERIES 목록에 한 편을 추가하고 다시 실행 → 페이지 생성 + traffic-accident.html 연재 목록 갱신
# 쪽 머리(header)·바닥(footer)·스크립트는 traffic-accident.html에서 그대로 가져옵니다.
import html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BASE = 'https://jgkorea8275.co.kr/'

SERIES = [
  {
    'n': 1, 'date': '2026-11-29',
    'title': '사고 직후 괜찮아 보여도, 이것만은 챙기세요',
    'sub': '교통사고 후유증의 특징과 내원 시 준비물',
    'desc': '교통사고 후유증은 사고 며칠 뒤 나타날 수 있습니다. 사고 직후 체크리스트와 한의원 내원 전 챙길 대인접수번호·보험사 담당자 연락처를 정리했습니다.',
    'card': '사고 당일 괜찮아도 며칠 뒤 증상이 나타날 수 있습니다. 사고 직후 체크리스트와 내원 준비물을 정리했습니다.',
    'img': 'ta-s1-feature.jpg',
    'body': '''
<p>안녕하세요. 정관고려한의원 대표원장 박장우입니다.</p>
<p>정관에서 출퇴근을 하거나 아이 등·하원, 장보기 등으로 매일 도로를 오가시다 보면 뜻밖의 접촉사고나 교통사고를 겪는 일이 생깁니다. 사고 직후에는 당황스럽고 경황이 없어 무엇부터 해야 할지 막막한 경우가 많습니다.</p>
<h2 id="s1"><span class="num">1.</span> 교통사고 후유증의 특징: 며칠 뒤 나타날 수 있습니다</h2>
<figure><img src="images/ta-s1-feature.jpg" alt="교통사고 후유증의 특징. 사고 당일에는 큰 통증 없이 괜찮아 보이는 경우가 많고, 3~7일 뒤 목·허리·어깨가 뻐근하고 묵직해집니다. 사고 당일 괜찮다고 섣불리 단정 짓지 마세요." width="1376" height="768" loading="lazy"></figure>
<p>교통사고 후유증은 사고 직후에 곧바로 뚜렷한 통증이나 증상이 나타나지 않는 경우가 적지 않습니다. 사고 후 <b>3~7일 정도 지나면서</b> 목이나 허리, 어깨가 뻐근하거나 묵직해지는 등 서서히 증상이 나타나는 경우가 많습니다.</p>
<p>그래서 사고 당일에 큰 통증이 없다고 해서 섣불리 "괜찮겠지" 하고 단정지으시면 안 됩니다. 내 몸의 상태를 차분히 살펴보고 필요한 시점에 진료를 받아보는 것이 중요합니다.</p>
<h2 id="s2"><span class="num">2.</span> 사고 직후 간단 체크리스트</h2>
<figure><img src="images/ta-s1-checklist.jpg" alt="사고 직후 체크리스트. 1 안전과 신고: 다친 곳 확인, 상황에 따라 119·112. 2 현장·연락처 기록: 현장·차량 사진, 상대방 연락처·보험. 3 대인접수 진행: 대물접수와 별개로 대인접수 요청. 4 초기 진료·경과 확인: 며칠 뒤 증상이 올라오는지 살피기." width="1376" height="768" loading="lazy"></figure>
<ul class="dots">
<li><b>안전과 신고:</b> 다친 곳은 없는지 먼저 확인하고, 상황에 따라 119나 112에 연락합니다.</li>
<li><b>현장·연락처 기록:</b> 사고 현장 및 차량 사진, 상대방 연락처와 보험 정보를 남겨둡니다.</li>
<li><b>대인접수 진행:</b> 차량 수리용 대물접수와 별개로, 몸 치료를 위해 <b>대인접수</b>를 요청합니다.</li>
<li><b>초기 진료 및 경과 확인:</b> 사고 직후 통증이 약하더라도 며칠 뒤 증상이 올라올 수 있으므로 상태를 확인하고, 이후 치료 경과도 꾸준히 살펴봅니다.</li>
</ul>
<h2 id="s3"><span class="num">3.</span> 한의원 내원 전 꼭 챙길 것</h2>
<figure><img src="images/ta-s1-prepare.jpg" alt="한의원 내원 전 준비물. 대인접수번호(보험사에서 받은 접수번호)와 보험사 담당자 연락처(담당자 이름과 전화번호). 대물접수가 아닌 대인접수인지 확인해 주세요." width="1376" height="768" loading="lazy"></figure>
<p>보험사에 <b>대인접수</b>를 하신 뒤 아래 두 가지를 확인해 내원하시면 자동차보험 접수 절차를 거쳐 진료를 안내받으실 수 있습니다.</p>
<ul class="dots">
<li><b>대인접수번호</b></li>
<li><b>보험사 담당자 연락처</b></li>
</ul>
<p>(※ 차량 수리용 대물접수가 아닌 <b>대인접수</b>가 진행되었는지 먼저 확인해 주세요.)</p>
<p>정관고려한의원에서는 정관 지역 주민분들이 갑작스러운 사고 후에도 무리 없이 진료를 받으실 수 있도록 차근차근 안내해 드리고 있습니다.</p>
<p>다음 2편에서는 보험사에 접수할 때 많이 헷갈리시는 대인접수·대물접수·운전자보험의 차이를 안내 드리겠습니다.</p>
''',
  },
  {
    'n': 2, 'date': '2026-11-29',
    'title': '대인접수·대물접수·운전자보험, 무엇이 다른가요?',
    'sub': '교통사고 보험 접수 방법',
    'desc': '대물접수는 차 수리, 대인접수는 사람 치료입니다. 운전자보험과 자동차보험의 차이, 어느 보험사에 대인접수를 하는지 정관고려한의원 원장이 정리했습니다.',
    'card': '차 수리는 대물접수, 사람 치료는 대인접수입니다. 운전자보험과의 차이와 어느 보험사에 접수하는지 정리했습니다.',
    'img': 'ta-s2-daein.jpg',
    'body': '''
<p>1편에서 사고 직후 챙겨야 할 것과 한의원 내원 준비물을 말씀드렸는데요. 이번에는 사고 후 보험사와 통화할 때 가장 많이 헷갈려 하시는 세 가지, <b>대물접수·대인접수·운전자보험</b>의 차이를 정리해 드리겠습니다.</p>
<h2 id="s1"><span class="num">1.</span> 대물접수는 차, 대인접수는 사람</h2>
<figure><img src="images/ta-s2-daein.jpg" alt="대물접수와 대인접수. 대물접수는 파손된 차량·물건 수리, 대인접수는 사고로 다친 사람의 치료입니다. 몸 치료를 받으려면 대인접수가 따로 되어 있어야 합니다." width="1376" height="768" loading="lazy"></figure>
<p>사고가 나면 보험사에 사고 접수를 하게 되는데, 접수는 크게 두 가지로 나뉩니다.</p>
<ul class="dots">
<li><b>대물접수:</b> 파손된 차량이나 물건을 고치기 위한 접수입니다.</li>
<li><b>대인접수:</b> 사고로 다친 사람을 치료하기 위한 접수입니다.</li>
</ul>
<p>차 수리만 접수해 두고 대인접수를 빠뜨리시는 경우가 의외로 많습니다. 몸 치료를 받으시려면 <b>대인접수</b>가 따로 되어 있어야 합니다.</p>
<h2 id="s2"><span class="num">2.</span> 운전자보험은 치료 접수용이 아닙니다</h2>
<figure><img src="images/ta-s2-insurance.jpg" alt="자동차보험과 운전자보험. 자동차보험은 대인접수로 교통사고 치료를 진행하고, 운전자보험은 벌금·변호사 선임비용 등 형사적 책임을 보장합니다. 한의원 치료는 자동차보험 대인접수로 합니다." width="1376" height="768" loading="lazy"></figure>
<p>"저는 운전자보험이 있는데, 그걸로 치료받으면 되나요?" 진료실에서 자주 듣는 질문입니다.</p>
<p>운전자보험은 사고로 생기는 벌금이나 변호사 선임비용 같은 <b>형사적 책임</b>을 보장하는 보험입니다. 교통사고 후 한의원 치료는 <b>자동차보험의 대인접수</b>로 진행합니다.</p>
<h2 id="s3"><span class="num">3.</span> 어느 보험사에 접수하나요?</h2>
<figure><img src="images/ta-s2-which.jpg" alt="어느 보험사에 접수하나요. 기본은 상대 차량 보험사에 대인접수 요청, 내 과실이 있다면 내 보험사로 접수하기도 합니다. 접수가 끝나면 접수번호와 담당자 연락처를 챙깁니다." width="1376" height="768" loading="lazy"></figure>
<p>대인접수는 상대 차량의 보험사에 요청하는 것이 기본입니다. 다만 내 과실이 있는 사고라면 내 보험사로 접수하는 경우도 있습니다.</p>
<p>어느 쪽에 접수해야 할지 헷갈리시면 보험사 담당자에게 확인하시면 됩니다. 접수가 끝나면 <b>대인접수번호</b>와 <b>담당자 연락처</b>를 꼭 받아 두세요. 한의원에 오실 때 필요한 두 가지입니다.</p>
<p>정관고려한의원에서는 대인접수번호를 가지고 오시면 자동차보험 접수 절차를 차근차근 안내해 드리고 있습니다. 다음 3편에서는 사고 난 날부터 계산하는 <b>8주룰</b>에 대해 안내드리겠습니다.</p>
''',
  },
  {
    'n': 3, 'date': '2026-11-29',
    'title': '8주룰, 사고 난 날부터 계산합니다',
    'sub': '교통사고 치료 기간 기준',
    'desc': '2026년 9월 10일 이후 사고부터 경상환자는 사고 후 8주까지 치료가 원칙입니다. 8주는 사고 난 날부터 계산하며, 8주를 넘기려면 7주 안에 서류를 제출해 심사를 받습니다.',
    'card': '8주는 처음 내원한 날이 아니라 사고 난 날부터 계산합니다. 8주룰의 기준과 8주를 넘길 때의 절차를 정리했습니다.',
    'img': 'ta-s3-8week.jpg',
    'body': '''
<p>2편에서 대인접수와 대물접수, 운전자보험의 차이를 말씀드렸는데요. 이번에는 2026년 9월부터 바뀐 교통사고 치료 기간 기준, 이른바 <b>8주룰</b>을 짧게 정리해 드리겠습니다.</p>
<h2 id="s1"><span class="num">1.</span> 8주룰이란?</h2>
<figure><img src="images/ta-s3-8week.jpg" alt="8주룰 한눈에 보기. 경상환자(상해 12~14급, 목·허리 염좌 등)는 사고일부터 사고 후 8주까지, 골절 이상(상해 11급 이상)은 치료 기간 제한이 없습니다. 2026년 9월 10일 이후 일어난 사고부터 적용됩니다." width="1376" height="768" loading="lazy"></figure>
<p>2026년 9월 10일 이후에 일어난 교통사고부터, <b>경상환자</b>(상해 12~14급)는 사고 후 <b>8주까지</b> 치료받는 것이 원칙이 되었습니다. 목이나 허리를 삐끗한 것처럼 비교적 가벼운 부상이 대부분 여기에 해당합니다.</p>
<p>반면 골절 이상의 부상(상해 11급 이상)은 치료 기간에 제한이 없습니다.</p>
<h2 id="s2"><span class="num">2.</span> 8주는 ‘사고 난 날’부터 계산합니다</h2>
<figure><img src="images/ta-s3-fromday.jpg" alt="8주는 사고 난 날부터. 사고 직후 내원하면 치료 가능 기간이 약 8주, 사고 2주 뒤 처음 내원하면 남은 기간은 약 6주입니다. 통증이 있다면 미루지 말고 일찍 치료를 시작하세요." width="1376" height="768" loading="lazy"></figure>
<p>여기서 가장 많이 놓치시는 부분이 있습니다. 8주는 처음 내원한 날이 아니라 <b>사고가 난 날부터</b> 계산합니다.</p>
<p>예를 들어 통증을 참다가 사고 2주 뒤에 처음 오시면, 실제로 치료 받을 수 있는 기간은 6주 정도로 줄어듭니다. 통증이 있다면 미루지 말고 일찍 치료를 시작하시는 것이 좋습니다.</p>
<h2 id="s3"><span class="num">3.</span> 8주를 넘겨 치료 받으려면?</h2>
<figure><img src="images/ta-s3-extend.jpg" alt="8주를 넘겨 치료받으려면. 7주 안에 서류 제출, 자동차손해배상진흥원 심사, 인정되면 치료 연장. 인정받기 쉽지 않아 8주 안에 집중 치료하는 것이 낫습니다." width="1376" height="768" loading="lazy"></figure>
<p>제도상으로는 8주를 넘겨 치료가 필요하면, <b>7주 안에 서류를 제출</b>해 자동차손해배상진흥원의 심사를 받는 방법이 있습니다. 다만 심사에서 인정받기가 쉽지는 않습니다.</p>
<p>하지만, 현실적으로 8주 초과해서 치료 받기는 힘들기 때문에 그 안에 치료를 열심히 받아 끝내는 것이 낫습니다.</p>
<p>정관고려한의원에서는 사고 일을 기준으로 남은 기간을 함께 확인하고, 그 안에서 치료 일정을 차근차근 안내해 드리고 있습니다. 다음 4편에서는 8주 동안 <b>치료를 얼마나 자주 받는지</b> 안내 드리겠습니다.</p>
''',
  },
]

E = html.escape
def url(n): return f'traffic-series-{n}.html'
def ic(name): return f'<svg class="ic" aria-hidden="true"><use href="#i-{name}"/></svg>'
def dot(d): return d.replace('-', '.')

src = open(os.path.join(ROOT, 'traffic-accident.html')).read()
HEAD_LINKS = src[src.index('<link rel="preconnect"'):src.index('<style>')]
SPRITE_HEADER = src[src.index('<body class="v2">'):src.index('<div class="cbanner">')]
AFTER_MAIN = src[src.index('</main>'):]
AFTER_MAIN = AFTER_MAIN[:AFTER_MAIN.index('<script>\n(function(){')] + AFTER_MAIN[AFTER_MAIN.index('<script src="assets/site.js'):]

STYLE = '''<style>
.art-head .sub{display:block;margin-top:6px;font-size:clamp(15px,4vw,19px);font-weight:500;color:var(--muted);line-height:1.5}
.prose ul.dots{margin:1em 0 0;padding-left:1.25em}
.prose ul.dots li{margin-top:.45em;line-height:1.8}
.prose ul.dots li::marker{color:var(--gold-deep)}
.sernav{margin-top:34px;display:grid;gap:10px}
.sernav a{display:flex;align-items:center;gap:10px;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:var(--paper);text-decoration:none;color:var(--ink)}
.sernav a:hover{border-color:#d6c39a}
.sernav small{display:block;font-size:12px;color:var(--muted)}
.sernav b{font-size:14.5px;line-height:1.45}
.sernav .ic{width:20px;height:20px;flex:none;color:var(--gold-deep);stroke-width:2}
.sernav .nx{justify-content:space-between;text-align:right}
.sernav .nx span{margin-left:auto}
@media (min-width:760px){.sernav{grid-template-columns:1fr 1fr}.sernav .nx{grid-column:2}}
</style>
'''

def page(s):
    n = s['n']; full = f"{s['title']} ({s['sub']})"
    prev = next((x for x in SERIES if x['n'] == n - 1), None)
    nxt = next((x for x in SERIES if x['n'] == n + 1), None)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": full, "datePublished": s['date'],
           "image": [BASE + 'images/' + s['img']], "mainEntityOfPage": BASE + url(n),
           "isPartOf": {"@type": "CreativeWorkSeries", "name": "정관 교통사고 후유증 연재", "url": BASE + 'traffic-accident.html#series'},
           "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사·한방재활의학과 전문의"},
           "publisher": {"@type": "Organization", "name": "정관고려한의원", "url": BASE}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "교통사고 후유증", "item": BASE + 'traffic-accident.html'},
        {"@type": "ListItem", "position": 3, "name": f"연재 {n}편", "item": BASE + url(n)}]}
    toc = re.findall(r'<h2 id="(s\d)"><span class="num">\d\.</span> (.*?)</h2>', s['body'])
    nav = '<nav class="sernav" aria-label="연재 이전·다음 편">'
    if prev: nav += f'<a href="{url(prev["n"])}">{ic("chev-l")}<span><small>이전 {prev["n"]}편</small><b>{E(prev["title"])}</b></span></a>'
    if nxt: nav += f'<a class="nx" href="{url(nxt["n"])}"><span><small>다음 {nxt["n"]}편</small><b>{E(nxt["title"])}</b></span>{ic("chev")}</a>'
    nav += '</nav>'
    others = ''.join(f'      <li><a href="{url(x["n"])}">연재 {x["n"]}편 · {E(x["title"])}{ic("chev")}</a></li>\n' for x in SERIES if x['n'] != n)
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>[교통사고 후유증 {n}편] {E(full)} | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{E(s['desc'])}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{BASE}{url(n)}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="{BASE}rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="[교통사고 후유증 {n}편] {E(full)}">
<meta property="og:description" content="{E(s['desc'])}">
<meta property="og:url" content="{BASE}{url(n)}">
<meta property="og:image" content="{BASE}images/{s['img']}">
<meta property="og:image:width" content="1376">
<meta property="og:image:height" content="768">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}images/{s['img']}">
<meta property="article:published_time" content="{s['date']}">
<script type="application/ld+json">{json.dumps(art, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
{HEAD_LINKS}{STYLE}</head>
{SPRITE_HEADER}<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">교통사고 후유증 연재</p><p>사고 직후부터 치료를 마칠 때까지, 꼭 필요한 내용만 한 편씩 짧게 안내합니다.</p></div>
</div>
<main class="art">
  <a class="back" href="traffic-accident.html#series">{ic("back")}연재 목록으로</a>
  <header class="art-head">
    <span class="chip">교통사고 후유증 연재 · {n}편</span>
    <h1>[정관 교통사고 후유증 {n}편] {E(s['title'])}<span class="sub">({E(s['sub'])})</span></h1>
    <p class="art-meta"><span><time datetime="{s['date']}">{dot(s['date'])}</time></span><span>정관고려한의원 대표원장 박장우</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
{''.join(f'      <li>{ic("check")}<span><a href="#{i}" style="color:inherit;text-decoration:none">{t}</a></span></li>' + chr(10) for i, t in toc)}    </ul>
  </section>

  <div class="prose" data-size="0">{s['body']}  </div>

  {nav}

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. 부산시 기장군 정관읍 정관4로 37 2층</p></div></div>
    <div class="acts"><a class="btn-gold" href="tel:0517278275">{ic("phone")}전화 문의 051-727-8275</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <div class="tools">
    <a class="back" href="traffic-accident.html#series">{ic("back")}연재 목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보면 좋은 글">
    <h2>함께 보면 좋은 글</h2>
    <ul>
{others}      <li><a href="traffic-accident.html">교통사고 후유증 치료, 이것만 알면 됩니다{ic("chev")}</a></li>
      <li><a href="index.html#visit">오시는 길{ic("chev")}</a></li>
    </ul>
  </nav>
{AFTER_MAIN}'''

for s in SERIES:
    open(os.path.join(ROOT, url(s['n'])), 'w').write(page(s))

# traffic-accident.html 에 연재 목록 넣기 (START~END 사이를 매번 새로 씀)
cards = ''.join(f'''    <a class="colcard" href="{url(s['n'])}">
      <img src="images/ta-s{s['n']}-thumb.jpg" alt="교통사고 후유증 연재 {s['n']}편" width="600" height="600" loading="lazy">
      <div class="body">
        <span class="chip">연재 · {s['n']}편</span>
        <h3>{E(s['title'])} ({E(s['sub'])})</h3>
        <p>{E(s['card'])}</p>
        <time datetime="{s['date']}">{dot(s['date'])}</time>
      </div>
    </a>
''' for s in sorted(SERIES, key=lambda x: x['n']))
block = f'''<!-- SERIES:START (_source/tools/traffic_series.py가 만듭니다) -->
  <section class="series" id="series" aria-labelledby="series-h" style="margin-top:28px;scroll-margin-top:90px">
    <h2 id="series-h" style="font-size:18px;font-weight:700;color:var(--ink)">교통사고 후유증 연재</h2>
    <p style="margin:6px 0 14px;font-size:14px;color:var(--muted);line-height:1.6">사고 직후부터 치료를 마칠 때까지, 꼭 필요한 내용만 한 편씩 짧게 안내합니다.</p>
    <div class="col-list">
{cards}    </div>
  </section>
  <!-- SERIES:END -->
'''
p = os.path.join(ROOT, 'traffic-accident.html'); t = open(p).read()
if '<!-- SERIES:START' in t:
    t = re.sub(r'<!-- SERIES:START.*?<!-- SERIES:END -->\n', block, t, flags=re.S)
else:
    a = '  <div class="prose" data-size="0">\n'
    assert t.count(a) == 1
    t = t.replace(a, '  ' + block + '\n' + a)
open(p, 'w').write(t)

# sitemap
sp = os.path.join(ROOT, 'sitemap.xml'); m = open(sp).read()
for s in SERIES:
    loc = BASE + url(s['n'])
    if loc not in m:
        line = f'  <url><loc>{loc}</loc><lastmod>{s["date"]}</lastmod><changefreq>yearly</changefreq><priority>0.7</priority></url>\n'
        anchor = '  <url><loc>' + BASE + 'traffic-accident.html</loc>'
        i = m.index(anchor); j = m.index('\n', i) + 1
        m = m[:j] + line + m[j:]
open(sp, 'w').write(m)
print('ok', [url(s['n']) for s in SERIES])
