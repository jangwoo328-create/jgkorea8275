#!/usr/bin/env python3
"""정관고려한의원 리뉴얼 시안 — index.html, column-1.html 생성"""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')

TEL = '051-727-8275'
TEL_HREF = 'tel:0517278275'
ADDR = '부산시 기장군 정관읍 정관4로 37 2층'
KMAP = 'https://map.kakao.com/link/search/%EC%A0%95%EA%B4%80%EA%B3%A0%EB%A0%A4%ED%95%9C%EC%9D%98%EC%9B%90'
KAKAO_EMBED = '''<div class="kmap" id="kmap" aria-label="카카오맵 – 손가락으로 움직이고 확대할 수 있습니다">
          <script charset="UTF-8" class="daum_roughmap_loader_script" src="https://t1.kakaocdn.net/kakaomapweb/roughmap/loader/prod/roughmapLoader.js"></script>
          <script charset="UTF-8">
            (function () {
              var wrap = document.getElementById('kmap');
              var w = Math.round(wrap.clientWidth || 640);
              var m = (window.innerWidth || w) < 768;
              var code = m ? { ts: '1792999950938', key: '3wwyy3xqi6p' } : { ts: '1792999388607', key: '3wwmuaipsyb' };
              var h = m ? Math.max(260, Math.round(w * 0.78)) : Math.max(300, Math.min(380, Math.round(w * 0.66)));
              var box = document.createElement('div');
              box.id = 'daumRoughmapContainer' + code.ts;
              box.className = 'root_daum_roughmap root_daum_roughmap_landing';
              wrap.appendChild(box);
              try {
                new daum.roughmap.Lander({ "timestamp": code.ts, "key": code.key, "mapWidth": String(w), "mapHeight": String(h) }).render();
              } catch (e) { wrap.classList.add('kmap-off'); }
            })();
          </script>
        </div>'''
BLOG = 'https://blog.naver.com/jgkorea8275'
VER = '20261219e'

# ---------------------------------------------------------------- icons
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></symbol>
<symbol id="i-park" viewBox="0 0 24 24"><rect width="18" height="18" x="3" y="3" rx="3"/><path d="M9.5 17V7h3.5a3 3 0 0 1 0 6H9.5"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></symbol>
<symbol id="i-chev-l" viewBox="0 0 24 24"><path d="m15 18-6-6 6-6"/></symbol>
<symbol id="i-down" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="m18 15-6-6-6 6"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="m8.5 12 2.5 2.5 4.5-5"/></symbol>
<symbol id="i-nav" viewBox="0 0 24 24"><path d="M3 11 22 2l-9 19-2-8-8-2Z"/></symbol>
<symbol id="i-share" viewBox="0 0 24 24"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></symbol>
<symbol id="i-ext" viewBox="0 0 24 24"><path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></symbol>
<symbol id="i-alert" viewBox="0 0 24 24"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4M12 17h.01"/></symbol>
<symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></symbol>
<symbol id="i-wallet" viewBox="0 0 24 24"><path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/></symbol>
<symbol id="i-door" viewBox="0 0 24 24"><path d="M3 21h18M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17"/><path d="M14 12h.01"/></symbol>
<!-- 진료 분야 그림 아이콘 (48 그리드) -->
<symbol id="a-car" viewBox="0 0 48 48"><path d="M37 33h3.5c.9 0 1.5-.6 1.5-1.5V26c0-1.4-1-2.6-2.3-2.9-3.6-.9-8.7-2-8.7-2s-2.4-2.6-4.1-4.2c-.9-.8-2-1.3-3.3-1.3H11c-1.1 0-2.1.7-2.6 1.7l-2.6 5.4C5.3 23.6 5 24.6 5 25.6V31.5c0 .9.6 1.5 1.5 1.5H10"/><circle cx="14" cy="33" r="3.6"/><circle cx="33" cy="33" r="3.6"/><path d="M17.6 33h11.8"/><path d="M9 21h15"/><path d="M40 9l-3 4.5M44.5 15l-4.5 1.5M33.5 8l.5 4.5"/></symbol>
<symbol id="a-spine" viewBox="0 0 48 48"><rect x="18" y="4" width="11" height="6" rx="2.2"/><rect x="17" y="12.5" width="11" height="6" rx="2.2"/><rect x="16.5" y="21" width="11" height="6" rx="2.2"/><rect x="17" y="29.5" width="11" height="6" rx="2.2"/><rect x="18.5" y="38" width="11" height="6" rx="2.2"/><path d="M29 7h4M28 15.5h4.5M27.5 24h5M28 32.5h4.5M29.5 41h4"/><ellipse class="hot" cx="22" cy="28.2" rx="9" ry="3"/></symbol>
<symbol id="a-knee" viewBox="0 0 48 48"><path d="M17 3v14c0 3.6 3 6 7 6s7-2.4 7-6V3"/><path d="M17 45V32c0-2.2 3-3.6 7-3.6s7 1.4 7 3.6v13"/><ellipse cx="35.5" cy="25.5" rx="3.2" ry="4.2"/><path d="M20 39h0M28 39h0"/><circle class="hot" cx="24" cy="25.7" r="6"/></symbol>
<symbol id="a-neck" viewBox="0 0 48 48"><circle cx="24" cy="10.5" r="6.5"/><path d="M20.5 17v4.5M27.5 17v4.5"/><path d="M6 40c.6-8 4-13.5 10.5-16.2 1.6-.7 3-1.6 4-2.3M42 40c-.6-8-4-13.5-10.5-16.2-1.6-.7-3-1.6-4-2.3"/><circle class="hot" cx="32" cy="26.5" r="5"/><path d="M38.5 19l2-2M40 26.5h2.8M38.5 33.5l2 2"/></symbol>
<symbol id="a-bowl" viewBox="0 0 48 48"><path d="M7 25h34c0 9.4-7.6 16-17 16S7 34.4 7 25Z"/><path d="M17.5 41l-1.5 3.5h16L30.5 41"/><path d="M17 20c-2-2.7 2-4.6 0-7.6M24 20c-2-2.7 2-4.6 0-7.6M31 20c-2-2.7 2-4.6 0-7.6"/><path class="hot" d="M10 28h28c-1.3 5.6-7 9.5-14 9.5S11.3 33.6 10 28Z"/></symbol>
<symbol id="a-needle" viewBox="0 0 48 48"><path d="M12 36 33 15"/><path d="m31 11 6 6M33.5 8.5l6 6M36 6l6 6"/><path d="M6 42c4-2.5 8-2.5 12 0s8 2.5 12 0"/><circle class="hot" cx="11" cy="37" r="4.5"/></symbol>
</svg>'''

def ic(name, cls='ic'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

def ill(name):
    return f'<svg class="ill" aria-hidden="true"><use href="#a-{name}"/></svg>'

FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&amp;family=Noto+Serif+KR:wght@500&amp;display=swap">'''

ANALYTICS = '''<!-- ANALYTICS:START -->
<!-- Naver Analytics -->
<script type="text/javascript" src="//wcs.pstatic.net/wcslog.js"></script>
<script type="text/javascript">
if(!wcs_add) var wcs_add = {};
wcs_add["wa"] = "1cb7cfbebf4c3b0";
if(window.wcs) {
  wcs_do();
}
</script>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-R9LK4PG3RZ"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-R9LK4PG3RZ');
</script>
<!-- ANALYTICS:END -->'''

NAV = [('#area', '주요 진료 분야'), ('#about', '한의원 소개'), ('#doctor', '원장 소개'), ('#treatment', '치료 방법'),
       ('#column', '칼럼 및 에세이'), ('#media', '방송 출연'), ('#faq', '자주 묻는 질문'), ('#hours', '진료 시간'), ('#visit', '오시는 길')]

def header(prefix=''):
    links = ''.join(f'<a href="{prefix}{h}">{t}</a>' for h, t in NAV)
    dlinks = ''.join(f'<li><a href="{prefix}{h}">{t}{ic("chev")}</a></li>' for h, t in NAV)
    return f'''<header class="hd">
  <div class="wrap hd-in">
    <a class="brand" href="{prefix or '#top'}" aria-label="정관고려한의원 홈"><img src="images/2e68b0b4.png" alt="정관고려한의원" width="1359" height="200"></a>
    <nav class="nav" aria-label="주 메뉴">{links}</nav>
    <a class="hd-call" href="{TEL_HREF}">{ic("phone")}{TEL}</a>
    <button class="menu-btn" type="button" aria-label="메뉴 열기" aria-expanded="false" aria-controls="drawer">{ic("menu","ic bars")}{ic("x","ic x")}</button>
  </div>
  <div class="drawer" id="drawer">
    <div class="wrap">
      <ul>{dlinks}</ul>
      <a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a>
    </div>
  </div>
</header>'''

def footer():
    return f'''<footer class="ft">
  <div class="wrap">
    <img src="images/2e68b0b4.png" alt="정관고려한의원" width="1359" height="200" loading="lazy">
    <div class="row"><span>{ADDR} 정관고려한의원</span></div>
    <div class="row"><span>대표원장 박장우</span><span>전화 <a href="{TEL_HREF}">{TEL}</a></span></div>
    <div class="row"><span>평일 09:00–19:00 (점심 13:00–14:00) · 토요일 09:00–13:00 · 일요일·공휴일 휴진</span></div>
    <div class="row"><a href="about.html">한의원 소개</a><a href="{BLOG}" target="_blank" rel="noopener">공식 네이버 블로그</a></div>
    <p class="copy">© since 2010 정관고려한의원</p>
  </div>
</footer>'''

def dock(prefix=''):
    return f'''<div class="dock" role="navigation" aria-label="빠른 연락">
  <a class="dock-call" href="{TEL_HREF}"><i>{ic("phone")}</i><span><small>전화 바로 연결</small><b>{TEL}</b></span></a>
  <a class="dock-btn" href="{prefix}#hours">{ic("clock")}진료시간</a>
  <a class="dock-btn" href="{KMAP}" target="_blank" rel="noopener">{ic("nav")}길찾기</a>
</div>
<div class="fab" id="fab" hidden>
  <nav class="fab-menu" id="fab-menu" aria-label="빠른 메뉴" hidden>
    <p class="fab-title">바로 가기</p>
    <ul>{''.join(f'<li><a href="{prefix}{h}">{t}</a></li>' for h, t in NAV)}</ul>
    <button type="button" class="fab-top" data-totop>{ic("up")}맨 위로</button>
  </nav>
  <button type="button" class="fab-btn" aria-expanded="false" aria-controls="fab-menu">{ic("menu","ic m")}{ic("x","ic x")}<span>메뉴</span></button>
</div>'''

# ---------------------------------------------------------------- index
TV_SPINE = [('칼럼', '허리디스크, 꼭 수술해야 하나요? 치료 기간과 좋아지는 신호', 'column-9.html', '허리디스크'),
            ('칼럼', '요통을 예방하는 습관 3가지 — 오래 앉지 않기, 바른 자세, 체중 관리', 'column-10.html', '요통예방'),
            ('칼럼', '허리 삐끗했는데, 왜 다음 날 더 아플까요?', 'column-11.html', '급성요통'),
            ('칼럼', '목과 등통증이 팔까지 내려가면 목디스크일까요?', 'column-17.html', '목디스크'),
            ('칼럼', '목디스크 예방을 위한 5가지 생활습관', 'column-18.html', '목디스크 예방'),
            ('방송1부', '허리디스크의 진단', 'https://blog.naver.com/jgkorea8275/223447810095'),
            ('방송2부', '허리디스크 수술해야 하나?', 'https://blog.naver.com/jgkorea8275/223450860463'),
            ('방송3부', '허리디스크의 비수술적 치료', 'https://blog.naver.com/jgkorea8275/223450870734'),
            ('방송4부', '허리디스크의 한방치료', 'https://blog.naver.com/jgkorea8275/223450881863'),
            ('방송통합본', '1~4부 한 번에 보기', 'https://blog.naver.com/jgkorea8275/221188934176')]
TV_SPINE_SERIES = '[요통과 허리디스크]'
TV_SPINE_TOPIC = {'칼럼': '건강 칼럼', '방송1부': TV_SPINE_SERIES, '방송2부': TV_SPINE_SERIES, '방송3부': TV_SPINE_SERIES, '방송4부': TV_SPINE_SERIES, '방송통합본': TV_SPINE_SERIES}
TV_TRAFFIC = [('종합편', '교통사고 후유증 치료, 이것만 알면 됩니다', 'traffic-accident.html', '접수·8주룰·진단서·한방치료'),
              ('1편', '사고 직후 괜찮아 보여도, 이것만은 챙기세요', 'traffic-series-1.html', '사고 직후·내원 준비물'),
              ('2편', '대인접수·대물접수·운전자보험, 무엇이 다른가요?', 'traffic-series-2.html', '보험 접수'),
              ('3편', '8주룰, 사고 난 날부터 계산합니다', 'traffic-series-3.html', '치료 기간'),
              ('4편', '치료는 얼마나 자주 받나요?', 'traffic-series-4.html', '치료 횟수·일정'),
              ('5편', '4주가 지나면 진단서가 필요합니다', 'traffic-series-5.html', '연장 진단서'),
              ('6편', '내 과실이 있으면 치료비는 어떻게 되나요?', 'traffic-series-6.html', '과실 비율'),
              ('7편', '한의원에서는 어떤 치료를 받나요?', 'traffic-series-7.html', '한방치료 종류'),
              ('8편', '목과 허리만 아픈 것이 아닙니다', 'traffic-series-8.html', '늦게 나타나는 증상')]
TV_BOYAK = [('방송1부', '오해의 종류와 녹용', 'https://blog.naver.com/jgkorea8275/223459097458'),
            ('방송2부', '노년보약, 여름보약', 'https://blog.naver.com/jgkorea8275/223459148340'),
            ('방송3부', '금기식? 먹고 살찌는 거 아닌가?', 'https://blog.naver.com/jgkorea8275/223459164071'),
            ('방송4부', '한약과 간(肝)', 'https://blog.naver.com/jgkorea8275/223459177910'),
            ('방송통합본', '1~4부 한 번에 보기', 'https://blog.naver.com/jgkorea8275/221188922757')]
TV_BOYAK_SERIES = '[한약에 대한 오해와 진실]'
def tv_sheet(sid, title, items, series=TV_SPINE_SERIES, kicker='방송 출연분', note='네이버 블로그에서 영상이 열립니다.'):
    def li(n, t, u, sm=None):
        sm = sm or (series if isinstance(series, str) else series[n])
        ext = u.startswith('http')
        tgt = ' target="_blank" rel="noopener"' if ext else ''
        hl = ' class="hl"' if n in ('방송통합본', '종합편') else ''
        return f'<li{hl}><a href="{u}"{tgt}><span class="n{' num' if n.isdigit() else ''}{' tv' if n.startswith('방송') else ''}">{n}</span><span class="t"><small>{sm}</small>{t}</span>{ic("ext" if ext else "chev")}</a></li>'
    lis = ''.join(li(*it) for it in items)
    return (f'    <dialog class="sheet" id="{sid}" aria-labelledby="{sid}-h"><div class="sheet-in">'
            f'<div class="sheet-hd"><p class="sheet-k">{kicker}</p><h3 id="{sid}-h">{title}</h3>'
            f'<button type="button" class="sheet-x" aria-label="닫기">{ic("x")}</button></div>'
            f'<ol class="sheet-list">{lis}</ol><p class="sheet-note">{note}</p></div></dialog>\n')
COL_MUSCLE = [('1', '삐끗했는데 왜 이렇게 오래 가죠? 근육·인대·힘줄 손상의 회복 이야기', 'column-1.html'),
              ('2', '"침 한방에 낫게 해주소~" 근육통 회복 속도를 결정하는 네가지 요인', 'column-2.html'),
              ('3', '자다가 종아리에 쥐가 나요 (야간 하지 경련의 원인과 대처법)', 'column-4.html'),
              ('4', '어깨가 아프면 다 오십견일까요? (오십견의 특징과 운동법)', 'column-3.html'),
              ('5', '어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요? 치료방법과 회복기간', 'column-8.html'),
              ('6', '허리 삐끗했는데, 왜 다음 날 더 아플까요?', 'column-11.html'),
              ('7', '테니스엘보, 왜 자꾸 도질까요?', 'column-13.html'),
              ('8', '발목을 삐면 인대가 늘어난 건가요?', 'column-14.html'),
              ('9', '뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?', 'column-19.html'),
              ('10', '무릎 관절염, 꼭 수술해야 하나요?', 'column-20.html')]
COL_MUSCLE_TOPIC = {'1': '근육·인대·힘줄', '2': '근육통', '3': '야간 다리 경련', '4': '오십견·어깨 통증', '5': '회전근개 파열', '6': '급성요통', '7': '테니스엘보', '8': '발목염좌', '9': '뒷머리 두통', '10': '무릎 관절염'}
CLINIC_LD = {"@context": "https://schema.org", "@type": "MedicalClinic", "name": "정관고려한의원", "url": "https://jgkorea8275.co.kr/", "telephone": "+82-51-727-8275", "image": "https://jgkorea8275.co.kr/og-image-2.jpg", "logo": "https://jgkorea8275.co.kr/images/c9de5ada.png", "description": "부산 기장군 정관읍 정관고려한의원. 한의학박사·한방재활의학과 전문의가 직접 진료합니다. 정관 교통사고 후유증 치료, 허리·목디스크, 근육통·관절통, 담결림, 보약. 예약 없이 방문 가능. 051-727-8275", "medicalSpecialty": "Physiatry", "address": {"@type": "PostalAddress", "streetAddress": "정관4로 37 2층", "addressLocality": "기장군 정관읍", "addressRegion": "부산광역시", "addressCountry": "KR"}, "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "13:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "14:00", "closes": "19:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "13:00"}], "founder": {"@type": "Person", "name": "박장우", "jobTitle": "대표원장"}, "foundingDate": "2010", "sameAs": ["https://blog.naver.com/jgkorea8275"]}

FAQS = [
    ('예약 없이 가도 진료받을 수 있나요?', '네, 예약 없이 언제든 방문하셔서 진료받으실 수 있습니다.'),
    ('교통사고 후유증도 진료하나요?', '네, 전국의 모든 한의원에서 교통사고 후유증을 치료합니다. 하지만 교통사고 후유증을 전문적으로 보는 한방과는 한방재활의학과입니다. 정관고려한의원은 한방재활의학과 전문의로서 교통사고 후유증을 좀 더 세심하게 진료합니다.'),
    ('침이 많이 아프지 않나요?', '초등학생들도 잘 맞고 갈 정도로 아프지 않게 침을 놓습니다. 침에 대한 공포감이 있는 분들은 미리 말씀하시면 더 신경 써서 아프지 않게 자침합니다. 반대로 강한 자극을 원하는 분들도 미리 말씀 주시면 자극량을 알맞게 조절합니다.'),
    ('피 뽑는 부항도 하나요?', '네, 이를 \'습식부항\'이라고 합니다. 한의사 선생님에 따라 선호하는 분도 있고 그렇지 않은 분도 계신데, 정관고려한의원은 습식부항을 많이 활용하는 편입니다.'),
    ('추나요법도 하나요?', '네, 물론입니다. 자동차보험으로 치료받으시는 분들은 본인 부담이 없어 부담 없이 추나치료를 시행합니다. 의료보험으로 치료받으시는 분들은 비용이 발생할 수 있으므로, 본인이 원하시고 원장님이 꼭 필요하다고 판단하는 경우에 시행합니다.'),
    ('약침과 봉침도 하나요?', '네, 약침은 어혈약침과 재생약침(PDRN약침) 두 가지가 있습니다. 봉침은 알러지 부작용이 없게 나온 봉침을 활용하고 있습니다.'),
    ('침 맞고 샤워나 목욕해도 되나요?', '침이 워낙 가늘어서 바로 하셔도 괜찮습니다. 다만 습식부항(사혈하는 부항)을 한 경우에는 3~4시간 뒤에 하시는 것이 좋습니다.'),
]
FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}

TREAT = [
    ('추나요법', '손으로 틀어진 척추와 관절을 바로잡아 통증을 줄이는 치료입니다.'),
    ('침과 전침', '통증 부위와 경혈에 침을 놓고, 필요하면 전기 자극을 더해 치료합니다.', ('column-6.html', '칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다')),
    ('전자뜸', '연기와 화상 부담 없이 환부에 온열 자극을 줍니다.'),
    ('왕뜸', '복부를 깊이 데워 순환을 돕는 전통 뜸 치료입니다. 무연뜸이라 냄새가 밸 염려가 없습니다.'),
    ('부항요법', '건식부항과 습식부항(피 뽑는 부항)을 상태에 맞게 번갈아 시행합니다.', ('column-21.html', '칼럼 · 부항 자국이 진하면 정말 나쁜 피가 많은 걸까요?')),
    ('약침', '어혈약침과 재생약침(PDRN약침)을 환자 상태에 맞게 사용합니다.'),
    ('봉침', '알러지 부작용이 없게 나온 봉침을 활용합니다.'),
    ('물리치료', '한방 치료와 함께 통증과 근육 긴장을 풀어 주는 물리치료를 병행합니다.'),
    ('한약', '체질과 상태에 맞춰 원장님이 원내에서 직접 조제하고 달입니다.'),
]

GALLERY = [
    ('33607c6a.jpg', '한의원 외관'),
    ('40ad143c.jpg', '한의원 입구'),
    ('74aee4ac.jpg', '접수·안내 데스크'),
    ('c4706834.jpg', '대기 공간'),
    ('018db94f.jpg', '진료실'),
    ('ac1642a0.jpg', '추나 치료 테이블'),
    ('d9bffc92.jpg', '치료실'),
    ('physio.jpg', '물리치료실'),
]

def spin(items, label, ratio, cls='', extra=''):
    """예전 홈페이지의 원통형 회전 사진. items: [(파일, 설명)], ratio: 사진 세로/가로"""
    imgs = ''.join(f'<img src="images/{f}" alt="{c}" data-cap="{c}" loading="lazy">' for f, c in items)
    return (f'<div class="spin {cls}" data-ratio="{ratio}"{extra} role="region" aria-roledescription="회전 사진" aria-label="{label}" tabindex="0">'
            f'<div class="spin-stage" aria-hidden="true"></div><div class="spin-src">{imgs}</div></div>')

def index():
    areas = [
        ('car', '교통사고 후유증', '사고 이후 남은 통증과 불편을 전문적으로 진료', '#tv-traffic', '종합편·연재 보기', True),
        ('spine', '허리·목디스크', '허리통증·다리 저림<br>목통증·팔 저림', '#tv-spine', '칼럼·방송 출연분 보기', False),
        ('knee', '근육통·관절통', '어깨·팔꿈치·손목 통증<br>고관절·무릎·발목 통증', '#tv-muscle', '칼럼 보기', False),
        ('neck', '담결림', '목과 등의 담을 사혈부항과 침, 약침 등을 이용해 치료', 'column-5.html', '칼럼 보기', False),
        ('bowl', '보약 처방', '체질과 상태에 따른 보약을 원장이 직접 조제', '#tv-boyak', '방송 출연분 보기', False),
    ]
    cards = ''
    for icon, t, d, href, go, badge in areas:
        b = '<span class="badge">전문의</span>' if badge else ''
        inner = f'{ill(icon)}<div class="txt"><h3>{t}</h3><p>{d}</p>' + (f'<span class="go">{go}{ic("chev")}</span>' if go else '') + '</div>'
        if href.startswith('#tv-') if href else False:
            cards += f'<button type="button" class="area" data-sheet="{href[1:]}" aria-haspopup="dialog">{b}{inner}</button>'
        elif href:
            ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
            cards += f'<a class="area" href="{href}"{ext}>{b}{inner}</a>'
        else:
            cards += f'<div class="area">{inner}</div>'
    cards += f'<a class="area area-dark" href="#treatment">{ill("needle")}<div class="txt"><h3>치료 방법 9가지</h3><p>추나, 침·전침, 뜸, 부항, 약침, 봉침, 물리치료, 한약</p><span class="go">자세히 보기{ic("chev")}</span></div></a>'

    gal = spin(GALLERY, '한의원 사진', 640/960, 'spin-light', ' data-wide-vis="116"')

    def _tx(i, t, d, more=None):
        lk = f'<a class="tx-more" href="{more[0]}">{more[1]}{ic("chev")}</a>' if more else ''
        return f'<details><summary><span class="n">{i:02d}</span><span class="t">{t}</span>{ic("plus","ic pl")}</summary><p{" class=\"w500\"" if t == "약침" else ""}>{d}</p>{lk}</details>'
    tx = ''.join(_tx(i, *row) for i, row in enumerate(TREAT, 1))

    faq = ''.join(f'<details><summary><span class="q">Q.</span><span>{q}</span>{ic("down")}</summary><p>{a}</p></details>' for q, a in FAQS)

    def mcard_photos(items, label, src, title, desc):
        return f'<article class="mcard">{spin(items, label, 0.75, "spin-dark")}<div class="meta"><span class="src">{src}</span><h3>{title}</h3><p>{desc}</p></div></article>'

    def mcard_video(poster, video, alt, src, title, desc):
        return f'<article class="mcard"><video controls playsinline preload="none" poster="images/{poster}" aria-label="{alt}"><source src="videos/{video}" type="video/mp4"></video><div class="meta"><span class="src">{src}</span><h3>{title}</h3><p>{desc}</p></div></article>'

    media = (
        mcard_video('8625f57f.jpg', '13cf83f4.mp4', '요통과 허리디스크 방송 영상', '부산불교방송 BBS · 2015.03.10', '부산경남 라디오830 · 한의학상담', '요통과 허리디스크')
        + mcard_video('dd6fa96a.jpg', '0dcc02bc.mp4', '한약에 대한 오해와 진실 방송 영상', '부산불교방송 BBS · 2015.05.19', '부산경남 라디오830 · 한의학상담', '한약에 대한 오해와 진실')
        + mcard_photos([('01673539.jpg', '박장우 원장 인터뷰 화면'), ('33bd2a12.jpg', '추나요법 설명 장면'), ('3195d9d6.jpg', '봉침 설명 장면')],
                       '자생한방병원 근무 시 방송 출연 화면', '2009 · 자생한방병원 근무 시 출연', '추나요법과 봉침 설명', '추나요법과 봉침에 관한 설명 과정')
        + mcard_photos([('cd46677c.jpg', '박장우 원장 인터뷰'), ('9dc87954.jpg', '잘못된 한방상식을 잡아라 O·X 퀴즈'), ('6f4c92c2.jpg', '체질은 약으로 바꿀 수 있다 O·X'), ('93cbc5ae.jpg', '오후 6시 이후 먹으면 살찐다 O·X'), ('b90f632d.jpg', 'O·X 퀴즈 진행 장면'), ('ca7a6942.jpg', '오후 6시 이후 먹으면 살찐다 정답 X')],
                       'tbs 무료 한방검진 현장 방송 화면', '서울교통방송 tbs · 2008', 'tbs 개국 18주년 무료 한방검진 현장', '잘못된 한방상식을 잡아라 O·X')
    )

    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>정관고려한의원 | 부산 기장군 정관읍 한방재활의학과 전문의</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="정관고려한의원. 한의학박사·한방재활의학과 전문의 진료. 정관 교통사고 후유증 치료, 허리·목디스크, 근육통·관절통, 담결림, 보약. 예약 없이 방문 가능.">
<meta name="google-site-verification" content="j5edXme60Dbx0P52GLduuovIJlDX7XBwTngunqrttzU" />
<meta name="naver-site-verification" content="7645e75f9b64aa19ec814efb47641c5b23b4a674" />
<meta name="theme-color" content="#171511">
<link rel="canonical" href="https://jgkorea8275.co.kr/">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="정관고려한의원 | 부산 기장군 정관읍">
<meta property="og:description" content="정관고려한의원. 한의학박사·한방재활의학과 전문의 진료. 정관 교통사고 후유증 치료, 허리·목디스크, 근육통·관절통, 담결림, 보약. 예약 없이 방문 가능.">
<meta property="og:url" content="https://jgkorea8275.co.kr/">
<meta property="og:image" content="https://jgkorea8275.co.kr/og-image-2.jpg">
<meta property="og:image:secure_url" content="https://jgkorea8275.co.kr/og-image-2.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="정관고려한의원 입구 금색 간판">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/og-image-2.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(CLINIC_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(FAQ_LD, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock" id="top">
{SPRITE}
{header()}
<main>
<section class="hero" aria-label="정관고려한의원 소개">
  <div class="wrap hero-grid">
    <div class="hero-txt">
      <h1 class="h1-eb"><span class="eyebrow-d">정관고려한의원 · SINCE 2010</span>편하게 찾는<br>우리 동네 한의원,<br><em>전문의의 정확한 진료</em></h1>
      <p class="hero-sub"><b>한의학박사·한방재활의학과 전문의</b>가 직접 진료합니다.<br>예약 없이 편한 시간에 들러 주세요.</p>
      <div class="hero-cta">
        <a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의하기{ic("chev","ic chev")}</a>
        <a class="btn-line" href="#hours">진료시간 · 오시는 길</a>
      </div>
    </div>
    <div class="hero-photo">
      <picture><source media="(min-width:1000px)" srcset="images/33607c6a.jpg" width="960" height="640"><img src="images/hero-sign.jpg" alt="정관고려한의원 2층 간판" width="480" height="500" fetchpriority="high"></picture>
    </div>
  </div>
  <div class="hero-info">
    <div class="wrap">
      <ul>
        <li><a href="#hours">{ic("clock")}<span><b>진료시간</b></span></a></li>
        <li><a href="#visit">{ic("pin")}<span><b>오시는 길</b></span></a></li>
        <li><a href="#parking">{ic("park")}<span><b>주차 안내</b></span></a></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec" id="area">
  <div class="wrap">
    <p class="eyebrow">01. 어떤 증상으로 오셨나요?</p>
    <h2>주요 진료 분야</h2>
    <p class="lead"><b class="lead-em">한방재활의학과 전문의</b>가 통증이 생긴 원인부터 살펴 진료합니다. 특히 교통사고 후유증을 전문적으로 봅니다.</p>
    <div class="areas">{cards}</div>
{tv_sheet("tv-traffic", "교통사고 후유증", TV_TRAFFIC, "", "종합편 · 연재", "종합편에 전체 내용을, 연재에서 한 편씩 나누어 안내합니다.")}{tv_sheet("tv-spine", "허리·목디스크", TV_SPINE, TV_SPINE_TOPIC, "칼럼 · 방송 출연분", "칼럼은 홈페이지에서, 방송 출연분은 네이버 블로그에서 열립니다.")}{tv_sheet("tv-boyak", "보약 처방", TV_BOYAK, TV_BOYAK_SERIES)}{tv_sheet("tv-muscle", "근육통·관절통", COL_MUSCLE, COL_MUSCLE_TOPIC, "건강 칼럼", "원장이 직접 쓴 칼럼으로 이동합니다.")}
  </div>
</section>

<section class="sec" id="about">
  <div class="wrap">
    <div class="about">
      <div>
        <p class="eyebrow">02. 한의원 소개</p>
        <h2>오래된 이웃같은<br>동네 한의원입니다</h2>
        <p class="lead">2010년 정관 최초로 개원해 오랜 시간 정관 주민의 건강을 지켜 왔습니다. 오래된 이웃처럼 편하게 들르실 수 있는 한의원을 지향합니다.</p>
        <a class="btn-dark" href="#doctor">원장 소개 보기{ic("chev")}</a>
        <a class="ab-more" href="about.html">한의원 소개 자세히 보기</a>
      </div>
      <figure class="about-fig">
        <img src="images/74aee4ac.jpg" alt="정관고려한의원 접수 데스크와 대기실" width="960" height="640">
        <figcaption>2010년부터 같은 자리에서</figcaption>
      </figure>
    </div>
    <ul class="reasons">
      <li>{ic("door")}<b>예약 없이 언제든</b><p>전화 예약 없이 편한 시간에 들러 진료받으세요.</p></li>
      <li>{ic("heart")}<b>안 아프게 놓는 침</b><p>침이 무서운 분도 걱정 마세요. 미리 말씀하시면 더 안 아프게 시술합니다.</p></li>
      <li>{ic("home")}<b>2010년부터 함께한 한의원</b><p>정관 최초의 한의원으로 오랜 시간 정관 주민과 함께해 왔습니다.</p></li>
      <li>{ic("wallet")}<b>합리적인 비용</b><p>오래된 이웃 같은 한의원을 표방하므로, 치료 비용이 부담스럽지 않게 신경 씁니다.</p></li>
    </ul>
    <div class="gallery">
      <div class="gal-head">
        <div><h3>한의원 둘러보기</h3><p>사진을 좌우로 밀어서 직접 돌려 보세요</p></div>
        <div class="gal-btns"><button type="button" data-spin="prev" aria-label="이전 사진">{ic("chev-l")}</button><button type="button" data-spin="next" aria-label="다음 사진">{ic("chev")}</button></div>
      </div>
      {gal}
      <p class="spin-cap" aria-hidden="true"></p>
    </div>
  </div>
</section>

<section class="sec" id="doctor">
  <div class="wrap">
    <div class="doc">
      <header class="doc-head">
        <p class="eyebrow">03. 원장 소개</p>
        <h2 class="doc-title"><small>대표원장</small>박장우</h2>
        <ul class="doc-creds">
          <li>{ic("award")}한의학박사</li>
          <li>{ic("award")}한방재활의학과 전문의</li>
        </ul>
      </header>
      <div class="doc-photo"><img src="images/director-portrait.jpg" alt="정관고려한의원 대표원장 박장우 한의학박사" width="900" height="878" loading="lazy"></div>
      <div class="doc-body">
        <h3 class="doc-sub">약력</h3>
        <ul class="career">
          <li>대전대 한의학과 및 동대학원 졸업 (<em>한의학박사</em> 취득)</li>
          <li>대전대 부속 대전한방병원 일반수련의 및 전문수련의 (<em>한방재활의학과 전문의</em> 취득)</li>
          <li class="w500"><span class="gold">한의사 전문의 국가고시 전국 차석</span><small>한방재활의학과</small></li>
          <li>前) 자생한방병원 일산분원 척추디스크센터 및 관절센터 진료원장</li>
          <li class="now">現) 정관고려한의원 대표원장</li>
        </ul>
        <div class="socs">
          <h3 class="doc-sub">학회 활동</h3>
          <ul><li>한방재활의학과학회 평생회원</li><li>척추신경추나학회 정회원</li><li>대한약침학회 정회원</li><li>한의통증제형학회 정회원</li><li>한국 시리악스 학회 정회원</li></ul>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="treatment">
  <div class="wrap">
    <p class="eyebrow">04. 치료 방법</p>
    <h2>상태에 맞춰 함께 쓰는 치료</h2>
    <p class="lead">한 가지 치료만 고집하지 않고, 통증의 원인과 회복 단계에 맞춰 필요한 치료를 골라 함께 씁니다.</p>
    <div class="tx">{tx}</div>
  </div>
</section>

<section class="sec" id="column">
  <div class="wrap colwrap">
    <div>
      <p class="eyebrow">05. 칼럼 및 에세이</p>
      <h2>진료실에서 나눈 이야기를<br>칼럼과 에세이로 씁니다</h2>
      <p class="lead">어렵게 느껴지는 통증 이야기는 그림과 표로 쉽게 정리한 칼럼으로, 진료하며 품어 온 생각은 에세이로 전합니다.</p>
      <a class="btn-dark" href="{BLOG}" target="_blank" rel="noopener" style="margin-top:22px">블로그에서 더 보기{ic("chev")}</a>
    </div>
    <div class="col-list">
    <a class="colcard" href="column-21.html">
      <img src="images/column-21-hero.jpg" alt="부항요법 · 부항 자국이 진하면 나쁜 피가 많은 걸까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 부항요법</span>
        <h3>부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요? — 부항 자국이 생기는 이유와 흔한 오해</h3>
        <p>"원장님, 여기는 왜 이렇게 시커멓게 됐어요?" 부항 자국이 생기는 원리, 건식부항과 습식부항의 차이, 습식부항에서 나온 피의 정체, 알맞은 부항 시간을 정리했습니다.</p>
        <time datetime="2026-12-18">2026.12.18</time>
      </div>
    </a>
    <a class="colcard" href="column-20.html">
      <img src="images/column-20-hero.jpg" alt="무릎 관절염 · 무릎 관절염, 꼭 수술해야 하나요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 무릎 관절염</span>
        <h3>무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법</h3>
        <p>"원장님, 연골이 닳았다는데 꼭 수술해야 하나요?" 치료 기간, 아플 때 걷기 운동, 무릎에 찬 물, 집에서 하는 무릎 관리, 주사와 수술을 생각할 때까지 하나씩 답했습니다.</p>
        <time datetime="2026-12-17">2026.12.17</time>
      </div>
    </a>
    <a class="colcard" href="column-19.html">
      <img src="images/column-19-hero.jpg" alt="뒷머리 두통 · 뒷머리가 찌릿찌릿, 머리 속 문제일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 뒷머리 두통</span>
        <h3>뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지</h3>
        <p>"혹시 머리 속에 뭐가 생긴 건 아닐까요?" 근육성 두통, 후두신경통, 경추성 두통, 감기 두통의 특징과 먼저 병원에 가야 하는 신호, 두통약을 드실 때 조심할 점을 정리했습니다.</p>
        <time datetime="2026-12-15">2026.12.15</time>
      </div>
    </a>
    <a class="colcard" href="column-18.html">
      <img src="images/column-18-hero.jpg" alt="목디스크 예방 · 목디스크 예방을 위한 5가지 생활습관" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 목디스크 예방</span>
        <h3>목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법</h3>
        <p>"원장님, 다시 안 아프려면 평소에 뭘 조심해야 해요?" 고개 숙이는 시간 줄이기, 컴퓨터·소파 자세, 자세 자주 바꾸기, 내 목에 맞는 베개, 목·어깨 근육 운동까지 정리했습니다.</p>
        <time datetime="2026-12-14">2026.12.14</time>
      </div>
    </a>
    <a class="colcard" href="column-17.html">
      <img src="images/column-17-hero.jpg" alt="목디스크 · 목과 등통증이 팔까지 내려가면 목디스크일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 목디스크</span>
        <h3>목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지</h3>
        <p>"한 달째 뒷목이 뻐근했는데, 요 며칠은 팔까지 찌릿찌릿합니다." 목디스크의 대표 증상, 수술을 미루면 안 되는 신호, 회복 기간과 좋아지는 신호, 디스크 위치별로 팔 저린 곳을 정리했습니다.</p>
        <time datetime="2026-12-12">2026.12.12</time>
      </div>
    </a>
    <a class="colcard" href="column-16.html">
      <img src="images/column-16-hero.jpg" alt="수족냉증 2편 · 평생 손이 찼는데, 괜찮을까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 수족냉증 2부</span>
        <h3>평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호</h3>
        <p>"원장님, 나이 들어서도 손발이 차요" 어르신 냉증이 젊은 분들과 다른 점, 신경·허리·혈관·약이 원인인 냉증 구별법, 꼭 살펴봐야 할 신호와 생활 습관을 정리했습니다.</p>
        <time datetime="2026-12-10">2026.12.10</time>
      </div>
    </a>
    <a class="colcard" href="column-15.html">
      <img src="images/column-15-hero.jpg" alt="수족냉증 1편 · 검사는 괜찮다는데, 손발은 왜 찰까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 수족냉증 1부</span>
        <h3>검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요</h3>
        <p>"원장님, 저는 왜 이렇게 손발이 찰까요?" 젊은 분들의 손발이 찬 이유, 병원 진료가 필요한 신호, 냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관을 정리했습니다.</p>
        <time datetime="2026-12-09">2026.12.09</time>
      </div>
    </a>
    <a class="colcard" href="column-14.html">
      <img src="images/column-14-hero.jpg" alt="발목염좌 · 발목 삐면 인대가 늘어난 건가요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 발목염좌</span>
        <h3>발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다</h3>
        <p>"원장님, 침 몇 번 맞으면 낫죠?" 발목염좌 3단계와 회복 기간, 엑스레이가 필요한 경우, 처음 일주일 관리법과 침 치료의 역할, 다시 삐지 않는 법을 정리했습니다.</p>
        <time datetime="2026-12-07">2026.12.07</time>
      </div>
    </a>
    <a class="colcard" href="column-13.html">
      <img src="images/column-13-hero.jpg" alt="테니스엘보 · 테니스엘보, 왜 자꾸 도질까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 테니스엘보</span>
        <h3>테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료</h3>
        <p>"원장님, 주사도 맞았는데 또 아파요" 테니스엘보가 오래가고 자꾸 도지는 이유, 주사와 침·전침 치료의 연구 결과, 회복 기간과 집에서 하는 운동을 정리했습니다.</p>
        <time datetime="2026-12-03">2026.12.03</time>
      </div>
    </a>
    <a class="colcard" href="column-12.html">
      <img src="images/column-12-hero.jpg" alt="손떨림 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 손떨림</span>
        <h3>젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다</h3>
        <p>"원장님, 요새 손이 자꾸 떨리는데요… 큰 병은 아니지요?" 쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이, 집에서 해 보는 확인법과 생활 요령을 정리했습니다.</p>
        <time datetime="2026-12-01">2026.12.01</time>
      </div>
    </a>
    <a class="colcard" href="column-11.html">
      <img src="images/column-11-hero.jpg" alt="급성 요통 · 허리 삐끗했는데, 왜 다음 날 더 아플까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 급성 요통</span>
        <h3>허리 삐끗했는데, 왜 다음 날 더 아플까요? — 허리 '뜨끔' 뒤 처음 며칠은 이렇게 흘러갑니다</h3>
        <p>"원장님, 어제 허리를 삐끗했는데 오늘은 더 아파요." 처음 2~3일이 더 아픈 이유와 침 치료 경과, 처음 며칠 집에서 지내는 법을 정리했습니다.</p>
        <time datetime="2026-11-26">2026.11.26</time>
      </div>
    </a>
    <a class="colcard" href="column-10.html">
      <img src="images/column-10-hero.jpg" alt="요통 예방 · 요통을 예방하는 습관 3가지" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 요통 예방</span>
        <h3>요통을 예방하는 습관 3가지 — 오래 앉지 않기, 바른 자세, 체중 관리</h3>
        <p>"원장님, 허리 안 아프려면 뭘 조심해야 하나요?" 진료실에서 늘 하는 단골 잔소리, 505법칙과 바른 자세, 체중 관리, 운동하는 때를 정리했습니다.</p>
        <time datetime="2026-11-25">2026.11.25</time>
      </div>
    </a>
    <a class="colcard" href="column-9.html">
      <img src="images/column-9-hero.jpg" alt="허리디스크 · 허리디스크, 꼭 수술해야 하나요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 허리디스크</span>
        <h3>허리디스크, 꼭 수술해야 하나요? 치료 기간과 좋아지는 신호</h3>
        <p>"원장님, 디스크가 터졌대요." 허리디스크는 대부분 수술 없이 좋아집니다. 수술이 필요한 경우와 치료 기간, 좋아지는 신호를 정리했습니다.</p>
        <time datetime="2026-11-23">2026.11.23</time>
      </div>
    </a>
    <a class="colcard" href="column-8.html">
      <img src="images/column-8-hero.jpg" alt="회전근개 파열 · 어깨 힘줄이 찢어졌대요" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 회전근개 파열</span>
        <h3>어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요? 치료방법과 회복기간</h3>
        <p>"원장님, 꼭 수술해야 하나요?" 회전근개 부분 파열의 수술 여부와 치료 기간, 재활운동과 침치료, 집에서 하는 단계별 어깨 운동을 정리했습니다.</p>
        <time datetime="2026-11-21">2026.11.21</time>
      </div>
    </a>
    <a class="colcard" href="column-7.html">
      <img src="images/column-7-hero.jpg" alt="얼굴 떨림·저림 · 얼굴이 떨리고 저릴 때" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 얼굴 떨림·저림</span>
        <h3>얼굴이 떨리고 저릴 때, 걱정해야 할까요? (눈꺼풀 떨림, 안면경련, 구안와사, 뇌졸중 신호)</h3>
        <p>대부분은 피곤해서 생기는 떨림이지만, 서둘러야 할 신호도 있습니다. 걱정하지 않아도 될 떨림과 바로 119를 불러야 할 신호를 구분해 정리했습니다.</p>
        <time datetime="2026-11-19">2026.11.19</time>
      </div>
    </a>
    <a class="colcard" href="column-6.html">
      <img src="images/column-6-hero.jpg" alt="침 치료 원리 · 침은 어떻게 통증을 줄일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 침 치료 원리</span>
        <h3>침 치료 원리, 과학적으로 쉽게 설명드립니다 (관문조절설, 엔도르핀, 전침)</h3>
        <p>"원장님, 침은 어떻게 해서 낫는 거예요?" 고교생 환자의 질문에서 시작해, 침이 통증을 줄이는 네 가지 원리를 쉽게 풀었습니다.</p>
        <time datetime="2026-11-17">2026.11.17</time>
      </div>
    </a>
    <a class="colcard" href="column-5.html">
      <img src="images/column-5-hero.jpg" alt="목 담결림 · 자고 일어났더니 목이 안 돌아가요" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 목 담결림</span>
        <h3>자고 일어났더니 목이 안 돌아가요 (목 담결림·낙침)</h3>
        <p>목 담결림이 생기는 네 가지 이유, 그냥 둘 때와 침치료를 받을 때의 경과, 빨리 회복하는 법과 바로 진료가 필요한 경우를 정리했습니다.</p>
        <time datetime="2026-11-10">2026.11.10</time>
      </div>
    </a>
    <a class="colcard" href="column-4.html">
      <img src="images/column-4-hero.jpg" alt="야간 다리 경련 · 자다가 종아리에 쥐가 나요" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 야간 다리 경련</span>
        <h3>자다가 종아리에 쥐가 나요 (야간 하지 경련의 원인과 대처법)</h3>
        <p>밤에 종아리에 쥐가 나는 이유와 잘 생기는 조건, 중풍과 구별하는 법, 쥐가 났을 때 대처법 4가지와 예방 스트레칭을 정리했습니다.</p>
        <time datetime="2026-11-08">2026.11.08</time>
      </div>
    </a>
    <a class="colcard" href="column-3.html">
      <img src="images/column-3-hero.jpg" alt="오십견·어깨 통증 · 어깨가 아프면 다 오십견일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 오십견·어깨 통증</span>
        <h3>어깨가 아프면 다 오십견일까요? (오십견의 특징과 운동법)</h3>
        <p>어깨가 아프다고 다 오십견은 아닙니다. 혼동하기 쉬운 질환과 자가감별법, 경과와 치료, 집에서 하는 운동 6가지를 정리했습니다.</p>
        <time datetime="2026-11-04">2026.11.04</time>
      </div>
    </a>
    <a class="colcard" href="column-2.html">
      <img src="images/column-2-hero.jpg" alt="원장 칼럼 · 침 한방에 낫게 해주소~ · 근육통, 회복 속도를 결정하는 4가지 요인" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 근육통</span>
        <h3>"침 한방에 낫게 <span class="nw">해주소~"</span> 근육통 회복 속도를 결정하는 네가지 요인</h3>
        <p>같은 치료를 받아도 빨리 낫는 분과 더디 낫는 분이 있습니다. 그 차이를 만드는 네 가지 요인을 쉽게 풀었습니다.</p>
        <time datetime="2026-11-01">2026.11.01</time>
      </div>
    </a>
    <a class="colcard" href="essay-4.html">
      <img src="images/essay-4-hero.jpg" alt="에세이 04 · 불은 그대로인데 사이렌만 끄고 있지는 않습니까?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip chip-essay">에세이</span>
        <h3>불은 그대로인데 사이렌만 끄고 있지는 않습니까?</h3>
        <p>통증주사에 익숙해진 시대, 침을 놓는 한의사의 마음. 통증이 사라졌다고 손상된 조직까지 다 나은 것은 아닙니다.</p>
        <time datetime="2026-10-31">2026.10.31</time>
      </div>
    </a>
    <a class="colcard" href="essay-3.html">
      <img src="images/essay-3-hero.jpg" alt="에세이 · 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip chip-essay">에세이</span>
        <h3>몸은 쉬라고 하는데, 삶은 멈출 수 없을 때</h3>
        <p>"원장님, 일을 좀 쉬면 나을까요?" 아픔을 참아가며 일하는 분들을 위한 과사용 증후군 이야기입니다.</p>
        <time datetime="2026-10-30">2026.10.30</time>
      </div>
    </a>
    <a class="colcard" href="essay-2.html">
      <img src="images/essay-2-hero.jpg" alt="에세이 02 · 내 몸 안의 의사를 믿는다는 것" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip chip-essay">에세이</span>
        <h3>내 몸 안의 의사를 믿는다는 것</h3>
        <p>허리가 아파도, 어깨가 아파도 진통제. 우리는 왜 통증을 없애는 데만 익숙해졌을까요? 통증은 몸이 보내는 편지입니다.</p>
        <time datetime="2026-10-28">2026.10.28</time>
      </div>
    </a>
    <a class="colcard" href="column-1.html">
      <img src="images/column-1-hero.jpg" alt="삐끗했는데 왜 이렇게 오래 가죠? 근육 1~4주, 인대 2~8주, 힘줄 6주~3개월" width="800" height="800" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 근육·인대·힘줄</span>
        <h3>삐끗했는데 왜 이렇게 오래 가죠? 근육·인대·힘줄 손상의 회복 이야기</h3>
        <p>똑같이 "삐끗했다"고 오셨는데 어떤 분은 1~2주 만에, 어떤 분은 석 달이 지나도 아픕니다. 차이는 어느 조직을 다쳤느냐에 있습니다.</p>
        <time datetime="2026-10-24">2026.10.24</time>
      </div>
    </a>
    </div>
  </div>
</section>

<section class="sec" id="media">
  <div class="wrap">
    <p class="eyebrow">06. 방송 출연</p>
    <h2>방송으로 전한 한의학 이야기</h2>
    <div class="media">{media}</div>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap faqgrid">
    <div>
      <p class="eyebrow">07. 자주 묻는 질문</p>
      <h2>처음 오시는 분들이<br>많이 물어보세요</h2>
      <p class="lead">궁금한 점이 더 있으시면 편하게 전화 주세요.</p>
    </div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="sec hrs-sec" id="time">
  <div class="wrap">
    <p class="eyebrow">08. 진료시간</p>
    <h2>진료시간 안내</h2>
    <p class="lead">예약 없이 진료시간 안에 편하게 오시면 됩니다.</p>
    <div class="hrs-grid">
      <div class="hrs-card" id="hours">
        <dl class="hrs">
          <div class="hrs-row main"><dt>평일 <small>월 – 금</small></dt><dd class="big"><span class="ap">오전</span><b>9:00</b><span class="tl">~</span><span class="ap">오후</span><b>7:00</b></dd></div>
          <div class="hrs-row sub"><dt>점심시간</dt><dd>오후 1:00 – 2:00</dd></div>
          <div class="hrs-row main"><dt>토요일</dt><dd class="big"><span class="ap">오전</span><b>9:00</b><span class="tl">~</span><span class="ap">오후</span><b>1:00</b></dd></div>
          <div class="hrs-row off"><dt>일요일 · 공휴일</dt><dd>휴진</dd></div>
        </dl>
      </div>
      <div class="hrs-side">
        <ul class="hrs-notes">
          <li>예약 없이 오셔도 진료받으실 수 있습니다.</li>
          <li>점심시간(오후 1시 – 2시)에는 진료하지 않습니다.</li>
          <li>토요일은 오후 1시까지 진료합니다.</li>
        </ul>
        <a class="more" href="https://blog.naver.com/jgkorea8275/223272913722" target="_blank" rel="noopener">진료시간 안내 자세히 보기{ic("chev")}</a>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="visit">
  <div class="wrap">
    <p class="eyebrow">09. 오시는 길</p>
    <h2>예약 없이, 편하게 오세요</h2>
    <div class="visit">
      <div class="vmap-wrap">
        <p class="map-cap">{ic("pin")}약도</p>
        <a class="vmap is-map" href="{KMAP}" target="_blank" rel="noopener" aria-label="정관고려한의원 약도 – 카카오맵에서 크게 보기">
          <img src="images/map.png" alt="정관고려한의원 약도: 정관4로 37, 제일프라자 파리바게뜨 건물 2층. 정관로와 정관4로 교차로 동쪽, 정관 주민자치회관 건너편이며 한의원 앞에 버스정류장이 있습니다." width="1600" height="1229" loading="lazy">
        </a>
        <a class="vmap-open" href="{KMAP}" target="_blank" rel="noopener">카카오맵 바로보기{ic("ext")}</a>
        {KAKAO_EMBED}
      </div>
      <ul class="vinfo">
        <li id="parking">{ic("park")}<div><h3>주차</h3>
          <p>한의원 건물에 지하주차장이 있습니다. 자리가 없을 때는 정관성당 맞은편 블록 끝 무료 주차장을 이용해 주세요.</p>
          <details class="park"><summary>주차장 위치 사진 보기{ic("down")}</summary><img src="images/parking.jpg" alt="주차장 안내: 주차장1 한의원 건물 지하1층, 주차장2 정관성당 건너편 무료 공영주차장 위치와 사진" width="800" height="1453" loading="lazy"></details>
        </div></li>
        <li>{ic("pin")}<div><h3>주소</h3><p>{ADDR} 정관고려한의원</p></div></li>
        <li>{ic("phone")}<div><h3>전화</h3><a class="tel" href="{TEL_HREF}">{TEL}</a></div></li>
      </ul>
    </div>
  </div>
</section>

<section class="blog-sec">
  <div class="wrap">
    <a class="blog" href="{BLOG}" target="_blank" rel="noopener">
      <div><small>OFFICIAL BLOG</small><b>정관고려한의원 공식 블로그</b><p>진료 이야기와 건강 정보, 방송 출연 소식을 더 자세히 만나 보세요.</p></div>
      <span class="btn-gold">블로그 바로가기{ic("ext")}</span>
    </a>
  </div>
</section>
</main>
{footer()}
{dock()}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

# ---------------------------------------------------------------- column 1
ART_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "삐끗했는데 왜 이렇게 오래 가죠? 근육·인대·힘줄 손상의 회복 이야기", "datePublished": "2026-10-24", "image": ["https://jgkorea8275.co.kr/images/column-1-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-1.html", "author": {"@type": "Organization", "name": "정관고려한의원", "url": "https://jgkorea8275.co.kr/"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
CRUMB_LD = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "건강 칼럼", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "삐끗했는데 왜 이렇게 오래 가죠?", "item": "https://jgkorea8275.co.kr/column-1.html"}]}

def column1():
    desc = '삐끗한 뒤 회복 기간은 근육 1~4주, 인대 2~8주, 힘줄 6주~3개월. 다친 조직에 따라 다른 이유를 정관고려한의원이 정리했습니다.'
    title = '삐끗했는데 왜 이렇게 오래 가죠? 근육·인대·힘줄 손상의 회복 이야기'
    chk = lambda s: f'<li>{ic("check")}<span>{s}</span></li>'
    toc = [('s1', "같은 '삐끗'인데 회복 기간은 왜 다를까요?"), ('s2', '근육·인대·힘줄은 어떻게 다를까요?'), ('s3', '회복 속도, 한눈에 비교하기'),
           ('s4', '1. 근육 손상'), ('s5', '2. 인대 손상'), ('s6', '3. 힘줄 손상'), ('s7', '통증이 사라졌다고 다 나은 것은 아닙니다'), ('s8', '마치며')]
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="https://jgkorea8275.co.kr/column-1.html">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://jgkorea8275.co.kr/column-1.html">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-1-hero.jpg">
<meta property="og:image:width" content="800">
<meta property="og:image:height" content="800">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-1-hero.jpg">
<meta property="article:published_time" content="2026-10-24">
<script type="application/ld+json">{json.dumps(ART_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(CRUMB_LD, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">근육·인대·힘줄</span>
    <h1>{title}</h1>
    <p class="art-meta"><span><time datetime="2026-10-24">2026.10.24</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('근육·인대·힘줄의 회복 기간이 서로 다른 이유')}
      {chk('조직별로 진료실에서 자주 보는 질환')}
      {chk('통증이 사라진 뒤에도 지켜야 할 생활 수칙')}
      {chk('바로 영상 검사를 받아야 하는 위험 신호')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-1-hero.jpg" alt="삐끗했는데 왜 이렇게 오래 가죠? 다친 곳에 따라 회복 기간이 다른 이유 - 근육 1~4주, 인대 2~8주, 힘줄 6주~3개월" width="800" height="800"></figure>

    <h2 id="s1">같은 '삐끗'인데 회복 기간은 왜 다를까요?</h2>
    <p>똑같이 "삐끗했다"고 오셨는데, 어떤 분은 1~2주 만에 털고 일어나고 어떤 분은 석 달이 지나도 아프다고 하십니다. 차이는 대부분 <b>어느 조직을 다쳤느냐</b>에 있습니다.</p>
    <p>우리 몸을 움직이는 연부조직은 크게 <b>근육, 인대, 힘줄(건)</b> 세 가지입니다. 이 셋은 피가 도는 정도와 사용되는 방식이 달라서 회복 속도도 크게 다릅니다.</p>
    <p>오늘은 각 조직이 왜 다르게 낫는지, 진료실에서 자주 보는 질환은 무엇인지 그림과 표로 정리해 보겠습니다.</p>

    <h2 id="s2">근육·인대·힘줄은 어떻게 다를까요?</h2>
    <figure><img src="images/column-1-structure.jpg" alt="근육, 인대, 힘줄 구조 비교" width="1080" height="2325" loading="lazy"><figcaption>근육·인대·힘줄의 구조와 혈액 공급 비교</figcaption></figure>
    <p>조직이 회복하려면 피를 통해 산소와 영양분이 공급되어야 합니다. 혈관이 풍부한 근육은 빨리 낫고, 혈관이 적은 인대와 힘줄은 오래 걸립니다.</p>
    <p>인대와 힘줄의 혈액 공급은 비슷하지만, <b><u>힘줄은 반복 사용으로 조금씩 상하고 일상에서 계속 쓰게 되어 가장 오래 갑니다.</u></b></p>

    <h2 id="s3">회복 속도, 한눈에 비교하기</h2>
    <figure><img src="images/column-1-curve.jpg" alt="근육, 인대, 힘줄 회복 곡선" width="1080" height="1680" loading="lazy"><figcaption>다친 뒤 시간에 따른 조직별 회복 정도</figcaption></figure>
    <p>위 그래프는 다친 뒤 시간이 지나면서 조직이 얼마나 회복되는지를 보여줍니다. 근육은 한 달이면 거의 회복되지만, 힘줄은 넉 달이 지나도 곡선이 계속 올라가는 중입니다.</p>
    <figure><img src="images/column-1-compare.jpg" alt="근육·인대·힘줄 한눈에 비교. 근육: 몸을 움직임, 혈액 공급 풍부, 회복 1~4주(심하면 2개월), 대표 질환 담 결림·허리 근육 염좌·종아리·햄스트링 손상. 인대: 뼈와 뼈를 이어 관절을 잡아줌, 혈액 공급 적음, 회복 2~8주(파열 시 3개월 이상), 대표 질환 발목 염좌·무릎 내측측부인대 손상·손목·손가락 염좌. 힘줄: 근육을 뼈에 붙임, 혈액 공급 적음, 회복 6주~3개월(만성은 6개월 이상), 대표 질환 테니스엘보·회전근개 건병증·아킬레스건염·슬개건염." width="1080" height="2292" loading="lazy"></figure>
    <p>표처럼 <b>테니스엘보</b>와 <b>아킬레스건염</b>은 힘줄의 문제이기 때문에, 부위가 작고 단순해 보여도 가장 오래가는 질환입니다.</p>

    <h2 id="s4"><span class="num">1. 근육 손상</span>: 가장 빨리 낫지만, 방심하면 다시 다칩니다</h2>
    <p>근육은 혈관이 촘촘하게 들어차 있어 세 조직 중 가장 빨리 회복됩니다. 가벼운 손상은 대개 1~4주, 근섬유가 일부 찢어진 경우에도 보통 <b>2개월 안</b>에 일상으로 돌아옵니다.</p>
    <p>진료실에서 자주 보는 근육 손상은 다음과 같습니다.</p>
    <figure><img src="images/column-1-muscle.jpg" alt="근육 손상의 흔한 예: 담 결림, 허리 근육 염좌, 종아리 근육 손상, 햄스트링 손상" width="1080" height="1530" loading="lazy"><figcaption>담 결림, 허리 근육 염좌, 종아리 근육 손상, 햄스트링 손상</figcaption></figure>
    <p>주의할 점은 <b>재발</b>입니다. 통증이 빨리 줄다 보니 예전처럼 운동하다가 같은 자리를 다시 다치는 경우가 많습니다. 특히 햄스트링은 재손상이 잦은 부위로 알려져 있어, 통증이 없어진 뒤에도 스트레칭과 근력 운동으로 마무리하는 것이 중요합니다.</p>

    <h2 id="s5"><span class="num">2. 인대 손상</span>: 통증은 몇 주, 튼튼해지기까지는 몇 달</h2>
    <p>인대는 뼈와 뼈를 이어 관절이 엉뚱한 방향으로 꺾이지 않게 잡아 주는 끈입니다. 근육보다 혈액 공급이 적어서, 붓기와 통증은 몇 주면 가라앉아도 인대가 원래의 튼튼함을 되찾기까지는 <b>수개월</b>이 걸립니다.</p>
    <p>인대 손상은 정도에 따라 세 단계로 나눕니다.</p>
    <figure><img src="images/column-1-ligament.jpg" alt="인대 손상 단계별 회복 기간: 1도 1~3주, 2도 3~8주, 3도 3개월 이상" width="1080" height="1330" loading="lazy"><figcaption>인대 손상 단계별 회복 기간 · 1도 1~3주, 2도 3~8주, 3도 3개월 이상</figcaption></figure>
    <p>진료실에서 자주 보는 인대 손상은 이렇습니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span><b>발목 염좌</b> · 계단이나 길에서 발목이 안쪽으로 꺾이며 바깥쪽 인대가 다칩니다. 가장 흔한 인대 손상입니다.</span></li>
      <li>{ic("check")}<span><b>무릎 내측측부인대 손상</b> · 운동 중 무릎이 바깥쪽으로 꺾일 때 무릎 안쪽에 통증이 생깁니다.</span></li>
      <li>{ic("check")}<span><b>손목·손가락 염좌</b> · 넘어지며 손을 짚거나, 공에 손가락이 부딪혀 생깁니다.</span></li>
    </ul>
    <p>발목 염좌는 "그냥 삔 것"으로 여겨 대충 넘기기 쉽습니다. 하지만 충분히 회복되지 않으면 같은 발목을 반복해서 삐는 <b>만성 발목 불안정성</b>으로 이어질 수 있습니다. 초기에는 보호하고, 붓기가 빠진 뒤에는 균형 운동과 발목 근력 운동을 해야 합니다.</p>

    <h2 id="s6"><span class="num">3. 힘줄 손상</span>: 셋 중 회복이 가장 느립니다.</h2>
    <p>힘줄은 근육 끝이 뼈에 붙는 단단한 끈입니다.<br><b>인대처럼 혈액 공급이 적은 데다, 일상 생활에서 계속 부하를 받게 됩니다.</b><br>그래서 회복이 가장 느려 보통 <b>6주~3개월</b>, 오래 끌어 만성이 된 경우는 <b>6개월 이상</b> 걸리기도 합니다.</p>
    <p>힘줄 문제는 한 번에 크게 다치기보다 <b>같은 동작을 반복</b>하며 조금씩 상하는 경우가 대부분입니다.<br>염증보다 힘줄 조직이 약해지는 변성(건병증)이 중심이라, <b><u>원인 동작을 계속하는 한 잘 낫지 않습니다.</u></b></p>
    <figure><img src="images/column-1-tendon2.jpg" alt="진료실에서 자주 보는 힘줄 질환: 테니스엘보(외측상과염, 팔꿈치 바깥쪽), 골프엘보(내측상과염, 팔꿈치 안쪽), 회전근개 건병증(어깨), 아킬레스건염(발뒤꿈치 위), 슬개건염(점퍼스 니, 무릎 앞쪽)" width="1080" height="1746" loading="lazy"><figcaption>테니스엘보, 골프엘보, 회전근개 건병증, 아킬레스건염, 슬개건염</figcaption></figure>
    <p>힘줄은 무조건 쉬게 하면 오히려 약해집니다. 통증이 심한 시기를 넘기면 <b>아프지 않은 범위에서 조금씩 부하</b>를 늘리는 운동이 회복을 돕습니다. <b>원인이 된 반복 동작을 줄이는 것</b>도 치료만큼 중요합니다.</p>

    <h2 id="s7">통증이 사라졌다고 다 나은 것은 아닙니다</h2>
    <p>세 조직 모두 <b>통증이 먼저 줄고, 조직의 회복은 그 뒤에도 계속</b>됩니다. 위 그래프에서 인대와 힘줄의 곡선이 한참 뒤에야 100%에 가까워지는 이유입니다. "이제 안 아프니 됐다" 하고 치료를 멈추거나 무리하면 재발이나 만성화로 이어지기 쉽습니다.</p>
    <p>회복을 돕는 생활 수칙입니다.</p>
    <ol class="steps">
      <li><b>초기 2~3일은 보호하기</b><br>붓고 열감이 있으면 무리하지 말고, 아픈 동작을 피합니다.</li>
      <li><b>통증이 가라앉으면 조금씩 움직이기</b><br>완전히 쉬는 기간이 길수록 근력과 관절 움직임이 떨어집니다.</li>
      <li><b>원인 동작 줄이기</b><br>특히 힘줄 질환은 반복 동작을 줄이지 않으면 잘 낫지 않습니다.</li>
      <li><b>마무리 운동</b><br>통증이 없어진 뒤에도 스트레칭, 근력, 균형 운동으로 재발을 막습니다.</li>
    </ol>
    <p>한의원에서는 손상 조직과 회복 단계에 맞춰 <b>침, 약침, 부항, 뜸, 물리치료</b> 등을 병행해 통증을 줄이고 회복을 돕습니다. 손상 부위와 정도에 따라 치료 횟수와 기간이 달라지므로, 진료 때 안내드린 일정을 지켜 주시는 것이 가장 중요합니다.</p>

    <h2 id="s8">마치며</h2>
    <p>정리하면 <b>근육은 빠르게, 인대는 중간, 힘줄은 가장 느리게</b> 회복됩니다. 같은 "삐끗"이라도 어디를 다쳤는지에 따라 치료 계획이 달라지니, 통증이 1~2주 넘게 이어지거나 붓기·멍이 심하면 꼭 진료를 받아 보시길 권합니다.</p>
    <div class="warn" role="note">{ic("alert")}<p><b>이럴 때는 영상 검사를 먼저 받으세요.</b> 관절이 흔들리거나, 체중을 전혀 싣지 못하거나, "뚝" 소리와 함께 힘이 빠졌다면 골절이나 완전 파열일 수 있습니다.</p></div>
    <p class="tags"><span>#정관한의원</span><span>#정관고려한의원</span><span>#정관인대</span><span>#정관근육통</span><span>#정관발목</span><span>#정관테니스엘보</span><span>#정관회전근개</span><span>#인대힘줄발목</span></p>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224452067401" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="진료 분야 바로가기">
    <h2>관련 진료 분야</h2>
    <ul>
      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>
      <li><a href="index.html#area">근육통·관절통{ic("chev")}</a></li>
      <li><a href="index.html#area">담결림{ic("chev")}</a></li>
      <li><a href="index.html#treatment">약침·부항·뜸{ic("chev")}</a></li>
      <li><a href="index.html#doctor">원장 소개{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

ESSAY2_URL = 'https://jgkorea8275.co.kr/essay-2.html'
ESSAY2_TITLE = '내 몸 안의 의사를 믿는다는 것'
ESSAY2_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "내 몸 안의 의사를 믿는다는 것 — 우리는 왜 통증을 없애는 데만 익숙해졌을까요", "datePublished": "2026-10-28", "image": ["https://jgkorea8275.co.kr/images/essay-2-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/essay-2.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한방재활의학과 전문의, 한의학박사"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
ESSAY2_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "내 몸 안의 의사를 믿는다는 것", "item": "https://jgkorea8275.co.kr/essay-2.html"}]}

def essay2():
    title = ESSAY2_TITLE
    desc = '우리는 왜 통증을 없애는 데만 익숙해졌을까요? 통증은 몸이 보내는 편지입니다. 한방재활의학과 전문의 박장우 원장의 에세이.'
    toc = [('e1', '우리는 왜 통증을 없애는 데만 익숙해졌을까요?'), ('e2', '감기에 걸리면 저는 일찍 잠자리에 듭니다'), ('e3', '통증은 몸이 보내는 편지입니다'),
           ('e4', '자연 치유력이라는 오케스트라'), ('e5', '저는 현대의학의 놀라운 발전을 존중합니다'), ('e6', '몸을 믿는다는 것')]
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} | 에세이 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{ESSAY2_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title} | 정관고려한의원 에세이">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ESSAY2_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/essay-2-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/essay-2-hero.jpg">
<meta property="article:published_time" content="2026-10-28">
<script type="application/ld+json">{json.dumps(ESSAY2_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ESSAY2_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">에세이</p><p>진료실에서 품어 온 생각을 씁니다.</p></div>
</div>
<main class="art essay">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">에세이 02</span>
    <h1>{title}</h1>
    <p class="art-sub">우리는 왜 통증을 없애는 데만 익숙해졌을까요?</p>
    <p class="art-meta"><span><time datetime="2026-10-28">2026.10.28</time></span><span>한방재활의학과 전문의 · 한의학박사 박장우</span></p>
  </header>

  <details class="toc toc-solo"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>

  <div class="prose" data-size="0">
    <figure><img src="images/essay-2-hero.jpg" alt="에세이 02 · 내 몸 안의 의사를 믿는다는 것 · 우리는 왜 통증을 없애는 데만 익숙해졌을까요?" width="743" height="743"></figure>

    <h2 id="e1">우리는 왜 통증을 없애는 데만 익숙해졌을까요?</h2>
    <p>진료를 하다 보면 마음 한편이 안타까울 때가 있습니다.<br>허리가 아파도 진통제, 어깨가 아파도 진통제, 무릎이 아파도 진통제.<br>몸 어딘가에 통증이 생기면 우선 약을 먹어 없애야 한다고 생각하는 분들이 많습니다.</p>
    <p>물론 아픈 것을 참는 일은 괴롭습니다. 당장 일을 해야 하고, 가족을 돌봐야 하고, 밤에는 잠도 자야 합니다. 그런 분들에게 진통제가 얼마나 고마운 존재인지 저 역시 잘 알고 있습니다.</p>
    <p>하지만 한의사로서 오랫동안 환자를 진료하면서 제 마음속에 떠나지 않는 질문이 하나 있습니다.<br><b>우리 몸은 왜 통증을 만들어 내는 것일까요? 그 통증은 정말 무조건 없애야 할 적일까요?</b><br>우리는 통증을 없애는 일에 너무 익숙해진 나머지, 정작 몸이 통증을 통해 전하려는 이야기를 듣지 못하고 있는 것은 아닐까요?</p>

    <h2 id="e2">감기에 걸리면 저는 일찍 잠자리에 듭니다</h2>
    <p>저는 지금까지 살아오면서 감기 때문에 양약을 먹어본 적이 학생 때 말고는 없습니다.<br>감기에 걸리면 몸을 따뜻하고 편안하게 하고, 평소보다 일찍 잠자리에 듭니다. 가능하면 충분히 쉬고 많이 잡니다.<br>제 몸의 면역체계가 바이러스에 대응할 수 있도록 시간을 주는 것입니다.</p>
    <p>실제로 저는 감기에 자주 걸리지 않는 편이고, 몇 년에 한 번 감기에 걸리더라도 대개 하루나 며칠 정도 쉬면 회복되곤 했습니다.<br>물론 이것은 어디까지나 제 자신의 경험입니다. 감기의 경과는 사람마다 다르고, 충분한 휴식만으로 해결되지 않는 감염도 있습니다.</p>
    <p>그럼에도 제가 감기에 걸렸을 때 가장 먼저 하는 일은 약을 찾는 것이 아니라, <b>내 몸이 회복에 집중할 수 있는 환경을 만들어 주는 것</b>입니다.<br>우리 몸에는 수많은 면역세포가 있고, 감염을 감지하고 대응하며 손상된 조직을 복구하는 정교한 체계가 있습니다.<br>우리가 잠든 사이에도 그 체계는 쉬지 않고 일합니다.<br>저는 그 놀라운 생명력을 신뢰합니다.</p>

    <h2 id="e3">통증은 몸이 보내는 편지입니다</h2>
    <p>발목을 접질렀다고 생각해 보겠습니다.<br>발목이 붓고 아프면 우리는 본능적으로 절뚝거리며 걷습니다. 아픈 발에 체중을 덜 싣고, 무리하게 뛰지 않으려고 합니다.<br>왜 그럴까요?<br><b>손상된 조직을 더 다치지 않도록 보호하려는 반응</b>이기 때문입니다.</p>
    <p>염증도 마찬가지입니다.<br>우리 몸에 손상이 생기면 면역세포들이 모여 손상된 조직을 정리하고, 회복에 필요한 여러 신호를 주고 받습니다. <b>염증은 단순히 나쁜 것이 아니라 조직 치유 과정의 중요한 일부</b>입니다.<br>물론 염증이 지나치거나 오래 지속되면 오히려 조직을 손상시킬 수 있습니다.<br>통증 역시 언제나 실제 손상 정도를 정확하게 알려주는 것은 아닙니다.</p>
    <p>하지만 적어도 한 가지는 분명합니다.<br><b>통증과 염증은 이유 없이 생겨나는 불필요한 현상만은 아니라는 것입니다.</b></p>
    <p>저는 통증을 몸이 보내는 한 통의 편지라고 생각합니다.</p>
    <blockquote class="letter"><p>'지금은 조금 쉬어 주세요.'</p><p>'이 부위에 무리가 가고 있습니다.'</p><p>'회복할 시간이 필요합니다.'</p></blockquote>
    <p>그런데 우리는 편지의 내용을 읽기도 전에, 그 편지를 없애는 데만 급급한 것은 아닐까요?</p>

    <h2 id="e4">자연 치유력이라는 오케스트라</h2>
    <p>우리 몸의 회복 과정을 생각할 때마다 저는 한 편의 오케스트라를 떠올립니다.</p>
    <p>면역세포는 제 역할을 하고, 혈관은 필요한 물질을 운반하며, 손상된 조직에서는 새로운 세포와 단백질이 만들어집니다.<br>신경계와 호르몬계는 그 모든 과정에 관여합니다.<br>수많은 생리적 반응이 서로 영향을 주고받으며 생명이라는 음악을 연주하고 있는 것입니다.<br>저는 이것이 <b>신이 우리에게 선물한 경이로운 자연치유력</b>이라고 생각합니다.</p>
    <p>그래서 제 몸에 약물을 넣는 일에는 유난히 신중합니다.<br>특히 몸이 스스로 회복하려는 과정에 약물이 불필요하게 개입하는 것은, 정교하게 연주되는 오케스트라에 뜻하지 않은 불협화음을 더하는 것처럼 느껴질 때가 있습니다.</p>
    <p>근골격계 통증이 생겼을 때도 저는 소염진통제를 복용하기보다 침과 부항, 습식부항 등의 방법으로 관리해 왔습니다.<br>이것은 제 몸을 대하는 저만의 신념이자 선택입니다.</p>
    <p>그렇다고 모든 약물이 자연치유를 방해한다는 뜻은 아닙니다. 약물은 때로 생명을 구하고, 지나친 염증을 조절하며, 심한 통증으로 잠조차 이루지 못하는 환자에게 회복할 여유를 만들어 줍니다.<br>저는 약 자체를 부정하는 것이 아닙니다.</p>
    <p><b>다만 약을 쓰기 전에 우리 몸이 스스로 회복할 수 있는 가능성을 먼저 살펴보자는 것입니다.</b></p>

    <h2 id="e5">저는 현대의학의 놀라운 발전을 존중합니다</h2>
    <p>여기까지 읽으신 분들은 제가 현대의학이나 약물을 무조건 반대한다고 생각하실지도 모르겠습니다.<br>그렇지는 않습니다.</p>
    <p>현대의학이 이룩한 성과는 참으로 놀랍습니다.<br>심각한 골절을 수술로 고정하고, 파열된 조직을 봉합하고, 신경을 압박하는 병변을 제거하는 수술은 수많은 사람의 삶을 바꾸어 놓았습니다.<br>과거라면 평생 장애를 안고 살아야 했을 환자가 수술을 통해 다시 걷고 일상으로 돌아가는 모습을 보면 현대에 살고 있다는 것이 얼마나 큰 축복인지 느낍니다.</p>
    <p>저 역시 수술이 꼭 필요한 환자에게는 적절한 진료를 받도록 안내합니다.<br>약물치료가 꼭 필요한 상황도 분명히 있습니다.<br>다만 제가 아쉬워하는 것은 현대의학 자체가 아니라, <b>어떤 질환이든 약이나 수술부터 떠올리고 다른 가능성은 충분히 살펴보지 않는 우리의 익숙한 태도</b>입니다.</p>
    <p>수술이 필요한 병이 있고, 약물이 꼭 필요한 병이 있습니다.<br>반대로 수술 없이도 회복할 수 있는 질환이 있고, 약물을 사용하지 않거나 최소한으로 사용하면서 관리할 수 있는 통증도 있습니다.</p>
    <p>중요한 것은 어느 의학이 더 우월한가를 따지는 것이 아닙니다.<br>환자에게 지금 무엇이 가장 필요하고, 무엇이 가장 안전하며, 장기적으로 어떤 치료가 도움이 되는지를 판단하는 것입니다.</p>

    <h2 id="e6">몸을 믿는다는 것</h2>
    <p>저는 우리 몸을 하나의 기계라고 생각하지 않습니다.<br>어느 부품이 고장 나면 교체하고, 이상 신호가 울리면 소리만 꺼 버리면 되는 기계 말입니다.</p>
    <p>우리 몸은 끊임없이 변화하고, 적응하고, 회복하려는 살아 있는 존재입니다.<br>상처가 나면 새살이 돋고, 부러진 뼈는 다시 붙으며, 적절한 운동을 반복하면 근육과 뼈는 더 큰 부하를 견딜 수 있도록 적응합니다.<br>그 놀라운 능력을 생각할 때마다 저는 생명에 대한 경외감을 느낍니다.</p>
    <p>물론 자연치유력에도 한계는 있습니다. 모든 병이 저절로 낫는 것은 아니며, 때로는 적극적인 의학적 개입이 반드시 필요합니다.<br>그러나 그 한계를 인정하는 것과 우리 몸의 능력을 처음부터 과소평가하는 것은 전혀 다른 이야기입니다.</p>
    <p>저는 환자들이 자신의 몸을 조금 더 신뢰했으면 좋겠습니다.<br>통증이 생겼을 때 무조건 두려워하거나 없애려고 하기보다, 내 몸에 어떤 부담이 쌓였는지, 무엇이 부족했는지, 어떻게 해야 회복할 수 있을지 한 번쯤 생각해 보았으면 합니다.</p>
    <p><b>우리 몸 안에는 이미 훌륭한 치유의 능력이 있습니다.</b></p>
    <p><b>의료의 역할은 때로 그 능력을 대신하는 것이 아니라, 그 능력이 충분히 발휘될 수 있도록 돕는 것이라고 저는 믿습니다.</b></p>
    <p>그것이 제가 침을 놓는 이유이며, 오늘도 환자를 진료하는 마음입니다.</p>
    <p class="sign">한방재활의학과 전문의 · 한의학박사 <b>박장우</b></p>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224456800912" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="essay-4.html">에세이 · 불은 그대로인데 사이렌만 끄고 있지는 않습니까?{ic("chev")}</a></li>
      <li><a href="essay-3.html">에세이 · 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침·약침·부항{ic("chev")}</a></li>
      <li><a href="index.html#doctor">원장 소개{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

ESSAY3_URL = 'https://jgkorea8275.co.kr/essay-3.html'
ESSAY3_TITLE = '몸은 쉬라고 하는데, 삶은 멈출 수 없을 때'
ESSAY3_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "몸은 쉬라고 하는데, 삶은 멈출 수 없을 때 — 아픔을 참아가며 일하는 사람들을 위한 과사용 증후군 이야기", "datePublished": "2026-10-30", "image": ["https://jgkorea8275.co.kr/images/essay-3-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/essay-3.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한방재활의학과 전문의, 한의학박사"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
ESSAY3_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "몸은 쉬라고 하는데, 삶은 멈출 수 없을 때", "item": "https://jgkorea8275.co.kr/essay-3.html"}]}

def essay3():
    title = ESSAY3_TITLE
    desc = '일을 쉴 수 없는 분들의 근육·힘줄 통증, 과사용 증후군 이야기. 한방재활의학과 전문의 박장우 원장의 에세이.'
    toc = [('e1', '늘 하던 일인데, 왜 갑자기 아플까요'), ('e2', '통증이 사라지는 것은 치료의 끝이 아닙니다'), ('e3', '일을 줄일 수 없다면, 몸의 능력을 키워야 합니다'),
           ('e4', '제가 침을 놓는 이유, 그리고 치료실 밖의 치료'), ('e5', '쉬라는 말 대신 해주고 싶은 말')]
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} | 에세이 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{ESSAY3_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title} | 정관고려한의원 에세이">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ESSAY3_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/essay-3-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/essay-3-hero.jpg">
<meta property="article:published_time" content="2026-10-30">
<script type="application/ld+json">{json.dumps(ESSAY3_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ESSAY3_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">에세이</p><p>진료실에서 품어 온 생각을 씁니다.</p></div>
</div>
<main class="art essay">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">에세이 03</span>
    <h1>{title}</h1>
    <p class="art-sub">아픔을 참아가며 일하는 사람들을 위한, 과사용 증후군 이야기</p>
    <p class="art-meta"><span><time datetime="2026-10-30">2026.10.30</time></span><span>한방재활의학과 전문의 · 한의학박사 박장우</span></p>
  </header>

  <details class="toc toc-solo"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>

  <div class="prose" data-size="0">
    <figure><img src="images/essay-3-hero.jpg" alt="에세이 · 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때 · 아픔을 참아가며 일하는 사람들을 위한, 과사용 증후군 이야기" width="743" height="743"></figure>

    <p class="lead-quote">"원장님, 일을 좀 쉬면 나을까요?"</p>
    <p>진료실에서 자주 듣는 질문입니다. 팔꿈치가 아픈 식당 사장님, 하루 종일 서서 일하는 미용사, 무거운 짐을 나르는 택배기사, 손목이 아픈 주부까지. 크게 다친 적은 없는데 근육과 힘줄, 관절에 통증이 생긴 분들이 많습니다.</p>
    <p>그런 분들께 제가 "당분간은 일을 좀 줄이셔야겠습니다"라고 말씀드리면, 돌아오는 대답은 대개 비슷합니다.<br>"쉬면 좋죠. 그런데 일을 안 하면 먹고살 수가 없잖아요."</p>
    <p>저는 의학적으로 무엇이 필요한지 알고 있습니다. 하지만 환자가 처한 현실도 알고 있습니다.<br><b>몸은 쉬어야 낫는데, 삶은 그 사람에게 쉴 시간을 허락하지 않습니다.</b></p>

    <h2 id="e1">늘 하던 일인데, 왜 갑자기 아플까요</h2>
    <p>"제가 이 일을 하루 이틀 한 것도 아닌데 왜 이제 와서 아픈 걸까요?"</p>
    <p>20년 동안 식당 일을 하신 분, 30년 넘게 농사를 지으신 분도 같은 질문을 하십니다.<br>이때 설명이 되는 개념이 '<b>과사용 증후군</b>'입니다.</p>
    <p>우리 몸의 근육과 힘줄, 관절은 매일 일정한 부하를 견딥니다. 적절하게 사용하면 그 자극에 적응하고, 충분히 쉬면 다음 활동을 준비합니다. 운동을 꾸준히 하면 근육이 강해지고 뼈가 부하에 맞게 구조를 바꾸는 것이 그 예입니다.<br>문제는 사용량이 지나치거나 회복할 시간이 부족할 때 생깁니다.</p>
    <p><b>과사용 증후군은 조직에 가해지는 부하와 그것을 감당하고 회복하는 능력 사이의 균형이 무너진 상태입니다.</b></p>
    <p>그래서 일의 양이 같아도 어느 날부터 아플 수 있습니다.<br>나이가 들며 근력이 줄고, 잠이 부족하고, 회복 능력이 떨어지면 <b>예전에는 거뜬했던 일이 버거워집니다</b>. 일은 그대로인데 몸이 감당할 수 있는 능력이 줄어든 것입니다.</p>

    <h2 id="e2">통증이 사라지는 것은 치료의 끝이 아닙니다</h2>
    <p>통증은 몸이 보내는 경고입니다.<br>"이제 조금 쉬어야겠습니다", "지금 너무 무리하고 있습니다"라는 신호입니다.</p>
    <p>하지만 생계를 책임지는 분들에게 이 신호는 따르기 쉬운 조언이 아닙니다.<br>팔꿈치가 아프다고 식당 문을 닫을 수 없으니, 하루를 버티고 또 하루를 버팁니다.<br>처음엔 일할 때만 아프던 것이 쉴 때도 아프고, 밤에 잠을 설칠 정도가 되어서야 병원을 찾으십니다.</p>
    <p>저는 이런 환자분들을 볼 때마다 안타깝습니다.<br>건강을 소홀히 해서 아픈 것이 아니라, <b>살아가기 위해 몸을 쓰다가 그 몸이 아파진 분들이기 때문입니다.</b></p>
    <p>이분들에게 진통제는 참 고마운 약입니다.<br>심한 통증은 수면과 활동, 회복운동까지 방해하니 필요할 때는 약의 도움을 받는 것이 합리적입니다.<br>다만 통증이 줄었다고 손상된 조직이 회복된 것은 아닙니다. 힘줄이 감당하기 어려운 부하를 계속 받는 상황에서 통증만 가려진다면 근본 문제는 그대로 남습니다.</p>
    <p>제가 안타까운 것은 진통제가 아니라, <b>통증이 사라지는 것을 치료의 끝이라고 여기는 태도입니다.</b> 왜 아파졌는지, 같은 일을 계속하려면 몸을 어떻게 회복시켜야 하는지가 빠져 있으면 통증은 다시 찾아옵니다.</p>

    <h2 id="e3">일을 줄일 수 없다면, 몸의 능력을 키워야 합니다</h2>
    <p>과사용 증후군을 다루는 방법은 두 가지입니다.<br>하나는 몸에 <b>가해지는 부담을 줄이는 것</b>이고,<br>다른 하나는 몸이 그 부담을 <b>감당하는 능력을 높이는 것</b>입니다.</p>
    <p>둘을 함께 하는 것이 가장 좋지만, 일을 줄이기 어려운 분에게는 두 번째가 더 중요해집니다.<br>저는 이것을 위해 두 가지를 강조합니다.</p>
    <p>첫째는 <b>잠</b>입니다.<br>수면 중에 우리 몸은 낮 동안 지친 기능을 조절하고, 면역과 호르몬의 균형을 맞추고, 손상된 조직을 복구합니다. 그런데 몸을 많이 쓰는 분일수록 일찍 출근하고 늦게 퇴근하느라 잠이 부족합니다. 그래서 저는 다른 무엇보다 잠자는 시간을 먼저 확보하시라고 말씀드립니다.</p>
    <p>둘째는 <b>지친 몸의 회복을 돕는 것</b>으로, 한의학에서는 <b>보약</b>이 이 역할을 해 왔습니다.<br>과로로 허약해진 몸을 살필 때 보기(補氣), 보혈(補血), 보간신(補肝腎)의 원리를 활용합니다.</p>
    <ul class="dl">
      <li><b>보기(補氣)</b> 지친 기운을 북돋우는 것입니다. 일을 하는 데도, 회복하는 데도 에너지가 필요합니다.</li>
      <li><b>보혈(補血)</b> 몸을 충분히 영양하는 것입니다. 손상된 조직이 회복되려면 산소와 영양, 새로운 단백질을 만드는 과정이 필요합니다.</li>
      <li><b>보간신(補肝腎)</b> 근육과 힘줄, 뼈의 건강을 돌보는 것입니다. 이 조직들은 끊임없이 합성과 분해를 거치며 손상을 복구하고 새로운 부하에 적응합니다.</li>
    </ul>
    <p>물론 이 개념들이 현대 생리학의 특정 기능과 정확히 일치한다는 뜻은 아닙니다. 다만 한의학이 오래 중시해 온 기력과 근골의 건강을 오늘의 생리학 관점에서 다시 생각해 볼 수 있다는 이야기입니다.</p>
    <p>낮에는 어쩔 수 없이 몸을 써도, <b>밤에는 충분히 쉬게 하고 지친 몸을 돌보는 것</b>.<br>일을 줄일 수 없는 분께는 이것이 가장 현실적인 회복의 출발점입니다.</p>

    <h2 id="e4">제가 침을 놓는 이유, 그리고 치료실 밖의 치료</h2>
    <p>저는 이런 환자분들께 침치료와 적절한 약침치료를 합니다.<br>단순히 통증을 없애려는 것만은 아닙니다. 아파서 움직이지 못하던 분이 조금 더 편안하게 움직일 수 있어야 적절한 운동을 시작할 수 있고, 근육과 힘줄이 다시 부하에 적응할 기회도 생기기 때문입니다. 그런 의미에서 침치료는 적절한 재활과 결합될 때 회복을 돕는 유용한 도구가 된다고 생각합니다.</p>
    <p>하지만, <b>침을 맞는 시간은 길어야 수십 분</b>이고<br><b>일터에서 몸을 쓰는 시간은 여덟 시간, 열 시간, 때로는 그 이상</b>입니다.<br>그래서 일상에서 할 수 있는 작은 변화를 실천하는 것도 치료의 일부라고 생각합니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>같은 동작을 오랫동안 반복한다면 <b>중간중간 잠깐씩 쉬기</b></span></li>
      <li>{ic("check")}<span>무거운 물건을 들 때 몸 전체의 힘을 효율적으로 쓰기</span></li>
      <li>{ic("check")}<span>그리고 무엇보다 <b>충분히 자고, 몸이 회복할 시간을 마련하기</b></span></li>
    </ul>
    <p>거창하지 않지만 이런 변화가 쌓이면 몸의 부담이 줄고 회복이 빨라집니다.<br>어떤 환자분께는 한 번의 침치료보다 이런 습관이 장기적으로 더 중요하기도 합니다.</p>
    <p>제가 바라는 것은 침을 맞는 동안만 덜 아픈 몸이 아니라, 치료가 끝난 뒤에도 일상을 견뎌내는 몸입니다.</p>

    <h2 id="e5">쉬라는 말 대신 해주고 싶은 말</h2>
    <p>진료실에서 "쉬셔야 합니다"라고 말하기는 어렵지 않습니다.<br>어려운 것은 그분이 왜 쉴 수 없는지를 이해하는 일입니다.</p>
    <p>자녀의 학비를 벌어야 하는 분, 가족의 생활비를 책임지는 분, 하루만 문을 닫아도 그날 수입이 사라지는 분께 무조건 일을 그만두라고 할 수는 없습니다.<br>그렇다고 몸의 신호를 계속 무시하라고 할 수도 없습니다.</p>
    <p>같은 팔꿈치 통증도 취미로 테니스를 치는 사람과 하루 종일 무거운 프라이팬을 드는 사람에게는 그 의미가 다릅니다.<br>병은 같아도 그 병을 안고 사는 삶이 다르기 때문입니다.</p>
    <p>저는 의학이 병을 치료하는 기술이면서 아픈 사람의 삶을 이해하는 일이기도 하다고 믿습니다.</p>
    <p>그래서 저는 환자와 함께 현실적인 방법을 찾으려 합니다.</p>
    <p><b>가능한 만큼 부담을 줄이고, 통증을 조절하고, 약해진 부분을 조금씩 회복시키는 것.</b></p>
    <p>당장 모든 일을 멈출 수 없더라도 몸이 회복할 기회를 조금씩 만들어 가는 것입니다.</p>
    <p>기계는 오래 쓰면 닳아 없어지지만, <b>우리 몸은 적절한 휴식과 영양과 시간이 주어지면 스스로를 유지하고 복구하는 능력이 있습니다.</b></p>
    <p>환자분들이 그 능력을 믿고 자신의 몸을 조금 더 아끼셨으면 합니다.<br>일하는 것도, 가족을 돌보는 것도, 삶을 즐기는 것도 결국 그 몸이 있어야 가능하니까요.</p>
    <p>그래서 저는 오늘도 침을 놓습니다.</p>
    <p><b>아픈 곳을 조금이라도 편안하게 해 드리고,<br>언젠가는 아픔을 참아가며 일하지 않아도 되는 날이 오기를 바라면서요.</b></p>
    <p class="sign">한방재활의학과 전문의 · 한의학박사 <b>박장우</b></p>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224458443750" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="essay-4.html">에세이 · 불은 그대로인데 사이렌만 끄고 있지는 않습니까?{ic("chev")}</a></li>
      <li><a href="essay-2.html">에세이 · 내 몸 안의 의사를 믿는다는 것{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침·약침·부항{ic("chev")}</a></li>
      <li><a href="index.html#doctor">원장 소개{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

ESSAY4_URL = 'https://jgkorea8275.co.kr/essay-4.html'
ESSAY4_TITLE = '불은 그대로인데 사이렌만 끄고 있지는 않습니까?'
ESSAY4_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "불은 그대로인데 사이렌만 끄고 있지는 않습니까? — 통증주사에 익숙해진 시대, 침을 놓는 한의사의 마음", "datePublished": "2026-10-31", "image": ["https://jgkorea8275.co.kr/images/essay-4-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/essay-4.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한방재활의학과 전문의, 한의학박사"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
ESSAY4_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "불은 그대로인데 사이렌만 끄고 있지는 않습니까?", "item": "https://jgkorea8275.co.kr/essay-4.html"}]}

def essay4():
    title = ESSAY4_TITLE
    desc = '통증주사에 익숙해진 시대, 통증이 사라져도 몸의 회복은 계속됩니다. 한방재활의학과 전문의 박장우 원장의 에세이.'
    toc = [('e1', '불이 났는데 사이렌만 끄고 있지는 않습니까?'), ('e2', '20여 년 전 진료실의 풍경'), ('e3', '주사를 바라보는 시선도 달라졌습니다'),
           ('e4', '침을 대하는 태도도 변했습니다'), ('e5', '침은 더디지만, 몸이 스스로 회복하도록 돕습니다'), ('e6', '사이렌이 아니라, 불이 꺼졌는지를')]
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} | 에세이 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{ESSAY4_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title} | 정관고려한의원 에세이">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ESSAY4_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/essay-4-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/essay-4-hero.jpg">
<meta property="article:published_time" content="2026-10-31">
<script type="application/ld+json">{json.dumps(ESSAY4_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ESSAY4_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">에세이</p><p>진료실에서 품어 온 생각을 씁니다.</p></div>
</div>
<main class="art essay">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">에세이 04</span>
    <h1>{title}</h1>
    <p class="art-sub">통증주사에 익숙해진 시대, 침을 놓는 한의사의 마음</p>
    <p class="art-meta"><span><time datetime="2026-10-31">2026.10.31</time></span><span>한방재활의학과 전문의 · 한의학박사 박장우</span></p>
  </header>

  <details class="toc toc-solo"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>

  <div class="prose" data-size="0">
    <figure><img src="images/essay-4-hero.jpg" alt="에세이 04 · 불은 그대로인데 사이렌만 끄고 있지는 않습니까? · 통증주사에 익숙해진 시대, 침을 놓는 한의사의 마음" width="743" height="743"></figure>

    <p>제가 22년 동안 진료하면서 서서히 느끼고 있는 환자분들의 변화가 하나 있습니다.<br>바로, 통증클리닉에서 주사치료를 받고 오시는 분들이 많아졌다는 것입니다.<br>예전에는 그리 자주 듣지 못했던 이야기를 이제는 진료실에서 자연스럽게 듣게 됩니다.</p>
    <p class="lead-quote">"원장님, 통증클리닉에서 주사 한 대 맞으니까 바로 안 아프던데요."<br>"침은 여러 번 맞아야 하잖아요. 주사 한 방이면 금방 괜찮아지는데요."</p>
    <p>바쁜 현대인들에게 통증을 빠르게 줄여주는 주사가 얼마나 매력적이겠습니까.<br>아픈 몸을 이끌고 여러 번 치료받으러 다니는 것보다 주사 한 번 맞고 일상으로 돌아갈 수 있다면 누구라도 그쪽에 마음이 끌릴 것입니다.</p>
    <p>저 역시 통증이 심한 환자에게 적절한 주사치료가 도움이 될 수 있다는 사실을 잘 알고 있고, 필요할 때는 권하기도 합니다.</p>
    <p>하지만 그런 이야기를 들을 때면 한편으로는 걱정스러운 마음이 듭니다.<br><b>통증이 사라졌다고 해서, 통증을 일으킨 손상 조직까지 모두 회복된 것은 아닐 텐데 하는 걱정입니다.</b></p>

    <h2 id="e1">불이 났는데 사이렌만 끄고 있지는 않습니까?</h2>
    <p>어느 건물에서 불이 났다고 생각해 보겠습니다.<br>불이 나자 화재경보기가 요란하게 울립니다.<br>그런데 누군가 경보음이 너무 시끄럽다며 사이렌부터 부숴버렸습니다.<br>이제 조용해졌습니다.<br>하지만 불은 여전히 타고 있습니다.</p>
    <p>저는 때때로 통증을 대하는 우리의 태도에서 이런 모습을 떠올립니다.</p>
    <p>통증은 우리 몸이 보내는 경고 신호일 수 있습니다.<br><b>몸을 지나치게 사용하고 있으니 이제 좀 쉬라</b>는 신호일 수도 있고, <b>손상된 조직이 더 이상 다치지 않도록 조심하라</b>는 신호일 수도 있습니다.</p>
    <p>그런데 통증의 원인을 충분히 살펴보지 않은 채 당장 아프지 않게 만드는 데만 집중한다면, 사이렌은 꺼졌지만 문제는 그대로 남아 있을 수 있습니다.</p>
    <p>물론 모든 통증주사가 이런 것은 아닙니다.<br>주사의 종류에 따라 염증을 조절하거나 통증의 원인이 되는 신경 자극을 완화할 수 있고, 심한 통증을 줄여 환자가 잠을 자고 재활운동을 시작하도록 돕기도 합니다.</p>
    <p>제가 우려하는 것은 주사라는 치료법 자체가 아닙니다.<br><b>통증이 사라졌다는 이유만으로 몸이 다 나았다고 생각하는 것입니다.</b></p>
    <p>사이렌을 조용하게 만드는 것도 때로는 필요합니다.<br>하지만 사이렌이 멈췄다고 해서 불까지 꺼진 것은 아닙니다.<br>통증이 줄어든 뒤에도 손상된 조직이 충분히 회복되었는지 살펴야 하는 이유입니다.</p>

    <h2 id="e2">20여 년 전 진료실의 풍경</h2>
    <p>제가 한의사 생활을 시작한 것은 20여 년 전입니다.<br>그때와 지금의 진료실을 떠올려 보면 환자들의 모습이 참 많이 달라졌다는 생각이 듭니다.</p>
    <p>당시에는 허리나 어깨, 무릎이 아프면 꾸준히 침을 맞으러 오시는 분들이 많았습니다.<br>일주일에 두세 번씩 오시는 분들도 있었고, 통증이 심하면 매일같이 찾아오시는 분들도 있었습니다.</p>
    <p>그분들은 하루아침에 모든 통증이 사라지기를 기대하기보다는, 치료받고 쉬고 다시 치료받으면서 조금씩 좋아지는 과정을 비교적 자연스럽게 받아들이셨습니다.</p>
    <blockquote class="letter"><p>"원장님, 어제보다 조금 덜 아픕니다."</p><p>"이제 팔이 전보다 좀 올라갑니다."</p></blockquote>
    <p>그런 이야기를 나누며 회복의 경과를 함께 지켜보곤 했습니다.</p>
    <p>그 시절을 떠올리면 분명히 느껴지는 차이가 하나 있습니다.<br><b>예전에는 몸이 회복하는 데 시간이 필요하다는 사실을 지금보다 더 자연스럽게 받아들이는 환자들이 많았던 것 같습니다.</b></p>
    <p>요즘은 모든 것이 빨라졌습니다.<br>음식도 빨리 나오고, 물건도 하루 만에 배송되며, 원하는 정보는 몇 초 만에 찾아볼 수 있습니다.<br>그러다 보니 치료에서도 빠른 결과를 기대하는 마음이 커진 것은 아닐까요.</p>
    <p>"오늘 침 맞으면 내일 낫습니까?"<br>"한 번에 끝나는 치료는 없습니까?"</p>
    <p>이런 질문을 들을 때면 저는 가끔 생각합니다.<br><b>세상의 속도는 빨라졌지만, 우리 몸이 회복하는 데 필요한 시간까지 그만큼 빨라진 것은 아니라고 말입니다.</b></p>

    <h2 id="e3">주사를 바라보는 시선도 달라졌습니다</h2>
    <p>20여 년 전에는 주사에 대한 환자들의 인식도 지금과는 조금 달랐습니다.<br>제가 약침치료를 권하면 이런 질문을 하는 분들이 종종 있었습니다.</p>
    <p>"원장님, 그 주사 몸에 해롭지 않아요?"<br>"주사는 되도록 안 맞는 게 좋은 것 아닙니까?"</p>
    <p>당시 제 진료실에서는 주사라는 치료 행위 자체를 조심스럽게 생각하는 환자들을 적지 않게 만날 수 있었습니다.</p>
    <p>그런데 세월이 흐르면서 분위기가 달라졌습니다.<br>요즘은 통증클리닉에서 주사를 맞는 일을 상당히 익숙하고 편안하게 받아들이는 분들이 많습니다.<br>오히려 주사치료를 받지 않으면 제대로 치료받지 않은 것처럼 느끼는 분들도 있는 듯합니다.</p>
    <p>주사치료 기술이 발전하고, 실제로 도움을 받은 경험이 쌓였으니 그럴 만도 합니다.</p>
    <p>하지만 저는 가끔 이런 생각을 합니다.<br><b>우리가 치료의 효과를 판단할 때 너무 빠른 통증 감소에만 높은 점수를 주고 있는 것은 아닐까요?</b></p>
    <p>주사를 맞고 한 시간 만에 통증이 줄어드는 것과, 손상된 힘줄이나 관절이 회복되는 것은 서로 다른 이야기입니다.</p>
    <p>빠른 진통 효과는 분명 가치가 있습니다.<br>그러나 그 효과가 얼마나 지속되는지, 환자가 이전보다 더 건강하게 움직일 수 있는지, 같은 일을 해도 재발하지 않는지가 함께 중요합니다.</p>

    <h2 id="e4">침을 대하는 태도도 변했습니다</h2>
    <p>침치료에 대한 환자들의 반응 역시 많이 달라졌습니다.<br>예전에는 비교적 굵은 침으로 강한 자극을 주어도 잘 견디는 환자들이 많았습니다.<br>특히 연세가 많은 분들 가운데는 일부러 강한 침 자극을 원하시는 분들도 있었습니다.</p>
    <p>"원장님, 침이 좀 묵직하게 들어와야 맞은 것 같지요~~"<br>그런 말씀을 하시는 분들도 계셨습니다.</p>
    <p>그런데 요즘은 침을 무서워하는 환자들이 많아졌다는 것을 느낍니다.</p>
    <p><b>"침 많이 아픈가요?"</b><br><b>"살살 놔주세요."</b></p>
    <p>저 역시 환자들의 이러한 변화를 느끼면서 점차 가늘고 작은 침을 주로 사용하게 되었습니다.<br>환자가 편안하게 치료받을 수 있도록 하는 것도 의료인의 중요한 역할이기 때문입니다.</p>
    <p>사실 침 자극은 무조건 강하다고 좋은 것만은 아닙니다.<br>강한 자극이 모든 질환에서 더 나은 효과를 보인다는 근거도 충분하지 않습니다.<br>환자의 건강 상태와 치료 부위, 통증 민감도에 따라 적절한 자극을 선택해야 합니다.</p>
    <p>그럼에도 제 마음 한편에는 작은 걱정이 있습니다.<br>침이 아플 것이라는 막연한 두려움 때문에, 침치료를 경험해 보기도 전에 포기하는 분들이 점점 늘어나는 것은 아닐까 하는 걱정입니다.</p>
    <p>침술은 오랜 세월에 걸쳐 발전해 온 동양의 소중한 의학적 유산입니다.<br>저는 그 치료법이 단지 오래되었다는 이유로 존중받아야 한다고 생각하지는 않습니다.<br>실제로 환자에게 도움이 되는 부분이 무엇인지 끊임없이 검증하고 발전시켜야 한다고 생각합니다.</p>
    <p>하지만 충분히 알아보지도 않고, 경험해 보지도 않은 채 외면하기에는 아까운 치료법이라고 믿습니다.</p>

    <h2 id="e5">침은 더디지만, 몸이 스스로 회복하도록 돕습니다</h2>
    <p>침은 맞을 때 따끔하고 뻐근할 수 있습니다.<br>한 번에 끝나지도 않고, 여러 번 오셔야 합니다. 번거로우시겠지요.</p>
    <p>그래도 꾸준히 맞으시면 굳은 근육이 풀리고 혈액순환이 좋아져 움직임이 한결 편해지는 경우가 많습니다.<br>몸이 편해지면 적절한 운동과 재활도 시작할 수 있고, 몸은 그 시간 동안 스스로 회복할 기회를 얻게 됩니다.</p>
    <p>무엇보다 침은 약물에 기대지 않고도 회복을 도울 수 있습니다.</p>
    <p>그러니 꼭 주사나 약물이 필요한 상황이 아니라면, 침치료를 받으며 몸이 낫는 시간을 조금 기다려 주셨으면 합니다.<br>한 번에 끝나지 않는다는 이유로 그 과정의 가치를 작게 여기지는 않으셨으면 합니다.</p>

    <h2 id="e6">사이렌이 아니라, 불이 꺼졌는지를</h2>
    <p>다시 처음의 사이렌 이야기로 돌아가 보겠습니다.</p>
    <p><b>통증이 사라졌다고 불까지 꺼진 것은 아닙니다.</b></p>
    <p>설령 불이 꺼졌다 해도, 타 버린 자리를 다시 세우는 데는 시간이 걸립니다.<br>그을린 벽을 걷어내고, 기둥을 다시 세우고, 사람이 살 수 있는 집으로 되돌리는 시간 말입니다.</p>
    <p>다친 근육과 힘줄도 그렇습니다.<br>통증이 멈춘 뒤에도 몸 안에서는 상한 조직을 걷어내고 새로 채우는 일이 몇 주, 길게는 몇 달 동안 이어집니다.</p>
    <p>침이 그 공사를 대신해 드릴 수는 없습니다.<br>다만 몸이 그 일을 잘 해낼 수 있도록 곁에서 거들 수는 있습니다.</p>
    <p><b>통증을 빨리 없애려는 마음이 앞서, 몸이 다시 집을 짓는 시간까지 놓치지는 않으셨으면 합니다.</b></p>
    <p>저는 그 시간을 환자분과 함께 지키는 한의사이고 싶습니다.</p>
    <p class="sign">한방재활의학과 전문의 · 한의학박사 <b>박장우</b></p>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224459662972" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="essay-3.html">에세이 · 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때{ic("chev")}</a></li>
      <li><a href="essay-2.html">에세이 · 내 몸 안의 의사를 믿는다는 것{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침·약침·부항{ic("chev")}</a></li>
      <li><a href="index.html#doctor">원장 소개{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL2_URL = 'https://jgkorea8275.co.kr/column-2.html'
COL2_TITLE = '"침 한방에 낫게 해주소~" 근육통 회복 속도를 결정하는 네가지 요인'
COL2_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "침 한방에 낫게 해주소~ 근육통 회복 속도를 결정하는 네가지 요인", "datePublished": "2026-11-01", "image": ["https://jgkorea8275.co.kr/images/column-2-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-2.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL2_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "침 한방에 낫게 해주소~ 근육통 회복 속도를 결정하는 네가지 요인", "item": "https://jgkorea8275.co.kr/column-2.html"}]}

def column2():
    title = COL2_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '같은 근육통도 회복 속도는 다릅니다. 다친 정도, 일상 관리, 몸의 회복력, 한의사의 역할까지 네 가지 요인을 정리했습니다.'
    toc = [('s1', '기계 수리와 몸의 치료, 무엇이 다를까요?'), ('s2', '피부 상처로 생각해 볼게요'), ('s3', '근육통이 낫는 속도는 무엇이 결정할까요?'),
           ('s4', '근육통을 빨리 낫게 하려면 이렇게 합시다.'), ('s5', '정리하며')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL2_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL2_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-2-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-2-hero.jpg">
<meta property="article:published_time" content="2026-11-01">
<script type="application/ld+json">{json.dumps(COL2_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL2_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 근육통</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-01">2026.11.01</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('치료와 치유는 어떻게 다를까요')}
      {chk('근육통 회복 속도를 결정하는 네 가지 요인')}
      {chk('빨리 낫기 위해 환자와 한의사가 함께 할 일')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-2-hero.jpg" alt="원장 칼럼 · 원장님, 침 한방에 낫게 해주소~ · 근육통, 회복 속도를 결정하는 4가지 요인 · 낫는 데 필요한 것: 치료 + 회복 시간 = 치유" width="743" height="743"></figure>

    <p>안녕하세요~ 정관고려한의원 원장 박장우 입니다.</p>
    <p>진료실에서 가끔 환자분들께 듣는 말이 있습니다.</p>
    <p class="lead-quote">"원장님, 빨리 낫게 해주소~"<br>"원장님, 침 한방에 낫게 해주소~"</p>
    <p>그러면 저는 웃으면서 이렇게 대답합니다.</p>
    <p><b>"아이고, 사람 치료하는 게 어디 기계 고치는 거랑 같나요.<br>뚝딱뚝딱 손본다고 바로 낫는 게 아입니더~~^^"</b></p>
    <p>오늘은 제가 진료실에서 환자분들께 자주 드리는 이야기를 쉬운 글로 풀어봤습니다.</p>
    <figure><img src="images/column-2-coach.jpg" alt="침을 맞는 환자(아~ 시원하다)와 옆에서 손을 든 한의사(저는 낫는 환경을 만들께요, 우리 같이 노력해봅시다~)" width="743" height="483" loading="lazy"><figcaption>치료는 의사와 환자가 함께 합니다.</figcaption></figure>

    <h2 id="s1">기계 수리와 몸의 치료, 무엇이 다를까요?</h2>
    <p>고장난 기계는 수리가 끝나면 그걸로 끝입니다.</p>
    <p>하지만 우리 몸이 나으려면 두 가지가 필요합니다.<br>바로 <b>치료</b>(수리)와 <b>회복 시간</b>입니다.</p>
    <p>또 하나 다른 점이 있습니다.<br>기계는 누가 고쳐 주지 않으면 스스로 고쳐지지 않습니다.<br>그런데 우리 몸에는 스스로 낫는 힘, <b>자연치유력</b>이 있습니다.</p>
    <p>그렇다면 가만히 두면 낫는데 치료는 왜 받을까요?<br>치료는 <b>몸이 스스로 낫는 힘을 잘 발휘하도록 돕고</b>, 회복을 앞당겨 주기 때문입니다.</p>

    <h2 id="s2">피부 상처로 생각해 볼게요</h2>
    <p>기계에 흠집이 나면 수리하는 그 자리에서 바로 매끈해집니다.<br>하지만 손에 상처가 나면, 치료를 받았다고 그 자리에서 마술처럼 싹 아물지는 않죠.</p>
    <p>상처를 소독하고 꿰매는 것은 <b>치료</b>입니다.<br>그 뒤에 새 살이 차오르며 아무는 것은 <b>치유</b>입니다.</p>
    <p>같은 상처라도 살성이 좋은 분은 금방 아물고, 그렇지 못한 분은 더디 아물죠.</p>
    <p>간단히 요약하면,</p>
    <p><b>치료는 낫는 길을 열어 드리는 것이고, 그 길을 걸어 낫는 것은 환자분의 몸입니다.</b></p>

    <h2 id="s3">근육통이 낫는 속도는 무엇이 결정할까요?</h2>
    <p>근육통도 마찬가지입니다.<br>같은 치료를 받아도 빨리 나으시는 분이 있고, 조금 더디 나으시는 분이 있습니다.<br>그 차이를 만드는 것은 크게 네 가지입니다.</p>

    <h3 class="factor"><span class="n">1</span><span>우선, <b>다친 정도</b>입니다.</span></h3>
    <ul class="checks">
      <li>{ic("check")}<span>잠깐 무리한 뒤 생긴 가벼운 근육통인지,</span></li>
      <li>{ic("check")}<span>근육이 파열된 것인지(대표적으로 종아리 근파열),</span></li>
      <li>{ic("check")}<span>같은 부위에 부담이 반복되면서 통증이 오래 이어진 것인지</span></li>
    </ul>
    <p>에 따라 회복 속도는 달라집니다.<br>그리고 허리의 경우, 디스크나 협착증 때문에 생긴 허리근육통은 더 오래 갑니다.</p>

    <h3 class="factor"><span class="n">2</span><span>두 번째, <b>일상에서 얼마나 조심하느냐</b> 입니다.</span></h3>
    <p>치료받는 시간은 길어야 <b>1시간</b>입니다.<br>나머지 <b>23시간</b>은 환자분의 일상입니다.</p>
    <p>치료받고 나서 무거운 짐을 들거나, 한 자세로 오래 앉아 있거나, 아픈데도 무리해서 운동하시면 회복되던 근육을 다시 혹사시키는 셈이 됩니다.</p>
    <p>상처에 밴드를 붙이고 가만히 두면 빨리 나을 것을, 자꾸 건드리고 흙 묻히고 하면 상처가 오래가고 덧나겠죠?<br>근육도 똑같습니다.</p>

    <h3 class="factor"><span class="n">3</span><span>세 번째, <b>몸의 회복력</b>입니다.</span></h3>
    <p>상처가 아무는 속도가 사람마다 다르듯, 근육이 회복되는 속도도 사람마다 다릅니다.<br>나이, 체질, 평소 건강 상태, 당뇨 같은 지병에 따라 회복이 빠르기도 하고 더디기도 합니다.</p>

    <h3 class="factor"><span class="n">4</span><span>네 번째가 <b>의사(한의사)의 역할</b>입니다.</span></h3>
    <p>저는 저의 역할을 <b>코치</b>에 비유합니다.<br>운동선수 옆에서 코치가 대신 뛰어줄 수는 없습니다.<br>하지만 자세를 잡아주고, 컨디션을 살피고, 힘을 더 낼 수 있게 도와줍니다.</p>
    <p>침, 전자뜸, 부항, 약침, 한약 등은 모두 <b>몸이 스스로 회복하는 힘을 끌어올리도록 돕는 도구</b>입니다.</p>

    <h2 id="s4">근육통을 빨리 낫게 하려면 이렇게 합시다.</h2>
    <figure><img src="images/column-2-tug.jpg" alt="병세(병의 기세)와 회복력(몸이 스스로 낫는 힘)의 줄다리기. 병세를 돕는 것: 다친 정도, 일상에서 무리. 회복력을 돕는 것: 충분한 수면, 무리하지 않기, 한의사 치료. 회복력을 돕는 힘이 많을수록 몸은 빨리 낫습니다." width="743" height="557" loading="lazy"><figcaption>병세와 회복력의 줄다리기</figcaption></figure>
    <p>저는 질병 상태를 극복하는 과정을 위의 그림과 같이 <b>병세</b>와 <b>회복력(치유력)</b> 사이의 줄다리기라고 생각합니다.</p>
    <p>그래서 근육통의 빠른 회복을 위해서는 환자와 의사의 협력이 필요합니다.</p>
    <p>앞서 살펴봤던 회복속도를 좌우하는 네 가지 요인들 중,<br>우리가 어찌할 수 없는 것은 첫번째 <b>다친 정도</b>입니다.<br>이건 이미 일어난 일이니 되돌릴 수는 없습니다.</p>
    <ul class="dl">
      <li><b>환자 입장</b>할 게 없습니다.</li>
      <li><b>의사 입장</b>원인이 무엇인지 진단하여 앞으로의 경과를 예측해 줄 수 있습니다.</li>
    </ul>
    <p>나머지 세가지 요인은 환자와 의사가 힘을 합쳐 긍정적인 방향으로 이끌 수 있습니다.</p>
    <ul class="roles">
      <li><b class="who">의사</b>치료를 통해, 회복하기 좋은 상태를 만들어 환자의 <b>치유력(회복력)</b>을 돕습니다.</li>
      <li><b class="who">환자분</b>'<b>일상에서 무리하지 않음</b>'을 지켜 병세가 진행되지 않도록 합니다.
        <p class="sub">허리 근육통의 경우, 예를 들면 이런 것들입니다.</p>
        <ul class="checks">
          <li>{ic("check")}<span>무거운 물건 드는 일, 갑자기 허리를 숙이거나 비트는 동작, 격한 운동 등은 당분간 쉬어 주세요.</span></li>
          <li>{ic("check")}<span>오래 앉아 계실 때는 중간중간 일어나 가볍게 몸을 풀어 주세요.(505법칙)</span></li>
        </ul>
      </li>
      <li><b class="who">환자분</b>또한 <b>충분한 수면</b>을 취함으로써 <b>치유력(회복력)</b>을 올릴 수 있습니다.
        <p class="sub">우리 몸은 잠을 자는 동안 손상된 조직을 활발히 복구합니다.<br>평소보다 1~2시간 일찍 주무시거나, 그 이상 더 주무시는 것도 치유에 아주 많은 도움이 됩니다.</p>
      </li>
    </ul>

    <h2 id="s5">정리하며</h2>
    <p>몸을 기계처럼 생각해서 "수리했으니(치료했으니) 이제 끝"이라고 여기시면 안 됩니다.<br>우리 몸은 살아 숨쉬는 생명체입니다.<br>부품을 갈아 끼우면 그 자리에서 복구가 끝나는 기계와는 다릅니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>의사(한의사)가 하는 <b>치료</b>와,</span></li>
      <li>{ic("check")}<span>환자분이 몸의 <b>치유</b>를 위해 <b>일상에서 주의</b>하면서 <b>회복력을 높이기 위해서 하는 노력들</b>.</span></li>
    </ul>
    <p>이 두 가지가 함께 할 때 회복도 한결 빨라집니다.</p>
    <p class="ps">ps. 저도 마음 같아서는 정말 침 한방에 낫게 해 드리고 싶습니다...TT;;<br>하지만 빠른 회복은 결국 의사와 환자분이 <b>함께 만들어 가는</b> 거랍니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224461619969" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-3.html">칼럼 · 어깨가 아프면 다 오십견일까요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="essay-3.html">에세이 · 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때{ic("chev")}</a></li>
      <li><a href="index.html#area">근육통·관절통 진료 안내{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침·약침·부항{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL3_URL = 'https://jgkorea8275.co.kr/column-3.html'
COL3_TITLE = '어깨가 아프면 다 오십견일까요? (오십견의 특징과 운동법)'
COL3_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "어깨가 아프면 다 오십견일까요? 오십견의 특징과 운동법", "datePublished": "2026-11-04", "image": ["https://jgkorea8275.co.kr/images/column-3-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-3.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL3_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "어깨가 아프면 다 오십견일까요?", "item": "https://jgkorea8275.co.kr/column-3.html"}]}

def column3():
    title = COL3_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '어깨가 아프다고 다 오십견은 아닙니다. 오십견의 특징과 혼동하기 쉬운 질환, 경과와 치료, 집에서 하는 운동법까지 정리했습니다.'
    toc = [('s1', '오십견이란 어떤 병인가요?'), ('s2', '오십견은 왜 생길까요?'), ('s3', '오십견의 특징적인 증상'), ('s4', '오십견과 혼동하기 쉬운 어깨 질환'),
           ('s5', '오십견은 얼마나 오래 가나요?'), ('s6', '"오십견은 치료 안해도 기다리면 낫는다"는 말이 있던데요?'), ('s7', '오십견의 치료는 어떻게 하나요?'),
           ('s8', '집에서 하는 오십견 운동 6가지'), ('s9', '마치며')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL3_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL3_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-3-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-3-hero.jpg">
<meta property="article:published_time" content="2026-11-04">
<script type="application/ld+json">{json.dumps(COL3_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL3_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 오십견·어깨 통증</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-04">2026.11.04</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('오십견은 어떤 병이고, 어떤 증상이 특징일까요')}
      {chk('오십견과 헷갈리기 쉬운 어깨 질환과 집에서 해 보는 자가감별법')}
      {chk('오십견의 경과와 치료, 집에서 하는 운동 6가지')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-3-hero.jpg" alt="오십견·어깨 통증 · 어깨가 아프면 다 오십견일까요? · 특징부터 감별·운동법까지" width="743" height="743"></figure>

    <p class="lead-quote">"원장님, 저 오십견이죠?"</p>
    <p>진료를 하다 보면 어깨가 아파서 오시는 분들 중에 "오십견인 것 같아요" 하시는 분들이 많습니다.<br>하지만 실제로 체크해 보면 오십견이 아닌 경우도 많습니다.</p>
    <p>어깨가 아프다고 다 오십견은 아닙니다.<br>힘줄에 문제가 생겨도, 석회가 쌓여도, 관절이 닳아도 비슷하게 아플 수 있습니다.</p>
    <p>오십견은 굳은 관절을 <b>풀어야</b> 낫지만, 회전근개 손상 같은 힘줄 손상의 경우엔 억지로 운동하면 오히려 손상이 커질 수 있습니다.</p>
    <p>그러므로, 이번에는 오십견의 특징과 감별해야 할 다른 질환에 대해 알아보고,<br>오십견의 예후와 치료법, 운동법 등에 대해 설명드리겠습니다.</p>

    <h2 id="s1">오십견이란 어떤 병인가요?</h2>
    <p>오십견의 정식 명칭은 <b>유착성 관절낭염</b>입니다.</p>
    <p>50대 전후의 나이에 별다른 이유 없이 또는 부상이나 수술 후 어깨를 오래 움직이지 못한 뒤 어깨 통증과 함께 <b>어깨가 서서히 굳어져 움직이는 각도가 제한</b>되는 병입니다.</p>
    <p>어깨 관절은 관절낭이라는 얇은 주머니에 싸여 있는데, 이 주머니에 염증이 생기고 두꺼워지면서 쪼그라들게 됩니다. 그래서 어깨의 가동 범위가 점차 줄어드는 현상이 나타납니다.</p>
    <figure><img src="images/column-3-capsule.jpg" alt="어깨 속에서는 무슨 일이? 건강한 어깨는 주머니가 말랑하고 여유 주름이 있지만, 오십견 어깨는 주머니가 두꺼워져 쪼그라들어 남이 들어 올려도 팔이 걸립니다." width="743" height="847" loading="lazy"></figure>
    <ul class="checks">
      <li>{ic("check")}<span>어깨가 얼어붙은 것처럼 굳는다고 해서 서구에서는 '<b>동결견(Frozen Shoulder)</b>'이라고도 부릅니다.</span></li>
      <li>{ic("check")}<span>우리나라에서는 50대 전후로 많이 발병한다고 '<b>오십견</b>'이라는 별명이 붙어있습니다.</span></li>
      <li>{ic("check")}<span>한의학에서는 오십견을 견비통(肩臂痛)의 범주로 보고, 나이가 들며 기혈이 약해진 틈에 풍한습(風寒濕)의 나쁜 기운이 어깨에 머물러 굳는다고 보았습니다.</span></li>
    </ul>

    <h2 id="s2">오십견은 왜 생길까요?</h2>
    <p><b>아직 오십견의 발병 원인은 정확히 밝혀진 바가 없습니다.</b></p>
    <p>하지만, 발병 배경은 크게 두 가지로 설명할 수 있습니다.</p>
    <ul class="dl">
      <li><b>뚜렷한 계기 없이 발생하는 경우</b>다친 적이 없는데도 서서히 통증이 생기고 어깨가 굳어집니다.</li>
      <li><b>부상·수술 후 발생하는 경우</b>골절이나 어깨 손상, 수술 등으로 어깨를 오랫동안 움직이지 못한 뒤 생길 수 있습니다.</li>
    </ul>
    <p><b>그리고 당뇨병과 갑상선 질환, 고지혈증은 발병 위험을 높이는 요인</b>입니다.</p>
    <p class="key"><b>어깨를 감싼 주머니가 염증으로 두꺼워지고 쪼그라들면서, 어깨의 가동 범위가 줄어드는 겁니다.<br>특별히 다치지 않아도 생길 수 있고, 당뇨가 있거나 다친 뒤 오래 움직이지 못했을 때 더 잘 생깁니다.</b></p>

    <h2 id="s3">오십견의 특징적인 증상</h2>
    <p>오십견의 가장 큰 특징은 <b>혼자 움직일 때뿐 아니라, 다른 사람이 도와줘도 어깨의 가동 범위가 줄어든다</b>는 점입니다.</p>
    <p>힘이 없어서가 아니라 관절 주머니 자체가 쪼그라들어 걸리기 때문입니다.<br>특히 팔꿈치를 몸에 붙이고 팔을 바깥으로 돌리는 동작이 제한되는 경우가 많습니다.</p>
    <p class="note">(다만 어깨 관절염이나 심한 통증 때문에도 움직임이 제한될 수 있으므로, 이 특징만으로 오십견을 확진하지는 않습니다.)</p>
    <figure><img src="images/column-3-signs.jpg" alt="오십견의 특징적인 증상: 1. 도움을 받아도 팔이 잘 안 올라갑니다 2. 옷을 입거나 뒷짐을 지기가 어렵다 3. 팔꿈치를 붙이고 바깥으로 돌리기 어렵습니다 4. 밤에 아프고 아픈 쪽으로 눕기 어렵습니다" width="743" height="1115" loading="lazy"><figcaption>오십견의 특징적인 증상</figcaption></figure>
    <p class="note">※ 이 중 4번 야간 통증은 회전근개 질환(어깨 힘줄 손상)에서도 나타나니 주의해야 합니다.</p>

    <h2 id="s4">오십견과 혼동하기 쉬운 어깨 질환</h2>
    <p><b>어깨 통증은 오십견 뿐 아니라 여러 질환에서 나타나고, 원인에 따라 치료와 운동 방법이 달라집니다.</b></p>
    <p>그러므로, 나이가 오십 전후이거나 밤에 아프다는 이유만으로 오십견이라고 판단해서는 안되고 정확한 감별 진단이 필요합니다.</p>
    <figure><img src="images/column-3-mimics.jpg" alt="어깨가 아프면 다 오십견일까요? 오십견과 혼동하기 쉬운 질환: 회전근개 질환, 석회성 건염, 어깨 관절염, 목에서 내려오는 통증. 증상은 서로 겹칠 수 있으며 정확한 감별은 진찰과 필요한 영상검사로 합니다." width="743" height="1115" loading="lazy"></figure>
    <h3 class="sub-h">[타 질환이 오십견과 비슷한 점]</h3>
    <ul class="checks">
      <li>{ic("check")}<span><b>회전근개 질환(어깨 힘줄 손상)</b>도 팔을 들 때 아프고 야간통이 생깁니다. 파열이 있으면 근력 저하가 동반될 수 있습니다.</span></li>
      <li>{ic("check")}<span><b>석회성 건염</b>은 갑자기 극심한 통증이 생겨 팔을 거의 못 움직이기도 합니다.</span></li>
      <li>{ic("check")}<span><b>어깨 골관절염</b>도 오십견처럼 남이 도와줘도 움직임이 제한될 수 있습니다.</span></li>
      <li>{ic("check")}<span><b>목에서 내려오는 통증(목디스크 등)</b>도 어깨가 아픈 것으로 느껴질 수 있습니다.</span></li>
    </ul>
    <h3 class="sub-h">[타 질환이 오십견과 다른 점]</h3>
    <ul class="checks">
      <li>{ic("check")}<span><b>회전근개 질환(어깨 힘줄 손상)</b>은 혼자서는 팔을 못 들지만 남이 도와주면 올라가는데, 이는 관절보다는 팔을 들어 올리는 힘줄의 문제이기 때문입니다.</span></li>
    </ul>
    <p class="note">(다만 통증이 심하거나 오십견이 함께 생기면, 도움을 받아도 움직임이 제한될 수 있습니다.)</p>
    <p>오십견과 회전근개 질환을 감별하는데 참고할 만한 방법은 아래 그림과 같습니다.<br>(단, 통증을 참으며 억지로 올리지는 마세요)</p>
    <figure><img src="images/column-3-selftest.jpg" alt="집에서 아픈 쪽 어깨 확인하기: 바로 누워 왼손으로 오른팔을 받쳐 천천히 머리 쪽으로 올려 보세요. 도움을 받아도 잘 올라가지 않는다면 오십견 의심, 도움을 받으면 머리 위까지 올라간다면 회전근개 등 힘줄 질환 감별 필요. 자가 확인만으로 확진할 수 없습니다." width="743" height="1115" loading="lazy"><figcaption>오십견과 회전근개 질환 자가감별법</figcaption></figure>
    <ul class="checks">
      <li>{ic("check")}<span><b>석회성 건염, 어깨 골관절염</b>은 엑스레이로도 오십견과 구별할 수 있습니다.</span></li>
    </ul>
    <p>오십견은 관절낭의 문제이기 때문에 엑스레이에서는 뚜렷한 이상이 보이지 않는 경우가 많습니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>하지만, 똑같이 어깨가 굳는 <b>어깨 골관절염</b>의 경우엔 아래의 오른쪽 사진처럼 퇴행성 변화(관절 간격 좁아짐, 모서리 지저분함)가 나타납니다.</span></li>
    </ul>
    <figure><img src="images/column-3-xray-oa.jpg" alt="정상 어깨(왼쪽)와 관절염이 있는 어깨(오른쪽)의 X선 사진" width="563" height="360" loading="lazy"><figcaption>정상 어깨(왼쪽)와 관절염이 있는 어깨(오른쪽)의 X선 사진</figcaption></figure>
    <ul class="checks">
      <li>{ic("check")}<span><b>석회성 건염</b>도 엑스레이 상 비교적 쉽게 관찰할 수 있습니다.</span></li>
    </ul>
    <figure><img src="images/column-3-xray-calcific.jpg" alt="석회성 건염 엑스레이 사진 (화살표: 힘줄 부위의 석회 침착)" width="743" height="359" loading="lazy"><figcaption>석회성 건염 엑스레이 사진</figcaption></figure>
    <p>정리하면 다음과 같습니다.</p>
    <div class="tbl-wrap"><table class="tbl tbl-sm">
      <thead><tr><th scope="col">질환</th><th scope="col">대표적인 X선 소견</th></tr></thead>
      <tbody>
        <tr><th scope="row">오십견</th><td>대체로 관절 간격과 뼈 모양이 보존됨</td></tr>
        <tr><th scope="row">어깨 골관절염</th><td>관절 간격 감소, 골극</td></tr>
        <tr><th scope="row">석회성 건염</th><td>힘줄 부위의 하얀 석회 침착</td></tr>
      </tbody>
    </table></div>
    <p class="key"><b>어깨가 아프다고 다 오십견은 아닙니다.<br>힘줄에 문제가 생겨도, 석회가 쌓여도, 관절이 닳아도 비슷하게 아플 수 있습니다.<br>오십견인 줄 알고 기다리거나 무리하게 운동하기 전에, 무엇 때문에 아픈지부터 확인해야 합니다.</b></p>

    <h2 id="s5">오십견은 얼마나 오래 가나요?</h2>
    <p>오십견은 수개월에서 <b>수년에 걸쳐</b> 호전되는 경우가 많습니다.</p>
    <p>흔히 <b>통증기·강직기·완해기</b>로 설명하지만, 단계가 서로 겹칠 수 있고 기간도 사람마다 다릅니다.<br>통증이 줄어든 뒤에도 움직임 제한이 남는 경우가 있습니다.</p>
    <figure><img src="images/column-3-stages.jpg" alt="오십견, 언제쯤 나을까요? 회복은 보통 3단계로 진행됩니다. 1 통증기(약 3~9개월): 어깨가 아프고 밤에 통증이 심해 일상생활이 힘듭니다. 2 강직기(약 4~12개월): 통증은 조금 줄지만 어깨가 굳어 움직임이 제한됩니다. 3 완해기(약 6~12개월): 움직임이 서서히 늘어나고 일상생활이 조금씩 수월해집니다." width="743" height="1115" loading="lazy"><figcaption>오십견의 3단계 경과</figcaption></figure>

    <h2 id="s6">"오십견은 치료 안해도 기다리면 낫는다"는 말이 있던데요?</h2>
    <p><b>치료하지 않아도 호전될 수는 있습니다.<br>하지만 “그냥 두면 누구나 완전히 낫는다”고 말할 수는 없습니다.</b></p>
    <p>오십견은 시간이 지나면서 통증이 줄고 움직임이 회복되는 경향이 있습니다.<br>다만 회복에 수년이 걸리거나, 통증은 줄었어도 팔 올리기·외회전·등 뒤로 손 보내기 등의 제한이 남을 수 있습니다.<br>2025년 국내 진료지침도 <b>모든 환자가 완전한 자연 회복에 이르는 것은 아니라</b>고 정리했습니다.</p>
    <p>여기서 <b>‘통증이 없어지는 것’과 ‘어깨 기능이 회복되는 것’은 구별</b>해야 합니다.<br>덜 아파졌다고 해도 어깨가 굳어 옷 입기나 머리 감기가 불편하다면 충분히 회복됐다고 보기는 어렵습니다.</p>
    <p>치료와 재활의 목적은 <b>기다리는 동안의 통증과 생활 불편을 줄이고</b>, <b>움직임 회복을 돕기 위해서</b> 입니다.</p>

    <h2 id="s7">오십견의 치료는 어떻게 하나요?</h2>
    <p>오십견 치료는 <b>통증을 줄이면서, 굳어진 어깨의 움직임을 조금씩 회복</b>하는 것이 핵심입니다.</p>
    <p>대부분 비수술적으로 치료하며, 통증과 강직 정도에 맞춰 강도를 조절합니다.</p>
    <div class="tbl-wrap"><table class="tbl tbl-sm">
      <thead><tr><th scope="col">단계</th><th scope="col">치료의 중심</th></tr></thead>
      <tbody>
        <tr><th scope="row">1. 통증기</th><td>통증 조절과 수면 확보, 편안한 범위의 가벼운 운동</td></tr>
        <tr><th scope="row">2. 강직기</th><td>관절 가동 운동과 스트레칭으로 움직임 회복</td></tr>
        <tr><th scope="row">3. 완해기</th><td>운동 범위를 점차 넓히고 근력·일상 기능 회복</td></tr>
      </tbody>
    </table></div>
    <p>한방에서는 <b>침과 뜸, 약침, 부항, 물리치료, 한약</b> 등을 통해 통증완화와 운동 회복을 돕습니다.</p>
    <figure><img src="images/column-3-treat.jpg" alt="한의원에서는 이렇게 도와요. 몸이 스스로 풀어 가는 힘을 돕는 치료: 침(통증 가라앉히기), 전자뜸(따뜻하게 풀기), 부항(뭉친 근막 풀기), 약침(염증 다스리기), 한약(몸 안부터 회복)" width="743" height="768" loading="lazy"></figure>
    <p class="note">※ 저는 초기 '통증기'에 <b>야간통</b>이 극심해서 잠을 자기 힘든 경우에는, <b>양방 치료도 병행</b>하도록 안내드립니다. 왜냐하면 수면의 질이 떨어지면 회복도 더디고, 삶의 질도 저하되기 때문입니다.</p>

    <h2 id="s8">집에서 하는 오십견 운동 6가지</h2>
    <p>운동은 오십견 치료의 기본입니다.<br><b>하지만, 세게 한다고 좋은 것이 아닙니다.</b><br>통증을 참아가며 억지로 꺾기보다, 상태에 맞는 운동을 꾸준히 시행하는 것이 중요합니다.</p>
    <p>그림에서 빨간 표시가 아픈 쪽 어깨입니다.</p>
    <figure class="tall"><img src="images/column-3-exercise.jpg" alt="오십견 운동법(오른쪽 어깨의 경우): 1 시계추 운동(코드만 운동) 2 누워서 팔 올리기 3 앉아서 팔 올리기 4 선 자세에서 바깥돌리기 5 벽 타고 올라가기(거미운동) 6 수건으로 등 뒤 스트레칭. 통증이 심하지 않은 범위에서 부드럽게 하세요." width="724" height="2172" loading="lazy"><figcaption>오십견 운동법</figcaption></figure>
    <h3 class="sub-h">★ 운동할 때 주의할 점</h3>
    <ol class="steps">
      <li>샤워 직후나 온찜질 10~15분 뒤처럼 <b>몸을 따뜻하게 한 다음에</b> 하는 것이 좋습니다.</li>
      <li><b>시원하게 당기는 느낌까지만</b> 하고, 찌르는 통증이 오면 멈춥니다.</li>
      <li>운동 후 통증이 오래 남거나 그날 밤·다음 날 더 아프면 강도와 횟수를 줄입니다.</li>
      <li>한 번에 세게 하는 것보다 <b>하루 2~3번 가볍게</b> 하는 것이 좋습니다.</li>
    </ol>

    <h2 id="s9">마치며</h2>
    <p>오십견은 시간이 지나면서 호전되는 경우가 많지만, 회복 속도와 회복 정도는 사람마다 다릅니다.</p>
    <p>오래 불편을 겪지 않으려면 먼저 <b>무엇 때문에 아픈지 정확히 확인</b>하는 것이 중요합니다.<br>어깨가 아프다고 혼자 오십견으로 단정하지 마시고, 진찰과 필요한 검사를 받아보시기 바랍니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고자료 · 영상 자료 출처{ic("down")}</summary>
      <ol>
        <li>이호준. 흔히 발생하는 어깨통증의 감별진단. 대한의사협회지. 2014;57(8):653–660. — 오십견, 회전근개 질환, 석회성 건염 등의 감별진단. <a href="https://doi.org/10.5124/jkma.2014.57.8.653" target="_blank" rel="noopener">doi.org/10.5124/jkma.2014.57.8.653</a></li>
        <li>Lee BC, et al. Clinical Practice Guidelines for Diagnosis and Non-Surgical Treatment of Primary Frozen Shoulder. Annals of Rehabilitation Medicine. 2025;49(3):113–138. — 국내 일차성 동결견 진료지침. 진단, 자연경과, 운동 및 비수술적 치료. <a href="https://doi.org/10.5535/arm.250057" target="_blank" rel="noopener">doi.org/10.5535/arm.250057</a></li>
        <li>Hand C, Clipsham K, Rees JL, Carr AJ. Long-term outcome of frozen shoulder. Journal of Shoulder and Elbow Surgery. 2008;17(2):231–236. — 오십견의 장기 경과와 잔존 증상. <a href="https://doi.org/10.1016/j.jse.2007.05.009" target="_blank" rel="noopener">doi.org/10.1016/j.jse.2007.05.009</a></li>
        <li>Dyer BP, et al. Diabetes as a risk factor for the onset of frozen shoulder: a systematic review and meta-analysis. BMJ Open. 2023;13:e062377. — 당뇨병과 오십견 발병 위험의 연관성. <a href="https://doi.org/10.1136/bmjopen-2022-062377" target="_blank" rel="noopener">doi.org/10.1136/bmjopen-2022-062377</a></li>
        <li>Dyer BP, et al. Diabetes as a Prognostic Factor in Frozen Shoulder: A Systematic Review. Archives of Rehabilitation Research and Clinical Translation. 2021;3(3):100141. — 당뇨병 유무에 따른 오십견의 통증·기능·가동범위 예후. <a href="https://doi.org/10.1016/j.arrct.2021.100141" target="_blank" rel="noopener">doi.org/10.1016/j.arrct.2021.100141</a></li>
        <li>Qin Y, et al. Traditional Chinese medicine for frozen shoulder: An evidence-based guideline. Journal of Evidence-Based Medicine. 2023;16(2):246–258. — 중국에서 개발된 동결견 치료지침. 침치료 등 관련 치료의 효과와 근거 수준. <a href="https://doi.org/10.1111/jebm.12530" target="_blank" rel="noopener">doi.org/10.1111/jebm.12530</a></li>
      </ol>
      <p class="refs-h">영상 자료 출처</p>
      <ul>
        <li>Asia Medical Specialists. Frozen Shoulder FAQs. Fig. 4: 정상 어깨와 어깨 관절염의 엑스레이 비교. <a href="https://asiamedicalspecialists.hk/en/health-info/60/Frozen-Shoulder-FAQs" target="_blank" rel="noopener">asiamedicalspecialists.hk</a></li>
        <li>American Academy of Orthopaedic Surgeons. OrthoInfo: Calcific Tendinitis of the Shoulder. 석회성 건염 엑스레이 원출처: Suzuki K, Potts A, Anakwenze O, Singh A. Calcific Tendinitis of the Rotator Cuff: Management Options. Journal of the American Academy of Orthopaedic Surgeons. 2014;22(11):707–717. <a href="https://www.orthoinfo.org/bodypart/shoulder/calcific-tendinitis-of-the-shoulder/" target="_blank" rel="noopener">orthoinfo.org</a></li>
      </ul>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224465217044" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-4.html">칼럼 · 자다가 종아리에 쥐가 나요{ic("chev")}</a></li>
      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#area">근육통·관절통 진료 안내{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침·약침·부항{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL5_URL = 'https://jgkorea8275.co.kr/column-5.html'
COL5_TITLE = '자고 일어났더니 목이 안 돌아가요 — 목 담결림(낙침) 원인, 경과, 침치료, 주의사항'
COL5_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "자고 일어났더니 목이 안 돌아가요 — 목 담결림(낙침) 원인, 경과, 침치료, 주의사항", "datePublished": "2026-11-10", "image": ["https://jgkorea8275.co.kr/images/column-5-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-5.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL5_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "자고 일어났더니 목이 안 돌아가요", "item": "https://jgkorea8275.co.kr/column-5.html"}]}

def column5():
    title = COL5_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '자고 일어났더니 목이 안 돌아가는 목 담결림(낙침). 원인 네 가지와 자연경과·침치료 경과, 빨리 회복하는 법, 바로 진료가 필요한 경우를 정리했습니다.'
    toc = [('s1', '목의 담결림, 낙침이란?'), ('s2', '왜 생기는 걸까요?'), ('s3', '경과는 어떻게 될까요? — 자연경과 vs 침치료'),
           ('s4', '빨리 회복하려면 이것 만은 지켜 주세요'), ('s5', '마지막으로 제일 중요! 이럴 땐 바로 진료를 받으세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL5_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL5_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-5-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-5-hero.jpg">
<meta property="article:published_time" content="2026-11-10">
<script type="application/ld+json">{json.dumps(COL5_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL5_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 목 담결림</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-10">2026.11.10</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('목 담결림(낙침)은 왜 생기고, 목디스크와 어떻게 다를까요')}
      {chk('그냥 둘 때와 침치료를 받을 때의 경과')}
      {chk('빨리 회복하는 법과 바로 진료가 필요한 경우')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-5-hero.jpg" alt="담결림 · “원장님, 혹시 디스크는 아니죠?” 자고 일어나니 목이 안 돌아가요 · 목 담결림(낙침), 원인과 경과·침치료" width="743" height="743"></figure>

    <p class="lead-quote">"원장님, 자고 일어났더니 갑자기 목이 안 돌아가요."</p>
    <p>가끔 이렇게 목을 부여잡고 힘들어 하며 진료실에 들어오시는 환자분이 계십니다.</p>
    <figure><img src="images/column-5-stiff.jpg" alt="목 뒤를 손으로 감싸 쥐고 아파서 얼굴을 찡그리는 남성" width="743" height="498" loading="lazy"></figure>
    <p>자고 일어나 갑자기 목이 아프고 잘 안 돌아가는 걸 한방에서는 '<b>낙침(落枕)</b>'이라고 합니다.<br>낙침이 세게 오면 처음 며칠은 꽤 힘들 수 있습니다.</p>
    <p>오늘은 왜 이런 현상이 생기는지, 얼마나 지나야 풀리는지, 집에서는 뭘 조심하면 좋은지 말씀드리겠습니다.</p>

    <h2 id="s1">목의 담결림, 낙침이란?</h2>
    <p>"<b>담 결렸다</b>"는 말은 다들 한 번 쯤 들어보거나 써 보셨을 겁니다.<br>그중에서도 자고 일어나서 생긴 목 담결림을 <b>낙침</b>(落枕)이라고 부릅니다.<br>베개에서 목이 떨어진 채로 잤다는 뜻입니다~</p>
    <p>양방에서는 보통 목 근육이 갑자기 뭉친 <b>급성 경부통</b>(영어로는 흔히 stiff neck)으로 봅니다.</p>

    <h3 class="sub-h">목 안에서는 무슨 일이 일어난 걸까요?</h3>
    <p>목 근육이 한계를 넘으면, 더 다치지 않으려고 근육이 스스로 <b>꽉 붙잡고 버티는 상태</b>가 됩니다.<br>고개를 돌리려 하면 이 근육이 "움직이지 마!" 하고 더 세게 버티니, 아프고 돌아가지 않는 것입니다.</p>

    <h3 class="sub-h">이런 증상이 나타납니다</h3>
    <ul class="checks">
      <li>{ic("check")}<span>아침에 일어나자마자 목이 아프고 깁스한 것처럼 잘 안 돌아갑니다.</span></li>
      <li>{ic("check")}<span>한쪽으로 돌리거나 기울일 때 <b>"악!"</b> 소리가 날 만큼 아픕니다.</span></li>
      <li>{ic("check")}<span>날개뼈 안쪽, 어깨 위까지 당깁니다.</span></li>
      <li>{ic("check")}<span>아픈 쪽을 피하려고 고개가 한쪽으로 살짝 기운 채 지내기도 합니다.</span></li>
    </ul>

    <h3 class="sub-h">목디스크와는 어떻게 다를까요?</h3>
    <p>많은 분들이 "혹시 디스크 아닌가요?" 하고 걱정하십니다.</p>
    <p>목디스크는 팔이나 손까지 통증이 뻗치거나, 저리거나 힘이 빠지기도 합니다.<br>하지만, 담결림은 목과 어깨 주변만 뭉치고 아픕니다.</p>

    <h2 id="s2">왜 생기는 걸까요?</h2>
    <p>원인은 크게 네 가지입니다.<br>한 가지 만으로 생기기도 하고, 두 세 가지가 겹치는 경우도 많습니다.</p>

    <h3 class="factor"><span>① 우선, 평소 쌓인 목 근육의 피로입니다</span></h3>
    <p>목 근육은 하루 종일 무거운 머리를 받치고 있습니다.<br>이 피로가 조금씩 쌓이다가 <b>임계점을 넘는 순간</b> 탈이 납니다.</p>
    <p>같은 베개를 수 년 간 베셨는데 왜 하필 오늘 아침일까요?<br>그동안 쌓인 피로가 넘친 날이기 때문입니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>오랜 시간 스마트폰·컴퓨터 보기</span></li>
      <li>{ic("check")}<span>장거리 운전</span></li>
      <li>{ic("check")}<span>이사, 김장처럼 평소 안 하던 일로 무리</span></li>
      <li>{ic("check")}<span>잠이 부족했거나, 스트레스가 많았던 날</span></li>
    </ul>

    <h3 class="factor"><span>② 두 번째로, 자는 동안의 나쁜 자세입니다</span></h3>
    <ul class="checks">
      <li>{ic("check")}<span>엎드려서 고개를 한쪽으로 돌리고 자기</span></li>
      <li>{ic("check")}<span>소파나 의자에서 고개를 떨군 채 졸기</span></li>
      <li>{ic("check")}<span>너무 높은 베개, 또는 옆으로 누웠을 때 너무 낮은 베개</span></li>
    </ul>
    <figure><img src="images/column-5-sleep.jpg" alt="엎드려 고개를 한쪽으로 돌리고 자는 모습과 소파에 앉아 고개를 떨군 채 조는 모습" width="743" height="498" loading="lazy"></figure>
    <p>자는 동안에는 불편해도 자세를 고치지 못하니, 목 근육이 몇 시간 씩 한쪽으로 당겨진 채 버티게 됩니다.</p>

    <h3 class="factor"><span>③ 그 다음! 찬바람입니다</span></h3>
    <p>여름에는 <b>선풍기·에어컨 바람</b>, 날씨가 서늘해질 때는 <b>새벽의 찬 기운</b>이 목에 닿는 것 만으로도 근육이 움츠러듭니다.</p>
    <p>한의학에서는 이것을 <b>풍한(風寒)</b>, 즉 찬 바람이 근육에 들어왔다고 봅니다.<br>쉽게 말해 <b>목 근육이 감기에 걸린 것</b>이죠.</p>
    <p>그래서 에어컨을 많이 트는 한여름과, 일교차가 큰 환절기에 목 담결림이 유독 많습니다.</p>

    <h3 class="factor"><span>④ 마지막으로, 기저 질환이 있는 경우입니다</span></h3>
    <p><b>일자목, 목디스크, 반복되는 목 통증</b>처럼 목에 구조적인 문제가 있는 분들은 목 담결림이 자주 재발하거나 회복이 더딜 수 있습니다.</p>

    <h2 id="s3">경과는 어떻게 될까요? — 자연경과 vs 침치료</h2>
    <p>이게 제일 궁금해 하실 부분인데요.</p>

    <h3 class="sub-h">그냥 두면 (자연경과)</h3>
    <p>목 담결림은 기본적으로 <b>저절로 좋아지는 병</b>입니다.<sup>1</sup> 하지만 바로 좋아지지는 않습니다.</p>
    <p>저는 환자분들께 이렇게 말씀드립니다.</p>
    <p class="key"><b>"목 근육에 감기몸살 걸렸다고 생각하세요."</b></p>
    <p>감기몸살도 하루 만에 낫지 않고, 2~3일은 더 심해졌다가 좋아지는 경우가 많죠? 담결림도 똑같습니다. 처음 며칠은 더 심해지기도 합니다.</p>
    <p>회복되는 데 걸리는 기간도 감기처럼, 며칠이나 1주일 안에 낫는 분도 있고 2~3주 가는 분도 있습니다.</p>
    <p>그래서 처음 오신 분께 미리 말씀드립니다.</p>
    <p class="key"><b>"담 쎄게 오면 처음 2~3일은 뭘 해도 힘듭니다. 원래 그런 거니 너무 걱정하지 마세요."</b></p>
    <p>환자분들은 하루 아침에 갑자기 고개를 못 돌리니 '이거 큰 병 아닌가?', '혹시 이러다가 큰 일 나는 건 아닐까?' 불안해 하시거든요.</p>

    <h3 class="sub-h">침치료를 받으면</h3>
    <p><b>가볍게 담이 온 분</b>은 며칠 사이에 한결 편해지기도 합니다.</p>
    <p>하지만, <b>고개가 아예 안 돌아갈 만큼 심하게 온 분</b>은 침을 맞아도 처음 2~3일 정도는 힘들 수 있습니다.</p>
    <p>아래 그래프와 영상은 <b>담결림이 심하게 온 분</b>들의 경과를 제가 진료실에서 본 경험을 바탕으로 그린 예시입니다.</p>
    <figure><img src="images/column-5-course.jpg" alt="심한 목 담결림의 침치료 경과 예시: 고개가 아예 안 돌아갈 만큼 심한 경우, 침 하나는 침치료 받은 날. 그냥 둘 때는 통증이 오래 높게 이어지고, 침치료를 받을 때는 3일까지 진행한 뒤 꺾이기 시작해 정점을 찍고 내려오면서 좋아집니다." width="743" height="541" loading="lazy"></figure>
    <p>움직이는 영상으로 보시면 더 쉽습니다~</p>
    <figure class="video"><video controls playsinline preload="none" poster="images/column-5-video-poster.jpg" width="1920" height="1080" aria-label="심한 목 담결림의 경과 영상: 그냥 두었을 때는 3일까지 점점 심해지고 그 뒤로 아주 천천히 풀립니다. 침치료 1~3회는 침을 안 맞으면 더 나빠질 것을 침을 맞아서 좀 덜 나빠지게 합니다. 침치료 4~5회에 통증이 정점을 찍고 꺾이기 시작하면서 좋아지기 시작하고, 6~7회에 한 계단, 8~10회에 또 한 계단 내려옵니다."><source src="videos/column-5-course.mp4" type="video/mp4"></video></figure>
    <p>제 경험 상, 담이 세게 오면 침을 맞아도 처음 이틀, 사흘은 꽤 힘들 수 있습니다.<br>며칠 비슷하다가 어느 날 고개가 한결 잘 돌아가는 분도 계십니다.</p>
    <p class="note">영상 속 치료 횟수는 이런 경과를 설명하기 위한 예시입니다. 좋아지기 시작하는 시점과 필요한 치료 횟수는 사람마다 다릅니다.</p>
    <p>2024년에 낙침 환자를 대상으로 한 여러 임상 시험을 종합한 연구에서, 침치료를 받은 쪽의 통증이 더 줄고 목을 움직이는 범위도 더 넓어졌다고 보고했습니다.<sup>3</sup></p>
    <p>정관고려한의원에서는 목 담결림 치료를 위해 <b>침·전침, 부항(습식, 건식), 약침, 전자뜸, 온찜질, 물리치료</b> 등을 시행합니다.</p>

    <h2 id="s4">빨리 회복하려면 이것 만은 지켜 주세요</h2>

    <h3 class="factor"><span>① 따뜻하게 해 주세요</span></h3>
    <ul class="checks">
      <li>{ic("check")}<span><b>온찜질</b></span></li>
      <li>{ic("check")}<span><b>사우나, 온수 샤워</b></span></li>
    </ul>
    <p>따뜻한 샤워 물을 목에 맞으면서, 손으로 머리를 가볍게 밀어 주며 스트레칭 하는 것도 좋은 방법입니다.</p>
    <figure><img src="images/column-5-shower.jpg" alt="따뜻한 샤워 물을 목에 맞으며 손으로 머리를 가볍게 옆으로 밀어 목을 스트레칭하는 모습 세 장면" width="743" height="315" loading="lazy"></figure>

    <h3 class="factor"><span>② 찬바람과 냉찜질은 피해 주세요</span></h3>
    <p>아프다고 얼음찜질을 하시는 분들이 계시는데, 담결림에는 <b>냉찜질이 맞지 않습니다.</b></p>
    <p>선풍기·에어컨 바람도 목에 직접 닿지 않게 해 주세요. 얇은 목도리도 좋습니다~</p>

    <h3 class="factor"><span>③ 충분히 쉬고, 푹 주무세요</span></h3>
    <p>지친 근육이 회복하려면 충분한 휴식과 잠이 필요합니다.<br>아픈 동안에는 야근이나 무리한 일정을 조금 줄여 보시기 바랍니다.</p>

    <h3 class="factor"><span>④ 억지로 돌리거나 세게 주무르지 마세요</span></h3>
    <p>"풀어야지" 하고 아픈 쪽으로 자꾸 돌려 보거나, 세게 주물러 "뚝" 소리를 내면 굳은 근육이 더 놀라 단단히 버티게 됩니다.</p>
    <p><b>아프지 않은 범위 안에서만</b> 천천히 움직이시면 됩니다.</p>
    <p>그렇다고 꼼짝 않고 있는 것도 좋지 않습니다. 목 보호대도 요즘은 권하지 않습니다.<sup>2</sup> 오히려 더 굳을 수 있기 때문입니다.</p>

    <h3 class="factor"><span>⑤ 운전은 특히 조심하세요</span></h3>
    <p>고개가 잘 안 돌아가 옆이나 뒤를 살피기 어렵다면 운전은 미루세요.</p>

    <h2 id="s5">마지막으로 제일 중요! 이럴 땐 바로 진료를 받으세요</h2>
    <ul class="checks">
      <li>{ic("check")}<span><b>목이 뻣뻣하면서 열이 나거나 심한 두통이 있으면 바로 응급 진료를 받으세요.<br>아이가 열이 나면서 목을 잘 못 움직일 때도 마찬가지 입니다.</b></span></li>
      <li>{ic("check")}<span>사고 뒤 목이 아프거나 새로 팔·손이 저리거나 힘이 빠지면 신속히 진료 받으세요.</span></li>
      <li>{ic("check")}<span>통증이 계속 심해지거나 며칠이 지나도 풀리는 기미가 없으면 진료를 받으세요.</span></li>
    </ul>

    <p>목은 하루에도 수백 번 움직이며 무거운 머리를 받치고 있습니다.</p>
    <p>담 결림은 그동안 쌓인 피로에 목이 보내는 "<b>잠깐 쉬어 가자</b>"는 신호입니다.</p>
    <p>이번 기회에 그동안 쌓인 목의 피로도 한번 풀어 주시기 바랍니다.^^</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고 자료 · 그림 출처{ic("down")}</summary>
      <ol>
        <li>Vasseljen O, et al. Natural course of acute neck and low back pain in the general population: the HUNT study. Pain. 2013. <a href="https://doi.org/10.1016/j.pain.2013.03.032" target="_blank" rel="noopener">doi.org/10.1016/j.pain.2013.03.032</a></li>
        <li>Patient.info — Torticollis (목 보호대 비권장). <a href="https://patient.info/health/torticollis-leaflet/symptoms-and-diagnosis" target="_blank" rel="noopener">patient.info</a></li>
        <li>Efficacy and safety of acupuncture treatment for stiff neck: A systematic review and meta-analysis. Medicine (Baltimore). 2024. <a href="https://doi.org/10.1097/MD.0000000000040415" target="_blank" rel="noopener">doi.org/10.1097/MD.0000000000040415</a></li>
      </ol>
      <p class="refs-h">그림 출처</p>
      <ul>
        <li>삽화: 이 칼럼을 위해 새로 제작한 그림입니다.</li>
      </ul>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224472243346" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-3.html">칼럼 · 어깨가 아프면 다 오십견일까요?{ic("chev")}</a></li>
      <li><a href="index.html#area">담결림 진료 안내{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침·약침·부항{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL6_URL = 'https://jgkorea8275.co.kr/column-6.html'
COL6_TITLE = '침 치료 원리, 과학적으로 쉽게 설명드립니다 (관문조절설, 엔도르핀, 전침)'
COL6_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "침 치료 원리, 과학적으로 쉽게 설명드립니다 (관문조절설, 엔도르핀, 전침)", "datePublished": "2026-11-17", "image": ["https://jgkorea8275.co.kr/images/column-6-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-6.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL6_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "침 치료 원리, 과학적으로 쉽게 설명드립니다", "item": "https://jgkorea8275.co.kr/column-6.html"}]}

def column6():
    title = COL6_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '“원장님, 침은 어떻게 해서 낫는 거예요?” 관문조절설, 몸속 진통물질(엔도르핀), 침 자리의 변화, 뇌·신경 조절까지 침 치료의 원리를 쉽게 풀었습니다.'
    toc = [('s1', "경락은 '옛 사람들이 그린 몸의 지도'입니다"), ('s2', "① 통증이 지나가는 '문'을 조절합니다"), ('s3', '② 몸이 스스로 진통제를 만들도록 합니다'),
           ('s4', '③ 침 맞은 자리에서도 변화가 일어납니다'), ('s5', '④ 뇌와 몸 전체가 반응합니다'), ('s6', '한눈에 정리하면'), ('s7', '다시 그 학생 이야기로 돌아와서')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL6_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL6_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-6-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-6-hero.jpg">
<meta property="article:published_time" content="2026-11-17">
<script type="application/ld+json">{json.dumps(COL6_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL6_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 침 치료 원리</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-17">2026.11.17</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('경락과 경혈, 현대 과학은 어떻게 보고 있을까요')}
      {chk('침이 통증을 줄이는 네 가지 원리')}
      {chk('침은 몸이 스스로 진통제를 만들도록 깨우는 치료')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-6-hero.jpg" alt="침의 원리 · “원장님, 침은 어떻게 해서 낫는 거예요?” 침은 어떻게 통증을 줄일까요? 침 치료 원리, 과학으로 쉽게 풀어 봅니다" width="743" height="743"></figure>

    <p>오늘은 <b>침이 어떻게 우리 몸을 낫게 하는지</b>, 침치료의 원리에 대해 이야기해 보겠습니다.</p>
    <p>얼마 전, 허리가 아파 침을 맞으러 오는 고교 남학생 환자가 이렇게 물었습니다.</p>
    <p class="lead-quote">"원장님, 침은 어떻게 해서 낫는 거예요?"</p>
    <p>그래서 이렇게 설명해 주었습니다.</p>
    <p class="quote">"우리 몸에는 <b>경락</b>이라는, 기(氣)가 흐르는 길이 있어.<br>그 길 위의 중요한 지점을 <b>경혈</b>, 흔히 혈자리라고 하지.<br>침으로 혈자리를 자극하면 기가 잘 돌게 되고,<br>몸이 스스로 낫도록 돕는 거야."</p>
    <p>학생이 잠시 생각하더니 웃으며 말했습니다.</p>
    <p class="quote">"왠지…무협지 같아요.^^"</p>
    <p>듣고 보니 그럴 만합니다.<br>혈자리, 기의 흐름.<br>무협 소설에서 많이 본 말들이니까요.</p>
    <p>그래서 현대인의 관점에서 이해되기 쉽도록 과학적인 설명을 곁들여 주었습니다.<br>오늘은 그 내용을 조금 더 자세히 풀어 보겠습니다.</p>
    <figure><img src="images/column-6-talk.jpg" alt="침대에 엎드려 허리에 침을 맞고 있는 학생이 고개를 돌려 웃고, 흰 가운을 입은 한의사가 손짓하며 설명하는 모습" width="743" height="557" loading="lazy"></figure>

    <h2 id="s1">경락은 '옛 사람들이 그린 몸의 지도'입니다</h2>
    <p>경락은 수천 년 동안 환자를 보며 쌓은 경험을 정리한 <b>몸의 지도</b>입니다.<br>"여기를 자극하니 저기가 편해지더라"는 관찰을 선으로 이어 놓은 것이죠.<br>하지만 현대 해부학에서 경락이라는 관이 따로 발견된 것은 아닙니다.</p>
    <p>그렇다면 이런 질문이 생깁니다.</p>
    <p class="quote"><b>"침을 놓으면 몸 안에서 실제로 무슨 일이 일어날까요?"</b></p>
    <p>이 질문에 답하기 위해 미국과 유럽을 비롯한 여러 나라에서 연구가 이루어지고 있습니다.<br>1997년에는 미국 국립보건원(NIH)이 침 치료에 대한 합의 회의를 열기도 했습니다.<sup>1</sup></p>
    <p>아직 침의 모든 원리가 밝혀진 것은 아닙니다만, 지금까지 어떤 연구가 이루어졌는지 하나씩 살펴보겠습니다.</p>

    <h2 id="s2">① 통증이 지나가는 '문'을 조절합니다</h2>
    <h3 class="sub-h">관문조절설</h3>
    <p>어딘가에 부딪혔을 때 아픈 부위를 손으로 문지른 적 있으시죠?<br>문지르면 조금 덜 아프게 느껴질 때가 있습니다.</p>
    <p>1965년 멜잭과 월이라는 두 학자가 이 현상을 설명했습니다.<sup>2</sup><br>척수에는 통증 신호가 뇌로 올라가는 <b>문(관문)</b>이 있는데, 만지고 누르는 자극이 먼저 들어오면 이 문이 닫혀 통증 신호가 덜 올라간다는 것입니다.<br>이것을 <b>관문조절설</b>이라고 합니다.</p>
    <p>침 자극으로 통증이 줄어드는 과정에도 이러한 신경계의 조절이 관여할 수 있습니다.</p>
    <figure class="tall"><img src="images/column-6-gate.jpg" alt="같은 높이의 척수로 두 신호가 함께 들어갑니다: 허리의 아픈 곳에 놓은 침 자극과 통증 신호가 함께 척수의 ‘관문’으로 들어가고, 뇌는 통증을 덜 느낍니다" width="743" height="929" loading="lazy"><figcaption>아픈 곳에 놓은 침의 자극이 척수의 문을 닫아, 통증 신호가 덜 올라가게 합니다.</figcaption></figure>
    <p>다만 침의 효과를 관문조절설 하나로 모두 설명할 수는 없습니다.</p>

    <h2 id="s3">② 몸이 스스로 진통제를 만들도록 합니다</h2>
    <h3 class="sub-h">내인성 진통물질</h3>
    <p>우리 몸 안에는 <b>천연 진통제</b>가 있습니다.<br>엔도르핀, 엔케팔린 같은 물질입니다.<br>이런 물질을 <b>내인성 진통물질</b>이라고 합니다.<br>('내인성'은 몸 안에서 만들어진다는 뜻입니다.)</p>
    <p>1970년대 동물 실험에서, 침으로 통증이 줄어든 상태에서 이 물질들의 작용을 막는 약(날록손)을 주면 침의 진통 효과가 사라졌습니다.<sup>3</sup></p>
    <p>침의 효과가 기분 탓이 아니라, <b>몸속 진통물질 덕분</b>이라는 뜻입니다.</p>
    <p>중국의 한지성 교수는 전침의 자극 주파수에 따라 나오는 물질이 다르다는 것도 밝혔습니다.<sup>4</sup></p>
    <p>낮은 주파수에서는 엔도르핀·엔케팔린이, 높은 주파수에서는 다이노르핀이 주로 나옵니다.</p>
    <p>한마디로 요약해서 말씀드리면,</p>
    <p class="key"><b>침은 진통제를 넣는 것이 아니라,<br>몸이 진통제를 만들도록 깨우는 치료입니다.</b></p>
    <figure><img src="images/column-6-glow.jpg" alt="엎드려 허리에 침을 맞은 사람의 몸에서 침 자리부터 척추를 따라 뇌까지 빛나는 신경 신호가 퍼져 나가는 모습" width="743" height="557" loading="lazy"><figcaption>침 자극이 신경을 타고 뇌에 전해지면, 몸 안에서 천연 진통제가 퍼져 나갑니다.</figcaption></figure>

    <h2 id="s4">③ 침 맞은 자리에서도 변화가 일어납니다</h2>
    <p>2010년 학술지 『네이처 뉴로사이언스』에 흥미로운 쥐 실험 연구가 실렸습니다.</p>
    <p>침을 놓고 돌리면 그 주변 조직에서 <b>아데노신</b>이라는 물질이 늘어나고, 이 물질이 통증을 누그러뜨린다는 것입니다.<sup>5</sup></p>
    <p>또 침을 놓으면 근육을 싸고 있는 막(근막)과 결합조직이 침에 살짝 감기며 세포에 자극이 전달된다는 가설을 제시한 연구도 있습니다.<sup>6</sup></p>
    <p>침을 맞을 때 뻐근하고 묵직한 느낌, 한의학에서 말하는 <b>득기(得氣)</b>도 이 현상과 관련이 있다고 봅니다.</p>

    <h2 id="s5">④ 뇌와 몸 전체가 반응합니다</h2>
    <p>뇌 영상(fMRI) 연구에서는 침을 맞는 동안 통증과 감정을 처리하는 뇌 부위의 활동이 달라지는 모습이 관찰됐습니다.<sup>7</sup></p>
    <p>2021년에는 과학 학술지 『네이처』에 쥐의 다리 혈자리(족삼리)에 전침을 놓았더니 <b>미주신경–부신 경로</b>가 활성화되어 몸의 염증 반응이 조절되었다는 연구가 실렸습니다.<sup>8</sup></p>
    <p>침 한 자리의 자극이 신경을 타고 <b>몸 전체의 균형</b>에 영향을 준다는 것.</p>
    <p>옛 사람들이 "기의 흐름을 돕는다"고 표현한 것을, 지금의 과학은 신경과 물질의 언어로 하나씩 설명해 가고 있는 셈입니다.</p>

    <h2 id="s6">한눈에 정리하면</h2>
    <figure><img src="images/column-6-summary.jpg" alt="침치료의 원리: 침 자극을 가운데 두고 ① 통증 신호 조절(관문), ② 몸속 진통물질의 작용, ③ 침 놓은 자리의 변화, ④ 뇌·신경 조절의 네 갈래로 나뉜 그림" width="743" height="743" loading="lazy"><figcaption>침치료의 원리</figcaption></figure>
    <p>이렇게 침 자극에 대한 우리 몸의 반응은 한 가지로만 설명하기 어렵습니다.</p>
    <p><b>통증 신호의 조절, 몸속 진통물질의 작용, 침 놓은 자리의 변화, 뇌와 신경계의 반응</b> 등이 함께 연구되고 있습니다.</p>
    <p class="note">위의 번호는 설명을 위한 순서입니다. 이런 반응이 반드시 ①부터 ④까지 차례대로 일어난다는 뜻은 아닙니다.</p>

    <h2 id="s7">다시 그 학생 이야기로 돌아와서,</h2>
    <p>요즘 그 학생은 침을 맞고 나면 허리가 한결 가볍다고 합니다.</p>
    <p>이제는 "무협지 같다"는 말 대신<br>"제 몸이 진통제를 만드는 거죠?" 하고 묻습니다.^^</p>
    <p>침은 몸에 없는 것을 억지로 넣는 치료가 아닙니다.</p>
    <p class="key"><b>우리 몸이 원래 가진 회복하는 힘을 깨워 주는 치료입니다.</b></p>
    <p>경락은 옛 사람들의 지도였고,<br>과학은 지금 그 지도를 하나씩 확인해 가는 중입니다.</p>
    <p class="ps">ps. 질문하는 환자는 늘 반갑습니다. 덕분에 저도 다시 공부하게 되네요.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>NIH Consensus Conference. Acupuncture. <i>JAMA</i>. 1998;280(17):1518-1524. <a href="https://doi.org/10.1001/jama.280.17.1518" target="_blank" rel="noopener">doi:10.1001/jama.280.17.1518</a></li>
        <li>Melzack R, Wall PD. Pain mechanisms: a new theory. <i>Science</i>. 1965;150(3699):971-979. <a href="https://doi.org/10.1126/science.150.3699.971" target="_blank" rel="noopener">doi:10.1126/science.150.3699.971</a></li>
        <li>Pomeranz B, Chiu D. Naloxone blockade of acupuncture analgesia: endorphin implicated. <i>Life Sciences</i>. 1976;19(11):1757-1762. <a href="https://doi.org/10.1016/0024-3205(76)90084-9" target="_blank" rel="noopener">doi:10.1016/0024-3205(76)90084-9</a></li>
        <li>Han JS. Acupuncture: neuropeptide release produced by electrical stimulation of different frequencies. <i>Trends in Neurosciences</i>. 2003;26(1):17-22. <a href="https://doi.org/10.1016/s0166-2236(02)00006-1" target="_blank" rel="noopener">doi:10.1016/s0166-2236(02)00006-1</a></li>
        <li>Goldman N, Chen M, Fujita T, et al. Adenosine A1 receptors mediate local anti-nociceptive effects of acupuncture. <i>Nature Neuroscience</i>. 2010;13(7):883-888. <a href="https://doi.org/10.1038/nn.2562" target="_blank" rel="noopener">doi:10.1038/nn.2562</a></li>
        <li>Langevin HM, Churchill DL, Cipolla MJ. Mechanical signaling through connective tissue: a mechanism for the therapeutic effect of acupuncture. <i>FASEB Journal</i>. 2001;15(12):2275-2282. <a href="https://doi.org/10.1096/fj.01-0015hyp" target="_blank" rel="noopener">doi:10.1096/fj.01-0015hyp</a></li>
        <li>Hui KK, Liu J, Makris N, et al. Acupuncture modulates the limbic system and subcortical gray structures of the human brain: evidence from fMRI studies in normal subjects. <i>Human Brain Mapping</i>. 2000;9(1):13-25. <a href="https://doi.org/10.1002/(SICI)1097-0193(2000)9:1%3C13::AID-HBM2%3E3.0.CO;2-F" target="_blank" rel="noopener">doi:10.1002/(SICI)1097-0193(2000)9:1&lt;13::AID-HBM2&gt;3.0.CO;2-F</a></li>
        <li>Liu S, Wang Z, Su Y, et al. A neuroanatomical basis for electroacupuncture to drive the vagal-adrenal axis. <i>Nature</i>. 2021;598(7882):641-645. <a href="https://doi.org/10.1038/s41586-021-04001-4" target="_blank" rel="noopener">doi:10.1038/s41586-021-04001-4</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224480664949" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>
      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요{ic("chev")}</a></li>
      <li><a href="essay-4.html">에세이 · 불은 그대로인데 사이렌만 끄고 있지는 않습니까?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침과 전침{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL7_URL = 'https://jgkorea8275.co.kr/column-7.html'
COL7_TITLE = '얼굴이 떨리고 저릴 때, 걱정해야 할까요? (눈꺼풀 떨림, 안면경련, 구안와사, 뇌졸중 신호)'
COL7_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "얼굴이 떨리고 저릴 때, 걱정해야 할까요? (눈꺼풀 떨림, 안면경련, 구안와사, 뇌졸중 신호)", "datePublished": "2026-11-19", "image": ["https://jgkorea8275.co.kr/images/column-7-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-7.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL7_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "얼굴이 떨리고 저릴 때, 걱정해야 할까요?", "item": "https://jgkorea8275.co.kr/column-7.html"}]}

def column7():
    title = COL7_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '눈꺼풀 떨림부터 반측성 안면경련, 구안와사, 삼차신경통, 대상포진, 뇌졸중 신호까지. 걱정하지 않아도 될 떨림과 바로 119를 불러야 할 신호를 구분해 정리했습니다.'
    toc = [('s1', '먼저 결론부터'), ('s2', "얼굴에는 두 종류의 '전깃줄'이 있습니다"), ('s3', '떨릴 때'), ('s4', '얼굴 한쪽이 굳을 때'),
           ('s5', '저리거나 아플 때'), ('s6', '실제로 떨리는 것과 떨리는 느낌만 있는 것은 다릅니다'), ('s7', '이럴 땐 망설이지 마세요'),
           ('s8', '한의학에서는 어떻게 볼까요'), ('s9', '집에서 해 볼 수 있는 것'), ('s10', '한눈에 정리'), ('s11', '마치며')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL7_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL7_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-7-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-7-hero.jpg">
<meta property="article:published_time" content="2026-11-19">
<script type="application/ld+json">{json.dumps(COL7_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL7_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 얼굴 떨림·저림</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-19">2026.11.19</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('걱정하지 않아도 되는 떨림과 진료가 필요한 떨림')}
      {chk('저리고 아플 때 원인을 알려 주는 단서')}
      {chk('바로 119를 불러야 하는 뇌졸중 신호')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-7-hero.jpg" alt="얼굴 떨림·저림 · “원장님, 눈 밑이 며칠째 떨려요” 얼굴이 떨리고 저릴 때 · 얼굴 떨림·저림, 걱정할 떨림과 서두를 신호" width="743" height="743"></figure>

    <p>눈 밑이 저 혼자 파르르 떨린 적 있으신가요?<br>얼굴 한쪽이 내 살 같지 않고 멍한 느낌이 든 적은요?</p>
    <figure><img src="images/column-7-mirror.jpg" alt="거울 앞에서 눈 밑을 손가락으로 짚으며 걱정스러운 얼굴로 들여다보는 여성" width="743" height="499" loading="lazy"></figure>
    <p>이런 증상이 생기면 두 가지 마음이 듭니다.<br>"설마 큰 병인가?" 하는 걱정, 그리고 "피곤해서 그렇겠지" 하는 방심입니다.</p>
    <p>진료실에서는 두 경우를 모두 자주 봅니다.<br>걱정하지 않아도 될 분은 너무 걱정하시고, 서둘러야 할 분은 너무 늦게 오시는 경우가 많습니다.</p>
    <p>오늘은 그 둘을 구분하는 법을 쉽게 정리해 드리겠습니다.</p>

    <h2 id="s1">먼저 결론부터</h2>
    <p><b>얼굴 떨림은 대부분 피곤해서 생깁니다.</b><br>푹 자고 쉬면 대개 저절로 좋아지는 경우가 많습니다.</p>
    <p class="key alert">하지만,<br><b>얼굴이 갑자기 한쪽으로 처지거나<br>말이 어눌해지거나<br>팔다리에 힘이 빠지면</b><br>뇌졸중의 신호일 수 있으니 기다리지 마시고 <b>바로 119</b>를 부르시기 바랍니다.</p>

    <h2 id="s2">얼굴에는 두 종류의 '전깃줄'이 있습니다</h2>
    <p>우리 얼굴에는 뇌에서 나온 신경이 전깃줄처럼 퍼져 있습니다.<br>그 중 중요한 두 신경이 있습니다.</p>
    <figure class="tall"><img src="images/column-7-nerves.jpg" alt="얼굴에는 두 종류의 ‘전깃줄’이 있습니다: 안면신경은 얼굴을 ‘움직이게’ 하는 줄로 문제가 생기면 떨림·마비, 삼차신경은 얼굴을 ‘느끼게’ 하는 줄로 문제가 생기면 저림·찌릿한 통증" width="743" height="966" loading="lazy"></figure>
    <p><b>하나는 얼굴을 '움직이게' 하는 줄, 안면신경입니다.</b><br>눈을 감고, 웃고, 입을 오므리는 일을 합니다.<br>이 줄에 전기가 제멋대로 흐르면 얼굴이 떨리고, 전기가 잘 안 흐르면 얼굴이 마비됩니다.</p>
    <p><b>다른 하나는 얼굴을 '느끼게' 하는 줄, 삼차신경입니다.</b><br>손이 닿는 느낌, 뜨겁고 차가운 느낌, 아픈 느낌을 뇌로 전해 줍니다.<br>이 줄에 문제가 생기면 저리거나, 멍하거나, 찌릿하게 아픕니다.</p>
    <p>그러니까 간단히 말해,</p>
    <p class="key"><b>"떨린다"는 안면신경의 이야기,<br>"저리다·아프다"는 삼차신경의 이야기입니다.</b></p>
    <p class="note">(물론 모든 얼굴떨림과 저림이 이 두 신경 자체의 문제로 생기는 것만은 아닙니다.)</p>

    <h2 id="s3">떨릴 때</h2>
    <h3 class="factor"><span>① 눈 밑이나 눈꺼풀만 파르르 떨린다면</span></h3>
    <p>가장 흔한 경우이고, 걱정하지 않으셔도 됩니다.<br>의학적으로는 <b>안검근파동증(눈꺼풀 떨림)</b>이라고 부릅니다.</p>
    <p>잠을 못 잤거나, 신경 쓸 일이 많거나, 커피를 많이 마셨거나, 휴대폰을 오래 보셨을 때 잘 생깁니다.<br>몸이 "좀 쉬어 달라"고 보내는 신호입니다.</p>
    <figure><img src="images/column-7-rest.jpg" alt="밤늦게 침대에서 휴대폰을 보는 피곤한 여성과, 소파에 기대어 따뜻한 수건을 눈에 얹고 쉬는 여성의 두 장면" width="743" height="415" loading="lazy"></figure>
    <p>눈꺼풀 일부가 파르르 떨리다가 멈추기를 반복합니다.<br>본인은 심하게 떨리는 것 같지만, 다른 사람이 보기에는 잘 보이지 않을 정도로 미세한 경우도 많습니다.<br>보통 <b>며칠, 길면 몇 주 안에 저절로 멈춥니다.</b><sup>1</sup></p>
    <p>영양제를 찾기보다 잠을 충분히 자고 커피를 줄이고, 눈을 쉬게 해주는 것이 좋습니다.</p>
    <div class="qbox">
      <p class="qbox-h">눈꺼풀이 떨리면 마그네슘이 부족한 걸까요?</p>
      <p>눈꺼풀이 떨리면 마그네슘을 드시는 분들이 많습니다.<br>마그네슘은 신경과 근육이 정상적으로 움직이는 데 필요한 영양소입니다.</p>
      <p>실제로 심하게 부족하면 근육이 떨리거나 경련이 생길 수 있습니다.<br>하지만 건강한 사람에게 나타나는 일시적인 눈꺼풀 떨림이 대부분 마그네슘 부족 때문이라는 근거는 부족합니다.</p>
      <p>오히려 <b>피로, 수면 부족, 스트레스, 카페인 섭취</b> 등이 더 흔하게 관련됩니다.</p>
      <p>따라서 눈꺼풀이 떨린다고 무조건 마그네슘 영양제부터 드실 필요는 없습니다.</p>
    </div>

    <h3 class="factor"><span>② 눈에서 볼, 입꼬리까지 번진다면</span></h3>
    <p>이때는 이야기가 다릅니다.<br>처음에는 눈가만 떨리다가 점점 볼과 입꼬리까지, <b>얼굴 한쪽이 통째로 실룩거립니다.</b><br>몇 달이 지나도 나아지지 않고 점점 심해질 수 있습니다.<br>이것을 <b>반쪽얼굴연축(반측성 안면경련)</b>이라고 합니다.</p>
    <p>대부분은 머릿속에서 혈관이 안면신경을 꾹 누르고 있어서 생깁니다.<sup>2</sup><br>전깃줄을 계속 눌러 스파크가 튀는 것과 비슷합니다.<br>그래서 자고 쉬어서 풀리는 문제가 아닙니다.</p>
    <p><b>신경과에서 진찰을 받고, 필요하면 MRI 검사로 원인을 확인하는 것이 먼저입니다.</b><br>증상에 따라 보톡스 주사나 혈관을 신경에서 떼어 놓는 수술(미세혈관감압술)로 좋아질 수 있습니다.</p>
    <figure class="tall"><img src="images/column-7-spread.jpg" alt="떨림, 어디까지 번지는지 보세요: 눈 밑에서만 파르르 떨리면 대부분 피로 신호(안검근파동증)로 푹 쉬면 대개 멈추고, 눈에서 볼, 입꼬리까지 한쪽으로 번지면 반측성 안면경련 가능성이 있어 신경과 진료가 먼저입니다" width="743" height="966" loading="lazy"></figure>
    <p><b>기억하실 점은 한 가지입니다.</b></p>
    <p>눈꺼풀만 가끔 떨린다면 대부분 피로와 관련이 있지만, 떨림이 오래 지속되거나 심해지고 같은 쪽 입 주변까지 번진다면 신경과 진료를 받아보는 것이 좋습니다.</p>

    <h2 id="s4">얼굴 한쪽이 굳을 때</h2>
    <h3 class="factor"><span>귀 뒤가 아프고, 얼굴이 먹먹하고, 맛이 이상하다면</span></h3>
    <p>흔히 '입이 돌아간다'고 하는 <b>구안와사(안면신경마비)</b>를 생각해 볼 수 있습니다.<br>그 중 뚜렷한 원인이 확인되지 않는 경우를 '벨마비'라고 합니다.</p>
    <p>귀 뒤 통증, 얼굴이 먹먹한 느낌, 맛이 이상한 느낌이 하루 이틀 먼저 오고, 그 뒤에 한쪽 눈이 잘 안 감기고 물을 마시면 입가로 새는 일이 생깁니다.</p>
    <p class="key">안면신경마비는<br><b>증상이 시작되고 72시간(3일) 안에<br>병원에서 스테로이드 치료를 시작하는 것</b>이<br>회복에 가장 중요합니다.<sup>5,6</sup></p>
    <p>저는 평소 스테로이드를 되도록 피하자고 말씀드리는 편이지만, 이 경우만큼은 꼭 필요한 치료입니다.</p>
    <p>다만 갑자기 얼굴이 마비되었다면 벨마비인지 뇌졸중인지 먼저 구별해야 합니다.<br>스스로 판단하지 마시고 신속하게 진료를 받으시기 바랍니다.</p>
    <p>침치료 등은 환자의 상태에 따라 병원 치료와 함께 보조적으로 고려할 수 있습니다.</p>

    <h2 id="s5">저리거나 아플 때</h2>
    <p>감각이 이상할 때는 <b>'어떻게' 이상한지</b>가 원인을 알려 주는 단서입니다.</p>
    <h3 class="factor"><span>① 찌릿! 전기 오듯 몇 초간 아프다면</span></h3>
    <p>세수하거나, 양치하거나, 찬바람을 맞을 때 얼굴에 전기가 튀는 것처럼 확 아팠다가 멈춥니다.<br>삼차신경이 예민해져서 생기는 <b>삼차신경통</b>일 수 있습니다.<br>자꾸 반복되면 진료를 받으시기 바랍니다.<sup>3</sup></p>
    <h3 class="factor"><span>② 화끈·따끔하다가 물집이 생겼다면</span></h3>
    <p><b>대상포진</b>일 수 있습니다.<br>몸의 면역력이 떨어졌을 때 얼굴 한쪽에 잘 생깁니다.<br>얼굴 대상포진은 대부분 삼차신경을 따라 생기고, 특히 이마와 눈 주변에 많습니다.<br>물집이 보이기 전에 따갑고 아픈 느낌만 먼저 오기도 해서 처음엔 다른 병으로 오해하기 쉽습니다.</p>
    <p>대상포진은 가능한 한 빨리 진료를 받아 항바이러스제 치료가 필요한지 확인하는 것이 좋습니다.</p>
    <p>특히 눈 근처나 코끝에 물집이 생겼다면 눈에도 영향을 줄 수 있으므로 신속한 진료가 필요합니다.</p>
    <p>귀 주변에 물집이 생기면서 얼굴까지 마비되는 경우(람세이헌트 증후군, 안면신경 쪽에 생기는 경우)<sup>4</sup>도 있어 서둘러야 합니다.</p>
    <h3 class="factor"><span>③ 검사는 괜찮다는데 은근히 저리다면</span></h3>
    <p>검사를 받아도 특별한 원인이 발견되지 않는 경우가 있습니다.<br><b>스트레스가 심하거나, 숨을 지나치게 빠르게 쉬거나, 턱 주변 근육이 긴장</b>되어 있을 때도 얼굴이 얼얼하거나 불편한 느낌이 들 수 있습니다.</p>
    <p>다만 한쪽 얼굴의 감각이 실제로 떨어지거나 증상이 계속된다면 다시 진료를 받아보는 것이 좋습니다.</p>

    <h2 id="s6">실제로 떨리는 것과 떨리는 느낌만 있는 것은 다릅니다</h2>
    <p>환자분들은 두 경우를 모두 "얼굴이 떨린다"고 표현하기도 합니다.<br>하지만 자세히 살펴보면 차이가 있습니다.</p>
    <p><b>첫 번째는 실제로 근육이 움직이는 경우입니다.</b></p>
    <p>눈꺼풀이나 입꼬리가 파르르 움직이거나 씰룩거립니다.<br>이때는 근육을 움직이는 신경의 문제를 먼저 생각합니다.</p>
    <p><b>두 번째는 겉으로 움직임이 없는데 떨리는 느낌만 있는 경우입니다.</b></p>
    <p>피부 아래에서 무언가 꿈틀거리거나 전기가 흐르는 듯한 느낌이 들기도 합니다.<br>이런 경우에는 아주 미세한 근육 떨림일 수도 있고, 감각신경에서 생긴 이상한 느낌일 수도 있습니다.</p>
    <p>따라서 실제 근육이 움직이는지, 단지 그런 느낌만 있는지를 구별하는 것이 중요합니다.<br>증상이 나타날 때 휴대전화로 짧은 영상을 찍어두면 진료에 도움이 될 수 있습니다.</p>

    <h2 id="s7">이럴 땐 망설이지 마세요</h2>
    <p>이 글에서 가장 중요한 부분입니다.<br>아래 중 하나라도 <b>갑자기</b> 생겼다면, 내일 병원 갈 일이 아닙니다.<br><b>지금 바로 119입니다.</b></p>
    <figure class="tall"><img src="images/column-7-stroke.jpg" alt="이런 증상이 갑자기 생기면 바로 119: ① “이~” 하고 웃어 보기 — 얼굴 한쪽이 처지거나 입꼬리가 비뚤어진다, ② 두 팔 앞으로 들기 — 한쪽 팔이 스르르 내려간다, ③ 말해 보기 — 말이 꼬이거나 하고 싶은 말이 안 나온다. 증상이 시작된 시각을 꼭 기억해 두세요" width="743" height="1329" loading="lazy"></figure>
    <ul class="checks">
      <li>{ic("check")}<span>얼굴 한쪽이 갑자기 처지거나 입꼬리가 비뚤어진다.</span></li>
      <li>{ic("check")}<span>한쪽 팔이나 다리에 힘이 빠진다.</span></li>
      <li>{ic("check")}<span>말이 어눌해지거나 말을 이해하기 어렵다.</span></li>
      <li>{ic("check")}<span>한쪽 얼굴의 감각이 갑자기 둔해진다.</span></li>
      <li>{ic("check")}<span>갑자기 한쪽 눈이 잘 안 보이거나, 물체가 두 개로 보인다.</span></li>
      <li>{ic("check")}<span>갑자기 걷기 어려울 정도로 어지럽거나 극심한 두통이 생긴다.</span></li>
    </ul>
    <p>이런 증상은 <b>뇌졸중(중풍)</b>의 신호일 수 있습니다.<br>뇌졸중은 뇌혈관이 막히거나 터져서 뇌의 기능에 문제가 생기는 질환입니다.</p>
    <p>특히 뇌혈관이 막힌 경우에는 정해진 시간 안에 치료를 시작해야 효과를 기대할 수 있는 치료들이 있습니다.<sup>7</sup><br>따라서 빨리 병원에 도착하는 것이 중요합니다.</p>
    <p>119에 연락할 때는 증상이 언제 시작되었는지, 마지막으로 정상이었던 시각이 언제인지 알려주시기 바랍니다.</p>
    <figure><img src="images/column-7-call.jpg" alt="소파에 앉은 노인이 두 팔을 앞으로 들었는데 한쪽 팔이 내려가고, 옆에서 가족이 노인의 어깨를 짚으며 전화로 119에 연락하는 두 장면" width="743" height="415" loading="lazy"></figure>
    <p>또 한 가지 기억하실 점이 있습니다.</p>
    <p><b>갑자기 한쪽 얼굴의 감각만 둔해졌더라도 뇌졸중일 가능성을 배제할 수 없습니다.</b><br>몇 분 뒤 정상으로 돌아왔다고 안심해서도 안 됩니다.<br>뇌혈관이 일시적으로 막혔다가 다시 뚫리는 현상(TIA)일 수도 있기 때문입니다.<br>이런 경우는 앞으로 뇌졸중이 발생할 위험을 알리는 경고 신호가 될 수 있습니다.</p>

    <h2 id="s8">한의학에서는 어떻게 볼까요</h2>
    <p>한의학에서는 떨리고, 저리고, 갑자기 생기는 증상을 바람에 빗대어 <b>풍(風)</b>이라고 불렀습니다.<br>바람이 나뭇잎을 흔들 듯, 몸의 기운이 흔들리면 얼굴이 떨리고 저리다고 본 것이죠.<br>그 바탕에는 몸이 지쳐서 근육과 신경에 영양이 충분히 가지 못하는 상태, 즉 기혈(氣血, 몸의 기운과 혈액)이 부족한 상태로 보기도 합니다.</p>
    <p>솔직하게 말씀드리면, 위에서 "바로 119", "신경과 진료"라고 적은 경우는 그쪽이 먼저입니다.</p>
    <p>그렇다면 한의학적 치료는 언제 도움이 될까요?</p>
    <h3 class="sub-h">피곤해서 오는 떨림과 저림</h3>
    <p>수면 상태와 피로, 스트레스 등을 살펴보고 필요에 따라 침치료나 생활관리를 보조적으로 고려할 수 있습니다.</p>
    <h3 class="sub-h">구안와사가 회복되는 동안</h3>
    <p>필요한 병원 치료를 받으면서 침치료 등을 함께 합니다.</p>
    <h3 class="sub-h">검사는 괜찮은데 계속 불편할 때</h3>
    <p>몸 상태와 생활습관을 함께 살펴보고, 증상을 악화시키는 요인이 있는지 확인합니다.<br>다만 증상이 지속되거나 악화된다면 추가 검사가 필요한지 다시 판단해야 합니다.</p>
    <figure><img src="images/column-7-acu.jpg" alt="침대에 편안히 누운 여성의 얼굴에 흰 가운을 입은 한의사가 가는 침을 놓는 모습" width="743" height="499" loading="lazy"></figure>
    <p>얼굴에 침을 맞는다고 하면 겁이 나실 수 있는데요.<br>머리카락만큼 가는 침을 쓰기 때문에 생각보다 훨씬 덜 아픕니다.</p>

    <h2 id="s9">집에서 해 볼 수 있는 것</h2>
    <p>단순한 눈꺼풀 떨림이라면 다음과 같은 생활관리가 도움이 될 수 있습니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span><b>잠 충분히 자기</b> — 수면 부족은 눈꺼풀 떨림의 흔한 유발 요인입니다.</span></li>
      <li>{ic("check")}<span><b>커피 줄이기</b> — 카페인을 많이 마신다면 섭취량을 줄여보세요.</span></li>
      <li>{ic("check")}<span><b>눈 쉬게 하기</b> — 휴대전화나 컴퓨터를 오래 사용했다면 중간중간 쉬어주세요.</span></li>
      <li>{ic("check")}<span><b>스트레스 관리하기</b> — 충분한 휴식과 규칙적인 생활이 도움이 됩니다.</span></li>
      <li>{ic("check")}<span><b>증상 기록하기</b> — 언제, 어느 부위가, 얼마나 오래 떨리거나 저렸는지 적어두세요.</span></li>
    </ul>
    <p>단, 갑작스러운 얼굴 감각저하나 마비가 나타났다면 이런 방법으로 기다리지 말고 즉시 진료를 받아야 합니다.</p>

    <h2 id="s10">한눈에 정리</h2>
    <div class="tbl-wrap"><table class="tbl tbl-sm sum">
      <thead><tr><th scope="col">이럴 때</th><th scope="col">생각할 것</th><th scope="col">이렇게</th></tr></thead>
      <tbody>
        <tr><th scope="row">눈꺼풀만 가끔 파르르</th><td>피로·잠 부족·커피<br>(안검근파동증)</td><td>푹 쉬기.<br>한 달 넘게 가면 진료</td></tr>
        <tr><th scope="row">떨림이 얼굴 한쪽으로 번짐</th><td>반측성 안면경련</td><td>신경과 진료</td></tr>
        <tr><th scope="row">전기 오듯 몇 초간 찌릿</th><td>삼차신경통</td><td>반복되면 진료</td></tr>
        <tr><th scope="row">화끈·따끔하다가 물집</th><td>대상포진</td><td>바로 진료</td></tr>
        <tr><th scope="row">귀 뒤 통증 후 눈·입이 한쪽만 안 움직임</th><td>구안와사<br>(안면신경마비)</td><td>3일 안에 병원<br>(스테로이드 치료)</td></tr>
        <tr class="hot"><th scope="row">갑자기 얼굴이 처지거나, 한쪽 얼굴의 감각이 둔해지거나, 말이 어눌해지거나 팔다리에 힘이 빠짐</th><td>뇌졸중(중풍) 가능성</td><td><b>바로 119</b></td></tr>
      </tbody>
    </table></div>

    <h2 id="s11">마치며</h2>
    <p>얼굴이 떨리거나 저린다고 해서 모두 큰 병은 아닙니다.</p>
    <p>하지만 떨림이 점점 심해지거나, 얼굴의 감각이 갑자기 둔해지거나, 얼굴마비와 말이 어눌해지는 증상이 나타난다면 그냥 넘기지 마세요.</p>
    <p>중요한 것은 무조건 걱정하는 것도, 무조건 참는 것도 아닙니다.</p>
    <p class="key"><b>어떤 증상인지 구별하고, 필요한 때에 진료를 받는 것입니다.</b></p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Barmettler A, et al. Eyelid myokymia: not always benign. <i>Orbit</i>. 2011;30(6):289-90.</li>
        <li>Lu AY, et al. Hemifacial spasm and neurovascular compression. <i>ScientificWorldJournal</i>. 2014;2014:349319.</li>
        <li>Cruccu G, et al. Trigeminal neuralgia: New classification and diagnostic grading. <i>Neurology</i>. 2016;87(2):220-8.</li>
        <li>Sweeney CJ, Gilden DH. Ramsay Hunt syndrome. <i>J Neurol Neurosurg Psychiatry</i>. 2001;71(2):149-54.</li>
        <li>Baugh RF, et al. Clinical practice guideline: Bell's palsy. <i>Otolaryngol Head Neck Surg</i>. 2013;149(3 Suppl):S1-27.</li>
        <li>Madhok VB, et al. Corticosteroids for Bell's palsy. <i>Cochrane Database Syst Rev</i>. 2016;7:CD001942.</li>
        <li>Powers WJ, et al. Guidelines for the Early Management of Acute Ischemic Stroke: 2019 Update. <i>Stroke</i>. 2019;50(12):e344-e418.</li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224483198255" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요{ic("chev")}</a></li>
      <li><a href="column-4.html">칼럼 · 자다가 종아리에 쥐가 나요{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 · 침과 전침{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL8_URL = 'https://jgkorea8275.co.kr/column-8.html'
COL8_TITLE = '어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요? 치료방법과 회복기간'
COL8_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요? 치료방법과 회복기간", "datePublished": "2026-11-21", "image": ["https://jgkorea8275.co.kr/images/column-8-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-8.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL8_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요?", "item": "https://jgkorea8275.co.kr/column-8.html"}]}

def column8():
    title = COL8_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '회전근개 부분 파열은 수술 없이 좋아지는 경우가 많습니다. 수술이 필요한 경우, 치료 기간, 재활운동·침치료·주사치료, 집에서 하는 단계별 어깨 운동까지 정리했습니다.'
    toc = [('s1', '회전근개 부분 파열이란'), ('s2', '수술해야 하나요?'), ('s3', '얼마나 치료 받아야 하나요?'), ('s4', '치료는 어떻게 하나요?'),
           ('s5', '회복 중에는 이런 동작을 피하세요'), ('s6', '집에서 하는 어깨 재활운동'), ('s7', '꼭 기억하세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL8_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL8_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-8-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-8-hero.jpg">
<meta property="article:published_time" content="2026-11-21">
<script type="application/ld+json">{json.dumps(COL8_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL8_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 회전근개 파열</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-21">2026.11.21</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('회전근개 부분 파열, 수술이 필요한 경우와 아닌 경우')}
      {chk('치료 기간과 재활운동·침치료·주사치료')}
      {chk('회복 중 피할 동작과 집에서 하는 단계별 어깨 운동')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-8-hero.jpg" alt="회전근개손상 · “원장님, 꼭 수술해야 하나요?” 어깨 힘줄이 찢어졌대요 · 회전근개 부분 파열, 수술 여부와 회복기간" width="743" height="743"></figure>

    <p>어깨가 아파 검사를 받았는데 <b>"회전근개 힘줄이 일부 찢어졌습니다"</b>라는 말을 들으면 걱정부터 됩니다.</p>
    <p class="quote">"수술해야 하나요?"<br>"얼마나 치료 받아야 낫나요?"<br>"운동은 언제 다시 할 수 있나요?"</p>
    <p>진료실에서 자주 듣는 질문입니다.</p>
    <p>결론부터 말씀드리면,</p>
    <p class="key"><b>회전근개 부분 파열은 수술 없이 좋아지는 경우가 많습니다.</b></p>
    <p>(단, <b>다친 직후 팔을 갑자기 못 들거나 힘이 크게 떨어졌다면</b> 수술도 고려해 봐야 합니다.)</p>

    <h2 id="s1">회전근개 부분 파열이란</h2>
    <p>회전근개는 어깨를 움직이고 잡아주는 <b>네 개의 근육과 힘줄</b>입니다.<br>그중 <b>극상근 힘줄</b>이 가장 흔히 손상됩니다.</p>
    <ul class="dl">
      <li><b>부분 파열</b> : 힘줄이 일부만 찢어진 상태</li>
      <li><b>전층 파열</b> : 힘줄이 겉부터 속까지 찢어진 상태</li>
    </ul>
    <figure><img src="images/column-8-tear.jpg" alt="어깨 관절 해부 그림: 위팔뼈 머리 위를 덮는 회전근개 힘줄의 일부가 찢어져 붉게 보이고, 오른쪽 원 안에 찢어진 부분을 확대해 보여 줍니다" width="743" height="495" loading="lazy"><figcaption>그림 1. 회전근개 힘줄이 일부 찢어진 모습</figcaption></figure>
    <p>힘줄이 찢어지는 원인은 크게 두 가지입니다.</p>
    <h3 class="sub-h">나이가 들면서 조금씩 닳아서</h3>
    <p>오랜 세월 어깨를 쓰면서 힘줄이 약해져 찢어집니다. 가장 흔한 경우입니다.</p>
    <h3 class="sub-h">다쳐서</h3>
    <p>넘어지며 팔을 짚거나, 무거운 것을 갑자기 들다가 찢어지기도 합니다.</p>

    <h2 id="s2">수술해야 하나요?</h2>
    <p><b>회전근개 부분 파열은 대부분 수술 없이 치료할 수 있습니다.</b></p>
    <p class="quote">"그냥 두면 더 찢어지지 않을까요?"</p>
    <p>그럴 수 있습니다.<br>하지만 수술 없이 지켜본 여러 연구에서 <b>약 2년 동안 환자 4명 중 3명꼴로 파열이 더 커지지 않았습니다.</b><sup>1</sup></p>
    <p>그렇다고 <b>그냥 방치해도 된다는 뜻은 아닙니다.</b><br>어깨에 무리가 가는 동작을 피하고, 치료하면서 회복 상태를 살펴봐야 합니다.<br>통증이 다시 심해지거나 팔의 힘이 떨어지면 진료를 받고, 필요하면 초음파나 MRI로 확인합니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">이럴 때는 정형외과에서 수술 상담을 받으세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>넘어지거나 다친 뒤 <b>팔을 거의 들지 못할 때</b></span></li>
        <li>{ic("check")}<span>예전보다 팔을 들거나 바깥으로 돌리는 <b>힘이 뚜렷하게 약해졌을 때</b></span></li>
        <li>{ic("check")}<span>힘줄이 <b>절반 이상</b> 찢어지고 팔을 쓰기가 계속 힘들 때</span></li>
        <li>{ic("check")}<span>충분히 치료했는데도 <b>밤에 아프고 생활이 불편할 때</b></span></li>
      </ul>
      <p>특히 다친 뒤 갑자기 팔에 힘이 빠졌다면 <b>몇 달씩 기다리지 말고 바로 진료 받으세요.</b><sup>2</sup></p>
    </div>

    <h2 id="s3">얼마나 치료 받아야 하나요?</h2>
    <ol class="steps">
      <li><b>처음 몇 주</b><br>통증이 줄어드는지 살펴봅니다.</li>
      <li><b>3개월</b><br>치료하며 경과를 봅니다.<br>통증이 좋아져도 <b>힘이 돌아오는 데는 시간이 더 걸립니다.</b></li>
      <li><b>6개월</b><br>수술을 생각하기 전까지는 <b>6개월 정도 충분히 치료</b>하는 것이 좋습니다.<sup>3</sup></li>
    </ol>
    <p>검사 결과에 너무 겁먹지 않으셔도 됩니다.<br>실제로 부분 파열이 있어도 <b>아프지 않은 사람이 많습니다.</b><sup>4</sup></p>
    <p>찢어진 힘줄이 검사 사진에서 완전히 붙지 않았더라도, 통증 없이 일상 생활을 하는 분들이 있습니다.</p>
    <p class="key"><b>아프지 않고 팔의 힘과 움직임이<br>충분히 돌아왔다면, 회복된 것으로 봅니다.</b></p>
    <p>다만 힘줄이 완전히 아문 것은 아닐 수 있으므로, <b>무리한 운동은 조심해야 합니다.</b></p>

    <h2 id="s4">치료는 어떻게 하나요?</h2>
    <p>수술이 아니라면, 찢어진 힘줄을 바로 붙이는 주사나 약은 아직 양방에도 한방에도 없습니다.</p>
    <p>그래서 치료의 목표는 <b>통증을 줄이고, 힘줄이 스스로 회복할 수 있는 환경을 만드는 것</b>입니다.</p>

    <h3 class="factor"><span>치료의 중심, 재활운동</span></h3>
    <p>재활운동은 어깨의 움직임과 힘을 되찾는 데 도움이 됩니다.<br>그래서 진료지침에서도 <b>운동재활을 우선 치료</b>로 권고합니다.<sup>5</sup></p>

    <h3 class="factor"><span>침치료는 재활운동을 할 수 있게 돕습니다</span></h3>
    <p>통증이 심하면 재활운동을 제대로 하기 어렵습니다. 이때 침치료가 도움이 됩니다.</p>
    <p>침치료는 <b>통증을 줄이고 굳은 어깨를 풀어 주어</b>, 재활운동을 시작하기 쉽게 합니다.</p>
    <p>여러 임상시험을 모아 분석한 연구에서, 침치료는 치료 초기(3개월 이내)에 <b>통증을 줄이고 어깨의 움직임을 개선하는 데 도움이 됐습니다.</b><sup>6</sup></p>
    <p>동물실험에서는 전침(침에 약한 전기를 흘려 주는 치료)이 손상된 힘줄의 염증을 줄이고, 힘줄을 더 튼튼하게 했다는 결과도 있습니다.<sup>7</sup><br>다만 사람에게서 같은 효과가 있는지는 아직 연구가 더 필요합니다.</p>

    <h3 class="factor"><span>양방 주사치료는 필요할 때만</span></h3>
    <p>밤에 아파 잠을 못 자거나 통증이 너무 심하다면, 양방 주사치료를 함께 받으실 수 있습니다.</p>
    <p>스테로이드 주사는 통증과 염증을 줄이지만, <b>찢어진 힘줄을 붙이는 치료는 아닙니다.</b></p>
    <p>진료지침에서는 단기간의 통증 완화를 위해 <b>스테로이드 주사 한 차례 정도만</b> 고려할 수 있다고 합니다.<sup>8</sup><br>반복해서 맞으면 오히려 힘줄에 좋지 않을 수 있어 주의해야 합니다.<sup>9</sup></p>
    <p>혈소판 풍부 혈장(PRP) 주사도 쓰입니다. 통증을 줄이는 데 도움이 될 수 있지만, 연구마다 결과가 달라 아직 확실한 근거는 부족합니다.<sup>3,10</sup></p>

    <h3 class="factor"><span>힘줄을 약하게 만드는 요인 피하기</span></h3>
    <ul class="checks">
      <li>{ic("check")}<span>흡연은 회전근개 파열의 위험 요인입니다. <b>이번 기회에 끊으시기 바랍니다.</b><sup>11</sup></span></li>
      <li>{ic("check")}<span>아픈데 무리해서 운동하면 손상된 힘줄에 부담을 줄 수 있으니 피하셔야 합니다.</span></li>
    </ul>

    <h2 id="s5">회복 중에는 이런 동작을 피하세요</h2>
    <p>치료 받는 동안에는 다음과 같은 <b>어깨에 큰 힘이 들어가는 동작</b>을 피하세요.</p>
    <ul class="checks avoid">
      <li>{ic("x")}<span>높은 선반 위의 물건 내리기</span></li>
      <li>{ic("x")}<span>차 안에서 몸을 뒤로 돌려 뒷자리 물건 잡기</span></li>
      <li>{ic("x")}<span>아픈 쪽 어깨를 깔고 누워 자기</span></li>
      <li>{ic("x")}<span>무거운 덤벨 들기와 팔굽혀펴기</span></li>
      <li>{ic("x")}<span>아픈데도 억지로 하는 스트레칭</span></li>
    </ul>
    <p><b>골프와 배드민턴 등의 운동은 충분히 회복될 때까지 쉬세요.</b></p>
    <p>운동을 하다 보면 나도 모르게 무리하게 되기 쉽습니다.<br>통증이 없어지고 팔의 힘과 움직임이 충분히 돌아온 뒤 다시 시작하세요.</p>

    <h2 id="s6">집에서 하는 어깨 재활운동</h2>
    <p>가벼운 재활운동은 힘줄을 바로 붙이는 운동이 아니라, <b>어깨가 굳지 않도록 하고 나중에 힘을 되찾기 위한 것</b>입니다.</p>
    <p>통증이 심할 때는 쉬는 것이 먼저이고, 통증이 줄면 <b>아프지 않은 범위에서</b> 시작하세요.</p>

    <h3 class="sub-h">[1단계] 통증이 조금 가라앉으면</h3>
    <ul class="dl">
      <li><b>추 운동</b> : 탁자를 짚고 숙여, 힘 뺀 팔을 작게 흔듭니다.</li>
      <li><b>탁자 밀기</b> : 탁자 위 수건을 앞으로 천천히 밀어 줍니다.</li>
    </ul>
    <figure><img src="images/column-8-ex1.jpg" alt="탁자를 한 손으로 짚고 몸을 숙여 반대쪽 팔을 힘 빼고 늘어뜨린 추 운동 자세와, 의자에 앉아 탁자 위 수건을 손으로 앞으로 밀어 주는 탁자 밀기 자세" width="743" height="380" loading="lazy"><figcaption>그림 2. 추 운동(왼쪽) · 탁자 밀기(오른쪽)</figcaption></figure>

    <h3 class="sub-h">[2단계] 팔을 움직이기가 조금 편해지면</h3>
    <ul class="dl">
      <li><b>벽 타기</b> : 손가락으로 벽을 타고, 아프지 않은 높이까지만 올라갑니다.</li>
      <li><b>날개뼈 모으기</b> : 가슴을 펴고 날개뼈를 모아 5초 버팁니다.</li>
    </ul>
    <figure><img src="images/column-8-ex2.jpg" alt="벽 앞에 서서 손가락으로 벽을 타고 팔을 올리는 벽 타기 자세와, 의자에 앉아 가슴을 펴고 양쪽 날개뼈를 모으는 뒷모습" width="743" height="372" loading="lazy"><figcaption>그림 3. 벽 타기(왼쪽) · 날개뼈 모으기(오른쪽)</figcaption></figure>

    <h3 class="sub-h">[3단계] 통증이 충분히 가라앉으면</h3>
    <ul class="dl">
      <li><b>밴드 바깥 돌리기</b> : 팔꿈치를 옆구리에 붙이고, 약한 밴드를 천천히 바깥으로 당깁니다.</li>
    </ul>
    <figure><img src="images/column-8-ex3.jpg" alt="옆구리와 팔꿈치 사이에 수건을 끼우고 팔꿈치를 붙인 채, 벽 손잡이에 묶은 초록색 밴드를 바깥쪽으로 천천히 당기는 중년 남성" width="743" height="557" loading="lazy"><figcaption>그림 4. 밴드 바깥 돌리기: 약한 강도로 시작하세요</figcaption></figure>
    <p class="key alert"><b>운동하다 아프거나 다음 날 더 아프면, 운동량을 줄이거나 쉬세요.</b></p>

    <h2 id="s7">꼭 기억하세요</h2>
    <p>오늘 내용을 다섯 가지로 정리하면 이렇습니다.</p>
    <ol class="steps">
      <li><b>어깨 힘줄(회전근개)의 부분 파열은 대부분 수술 없이 좋아집니다.</b></li>
      <li><b>다친 뒤 팔을 못 들거나 힘이 확 빠지면 바로 진료를 받으세요.</b><br>이때는 수술이 필요할 수 있습니다.</li>
      <li><b>치료는 3~6개월 꾸준히 받으세요.</b><br>통증은 먼저 줄고, 힘은 천천히 돌아옵니다.</li>
      <li><b>회복의 중심은 재활운동입니다.</b><br>침치료는 통증을 줄여 재활운동을 할 수 있게 돕습니다. 스테로이드 주사는 통증이 심할 때 한 차례 고려할 수 있지만, 반복해서 맞는 것은 신중해야 합니다.</li>
      <li><b>회복될 때까지 스포츠 활동은 쉬고,</b><br>어깨에 무리가 가는 동작은 피하세요.</li>
    </ol>
    <p>MRI 사진 상 깨끗해지는 것보다,</p>
    <p class="key"><b>아프지 않고 팔을 편하게 쓰는 것이 진짜 회복</b>입니다.</p>
    <p>조급해하지 마시고, 한 단계씩 어깨를 회복해 나가시기 바랍니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌 · 그림 안내{ic("down")}</summary>
      <ol>
        <li>Garcia MJ, et al. Disparities in Rotator Cuff Tear Progression Definitions and Rates: A Systematic Review. <i>JBJS Open Access</i>. 2024;9(4):e24.00097. <a href="https://doi.org/10.2106/JBJS.OA.24.00097" target="_blank" rel="noopener">doi.org/10.2106/JBJS.OA.24.00097</a></li>
        <li>AAOS OrthoInfo. Rotator Cuff Tears.</li>
        <li>Kany J, et al. (ESSKA-ESA). The 2026 formal consensus on partial-thickness posterosuperior rotator cuff tears, Part 2. <i>Knee Surg Sports Traumatol Arthrosc</i>. 2026. <a href="https://doi.org/10.1002/ksa.70622" target="_blank" rel="noopener">doi.org/10.1002/ksa.70622</a></li>
        <li>Johns Hopkins Medicine. Partial Rotator Cuff Tear.</li>
        <li>Desmeules F, et al. Rotator Cuff Tendinopathy: Diagnosis, Nonsurgical Medical Care, and Rehabilitation—A Clinical Practice Guideline. <i>J Orthop Sports Phys Ther</i>. 2025;55(4):235-274. <a href="https://doi.org/10.2519/jospt.2025.13182" target="_blank" rel="noopener">doi.org/10.2519/jospt.2025.13182</a></li>
        <li>Zhang HN, et al. Efficacy comparison between acupuncture and other modalities in the treatment of rotator cuff diseases: meta-analysis of randomized controlled trials. <i>Am J Transl Res</i>. 2024;16(2):599-616. <a href="https://doi.org/10.62347/NCRJ1270" target="_blank" rel="noopener">doi.org/10.62347/NCRJ1270</a></li>
        <li>Song W, et al. Electro-acupuncture promotes repair of rotator cuff injury in rats. <i>Nan Fang Yi Ke Da Xue Xue Bao</i>. 2020;40(10):1513-1517. <a href="https://doi.org/10.12122/j.issn.1673-4254.2020.10.19" target="_blank" rel="noopener">doi.org/10.12122/j.issn.1673-4254.2020.10.19</a></li>
        <li>American Academy of Orthopaedic Surgeons (AAOS). Management of Rotator Cuff Injuries: Evidence-Based Clinical Practice Guideline. 2025. <a href="https://www.aaos.org/rccpg2025" target="_blank" rel="noopener">aaos.org/rccpg2025</a></li>
        <li>Puzzitiello RN, et al. Adverse impact of corticosteroid injection on rotator cuff tendon health and repair: a systematic review. <i>Arthroscopy</i>. 2020;36(5):1468-1475. <a href="https://doi.org/10.1016/j.arthro.2019.12.006" target="_blank" rel="noopener">doi.org/10.1016/j.arthro.2019.12.006</a></li>
        <li>Desouza C, Shetty V. Effectiveness of platelet-rich plasma in partial-thickness rotator cuff tears: a systematic review. <i>J ISAKOS</i>. 2024;9(4):699-708. <a href="https://doi.org/10.1016/j.jisako.2024.04.010" target="_blank" rel="noopener">doi.org/10.1016/j.jisako.2024.04.010</a></li>
        <li>Tashjian RZ. Epidemiology, natural history, and indications for treatment of rotator cuff tears. <i>Clin Sports Med</i>. 2012;31(4):589-604. <a href="https://doi.org/10.1016/j.csm.2012.07.001" target="_blank" rel="noopener">doi.org/10.1016/j.csm.2012.07.001</a></li>
      </ol>
      <p class="refs-h">그림 안내</p>
      <ul><li>그림은 설명을 돕기 위해 만든 것입니다. 실제 운동은 어깨 상태에 따라 달라질 수 있습니다.</li></ul>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224486440105" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-3.html">칼럼 · 어깨가 아프면 다 오십견일까요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="index.html#area">근육통·관절통 진료 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL9_URL = 'https://jgkorea8275.co.kr/column-9.html'
COL9_TITLE = '허리디스크, 꼭 수술해야 하나요? 치료 기간과 좋아지는 신호'
COL9_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "허리디스크, 꼭 수술해야 하나요? 치료 기간과 좋아지는 신호", "datePublished": "2026-11-23", "image": ["https://jgkorea8275.co.kr/images/column-9-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-9.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL9_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "허리디스크, 꼭 수술해야 하나요?", "item": "https://jgkorea8275.co.kr/column-9.html"}]}

def column9():
    title = COL9_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '“디스크가 터졌대요.” 허리디스크는 대부분 수술 없이 좋아집니다. 수술이 필요한 경우, 디스크의 자연 흡수, 양·한방 치료와 침치료 연구, 치료 기간과 좋아지는 신호까지 정리했습니다.'
    toc = [('s1', '허리디스크란?'), ('s2', '수술해야 하나요?'), ('s3', '양방 치료와 한방 치료'), ('s4', '얼마나 치료하면 낫나요?'),
           ('s5', '디스크 위치에 따라 다리 아픈 곳이 다릅니다'), ('s6', '꼭 기억하세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL9_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL9_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-9-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-9-hero.jpg">
<meta property="article:published_time" content="2026-11-23">
<script type="application/ld+json">{json.dumps(COL9_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL9_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 허리디스크</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-23">2026.11.23</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('허리디스크, 수술이 필요한 경우와 아닌 경우')}
      {chk('양방 치료와 한방 치료, 침치료는 어떻게 도움이 될까요')}
      {chk('치료 기간과 좋아지는 신호, 디스크 위치별 저린 곳')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-9-hero.jpg" alt="허리디스크 · “원장님, 디스크가 터졌대요. 어떡하죠?” 허리디스크, 꼭 수술해야 하나요? · 요추 추간판 탈출증, 치료 기간과 좋아지는 신호" width="743" height="743"></figure>

    <p>MRI를 찍고 <b>"디스크가 터졌습니다"</b>라는 말을 들으면 덜컥 겁부터 납니다.</p>
    <p class="quote">"수술해야 하나요?"<br>"얼마나 치료받아야 낫나요?"</p>
    <p>진료실에서 가장 많이 듣는 질문입니다.</p>
    <p>한마디로 요약해서 말씀드리면,</p>
    <p class="key"><b>허리디스크는 대부분 수술 없이 좋아집니다.</b></p>
    <p>다만 <b>수술을 서둘러야 하는 경우</b>도 분명히 있습니다.</p>
    <p>차근차근 설명드리겠습니다.</p>

    <h2 id="s1">허리디스크란?</h2>
    <p>허리디스크의 정확한 의학 명칭은 <b>'요추 추간판 탈출증'</b>입니다.</p>
    <p>척추뼈와 척추뼈 사이에는 충격을 흡수하는 쿠션이 있습니다.<br>이것을 추간판, 흔히 '디스크'라고 부릅니다.</p>
    <ul class="dl">
      <li><b>수핵</b> : 디스크 가운데에 있는 젤리 같은 부분</li>
      <li><b>섬유륜</b> : 수핵 바깥을 감싸고 있는 질긴 막</li>
    </ul>
    <p>섬유륜이 찢어지면서 수핵이 밖으로 밀려 나오면, 바로 옆을 지나가는 <b>신경을 압박하고 염증</b>을 일으킵니다.<br>이것이 허리디스크입니다.</p>
    <figure><img src="images/column-9-disc.jpg" alt="정상 디스크와 탈출된 디스크를 위에서 본 단면 그림: 정상 디스크는 섬유륜 안에 수핵이 있고 뒤쪽에 신경 다발과 신경근이 지나가며, 탈출된 디스크는 섬유륜이 찢어져 밀려 나온 수핵이 신경근을 누르고 있습니다" width="743" height="495" loading="lazy"><figcaption>그림 1. 정상 디스크와 탈출된 디스크</figcaption></figure>
    <p>허리디스크의 대표적인 증상은 두 가지입니다.</p>
    <ul class="dl">
      <li><b>요통</b> : 허리가 아픈 증상</li>
      <li><b>하지방산통</b> : 다리 쪽으로 뻗치는 통증</li>
    </ul>
    <p>밀려 나온 수핵이 다리로 가는 신경을 자극하면, 엉덩이에서 허벅지, 종아리, 발까지 찌릿하거나 당길 수 있습니다.</p>
    <p>허리는 별로 안 아픈데 <b>한쪽 다리만 아프거나 저린 분</b>도 있습니다.</p>

    <h2 id="s2">수술해야 하나요?</h2>
    <p><b>대부분은 수술 없이 치료할 수 있습니다.</b></p>
    <p>허리디스크 환자 100명 중 수술이 필요한 분은 <b>5~10명 정도</b>입니다.<sup>1</sup></p>
    <p class="quote">"터져 나온 디스크가 그대로 남아 있으면 어떡하죠?"</p>
    <p>걱정하실 필요가 없습니다.</p>
    <p>튀어나온 디스크는 시간이 지나면서 우리 몸이 스스로 흡수해 줄어드는 경우가 많습니다.<br>이것을 <b>자연 흡수</b>라고 합니다.</p>
    <p>여러 연구를 모아 분석해 보니, <b>디스크가 많이 튀어나올수록 오히려 더 잘 흡수</b>되었습니다.<sup>3,4</sup></p>
    <figure class="tall"><img src="images/column-9-regress.jpg" alt="튀어나온 디스크는 얼마나 줄어들까요? 디스크 모양별로 추적 MRI에서 크기가 줄어든 비율: 넓게 부푼 팽윤 13.3%, 한쪽으로 볼록 나온 돌출 52.5%, 디스크 조직이 밀려 나온 탈출 70.4%, 조각이 떨어져 나온 격리 93.0%. 일부만 줄어든 경우도 포함합니다" width="743" height="1115" loading="lazy"><figcaption>그림 2. 디스크 모양에 따라 MRI에서 크기가 줄어든 비율<sup>4</sup><br>(MRI 재촬영 시점은 평균 약 11.5개월 뒤였습니다.)</figcaption></figure>
    <p>밖으로 많이 나온 디스크는 우리 몸의 면역세포가 '이물질'로 알아보고 청소하기 때문입니다.<br>우리 몸의 자생력이 일하는 것이죠.</p>

    <h3 class="factor"><span>이런 경우에는 수술을 고려해야 합니다</span></h3>
    <p>아래 경우는 망설이지 마시고 신경외과·정형외과 전문의 진료를 받으셔야 합니다.</p>
    <div class="qbox qalert">
      <p class="qbox-h">바로 응급실로 가셔야 하는 경우</p>
      <ul class="checks">
        <li>{ic("check")}<span><b>대소변이 안 나오거나 새는 증상이 있을 때</b></span></li>
        <li>{ic("check")}<span><b>항문 주위, 사타구니가 감각이 없고 멍할 때</b></span></li>
        <li>{ic("check")}<span><b>양쪽 다리 힘이 급격히 떨어질 때</b></span></li>
      </ul>
      <p>이 상태를 <b>'마미증후군'</b>이라고 합니다.<br>신경 다발 전체가 눌린 응급 상황입니다.</p>
      <p>※ 이 중 하나라도 생기면 바로 응급실로 가셔야 합니다.<br>수술이 늦어지면 <b>마비가 남을 수 있습니다.</b><sup>2</sup></p>
    </div>
    <div class="qbox qwarn">
      <p class="qbox-h">빨리 수술 상담이 필요한 경우</p>
      <ul class="checks">
        <li>{ic("check")}<span>발목이나 엄지발가락을 들어 올리는 힘이 점점 약해질 때 (발이 끌리거나 슬리퍼가 잘 벗겨짐)</span></li>
        <li>{ic("check")}<span>6~8주 이상 충분히 치료했는데도 다리 통증이 일상생활을 못 할 만큼 계속될 때<sup>1,2</sup></span></li>
      </ul>
    </div>
    <p>반대로, 이런 경우가 아니라면 <b>서둘러 수술할 필요는 없습니다.</b></p>
    <p>심한 좌골신경통 환자를 두 그룹으로 나눠 비교한 연구가 있습니다.<br>'바로 수술한 그룹'과 '비수술 치료를 계속한 그룹'입니다.</p>
    <p>수술을 일찍 받으면 다리 통증은 더 빨리 줄 수 있습니다.<br>다만 우선 비수술 치료를 받고 필요할 때 수술한 분들도 <b>1년 뒤 경과는 비슷했습니다.</b><sup>5</sup></p>
    <figure class="tall"><img src="images/column-9-check.jpg" alt="한눈에 보는 체크리스트: 바로 응급실로 가셔야 합니다(마미증후군 의심) — 소변·대변이 잘 안 나오거나 참지 못하고 새어 나올 때, 항문 주위·사타구니 감각이 없고 멍할 때, 양쪽 다리 마비가 동반될 때. 빨리 수술 상담이 필요합니다(신경외과·정형외과 진료) — 발목·엄지발가락을 들어 올리는 힘이 점점 약해질 때, 6~8주 이상 치료해도 다리 통증이 일상생활을 못 할 만큼 계속될 때. 비수술 치료로 좋아질 수 있습니다(허리디스크 환자의 90% 이상) — 위 증상 없이 허리·다리 통증만 있을 때, 다리 힘이 빠지지 않을 때, 치료하면서 통증이 조금씩 줄어들 때" width="743" height="1124" loading="lazy"><figcaption>그림 3. 한눈에 보는 체크리스트</figcaption></figure>

    <h2 id="s3">양방 치료와 한방 치료</h2>
    <p>양방 치료와 한방 치료는 서로 대립하는 치료가 아닙니다.<br>통증의 정도와 회복 단계에 맞춰 <b>함께 활용</b>할 수 있습니다.</p>

    <h3 class="factor"><span>양방 치료와 병행 권유</span></h3>
    <p>양방의 약물치료(<b>소염진통제, 근이완제</b>)와 <b>신경차단술</b>은 <b>급성기 통증을 잡는 데 효과적</b>입니다.<br>신경차단술은 신경 주변의 염증을 직접 가라앉히는 주사치료입니다.</p>
    <p>통증이 심해 밤잠을 설치거나, 한의원에 오시는 것조차 힘드신 분들도 계십니다.<br>이런 분들께는 저 역시 <b>양방 치료를 함께 받아 급한 통증의 불부터 끄시라고</b> 권합니다.</p>
    <p>통증이 가라앉으면 몸이 스스로 회복하도록 돕는 치료를 함께 하셔야 합니다.</p>

    <h3 class="factor"><span>한방 치료</span></h3>
    <p>한방 치료는 <b>염증을 가라앉히고, 굳은 근육을 풀고, 신경 주변의 혈액순환을 돕습니다.</b><br>몸이 디스크를 스스로 흡수하고 회복하도록 돕는 것이 목표입니다.</p>
    <ul class="dl">
      <li><b>침 · 전침</b> : 경직된 척추 기립근과 신경 주변 근육을 이완합니다. 전기 자극을 더해 통증 신호를 차단합니다.</li>
      <li><b>전자뜸</b> : 화상 위험을 줄이면서 일정한 온열 자극을 전달합니다. 혈류 순환을 돕고 굳은 조직을 부드럽게 풀어줍니다.</li>
      <li><b>약침 · 봉침</b> : 한약 추출물이나 정제한 벌독을 아픈 부위에 주입해 염증을 가라앉힙니다.</li>
      <li><b>부항 (건식 · 습식)</b> : 건식 부항으로 뭉친 근막을 이완합니다. 염증과 어혈이 심하게 정체된 부위에는 습식 부항으로 국소 순환을 개선합니다.</li>
      <li><b>물리치료</b> : 온찜질, 전기자극 등 보조 요법으로 통증과 근육 긴장을 완화합니다.</li>
      <li><b>한약</b> : 신경 주변의 부종과 염증을 줄입니다. 약해진 척추 주변 인대와 근육을 보강해 회복을 돕습니다.</li>
    </ul>

    <h3 class="factor"><span>침 치료는 허리디스크에 어떻게 효과가 있을까요?</span></h3>
    <p>침은 신경과 근육, 혈액순환에 작용하는 치료입니다.<br>진료지침과 연구에서도 효과가 확인되어 있습니다.</p>
    <p>침이 통증을 줄이는 원리는 크게 세 가지입니다.</p>
    <ol class="steps">
      <li><b>몸속 진통 물질이 나옵니다</b><br>침 자극이 뇌와 척수에 전달되면 엔도르핀 같은 진통 물질이 분비됩니다. 그래서 통증을 덜 느끼게 됩니다.</li>
      <li><b>혈액순환이 좋아집니다</b><br>침을 놓은 부위 주변 혈관이 넓어집니다. 눌린 신경 주변으로 혈액이 잘 돌고, 염증이 가라앉는 데 도움이 됩니다.</li>
      <li><b>굳은 근육이 풀립니다</b><br>통증 때문에 딱딱하게 뭉친 허리 주변 근육을 풀어 줍니다. 그만큼 디스크에 가해지는 부담이 줄어듭니다.</li>
    </ol>
    <p>국내 한의표준임상진료지침은 허리디스크 환자의 증상 개선을 위해 <b>침치료를 권고</b>합니다.<sup>10</sup></p>
    <p>2024년 발표된 연구도 있습니다.<br>좌골신경통이 오래된 허리디스크 환자들이 4주간 침치료를 받았더니, 가짜침 치료를 받은 분들보다 <b>다리 통증이 더 줄고 일상 기능도 더 좋아졌습니다.</b><sup>11</sup></p>
    <p>좌골신경통 연구들을 모아 분석한 결과에서도, 침 치료는 진통제와 비교해 다리 통증을 줄이는 효과가 확인되었습니다.<sup>6</sup></p>
    <p>한방 치료를 받은 허리디스크 환자를 5년 동안 지켜본 국내 연구도 있습니다.<br>침, 약침, 봉침, 추나, 한약 치료를 받은 환자들입니다.</p>
    <p class="key"><b>다리 통증(10점 만점) 7.5점 → 0.9점</b></p>
    <p>치료 6개월 뒤 다리 통증이 <b>0.9점</b>으로 줄었고, 5년 뒤까지 그대로 유지되었습니다.<sup>7</sup></p>

    <h2 id="s4">얼마나 치료하면 낫나요?</h2>
    <p>대부분의 허리디스크는 <b>6~12주(1~3개월)</b> 사이에 많이 좋아집니다.<sup>2,8</sup></p>
    <p>진통제만 드신 환자도 3개월 뒤에는 <b>10명 중 8~9명</b>이 통증이 줄었다는 보고가 있습니다.<sup>2</sup></p>
    <p>다만 디스크가 흡수되기까지는 시간이 더 걸립니다.<br>통증이 줄어든 뒤에도 <b>3~6개월은 무리하지 말고 조심</b>하셔야 합니다.<sup>1,7</sup></p>

    <h3 class="factor"><span>좋아지는 신호 — "다리 통증이 허리로 올라온다"</span></h3>
    <p>치료가 잘 되고 있는지는 <b>다리 통증의 위치</b>를 보면 알 수 있습니다.</p>
    <h3 class="sub-h sig-good">○ 좋아지는 경우 (중심화 현상)</h3>
    <p>발끝까지 저리던 통증이 → 종아리 → 허벅지 → 엉덩이로 점점 <b>위로 올라옵니다.</b><br>마지막에는 허리만 아프다가, 그 통증마저 사라집니다.</p>
    <p class="quote">"다리는 덜 저린데 허리가 더 아파요."</p>
    <p>하시는 분들이 계십니다.<br>걱정하지 않으셔도 됩니다.<br>오히려 <b>좋아지고 있다는 신호</b>입니다.</p>
    <p>이렇게 통증이 몸 가운데로 모이는 것을 <b>'중심화 현상(Centralization)'</b>이라고 합니다.<br>중심화 현상이 나타나는 환자는 경과가 좋다는 것이 여러 연구에서 확인되었습니다.<sup>9</sup></p>
    <h3 class="sub-h sig-bad">✕ 나빠지는 경우 (말초화 현상)</h3>
    <p>반대로, 통증이 다리 쪽으로 <b>점점 더 내려가면</b> 신경 압박이 심해지고 있다는 신호입니다.<br>이것을 <b>'말초화 현상(Peripheralization)'</b>이라고 합니다.</p>
    <p>허벅지까지 아프던 통증이 종아리, 발끝까지 내려가거나 저린 범위가 넓어지는 경우입니다.<br>이럴 때는 <b>바로 진료를 받아 상태를 다시 확인</b>하셔야 합니다.</p>
    <figure><img src="images/column-9-central.jpg" alt="중심화와 말초화: 중심화는 좋아지는 신호로 통증이 허리 쪽으로 올라와 모이고, 말초화는 나빠지는 신호로 통증이 발끝 쪽으로 점점 내려갑니다" width="743" height="757" loading="lazy"><figcaption>그림 4. 중심화와 말초화</figcaption></figure>

    <h2 id="s5">디스크 위치에 따라 다리 아픈 곳이 다릅니다</h2>
    <p>어느 디스크가 어느 신경을 누르느냐에 따라 다리의 아픈 곳과 힘이 빠지는 곳이 다릅니다.</p>
    <p>그래서 진료실에서는 MRI를 보기 전에도 <b>"어디가 저리세요?"</b>를 꼭 여쭤봅니다.</p>
    <div class="tbl-wrap"><table class="tbl tbl-sm sum">
      <thead><tr><th scope="col">디스크</th><th scope="col">눌리는 신경</th><th scope="col">저린 곳</th><th scope="col">약해지는 힘</th></tr></thead>
      <tbody>
        <tr><th scope="row">① 요추 3-4번 사이</th><td>4번 요추 신경근</td><td>허벅지 앞 → 무릎 → 정강이 안쪽</td><td>무릎 펴는 힘 약화, 계단 내려갈 때 무릎 꺾임</td></tr>
        <tr><th scope="row">② 요추 4-5번 사이</th><td>5번 요추 신경근</td><td>엉덩이 → 허벅지·종아리 바깥 → 발등 → 엄지발가락</td><td>엄지발가락·발목을 위로 젖히기 어려움 (뒤꿈치로 걷기 어려움)</td></tr>
        <tr><th scope="row">③ 요추 5번-천추 1번 사이</th><td>1번 천추 신경근</td><td>엉덩이 → 허벅지·종아리 뒤 → 발바닥·새끼발가락 쪽</td><td>발꿈치를 들고 까치발로 걷기 어려움</td></tr>
      </tbody>
    </table></div>
    <figure><img src="images/column-9-derm.jpg" alt="디스크 위치에 따라 저린 곳이 다릅니다: ① 요추 3-4번 사이(L4 신경근)는 허벅지 앞에서 정강이 안쪽, ② 요추 4-5번 사이(L5 신경근)는 허벅지·종아리 바깥에서 발등과 엄지발가락, ③ 요추 5번-천추 1번 사이(S1 신경근)는 허벅지·종아리 뒤에서 발바닥과 새끼발가락 쪽. 대표적인 감각 분포이며 실제 저린 범위는 사람마다 다를 수 있습니다" width="743" height="583" loading="lazy"><figcaption>그림 5. 디스크 위치에 따라 저린 곳</figcaption></figure>
    <p>가장 흔한 것은 <b>요추 4-5번 사이, 요추 5번-천추 1번 사이</b> 디스크입니다.</p>
    <p><b>엄지발가락 쪽</b>이 저리면 요추 4-5번 사이 디스크를 먼저 의심합니다.<br><b>새끼발가락 쪽과 발바닥</b>이 저리면 요추 5번-천추 1번 사이 디스크를 먼저 의심합니다.</p>
    <p>다만 디스크가 옆쪽으로 튀어나오면 한 마디 위 신경을 누르기도 합니다.<br>그래서 항상 위 구분과 똑같지는 않습니다.<br>정확한 진단은 진찰과 영상 검사로 함께 확인합니다.</p>

    <h2 id="s6">꼭 기억하세요</h2>
    <p>오늘 내용을 다섯 가지로 정리하면 이렇습니다.</p>
    <ol class="steps">
      <li><b>허리디스크는 90% 이상 수술 없이 좋아집니다.</b></li>
      <li><b>튀어나온 디스크는 몸이 스스로 흡수하는 경우가 많습니다.</b></li>
      <li><b>대소변 장애는 바로 응급실로,</b><br>다리 힘이 점점 빠지면 바로 수술 상담이 필요합니다.</li>
      <li><b>통증이 심할 때는 양방 치료를 함께 받으셔도 됩니다.</b></li>
      <li><b>다리 통증이 위로 올라오면 좋아지는 신호,</b><br>아래로 내려가면 나빠지는 신호입니다.</li>
    </ol>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Jordan J, Konstantinou K, O'Dowd J. Herniated lumbar disc. <i>BMJ Clin Evid</i>. 2009;2009:1118. (PMC2907819)</li>
        <li>Deyo RA, Mirza SK. Herniated Lumbar Intervertebral Disk. <i>N Engl J Med</i>. 2016;374(18):1763-1772. <a href="https://doi.org/10.1056/NEJMcp1512658" target="_blank" rel="noopener">doi.org/10.1056/NEJMcp1512658</a></li>
        <li>Chiu CC, et al. The probability of spontaneous regression of lumbar herniated disc: a systematic review. <i>Clin Rehabil</i>. 2015;29(2):184-195. <a href="https://doi.org/10.1177/0269215514540919" target="_blank" rel="noopener">doi.org/10.1177/0269215514540919</a></li>
        <li>Rashed S, et al. Systematic review and meta-analysis of predictive factors for spontaneous regression in lumbar disc herniation. <i>J Neurosurg Spine</i>. 2023;39(4):471-478. <a href="https://doi.org/10.3171/2023.6.SPINE23367" target="_blank" rel="noopener">doi.org/10.3171/2023.6.SPINE23367</a></li>
        <li>Peul WC, et al. Surgery versus prolonged conservative treatment for sciatica. <i>N Engl J Med</i>. 2007;356(22):2245-2256. <a href="https://doi.org/10.1056/NEJMoa064039" target="_blank" rel="noopener">doi.org/10.1056/NEJMoa064039</a></li>
        <li>Han KH, et al. The effectiveness and safety of acupuncture treatment on sciatica: A systematic review and meta-analysis. <i>Complement Ther Med</i>. 2022;71:102872. <a href="https://doi.org/10.1016/j.ctim.2022.102872" target="_blank" rel="noopener">doi.org/10.1016/j.ctim.2022.102872</a></li>
        <li>Shin JS, et al. Long-Term Course of Alternative and Integrative Therapy for Lumbar Disc Herniation and Risk Factors for Surgery: A Prospective Observational 5-Year Follow-Up Study. <i>Spine</i>. 2016;41(16):E955-E963. <a href="https://doi.org/10.1097/BRS.0000000000001494" target="_blank" rel="noopener">doi.org/10.1097/BRS.0000000000001494</a></li>
        <li>Koes BW, van Tulder MW, Peul WC. Diagnosis and treatment of sciatica. <i>BMJ</i>. 2007;334(7607):1313-1317. <a href="https://doi.org/10.1136/bmj.39223.428495.BE" target="_blank" rel="noopener">doi.org/10.1136/bmj.39223.428495.BE</a></li>
        <li>Aina A, May S, Clare H. The centralization phenomenon of spinal symptoms — a systematic review. <i>Man Ther</i>. 2004;9(3):134-143. <a href="https://doi.org/10.1016/j.math.2004.03.004" target="_blank" rel="noopener">doi.org/10.1016/j.math.2004.03.004</a></li>
        <li>한국한의약진흥원 한의표준임상진료지침개발사업단. 요추추간판탈출증 한의표준임상진료지침. <a href="https://nikom.or.kr/board/boardFile/download/32/142/1854.do" target="_blank" rel="noopener">nikom.or.kr</a></li>
        <li>Tu JF, et al. Acupuncture vs Sham Acupuncture for Chronic Sciatica From Herniated Disk: A Randomized Clinical Trial. <i>JAMA Intern Med</i>. 2024;184(12):1417-1424. <a href="https://doi.org/10.1001/jamainternmed.2024.5463" target="_blank" rel="noopener">doi.org/10.1001/jamainternmed.2024.5463</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224488736563" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요{ic("chev")}</a></li>
      <li><a href="essay-4.html">에세이 · 불은 그대로인데 사이렌만 끄고 있지는 않습니까?{ic("chev")}</a></li>
      <li><a href="index.html#area">허리·목디스크 진료 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL10_URL = 'https://jgkorea8275.co.kr/column-10.html'
COL10_TITLE = '요통을 예방하는 습관 3가지 — 오래 앉지 않기, 바른 자세, 체중 관리'
COL10_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "요통을 예방하는 습관 3가지 — 오래 앉지 않기, 바른 자세, 체중 관리", "datePublished": "2026-11-25", "image": ["https://jgkorea8275.co.kr/images/column-10-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-10.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL10_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "요통을 예방하는 습관 3가지", "item": "https://jgkorea8275.co.kr/column-10.html"}]}

def column10():
    title = COL10_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = '“허리 안 아프려면 뭘 조심해야 하나요?” 오래 앉지 않기(505법칙), 바른 앉기·물건 들기 자세, 체중 관리, 그리고 운동은 안 아플 때. 요통을 예방하는 습관을 정리했습니다.'
    toc = [('s1', '오래 앉아 있지 마세요'), ('s2', '일상생활 자세, 이렇게 바꿔 주세요'), ('s3', '체중 관리, 허리의 짐을 가볍게 해 주세요'),
           ('s4', "허리 운동은 '안 아플 때' 하는 것입니다"), ('s5', '오늘 꼭 기억하실 3가지 습관 + 하나 더')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL10_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL10_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-10-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-10-hero.jpg">
<meta property="article:published_time" content="2026-11-25">
<script type="application/ld+json">{json.dumps(COL10_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL10_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 요통 예방</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-25">2026.11.25</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('오래 앉아 있으면 허리 디스크에 어떤 일이 생길까요 (505법칙)')}
      {chk('바른 앉기·물건 들기·머리 감기 자세와 체중 관리')}
      {chk('허리가 아플 때 쉬는 법과 통증이 가라앉은 뒤 운동하는 법')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-10-hero.jpg" alt="요통 예방 · “원장님, 허리 안 아프려면 뭘 조심해야 하나요?” 요통을 예방하는 습관 3가지 · 오래 앉지 않기, 바른 자세, 체중 관리" width="743" height="743"></figure>

    <p>허리를 한 번 삐끗하고 나면 "또 아프면 어떡하지?" 하는 걱정이 늘 따라다닙니다.</p>
    <p class="quote">"허리 안 아프려면 평소에 뭘 조심해야 하나요?"<br>"운동은 언제부터 해도 되나요?"</p>
    <p>치료를 마무리할 때쯤 환자분들께 가장 자주 듣는 질문입니다.</p>
    <p>결론부터 말씀드리면, 요통을 예방하기 위해 평소에 지키실 것은 크게 세 가지입니다.</p>
    <ol class="steps">
      <li><b>오래 앉아 있지 않기</b></li>
      <li><b>평소 바른 자세 유지하기</b></li>
      <li><b>체중 관리하기</b></li>
    </ol>
    <p>그리고 운동에 대해서는 한 가지 원칙만 기억하시면 됩니다.</p>
    <p class="key"><b>운동은 허리가 '안 아플 때' 하는 것입니다.</b></p>
    <p>오늘은 제가 진료실에서 환자분들께 늘 하는 <b>단골 잔소리</b>를 한번 제대로 풀어 보겠습니다.</p>

    <h2 id="s1">오래 앉아 있지 마세요</h2>
    <p>같은 허리라도 어떤 자세를 취하느냐에 따라 디스크가 받는 압력이 크게 달라집니다.</p>
    <p>스웨덴의 나켐슨(Nachemson) 박사가 자세별로 허리 디스크에 걸리는 압력을 직접 측정한 유명한 연구가 있습니다.<sup>1</sup></p>
    <p>바르게 서 있을 때 허리에 가해지는 압력을 100으로 놓고 비교해 보면 다음과 같습니다.</p>
    <figure><img src="images/column-10-pressure.jpg" alt="자세에 따라 허리에 가해지는 압력: 바로 누우면 25, 옆으로 누우면 75, 서 있으면 100, 서서 허리를 숙이면 150, 숙인 채 물건을 들면 220, 바르게 앉으면 140, 앉아서 허리를 숙이면 185, 앉아서 숙인 채 물건을 들면 275" width="743" height="557" loading="lazy"><figcaption>※ 서 있을 때를 100으로 한 상대값입니다. 실제 압력은 자세와 측정 조건에 따라 달라집니다.</figcaption></figure>
    <ul class="dl">
      <li><b>바로 누우면 25</b> : 서 있을 때의 4분의 1 수준입니다.</li>
      <li><b>바르게 앉아만 있어도 140</b> : 서 있을 때보다 오히려 높습니다.</li>
      <li><b>앉아서 허리를 숙이면 185, 숙인 채 물건을 들면 275</b> : 서 있을 때의 3배에 가깝습니다.</li>
    </ul>
    <p>한눈에 보셔도 <b>허리를 숙이는 자세, 숙여서 물건을 드는 자세</b>가 가장 큰 부담이라는 것을 알 수 있습니다.</p>
    <p>그리고 생각보다 <b>'앉아 있는 자세'</b>가 허리에 편한 자세가 아니라는 점도 알 수 있습니다.</p>
    <p>실제로 진료실에서 보면, 오래 앉아 있다가 허리가 아파 오시는 경우가 참 다양합니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>명절이나 여행길에 <b>2시간 넘게 연달아 장거리 운전</b>을 하고 나서</span></li>
      <li>{ic("check")}<span>해외여행을 다녀오며 <b>비행기를 오래 타고</b> 나서</span></li>
      <li>{ic("check")}<span>극장에서 <b>3시간짜리 영화를 꼼짝 않고 보고</b> 나서</span></li>
      <li>{ic("check")}<span>늦은 밤까지 <b>술자리에 오래 앉아 있다가</b> 다음 날 아침에</span></li>
    </ul>
    <p>이처럼 "무거운 것도 안 들었는데 왜 갑자기 허리가 아프지?" 싶을 때, 돌아보면 <b>오래 앉아 있던 시간</b>이 원인인 경우가 많습니다.</p>

    <h3 class="factor"><span>1시간 이상 연속으로 앉아 있지 마세요</span></h3>
    <p>앉아 있으면 허리가 쉬는 것 같지만, 표에서 보듯 앉은 자세도 허리에 적지 않은 부담이 됩니다.</p>
    <p>게다가 앉아서 화면을 보다 보면 나도 모르게 몸이 앞으로 숙여져, 표의 '앉아서 허리 숙이기(185)'와 비슷한 자세가 되기 쉽습니다.<sup>1</sup></p>
    <p>여기에 같은 자세로 오래 있으면 디스크는 눌린 채로 쉴 틈이 없습니다.</p>

    <div class="qbox">
      <p class="qbox-h">오래 앉아 있으면 디스크가 숨이 막힙니다</p>
      <p>허리 디스크 안에는 혈관이 들어가지 않습니다.<br>그래서 위아래 척추뼈와 맞닿은 경계면 주변 혈관에서 산소와 영양분이 조금씩 스며들어야 건강하게 유지될 수 있습니다.<sup>2</sup><br>노폐물도 같은 길로 빠져나갑니다.</p>
      <p>디스크는 스펀지와 비슷합니다.<br>눌리면 물이 빠져나가고, 눌림이 풀리면 다시 물을 머금습니다.</p>
      <p>걷고 움직이면 디스크가 눌렸다 풀리기를 반복하면서 수분이 드나듭니다.<br>이러한 움직임이 디스크를 건강하게 지키는 데 도움이 된다고 봅니다.</p>
      <p>연구 결과, 빠르게 걷기나 가벼운 달리기를 꾸준히 한 사람은 그렇지 않은 사람보다 디스크의 수분 함량이 높고 두께도 더 두툼했습니다.<sup>3</sup></p>
      <p>반대로 한 자세로 오래 앉아 있으면 디스크가 계속 눌린 채로 있어 물과 영양이 드나드는 흐름이 둔해집니다.</p>
      <p>저는 환자분들께 이렇게 설명드립니다.</p>
      <p><b>"숨을 오래 참으면 질식하듯,<br>계속 앉아 있으면 허리 디스크도 질식합니다."</b></p>
      <p>영양 공급이 줄어들면 디스크 세포가 약해지고, 디스크가 빨리 닳는 원인이 될 수 있습니다.<sup>2</sup></p>
      <p>그래서 중간중간 일어나 걷는 것은 디스크에게 숨을 쉬게 해 주는 일입니다.</p>
    </div>
    <figure class="tall"><img src="images/column-10-sponge.jpg" alt="디스크는 스펀지처럼 물을 머금고 내보냅니다(혈관이 없는 디스크의 영양 공급): 걷고 움직일 때는 눌렸다 풀렸다 반복하며 물과 영양이 드나들고, 오래 앉아 있을 때는 계속 눌린 채로 있으면 물과 영양의 흐름이 둔해집니다. 숨을 오래 참으면 질식하듯, 디스크도 질식합니다" width="743" height="1032" loading="lazy"><figcaption>이해를 돕기 위한 개념도입니다.</figcaption></figure>
    <p>그래서 제가 환자분들께 가장 강조하는 원칙은 이것입니다.</p>
    <p class="key"><b>"1시간 이상 연속으로 앉아 있지 마세요."</b></p>
    <div class="qbox qgreen">
      <p class="qbox-h">505법칙 (50분 앉았으면, 5분은 일어나기)</p>
      <p>50분 앉아 있었다면 5분은 일어나서 허리를 움직여 주세요.<br>휴대폰 알람을 50분에 맞춰 두시면 잊지 않고 지키실 수 있습니다.<br>허리가 불편하면 50분이 되기 전에도 일어나세요.</p>
    </div>
    <p>이렇게 <b>앉아 있는 시간을 한 번씩 끊어 주는 것</b>을 '마이크로 브레이크(micro-break)'라고 합니다.<br>길게 쉬지 못하더라도, <b>짧게 자주 끊어 주는 것이 핵심</b>입니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>전화는 일어서서 받으세요.</span></li>
      <li>{ic("check")}<span>물 한 잔 마시거나 화장실에 갈 때, 일부러 조금 돌아서 걸어 보세요.</span></li>
      <li>{ic("check")}<span>일어선 김에 잠깐 걷거나, 몸이 편한 범위에서 허리를 가볍게 움직여 주세요.</span></li>
      <li>{ic("check")}<span>앉아 있는 동안에도 수시로 자세를 바꿔 주세요.</span></li>
    </ul>
    <figure><img src="images/column-10-505.jpg" alt="50분 앉았다면, 5분은 일어나 움직이세요(505 생활 습관): 50분 앉아서 일한 뒤 5분 동안 물 마시러 걷거나 전화는 서서 받기. 오래 앉아 있었다면 잠깐씩 움직여 주세요, 불편하면 더 일찍 일어나세요" width="743" height="557" loading="lazy"><figcaption>505법칙 — 앉아 있는 시간을 한 번씩 끊어 주세요</figcaption></figure>
    <p>한 임상시험에서는 요통이 생기기 쉬운 사무직 직장인들을 6개월 동안 지켜보았습니다.<sup>4</sup><br>일하는 중간에 자주 일어나 움직이게 한 그룹은 새로 허리 통증이 생긴 비율이 9%, 앉은 자세를 자주 바꾸게 한 그룹은 7%였던 반면, 별도의 프로그램을 받지 않은 그룹은 33%에 달했습니다.</p>

    <h2 id="s2">일상생활 자세, 이렇게 바꿔 주세요</h2>
    <p>같은 일을 해도 어떤 자세로 하느냐에 따라 허리가 받는 부담이 크게 달라집니다.</p>

    <h3 class="factor"><span>허리가 편안한 바른 앉기 자세</span></h3>
    <p>오래 앉아 있어야 한다면 <b>허리를 구부리지 않고</b> 의자 등받이에 기대는 것이 핵심입니다.</p>
    <p>등받이에 기대어 앉으면 등받이 없이 버티고 앉을 때보다 디스크 압력이 낮아진다는 측정 결과도 있습니다.<sup>5</sup></p>
    <ul class="checks">
      <li>{ic("check")}<span>엉덩이를 의자 안쪽 끝까지 깊숙이 넣어 앉습니다.</span></li>
      <li>{ic("check")}<span>등을 등받이에 붙이고, 허리 뒤에 작은 쿠션이나 돌돌 만 수건을 받칩니다.</span></li>
      <li>{ic("check")}<span>양 발바닥은 바닥에 편하게 닿게 하고, 다리는 꼬지 않습니다.</span></li>
      <li>{ic("check")}<span>모니터는 눈높이에 맞춰 고개와 <b>허리가 앞으로 숙여지지 않게</b> 합니다.</span></li>
    </ul>
    <figure><img src="images/column-10-sit.jpg" alt="잘못된 자세와 바른 자세: 왼쪽은 등받이 없는 의자에서 다리를 꼬고 노트북 쪽으로 허리를 구부린 모습, 오른쪽은 노트북을 받침대로 높이고 등받이와 허리 쿠션에 기대어 발을 바닥에 붙이고 앉은 모습" width="743" height="557" loading="lazy"><figcaption>바르게 앉은 자세 vs 잘못된 자세</figcaption></figure>

    <h3 class="factor"><span>방바닥보다는 의자에 앉으세요</span></h3>
    <p>의자에 앉는 것보다 <b>방바닥에 앉는 것이 허리에 더 무리</b>가 됩니다.<br>방바닥에 양반다리로 앉으면 허리가 훨씬 더 둥글게 구부러지기 때문입니다.</p>
    <p>성인 30명의 허리 엑스레이를 자세별로 비교한 국내 연구가 있습니다.<sup>6</sup><br><b>바닥에 양반다리로 앉으면 의자에 앉을 때보다도 허리의 자연스러운 곡선이 훨씬 더 많이 무너져,</b> 서 있을 때에 비해 거의 일자(약 73% 감소)로 펴졌습니다. 특히 그 변화 대부분이 디스크가 잘 생기는 허리 맨 아래쪽(요추 4번~천추 1번)에 몰렸습니다.<br>게다가 바닥에서는 등을 기댈 곳도 없고, 앉았다 일어날 때마다 허리를 깊이 숙여야 하기 때문에 허리에 무리가 많이 가게 됩니다.</p>
    <p>식사하실 때도 방바닥에 앉는 <b>좌식 밥상보다 식탁</b>에서 하세요.<br>부득이하게 바닥에 앉아야 할 때는 벽에 등을 기대고, 방석을 접어 엉덩이 밑에 깔아 골반을 조금 높여 주세요.</p>
    <figure><img src="images/column-10-floor.jpg" alt="가급적 방바닥보다 의자에 앉으세요: 방바닥에 양반다리로 앉으면 허리가 둥글게 굽기 쉽고, 의자에 깊숙이 앉아 등을 등받이에 기대면 편합니다. 식사할 때도, 쉴 때도 가급적 의자를 이용하세요" width="743" height="557" loading="lazy"></figure>

    <h3 class="factor"><span>물건을 들 때는 몸에 바짝 붙여서 드세요</span></h3>
    <p>서서 허리만 숙여 물건을 들면 디스크 압력이 220까지 치솟습니다.<sup>1</sup><br>하지만 같은 무게라도 어떻게 드느냐에 따라 허리가 받는 부담은 크게 달라집니다.</p>
    <p>측정 결과, 20kg짜리 물건을 팔을 뻗어 멀리(약 60cm) 들고 있을 때보다, 몸에 바짝 붙여 들었을 때 디스크 압력이 약 40%나 줄었습니다.<sup>5</sup> 물건이 몸에서 멀어질수록 허리가 지렛대처럼 더 큰 힘을 버텨야 하기 때문입니다.</p>
    <p>물건을 들 때는 이 순서대로 움직여 보세요.</p>
    <ol class="steps">
      <li>물건 바로 앞까지 가까이 다가갑니다.</li>
      <li>허리를 숙이지 말고 무릎을 굽혀 몸을 낮춥니다.</li>
      <li>물건을 몸쪽으로 바짝 끌어당긴 뒤, <b>다리 힘으로 천천히 일어납니다.</b></li>
      <li>방향을 바꿀 때는 허리를 비틀지 말고 발을 옮겨 몸 전체를 돌립니다.</li>
    </ol>
    <figure><img src="images/column-10-lift.jpg" alt="허리 숙여 들기와 몸에 붙여 들기: 왼쪽은 무릎을 편 채 허리만 숙여 상자를 들다 얼굴을 찡그리는 모습, 오른쪽은 무릎을 굽혀 상자를 몸에 바짝 붙이고 다리 힘으로 일어나는 모습" width="743" height="557" loading="lazy"><figcaption>물건 바르게 드는 법</figcaption></figure>

    <h3 class="factor"><span>머리 감을 땐 무릎을 살짝 굽혀 주세요</span></h3>
    <p>허리를 푹 숙여 머리를 감는 자세는 표에서 본 '서서 허리 숙이기'와 비슷한 자세입니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>숙여서 머리를 감을 때는 <b>무릎을 조금 굽히고</b>, 오래 숙이고 있지 마세요.</span></li>
      <li>{ic("check")}<span>숙이는 자세가 아프다면 샤워하면서 서서 감는 편이 낫습니다.</span></li>
      <li>{ic("check")}<span>세수와 설거지는 무릎을 살짝 굽힌 채로 하세요.</span></li>
      <li>{ic("check")}<span>양말을 신을 때는 서서 신지 마시고, 아예 의자나 침대에 앉아서 신으시는 편이 안전합니다.</span></li>
    </ul>
    <figure class="tall"><img src="images/column-10-hair.jpg" alt="머리 감을 때도 자세를 신경써서: 숙이고 감을 때는 무릎을 좀 굽히기, 숙이면 아플 땐 샤워기 아래에서 서서 감기" width="743" height="1115" loading="lazy"><figcaption>머리 감는 자세</figcaption></figure>

    <h3 class="factor"><span>아침 시간, 허리를 한 번 더 아껴 주세요</span></h3>
    <p>밤새 자는 동안 디스크는 수분을 잔뜩 머금어 팽팽해집니다.<br>기상 직후에는 디스크 압력이 평소보다 높아져 있어,<sup>5</sup> 막 일어난 상태에서 허리를 숙이면 그만큼 부담이 커집니다.</p>
    <p>만성 요통 환자에게 이른 아침 허리 숙이는 동작만 줄이게 했더니 통증이 가라앉았다는 임상시험 결과도 있습니다.<sup>7</sup></p>
    <p>기상 직후에는 허리를 숙여 머리를 감거나 무거운 물건을 드는 일을 가급적 피해 주세요.</p>

    <h2 id="s3">체중 관리, 허리의 짐을 가볍게 해 주세요</h2>
    <p>허리는 상체의 무게를 하루 종일 떠받치는 기둥입니다.<br>체중이 늘면 그만큼 허리가 감당할 짐도 늘어납니다.</p>
    <p>실제 진료실에서 환자분들을 진료하다 보면, <b>평소보다 체중이 2~3kg 정도만 늘어도</b> 허리 통증을 호소하며 오시는 분들이 적지 않습니다.</p>
    <p>특별히 무리한 일이나 다친 기억이 없는데도 허리가 뻐근하고 아프다면, <b>최근 내 체중이 조금이라도 늘지 않았는지</b> 한번 점검해 보시기 바랍니다.</p>

    <h3 class="factor"><span>연구 결과로도 확인된 체중과 요통의 관계</span></h3>
    <p>33개 연구를 종합 분석한 결과, <b>비만인 사람은 정상 체중인 사람보다 요통과 만성 요통</b>을 겪거나, 요통으로 진료받는 경우가 더 많았습니다.<sup>8</sup></p>
    <p>허리디스크로 다리가 저리고 아픈 좌골신경통도 마찬가지였습니다.<br>과체중일 때도 관련이 있었고, 비만일 때는 그 관련이 더 컸습니다.<sup>9</sup></p>
    <figure class="tall"><img src="images/column-10-weight.jpg" alt="체중이 늘면 허리 통증도 늘어납니다(정상 체중인 사람을 1로 놓고 비교): 비만인 사람의 요통(33개 연구 종합 분석) — 허리 통증 1.3배, 만성 요통 1.4배, 병원을 찾을 만큼 아픈 요통 1.6배. 다리가 저린 좌골신경통(26개 연구 종합 분석) — 과체중 1.2배, 비만 1.4배" width="743" height="991" loading="lazy"><figcaption>체중과 요통의 연관성</figcaption></figure>

    <h3 class="factor"><span>체중과 함께 허리둘레도 살펴보세요</span></h3>
    <p>체중계 숫자와 함께 '허리둘레'도 살펴보세요.<br>최근 메타분석에서도 허리둘레가 굵을수록 만성 요통이 많았다고 보고합니다.<sup>10</sup></p>
    <p><b>배가 나오면 몸의 무게중심이 앞으로 쏠립니다.</b><br>그러면 넘어지지 않으려고 허리가 뒤로 젖혀지고, 허리 근육은 쉴 틈 없이 버텨야 합니다.</p>
    <p>그러므로, 체중이 늘지 않게 관리하는 것이 허리 건강에도 좋습니다.</p>

    <h2 id="s4">허리 운동은 '안 아플 때' 하는 것입니다</h2>
    <p class="quote">"허리가 아픈데, 운동으로 풀어야 하지 않나요?"</p>
    <p>진료실에서 자주 듣는 말입니다.<br>한마디로 정리하면,</p>
    <p class="key"><b>아플 때는 쉬고, '안 아플 때' 운동해야 합니다.</b></p>

    <h3 class="factor"><span>허리가 아플 땐 '잘 쉬는 것'이 먼저입니다</span></h3>
    <p>허리가 삐끗해 아픈 <b>급성기에는 아픈 것을 참으며 억지로 운동하거나 스트레칭을 하면 통증이 더 심해</b>질 수 있습니다.<br>이때는 운동을 멈추고, 허리에 무리가 가는 일을 쉬어야 합니다.</p>
    <p>다만, 쉰다는 것이 하루 종일 누워만 있으라는 뜻은 아닙니다.<br>무조건 누워만 있게 한 경우보다, 감당할 수 있는 범위에서 일상생활을 이어 가게 한 경우가 통증과 기능 회복에 조금 더 도움이 됐습니다.<sup>11</sup></p>
    <p>누워서 쉬다가도 화장실 가기, 집 안에서 천천히 걷기 정도는 아프지 않은 선에서 하시는 것이 좋습니다.</p>

    <h3 class="sub-h">허리가 편해지는 휴식 자세</h3>
    <ul class="dl">
      <li><b>바로 누울 때</b> : 무릎 아래에 베개나 쿠션을 받쳐 무릎을 살짝 세웁니다. 이렇게 하면 허리의 과도한 꺾임이 줄어 바닥에 편하게 닿습니다.</li>
      <li><b>옆으로 누울 때</b> : 무릎을 살짝 구부리고 양 무릎 사이에 베개를 끼웁니다. 골반과 허리가 비틀리는 것을 줄이는 데 도움이 됩니다.</li>
    </ul>
    <figure class="tall"><img src="images/column-10-rest.jpg" alt="허리가 편한 휴식 자세: 바로 누울 때는 무릎 아래 쿠션, 옆으로 누울 때는 무릎 사이 베개. 더 편한 자세로 잠깐씩 쉬세요" width="743" height="1115" loading="lazy"><figcaption>누워 쉬는 편한 자세</figcaption></figure>
    <ul class="dl">
      <li><b>일어날 때</b> : 바로 상체를 일으키지 말고, 옆으로 돌아누운 뒤 팔로 바닥을 짚으며 천천히 일어납니다.</li>
    </ul>
    <figure class="tall"><img src="images/column-10-getup.jpg" alt="일어날 때는 옆으로 천천히: ① 무릎을 굽혀 옆으로 돌아눕기, ② 다리를 침대 밖으로 내리며 팔로 밀기, ③ 침대 끝에 잠깐 앉기" width="743" height="1115" loading="lazy"><figcaption>일어날 때 자세</figcaption></figure>

    <h3 class="factor"><span>통증이 가라앉았다면, 이제 꾸준히 움직여 보세요</span></h3>
    <p>통증이 가라앉고 나면 그때부터가 본격적으로 운동을 시작할 때입니다.</p>
    <p>다만 통증이 오래 이어지는 만성 요통이라면, 통증이 완전히 없어질 때까지 기다리기보다 상태에 맞춰 조금씩 운동을 늘려 가는 것이 좋습니다.</p>
    <p>여러 임상시험을 종합한 연구에서는, 운동과 허리 관리 교육을 함께 했을 때 1년 이내 요통이 생길 위험이 약 45% 낮았습니다.<sup>12</sup></p>
    <p>허리 건강을 위해서는 다음과 같은 운동을 권해 드립니다.</p>
    <ul class="dl">
      <li><b>걷기</b> : 가장 쉽고 안전합니다. 처음에는 짧게 시작해 조금씩 시간을 늘려 하루 30분 걷기를 목표로 해 보세요.</li>
      <li><b>수영</b> : 물이 체중을 받쳐 주어 허리 부담이 적습니다. <b>자유형·배영 위주</b>로 하시고, 허리를 많이 젖히는 접영은 조심하세요.</li>
      <li><b>헬스</b> : 가벼운 무게로 바른 자세부터 익히세요. 허리를 숙여 무거운 중량을 드는 동작은 피하는 것이 좋습니다.</li>
      <li><b>요가·필라테스</b> : 몸통 근육을 키우는 데 좋습니다. 다만 무리하게 비틀거나 깊이 숙이는 동작은 피하세요.</li>
    </ul>
    <figure class="tall"><img src="images/column-10-sports.jpg" alt="통증이 가라앉으면 조금씩: 걷기, 수영, 헬스, 요가. 짧고 가볍게 시작해 천천히 늘리세요, 통증이 심해지면 강도를 조절하세요" width="743" height="1115" loading="lazy"><figcaption>허리에 좋은 좌우 대칭 운동 — 걷기·수영·헬스·요가</figcaption></figure>

    <h3 class="factor"><span>몸통 회전이 반복되는 운동은 조심하세요</span></h3>
    <p>골프나 테니스·탁구·배드민턴 같은 라켓 운동, 볼링처럼 몸통 회전이 반복되는 운동은 연습량과 동작에 신경 써 주세요.<br>같은 동작을 수백 번 되풀이하다 보면 허리에 부담이 쌓일 수 있습니다.</p>
    <p>골프에서 가장 흔한 부상도 허리 부상입니다.<sup>13</sup><br>물론 이런 운동을 아예 하지 말라는 뜻은 아닙니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>통증이 남아 있을 때는 강하게 비틀지 말고 쉬세요.</span></li>
      <li>{ic("check")}<span>다 나은 뒤에도 연습량을 갑자기 늘리지 마세요.</span></li>
      <li>{ic("check")}<span>시작 전후로 충분히 몸을 풀어 주세요.</span></li>
      <li>{ic("check")}<span>평소에 걷기 같은 대칭 운동을 함께 해서 허리를 받쳐 주는 근육을 키우세요.</span></li>
    </ul>

    <h2 id="s5">오늘 꼭 기억하실 3가지 습관 + 하나 더</h2>
    <ol class="steps">
      <li><b>첫째, 오래 앉아 있지 마세요</b><br>1시간 이상 연속으로 앉아 있지 말고, 50분 앉았으면 5분은 일어나 허리를 움직여 주세요. 이렇게 한 번씩 끊어 주는 '마이크로 브레이크'를 생활화하세요.</li>
      <li><b>둘째, 일상생활 자세를 바로 하세요</b><br>앉을 때는 방바닥보다 의자 등받이에 기대어 앉고, 물건은 몸에 바짝 붙여서 드세요. 머리 감을 땐 무릎을 살짝 굽히고, 특히 아침 시간에는 허리 숙이는 동작을 조심하세요.</li>
      <li><b>셋째, 체중이 늘지 않게 관리하세요</b><br>체중, 특히 뱃살이 늘면 허리가 짊어지는 짐도, 허리 통증도 늘어납니다.</li>
      <li><b>하나 더, 운동은 안 아플 때 하세요</b><br>아플 때는 무리하지 말고 쉬고, 통증이 가라앉으면 걷기 같은 운동을 조금씩 꾸준히 이어 가세요.</li>
    </ol>
    <p>허리는 평생 쓰는 몸의 기둥입니다.<br>오늘부터 작은 습관 하나씩만 바꿔 보세요.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Nachemson AL. The lumbar spine: an orthopaedic challenge. <i>Spine</i>. 1976;1(1):59-71.</li>
        <li>Urban JP, Smith S, Fairbank JC. Nutrition of the intervertebral disc. <i>Spine</i>. 2004;29(23):2700-2709.</li>
        <li>Belavý DL, Quittner MJ, Ridgers N, Ling Y, Connell D, Rantalainen T. Running exercise strengthens the intervertebral disc. <i>Sci Rep</i>. 2017;7:45975. <a href="https://doi.org/10.1038/srep45975" target="_blank" rel="noopener">doi.org/10.1038/srep45975</a></li>
        <li>Waongenngarm P, van der Beek AJ, Akkarakittichoke N, Janwantanakul P. Effects of an active break and postural shift intervention on preventing neck and low-back pain among high-risk office workers: a 3-arm cluster-randomized controlled trial. <i>Scand J Work Environ Health</i>. 2021;47(4):306-317. <a href="https://doi.org/10.5271/sjweh.3949" target="_blank" rel="noopener">doi.org/10.5271/sjweh.3949</a></li>
        <li>Wilke HJ, Neef P, Caimi M, Hoogland T, Claes LE. New in vivo measurements of pressures in the intervertebral disc in daily life. <i>Spine</i>. 1999;24(8):755-762. (PMID 10222525)</li>
        <li>Bae JS, Jang JS, Lee SH, Kim JU. A comparison study on the change in lumbar lordosis when standing, sitting on a chair, and sitting on the floor in normal individuals. <i>J Korean Neurosurg Soc</i>. 2012;51(1):20-23. <a href="https://doi.org/10.3340/jkns.2012.51.1.20" target="_blank" rel="noopener">doi.org/10.3340/jkns.2012.51.1.20</a></li>
        <li>Snook SH, Webster BS, McGorry RW, Fogleman MT, McCann KB. The reduction of chronic nonspecific low back pain through the control of early morning lumbar flexion: a randomized controlled trial. <i>Spine</i>. 1998;23(23):2601-2607. <a href="https://doi.org/10.1097/00007632-199812010-00015" target="_blank" rel="noopener">doi.org/10.1097/00007632-199812010-00015</a></li>
        <li>Shiri R, Karppinen J, Leino-Arjas P, Solovieva S, Viikari-Juntura E. The association between obesity and low back pain: a meta-analysis. <i>Am J Epidemiol</i>. 2010;171(2):135-154. <a href="https://doi.org/10.1093/aje/kwp356" target="_blank" rel="noopener">doi.org/10.1093/aje/kwp356</a></li>
        <li>Shiri R, Lallukka T, Karppinen J, Viikari-Juntura E. Obesity as a risk factor for sciatica: a meta-analysis. <i>Am J Epidemiol</i>. 2014;179(8):929-937. <a href="https://doi.org/10.1093/aje/kwu007" target="_blank" rel="noopener">doi.org/10.1093/aje/kwu007</a></li>
        <li>You Q, Jiang Q, Li D, Wang T, Wang S, Cao S. Waist circumference, waist-hip ratio, body fat rate, total body fat mass and risk of low back pain: a systematic review and meta-analysis. <i>Eur Spine J</i>. 2022;31(1):123-135. <a href="https://doi.org/10.1007/s00586-021-06994-y" target="_blank" rel="noopener">doi.org/10.1007/s00586-021-06994-y</a></li>
        <li>Dahm KT, Brurberg KG, Jamtvedt G, Hagen KB. Advice to rest in bed versus advice to stay active for acute low-back pain and sciatica. <i>Cochrane Database Syst Rev</i>. 2010;(6):CD007612. <a href="https://doi.org/10.1002/14651858.CD007612.pub2" target="_blank" rel="noopener">doi.org/10.1002/14651858.CD007612.pub2</a></li>
        <li>Steffens D, Maher CG, Pereira LSM, et al. Prevention of low back pain: a systematic review and meta-analysis. <i>JAMA Intern Med</i>. 2016;176(2):199-208. <a href="https://doi.org/10.1001/jamainternmed.2015.7431" target="_blank" rel="noopener">doi.org/10.1001/jamainternmed.2015.7431</a></li>
        <li>Lindsay DM, Vandervoort AA. Golf-related low back pain: a review of causative factors and prevention strategies. <i>Asian J Sports Med</i>. 2014;5(4):e24289. <a href="https://doi.org/10.5812/asjsm.24289" target="_blank" rel="noopener">doi.org/10.5812/asjsm.24289</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224490703882" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="essay-3.html">에세이 · 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때{ic("chev")}</a></li>
      <li><a href="index.html#area">허리·목디스크 진료 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL11_URL = 'https://jgkorea8275.co.kr/column-11.html'
COL11_TITLE = "허리 삐끗했는데, 왜 다음 날 더 아플까요? — 허리 '뜨끔' 뒤 처음 며칠은 이렇게 흘러갑니다"
COL11_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "허리 삐끗했는데, 왜 다음 날 더 아플까요? — 허리 '뜨끔' 뒤 처음 며칠은 이렇게 흘러갑니다", "datePublished": "2026-11-26", "image": ["https://jgkorea8275.co.kr/images/column-11-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-11.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL11_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "허리 삐끗했는데, 왜 다음 날 더 아플까요?", "item": "https://jgkorea8275.co.kr/column-11.html"}]}

def column11():
    title = COL11_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "허리를 삐끗한 다음 날 더 아픈 이유는 염증 반응 때문입니다. 같은 '뜨끔'이라도 경과가 갈리는 이유, 침 치료 경과 세 가지 길, 처음 며칠 집에서 지내는 법을 정리했습니다."
    toc = [('s1', '같은 허리 통증이라도 회복되는 과정은 제각각입니다'), ('s2', '왜 다음 날 더 아플까요?'), ('s3', "같은 '뜨끔'인데, 왜 사람마다 경과가 다를까요?"),
           ('s4', '그래서 저는 첫날 이 그림을 보여드립니다'), ('s5', '처음 며칠, 집에서는 이렇게 지내세요'), ('s6', '오늘 꼭 기억하실 3가지')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL11_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL11_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-11-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-11-hero.jpg">
<meta property="article:published_time" content="2026-11-26">
<script type="application/ld+json">{json.dumps(COL11_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL11_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 급성 요통</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-11-26">2026.11.26</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('허리를 삐끗한 다음 날 더 아픈 이유')}
      {chk('같은 뜨끔인데 사람마다 경과가 다른 이유와 침 치료 경과 세 가지')}
      {chk('처음 며칠 집에서 지내는 법과 바로 진료가 필요한 경우')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-11-hero.jpg" alt="급성 요통 · “원장님, 어제 허리를 삐끗했는데…” 왜 다음 날 더 아플까요? · 급성 요통, 다음 날 더 아픈 이유" width="743" height="743"></figure>

    <p class="lead-quote">"원장님, 어제 허리를 삐끗했는데 오늘은 더 아파요."</p>
    <p>진료실에서 참 자주 듣는 이야기입니다.</p>
    <p>환자분들이 허리가 아파 오시는 계기를 들어보면, 대개 이런 평범한 일상에서 시작됩니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>"청소기를 돌리다가 허리가 '뜨끔'했습니다."</span></li>
      <li>{ic("check")}<span>"전날 장거리 운전을 하고 자고 일어났더니 허리가 뻐근합니다."</span></li>
      <li>{ic("check")}<span>"현관에서 신발을 신으려 숙이다가 허리가 '뜨끔'했습니다."</span></li>
      <li>{ic("check")}<span>"어제 골프 연습을 좀 했더니 허리가 뻐근합니다."</span></li>
      <li>{ic("check")}<span>"딱히 무리한 기억도 없는데 허리가 슬슬 묵직해지기 시작했습니다."</span></li>
    </ul>
    <p>정작 그다음부터는 <b>사람마다 전혀 다른 길</b>을 갑니다.</p>
    <p>어떤 분은 조금 걷다 보면 금세 풀려서 하루 이틀 만에 거뜬해지는 반면, 어떤 분은 다음 날 더 심해져서 허리를 제대로 펴지도 못하고 급기야 상체가 한쪽으로 틀어지기도 합니다.</p>
    <p>비슷한 동작으로 '뜨끔'했는데 왜 이렇게 경과가 갈릴까요?</p>
    <p>오늘은 근육통을 비롯한 급성 허리 통증이 처음 발생한 날부터 며칠 동안 우리 몸속에서 어떤 일이 벌어지는지 차근차근 풀어드리겠습니다.</p>
    <p>결론부터 말씀드리면, 처음 아픈 날의 모습만으로는 앞으로 통증이 어떻게 흘러갈지 누구도 100% 장담하기 어렵습니다.</p>
    <p class="key">다만 한 가지 분명한 건,<br><b>처음 2~3일 동안은 병세 자체의 흐름상 원래 더 아플 수 있고, 그것이 꼭 상태가 나빠지고 있다는 뜻은 아니라는 점</b>입니다.</p>
    <p>그래서 저는 초진 환자분께 "앞으로 이런 식으로 흘러갈 수 있습니다" 하며 진료실 모니터의 그림부터 먼저 보여드립니다.</p>

    <h2 id="s1">같은 허리 통증이라도 회복되는 과정은 제각각입니다</h2>
    <p>급성 요통으로 동네 병원을 찾은 1,585명의 통증을 12주 동안 추적 관찰한 호주 연구가 있습니다.<sup>1</sup></p>
    <p>이 연구에서도 환자들이 모두 같은 속도로 낫지는 않았습니다. 통증이 줄어드는 과정을 묶어보니 크게 <b>다섯 가지 유형</b>으로 나뉘었습니다.</p>
    <ul class="dl">
      <li><b>10명 중 3~4명</b>은 2주 안에 통증이 거의 사라졌습니다.</li>
      <li>비슷한 비율의 다른 그룹은 그보다 시간을 두고 천천히 좋아졌습니다.</li>
      <li>나머지 일부는 회복이 더디거나 통증이 오래 이어졌습니다.</li>
    </ul>
    <p>똑같이 '급성 요통'이라는 이름으로 내원하셔도, <b>회복되는 속도와 과정은 제각각</b>이라는 뜻입니다.</p>
    <p>처음 온 날의 진찰만으로 어느 유형에 속할지 단번에 맞히기 어려운 이유도 여기에 있습니다.</p>
    <p>그래서 초진에서는 막연한 장담보다 <b>'언제 다시 상태를 점검하고 판단할지 기준선'을 잡아두는 것</b>이 훨씬 중요합니다.</p>

    <h2 id="s2">왜 다음 날 더 아플까요?</h2>
    <p><b>허리를 삐끗했다고 해서 다친 바로 그 순간이 가장 아픈 건 아닙니다.</b></p>
    <p>정강이를 책상 모서리에 세게 부딪혔을 때를 떠올려 보세요.<br>부딪힌 그 순간도 찌릿하지만, 정작 멍이 퍼지고 스치기만 해도 욱신거리는 건 <b>다음 날이나 이틀 뒤</b>입니다.</p>
    <p>교통사고 역시 사고 당일엔 얼떨떨해서 몰랐다가 다음 날부터 온몸이 쑤시는 경우가 흔하지요.</p>
    <p>허리도 이와 비슷한 과정을 겪습니다.</p>
    <p>실제로 허리 안에 시퍼런 멍이 드는 것은 아니지만, '뜨끔'하는 순간 근육이나 인대에 미세한 상처가 생기면 우리 몸은 다친 곳을 고치기 위해 혈액과 회복 물질을 그쪽으로 한꺼번에 보냅니다.<br>이것이 바로 <b>'염증 반응'</b>입니다.</p>
    <p>염증이 차오르면 자연스럽게 붓고, 열감이 돌고, 통증 신경이 예민해집니다.</p>
    <p>근육이나 인대가 다치면 처음 며칠 동안은 이런 염증 반응이 올라오고, 그 뒤를 이어 손상된 조직을 메우고 다듬는 회복 단계가 진행됩니다.<sup>2</sup></p>
    <figure class="tall"><img src="images/column-11-bruise.jpg" alt="허리 속에 멍이 든 것처럼 2~3일째가 가장 아플 수 있습니다: 다친 날 작은 상처가 생기고 몸이 수리를 시작하면, 2~3일째 염증이 차올라 더 붓고 더 아프다가 정점을 찍고, 일주일 뒤 멍이 노랗게 빠지듯 통증도 가라앉습니다" width="743" height="1035" loading="lazy"><figcaption>허리 속에 멍이 든 것처럼, 2~3일째가 가장 아플 수 있습니다<br>※ 이해를 돕기 위한 그림입니다. 통증의 정도와 기간은 사람마다 다릅니다.</figcaption></figure>
    <p>첫날엔 그럭저럭 움직일 만했는데 <b>다음 날, 그다음 날이 더 아파지는 이유</b>가 바로 이 때문입니다.</p>
    <p>보통 <b>2~3일쯤 정점</b>을 찍고 나면, 붓기가 빠지듯 통증도 조금씩 가라앉기 시작합니다.</p>

    <h3 class="factor"><span>염증은 '적'이 아니라 '수리공'입니다</span></h3>
    <p>흔히 염증이라고 하면 무조건 없애야 할 나쁜 것으로 여기기 쉽습니다.</p>
    <p>하지만 염증은 <b>우리 몸이 스스로 망가진 곳을 고치는 첫 번째 작업</b>입니다. 손상된 찌꺼기를 치우고 새살이 돋을 자리를 닦아놓는 과정이죠.</p>
    <p>그러니 처음 며칠 더 아픈 것은 병이 덧난 게 아니라, <b>내 몸의 수리공들이 본격적으로 일을 시작했다는 신호</b>이기도 합니다.</p>

    <h2 id="s3">같은 '뜨끔'인데, 왜 사람마다 경과가 다를까요?</h2>
    <p>우리가 흔히 '허리 근육통'이라고 부르는 통증 뒤에는 생각보다 다양한 원인과 조건이 겹쳐 있습니다.</p>

    <h3 class="factor"><span>① 어디가, 얼마나 다쳤느냐</span></h3>
    <p>겉으로 느끼는 '뜨끔'의 정체는 사람마다 다릅니다.</p>
    <p>근육이 순간적으로 움찔하며 뭉친 정도일 수도 있고, 근섬유나 인대에 미세한 상처가 났을 수도 있습니다. 조금 더 깊숙이 척추 뒤쪽 작은 관절(후관절)이나 추간판(디스크) 바깥쪽 껍질까지 자극을 받았을 수도 있지요.</p>
    <p>단순히 근육만 놀라 움찔한 정도라면 조금 걷고 몸을 풀다 보면 금세 가라앉습니다.<br>반면 조직에 미세한 상처가 났다면 앞서 말씀드린 염증이 올라왔다 빠지는 시간이 필요합니다.</p>
    <p>문제점은, <b>처음 뜨끔한 그 순간의 통증만으로는 이 둘을 칼같이 가려내기 어렵다</b>는 데 있습니다.</p>

    <h3 class="factor"><span>② 허리를 지키려고 근육이 얼마나 굳느냐</span></h3>
    <p>허리가 다치면 우리 몸은 환부를 보호하기 위해 주변 근육을 돌처럼 단단하게 굳힙니다. 팔이 부러졌을 때 부목을 대듯, 근육이 스스로 부목 역할을 하는 셈입니다.</p>
    <p>이 보호 반응이 적당하면 다친 곳을 잘 지켜주지만, 과도하게 굳어버리면 <b>단단해진 근육 자체가 새로운 통증의 원인</b>이 됩니다.<br>허리를 펴기도 버겁고, 자다가 돌아눕는 것조차 힘들어집니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">허리가 한쪽으로 틀어졌다면 조금 더 조심하셔야 합니다</p>
      <p>아파서 오신 분들 중 상체가 한쪽으로 기우뚱하게 기울어져 있는 경우가 있습니다. 이를 <b>'편위'</b>라고 부릅니다.</p>
      <p>편위가 나타났다는 것은 근육이 아주 강하게 굳어 있다는 뜻이자, <b>디스크가 관여하고 있을 수 있다는 신호</b>이기도 합니다.</p>
      <p>이런 경우 저는 환자분들께 <b>"이건 단순 근육통과 디스크의 중간 정도의 상태니 각별히 조심하셔야 합니다"</b>라고 말씀드리며, 편위가 없는 분들에 비해 회복 기간도 조금 더 넉넉히 잡는 편입니다.</p>
    </div>
    <figure><img src="images/column-11-posture.jpg" alt="뒤에서 본 두 사람: 왼쪽은 바로 선 자세, 오른쪽은 허리 한쪽을 손으로 짚고 상체가 한쪽으로 기운 자세(편위)" width="743" height="557" loading="lazy"><figcaption>바로 선 자세와 상체가 한쪽으로 기운 자세(편위)</figcaption></figure>

    <h3 class="factor"><span>③ 아침이냐, 저녁이냐</span></h3>
    <p>신발을 신다가, 세수를 하다가, 양말을 신다가 허리가 '뜨끔'해서 오시는 분들이 유독 많습니다. 대부분 <b>아침 시간</b>에 벌어지는 일입니다.</p>
    <p>허리 디스크는 일종의 스펀지와 같습니다.<br>낮 동안에는 체중에 눌려 수분이 조금씩 빠져나가고, 밤새 누워 쉬는 동안 다시 수분을 머금어 통통해집니다.</p>
    <p>그래서 자고 막 일어난 아침에는 디스크가 빵빵하게 부풀어 있는데, 이 상태에서 허리를 숙이면 <b>디스크가 받는 압력이 훨씬 커집니다.</b><sup>3</sup></p>
    <p>실제로 만성 요통 환자분들에게 아침에 허리 숙이는 동작만 줄이게 했더니 통증이 줄었다는 임상시험 결과도 있습니다.<sup>4</sup></p>
    <p>전날 장거리 운전을 하고 다음 날 아침에 허리가 아픈 것도 같은 맥락으로 이해할 수 있습니다.<br>오래 구부정하게 앉아 있으면서 허리 뒤쪽에 피로와 부담이 쌓인 데다, 밤사이 디스크까지 부푼 상태에서 아침을 맞기 때문입니다.</p>
    <p>그래서 "자고 일어났더니 갑자기 아파요" 하시는 분들께는 꼭 여쭤봅니다.</p>
    <p class="quote"><b>"혹시 하루 이틀 전에 차를 오래 타셨거나, 오래 앉아 계셨거나, 평소 안 하던 일을 하시진 않으셨나요?"</b></p>
    <p>여쭤보면 열에 여덟아홉은 짚이는 일이 있으십니다.</p>

    <h3 class="factor"><span>④ 회복 속도를 가르는 세 가지</span></h3>
    <p>정강이에 멍이 들었는데 그 자리를 자꾸 부딪히면 멍이 빠질 새가 없습니다.<br>허리도 덜 아문 상태에서 다시 무거운 물건을 들거나, 오래 앉아 있거나, 무리한 일을 이어가면 <b>가라앉던 염증이 도로 올라옵니다.</b></p>
    <p>저는 환자분들께 회복을 결정짓는 세 가지를 자주 말씀드립니다.</p>
    <p class="key"><b>① 병의 깊이, ② 집에서 얼마나 조심하는가, ③ 본인의 회복력</b></p>
    <p>초기 통증이 유독 강할수록, 체중 부담이 클수록, 무거운 걸 들거나 불편한 자세로 오래 일해야 할수록, 또 마음이 지치고 우울할수록 요통이 길어지는 경향이 있습니다.<sup>5</sup><br>예전에 허리를 크게 다친 적이 있는 분들도 마찬가지이고요.</p>
    <p>골프처럼 허리를 반복해서 비트는 운동을 한 다음 날 뻐근한 것도, 같은 동작이 되풀이되며 근육에 피로가 쌓였기 때문인 경우가 많습니다.</p>
    <p>결국 의사는 치료를 통해 몸이 잘 낫도록 거드는 역할을 할 뿐, <b>실제 회복은 내 몸 안에서 이루어지는 일</b>이라 충분한 휴식과 시간이 꼭 필요합니다.</p>
    <figure class="tall"><img src="images/column-11-cases.jpg" alt="같은 '뜨끔', 다른 경과: ① 청소기 돌리다 뜨끔 — 근육이 순간 움찔하면 조금 걷고 몸을 풀면 금세 풀리고, 근육·인대에 작은 상처면 염증이 차올라 2~3일 더 아플 수 있습니다. ② 장거리 운전 다음 날 아침 — 쌓인 근육 피로면 하룻밤 푹 쉬고 나면 풀리고, 허리 뒤쪽 부담과 부푼 디스크면 며칠 더 아프다가 좋아집니다. ③ 신발 신다가 뜨끔 — 근육 경련이면 걷다 보면 금세 풀리고, 아침에 부푼 디스크로 숙였다면 점점 심해지거나 허리가 틀어질 수 있습니다. ④ 골프 연습 다음 날 — 반복 동작으로 쌓인 피로면 하루 이틀 쉬면 풀리고, 피로 위에 작은 손상까지 있으면 며칠 더 뻐근하고 아플 수 있습니다. ⑤ 이유 없이 슬슬 묵직 — 잠깐의 과로면 쉬면 저절로 사라지고, 부담이 계속 쌓이는 중이면 일·자세·잠을 돌아보지 않으면 갈수록 심해집니다" width="743" height="1089" loading="lazy"><figcaption>같은 '뜨끔', 다른 경과 — 다섯 가지 상황 정리<br>※ 진료실에서 흔히 보는 경과를 정리한 것으로, 개인에 따라 다를 수 있습니다.</figcaption></figure>

    <h2 id="s4">그래서 저는 첫날 이 그림을 보여드립니다</h2>
    <p>허리가 아파 처음 오신 날, 저는 환자분께 진료실 모니터의 이 그림을 먼저 보여드립니다.</p>
    <figure class="tall"><img src="images/column-11-course.jpg" alt="침 치료를 받으면, 이런 식으로 좋아집니다(침 치료 5회 기준). 가장 흔한 경우는 ① 또는 ②입니다. ① 처음부터 좋아지는 경우 — 한 번, 두 번 맞을 때마다 조금씩 나아지고 보통 5회 이내로 끝납니다. ② 며칠 더 아프다가 좋아지는 경우 — 처음 2~3회는 오히려 더 아픈 경우도 있지만 흔한 경과이며 대부분 10회 이내로 낫습니다. 드문 경우(10% 이내) ③ 갈수록 더 아파지는 경우 — 병이 아직 진행 중일 때 오신 경우로, 5회 안에 통증이 꺾이는지 살펴 꺾이면 나을 때까지 계속 치료하고, 안 꺾이면 병원 정밀검사와 양방 진통제를 병행합니다" width="743" height="1929" loading="lazy"><figcaption>침 치료 경과 안내<br>※ 위 그래프는 제가 실제 진료 현장에서 경험한 회복 양상을 이해하기 쉽게 정리한 것입니다. 치료 횟수와 비율은 연구 통계가 아닌 임상 경험에 따른 추정치이므로, 개인의 상태에 따라 달라질 수 있습니다.</figcaption></figure>
    <p>침 치료를 시작하시면, 처음 오신 분의 경과는 대개 아래 <b>세 가지 중 하나</b>로 흘러갑니다.</p>

    <h3 class="sub-h">① 처음부터 조금씩 좋아지는 경우</h3>
    <p>한 번, 두 번 침을 맞을 때마다 통증이 눈에 띄게 줄어드는 경우입니다.<br>환자분도 한결 편하시고, 치료하는 저로서도 가장 반가운 흐름이지요.<br>보통 <b>5회 이내</b>로 무난하게 마무리됩니다.</p>
    <h3 class="sub-h">② 며칠 더 아프다가 좋아지는 경우</h3>
    <p><b>처음 2~3회차까지는 비슷하거나 오히려 더 아플 수 있습니다.</b><br>앞에서 말씀드린 염증 반응이 차오르는 시기이거나 치료 부위에 일시적인 뻐근함이 겹친 경우입니다.</p>
    <p>진료실에서 아주 흔히 보는 경과이니 너무 걱정하지 않으셔도 됩니다.<br>이 고비만 넘기면 점차 가라앉아 대부분 <b>10회 이내</b>로 회복됩니다.</p>
    <h3 class="sub-h">③ 갈수록 더 아파지는 경우</h3>
    <p>드물지만 10명 중 1명이 채 안 되는 비율로 이런 경우가 있습니다.<br>아직 병세가 한창 진행 중일 때 오셨거나 단순 근육이 아닌 디스크·후관절 등 깊은 구조물이 자극을 받은 상태일 수 있습니다.</p>
    <p>이때는 무작정 치료만 끌지 않고 <b>'5회째'를 판단 기준선</b>으로 삼습니다.<br>5회 안에 통증이 꺾이면 나을 때까지 꾸준히 치료하고, 만약 꺾이지 않고 계속 올라간다면 <b>병원에서 정밀검사를 받아보시고 양방 진통제를 함께 쓰시길</b> 권해드립니다.</p>

    <p>첫날부터 이 그림을 미리 보여드리는 데는 분명한 이유가 있습니다.</p>
    <p>만약 다음 날 더 아파졌을 때 아무 설명을 듣지 못했다면 '치료가 안 맞나?', '더 망가진 건가?' 하며 덜컥 겁이 나기 마련입니다.<br>하지만 미리 그림을 보고 가셨다면 이렇게 받아들이실 수 있습니다.</p>
    <p class="quote"><b>'아, 원장님이 말씀하신 그 두 번째 길이구나. 2~3일 고비만 넘기면 꺾이겠구나.'</b></p>
    <p>똑같은 통증이라도 <b>알고 겪는 것과 모르고 겪는 것은 마음의 무게부터 다릅니다.</b></p>
    <div class="qbox">
      <p class="qbox-h">진료실에서 제가 꼭 드리는 말씀</p>
      <p>"정강이를 부딪히면 그 순간보다 다음 날 멍이 퍼지며 더 욱신거리지요.<br>지금 허리 안쪽도 그와 비슷하게 염증이 올라오는 중이라, 다치고 2~3일까지는 오히려 더 아플 수 있습니다.<br>그러니 내일 더 아프시더라도 너무 놀라지 마세요. 몸이 고치는 중입니다.<br>중요한 건 언제 꺾이느냐이니, 다섯 번째 치료 때 경과를 보고 함께 판단하겠습니다."</p>
    </div>

    <h2 id="s5">처음 며칠, 집에서는 이렇게 지내세요</h2>
    <p>허리가 아파 거동이 불편한 환자분들께 평소 제가 강조드리는 생활 수칙입니다.</p>

    <h3 class="factor"><span>오래 앉아 있지 마세요</span></h3>
    <p>앉아 있는 자세는 생각보다 허리에 편한 자세가 아닙니다. 특히 구부정하게 오래 앉아 있으면 디스크 부담이 커집니다.</p>
    <p>불가피하게 앉아야 한다면 <b>30분에 한 번씩은 꼭 일어나 허리를 펴 주세요.</b></p>

    <h3 class="factor"><span>잠은 평소보다 좀 더 일찍 주무세요</span></h3>
    <p>잠이 부족하면 같은 통증도 더 아프게 느껴지고, 몸이 회복할 힘도 떨어집니다.<sup>6</sup><br>첫 며칠은 <b>평소보다 한두 시간이라도 일찍</b> 잠자리에 드시기 바랍니다.</p>

    <h3 class="factor"><span>거동이 불편할 정도로 아프다면 '며칠 입원했다 생각하고' 누워 쉬세요</span></h3>
    <p>움직일 만한 가벼운 요통은 일상 움직임을 유지하는 편이 회복에 도움이 되지만,<sup>7</sup> 허리를 펴기조차 힘들 만큼 아픈 급성기에는 무리해 움직이지 마시고 <b>집에서 입원한 셈 치고 충분히 누워 쉬셔야 합니다.</b></p>
    <p>이후 통증이 한숨 돌리고 거동이 편해지면 그때부터 조금씩 걷기를 늘려가시면 됩니다.</p>

    <h3 class="factor"><span>똑바로 눕기도 힘들다면 다리를 의자나 소파에 올리고 누워 보세요</span></h3>
    <p>천장을 보고 눕는 것조차 허리가 당기고 불편할 때는 <b>다리 밑에 의자, 소파, 혹은 베개를 여러 개 받쳐 무릎을 직각으로 구부리고</b> 누워 계시면 좋습니다.<br>이렇게 하면 허리의 과도한 꺾임이 줄어 허리가 한결 편해지는 분들이 많습니다.</p>
    <p>옆으로 누우실 때는 <b>무릎 사이에 작은 베개</b>를 끼워 골반과 척추가 비틀리지 않게 해 주세요.</p>
    <figure><img src="images/column-11-lie.jpg" alt="허리가 편한 누운 자세: 위는 바닥에 누워 의자 위에 종아리를 올려 무릎을 직각으로 굽힌 모습, 아래는 옆으로 누워 무릎 사이에 작은 베개를 끼운 모습" width="743" height="557" loading="lazy"><figcaption>누워 있기도 힘들 때, 허리가 편한 자세</figcaption></figure>

    <h3 class="factor"><span>아침 첫 한 시간은 허리를 아껴 주세요</span></h3>
    <p>자고 일어나 디스크가 부풀어 있는 시간대입니다.<br>세수는 <b>무릎을 살짝 굽힌 채로</b> 하시고, 양말과 신발은 가급적 <b>의자에 앉아서</b> 신으세요.</p>

    <div class="qbox qalert">
      <p class="qbox-h">이럴 때는 바로 병원 진료를 받으셔야 합니다</p>
      <p>아래와 같은 증상이 동반된다면 단순한 근육통이 아닐 수 있습니다.</p>
      <ul class="checks">
        <li>{ic("check")}<span>다리가 저리거나 힘이 빠져 발목·발가락에 힘이 잘 들어가지 않을 때</span></li>
        <li>{ic("check")}<span>소변이나 대변을 보기 힘들거나, 엉덩이 사이·항문 주변 감각이 둔해졌을 때</span></li>
        <li>{ic("check")}<span>열이 나거나, 특별한 이유 없이 체중이 빠지면서 허리가 아플 때</span></li>
        <li>{ic("check")}<span>넘어지거나 사고를 당한 뒤부터 아프기 시작했을 때</span></li>
        <li>{ic("check")}<span>가만히 누워 있어도 밤마다 통증이 점점 심해질 때</span></li>
      </ul>
      <p>특히 <b>대소변 이상이나 다리 힘이 빠지는 증상</b>은 응급 상황일 수 있으니 지체하지 말고 큰 병원 응급실을 찾으셔야 합니다.</p>
    </div>

    <h2 id="s6">오늘 꼭 기억하실 3가지</h2>
    <ol class="steps">
      <li><b>처음 2~3일은 더 아플 수 있습니다.</b><br>손상된 부위를 고치기 위해 염증 반응이 올라오는 시간입니다. 어제보다 아프다고 해서 꼭 병이 나빠지고 있는 건 아닙니다.</li>
      <li><b>회복의 길은 사람마다 다르게 흘러갑니다.</b><br>처음부터 좋아지는 길, 며칠 더 아프다 좋아지는 길, 드물게 갈수록 아파지는 길이 있습니다. 그래서 처음부터 판단할 기준 시점을 정해두고 지켜봅니다.</li>
      <li><b>오래 앉지 말고, 일찍 자고, 아플 땐 편한 자세로 쉬세요.</b><br>거동이 힘들면 며칠 입원했다 생각하고 충분히 누워 쉬시되, 눕기조차 힘들 땐 다리를 의자나 소파에 올려 허리 부담을 덜어주세요.</li>
    </ol>
    <p>같은 '뜨끔'이라도 흘러가는 길은 다릅니다.</p>
    <p class="key"><b>너무 조급해하지 마시고 내 몸이 회복할 시간을 천천히 기다려 주세요.</b></p>
    <p>지금 허리가 어느 길로 가고 있는지 함께 지켜보면서, 그 길에 꼭 맞게 치료해 드리겠습니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Downie AS, Hancock MJ, Rzewuska M, Williams CM, Lin CC, Maher CG. Trajectories of acute low back pain: a latent class growth analysis. <i>Pain</i>. 2016;157(1):225-234. <a href="https://doi.org/10.1097/j.pain.0000000000000351" target="_blank" rel="noopener">doi.org/10.1097/j.pain.0000000000000351</a></li>
        <li>Järvinen TA, Järvinen TL, Kääriäinen M, Kalimo H, Järvinen M. Muscle injuries: biology and treatment. <i>Am J Sports Med</i>. 2005;33(5):745-764. <a href="https://doi.org/10.1177/0363546505274714" target="_blank" rel="noopener">doi.org/10.1177/0363546505274714</a></li>
        <li>Adams MA, Dolan P, Hutton WC, Porter RW. Diurnal changes in spinal mechanics and their clinical significance. <i>J Bone Joint Surg Br</i>. 1990;72(2):266-270. <a href="https://doi.org/10.1302/0301-620X.72B2.2138156" target="_blank" rel="noopener">doi.org/10.1302/0301-620X.72B2.2138156</a></li>
        <li>Snook SH, Webster BS, McGorry RW, Fogleman MT, McCann KB. The reduction of chronic nonspecific low back pain through the control of early morning lumbar flexion: a randomized controlled trial. <i>Spine</i>. 1998;23(23):2601-2607. <a href="https://doi.org/10.1097/00007632-199812010-00015" target="_blank" rel="noopener">doi.org/10.1097/00007632-199812010-00015</a></li>
        <li>Nieminen LK, Pyysalo LM, Kankaanpää MJ. Prognostic factors for pain chronicity in low back pain: a systematic review. <i>Pain Rep</i>. 2021;6(1):e919. <a href="https://doi.org/10.1097/PR9.0000000000000919" target="_blank" rel="noopener">doi.org/10.1097/PR9.0000000000000919</a></li>
        <li>Finan PH, Goodin BR, Smith MT. The association of sleep and pain: an update and a path forward. <i>J Pain</i>. 2013;14(12):1539-1552. <a href="https://doi.org/10.1016/j.jpain.2013.08.007" target="_blank" rel="noopener">doi.org/10.1016/j.jpain.2013.08.007</a></li>
        <li>Dahm KT, Brurberg KG, Jamtvedt G, Hagen KB. Advice to rest in bed versus advice to stay active for acute low-back pain and sciatica. <i>Cochrane Database Syst Rev</i>. 2010;(6):CD007612. <a href="https://doi.org/10.1002/14651858.CD007612.pub2" target="_blank" rel="noopener">doi.org/10.1002/14651858.CD007612.pub2</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224493215411" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-10.html">칼럼 · 요통을 예방하는 습관 3가지{ic("chev")}</a></li>
      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#area">허리·목디스크 진료 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL12_URL = 'https://jgkorea8275.co.kr/column-12.html'
COL12_TITLE = "젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다"
COL12_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다", "datePublished": "2026-12-01", "image": ["https://jgkorea8275.co.kr/images/column-12-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-12.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL12_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?", "item": "https://jgkorea8275.co.kr/column-12.html"}]}

def column12():
    title = COL12_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "손떨림, 파킨슨병일까요? 손을 쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이, 집에서 해 보는 확인법, 떨림을 키우는 카페인과 약, 치료와 생활 요령을 정리했습니다."
    toc = [('s1', '본태성 떨림, 어떤 병인가요?'), ('s2', '파킨슨병 손떨림은 무엇이 다를까요?'), ('s3', '집에서 해 볼 수 있는 간단한 확인법'),
           ('s4', '떨림을 키우는 것들, 먼저 점검해 보세요'), ('s5', '치료는 어떻게 하나요?'), ('s6', '오늘 꼭 기억하실 3가지')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL12_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL12_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-12-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-12-hero.jpg">
<meta property="article:published_time" content="2026-12-01">
<script type="application/ld+json">{json.dumps(COL12_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL12_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 손떨림</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-01">2026.12.01</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이')}
      {chk('집에서 해 보는 확인법과 신경과 진료가 필요한 경우')}
      {chk('떨림을 키우는 카페인·약, 치료와 생활 요령')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-12-hero.jpg" alt="손떨림 · “원장님, 이게 무슨 병인가요?” 젓가락 들면 손이 떨려요 · 본태성 떨림, 파킨슨병과 다른 점 — 본태성 떨림은 쓸 때 떨림, 파킨슨병은 쉴 때 떨림" width="743" height="743"></figure>

    <p>초진 문진표의 '불편한 곳' 칸에 '손떨림' 세 글자만 적혀 있는 날이 있습니다.</p>
    <p>진료실에 들어오신 어르신은 두 손을 무릎 위에 꼭 포개고 앉으십니다. 그러고는 한참을 망설이다 입을 떼십니다.</p>
    <p class="lead-quote">"원장님, 요새 손이 자꾸 떨리는데요… 이게 무슨 병인가요? 큰 병은 아니지요?"</p>
    <p>허리나 어깨가 아파서 오신 분들과는 표정부터 다릅니다. 아픈 곳은 없는데 마음이 무겁습니다.</p>
    <p>차라리 어디가 쑤시면 덜 불안할 텐데, 이유를 모르니 걱정이 꼬리를 뭅니다. '혹시 뇌에 문제가 생긴 건 아닐까?', '이러다 파킨슨병이 되는 건 아닐까?', '자식들한테 짐이 되면 어쩌나.' 그런 생각에 며칠 밤잠을 설치고 오셨다는 분도 계십니다.</p>
    <p>저는 진찰에 앞서 질문부터 하나 드립니다.</p>
    <p class="quote">"주로 언제 떨리세요?"</p>
    <p>대답은 대개 비슷합니다. 휴대폰으로 손주 사진을 볼 때, 반찬을 집으려고 젓가락을 들 때, 은행 창구에서 서명할 때 손끝이 파르르 떨린다고 하십니다.</p>
    <p>이어서 텔레비전을 보며 가만히 쉬실 때는 어떠냐고 여쭤보면, "그때는 괜찮다"고 하십니다.</p>
    <p>이 대답을 들으면 저는 어르신께 안심부터 시켜 드립니다.</p>
    <p class="key">이렇게 <b>무언가를 할 때만 한 번씩 떨리는 손떨림은 파킨슨병보다 본태성 떨림인 경우가 훨씬 많기 때문입니다.</b></p>
    <p>그 한마디에 잔뜩 굳어 있던 어깨가 스르르 내려가는 분이 많습니다.</p>
    <p>물론 말씀만 듣고 끝낼 일은 아닙니다. 두 가지는 겉보기에 비슷한 데가 있어 혼자 판단하기는 어렵습니다. 오늘은 진료실에서 제가 어떤 점을 보고 둘을 가려내는지 차근차근 풀어 보겠습니다.</p>

    <h2 id="s1">본태성 떨림, 어떤 병인가요?</h2>
    <p>이렇게 손을 쓸 때 나타나는 떨림 가운데 가장 흔한 것이 <b>본태성 떨림</b>(본태성 진전)입니다. '본태'는 특별한 원인 없이 생긴다는 뜻이고, '진전'은 떨림을 말합니다.</p>
    <p>젊어서 시작하는 분도 있지만, 나이가 들수록 크게 늘어납니다. 예전에는 나이 들어 생긴 손떨림을 '노인성 진전'이라고 부르기도 했습니다. 지금은 본태성 떨림이라는 이름으로 진단합니다.</p>
    <p>생각보다 흔합니다. 세계 여러 나라의 조사를 모아 보니 <b>65세 이상에서는 100명 중 5~6명</b>이 본태성 떨림을 가지고 있었고, 아주 고령층에서는 그 비율이 20%를 넘는 연구도 있었습니다.<sup>1</sup></p>

    <h3 class="sub-h">본태성 떨림의 특징</h3>
    <ul class="checks">
      <li>{ic("check")}<span>휴대폰을 들거나, 젓가락질하거나, 컵을 들 때처럼 <b>손을 쓰거나 자세를 잡을 때</b> 떨립니다.</span></li>
      <li>{ic("check")}<span>손을 무릎 위에 편히 내려놓으면 대개 잠잠해집니다.</span></li>
      <li>{ic("check")}<span>보통 <b>양손</b>에 나타나며, 고개나 목소리가 함께 떨리기도 합니다.</span></li>
      <li>{ic("check")}<span>긴장하면 심해지고, 마음이 편하면 덜합니다.</span></li>
      <li>{ic("check")}<span>부모님이나 형제 중에 손을 떠는 분이 있는 경우가 많습니다.</span></li>
    </ul>
    <p>국제 운동질환학회의 기준도 같습니다. 다른 신경 증상 없이 <b>양손에 동작할 때 떨림</b>이 3년 이상 이어지면 본태성 떨림으로 봅니다.<sup>2</sup> 가족 중에 떠는 분이 있는 경우는 절반이 넘는다고 알려져 있습니다.<sup>3</sup></p>
    <p>원인은 아직 정확히 밝혀지지 않았습니다. 움직임을 섬세하게 다듬어 주는 소뇌와, 소뇌에 연결된 신경회로의 변화가 관여하는 것으로 봅니다.<sup>4</sup></p>
    <p>다행히 <b>본태성 떨림은 목숨을 위협하는 병이 아닙니다.</b><sup>4</sup> 다만 떨림이 심해지면 식사나 글씨 쓰기가 불편해질 수 있어, 생활에 지장이 생기면 치료를 받으시는 게 좋습니다.</p>

    <h2 id="s2">파킨슨병 손떨림은 무엇이 다를까요?</h2>
    <p class="key">한 줄로 줄이면,<br><b>본태성 떨림은 '쓸 때' 떨리고 파킨슨병은 '쉴 때' 떨립니다.</b></p>
    <p>파킨슨병의 떨림은 손을 무릎 위에 올려놓고 가만히 텔레비전을 볼 때, 걸으면서 팔을 늘어뜨리고 있을 때 나타납니다. 엄지와 검지로 알약을 굴리듯 비비는 모양이 특징이죠.</p>
    <p>오히려 컵을 집거나 단추를 채우려고 손을 쓰기 시작하면 떨림이 잦아듭니다. 그리고 대개 <b>한쪽 손</b>에서 먼저 시작합니다.</p>
    <figure class="tall"><img src="images/column-12-compare.jpg" alt="위: 할머니가 젓가락으로 반찬을 집을 때 손이 떨리는 모습(본태성 떨림). 아래: 할아버지가 소파에 앉아 텔레비전을 보며 손을 무릎에 올려두고 쉴 때 손이 떨리는 모습(파킨슨병 떨림)" width="743" height="928" loading="lazy"><figcaption>손을 쓸 때 떨리는 본태성 떨림(위)과 쉴 때 떨리는 파킨슨병 떨림(아래)</figcaption></figure>
    <p>하지만 떨림보다 더 중요한 단서가 있습니다. 파킨슨병은 <b>떨림 말고도 몸 전체의 움직임이 달라지는 병</b>입니다.<sup>5</sup></p>
    <ul class="dl">
      <li>동작이 눈에 띄게 느려집니다. (옷 입기, 단추 채우기가 오래 걸립니다)</li>
      <li>팔다리가 뻣뻣해집니다.</li>
      <li>보폭이 좁아져 종종걸음을 걷고, 걸을 때 한쪽 팔을 덜 흔듭니다.</li>
      <li>표정이 줄고 목소리가 작아집니다.</li>
      <li>글씨를 쓸수록 점점 작아집니다.</li>
    </ul>
    <p>그래서 저는 손떨림으로 오신 어르신께 떨리는 손만 보지 않습니다. 진료실까지 걸어 들어오시는 걸음걸이, 팔 흔드는 모양, 표정과 목소리를 함께 살핍니다.</p>
    <p>떨림 말고는 걸음도 표정도 평소와 다름없다면, 대부분 본태성 떨림 쪽에 가깝습니다.</p>
    <figure class="tall"><img src="images/column-12-table.jpg" alt="한눈에 보는 차이 — 본태성 떨림 vs 파킨슨병. 언제 떨리나요: 본태성 떨림은 휴대폰을 보거나 젓가락질, 컵을 들 때 / 파킨슨병은 손을 무릎에 올려놓고 가만히 쉴 때. 손을 쓰면: 오히려 더 떨립니다 / 떨림이 줄어듭니다. 어느 쪽 손: 대개 양손 / 대개 한쪽 손부터. 떨림 말고 다른 증상: 거의 없습니다 / 느려지고 뻣뻣해짐, 종종걸음, 표정이 줄어듦. 글씨: 삐뚤빼뚤하지만 크기는 그대로 / 쓸수록 작아짐. 가족력: 가족 중 떠는 분이 있는 경우가 많음 / 드묾. 전형적인 모습을 정리한 것이며, 두 가지가 함께 있는 경우도 드물게 있어 정확한 진단은 신경과에서 받으셔야 합니다." width="743" height="1073" loading="lazy"><figcaption>한눈에 보는 본태성 떨림과 파킨슨병의 차이</figcaption></figure>

    <h2 id="s3">집에서 해 볼 수 있는 간단한 확인법</h2>
    <p>진찰을 받기 전에 집에서 한번 살펴보셔도 좋습니다.</p>
    <h3 class="sub-h">① 손을 무릎에 올려놓고 1분 앉아 있기</h3>
    <p>힘을 빼고 손을 무릎 위에 편히 둔 채, 쉴 때도 떨리는지 살펴보세요. 쉴 때 한쪽 손이 떨린다면 신경과 진찰을 받아 보셔야 합니다.</p>
    <p class="note">※ 떨릴 때 휴대폰으로 짧게 동영상을 찍어 오시면 진료에 큰 도움이 됩니다. 진료실에서는 떨림이 잘 안 보이거나, 반대로 긴장해서 평소보다 더 떨리기도 하기 때문입니다.</p>
    <h3 class="sub-h">② 두 팔을 앞으로 쭉 뻗어 보기</h3>
    <p>본태성 떨림은 팔을 뻗어 자세를 잡자마자 양손이 함께 떨리는 경우가 많습니다.</p>
    <h3 class="sub-h">③ 종이에 달팽이 그리고, 이름 써 보기</h3>
    <p>본태성 떨림에서는 선이 톱니처럼 흔들리고, 파킨슨병에서는 달팽이가 작고 촘촘하게 오그라들거나 이름을 쓸 때 뒤로 갈수록 글씨가 작아지는 경우가 많습니다.<sup>6</sup></p>
    <figure class="tall"><img src="images/column-12-spiral.jpg" alt="종이에 달팽이를 그려 보세요. 팔을 책상에서 띄우고 가운데서 바깥으로 천천히 그립니다. 떨림 없음: 선이 매끈하고 간격이 고릅니다. 본태성 떨림: 크기는 비슷하지만 선이 톱니처럼 흔들립니다. 파킨슨병: 작고 촘촘하게 오그라듭니다. 이름도 써 보세요: 본태성 떨림은 글씨가 삐뚤빼뚤하지만 크기는 그대로이고, 파킨슨병은 쓸수록 글씨가 점점 작아집니다. 이해를 돕기 위한 예시이며 그림만으로 구별할 수는 없습니다." width="743" height="1018" loading="lazy"><figcaption>달팽이 그리기로 보는 떨림의 차이</figcaption></figure>
    <p class="note">※ 집에서 해 보는 확인법은 참고용일 뿐 진단이 아닙니다. 파킨슨병에서도 팔을 뻗고 몇 초 지나면 다시 떨리는 경우가 있어, 정확한 구분은 신경과 진찰로 하셔야 합니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">이럴 때는 신경과 진료를 받아 보세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>한쪽 손만 떨리고, 가만히 쉴 때 더 떨릴 때</span></li>
        <li>{ic("check")}<span>동작이 느려지고, 종종걸음을 걷거나 걸을 때 팔을 덜 흔들 때</span></li>
        <li>{ic("check")}<span>글씨가 점점 작아지거나, 표정이 줄고 목소리가 작아질 때</span></li>
        <li>{ic("check")}<span>떨림이 갑자기 시작됐거나, 새 약을 드신 뒤 생겼을 때</span></li>
        <li>{ic("check")}<span>걸음이 휘청거리고 자주 넘어질 때</span></li>
        <li>{ic("check")}<span>50세 이전에 떨림이 시작됐고 가족 중에 떠는 분이 없을 때<sup>13</sup></span></li>
      </ul>
    </div>
    <p class="key alert"><b>갑자기 한쪽 팔다리에 힘이 빠지거나 말이 어눌해졌다면,<br>신경과 예약을 기다리지 말고 바로 119를 부르세요.</b></p>

    <h2 id="s4">떨림을 키우는 것들, 먼저 점검해 보세요</h2>
    <p>누구나 손은 아주 미세하게 떨립니다. 평소에는 눈에 띄지 않을 뿐이죠. 이 떨림이 커지는 조건이 있습니다.<sup>7</sup></p>
    <ul class="dl">
      <li>커피, 에너지음료처럼 카페인이 많은 음료를 즐겨 드실 때</li>
      <li>잠을 설쳤거나 몹시 피곤할 때</li>
      <li>긴장하거나 불안할 때</li>
      <li>갑상선 기능이 지나치게 높을 때</li>
      <li>식사를 걸러 혈당이 떨어졌을 때</li>
    </ul>
    <p>평소 본태성 떨림이 있는 분도 이런 조건이 겹치면 떨림이 한층 심해집니다. "남들 앞에서 서명할 때만 유독 떨린다"는 말씀도 같은 이유입니다.</p>
    <h3 class="sub-h">드시는 약도 꼭 살펴보세요</h3>
    <p>천식 흡입제(기관지 확장제), 갑상선 호르몬제, 일부 우울증약과 경련약은 손떨림을 일으킬 수 있습니다.<sup>7</sup></p>
    <p>어르신들께 특히 짚어 드리는 약이 있습니다. 소화불량이나 속 메스꺼움에 흔히 처방되는 위장약 <b>레보설피리드</b>, 어지럼증에 쓰는 <b>플루나리진</b>입니다. 이런 약은 오래 드시면 파킨슨병과 비슷한 떨림과 굳음을 일으킬 수 있습니다.</p>
    <p>우리나라 건강보험 자료(2009~2015년)를 분석한 연구에서도 약 때문에 생긴 파킨슨 증상이 해마다 늘었고, 가장 흔한 원인 약이 레보설피리드였습니다.<sup>8</sup> 약을 끊은 뒤에도 증상이 오래 남는 경우가 있어 어르신일수록 더 조심해야 합니다.<sup>9,10</sup></p>
    <p>그래서 손떨림으로 오신 분께는 늘 이렇게 여쭙니다.</p>
    <p class="quote">"요즘 새로 드시기 시작한 약이 있으세요? 다음에 오실 때 드시는 약봉투를 한번 가져와 보세요."</p>
    <p class="key alert"><b>다만 드시던 약을 임의로 끊지는 마세요.</b><br>약을 처방한 선생님께 손떨림이 생겼다고 말씀드리고 상의하셔야 합니다.</p>

    <h2 id="s5">치료는 어떻게 하나요?</h2>
    <p>먼저 솔직하게 말씀드리면, <b>본태성 떨림을 뿌리째 없애는 약은 양방에도 한방에도 아직 없습니다.</b> 고혈압처럼 평생 다독이며 지내는 병에 가깝습니다.<sup>4</sup></p>
    <p>그렇다고 모두 약이 필요한 것도 아닙니다. 떨림이 가볍고 생활에 큰 불편이 없다면, 파킨슨병이 아니라는 사실을 아는 것만으로 충분한 경우가 많습니다.</p>
    <p>진료실에서 보면, 걱정을 내려놓고 나서 떨림이 눈에 띄게 줄었다는 분이 적지 않습니다. 긴장하면 떨림이 커지는 병이니, 마음이 놓이는 것 자체가 치료가 되는 셈입니다.</p>
    <h3 class="sub-h">국물을 흘리고 서명이 어려울 만큼 불편하다면</h3>
    <p>이때는 신경과 치료를 받으시길 권합니다. 프로프라놀롤, 프리미돈 같은 약이 1차 치료제로 쓰이고, 약으로 조절되지 않을 만큼 심하면 뇌심부자극술이나 집속 초음파 같은 시술도 있습니다.<sup>11</sup></p>
    <p>떨림 때문에 식사와 일상이 힘들다면 양방 치료의 도움을 받는 편이 효율적입니다. 또 프로프라놀롤은 혈압과 맥박을 낮추는 약이라, 혈압약을 드시는 분은 꼭 함께 말씀드려야 합니다.<sup>4</sup></p>
    <h3 class="sub-h">한의원에서는 침 치료를 합니다</h3>
    <p>손떨림으로 오시는 어르신 중에는 목과 어깨가 늘 뭉쳐 있거나 쉽게 긴장하는 분이 많습니다. 침으로 이런 불편함을 함께 풀어 드리고, 치료하면서 떨림이 얼마나 달라지는지 같이 지켜봅니다.</p>
    <p>연구도 조금씩 쌓이고 있습니다. 임상시험 20편(1,067명)을 모은 분석에서 침을 포함한 치료를 받은 쪽의 떨림 점수가 더 좋아졌습니다.<sup>12</sup> 하지만 대부분 중국에서 한 작은 연구들이고 설계에 한계가 있어, 아직 확실한 결론을 내리기엔 이릅니다.</p>
    <p>그래서 저는 침 치료를 '떨림을 고치는 치료'라고 말씀드리지 않습니다. 생활이 불편할 만큼 떨리면 신경과 치료를 받으시면서, 침 치료를 함께하시길 권합니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">술로 떨림을 달래지는 마세요</p>
      <p>본태성 떨림이 있는 분 중에는 반주 한잔을 하면 떨림이 잠시 줄어드는 분이 많습니다. 본태성 떨림의 특징 가운데 하나입니다.<sup>3</sup></p>
      <p>하지만 효과는 잠깐이고, 떨림을 잊으려 술에 기대다 보면 습관이 되기 쉽습니다. 어르신 건강에는 득보다 실이 훨씬 큽니다.</p>
    </div>
    <h3 class="sub-h">떨려도 생활이 편해지는 작은 요령</h3>
    <ul class="checks">
      <li>{ic("check")}<span>컵은 두 손으로 잡고, 뚜껑이나 빨대가 있는 컵에 반만 채워 드세요.</span></li>
      <li>{ic("check")}<span>팔꿈치를 식탁에 붙이고 드시면 손이 덜 흔들립니다.</span></li>
      <li>{ic("check")}<span>젓가락이 불편한 날은 숟가락과 포크를 쓰셔도 됩니다. 손잡이가 굵거나 묵직한 숟가락이 편하다는 분도 있으니, 직접 잡아 보고 고르세요.</span></li>
      <li>{ic("check")}<span>휴대폰은 두 손으로 잡거나 거치대에 세워 보시고, 글자는 크게 키워 두세요.</span></li>
      <li>{ic("check")}<span>서명할 때는 굵은 펜을 쓰고, 팔을 몸에 붙이고 쓰세요.</span></li>
      <li>{ic("check")}<span>커피를 마신 뒤 더 떨린다면 양을 줄이거나 디카페인으로 바꿔 보시고, 잠은 충분히 주무세요.</span></li>
    </ul>
    <figure class="tall"><img src="images/column-12-tips.jpg" alt="위: 할머니가 손잡이가 굵은 숟가락으로 국을 떠 드시며 웃는 모습. 아래: 두 손으로 뚜껑과 빨대가 있는 컵을 잡고 마시고, 휴대폰은 거치대에 세워 둔 모습" width="743" height="928" loading="lazy"><figcaption>손잡이가 굵은 숟가락, 두 손으로 잡는 뚜껑 컵, 거치대에 세운 휴대폰 — 떨려도 편하게</figcaption></figure>

    <h2 id="s6">오늘 꼭 기억하실 3가지</h2>
    <ol class="steps">
      <li><b>손을 쓸 때 떨리는지, 쉴 때 떨리는지 살펴보세요.</b><br>본태성 떨림은 주로 손을 쓸 때, 파킨슨병의 떨림은 주로 쉴 때 두드러집니다.</li>
      <li><b>떨림만 보지 말고, 몸의 다른 변화를 함께 보세요.</b><br>동작이 느려지거나, 종종걸음을 걷거나, 글씨가 작아진다면 신경과 진찰을 받으셔야 합니다.</li>
      <li><b>커피와 잠, 긴장, 드시는 약을 먼저 점검해 보세요.</b><br>떨림을 키우는 조건만 줄여도 훨씬 편해지는 분이 많습니다.</li>
    </ol>
    <p>손떨림은 겁부터 낼 일도, 그냥 넘길 일도 아닙니다.</p>
    <p class="key">오늘 저녁 식사 때 <b>팔꿈치를 식탁에 붙이고 숟가락을 들어 보세요.</b><br>작은 요령 하나가 밥상 앞 마음을 한결 편하게 해 줍니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Louis ED, McCreary M. How common is essential tremor? Update on the worldwide prevalence of essential tremor. <i>Tremor Other Hyperkinet Mov (N Y)</i>. 2021;11:28. <a href="https://doi.org/10.5334/tohm.632" target="_blank" rel="noopener">doi.org/10.5334/tohm.632</a></li>
        <li>Bhatia KP, Bain P, Bajaj N, et al. Consensus statement on the classification of tremors, from the task force on tremor of the International Parkinson and Movement Disorder Society. <i>Mov Disord</i>. 2018;33(1):75-87. <a href="https://doi.org/10.1002/mds.27121" target="_blank" rel="noopener">doi.org/10.1002/mds.27121</a></li>
        <li>Practical Neurology. Distinguishing essential tremor from Parkinson's disease. 2012 Nov/Dec. <a href="https://practicalneurology.com/articles/2012-nov-dec/distinguishing-essential-tremor-from-parkinsons-disease" target="_blank" rel="noopener">practicalneurology.com</a></li>
        <li>서울아산병원 질환백과. 떨림, 진전(Tremor). <a href="https://www.amc.seoul.kr/asan/healthinfo/disease/diseaseDetail.do?contentId=31993" target="_blank" rel="noopener">amc.seoul.kr</a></li>
        <li>Jankovic J. Parkinson's disease: clinical features and diagnosis. <i>J Neurol Neurosurg Psychiatry</i>. 2008;79(4):368-376. <a href="https://doi.org/10.1136/jnnp.2007.131045" target="_blank" rel="noopener">doi.org/10.1136/jnnp.2007.131045</a></li>
        <li>Cleveland Clinic. Essential tremor. <a href="https://my.clevelandclinic.org/health/diseases/11886-essential-tremor" target="_blank" rel="noopener">my.clevelandclinic.org</a></li>
        <li>Louis ED. Tremor. <i>Continuum (Minneap Minn)</i>. 2019;25(4):959-975. <a href="https://doi.org/10.1212/CON.0000000000000748" target="_blank" rel="noopener">doi.org/10.1212/CON.0000000000000748</a></li>
        <li>Byun JH, Cho H, Kim YJ, et al. Trends in the prevalence of drug-induced parkinsonism in Korea. <i>Yonsei Med J</i>. 2019;60(8):760-767. <a href="https://doi.org/10.3349/ymj.2019.60.8.760" target="_blank" rel="noopener">doi.org/10.3349/ymj.2019.60.8.760</a></li>
        <li>Shin HW, Kim MJ, Kim JS, et al. Levosulpiride-induced movement disorders. <i>Mov Disord</i>. 2009;24(15):2249-2253. <a href="https://doi.org/10.1002/mds.22805" target="_blank" rel="noopener">doi.org/10.1002/mds.22805</a></li>
        <li>Calzetti S, Negrotti A. Permanent non-progressive cinnarizine and flunarizine-induced parkinsonism: an under-recognized tardive syndrome in the elderly? <i>J Neurol Sci</i>. 2023;444:120526. <a href="https://doi.org/10.1016/j.jns.2022.120526" target="_blank" rel="noopener">doi.org/10.1016/j.jns.2022.120526</a></li>
        <li>Haubenberger D, Hallett M. Essential tremor. <i>N Engl J Med</i>. 2018;378(19):1802-1810. <a href="https://doi.org/10.1056/NEJMcp1707928" target="_blank" rel="noopener">doi.org/10.1056/NEJMcp1707928</a></li>
        <li>Shi Q, Han J, Chen B, et al. Comparative efficacy of acupuncture therapy in primary essential tremor: a network meta-analysis and systematic review. <i>Healthcare (Basel)</i>. 2026;14(6):803. <a href="https://doi.org/10.3390/healthcare14060803" target="_blank" rel="noopener">doi.org/10.3390/healthcare14060803</a></li>
        <li>MSD 매뉴얼 일반인용. 떨림. 2026. <a href="https://www.msdmanuals.com/ko/home/뇌-척수-신경-장애/운동-장애/떨림" target="_blank" rel="noopener">msdmanuals.com</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224499825786" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-7.html">칼럼 · 얼굴이 떨리고 저릴 때, 걱정해야 할까요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-4.html">칼럼 · 자다가 종아리에 쥐가 나요{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL13_URL = 'https://jgkorea8275.co.kr/column-13.html'
COL13_TITLE = "테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료"
COL13_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료", "datePublished": "2026-12-03", "image": ["https://jgkorea8275.co.kr/images/column-13-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-13.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL13_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "테니스엘보, 왜 자꾸 도질까요?", "item": "https://jgkorea8275.co.kr/column-13.html"}]}

def column13():
    title = COL13_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "테니스엘보(외측상과염)는 염증보다 수리가 덜 된 힘줄, 건병증입니다. 스테로이드 주사가 1년 뒤 역전되는 이유, 침과 전침이 힘줄 회복을 돕는 원리, 회복 기간과 집에서 하는 운동을 정리했습니다."
    toc = [('s1', "힘줄에 '불'이 난 게 아니라 '수리'가 덜 된 상태입니다"), ('s2', '주사 한 대, 왜 조심해야 할까요?'), ('s3', '침 치료, 무엇이 밝혀졌을까요?'),
           ('s4', '정관고려한의원의 전침 치료'), ('s5', '얼마나 치료하면 나을까요?'), ('s6', '아플 때는 아끼고, 가라앉으면 조금씩 움직이세요'), ('s7', '오늘 꼭 기억하실 3가지')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL13_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL13_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-13-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-13-hero.jpg">
<meta property="article:published_time" content="2026-12-03">
<script type="application/ld+json">{json.dumps(COL13_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL13_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 테니스엘보</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-03">2026.12.03</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('테니스엘보가 오래가고 자꾸 도지는 이유')}
      {chk('스테로이드 주사와 침·전침 치료, 연구로 본 효과')}
      {chk('회복 기간과 집에서 하는 운동 두 가지')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-13-hero.jpg" alt="테니스엘보 · “원장님, 주사도 맞았는데 또 아파요” 테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료. 팔꿈치 바깥쪽 힘줄이 흐트러진 상태입니다" width="743" height="743"></figure>

    <p>테니스엘보로 한의원을 찾으시는 분들의 문진표를 보면, 유독 겹치는 공통점이 있습니다. 아프기 시작한 지 꽤 오래되었고, 이미 여러 치료를 거쳐 오셨다는 점입니다.</p>
    <ul class="dl">
      <li>컴퓨터 작업을 오래 하다 아파져 주사를 맞고 한동안 괜찮았지만, 다시 도져 물리치료를 받아도 그대로인 분</li>
      <li>고물상 일을 하며 1년 넘게 아프고, 주사를 세 번 맞고 진통제를 먹다가 속이 불편해 끊으신 분</li>
      <li>문구점을 하며 5년 넘게, 미용실 일을 하며 7년째 좋아졌다 나빠졌다를 되풀이하시는 분</li>
      <li>기계 만지는 일을 하며 체외충격파를 받아 봤지만 그때뿐이었다는 분</li>
    </ul>
    <p>오래되지 않은 분들도 있습니다. 골프를 배운 지 3주 만에, 배드민턴을 치다가, 사무직에서 무거운 것을 많이 드는 부서로 옮기고 몇 달 만에 아프기 시작한 분들이죠.</p>
    <p>그동안 받은 치료가 어땠는지 여쭤보면, 대개 받을 때뿐이었다거나 별로 나아지지 않았다고 하십니다.</p>
    <p>처음 진단받으셨을 때는 주사 한 대면 금방 나을 거라 기대하셨을 겁니다. 그런데 왜 이렇게 오래가고, 자꾸 도지는 걸까요?</p>
    <p class="key">결론부터 말씀드리면,<br><b>테니스엘보는 주사 한 대로 끝나는 병이 아닙니다.</b></p>
    <p>오늘은 그 이유와 함께, 힘줄이 제대로 회복하려면 무엇이 필요한지 차근차근 풀어 보겠습니다.</p>

    <h2 id="s1">힘줄에 '불'이 난 게 아니라 '수리'가 덜 된 상태입니다</h2>
    <p>테니스엘보의 정식 이름은 <b>외측상과염</b>입니다. 팔꿈치 바깥쪽 튀어나온 뼈(외측상과)에 손목을 펴는 근육의 힘줄이 붙는데, 이 자리가 탈이 나는 병입니다. 테니스 선수에게 흔해서 붙은 별명일 뿐, 손목을 젖히고 꽉 쥐는 동작을 되풀이하면 누구에게나 생길 수 있습니다.</p>
    <p>그런데 이름에 붙은 '염(炎)', 곧 염증이라는 말 때문에 오해가 생깁니다.</p>
    <p>예전에는 힘줄이 아프면 염증이 생긴 것이라고 보고 '건염'이라고 불렀습니다. 그래서 소염제를 먹고, 염증을 누르는 주사를 맞았죠. 그런데 아픈 힘줄을 현미경으로 들여다보니 생각과 달랐습니다. 염증 세포는 거의 없고, 가지런해야 할 힘줄 섬유가 흐트러져 있었습니다.</p>
    <p>그래서 지금은 이런 상태를 <b>'건병증(腱病症, tendinopathy)'</b>이라고 부릅니다. 아프기 시작한 초기에는 염증 반응이 일부 함께한다고 보지만, 핵심은 염증보다 힘줄의 회복이 부담을 따라가지 못하는 데 있습니다.</p>
    <figure class="tall"><img src="images/column-13-tendinopathy.jpg" alt="건염에서 건병증으로. 예전 건염(tendinitis): 힘줄에 염증이 생겼다고 보고 소염제를 먹고 염증을 누르는 주사를 맞았습니다. 현미경으로 보니 건증(tendinosis): 염증 세포는 거의 없고 가지런해야 할 힘줄 섬유가 흐트러져 있었습니다. 지금 건병증(tendinopathy): 통증과 기능 저하를 함께 보는 이름으로, 반복된 부하를 힘줄이 따라잡지 못한 상태. 불이 난 게 아니라, 수리가 덜 끝난 상태입니다" width="743" height="924" loading="lazy"><figcaption>건염에서 건병증으로 — 힘줄 통증을 보는 눈이 이렇게 바뀌었습니다</figcaption></figure>
    <p class="key">한마디로 요약하면,<br><b>힘줄에 불이 난 것이 아니라 수리가 덜 끝난 상태입니다.</b></p>
    <p>힘줄은 원래 혈관이 적어서 피와 산소를 넉넉히 받지 못합니다. 손목 펴는 근육을 쉴 새 없이 쓰면 팔꿈치 부착부에 힘이 몰리고, 힘줄에 피가 잘 돌지 않는 상태가 되면서 조금씩 상합니다.<sup>1</sup> 그 사이 몸은 쉬지 않고 수리를 하는데, 망가지는 속도가 수리 속도를 앞지르면 통증이 남는 것이죠.</p>
    <p>갑자기 무리해서 생긴 초기에는 부하만 잘 조절해도 원래대로 돌아오기 쉽습니다. 반면 무리한 상태가 오래 이어지면 수리가 꼬이고, 회복에도 시간이 더 걸립니다.<sup>2</sup> 같은 테니스엘보라도 사람마다 낫는 속도가 다른 이유입니다.</p>
    <div class="qbox">
      <p class="qbox-h">테니스엘보만 그런 게 아닙니다</p>
      <p>같은 원리로 생기는 힘줄 통증은 몸 곳곳에 있습니다.</p>
      <ul class="checks">
        <li>{ic("check")}<span><b>테니스엘보(외측상과염):</b> 팔꿈치 바깥쪽</span></li>
        <li>{ic("check")}<span><b>골프엘보(내측상과염):</b> 팔꿈치 안쪽</span></li>
        <li>{ic("check")}<span><b>회전근개 건병증:</b> 어깨, 팔을 들어 올릴 때</span></li>
        <li>{ic("check")}<span><b>아킬레스건 건병증:</b> 발뒤꿈치 위</span></li>
        <li>{ic("check")}<span><b>슬개건 건병증(점퍼스 니):</b> 무릎뼈 바로 아래</span></li>
      </ul>
    </div>
    <figure class="tall"><img src="images/column-13-elbows.jpg" alt="팔꿈치 바깥쪽 힘줄이 아프면 테니스엘보(외측상과염), 안쪽 힘줄이 아프면 골프엘보(내측상과염)" width="743" height="887" loading="lazy"><figcaption>팔꿈치 바깥쪽 힘줄이 아프면 테니스엘보, 안쪽이 아프면 골프엘보</figcaption></figure>
    <p class="note">※ 어깨 회전근개는 힘줄이 일부 찢어진 '부분파열'과 함께 오는 경우도 많습니다. 어깨 이야기는 지난 칼럼 <a href="column-8.html">「어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요? 치료방법과 회복기간」</a>에서 자세히 다뤘습니다.</p>

    <h2 id="s2">주사 한 대, 왜 조심해야 할까요?</h2>
    <p>그렇다면 염증을 누르는 주사는 어떨까요? 흔히 맞는 '뼈주사'는 스테로이드 주사입니다. 염증과 통증을 강하게 누르기 때문에 맞고 나면 거짓말처럼 편해지는 경우가 많죠.</p>
    <p>문제는 그다음입니다.</p>
    <p>호주에서 테니스엘보 환자 198명을 세 무리로 나눠 1년 동안 지켜본 연구가 있습니다. 스테로이드 주사를 맞은 쪽, 물리치료와 운동을 한 쪽, 생활 관리 안내만 받고 지켜본 쪽입니다.<sup>3</sup></p>
    <ul class="dl">
      <li><b>6주째:</b> 주사 맞은 쪽이 가장 좋았습니다.</li>
      <li><b>그 뒤:</b> 주사로 좋아졌던 65명 가운데 47명이 다시 아파졌습니다.</li>
      <li><b>1년째:</b> 주사 맞은 쪽이 물리치료한 쪽보다 오히려 결과가 나빴습니다.</li>
    </ul>
    <p>힘줄 주사 연구 41편(2,672명)을 모은 분석에서도 같은 흐름이었습니다. 테니스엘보에서 스테로이드 주사는 처음 몇 주 동안 통증을 크게 줄였지만, 반년과 1년 뒤에는 주사를 맞지 않은 쪽이 오히려 나았습니다.<sup>4</sup></p>
    <figure class="tall"><img src="images/column-13-injection.jpg" alt="테니스엘보 환자 198명을 1년 동안 지켜본 연구. 주사는 6주에 가장 좋고, 1년 뒤에는 역전됩니다. 스테로이드 주사: 6주째 가장 좋음, 1년째 물리치료보다 나쁨. 물리치료·운동: 6주째 지켜본 쪽보다 좋음, 1년째 대부분 좋아짐. 생활 관리하며 지켜봄: 6주째 가장 더딤, 1년째 대부분 좋아짐. 주사로 좋아졌던 65명 가운데 47명이 그 뒤 다시 아파졌습니다. Bisset 외, BMJ 2006" width="743" height="916" loading="lazy"><figcaption>스테로이드 주사는 6주에 가장 좋고, 1년 뒤에는 역전됩니다</figcaption></figure>
    <p>우리 몸에는 힘줄을 스스로 고치는 힘이 있습니다. 치료의 목표는 그 힘을 누르는 것이 아니라, 더 잘 발휘되도록 돕는 데 있습니다.</p>
    <p>물론 스테로이드 주사가 무조건 나쁜 것은 아닙니다. 통증 때문에 밤잠을 못 이루거나, 당장 일을 쉴 수 없는데 팔을 쓰기 어려울 때는 주사의 도움을 받는 것이 현실적인 선택일 수 있습니다.</p>
    <p class="key alert"><b>다만 주사로 통증이 가라앉았다고 힘줄이 나은 것은 아니니, 바로 무리하지 않으셔야 합니다.</b><br>같은 자리에 주사를 반복해서 맞는 것도 피하시기 바랍니다.</p>

    <h2 id="s3">침 치료, 무엇이 밝혀졌을까요?</h2>
    <p>그렇다면 침은 어떨까요? 연구 결과를 솔직하게 정리해 보겠습니다.</p>
    <h3 class="sub-h">통증을 줄이는 효과</h3>
    <p>테니스엘보 침 치료를 다룬 임상시험 6편을 검토한 연구에서, 6편 모두 침이 통증을 단기간에 줄였습니다.<sup>5</sup> 임상시험 10편(796명)을 모은 다른 분석에서도 침은 약물치료나 주사 치료(신경차단술)보다 나은 결과를 보였습니다.<sup>6</sup></p>
    <h3 class="sub-h">힘줄에 피를 끌어오는 효과</h3>
    <p>제가 칼럼에서 가장 소개하고 싶었던 연구입니다. 일본 도쿄대 연구팀이 레이저 빛으로 아킬레스건 속의 혈액량과 산소포화도를 직접 재 보았습니다.<sup>7</sup></p>
    <ul class="dl">
      <li>침을 놓자 힘줄 속 혈액량과 산소포화도가 올라갔습니다.</li>
      <li>침을 뺀 뒤에도 40분 동안 높게 유지됐습니다.</li>
      <li>같은 실험에서 뜨거운 찜질팩은 대는 동안에는 올라갔지만, 떼고 나자 곧 낮아졌습니다.</li>
    </ul>
    <p>앞서 말씀드렸듯 힘줄은 피가 잘 돌지 않아 더디게 낫는 조직입니다. 침이 그 자리에 피와 산소를 끌어온다는 점은 힘줄 회복을 돕는 중요한 단서가 됩니다.</p>
    <figure class="tall"><img src="images/column-13-bloodflow.jpg" alt="레이저로 힘줄 속 혈류를 직접 재 본 연구. 침을 뺀 뒤에도 힘줄의 혈류가 유지됩니다. 침: 혈액량과 산소가 올라가고, 뺀 뒤 40분까지 유지. 찜질팩: 대는 동안은 올라가지만, 떼고 나면 곧 낮아짐. Kubo 외, Int J Sports Med 2011. 건강한 성인의 아킬레스건을 측정한 연구로, 흐름을 보여 주는 개념도이며 실제 수치를 그린 것은 아닙니다" width="743" height="918" loading="lazy"><figcaption>침을 놓으면 힘줄 속 혈류가 늘고, 침을 뺀 뒤에도 유지됩니다</figcaption></figure>
    <h3 class="sub-h">아직 한계도 있습니다</h3>
    <p>연구 대부분이 규모가 작고 설계가 엄격하지 못합니다. 혈류 연구는 건강한 사람을 대상으로 했고, 효과가 확인된 것도 주로 단기간의 통증입니다.</p>
    <p>그래서 저는 침을 '힘줄을 새것으로 바꾸는 치료'라고 말씀드리지 않습니다. <b>힘줄이 스스로 회복할 수 있는 환경을 만들어 주는 치료</b>입니다.</p>

    <h2 id="s4">정관고려한의원의 전침 치료</h2>
    <p>저희 한의원에서는 침을 놓은 뒤 전침 자극을 함께 합니다. 전침은 침에 약한 전기를 흘려 자극을 더하는 치료입니다.</p>
    <h3 class="sub-h">전침은 이렇게 돕습니다</h3>
    <ol class="steps">
      <li><b>몸속 진통 물질을 끌어냅니다.</b><br>전침 자극은 우리 몸이 스스로 만드는 엔도르핀 같은 진통 물질의 분비를 늘립니다.<sup>8</sup></li>
      <li><b>힘줄에 가볍고 리듬 있는 부하를 줍니다.</b><br>자극에 맞춰 근육이 리듬감 있게 수축하면, 그때마다 힘줄이 살짝씩 당겨집니다. 관절은 거의 움직이지 않으면서 근육만 힘을 쓰는 셈이죠. 힘줄은 적당한 힘을 받아야 흐트러진 섬유를 다시 가지런히 정리합니다. 아파서 스스로 운동하기 힘든 시기에도 힘줄에 가볍게 자극을 줄 수 있습니다.</li>
      <li><b>힘줄에 피를 돌게 합니다.</b><br>앞서 소개한 연구처럼 침은 피가 부족한 힘줄에 혈류를 끌어옵니다.<sup>7</sup></li>
    </ol>
    <p>동물실험에서는 손상된 힘줄에 전침을 했더니 콜라겐이 늘고 섬유가 더 가지런하게 회복됐다는 결과도 있습니다.<sup>9</sup> 다만 사람에게서도 같은 효과가 있는지는 아직 연구가 더 필요합니다. 전침만 따로 떼어 본 임상연구도 아직 많지 않고, 결과도 엇갈립니다.<sup>10</sup></p>

    <h2 id="s5">얼마나 치료하면 나을까요?</h2>
    <p>진료실에서 가장 많이 받는 질문입니다.</p>
    <p class="quote">"원장님, 얼마나 치료하면 나을까요?"</p>
    <p>저는 늘 솔직하게 말씀드립니다. 테니스엘보는 생각보다 오래 걸리는 병이니, 너무 조급하게 생각하지 마시라고요. 그리고 몇 달만 팔을 아끼면 대부분 낫는 병이라고 말씀드립니다. 팔꿈치를 아프게 하는 동작을 최대한 쉬다 보면, 어느새 나아져 있다고요.</p>
    <p>중요한 것은 아프게 하는 동작을 최대한 쉬는 것입니다. 처음에 말씀드린 것처럼 몇 달, 몇 년이 지나도 낫지 않아 오시는 분들은 대개 일 때문에 아픈 팔을 계속 쓸 수밖에 없었던 분들입니다. 힘줄이 수리할 틈도 없이 계속 상하고 있었던 셈이죠.</p>
    <p>연구 결과도 다르지 않습니다. 네덜란드에서 테니스엘보 환자 185명을 1년 동안 지켜본 연구가 있습니다.<sup>11</sup></p>
    <ul class="dl">
      <li><b>6주째:</b> 생활 관리 안내만 받고 지켜본 쪽에서 좋아졌다고 답한 분은 32%, 세 명 중 한 명꼴이었습니다.</li>
      <li><b>1년째:</b> 지켜본 쪽도 83%, 물리치료를 받은 쪽은 91%가 좋아졌습니다.</li>
    </ul>
    <p>한마디로, 대부분은 결국 좋아집니다. 다만 그 시간이 몇 주가 아니라 몇 달, 길게는 1년 가까이 걸리기도 합니다. 증상이 오래된 분일수록 회복에도 시간이 더 걸립니다.</p>
    <h3 class="sub-h">빨리보다는 덜 아프게, 다시 덧나지 않게</h3>
    <p>"그럼 치료는 왜 받나요?" 싶으실 수 있습니다. 낫기까지 걸리는 그 몇 달이 문제입니다. 그동안 팔을 쓸 때마다 아프고, 아픈데도 일은 해야 하니까요.</p>
    <p>그래서 저는 치료의 목표를 이렇게 잡습니다. 힘줄이 스스로 회복하는 그 시간 동안 통증을 덜어 드리고, 팔을 쓰기 편하게 하고, 회복이 잘 이뤄지도록 돕는 것입니다.</p>
    <p>이를 위해 환자분들께는 주 1~3회, 꾸준히 침을 맞으며 회복력을 함께 끌어올리자고 말씀드립니다. 저는 이것을 공사 현장에 비유하곤 합니다.</p>
    <p class="key">힘줄 회복은 몸이 매일 조금씩 하는 <b>보수 공사</b>입니다.<br>침은 이 현장에 자재를 더 실어 나르는 <b>트럭</b>과 같습니다.</p>
    <p>몸도 스스로 자재, 곧 피와 산소를 보내지만, 힘줄은 길이 좁아 자재가 더디게 들어오는 현장이죠. 트럭이 한 번에 몰려오는 것보다, 일주일에 한두 번이라도 꾸준히 와야 공사가 늦어지지 않습니다.</p>
    <p>그리고, 통증이 사라졌다고 힘줄이 다 나은 것은 아닙니다. 아프지 않게 된 뒤에도 힘줄이 튼튼해지기까지는 시간이 더 걸립니다. 좋아졌다 싶을 때 곧바로 무리하면 다시 아파지기 쉬우니, 이 시기에도 팔을 아껴 주세요.</p>

    <h2 id="s6">아플 때는 아끼고, 가라앉으면 조금씩 움직이세요</h2>
    <p>침 치료를 받으시는 분들이 자주 물으십니다.</p>
    <p class="quote">"원장님, 치료 받으면서 집에서 하면 좋은 운동은 뭐가 있을까요?"</p>
    <p>저는 먼저 이렇게 말씀드립니다. 아플 때는 무엇보다 팔을 아끼셔야 한다고요. 통증이 심한 시기에 억지로 운동하면 회복이 오히려 늦어질 수 있습니다.</p>
    <p>다만 통증이 어느 정도 가라앉은 뒤에는 가벼운 운동이 도움이 됩니다. 힘줄은 알맞은 힘을 받아야 흐트러진 섬유를 다시 가지런히 정리하기 때문입니다.</p>
    <p>테니스엘보 임상시험 30편(2,123명)을 모은 분석에서, 운동은 다른 수동적인 치료보다 결과가 좋았습니다. 스테로이드 주사와 비교해도 짧은 기간의 통증을 빼면 모든 시점에서 운동이 나았습니다.<sup>12</sup> 다만 그 차이가 크지는 않았습니다.</p>
    <p>운동만으로는 효과가 크지 않으니, 다른 치료와 함께하는 편이 좋습니다. 힘줄 운동치료 연구 204편을 종합한 영국 보건기술평가 보고서에서도 운동에 다른 치료를 더했을 때 효과가 커지는 경향이 있었고,<sup>13</sup> 근육과 힘줄에 침을 놓는 치료(건침)를 운동과 함께한 쪽이 운동만 한 쪽보다 통증과 기능이 더 좋아졌다는 분석도 있습니다.<sup>14</sup></p>
    <p>한마디로, 아플 때는 아끼면서 치료로 회복할 환경을 만들고, 통증이 가라앉으면 가벼운 운동으로 힘줄에 조금씩 힘을 실어 주시면 됩니다.</p>
    <h3 class="sub-h">테니스엘보 집에서 하는 운동 두 가지</h3>
    <ol class="steps">
      <li><b>손목 버티기</b> (통증이 조금 가라앉으면)<br>책상에 팔뚝을 올리고 손바닥이 아래로 가게 손을 내밀어 둡니다. 반대 손으로 손등을 지그시 누르고, 손목은 움직이지 않은 채 30초 동안 버팁니다. 아프지 않을 만큼만 힘을 주세요. 잠시 쉬었다가 다섯 번 되풀이합니다.</li>
      <li><b>천천히 내리기</b> (통증이 많이 가라앉은 뒤)<br>500mL 생수병을 손바닥이 아래로 가게 쥡니다. 반대 손으로 손목을 위로 올려 준 다음, 3~4초에 걸쳐 천천히 내립니다. 10번을 한 묶음으로, 사이에 1분씩 쉬며 두세 번 합니다. 처음에는 빈 병이나 반만 채운 병으로 시작하셔도 됩니다. 근육이 늘어나면서 힘을 쓰는 이 '편심성 운동'은 테니스엘보의 통증과 근력을 개선했습니다.<sup>15</sup></li>
    </ol>
    <figure class="tall"><img src="images/column-13-exercise.jpg" alt="위: 책상에 팔뚝을 올리고 반대 손으로 손등을 눌러 손목을 움직이지 않고 30초 버티는 손목 버티기. 아래: 생수병을 손바닥이 아래로 가게 쥐고 반대 손으로 올려 준 뒤 3~4초에 걸쳐 천천히 내리는 운동" width="743" height="980" loading="lazy"><figcaption>손목 버티기(위)와 생수병으로 천천히 내리기(아래)</figcaption></figure>
    <div class="qbox qgreen">
      <p class="qbox-h">얼마나, 어느 정도까지 해도 될까요?</p>
      <ul class="checks">
        <li>{ic("check")}<span>운동 뒤에 살짝 뻐근하다가 다음 날 아침에 원래대로 돌아오면 알맞은 양입니다.</span></li>
        <li>{ic("check")}<span>운동하는 동안 찌릿하게 아프거나, 다음 날까지 평소보다 더 아프면 양을 줄이거나 며칠 쉬세요.</span></li>
        <li>{ic("check")}<span>매일 무리하기보다 하루 걸러 하세요. 힘줄 운동 연구 110편을 분석한 결과, 매일 하는 것보다 횟수를 줄였을 때 평균적으로 효과가 더 컸습니다.<sup>16</sup></span></li>
      </ul>
    </div>
    <h3 class="sub-h">생활 속 작은 요령</h3>
    <ul class="checks">
      <li>{ic("check")}<span>장바구니나 냄비는 손등이 아니라 <b>손바닥이 위로 가게</b> 들어 보세요. 손목 펴는 근육의 부담이 줄어듭니다.</span></li>
      <li>{ic("check")}<span>걸레나 행주를 비틀어 짜는 동작은 당분간 줄이세요.</span></li>
      <li>{ic("check")}<span>마우스를 오래 쓰신다면 손목이 꺾이지 않게 높이를 맞추세요.</span></li>
    </ul>

    <h2 id="s7">오늘 꼭 기억하실 3가지</h2>
    <ol class="steps">
      <li><b>테니스엘보는 염증보다 '수리가 덜 된 힘줄'입니다.</b><br>힘줄은 피가 잘 돌지 않아 더디게 낫습니다. 몇 달이 걸리기도 하니 조급해하지 마세요. 우리 몸은 스스로 고치는 힘을 가지고 있습니다.</li>
      <li><b>주사는 빠르지만, 1년 뒤까지 생각해야 합니다.</b><br>스테로이드 주사로 좋아진 뒤 다시 아파지는 경우가 많습니다. 꼭 필요할 때만, 반복하지 않는 것이 좋습니다.</li>
      <li><b>아플 때는 아끼고, 가라앉으면 조금씩 움직이세요.</b><br>침과 전침으로 통증을 덜고 힘줄에 피를 돌게 하는 동안 팔을 아끼시고, 통증이 가라앉으면 가벼운 운동을 시작하세요.</li>
    </ol>
    <p>힘줄은 하루아침에 상하지 않았듯, 하루아침에 낫지도 않습니다. 그래도 몸은 생각보다 부지런히 스스로를 고치고 있습니다.</p>
    <p class="key">오늘 장을 보고 돌아오는 길, <b>장바구니를 손바닥이 위로 가게</b> 한번 들어 보세요.<br>작은 습관 하나가 팔꿈치 힘줄에 쉴 틈을 만들어 줍니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>최종찬, 지민준, 서경준 외. 외측상과염의 도침 치료에 대한 체계적 문헌고찰 및 메타분석. <i>한방재활의학과학회지</i>. 2024;34(2):101. <a href="https://doi.org/10.18325/jkmr.2024.34.2.101" target="_blank" rel="noopener">doi.org/10.18325/jkmr.2024.34.2.101</a></li>
        <li>Cook JL, Purdam CR. Is tendon pathology a continuum? A pathology model to explain the clinical presentation of load-induced tendinopathy. <i>Br J Sports Med</i>. 2009;43(6):409–416. <a href="https://doi.org/10.1136/bjsm.2008.051193" target="_blank" rel="noopener">doi.org/10.1136/bjsm.2008.051193</a></li>
        <li>Bisset L, Beller E, Jull G, et al. Mobilisation with movement and exercise, corticosteroid injection, or wait and see for tennis elbow: randomised trial. <i>BMJ</i>. 2006;333(7575):939. <a href="https://doi.org/10.1136/bmj.38961.584653.AE" target="_blank" rel="noopener">doi.org/10.1136/bmj.38961.584653.AE</a></li>
        <li>Coombes BK, Bisset L, Vicenzino B. Efficacy and safety of corticosteroid injections and other injections for management of tendinopathy: a systematic review of randomised controlled trials. <i>Lancet</i>. 2010;376(9754):1751–1767. <a href="https://doi.org/10.1016/S0140-6736(10)61160-9" target="_blank" rel="noopener">doi.org/10.1016/S0140-6736(10)61160-9</a></li>
        <li>Trinh KV, Phillips SD, Ho E, Damsma K. Acupuncture for the alleviation of lateral epicondyle pain: a systematic review. <i>Rheumatology (Oxford)</i>. 2004;43(9):1085–1090. <a href="https://doi.org/10.1093/rheumatology/keh247" target="_blank" rel="noopener">doi.org/10.1093/rheumatology/keh247</a></li>
        <li>Zhou Y, Guo Y, Zhou R, et al. Effectiveness of acupuncture for lateral epicondylitis: a systematic review and meta-analysis of randomized controlled trials. <i>Pain Res Manag</i>. 2020;2020:8506591. <a href="https://doi.org/10.1155/2020/8506591" target="_blank" rel="noopener">doi.org/10.1155/2020/8506591</a></li>
        <li>Kubo K, Yajima H, Takayama M, et al. Changes in blood circulation of the contralateral Achilles tendon during and after acupuncture and heating. <i>Int J Sports Med</i>. 2011;32(10):807–813. <a href="https://doi.org/10.1055/s-0031-1277213" target="_blank" rel="noopener">doi.org/10.1055/s-0031-1277213</a></li>
        <li>Han JS. Acupuncture and endorphins. <i>Neurosci Lett</i>. 2004;361(1–3):258–261. <a href="https://doi.org/10.1016/j.neulet.2003.12.019" target="_blank" rel="noopener">doi.org/10.1016/j.neulet.2003.12.019</a></li>
        <li>de Almeida MS, de Aro AA, Guerra FR, et al. Electroacupuncture increases the concentration and organization of collagen in a tendon healing model in rats. <i>Connect Tissue Res</i>. 2012;53(6):542–547. <a href="https://doi.org/10.3109/03008207.2012.710671" target="_blank" rel="noopener">doi.org/10.3109/03008207.2012.710671</a></li>
        <li>Navarro-Santana MJ, Sanchez-Infante J, Gómez-Chiguano GF, et al. Effects of manual acupuncture and electroacupuncture for lateral epicondylalgia of musculoskeletal origin: a systematic review and meta-analysis. <i>Acupunct Med</i>. 2021;39(5):405–422. <a href="https://doi.org/10.1177/0964528420967364" target="_blank" rel="noopener">doi.org/10.1177/0964528420967364</a></li>
        <li>Smidt N, van der Windt DA, Assendelft WJ, et al. Corticosteroid injections, physiotherapy, or a wait-and-see policy for lateral epicondylitis: a randomised controlled trial. <i>Lancet</i>. 2002;359(9307):657–662. <a href="https://doi.org/10.1016/S0140-6736(02)07811-X" target="_blank" rel="noopener">doi.org/10.1016/S0140-6736(02)07811-X</a></li>
        <li>Karanasios S, Korakakis V, Whiteley R, et al. Exercise interventions in lateral elbow tendinopathy have better outcomes than passive interventions, but the effects are small: a systematic review and meta-analysis of 2123 subjects in 30 trials. <i>Br J Sports Med</i>. 2021;55(9):477–485. <a href="https://doi.org/10.1136/bjsports-2020-102525" target="_blank" rel="noopener">doi.org/10.1136/bjsports-2020-102525</a></li>
        <li>Cooper K, Alexander L, Brandie D, et al. Exercise therapy for tendinopathy: a mixed-methods evidence synthesis exploring feasibility, acceptability and effectiveness. <i>Health Technol Assess</i>. 2023;27(24):1–389. <a href="https://doi.org/10.3310/TFWS2748" target="_blank" rel="noopener">doi.org/10.3310/TFWS2748</a></li>
        <li>Tayyab M, Ahmad Z, Tanveer M, et al. Effectiveness of dry needling combined with exercise versus exercise alone in various tendinopathies: a systematic review and meta-analysis. <i>Cureus</i>. 2025;17(9):e92833. <a href="https://doi.org/10.7759/cureus.92833" target="_blank" rel="noopener">doi.org/10.7759/cureus.92833</a></li>
        <li>Yoon SY, Kim YW, Shin IS, et al. The beneficial effects of eccentric exercise in the management of lateral elbow tendinopathy: a systematic review and meta-analysis. <i>J Clin Med</i>. 2021;10(17):3968. <a href="https://doi.org/10.3390/jcm10173968" target="_blank" rel="noopener">doi.org/10.3390/jcm10173968</a></li>
        <li>Pavlova AV, Shim JSC, Moss R, et al. Effect of resistance exercise dose components for tendinopathy management: a systematic review with meta-analysis. <i>Br J Sports Med</i>. 2023;57(20):1327–1334. <a href="https://doi.org/10.1136/bjsports-2022-105754" target="_blank" rel="noopener">doi.org/10.1136/bjsports-2022-105754</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224502983472" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-8.html">칼럼 · 어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL14_URL = 'https://jgkorea8275.co.kr/column-14.html'
COL14_TITLE = "발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다"
COL14_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다", "datePublished": "2026-12-07", "image": ["https://jgkorea8275.co.kr/images/column-14-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-14.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL14_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "발목을 삐면 인대가 늘어난 건가요?", "item": "https://jgkorea8275.co.kr/column-14.html"}]}

def column14():
    title = COL14_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "발목을 삐었다는 것은 인대가 늘어난 게 아니라 찢어졌다는 뜻입니다. 발목염좌 3단계와 회복 기간, 엑스레이가 필요한 경우와 함께 다치기 쉬운 골절, 처음 일주일 관리법, 침 치료의 역할과 재발 예방을 정리했습니다."
    toc = [('s1', "'삐었다'는 것, 정확히 무슨 뜻일까요?"), ('s2', '얼마나 찢어졌느냐에 따라 세 단계로 나눕니다'), ('s3', '인대만 다쳤을까요? 뼈부터 확인합니다'),
           ('s4', '처음 일주일, 어떻게 관리할까요?'), ('s5', '침 치료는 어떤 도움을 주나요?'), ('s6', '같은 1단계인데, 누구는 빨리 낫고 누구는 오래 갑니다'), ('s7', '오늘 꼭 기억하실 3가지')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL14_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL14_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-14-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-14-hero.jpg">
<meta property="article:published_time" content="2026-12-07">
<script type="application/ld+json">{json.dumps(COL14_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL14_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 발목염좌</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-07">2026.12.07</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('발목염좌 3단계와 단계별 회복 기간')}
      {chk('엑스레이가 필요한 경우와 함께 다치기 쉬운 골절')}
      {chk('처음 일주일 관리법, 침 치료의 역할과 재발 예방')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-14-hero.jpg" alt="발목염좌 · “원장님, 침 몇 번 맞으면 낫죠?” 발목 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것. 발목을 삐는 순간과 찢어진 바깥쪽 인대" width="743" height="743"></figure>

    <p>진료실 문이 열리고, 한쪽 발을 살짝 든 채 절뚝이며 들어오시는 분이 있습니다. 사연은 대개 짧습니다.</p>
    <ul class="dl">
      <li>계단을 내려오다 마지막 한 칸을 헛디뎌서</li>
      <li>등산길 내리막에서 돌부리를 밟고 나서</li>
      <li>아이와 배드민턴을 치다 착지를 잘못해서</li>
      <li>굽 높은 구두를 신고 보도블록 턱을 밟고 나서</li>
    </ul>
    <p>자리에 앉으시면 거의 같은 말씀을 하십니다.</p>
    <p class="lead-quote">"원장님, 발목을 좀 삐었어요. 인대가 늘어난 거겠죠? 침 몇 번 맞으면 낫죠?"</p>
    <p>저는 이 짧은 말씀에서 두 군데를 살짝 고쳐 드립니다.</p>
    <p class="key">첫째, <b>인대는 늘어난 게 아니라 찢어진 것입니다.</b><br>둘째, <b>침이 낫게 하는 게 아니라, 몸이 스스로 아무는 것을 침이 돕는 것입니다.</b></p>
    <p>"찢어졌다"는 말에 놀라시는 분도 있는데, 겁먹으실 일은 아닙니다. 대부분은 시간을 주면 저절로 아뭅니다. 오늘은 발목 삔 환자분들께 제가 진료실에서 늘 드리는 이야기를 처음부터 차근차근 풀어 보겠습니다.</p>

    <h2 id="s1">'삐었다'는 것, 정확히 무슨 뜻일까요?</h2>
    <p>발목 바깥쪽 복사뼈 주변에는 뼈와 뼈를 붙들어 매는 인대가 여러 가닥 있습니다. 발목이 안쪽으로 꺾이며 접질리면 이 바깥쪽 인대가 순간적으로 세게 당겨집니다.</p>
    <figure class="tall"><img src="images/column-14-sprain.jpg" alt="발목을 삐는 순간 — 발목이 안쪽으로 꺾이며(내반) 바깥쪽 인대가 찢어집니다" width="743" height="963" loading="lazy"><figcaption>발목을 삐는 순간 — 발목이 안쪽으로 꺾이며(내반) 바깥쪽 인대가 찢어집니다</figcaption></figure>
    <p>가장 흔히 다치는 것은 복사뼈 앞쪽의 <b>전거비인대</b>입니다. 심하게 접질리면 그 아래 <b>종비인대</b>까지 함께 다칩니다.</p>
    <figure class="tall"><img src="images/column-14-ligament.jpg" alt="발목을 삐면 어디가 다칠까요? 복사뼈 바깥쪽의 두 인대가 가장 흔히 찢어집니다. ① 전거비인대: 복사뼈 앞에서 비스듬히 아래로, 가장 흔히 다칩니다. ② 종비인대: 복사뼈 끝에서 발뒤꿈치뼈로, 심하게 접질리면 함께 다칩니다" width="743" height="963" loading="lazy"><figcaption>발목 바깥쪽의 전거비인대와 종비인대</figcaption></figure>
    <h3 class="sub-h">인대는 고무줄이 아니라 밧줄입니다</h3>
    <p>환자분들은 흔히 "인대가 늘어났다"고 말씀하십니다. 고무줄이 늘어났다가 다시 줄어드는 모습을 떠올리시는 거죠.</p>
    <p>하지만 인대는 질긴 콜라겐 섬유가 촘촘히 꼬여 만들어진 밧줄에 가깝습니다. 아주 조금은 버티며 늘어나지만, 그 한계를 넘는 힘이 걸리면 늘어나는 대신 가닥가닥 끊어집니다.</p>
    <p>그래서 발목을 삐었다는 것은 <b>인대 섬유가 찢어진 상태</b>입니다. 가볍게는 섬유 몇 가닥이 끊어진 미세 파열부터, 인대 일부가 찢어진 부분 파열, 완전히 끊어진 완전 파열까지 정도가 다를 뿐입니다.</p>
    <p>이 차이가 왜 중요할까요? 늘어난 고무줄은 쉬면 금방 돌아올 것 같지만, 끊어진 밧줄은 다시 엮이는 데 시간이 걸리기 때문입니다. "며칠 지나면 괜찮겠지" 하고 무리하시는 분들께 제가 이 이야기부터 꺼내는 이유입니다.</p>

    <h2 id="s2">얼마나 찢어졌느냐에 따라 세 단계로 나눕니다</h2>
    <figure class="tall"><img src="images/column-14-grades.jpg" alt="발목염좌 3단계. 얼마나 찢어졌느냐에 따라 회복 기간이 달라집니다. 1단계(경도) 미세 파열: 섬유 일부가 미세하게 끊어짐, 붓기·누르는 통증이 가벼움, 조금 절뚝여도 걸을 수 있음, 회복 1~3주. 2단계(중등도) 부분 파열: 인대가 눈에 띄게 일부 찢어짐, 붓기와 멍이 뚜렷함, 디디면 아프고 발목이 약간 헐거움, 회복 3~6주. 3단계(중증) 완전 파열: 인대가 완전히 끊어짐, 심한 붓기와 넓게 퍼진 멍, 걷기 힘들고 발목이 흔들림, 회복 6~12주 이상. 3단계도 끊어진 사이를 새 조직이 메우며 이어져, 대부분 수술 없이 회복됩니다" width="743" height="1163" loading="lazy"><figcaption>발목염좌 단계별 특징과 회복 기간</figcaption></figure>
    <p class="note">※ 통증과 일상생활이 좋아지는 일반적인 기간이며, 사람마다 차이가 있습니다. 인대가 충분히 단단해져 운동에 복귀하기까지는 더 걸릴 수 있습니다.</p>
    <h3 class="sub-h">1단계(경도) · 미세 파열</h3>
    <p>인대 섬유 일부가 미세하게 끊어진 상태입니다. 붓기와 누르는 통증이 가볍고, 조금 절뚝여도 걸을 수 있습니다. 보통 <b>1~3주</b>면 좋아집니다.</p>
    <h3 class="sub-h">2단계(중등도) · 부분 파열</h3>
    <p>인대가 눈에 띄게 일부 찢어진 상태입니다. 붓기와 멍이 뚜렷하고, 디디면 아프며, 발목이 약간 헐거워집니다. 보통 <b>3~6주</b>가 걸립니다.</p>
    <h3 class="sub-h">3단계(중증) · 완전 파열</h3>
    <p>인대가 완전히 끊어진 상태입니다. 심하게 붓고 멍이 넓게 퍼지며, 걷기 힘들고 발목이 흔들립니다. <b>6~12주 이상</b> 걸립니다.</p>
    <p>3단계라고 모두 수술하는 것은 아닙니다. 끊어진 인대 사이를 새 조직이 메우며 다시 이어지기 때문에, 대부분 수술 없이 회복됩니다.</p>
    <p>참고로 다친 당일에는 붓기와 통증 때문에 몇 단계인지 정확히 가리기 어렵습니다. 붓기가 조금 빠진 4~5일 뒤에 다시 진찰하면 손상 정도를 더 정확히 알 수 있습니다.<sup>1</sup> 첫날 가벼워 보였더라도 며칠 뒤 한 번 더 살펴보시기 바랍니다.</p>

    <h2 id="s3">인대만 다쳤을까요? 뼈부터 확인합니다</h2>
    <p>발목을 삐었을 때 가장 먼저 가려야 할 것은 뼈가 다쳤는지입니다. 인대만 다친 줄 알았는데 뼈에 금이 가 있는 경우가 있기 때문입니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">이럴 때는 엑스레이를 찍어야 합니다</p>
      <ul class="checks">
        <li>{ic("check")}<span>바깥 복사뼈나 안쪽 복사뼈의 끝, 또는 그 위 6cm 정도까지의 뒤쪽 가장자리를 눌렀을 때 뼈가 아플 때</span></li>
        <li>{ic("check")}<span>발등 바깥쪽, 새끼발가락으로 이어지는 뼈(5번째 발허리뼈)의 뿌리를 눌렀을 때 아플 때</span></li>
        <li>{ic("check")}<span>발 안쪽 가운데 튀어나온 뼈(발배뼈)를 눌렀을 때 아플 때</span></li>
        <li>{ic("check")}<span>다친 직후와 진찰받을 때 모두, 체중을 실어 네 걸음을 걷지 못할 때 (절뚝이더라도 네 걸음을 걸으면 해당하지 않습니다)</span></li>
      </ul>
      <p>응급실에서 쓰는 '오타와 발목 규칙'입니다. 여기에 하나도 해당하지 않으면 골절일 가능성이 아주 낮다고 알려져 있습니다.<sup>2</sup></p>
    </div>
    <h3 class="sub-h">멀쩡해 보여도 실금이 가 있는 경우가 간혹 있습니다</h3>
    <p>진료실에서 보면 걷기도 하고 크게 붓지도 않았는데, 사진을 찍어 보니 뼈에 가는 금이 가 있는 분이 간혹 계십니다. 특히 두 경우는 기준에 딱 맞지 않더라도 사진을 찍어 보시길 권합니다.</p>
    <ul class="dl">
      <li><b>어르신일 때</b> 뼈가 약해져 있어, 크게 접질리지 않았는데도 금이 가는 경우가 있습니다.</li>
      <li><b>발등 바깥쪽(4·5번째 발허리뼈 부위)이 붓고 아플 때</b> 발목을 접질릴 때 이 부위 뼈가 함께 다치기 쉽습니다.</li>
    </ul>
    <h3 class="sub-h">발목 삘 때 함께 다치기 쉬운 5번째 발허리뼈</h3>
    <p>발이 안쪽으로 꺾일 때 이 뼈에는 두 가지 골절이 잘 생깁니다.</p>
    <ul class="dl">
      <li><b>뿌리가 떨어지는 골절</b> 뼈 끝에 붙은 힘줄이 세게 당겨지면서 뼈 조각을 떼어 냅니다. 발이 안쪽으로 세게 꺾일 때 잘 생깁니다.</li>
      <li><b>가느다란 실금</b> 뿌리에서 조금 아래쪽에 머리카락처럼 가는 금이 갑니다. 이 자리는 피가 잘 돌지 않아 더디게 붙는 곳이라, 일찍 찾아서 제대로 고정하는 것이 중요합니다.<sup>3</sup></li>
    </ul>
    <figure class="tall"><img src="images/column-14-fracture.jpg" alt="발목 삘 때 함께 오기 쉬운 골절. 발등 바깥쪽 5번째 발허리뼈 엑스레이 사진 두 장. ① 뿌리가 떨어진 골절: 발목을 접질릴 때 힘줄이 뼈 끝을 잡아당겨 떼어 냅니다. ② 가느다란 실금: 뿌리 바로 아래 생긴 가는 금으로, 더디게 붙어 조기 발견이 중요합니다. 빨간 화살표가 골절 부위입니다" width="743" height="963" loading="lazy"><figcaption>5번째 발허리뼈의 뿌리 골절(①)과 실금(②)<br>사진 출처: ① James Heilman, MD ② Hellerhoff, Wikimedia Commons(CC BY-SA 4.0). 일부를 잘라 확대했고 ②의 화살표는 추가함</figcaption></figure>
    <p>이 부위 골절은 발목 사진만으로는 놓치기 쉬워,<sup>4</sup> 발등 바깥쪽이 아프면 발목 사진과 함께 발 사진도 찍는 것이 좋습니다.</p>
    <p>또 아주 가는 금은 다친 직후 사진에는 잘 보이지 않다가 시간이 지나 드러나기도 합니다.<sup>5</sup> 처음 사진이 괜찮았는데 뼈를 누르는 통증이 계속된다면 다시 진찰받고, 필요하면 재촬영이나 CT·MRI 같은 추가 검사를 받으셔야 합니다.</p>
    <p>골절이 있으면 치료 방향이 달라집니다. 이때는 정형외과에서 뼈에 맞는 고정 치료를 먼저 받으셔야 합니다.</p>
    <p class="key alert"><b>이럴 때는 바로 응급 진료를 받으세요</b><br>발목이 눈에 띄게 휘었거나, 발이 차갑고 창백해지거나, 발가락 감각이 둔해졌다면 기다리지 말고 바로 응급 진료를 받으세요.</p>

    <h2 id="s4">처음 일주일, 어떻게 관리할까요?</h2>
    <p>환자분들이 가장 많이 물으시는 세 가지를 정리했습니다.</p>
    <h3 class="sub-h">깁스를 해야 하나요?</h3>
    <p>발목 삔 분께 제가 가장 먼저 드리는 말은 "인대가 붙을 시간을 주세요"입니다. 끊어진 섬유가 다시 이어지려면 그사이 자꾸 당기지 않아야 하기 때문입니다.</p>
    <p>심하게 붓고 발을 디디기 힘들 정도라면 처음 열흘 이내로 깁스나 단단한 보조기로 짧게 고정하는 것이 좋습니다. 심한 발목염좌 환자들을 비교한 영국 연구에서도 열흘간 무릎 아래 깁스를 한 쪽이 압박붕대만 감은 쪽보다 초기 회복이 빨랐습니다.<sup>6</sup></p>
    <p>그렇다고 오랫동안 꽁꽁 묶어 둘 필요는 없습니다. 붓기가 빠지고 디딜 만해지면 끈이나 지지대가 있는 발목 보조기로 바꿔 차고, 아프지 않은 범위에서 조금씩 걸으시면 됩니다. 최근 진료지침도 짧게 고정한 뒤에는 보조기를 차고 운동을 함께 하는 쪽을 권합니다.<sup>1</sup></p>
    <p>"고정하라더니 걸으라고요?" 싶으실 수 있는데, 핵심은 같습니다. <b>인대가 아물 때까지 아끼되, 아프지 않은 만큼은 움직여야 발목이 굳지 않습니다.</b></p>
    <h3 class="sub-h">천으로 된 압박 보호대는요?</h3>
    <p>양말처럼 신는 천 보호대나 압박붕대는 붓기를 잡는 데 도움이 됩니다. 가벼운 1단계라면 이것으로 충분할 때가 많습니다.</p>
    <p>하지만 발목이 꺾이는 것을 막아 줄 만큼 단단하지는 않습니다. 앞서 소개한 연구에서도 압박붕대만으로는 깁스만큼 회복을 앞당기지 못했습니다.<sup>6</sup> 2단계 이상이라면 천 보호대보다 지지대가 있는 보조기를 권합니다.</p>
    <h3 class="sub-h">얼음찜질은 언제까지 하나요?</h3>
    <p>다친 직후부터 2~3일, 발목이 붓고 열감이 있는 동안 하시면 됩니다. 얼음주머니를 얇은 수건으로 감싸 한 번에 15~20분, 하루 여러 차례 대 주세요. 얼음을 맨살에 오래 대면 동상이 생길 수 있습니다.</p>
    <p>솔직히 말씀드리면, 얼음찜질만으로 회복이 크게 빨라진다는 근거는 아직 부족합니다.<sup>7</sup> 얼음보다 중요한 것은 다친 발을 심장보다 높이 올려 두고, 그사이 무리하지 않는 것입니다. 붓기와 열감이 가라앉은 뒤에는 따뜻한 찜질로 바꾸셔도 좋습니다.</p>

    <h2 id="s5">침 치료는 어떤 도움을 주나요?</h2>
    <h3 class="sub-h">치료를 받아야만 낫는 건 아닙니다</h3>
    <p>발목 삔 환자분들께 늘 드리는 말씀이 있습니다.</p>
    <p class="quote">"조급해하지 마세요. 발목 인대는 치료를 받아야만 낫는 게 아니라 스스로 아뭅니다. 무리만 하지 않으시면 됩니다."</p>
    <p>발목염좌의 가장 좋은 치료는 인대가 아물 때까지 아끼고 기다려 주는 것이라고 저는 생각합니다. 우리 몸은 다친 곳을 스스로 메우고 다시 엮는 힘을 가지고 있으니까요.</p>
    <h3 class="sub-h">그럼 침은 왜 맞을까요?</h3>
    <p>그 아무는 과정을 돕기 위해서입니다. 같은 시간을 기다리더라도 조금 더 빨리, 조금 더 단단하게 아물도록 거드는 것이죠. 진료실에서는 다친 인대 주변에 침을 놓고, 필요하면 전침을 더합니다.</p>
    <p>연구도 이를 뒷받침합니다. 인대와 같은 콜라겐 조직인 아킬레스 힘줄을 다치게 한 쥐에게 전침을 놓았더니, 상처를 메우는 세포와 성장인자가 늘고 열흘 뒤 힘줄이 더 튼튼하게 붙었습니다.<sup>8</sup> 침을 맞은 쪽에서 새로 생긴 콜라겐 섬유가 더 굵고 가지런하게 자리 잡았다는 연구도 있습니다.<sup>9</sup></p>
    <p>사람을 대상으로 한 연구에서도 도움이 된다는 결과가 나와 있습니다. 발목염좌 임상시험을 모아 분석해 보니, 침을 맞은 쪽이 맞지 않은 쪽보다 증상이 더 좋아졌고 일상으로 돌아가는 것도 빨랐습니다.<sup>10</sup> 얼음찜질·압박·다리 올리기 같은 기본 관리에 침을 더했을 때 통증이 더 줄었다는 분석도 있습니다.<sup>11</sup></p>
    <p>물론 아직은 규모가 작은 연구가 많아, 확실한 결론을 내리기엔 이르다는 평가도 함께 있습니다.<sup>12</sup> 그래서 저는 침을 '발목을 낫게 하는 치료'라고 말씀드리지 않습니다. <b>몸이 스스로 아무는 길을 조금 더 순탄하게 닦아 주는 치료</b>라고 말씀드립니다.</p>

    <h2 id="s6">같은 1단계인데, 누구는 빨리 낫고 누구는 오래 갑니다</h2>
    <p>1단계 염좌는 1~2주 만에 훌훌 털고 일어나는 분이 많습니다. 그런데 같은 1단계라도 한 달, 길게는 몇 달씩 시큰거린다는 분도 계십니다.</p>
    <p>연구를 봐도 통증은 처음 2주 동안 빠르게 줄지만, 1년이 지나도 통증이나 발목이 헐거운 느낌이 남는 분들이 적지 않습니다.<sup>13</sup> 제가 지켜본 바로는 그 차이를 만드는 것이 대개 두 가지입니다.</p>
    <h3 class="sub-h">① 얼마나 아끼느냐</h3>
    <p>아프면 쉬고, 걸을 때 보조기를 차고, 계단이나 비탈길을 피하며 아끼는 분은 빨리 낫습니다. 반대로 일 때문에, 혹은 "이 정도는 괜찮겠지" 하며 계속 무리하는 분은 오래 갑니다. 아물려던 섬유가 다시 찢어지기를 되풀이하기 때문입니다.</p>
    <p>쉬기 어려운 사정이 있으시다면, 보조기나 테이핑으로 발목을 단단히 잡아 주는 것만으로도 한결 낫습니다.</p>
    <h3 class="sub-h">② 전에 몇 번이나 삐었느냐</h3>
    <p>여러 번 삐었던 발목은 1단계라도 오래 갑니다. 찢어지고 아물기를 거듭한 인대는 처음처럼 팽팽하게 붙지 못하고 조금 느슨하게 아물기 쉽습니다. 느슨한 인대는 발목을 잘 붙잡지 못하니 또 삐고, 그래서 더 오래 아픕니다.</p>
    <p class="note">※ 한 가지 더, 가볍게 삔 줄 알았는데 통증이 유난히 오래간다면, 처음에 드러나지 않은 다른 손상(작은 골절, 연골 손상 등)이 있는지 다시 살펴봐야 합니다.</p>
    <div class="qbox qgreen">
      <p class="qbox-h">다시 삐지 않으려면, 나은 뒤가 더 중요합니다</p>
      <p>통증이 없어졌다고 인대가 다 아문 것은 아닙니다. 발목이 꺾이려 할 때 재빨리 바로잡는 균형 감각도 다치면서 함께 무뎌져 있습니다.</p>
      <p>붓기와 통증이 가라앉으면 <b>양치질할 때 다친 발로 한 발 서기를 30초씩</b> 해 보세요. 균형 훈련과 보조기 착용이 다시 삐는 것을 줄여 준다는 근거는 꽤 탄탄합니다.<sup>14</sup> 운동을 다시 시작하는 첫 몇 달은 보조기나 테이핑을 하시는 것도 좋습니다.</p>
      <p>석 달 넘게 재활을 해도 발목이 자꾸 꺾이고 헐겁다면 만성 발목 불안정증일 수 있습니다. 이때는 정형외과에서 수술이 필요한지 상담을 받아 보셔야 합니다.</p>
    </div>

    <h2 id="s7">오늘 꼭 기억하실 3가지</h2>
    <ol class="steps">
      <li><b>발목을 삐었다는 것은 인대가 찢어졌다는 뜻입니다.</b><br>끊어진 밧줄이 다시 엮이려면 시간이 필요합니다.</li>
      <li><b>괜찮아 보여도 뼈를 확인하세요.</b><br>어르신이거나 발등 바깥쪽이 붓고 아프다면 꼭 엑스레이를 찍어 보세요.</li>
      <li><b>아끼는 만큼 빨리 낫습니다.</b><br>침은 아무는 과정을 돕는 것이고, 낫게 하는 주인공은 인대에게 내어 주는 시간입니다.</li>
    </ol>
    <p>발목은 하루에도 수천 번 몸무게를 받아 내는 경첩입니다.</p>
    <p class="key">오늘 저녁에는 <b>다친 발을 베개 두 개 위에 올려 두고</b> 푹 쉬어 보세요.<br>그 하룻밤이 인대에게는 가장 큰 도움이 됩니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Vuurberg G, Hoorntje A, Wink LM, et al. Diagnosis, treatment and prevention of ankle sprains: update of an evidence-based clinical guideline. <i>Br J Sports Med</i>. 2018;52(15):956. <a href="https://doi.org/10.1136/bjsports-2017-098106" target="_blank" rel="noopener">doi.org/10.1136/bjsports-2017-098106</a></li>
        <li>Bachmann LM, Kolb E, Koller MT, et al. Accuracy of Ottawa ankle rules to exclude fractures of the ankle and mid-foot: systematic review. <i>BMJ</i>. 2003;326(7386):417. <a href="https://doi.org/10.1136/bmj.326.7386.417" target="_blank" rel="noopener">doi.org/10.1136/bmj.326.7386.417</a></li>
        <li>Strayer SM, Reece SG, Petrizzi MJ. Fractures of the Proximal Fifth Metatarsal. <i>Am Fam Physician</i>. 1999;59(9):2516–2522. <a href="https://www.aafp.org/afp/1999/0501/p2576" target="_blank" rel="noopener">aafp.org/afp/1999/0501/p2576</a></li>
        <li>Radiopaedia. Base of 5th metatarsal fracture (ankle radiograph). <a href="https://radiopaedia.org/cases/base-of-5th-metatarsal-fracture-ankle-radiograph" target="_blank" rel="noopener">radiopaedia.org</a></li>
        <li>MSD Manual Consumer Version. Metatarsal Fractures. <a href="https://www.msdmanuals.com/home/injuries-and-poisoning/fractures/metatarsal-fractures" target="_blank" rel="noopener">msdmanuals.com</a></li>
        <li>Lamb SE, Marsh JL, Hutton JL, et al. Mechanical supports for acute, severe ankle sprain: a pragmatic, multicentre, randomised controlled trial. <i>Lancet</i>. 2009;373(9663):575–581. <a href="https://doi.org/10.1016/S0140-6736(09)60206-3" target="_blank" rel="noopener">doi.org/10.1016/S0140-6736(09)60206-3</a></li>
        <li>Bleakley C, McDonough S, MacAuley D. The use of ice in the treatment of acute soft-tissue injury: a systematic review of randomized controlled trials. <i>Am J Sports Med</i>. 2004;32(1):251–261. <a href="https://doi.org/10.1177/0363546503260757" target="_blank" rel="noopener">doi.org/10.1177/0363546503260757</a></li>
        <li>Inoue M, Nakajima M, Oi Y, et al. The effect of electroacupuncture on tendon repair in a rat Achilles tendon rupture model. <i>Acupunct Med</i>. 2015;33(1):58–64. <a href="https://doi.org/10.1136/acupmed-2014-010611" target="_blank" rel="noopener">doi.org/10.1136/acupmed-2014-010611</a></li>
        <li>de Almeida MS, de Freitas KM, Oliveira LP, et al. Acupuncture increases the diameter and reorganisation of collagen fibrils during rat tendon healing. <i>Acupunct Med</i>. 2015;33(1):51–57. <a href="https://doi.org/10.1136/acupmed-2014-010548" target="_blank" rel="noopener">doi.org/10.1136/acupmed-2014-010548</a></li>
        <li>Park J, Hahn S, Park JY, et al. Acupuncture for ankle sprain: systematic review and meta-analysis. <i>BMC Complement Altern Med</i>. 2013;13:55. <a href="https://doi.org/10.1186/1472-6882-13-55" target="_blank" rel="noopener">doi.org/10.1186/1472-6882-13-55</a></li>
        <li>Liu AF, Gong SW, Chen JX, Zhai JB. Efficacy and safety of acupuncture therapy for patients with acute ankle sprain: a systematic review and meta-analysis of randomized controlled trials. <i>Evid Based Complement Alternat Med</i>. 2020;2020:9109531. <a href="https://doi.org/10.1155/2020/9109531" target="_blank" rel="noopener">doi.org/10.1155/2020/9109531</a></li>
        <li>Kim TH, Lee MS, Kim KH, et al. Acupuncture for treating acute ankle sprains in adults. <i>Cochrane Database Syst Rev</i>. 2014;(6):CD009065. <a href="https://doi.org/10.1002/14651858.CD009065.pub2" target="_blank" rel="noopener">doi.org/10.1002/14651858.CD009065.pub2</a></li>
        <li>van Rijn RM, van Os AG, Bernsen RM, et al. What is the clinical course of acute ankle sprains? A systematic literature review. <i>Am J Med</i>. 2008;121(4):324–331. <a href="https://doi.org/10.1016/j.amjmed.2007.11.018" target="_blank" rel="noopener">doi.org/10.1016/j.amjmed.2007.11.018</a></li>
        <li>Doherty C, Bleakley C, Delahunt E, Holden S. Treatment and prevention of acute and recurrent ankle sprain: an overview of systematic reviews with meta-analysis. <i>Br J Sports Med</i>. 2017;51(2):113–125. <a href="https://doi.org/10.1136/bjsports-2016-096178" target="_blank" rel="noopener">doi.org/10.1136/bjsports-2016-096178</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224507088159" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-13.html">칼럼 · 테니스엘보, 왜 자꾸 도질까요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL15_URL = 'https://jgkorea8275.co.kr/column-15.html'
COL15_TITLE = "검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요"
COL15_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요", "datePublished": "2026-12-09", "image": ["https://jgkorea8275.co.kr/images/column-15-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-15.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL15_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?", "item": "https://jgkorea8275.co.kr/column-15.html"}]}

def column15():
    title = COL15_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "수족냉증 1부. 젊은 분들의 손발 냉증은 대부분 손발 혈관이 추위와 긴장에 예민하게 반응하는 체질입니다. 젊은 여성과 남성의 냉증 차이, 병원 진료가 필요한 신호, 냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관을 정리했습니다."
    toc = [('s1', '손발이 찬 것도 병인가요?'), ('s2', '젊은 사람이 왜 손발이 찰까요?'), ('s3', '그래도 한 번은 확인해 볼 신호'),
           ('s4', '내 냉증은 어떤 유형일까요?'), ('s5', '치료는 어떻게 하나요?'), ('s6', '오늘부터 해 볼 작은 습관'), ('s7', '오늘 꼭 기억하실 3가지')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL15_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL15_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-15-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-15-hero.jpg">
<meta property="article:published_time" content="2026-12-09">
<script type="application/ld+json">{json.dumps(COL15_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL15_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 수족냉증 1부</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-09">2026.12.09</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('젊은 분들의 손발이 찬 이유')}
      {chk('병원 진료를 받아 봐야 하는 신호')}
      {chk('냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-15-hero.jpg" alt="수족냉증 1편 · 젊은 층. “원장님, 저는 왜 이렇게 손발이 찰까요?” 검사는 괜찮다는데, 손발은 왜 찰까요? — 수족냉증(手足冷症), 참지 않아도 됩니다. 몸통은 열을 지키고, 손발은 차가워집니다. 몸이 손발 혈관을 조이기 때문입니다" width="743" height="743"></figure>

    <p>진료실에서 맥을 짚으려고 손목을 잡으면, 깜짝 놀라며 먼저 사과부터 하시는 분들이 있습니다.</p>
    <p class="lead-quote">"아이고, 손이 너무 차죠? 죄송해요."</p>
    <p>대개 20~30대 젊은 분들입니다. 허리나 어깨가 아파서 오셨다가, 진료를 마칠 즈음 조심스럽게 한마디를 보태십니다. "원장님, 그런데 저는 왜 이렇게 손발이 찰까요?"</p>
    <p>손발이 차서 유독 서럽거나 불편했던 순간들을 들어 보면 다들 비슷합니다.</p>
    <ul class="dl">
      <li>악수를 하거나 연인의 손을 잡았다가 "손이 왜 이렇게 차?"라는 말을 들을 때</li>
      <li>남들은 선선하다는 봄가을에도 혼자 장갑과 두꺼운 양말을 챙겨야 할 때</li>
      <li>찬물로 설거지를 하거나 냉장고에서 음료를 꺼낼 때마다 손이 시리다 못해 아플 때</li>
      <li>에어컨 바람이 도는 사무실에서 손끝이 시려 키보드 치기가 불편할 때</li>
      <li>발이 시려서 잠들기 어렵고, 한여름에도 양말을 신어야 겨우 잠이 들 때</li>
    </ul>
    <p>이렇게 불편한데도 병원에서는 피검사를 해 봐도 다 정상이라는 말을 들었다는 분들이 많습니다. 그러다 보니 '내가 유난인가?', '그냥 참고 살아야 하나?' 하며 넘기게 되죠.</p>
    <p class="key">먼저 안심부터 시켜 드리겠습니다. <b>젊은 분들의 손발 냉증은 대부분 큰 병이 아닙니다.</b><br>하지만 병이 아니라고 해서 참고 살아야 하는 것도 아닙니다.</p>
    <p>오늘은 젊은 분들이 손발이 찬 이유와, 그래도 한 번은 확인해 볼 신호, 그리고 냉증을 다스리는 방법까지 차근차근 풀어 보겠습니다.</p>

    <h2 id="s1">손발이 찬 것도 병인가요?</h2>
    <p>남들은 춥지 않다고 느끼는 곳에서 유독 손발이 시리고 차가운 상태를 <b>수족냉증</b>이라고 합니다. 우리나라 사람에게 생각보다 훨씬 흔하고, 남성보다 여성에게, 체중이 적게 나가는 분에게 더 많습니다.<sup>1</sup></p>
    <p>냉증이 생기는 이유를 이해하려면, 우리 몸이 체온을 지키는 방식부터 아셔야 합니다.</p>
    <p>추운 겨울, 집 안 난방을 떠올려 보세요. 보일러가 약하면 식구들이 모이는 거실부터 데우고, 잘 쓰지 않는 베란다 쪽 문은 닫아 두게 됩니다.</p>
    <p>우리 몸도 똑같습니다. 춥거나 긴장하면 심장, 뇌, 내장이 있는 몸통의 온도를 먼저 지키려고 손발 쪽 혈관을 조여 피를 덜 보냅니다. <b>이건 고장이 아니라 몸을 지키는 정상 반응입니다.</b></p>
    <p>다만 이 반응이 남보다 빨리, 그리고 오래 일어나는 사람이 있습니다. 같은 방에 있어도 혼자만 손발이 시린 분들이 바로 이런 경우입니다.</p>
    <figure class="tall"><img src="images/column-15-vessels.jpg" alt="우리 몸의 난방 원리 — 몸은 거실부터 데웁니다. 추운 날 우리 집 난방은 거실을 먼저 데우고 베란다는 문을 닫아 둡니다. 우리 몸도 똑같습니다. 몸통은 거실처럼 심장과 뇌, 내장의 온도를 먼저 지키고, 손발은 베란다처럼 혈관을 조여 피를 덜 보냅니다" width="743" height="956" loading="lazy"><figcaption>몸은 춥거나 긴장하면 몸통의 열을 지키려고 손발 혈관부터 조입니다</figcaption></figure>
    <p>이런 체질은 부모님을 닮는 경우도 많습니다. 쌍둥이를 조사한 연구에서도 손발이 차다고 느끼는 성향은 유전의 영향을 크게 받는 것으로 나타났습니다.<sup>2</sup> "엄마도 평생 손이 찼어요"라고 말씀하시는 분이 많은 것도 이 때문입니다.</p>
    <p class="key">한마디로, 젊은 분들의 수족냉증은<br><b>병이라기보다 손발 혈관이 추위와 긴장에 예민하게 반응하는 체질에 가깝습니다.</b></p>
    <p>그런데 재미있는 점이 하나 있습니다. 손발이 차다고 하시는 분의 손을 만져 보면, 생각보다 따뜻한 경우도 있습니다. 실제 손발 온도와 내가 느끼는 차가움이 늘 같지는 않기 때문인데요. 이 이야기는 어르신 편에서 조금 더 자세히 풀어 보겠습니다.</p>

    <h2 id="s2">젊은 사람이 왜 손발이 찰까요?</h2>
    <p>진료실에서 보면 젊은 여성과 젊은 남성은 냉증의 모습이 조금 다릅니다.</p>
    <h3 class="sub-h">젊은 여성 — 열을 만드는 힘이 부족한 경우가 많습니다</h3>
    <p>우리 몸에서 열을 만드는 대표적인 곳이 근육입니다. 여성은 남성보다 근육량이 적어서, 그만큼 스스로 데우는 힘이 약합니다.<sup>3</sup></p>
    <p>여기에 마른 체형이거나, 다이어트로 끼니를 줄이고 있다면 몸이 쓸 연료부터 모자랍니다. 아침을 거르고 커피 한 잔으로 오전을 버티는 분일수록 손발이 차다고 하시는 경우가 많습니다.</p>
    <p>여성호르몬도 영향을 줍니다. 에스트로겐은 추위에 손발 혈관이 조이는 반응을 더 강하게 만드는 것으로 알려져 있습니다.<sup>4</sup> 진료실에서도 생리 전후로 냉증이 심해진다고 말씀하시는 분이 많습니다.</p>
    <h3 class="sub-h">젊은 남성 — 긴장과 손땀이 함께 오는 경우가 많습니다</h3>
    <p>젊은 남성 냉증 환자분들은 손이 차면서 축축하다고 많이 말씀하십니다. 긴장하면 교감신경이 흥분해서 손바닥에 땀이 나고, 동시에 손끝 혈관은 조입니다. 여기에 땀이 마르면서 열을 빼앗아 가니 손은 더 차가워지죠.</p>
    <p>시험, 면접, 발표처럼 긴장되는 일이 많은 시기에 냉증이 심해지는 것도 그래서입니다.</p>
    <p>흡연도 손발 혈관을 조이게 합니다. 손끝 혈관이 추위에 과하게 오그라드는 레이노 현상도 담배를 피우는 사람에게 더 많습니다.<sup>5</sup></p>

    <h2 id="s3">그래도 한 번은 확인해 볼 신호</h2>
    <p>젊은 분들의 냉증은 대부분 체질이지만, 다른 병이 숨어 있는 경우도 드물게 있습니다. 아래 중 해당하는 것이 있다면 먼저 확인을 받아 보시길 권합니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">이럴 때는 병원 진료를 받아 보세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>찬물에 손을 넣거나 추운 곳에 나가면 손가락이 하얗게 또는 파랗게 질렸다가, 따뜻해지면서 다시 붉어질 때 (레이노 현상)</span></li>
        <li>{ic("check")}<span>손끝에 상처가 잘 낫지 않거나, 손가락 피부가 두꺼워지고 뻣뻣해질 때</span></li>
        <li>{ic("check")}<span>생리량이 많고 자주 어지럽거나 숨이 찰 때 (빈혈)</span></li>
        <li>{ic("check")}<span>추위를 유난히 많이 타면서 쉽게 피곤하고, 체중이 늘고 변비가 생겼을 때 (갑상선 기능 저하)</span></li>
        <li>{ic("check")}<span>한쪽 손이나 한쪽 발만 유독 차갑고 저리거나 아플 때</span></li>
        <li>{ic("check")}<span>최근 체중이 눈에 띄게 줄었거나, 식사를 제대로 하지 못하고 있을 때</span></li>
      </ul>
    </div>
    <p>냉증이 있는 분들에게 빈혈이나 저혈압, 생리통이 더 흔하다는 조사도 있습니다.<sup>6</sup> 그래서 저는 냉증으로 오신 분께 생리 양상과 어지럼증, 평소 식사를 꼭 여쭙습니다.</p>
    <p class="note">※ 손가락 색이 변하는 레이노 현상은 젊은 여성에게 흔하고 대부분 가볍지만, 손끝 상처나 피부 변화가 함께 있다면 류마티스내과 진료를 받아 보셔야 합니다.</p>

    <h2 id="s4">내 냉증은 어떤 유형일까요?</h2>
    <p>같은 손발 냉증이라도 몸 상태에 따라 모습이 다릅니다. 진료실에서는 크게 네 가지로 나누어 보고, 유형에 맞게 치료 방향을 잡습니다.</p>
    <h3 class="sub-h">① 손발 끝만 찬 유형</h3>
    <p>몸통은 따뜻한데 손발 끝만 찹니다. 긴장하면 심해지고, 움직이면 금세 풀립니다. 손발에 땀이 많은 분이 흔하고, 젊은 남성에게 특히 많습니다.</p>
    <h3 class="sub-h">② 기운과 혈이 부족한 유형</h3>
    <p>얼굴이 창백하고 쉽게 지치며, 자주 어지럽습니다. 생리 양이 적거나 생리 뒤에 더 힘든 분이 많습니다. 마른 젊은 여성에게 흔한 유형입니다.</p>
    <h3 class="sub-h">③ 위는 덥고 아래는 찬 유형</h3>
    <p>얼굴은 화끈 달아오르는데 손발과 아랫배는 찹니다. 스트레스를 받으면 심해지고, 생리가 불규칙한 경우가 많습니다.</p>
    <h3 class="sub-h">④ 속이 찬 유형 (숨은 냉증)</h3>
    <p>손발보다 배가 차고, 찬 음식을 먹으면 탈이 납니다. 소화가 잘 안 되고 변이 묽은 편입니다. 손발은 생각보다 덜 차서 본인은 냉증인 줄 모르는 경우도 많습니다.</p>
    <figure class="tall"><img src="images/column-15-types.jpg" alt="한눈에 보는 수족냉증 유형 — 내 냉증은 어떤 유형일까? 유형 1 손발 끝만 찬 유형: 몸통은 따뜻한데 손발 끝만 찹니다, 긴장하면 심해지고 움직이면 풀립니다, 손발에 땀이 많은 분이 흔합니다. 유형 2 기운과 혈이 부족한 유형: 얼굴이 창백하고 쉽게 지칩니다, 자주 어지럽고 생리 양이 적은 편입니다, 마른 젊은 여성에게 흔합니다. 유형 3 위는 덥고 아래는 찬 유형: 얼굴은 달아오르는데 손발과 아랫배는 찹니다, 스트레스를 받으면 심해집니다, 생리가 불규칙한 경우가 많습니다. 유형 4 속이 찬 유형(숨은 냉증): 손발보다 배가 차고 찬 음식에 탈이 납니다, 소화가 잘 안 되고 변이 묽은 편입니다, 냉증인 줄 모르는 경우도 많습니다" width="743" height="1161" loading="lazy"><figcaption>한눈에 보는 수족냉증의 네 가지 유형</figcaption></figure>
    <p class="note">※ 유형은 스스로 몸을 살펴보는 참고용이며 진단이 아닙니다. 두세 가지 유형이 섞여 있는 분도 많아, 정확한 판단은 진찰을 받아 보셔야 합니다.</p>

    <h2 id="s5">치료는 어떻게 하나요?</h2>
    <p>"검사해서 이상이 없다"는 말은 큰 병이 없다는 뜻이지, 불편함을 참으라는 뜻이 아닙니다. 냉증 때문에 잠을 설치고, 일에 집중하기 어렵다면 충분히 치료를 받을 이유가 됩니다. 냉증이 있는 사람은 몸과 마음의 삶의 질이 함께 떨어진다는 조사도 있습니다.<sup>1</sup></p>
    <h3 class="sub-h">침</h3>
    <p>손발 혈관을 과하게 조이게 만드는 긴장을 풀고, 막힌 기운이 손발 끝까지 돌도록 돕습니다. 냉증이 있는 여성을 대상으로 한 국내 연구에서도 침 치료를 받은 쪽이 치료를 받지 않은 쪽보다 손발 냉감이 줄고 삶의 질이 나아졌습니다.<sup>7</sup></p>
    <h3 class="sub-h">왕뜸</h3>
    <p>아랫배에 큼직한 뜸을 올려 몸의 중심을 깊숙이 데워 줍니다. 몸통에 열이 충분히 차야 몸이 안심하고 손발 쪽으로도 피를 넉넉히 보내기 때문입니다. 속이 찬 유형이나 기운이 부족한 유형에 주로 씁니다.</p>
    <h3 class="sub-h">한약</h3>
    <p>한약은 앞에서 말씀드린 유형에 맞춰 부족한 것은 채우고 막힌 것은 풀어 주는 방식으로 처방합니다. 한약이 냉증을 줄인다는 연구도 꾸준히 나오고 있고요. 다만 아직은 연구의 질이 충분하지 않아, 더 탄탄한 연구가 필요하다는 것이 학계의 평가입니다.<sup>8</sup></p>
    <p>솔직한 말씀을 하나 드리면, 저는 냉증에 한약을 먼저 권하는 편은 아닙니다.</p>
    <p>냉증은 타고난 체질이 바탕에 깔려 있습니다. 그래서 몇 달 먹으면 끝난다고 약속드리기 어렵고, 꾸준히 오래 다스려야 하는 경우가 많습니다. 시간도 비용도 적지 않게 드는 일이라, 환자분께 부담부터 드리고 싶지 않습니다.</p>
    <p>이런 이유로 진료실에서는 침과 왕뜸, 생활 습관을 먼저 챙기고, 충분히 말씀을 나눈 뒤 원하시는 분께 한약을 처방해 드리고 있습니다. 한약 치료는 어느 쪽이 옳다기보다, 내 몸 상태와 생활에 맞춰 선택하시면 됩니다.</p>
    <p class="key">치료와 함께 꼭 말씀드리는 것이 있습니다. <b>냉증은 체질이라 치료만으로 끝나지 않습니다.</b><br>몸이 스스로 열을 만드는 힘을 길러야 오래 갑니다.</p>

    <h2 id="s6">오늘부터 해 볼 작은 습관</h2>
    <p>오늘은 제가 냉증 환자분들께 늘 하는 단골 잔소리를 몇 가지만 추려 보겠습니다.</p>
    <h3 class="sub-h">하체 근육을 키우세요</h3>
    <p>근육이 곧 우리 몸의 보일러입니다.<sup>3</sup> 큰 근육이 모여 있는 허벅지와 엉덩이를 쓰는 운동이 가장 효율적입니다. 엘리베이터 대신 계단을 오르고, 양치하는 동안 가볍게 스쿼트를 해 보세요.</p>
    <h3 class="sub-h">끼니를 거르지 마세요</h3>
    <p>음식을 먹으면 소화하는 과정에서 열이 납니다. 특히 아침 한 끼가 오전 내내 손발을 덥혀 줍니다. 다이어트 중이라도 끼니를 건너뛰기보다 양을 조금씩 줄이는 편이 낫습니다.</p>
    <h3 class="sub-h">목, 손목, 발목을 감싸세요</h3>
    <p>'목' 자가 들어가는 곳은 피부 가까이 혈관이 지나가는 자리입니다. 얇은 목도리, 손목 토시, 발목까지 오는 양말만으로도 체감 온도가 달라집니다.</p>
    <h3 class="sub-h">잠들기 전 족욕을 해 보세요</h3>
    <p>따뜻한 물에 발목까지 10~15분 정도 담그면 몸이 풀리고 잠도 잘 옵니다. 다만 너무 뜨거운 물은 피하시고, 끝난 뒤 물기를 바로 닦아 주세요.</p>
    <h3 class="sub-h">긴장을 푸는 시간을 만드세요</h3>
    <p>손이 차고 땀이 나는 분이라면 긴장을 풀어 주는 것이 곧 손을 데우는 길입니다. 하루 몇 번이라도 어깨에 힘을 빼고 천천히 숨을 내쉬어 보세요. 담배는 줄이거나 끊으시고, 커피도 하루 한두 잔 정도로 줄이시길 권합니다.</p>
    <figure class="tall"><img src="images/column-15-habits.jpg" alt="네 컷 그림. 계단을 걸어 오르는 여성, 아침밥을 챙겨 먹는 모습, 목도리와 손목 토시, 두꺼운 양말로 목·손목·발목을 감싼 모습, 잠들기 전 따뜻한 물에 족욕을 하는 모습" width="743" height="929" loading="lazy"><figcaption>계단 걷기, 아침 식사, 목·손목·발목 감싸기, 잠들기 전 족욕 — 손발을 데우는 작은 습관</figcaption></figure>

    <h2 id="s7">오늘 꼭 기억하실 3가지</h2>
    <ol class="steps">
      <li><b>젊은 분들의 손발 냉증은 대부분 병이 아니라 예민한 체질입니다.</b><br>몸이 체온을 지키려고 손발 혈관을 조이는 반응이 남보다 강할 뿐입니다.</li>
      <li><b>색 변화, 어지럼, 체중 변화가 있다면 한 번은 확인을 받으세요.</b><br>레이노 현상, 빈혈, 갑상선 문제는 따로 치료가 필요합니다.</li>
      <li><b>병이 아니라고 참을 필요는 없습니다.</b><br>유형에 맞는 치료와 근육운동, 식사, 보온 습관을 함께 챙기면 충분히 좋아질 수 있습니다.</li>
    </ol>
    <p>손발이 찬 것은 몸이 게을러서도, 유난을 떨어서도 아닙니다. 몸이 나름대로 열을 아껴 쓰고 있다는 신호입니다.</p>
    <p class="key">오늘 저녁에는 엘리베이터 대신 <b>계단을 한 층만 걸어 올라가 보세요.</b><br>작은 걸음 하나가 몸의 보일러를 다시 켜는 시작이 됩니다.</p>
    <p class="note">어르신들의 손발 냉증은 <a href="column-16.html">수족냉증 2부 「평생 손이 찼는데, 나이 들어서도 괜찮을까요?」</a>에서 이어집니다. 젊은 분들의 손발 냉증과는 조금 다른 점들도 있고, 꼭 살펴봐야 할 점도 있습니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Bae KH, Lee Y, Go HY, Kim SJ, Lee SW. The relationship between cold hypersensitivity in the hands and feet and health-related quality of life in Koreans: a nationwide population survey. <i>Evid Based Complement Alternat Med</i>. 2019;2019:6217036. <a href="https://doi.org/10.1155/2019/6217036" target="_blank" rel="noopener">doi.org/10.1155/2019/6217036</a></li>
        <li>Hur YM, Chae JH, Chung KW, et al. Feeling of cold hands and feet is a highly heritable phenotype. <i>Twin Res Hum Genet</i>. 2012;15(2):166–169. <a href="https://doi.org/10.1375/twin.15.2.166" target="_blank" rel="noopener">doi.org/10.1375/twin.15.2.166</a></li>
        <li>국민건강보험공단 건강iN 매거진. 너의 정체가 뭐니? (수족냉증). <a href="https://www.nhis.or.kr/magazin/128/html/c05.html" target="_blank" rel="noopener">nhis.or.kr</a></li>
        <li>Eid AH, Maiti K, Mitra S, et al. Estrogen increases smooth muscle expression of alpha2C-adrenoceptors and cold-induced constriction of cutaneous arteries. <i>Am J Physiol Heart Circ Physiol</i>. 2007;293(3):H1955–H1961. <a href="https://doi.org/10.1152/ajpheart.00306.2007" target="_blank" rel="noopener">doi.org/10.1152/ajpheart.00306.2007</a></li>
        <li>Garner R, Kumari R, Lanyon P, Doherty M, Zhang W. Prevalence, risk factors and associations of primary Raynaud's phenomenon: systematic review and meta-analysis of observational studies. <i>BMJ Open</i>. 2015;5(3):e006389. <a href="https://doi.org/10.1136/bmjopen-2014-006389" target="_blank" rel="noopener">doi.org/10.1136/bmjopen-2014-006389</a></li>
        <li>Bae KH, Go HY, Park KH, et al. The association between cold hypersensitivity in the hands and feet and chronic disease: results of a multicentre study. <i>BMC Complement Altern Med</i>. 2018;18(1):40. <a href="https://doi.org/10.1186/s12906-018-2082-3" target="_blank" rel="noopener">doi.org/10.1186/s12906-018-2082-3</a></li>
        <li>Kwon NY, Yu JS, Kim DI, Kim HJ, Lee DN. Effectiveness of electroacupuncture and acupuncture in alleviating cold hypersensitivity in the hands and feet: a randomized controlled trial. <i>PLoS One</i>. 2024;19(11):e0313789. <a href="https://doi.org/10.1371/journal.pone.0313789" target="_blank" rel="noopener">doi.org/10.1371/journal.pone.0313789</a></li>
        <li>Yu JS, Lee D, Hyun D, Chang SJ. Herbal medicines for cold hypersensitivity in the hands and feet: a systematic review and meta-analysis. <i>J Altern Complement Med</i>. 2018;24(12):1150–1158. <a href="https://doi.org/10.1089/acm.2018.0009" target="_blank" rel="noopener">doi.org/10.1089/acm.2018.0009</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224510029715" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-12.html">칼럼 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?{ic("chev")}</a></li>
      <li><a href="column-2.html">칼럼 · "침 한방에 낫게 해주소~" 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL16_URL = 'https://jgkorea8275.co.kr/column-16.html'
COL16_TITLE = "평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호"
COL16_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호", "datePublished": "2026-12-10", "image": ["https://jgkorea8275.co.kr/images/column-16-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-16.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL16_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "평생 손이 찼는데, 나이 들어서도 괜찮을까요?", "item": "https://jgkorea8275.co.kr/column-16.html"}]}

def column16():
    title = COL16_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "수족냉증 2부. 평생 그래 왔고 양쪽이 비슷하며 움직이면 풀리는 손발 냉증은 대개 체질입니다. 어르신 냉증이 젊은 분들과 다른 점, 신경·허리·혈관·약이 원인인 냉증 구별법, 병원 진료와 119가 필요한 신호, 치료와 화상을 피하는 생활 습관을 정리했습니다."
    toc = [('s1', '어르신 손발 냉증, 젊은 분들과 무엇이 다를까요?'), ('s2', '만져 보면 따뜻한데 시린 손발'), ('s3', '정말로 차가워지는 손발'),
           ('s4', '드시는 약도 살펴보세요'), ('s5', '꼭 살펴봐야 할 신호'), ('s6', '치료는 어떻게 하나요?'), ('s7', '어르신 손발을 지키는 생활 습관'), ('s8', '오늘 꼭 기억하실 3가지')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL16_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL16_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-16-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-16-hero.jpg">
<meta property="article:published_time" content="2026-12-10">
<script type="application/ld+json">{json.dumps(COL16_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL16_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 수족냉증 2부</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-10">2026.12.10</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('어르신 손발 냉증이 젊은 분들과 다른 점')}
      {chk('체질·신경·허리·혈관·약, 원인별로 구별하는 법')}
      {chk('꼭 살펴봐야 할 신호와 치료, 화상을 피하는 생활 습관')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-16-hero.jpg" alt="수족냉증 2편 · 어르신. “원장님, 나이 들어서도 손발이 차요” 평생 손이 찼는데, 괜찮을까요? — 수족냉증(手足冷症), 어르신이 꼭 살펴볼 신호. 두 손을 모아 입김을 불며 손을 녹이는 어르신 그림" width="743" height="743"></figure>

    <p>안녕하세요, 정관고려한의원 원장 박장우입니다.</p>
    <p>지난 글에서는 <a href="column-15.html">젊은 분들의 손발 냉증</a>을 다뤘습니다. 오늘은 약속드린 대로 어르신들 이야기입니다.</p>
    <p>얼마 전 60대 후반의 어르신 한 분이 진료실에 오셨습니다. 자리에 앉자마자 두 손을 비비며 말씀하셨습니다.</p>
    <p class="lead-quote">“원장님, 제가 젊어서부터 손이 그렇게 차요. 나이 들면 나아질 줄 알았는데 그대로네요. 이거 혈액순환이 안 돼서 그런 거 아닌가요?”</p>
    <p>그런데 손을 잡아 보니 생각보다 따뜻했습니다. 여쭤보니 가만히 있을 때는 시리다가, 집안일을 하거나 걷고 나면 좀 풀린다고 하셨습니다.</p>
    <p>저는 이어서 몇 가지를 더 여쭸습니다.</p>
    <p>"요즘 들어 더 심해지셨어요? 한쪽만 유난히 차가운가요? 걸으면 종아리가 아프진 않으세요? 손가락 색이 하얗게 변한 적은요?"</p>
    <p>대답은 모두 "아니요"였습니다. 손목과 발등의 맥박도 양쪽 모두 잘 뛰었습니다.</p>
    <p class="key">이런 경우라면 크게 걱정하지 않으셔도 됩니다.<br><b>평생 함께해 온 체질에 가깝기 때문입니다.</b></p>
    <p>어르신의 얼굴이 그제야 한결 편안해지셨습니다.</p>
    <p>다만 어르신들의 손발 냉증은 젊은 분들과 조금 다른 점이 있고, 꼭 살펴봐야 할 점도 있습니다. 같은 "손이 차다"는 말이라도, 그 뒤에 숨은 이유가 하나가 아닐 수 있기 때문입니다.</p>
    <p>오늘은 제가 진료실에서 무엇을 여쭙고 무엇을 살피는지 차근차근 풀어 보겠습니다.</p>

    <h2 id="s1">어르신 손발 냉증, 젊은 분들과 무엇이 다를까요?</h2>
    <p>젊은 분들의 냉증은 대부분 손발 혈관이 추위와 긴장에 예민하게 반응하는 체질이었습니다. 어르신들은 여기에 나이가 더해지면서 몇 가지가 달라집니다.</p>
    <h3 class="sub-h">열을 만드는 힘이 줄어듭니다</h3>
    <p>나이가 들면 근육이 줄고, 추울 때 몸이 스스로 열을 내는 힘도 약해집니다.<sup>1</sup></p>
    <p>보일러가 낡으면 같은 집이라도 예전만큼 따뜻하지 않은 것과 비슷합니다.</p>
    <h3 class="sub-h">원인이 하나가 아닐 수 있습니다</h3>
    <p>젊어서는 손발이 차도 흔히 체질 하나로 설명됩니다. 하지만 나이가 들면 혈관이 좁아지기도 하고, 신경이 상하기도 하고, 허리 신경이 눌리기도 합니다.</p>
    <p>드시는 약이 늘어나는 것도 원인이 됩니다. 빈혈이나 갑상선 기능 저하가 있거나, 식사량이 줄어 체중과 근육이 빠졌을 때도 몸 전체가 추워집니다.</p>
    <p>그래서 어르신 냉증에서 제가 가장 먼저 여쭙는 질문은 이것입니다.</p>
    <p class="lead-quote">"언제부터 그러셨어요?"</p>
    <p class="key">젊어서부터 늘 그랬고, 양쪽이 비슷하고, 움직이면 풀린다면 <b>체질일 가능성이 높습니다.</b><br>하지만 예전에는 괜찮았는데 최근 몇 년 사이 새로 생겼거나 눈에 띄게 심해졌다면, <b>그때는 다른 이유를 찾아봐야 합니다.</b></p>

    <h2 id="s2">만져 보면 따뜻한데 시린 손발</h2>
    <p><a href="column-15.html">1편</a>에서 잠깐 말씀드린 것처럼, 손을 만져 보면 따뜻한데 정작 본인은 시리다고 느끼는 분들이 있습니다. 어르신들께 특히 많은데요.</p>
    <p>도입부의 어르신처럼 평생 그래 왔다면 체질일 가능성이 높습니다. 하지만 저림이나 화끈거림, 감각이 둔해지는 느낌이 함께 있다면 신경을 살펴봐야 합니다.</p>
    <p>손발의 감각을 전하는 신경이 상하면, 실제로는 차갑지 않은데도 시리고 차갑게 느낄 수 있기 때문입니다.</p>
    <h3 class="sub-h">당뇨병이 있으신 분</h3>
    <p>당뇨를 오래 앓으면 손발 끝의 신경이 상할 수 있습니다.</p>
    <p>이때는 저림, 화끈거림, 콕콕 쑤시는 느낌과 함께 시리고 차가운 느낌이 나타나기도 합니다.<sup>2</sup> 양쪽 발끝에서 양말을 신은 자리처럼 둥글게 시작하는 경우가 많습니다.</p>
    <h3 class="sub-h">허리가 안 좋으신 분</h3>
    <p>허리의 신경 통로가 좁아지는 척추관협착증이 있어도 발이 시리고 저릴 수 있습니다.</p>
    <p>걷거나 오래 서 있으면 엉덩이와 다리가 저리고 아프다가, 앉아서 쉬거나 허리를 숙이면 풀리는 것이 특징입니다.<sup>3</sup></p>
    <p>진료실에서 보면 "발이 시려서 왔다"는 어르신 중에 허리가 원인인 분이 꽤 많습니다. 이런 분들은 발을 아무리 데워도 잘 낫지 않고, 허리를 함께 치료해야 편해집니다.</p>

    <h2 id="s3">정말로 차가워지는 손발</h2>
    <p>반대로 만져 봐도 손발이 차갑고, 색까지 달라진다면 혈관을 살펴봐야 합니다.</p>
    <h3 class="sub-h">말초동맥질환 — 다리 혈관이 좁아지는 병</h3>
    <p>나이가 들면서 혈관 벽에 기름때가 쌓이면 다리로 가는 혈관이 좁아질 수 있습니다. 담배를 피웠거나, 당뇨·고혈압·고지혈증이 있는 분들에게 더 많습니다.<sup>4</sup></p>
    <p>이 병의 특징은 걸을 때 나타납니다.</p>
    <ul class="dl">
      <li>일정한 거리를 걸으면 종아리가 아프고 당긴다</li>
      <li>잠깐 서서 쉬면 풀리는데, 다시 걸으면 비슷한 거리에서 또 아프다</li>
      <li>한쪽 발이 반대쪽보다 차갑고 창백하다</li>
      <li>발에 난 작은 상처가 잘 아물지 않는다</li>
    </ul>
    <p>허리 협착증과 비슷해 보이지만, <b>협착증은 앉거나 허리를 숙여야 풀리고 말초동맥질환은 서서 쉬기만 해도 풀린다</b>는 점이 다릅니다.</p>
    <p>두 가지가 함께 있는 어르신도 적지 않아, 걸을 때 다리가 아프다면 혈관 검사를 한 번은 받아 보시는 게 좋습니다.</p>
    <h3 class="sub-h">나이 들어 새로 생긴 레이노 현상</h3>
    <p>추위에 손가락이 하얗게 또는 파랗게 질리는 레이노 현상은 주로 15~40세 여성에게 흔합니다.<sup>5</sup></p>
    <p>그런데 마흔이 넘어 처음 생겼다면 류마티스 질환 같은 다른 병이 숨어 있지 않은지 확인해야 합니다.<sup>6</sup></p>
    <figure class="tall"><img src="images/column-16-signs.jpg" alt="증상으로 살펴보는 어르신 손발 냉증 — 내 손발이 찬 이유는 어느 쪽에 가까울까? 체질: 오래된 냉감. 젊어서부터 늘 그랬고 양쪽이 비슷하며 움직이면 따뜻하게 풀립니다, 최근 달라진 점이 없는지 살펴보기. 신경: 저리고 화끈거리는 냉감. 실제로 만지면 따뜻한데 시리고 저림·화끈거림·감각 둔함이 함께 있습니다, 당뇨병성 신경병증 등 확인. 허리: 걸으면 저린 냉감. 걷거나 오래 서 있으면 다리가 저리고 시리며 앉거나 허리를 숙이면 풀립니다, 척추관협착증 등 확인. 혈관: 정말 차가워지는 손발. 한쪽 발이 차고 창백하며 걸으면 종아리가 아프고 서서 쉬면 풀립니다, 작은 상처가 잘 안 아뭅니다, 말초동맥질환 등 확인. 몸 전체: 온몸이 추운 냉감. 손발뿐 아니라 몸 전체가 예전보다 추위를 타고 쉽게 지치며 기운이 없습니다, 빈혈·갑상선·영양 상태 확인. 이럴 때는 바로 119: 한쪽 팔이나 다리가 갑자기 차갑고 창백해지면서 심하게 아프거나 감각이 떨어지고 힘이 빠질 때" width="743" height="1671" loading="lazy"><figcaption>체질, 신경, 허리, 혈관, 몸 전체 — 어르신 손발 냉증 구별하기</figcaption></figure>
    <p class="note">※ 집에서 살펴보는 참고용이며 진단이 아닙니다. 두 가지 이상이 함께 있는 경우도 많아, 정확한 판단은 진찰과 검사로 하셔야 합니다.</p>

    <h2 id="s4">드시는 약도 살펴보세요</h2>
    <p>어르신들은 드시는 약이 많습니다. 그중에는 손발을 차갑게 만드는 약도 있습니다.</p>
    <p>대표적인 것이 혈압이나 심장 때문에 드시는 베타차단제입니다. 일부 항암제도 손끝 혈관을 수축시킬 수 있습니다.<sup>7</sup></p>
    <p>그래서 냉증으로 오신 어르신께는 늘 이렇게 여쭙습니다.</p>
    <p class="lead-quote">"다음에 오실 때 드시는 약봉투를 한번 가져와 보세요."</p>
    <div class="qbox qwarn">
      <p class="qbox-h">드시던 약은 임의로 끊지 마세요</p>
      <p>손발이 차다고 혈압약이나 심장약을 마음대로 끊으면 더 큰 문제가 생길 수 있습니다. 약을 처방한 선생님께 손발이 차가워졌다고 말씀드리고 상의하셔야 합니다.</p>
    </div>

    <h2 id="s5">꼭 살펴봐야 할 신호</h2>
    <p>평생 그래 왔고, 양쪽이 비슷하고, 움직이면 풀린다면 크게 걱정하지 않으셔도 됩니다. 하지만 아래 중 하나라도 해당한다면 원인을 먼저 확인해 보시길 권합니다.</p>
    <div class="qbox qwarn">
      <p class="qbox-h">이럴 때는 병원 진료를 받아 보세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>예전에는 괜찮았는데 최근 들어 새로 생기거나 눈에 띄게 심해졌을 때</span></li>
        <li>{ic("check")}<span>한쪽 손이나 한쪽 발만 유난히 차갑고 색이 창백할 때</span></li>
        <li>{ic("check")}<span>일정한 거리를 걸으면 종아리가 아프고, 쉬면 풀릴 때</span></li>
        <li>{ic("check")}<span>발이나 손가락의 작은 상처가 잘 아물지 않을 때</span></li>
        <li>{ic("check")}<span>마흔이 넘어 손가락이 하얗거나 파랗게 변하기 시작했을 때</span></li>
        <li>{ic("check")}<span>저림, 화끈거림, 감각이 둔해지는 느낌이 함께 있을 때</span></li>
        <li>{ic("check")}<span>새로운 약을 드시기 시작한 뒤 손발이 차가워졌을 때</span></li>
        <li>{ic("check")}<span>손발뿐 아니라 몸 전체가 예전보다 추위를 타고, 쉽게 지치거나 기운이 없을 때 (빈혈, 갑상선 기능 저하)</span></li>
      </ul>
    </div>
    <div class="qbox qalert">
      <p class="qbox-h">이럴 때는 바로 119를 부르세요</p>
      <p>한쪽 팔이나 다리가 갑자기 차갑고 창백해지면서 심하게 아프거나, 감각이 떨어지고 힘이 빠진다면 혈관이 갑자기 막힌 것일 수 있습니다. 시간을 다투는 응급 상황이니 기다리지 말고 바로 응급실로 가셔야 합니다.<sup>4</sup></p>
    </div>

    <h2 id="s6">치료는 어떻게 하나요?</h2>
    <p>혈관이나 신경, 허리에 원인이 있다면 그 원인을 다스리는 것이 먼저입니다. 당뇨 관리, 혈관 치료, 허리 치료가 필요하다면 해당 진료과의 치료를 함께 받으셔야 합니다.</p>
    <p>검사에서 특별한 원인이 없거나, 원인 치료를 받으면서도 시린 느낌이 남아 불편하시다면 한의원에서 도와드릴 수 있습니다.</p>
    <h3 class="sub-h">침</h3>
    <p>손발 끝까지 기운이 잘 돌도록 돕고, 굳은 허리와 다리 근육을 함께 풀어 드립니다.</p>
    <p>냉증이 있는 성인 여성을 대상으로 한 국내 연구에서 침 치료를 받은 쪽이 손발 냉감이 줄고 삶의 질이 나아졌습니다.<sup>8</sup> 다만 어르신만을 대상으로 한 연구는 아직 부족합니다.</p>
    <h3 class="sub-h">왕뜸</h3>
    <p>아랫배에 큼직한 뜸을 올려 몸의 중심을 깊숙이 데워 줍니다.</p>
    <p>어르신은 피부 감각이 둔해 뜨거움을 늦게 느끼실 수 있어, 피부 상태를 살피며 더 세심하게 온도를 맞춥니다.</p>
    <h3 class="sub-h">한약</h3>
    <p><a href="column-15.html">1편</a>에서 말씀드린 것처럼, 저는 냉증에 한약을 먼저 권하는 편은 아닙니다.</p>
    <p>오래 다스려야 하는 경우가 많아 부담이 되기 때문입니다. 충분히 말씀을 나눈 뒤 원하시는 분께 처방해 드리고 있고, 어르신은 드시는 약이 많으시니 함께 드셔도 괜찮은지 먼저 확인합니다.</p>

    <h2 id="s7">어르신 손발을 지키는 생활 습관</h2>
    <p>오늘은 어르신들께 드리는 잔소리를 몇 가지 추려 보겠습니다.</p>
    <h3 class="sub-h">매일 조금씩 걸으세요</h3>
    <p>걷기는 다리 근육을 키워 몸의 보일러를 돌리고, 다리 혈관의 흐름도 돕습니다.</p>
    <p>말초동맥질환이 있는 분에게도 걷기 운동은 기본 치료로 권합니다.<sup>9</sup> 다만 걸을 때마다 종아리가 아프거나, 가만히 있어도 발이 아프고 상처가 잘 낫지 않는다면 먼저 혈관 상태를 확인한 뒤 걷는 방법을 정하셔야 합니다.</p>
    <h3 class="sub-h">족욕 물은 손으로 먼저 재 보세요</h3>
    <p>어르신, 특히 당뇨가 있는 분은 발의 감각이 둔해 뜨거운 물에 발을 담가도 늦게 알아차립니다. 족욕을 하다 발에 화상을 입는 경우도 보고되어 있습니다.<sup>10</sup></p>
    <p>물 온도는 발이 아니라 손이나 온도계로 먼저 확인하시고, 미지근하다 싶을 정도면 충분합니다.</p>
    <p>오래 담그지는 마시고, 당뇨로 발 감각이 둔하거나 발에 상처가 있는 분은 족욕을 피하시는 편이 안전합니다.<sup>11</sup></p>
    <h3 class="sub-h">전기장판, 핫팩은 발에 직접 대지 마세요</h3>
    <p>따뜻하다고 오래 대고 있으면 낮은 온도에서도 화상을 입을 수 있습니다. 이불 위에 깔거나 수건으로 감싸 쓰시고, 핫팩을 붙인 채 잠들지는 마세요.</p>
    <p>당뇨로 발 감각이 둔한 분은 핫팩이나 온열기구를 발에 아예 쓰지 않는 것이 좋습니다.<sup>11</sup></p>
    <h3 class="sub-h">잠들기 전 발을 살펴보세요</h3>
    <p>상처, 물집, 색이 변한 곳은 없는지 발가락 사이까지 보세요. 눈이 침침하시면 가족에게 부탁하셔도 됩니다.</p>
    <h3 class="sub-h">담배는 꼭 끊으세요</h3>
    <p>담배는 혈관을 좁히는 가장 큰 원인 가운데 하나입니다. 혈당과 혈압 관리도 손발 혈관을 지키는 일입니다.</p>
    <figure class="tall"><img src="images/column-16-habits.jpg" alt="네 컷 그림. 산책로를 걷는 어르신, 족욕 전 대야의 물 온도를 손과 온도계로 확인하는 모습, 수건으로 감싼 핫팩을 안고 두꺼운 양말을 신은 채 소파에 앉은 모습, 잠들기 전 침대에 앉아 발바닥과 발가락을 살펴보는 모습" width="743" height="928" loading="lazy"><figcaption>매일 걷기, 족욕 물 온도 손으로 확인하기, 핫팩 감싸 쓰기, 발 살피기 — 어르신 손발을 지키는 습관</figcaption></figure>

    <h2 id="s8">오늘 꼭 기억하실 3가지</h2>
    <ol class="steps">
      <li><b>"언제부터 그랬는지"가 가장 중요합니다.</b><br>평생 그래 왔고, 양쪽이 비슷하고, 움직이면 풀린다면 대개 체질입니다.</li>
      <li><b>새로 생기거나, 한쪽만 차갑거나, 걸을 때 종아리가 아프다면 확인을 받으세요.</b><br>신경, 혈관, 허리, 약이 원인일 수 있습니다.</li>
      <li><b>손발을 데울 때는 화상을 조심하세요.</b><br>족욕 물은 손으로 먼저 재고, 전기장판과 핫팩은 직접 대지 마세요.</li>
    </ol>
    <p class="lead-quote">"나이가 들면 손발도 우리에게 말을 겁니다. 평생 들어 온 익숙한 목소리인지, 새로 들리는 낯선 목소리인지 한 번만 귀 기울여 보세요."</p>
    <p class="key">오늘 저녁, 양말을 벗으며 <b>두 발을 찬찬히 살펴보세요.</b><br>그 작은 습관이 어르신의 발걸음을 오래 지켜 줍니다.</p>
    <p class="note">젊은 분들의 손발 냉증은 <a href="column-15.html">수족냉증 1부 「검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?」</a>에서 보실 수 있습니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Kenney WL, Munce TA. Invited review: aging and human temperature regulation. <i>J Appl Physiol</i>. 2003;95(6):2598–2603. <a href="https://doi.org/10.1152/japplphysiol.00202.2003" target="_blank" rel="noopener">doi.org/10.1152/japplphysiol.00202.2003</a></li>
        <li>국민건강보험공단 건강iN 매거진. 손발 저리고 화끈거리는 증상, 왜일까? (2018년 12월호). <a href="https://www.nhis.or.kr/magazin/140/html/c07.html" target="_blank" rel="noopener">nhis.or.kr</a></li>
        <li>MSD 매뉴얼 일반인용. 허리 척추 협착. 2024. <a href="https://www.msdmanuals.com/ko/home/뼈-관절-근육-장애/허리-및-목-통증/허리-척추-협착" target="_blank" rel="noopener">msdmanuals.com</a></li>
        <li>MSD 매뉴얼 일반인용. 말초 동맥 질환. 2025. <a href="https://www.msdmanuals.com/ko/home/심장-및-혈관-장애/말초-동맥-장애/말초-동맥-질환" target="_blank" rel="noopener">msdmanuals.com</a></li>
        <li>MSD 매뉴얼 일반인용(기본 정보). 레이노 증후군. 2025. <a href="https://www.msdmanuals.com/ko/home/기본-정보-심장-및-혈관-장애/말초-동맥-질환/레이노-증후군" target="_blank" rel="noopener">msdmanuals.com</a></li>
        <li>Wigley FM, Flavahan NA. Raynaud's phenomenon. <i>N Engl J Med</i>. 2016;375(6):556–565. <a href="https://doi.org/10.1056/NEJMra1507638" target="_blank" rel="noopener">doi.org/10.1056/NEJMra1507638</a></li>
        <li>Khouri C, Blaise S, Carpentier P, et al. Drug-induced Raynaud's phenomenon: beyond β-adrenoceptor blockers. <i>Br J Clin Pharmacol</i>. 2016;82(1):6–16. <a href="https://doi.org/10.1111/bcp.12912" target="_blank" rel="noopener">doi.org/10.1111/bcp.12912</a></li>
        <li>Kwon NY, Yu JS, Kim DI, Kim HJ, Lee DN. Effectiveness of electroacupuncture and acupuncture in alleviating cold hypersensitivity in the hands and feet: a randomized controlled trial. <i>PLoS One</i>. 2024;19(11):e0313789. <a href="https://doi.org/10.1371/journal.pone.0313789" target="_blank" rel="noopener">doi.org/10.1371/journal.pone.0313789</a></li>
        <li>Gornik HL, Aronow HD, Goodney PP, et al. 2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS guideline for the management of lower extremity peripheral artery disease. <i>Circulation</i>. 2024;149(24):e1313–e1410. <a href="https://doi.org/10.1161/CIR.0000000000001251" target="_blank" rel="noopener">doi.org/10.1161/CIR.0000000000001251</a></li>
        <li>Balakrishnan C, Rak TP, Meininger MS. Burns of the neuropathic foot following use of therapeutic footbaths. <i>Burns</i>. 1995;21(8):622–623. <a href="https://doi.org/10.1016/0305-4179(95)00045-d" target="_blank" rel="noopener">doi.org/10.1016/0305-4179(95)00045-d</a></li>
        <li>미국 질병통제예방센터(CDC). Take Charge of Your Diabetes: Healthy Feet. <a href="https://www.cdc.gov/diabetes/library/factsheets/diabetes-and-healthy-feet.html" target="_blank" rel="noopener">cdc.gov</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224511414073" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-15.html">칼럼 · 수족냉증 1부 · 검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?{ic("chev")}</a></li>
      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL17_URL = 'https://jgkorea8275.co.kr/column-17.html'
COL17_TITLE = "목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지"
COL17_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지", "datePublished": "2026-12-12", "image": ["https://jgkorea8275.co.kr/images/column-17-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-17.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL17_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "목과 등통증이 팔까지 내려가면 목디스크일까요?", "item": "https://jgkorea8275.co.kr/column-17.html"}]}

def column17():
    title = COL17_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "목디스크(경추 추간판 탈출증)는 뒷목·어깨·날개뼈 안쪽 통증으로 시작해 팔 저림으로 이어지는 경우가 많습니다. 대표 증상과 헷갈리기 쉬운 질환, 수술이 필요한 신호(경추 척수증), 회복 기간과 좋아지는 신호, 디스크 위치별로 팔 저린 곳, 양방·한방 치료를 정리했습니다."
    toc = [('s1', '목디스크란?'), ('s2', '이런 증상이 나타납니다'), ('s3', '목디스크 생기면 수술해야 하나요?'),
           ('s4', '얼마나 치료하면 낫나요?'), ('s5', '디스크 위치에 따라 팔 저린 곳이 다릅니다'), ('s6', '양방 치료와 한방 치료'), ('s7', '꼭 기억하세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL17_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL17_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-17-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-17-hero.jpg">
<meta property="article:published_time" content="2026-12-12">
<script type="application/ld+json">{json.dumps(COL17_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL17_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 목디스크</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-12">2026.12.12</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('목디스크의 대표 증상과 헷갈리기 쉬운 질환')}
      {chk('수술을 미루면 안 되는 신호와 회복 기간')}
      {chk('디스크 위치별로 팔 저린 곳, 양방·한방 치료')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-17-hero.jpg" alt="목디스크. “원장님, 뒷목에서 팔까지 저려요” 목과 등통증이 팔까지 내려가면 목디스크일까요? — 경추 추간판 탈출증, 좋아지는 신호까지. 책상 앞에서 아픈 팔을 내려다보는 남성" width="743" height="743"></figure>

    <p>안녕하세요, 정관고려한의원 원장 박장우입니다.</p>
    <p>진료실에서 자주 듣는 이야기가 있습니다.</p>
    <p class="lead-quote">"한 달째 뒷목이랑 어깨가 뻐근해서 파스 붙이고 버텼거든요. 그런데 요 며칠은 팔까지 찌릿찌릿합니다."</p>
    <p>이렇게 오시는 분들께 평소 생활을 여쭤보면, 대개 비슷한 대답이 돌아옵니다.</p>
    <ul class="dl">
      <li>하루 대부분을 모니터 앞에서 고개를 앞으로 빼고 일하시는 분</li>
      <li>출퇴근길부터 잠들기 전까지 휴대폰을 내려다보는 시간이 긴 분</li>
      <li>오래전부터 높은 베개를 베고 주무시는 분</li>
      <li>미용, 요리, 바느질처럼 고개를 숙이고 하는 일을 오래 해 오신 분</li>
    </ul>
    <p>목디스크는 어느 날 갑자기 생긴 것 같지만, 나이가 들며 생기는 디스크의 변화에 이런 생활습관이 몇 년씩 더해져 어느 순간 증상으로 드러나는 경우가 많습니다.</p>
    <p>처음에는 '담이 결렸나 보다' 하고 넘깁니다. 그러다 날개뼈 안쪽이 송곳으로 찌르듯 아프고, 어느 날 손가락 끝이 저려 오면 그제야 덜컥 겁이 납니다.</p>
    <p class="quote">"원장님, 혹시 목디스크인가요? 그럼 수술해야 하나요?"</p>
    <p class="key">먼저 안심하셔도 되는 말씀부터 드리면,<br><b>목디스크도 대부분 수술 없이 좋아집니다.</b></p>
    <p>다만 목은 허리와 달라서 꼭 알아 두셔야 할 신호가 있습니다. <a href="column-9.html">지난번 허리디스크 칼럼</a>에 이어, 오늘은 목디스크를 차근차근 풀어 보겠습니다.</p>

    <h2 id="s1">목디스크란?</h2>
    <p>목디스크의 정확한 의학 명칭은 <b>'경추 추간판 탈출증'</b>입니다.</p>
    <p>목뼈(경추)는 7개의 뼈가 블록처럼 쌓여 있고, 뼈와 뼈 사이사이에는 충격을 흡수하는 쿠션인 디스크가 끼어 있습니다. 목뼈 바로 뒤로는 척수가 지나가고, 뼈 사이로는 팔로 가는 신경뿌리가 빠져나갑니다.</p>
    <p>디스크 가운데에는 젤리 같은 <b>수핵</b>이 있고, 그 바깥을 질긴 <b>섬유륜</b>이 감싸고 있습니다. 이 섬유륜이 찢어지면서 안쪽의 수핵이 뒤쪽으로 밀려 나오면, 바로 뒤를 지나는 신경뿌리나 척수를 누르고 염증을 일으킵니다. 이것이 목디스크입니다.</p>
    <figure><img src="images/column-17-disc.jpg" alt="목뼈 옆모습과 디스크 확대 그림. 섬유륜, 수핵, 튀어나온 수핵, 신경뿌리, 척수 표시" width="743" height="557" loading="lazy"><figcaption>디스크 가운데의 수핵이 섬유륜을 뚫고 뒤로 밀려 나와 신경을 누르는 모습</figcaption></figure>
    <p>실제 MRI에서도 이 모습을 볼 수 있습니다. 정상 디스크는 뼈 사이에 얌전히 자리 잡고 있지만, 튀어나온 디스크는 뒤쪽으로 볼록 밀려 나와 척수가 지나는 통로를 좁히고 있습니다.</p>
    <figure class="tall"><img src="images/column-17-mri.jpg" alt="MRI로 보면 이렇습니다 — 목을 옆에서 찍은 MRI · 경추 5-6번 사이 디스크. 정상 디스크와 튀어나온 디스크 표시" width="743" height="812" loading="lazy"><figcaption>목 MRI로 본 정상 디스크와 튀어나온 디스크(경추 5-6번 사이)<br>MRI 출처: Brain&amp;Spineman9, Wikimedia Commons, CC BY-SA 4.0 · 표시를 덧붙여 수정했으며, 수정본도 같은 라이선스를 따릅니다</figcaption></figure>
    <p>그런데 목에는 허리와 크게 다른 점이 하나 있습니다.</p>
    <p>허리 아래쪽에는 가는 신경 다발이 지나가지만, 목에는 뇌에서 이어진 <b>척수</b>가 그대로 지나갑니다. 그래서 목디스크는 누르는 곳에 따라 두 갈래로 나뉩니다.</p>
    <ul class="dl">
      <li><b>팔로 가는 신경뿌리를 누를 때</b>목, 어깨, 팔, 손이 아프고 저립니다. 대부분의 목디스크가 여기에 해당합니다.</li>
      <li><b>척수 자체를 누를 때</b>손이 둔해지고 걸음이 불안해집니다. 흔하지는 않지만 꼭 알아 두셔야 하는 경우로, <a href="#s3">03</a>에서 따로 설명드리겠습니다.</li>
    </ul>

    <h2 id="s2">이런 증상이 나타납니다</h2>
    <p>목디스크의 대표적인 증상은 세 가지입니다.</p>
    <ul class="dl">
      <li><b>경추통</b>목이 아프고 뻣뻣한 증상</li>
      <li><b>등 통증</b>날개뼈 위나 날개뼈 사이가 결리고 아픈 증상</li>
      <li><b>상지방산통</b>어깨에서 팔, 손끝까지 뻗치듯 아프거나 저린 증상</li>
    </ul>
    <figure class="tall"><img src="images/column-17-symptoms.jpg" alt="두 컷 그림. 위: 뒷목과 날개뼈 쪽을 손으로 짚으며 아파하는 남성. 아래: 어깨에서 팔을 따라 저림이 뻗치는 남성" width="743" height="933" loading="lazy"><figcaption>목디스크의 대표 증상: 뒷목·날개뼈 통증(위)과 팔로 뻗치는 저림(아래)</figcaption></figure>
    <h3 class="sub-h">처음에는 뒷목, 어깨, 날개뼈 안쪽이 아픕니다</h3>
    <p>진료실에서 보면 목디스크는 처음부터 팔이 저린 경우보다, 뒷목과 어깨(승모근)가 뻐근하고 날개뼈 안쪽이 결리는 것으로 시작하는 경우가 많습니다.</p>
    <p>보통 담 결림이나 근막 통증은 며칠에서 몇 주 사이에 풀리는 경우가 많습니다. 그런데 <b>이 통증이 한 달 넘게 이어진다면</b>, 저는 목디스크가 시작된 것은 아닌지 눈여겨봅니다.</p>
    <p>목디스크에서 날개뼈 안쪽이 아픈 데는 이유가 있습니다. 목 디스크가 자극을 받으면 통증이 날개뼈 안쪽으로 뻗친다는 사실은 1950년대 신경외과 연구에서 이미 확인되었습니다.<sup>1</sup> 그래서 날개뼈 안쪽 통증은 뭉친 근육만 풀어서는 잘 낫지 않는 경우가 많습니다.</p>
    <p>목디스크 수술을 받은 환자들을 살펴본 일본 연구에서도, 대부분 팔이 저리기 전에 목이나 날개뼈 통증이 먼저 왔습니다. 그리고 눌린 신경을 풀어 주자 이 통증도 대부분 곧바로 사라졌습니다.<sup>2</sup> 여러 연구를 모아 정리한 최근 분석에서도, 날개뼈 통증이 팔 통증보다 몇 주 먼저 나타날 수 있다고 보고했습니다.<sup>3</sup></p>
    <p>날개뼈 위쪽이 아픈지, 날개뼈 사이가 아픈지를 보면 어느 신경이 눌렸는지 짐작할 수도 있습니다. (<a href="#s5">05</a>에서 그림으로 보여 드리겠습니다.)</p>
    <h3 class="sub-h">팔이 저리기 시작하면 목디스크를 더 의심합니다</h3>
    <p>여기에 팔이나 손가락이 저리고 당기는 상지방산통이 더해지면 목디스크일 가능성이 훨씬 커집니다. 이때 다음과 같은 특징이 자주 함께 나타납니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>고개를 뒤로 젖히거나 아픈 쪽으로 기울이면 팔 저림이 심해집니다.</span></li>
      <li>{ic("check")}<span>아픈 쪽 손을 머리 위에 얹고 있으면 오히려 팔이 편해집니다.<sup>4</sup></span></li>
      <li>{ic("check")}<span>베개 높이가 맞지 않으면 밤에 팔이 저려 잠을 깹니다.</span></li>
    </ul>
    <p>이 단계에서 정확히 확인하려면 MRI를 찍어 봅니다.</p>
    <p>다만 MRI에서 디스크가 튀어나와 보인다고 모두 목디스크 환자는 아닙니다. 아무 증상 없는 사람을 찍어 봐도 디스크가 조금씩 부풀어 있는 경우가 흔하고, 20대에서도 드물지 않습니다.<sup>5</sup></p>
    <p class="key">그래서 중요한 것은 사진에 디스크가 보이느냐보다,<br><b>환자가 아픈 곳과 사진이 맞아떨어지느냐</b>입니다.</p>
    <p>진찰 없이 사진만 보고 치료를 정하지 않는 이유입니다.</p>
    <h3 class="sub-h">목디스크와 헷갈리기 쉬운 질환</h3>
    <ul class="dl">
      <li><b>손목터널증후군</b>엄지부터 약지 절반까지 저리고, 밤에 심해지며, 목은 아프지 않은 경우가 많습니다.</li>
      <li><b>어깨 회전근개 질환</b>팔을 들어 올리거나 돌릴 때 어깨가 아프고, 손끝까지 저리지는 않습니다.</li>
      <li><b>흉곽출구증후군</b>팔을 들고 있으면 팔 전체가 저리고 힘이 빠집니다.</li>
    </ul>
    <p class="key alert">어느 쪽이든 어깨나 팔이 아프면서 <b>가슴이 조이듯 답답하거나, 숨이 차거나, 식은땀이 난다면</b> 목이 아니라 심장 문제일 수 있습니다.<br><b>이때는 망설이지 말고 바로 119를 부르세요.</b></p>

    <h2 id="s3">목디스크 생기면 수술해야 하나요?</h2>
    <p class="key"><b>대부분은 수술 없이 치료할 수 있습니다.</b></p>
    <p>미국의 한 지역에서 15년 동안 발생한 환자들을 모두 추적해 살펴본 연구에서도, 목 신경이 눌려 팔이 아팠던 환자 대부분이 시간이 지나면서 증상이 없어지거나 생활에 거의 지장이 없을 만큼 좋아졌습니다.<sup>6</sup></p>
    <h3 class="sub-h">목은 수술을 더 신중하게 결정합니다</h3>
    <p>목디스크 수술은 대부분 목 앞쪽을 절개해서 들어갑니다. 수술 길목에 식도, 기도, 목소리를 내는 신경, 큰 혈관이 지나가고, 디스크 바로 뒤에는 척수가 있습니다.</p>
    <p>그래서 수술이 잘 되더라도 한동안 음식을 삼키기 불편하거나 목소리가 쉬는 경우가 있습니다.<sup>7</sup> 디스크를 빼낸 자리를 고정하는 수술을 하면 위아래 마디에 부담이 옮겨 가기도 합니다.</p>
    <p>목디스크 수술을 허리보다 더 신중하게 결정하는 이유입니다. 저는 꼭 필요한 경우가 아니면 수술을 서두르지 않으시길 권합니다.</p>
    <h3 class="sub-h">하지만, 이런 경우에는 수술을 미루면 안 됩니다</h3>
    <p>반대로 아래 경우는 망설이지 마시고 신경외과·정형외과 전문의 진료를 받으셔야 합니다.</p>
    <div class="qbox qalert">
      <p class="qbox-h">바로 응급실로 가셔야 하는 경우</p>
      <ul class="checks">
        <li>{ic("check")}<span>갑자기 양팔이나 양다리에 힘이 빠질 때</span></li>
        <li>{ic("check")}<span>대소변이 안 나오거나 참기 어려울 때</span></li>
      </ul>
    </div>
    <div class="qbox qwarn">
      <p class="qbox-h">빨리 전문의 진료가 필요한 경우</p>
      <ul class="checks">
        <li>{ic("check")}<span>단추 채우기, 젓가락질, 글씨 쓰기가 점점 서툴러질 때</span></li>
        <li>{ic("check")}<span>걸음이 휘청거리고, 계단을 내려갈 때 난간을 잡아야 할 때</span></li>
        <li>{ic("check")}<span>양손이 함께 저리고 감각이 둔할 때</span></li>
        <li>{ic("check")}<span>팔을 들어 올리거나 손을 쥐는 힘이 점점 약해질 때</span></li>
      </ul>
    </div>
    <p>이 가운데 손놀림이 서툴러지고, 걸음이 휘청거리고, 양손이 함께 저린 것은 척수가 눌리는 신호로, 이 상태를 <b>'경추 척수증'</b>이라고 합니다. 팔 통증이 심하지 않아도 이런 신호가 있으면 수술을 적극적으로 검토해야 합니다. 척수는 한번 손상되면 회복이 더디기 때문입니다.<sup>8</sup></p>
    <div class="qbox">
      <p class="qbox-h">수술 상담을 받아 보셔야 하는 경우</p>
      <ul class="checks">
        <li>{ic("check")}<span>6~12주 충분히 치료했는데도 팔 통증이 일상생활을 못 할 만큼 계속될 때<sup>9</sup></span></li>
      </ul>
    </div>
    <p>이런 경우가 아니라면 서둘러 수술할 필요는 없습니다. 다만 수술이 꼭 필요한 경우라면, 수술을 통해 팔 통증을 더 빠르고 확실하게 줄일 수 있습니다.<sup>10</sup></p>
    <p class="key">중요한 것은 무조건 수술을 피하는 것이 아니라,<br><b>수술이 필요한 시기를 놓치지 않는 것</b>입니다.</p>
    <figure class="tall"><img src="images/column-17-checklist.jpg" alt="목디스크 — 이럴 때는 전문의 진료를 미루지 마세요. 해당하는 칸이 있는지 위에서부터 확인해 보세요. 1 바로 응급실로(신경이 크게 눌린 응급 상황입니다): 갑자기 양팔이나 양다리에 힘이 빠질 때, 대소변이 안 나오거나 참기 어려울 때. 2 빨리 전문의 진료(척수가 눌리는 신호 · 점점 빠지는 팔 힘): 단추 채우기, 젓가락질, 글씨 쓰기가 점점 서툴러질 때, 걸음이 휘청거리고 계단에서 난간을 잡아야 할 때, 양손이 함께 저리고 감각이 둔할 때, 팔을 들거나 손을 쥐는 힘이 점점 약해질 때. 3 수술 상담을 받아 보세요(신경뿌리 압박이 오래가는 경우): 6~12주 충분히 치료해도 팔 통증으로 일상생활이 어려울 때. 수술 없이 치료합니다(대부분의 목디스크가 여기에 해당합니다): 뒷목·어깨·날개뼈 안쪽 통증, 한쪽 팔이나 손가락 저림(힘 빠짐 없이), 대부분 4~6개월 안에 눈에 띄게 좋아집니다" width="743" height="1503" loading="lazy"><figcaption>한눈에 보는 목디스크 체크리스트</figcaption></figure>

    <h2 id="s4">얼마나 치료하면 낫나요?</h2>
    <p>목디스크는 처음 몇 주가 가장 아픕니다. 밤에 팔이 저려 잠을 설치시는 분도 많습니다.</p>
    <p class="key">하지만 <b>대부분 4~6개월 안에 눈에 띄게 좋아집니다.</b><sup>11</sup></p>
    <p>완전히 편해지기까지는 그보다 오래 걸리는 분도 있어, 통증이 줄어든 뒤에도 한동안은 목에 무리를 주지 않으셔야 합니다.</p>
    <p>다만 이 기간은 평균적인 회복 경과일 뿐, 통증이 점점 심해지거나 팔에 힘이 빠지는데도 기다리시라는 뜻은 아닙니다.</p>
    <h3 class="sub-h">회복을 알리는 신호 — "팔 통증이 목으로 올라온다"</h3>
    <p>허리디스크와 마찬가지로, 회복 경과를 살필 때는 팔 통증의 위치를 눈여겨봅니다.</p>
    <div class="qbox qgreen">
      <p class="qbox-h">회복을 알리는 신호 (중심화 현상)</p>
      <p>손끝까지 저리던 통증이 → 아래팔 → 위팔 → 어깨와 날개뼈로 점점 위로 올라옵니다. 마지막에는 뒷목만 뻐근하다가, 그마저 사라집니다.</p>
    </div>
    <p>"팔은 덜 저린데 목이 더 아파요." 하시는 분들이 계십니다. 팔 저림이 줄면서 통증이 목 쪽으로 모이는 것은 회복 과정에서 나타날 수 있는 좋은 신호입니다.</p>
    <p>이렇게 통증이 몸 가운데로 모이는 것을 <b>'중심화 현상'</b>이라고 합니다. 허리에서는 경과가 좋다는 근거가 많이 쌓였지만, 목에서는 아직 연구가 많지 않습니다.<sup>12</sup> 그래서 통증 위치가 올라오는지와 함께, 팔의 힘과 감각도 좋아지는지 꼭 살핍니다.</p>
    <div class="qbox qalert">
      <p class="qbox-h">주의해야 할 신호 (말초화 현상)</p>
      <p>반대로 어깨까지만 아프던 통증이 아래팔, 손가락까지 내려가거나 저린 범위가 넓어진다면 신경 자극이 심해진 것은 아닌지 다시 확인해야 합니다. 팔에 힘이 빠지는 느낌이 함께 온다면 바로 진료를 받아 상태를 다시 확인하셔야 합니다.</p>
    </div>
    <figure class="tall"><img src="images/column-17-signs.jpg" alt="목디스크 — 팔 통증이 어디로 움직이는지 보세요. 목 쪽으로 올라오면 회복을 시사하는 신호, 손끝 쪽으로 내려가면 주의해야 할 신호입니다. 중심화(회복 신호): 손가락 끝 → 아래팔 → 위팔 → 어깨·날개뼈 → 뒷목(마지막엔 이곳만 뻐근). 말초화(주의 신호): 반대 방향. 이런 변화는 회복 신호일 수 있어요: “팔은 덜 저린데 목이 더 아파요.” → 팔 힘·감각도 함께 확인. 이럴 때는 다시 진료: 어깨까지 아프던 것이 손가락까지 내려옴 → 신경 상태 다시 확인" width="743" height="1159" loading="lazy"><figcaption>팔 통증이 목으로 올라오면 회복 신호, 손끝으로 내려가면 주의 신호</figcaption></figure>

    <h2 id="s5">디스크 위치에 따라 팔 저린 곳이 다릅니다</h2>
    <p>어느 디스크가 어느 신경을 누르느냐에 따라 팔의 저린 곳과 힘이 빠지는 곳이 다릅니다. 그래서 진료실에서는 MRI를 보기 전에도 "어느 손가락이 저리세요?"라고 꼭 여쭤봅니다.</p>
    <p>디스크 번호와 신경 번호는 이렇게 맞춰 보시면 됩니다. 경추 5-6번 사이 디스크가 튀어나오면 6번 신경을 누르는 식으로, 대개 <b>디스크 아래쪽 번호의 신경</b>이 눌립니다. 허리디스크도 마찬가지입니다.</p>
    <h3 class="sub-h">① 경추 4-5번 사이 디스크</h3>
    <ul class="dl">
      <li><b>눌리는 신경</b>5번 경추 신경근</li>
      <li><b>아프거나 저린 곳</b>날개뼈 위 → 어깨 → 위팔 바깥쪽</li>
      <li><b>약해지는 힘</b>팔을 옆으로 들어 올리는 힘</li>
    </ul>
    <h3 class="sub-h">② 경추 5-6번 사이 디스크</h3>
    <ul class="dl">
      <li><b>눌리는 신경</b>6번 경추 신경근</li>
      <li><b>아프거나 저린 곳</b>날개뼈 위 → 위팔 바깥 → 아래팔 엄지 쪽 → 엄지·검지</li>
      <li><b>약해지는 힘</b>팔꿈치 굽히는 힘, 손목을 위로 젖히는 힘</li>
    </ul>
    <h3 class="sub-h">③ 경추 6-7번 사이 디스크</h3>
    <ul class="dl">
      <li><b>눌리는 신경</b>7번 경추 신경근</li>
      <li><b>아프거나 저린 곳</b>날개뼈 사이 → 팔 뒤쪽 → 아래팔 가운데 → 가운뎃손가락</li>
      <li><b>약해지는 힘</b>팔꿈치를 펴는 힘 (팔굽혀펴기가 어려움)</li>
    </ul>
    <h3 class="sub-h">④ 경추 7번-흉추 1번 사이 디스크</h3>
    <ul class="dl">
      <li><b>눌리는 신경</b>8번 경추 신경근</li>
      <li><b>아프거나 저린 곳</b>날개뼈 → 위팔·아래팔 안쪽 → 약지·새끼손가락</li>
      <li><b>약해지는 힘</b>손가락으로 꽉 쥐는 힘</li>
    </ul>
    <figure class="tall"><img src="images/column-17-nerves.jpg" alt="목디스크 — 눌린 신경마다 아픈 곳이 다릅니다. 오른팔이 아픈 경우, 뒤에서 본 모습. 5번 신경(경추 4-5번 디스크): 날개뼈 위 · 어깨 · 위팔 바깥. 6번 신경(경추 5-6번 디스크): 날개뼈 위 · 팔 바깥 · 엄지·검지. 7번 신경(경추 6-7번 디스크): 날개뼈 사이 · 팔 뒤 · 가운뎃손가락. 8번 신경(경추 7번-흉추 1번): 날개뼈 · 팔 안쪽 · 약지·새끼" width="743" height="1046" loading="lazy"><figcaption>눌린 신경에 따라 아픈 곳 (오른팔이 아픈 경우, 뒤에서 본 모습)</figcaption></figure>
    <p>가장 흔한 것은 7번 신경, 그다음이 6번 신경이 눌리는 경우입니다.<sup>6</sup> 가운뎃손가락이 저리면 경추 6-7번 사이 디스크를, 엄지와 검지가 저리면 경추 5-6번 사이 디스크를 먼저 의심합니다.</p>
    <p class="note">다만 저린 범위는 사람마다 겹치는 부분이 있어 항상 위 구분과 똑같지는 않습니다. 정확한 진단은 진찰과 영상 검사로 함께 확인합니다.</p>

    <h2 id="s6">양방 치료와 한방 치료</h2>
    <p>양방 치료와 한방 치료는 서로 대립하는 치료가 아닙니다. 통증의 정도와 회복 단계에 맞춰 함께 활용할 수 있습니다.</p>
    <h3 class="sub-h">양방 치료와 병행 권유</h3>
    <p>양방의 약물치료(소염진통제, 근이완제, 신경통 약)와 신경차단술은 급성기 통증을 잡는 데 효과적입니다. 신경차단술은 눌린 신경 주변에 약을 넣어 염증을 가라앉히는 주사치료입니다.</p>
    <p>팔이 저려 밤잠을 못 주무시거나, 쉬지 못하고 계속 일을 하셔야 하는 분들이 계십니다. 이런 분들께는 저 역시 <b>양방 치료를 함께 받아 급한 통증의 불부터 끄시라고</b> 권합니다.</p>
    <p>다만 목 신경차단술은 척수와 혈관이 가까운 곳에 하는 시술이므로, 경험이 많은 전문의에게 받으셔야 합니다. 그리고 통증이 가라앉으면 몸이 스스로 회복하도록 돕는 치료를 함께 하셔야 합니다.</p>
    <h3 class="sub-h">한방 치료</h3>
    <p>목디스크의 한방 치료는 굳어 있는 목과 어깨 근육을 풀어 주고, 신경 자극으로 인한 통증과 저림을 줄여 편하게 일상으로 돌아가실 수 있도록 돕는 데 목적이 있습니다.</p>
    <ul class="dl">
      <li><b>침 · 전침</b>목디스크가 있으면 뒷목과 승모근, 날개뼈 안쪽까지 단단하게 뭉치기 쉽습니다. 침 치료로 긴장된 근육을 풀어 통증을 줄이고, 증상에 따라 침에 미세한 전기 자극을 더하는 전침 치료를 함께 시행합니다.</li>
      <li><b>약침 · 봉침</b>염증과 통증 완화를 목적으로 한약 추출물이나 정제 봉독을 치료 부위에 주입합니다. 봉독은 알레르기 반응의 위험을 줄이도록 정제한 봉독(SBV)을 사용합니다.</li>
      <li><b>전자뜸</b>목과 어깨 주변에 일정한 온열 자극을 주어 혈액순환을 돕고, 굳어 있는 근육의 긴장을 부드럽게 풀어 줍니다.</li>
      <li><b>부항(건식 · 습식)</b>건식 부항은 피부를 부드럽게 빨아들이는 음압을 이용해 근육과 주변 조직의 긴장을 줄이는 데 활용합니다. 특정 부위의 통증과 압통이 심할 때는 진찰에 따라 소량의 혈액을 배출하는 습식 부항을 시행하기도 합니다.</li>
      <li><b>추나요법</b>한의사가 직접 손으로 목뼈(경추)와 등뼈(흉추) 주변의 관절과 근육을 이완하고, 제한된 움직임의 회복을 돕습니다. 디스크 상태와 신경 증상에 맞춰 치료 방법과 강도를 세심하게 조절합니다.</li>
      <li><b>물리치료</b>적외선, 온열치료, 전기자극 등을 활용해 목과 어깨 주변의 근육 긴장과 통증을 줄이는 데 도움을 줍니다.</li>
      <li><b>한약</b>통증과 저림의 정도는 물론 평소 체력과 전신 상태까지 함께 살펴 처방합니다. 염증과 통증 완화 및 몸의 회복을 돕는 것을 목적으로 합니다.</li>
    </ul>
    <p>물론 오시는 분마다 이 치료를 모두 똑같이 받는 것은 아닙니다. 환자분마다 통증의 정도와 신경 증상, 회복 단계가 다르기 때문에 진찰을 통해 필요한 치료를 선택하고 조합합니다.</p>
    <figure class="tall"><img src="images/column-17-treatment.jpg" alt="두 컷 그림. 위: 엎드린 환자의 목과 어깨에 한의사가 침을 놓는 모습. 아래: 등에 습식 부항 치료를 받는 모습" width="743" height="929" loading="lazy"><figcaption>침과 습식 부항 치료를 받는 모습</figcaption></figure>
    <p>국내에서 침, 약침, 한약 위주의 통합치료를 받은 목디스크 입원 환자들을 퇴원 뒤 1년 반 넘게 지켜본 연구에서, 목과 팔 통증이 줄어든 상태가 잘 유지되었습니다.<sup>13</sup> 다만 비교 집단이 없는 관찰연구이므로 자연적인 회복과 치료 자체의 효과를 명확히 구분하기는 어렵습니다.</p>
    <p>최근 여러 임상 연구를 종합한 분석에서도 침과 추나치료를 중심으로 한 병행 치료가 목 신경이 눌려 생긴 통증을 줄이는 데 도움이 될 가능성을 보여 주었습니다.<sup>14</sup> 아직 연구의 질을 더 높여야 한다는 과제는 남아 있습니다.</p>

    <h2 id="s7">꼭 기억하세요</h2>
    <p>오늘 내용을 다섯 가지로 정리하면 이렇습니다.</p>
    <ol class="steps">
      <li><b>뒷목·어깨·날개뼈 안쪽 통증이 한 달 넘게 가면 목디스크를 의심해 보세요.</b><br>여기에 팔 저림이 더해지면 정확한 진단을 받아 보셔야 합니다.</li>
      <li><b>목디스크도 대부분 수술 없이 좋아집니다.</b><br>눈에 띄게 좋아지기까지 보통 4~6개월을 봅니다.</li>
      <li><b>손이 둔해지고 걸음이 휘청거리면 바로 전문의 진료를 받으세요.</b><br>척수가 눌리는 신호로, 목디스크에서 가장 놓치면 안 되는 증상입니다.</li>
      <li><b>통증이 심할 때는 양방 치료를 함께 받으셔도 됩니다.</b><br>급한 불을 끄고, 몸이 스스로 회복하도록 돕는 치료를 이어 가시면 됩니다.</li>
      <li><b>팔 통증이 목으로 올라오면 회복 신호, 손끝으로 내려가면 주의 신호입니다.</b></li>
    </ol>
    <p>목디스크를 완전히 막을 수는 없지만, 평소 목에 가해지는 부담을 덜어주는 생활습관은 증상의 악화와 재발을 방지하는 데 큰 도움이 됩니다.</p>
    <p class="note"><a href="column-18.html">다음 칼럼</a>에서는 일상에서 실천할 수 있는 구체적인 목뼈 건강 관리법을 이어서 살펴봅니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Cloward RB. Cervical diskography. A contribution to the etiology and mechanism of neck, shoulder and arm pain. <i>Ann Surg</i>. 1959;150(6):1052–1064. <a href="https://doi.org/10.1097/00000658-195912000-00013" target="_blank" rel="noopener">doi.org/10.1097/00000658-195912000-00013</a></li>
        <li>Tanaka Y, Kokubun S, Sato T, Ozawa H. Cervical roots as origin of pain in the neck or scapular regions. <i>Spine</i>. 2006;31(17):E568–E573. <a href="https://doi.org/10.1097/01.brs.0000229261.02816.48" target="_blank" rel="noopener">doi.org/10.1097/01.brs.0000229261.02816.48</a></li>
        <li>Carmichael J, Weber KA, Rubinstein S, Svoboda E, Bade M. Scapular pain in cervical radiculopathy: a scoping review. <i>N Am Spine Soc J</i>. 2025;23:100619. <a href="https://doi.org/10.1016/j.xnsj.2025.100619" target="_blank" rel="noopener">doi.org/10.1016/j.xnsj.2025.100619</a></li>
        <li>Malanga GA, Landes P, Nadler SF. Provocative tests in cervical spine examination: historical basis and scientific analyses. <i>Pain Physician</i>. 2003;6(2):199–205. (PMID 16883381)</li>
        <li>Nakashima H, et al. Abnormal findings on magnetic resonance images of the cervical spines in 1211 asymptomatic subjects. <i>Spine</i>. 2015;40(6):392–398. <a href="https://doi.org/10.1097/BRS.0000000000000775" target="_blank" rel="noopener">doi.org/10.1097/BRS.0000000000000775</a></li>
        <li>Radhakrishnan K, et al. Epidemiology of cervical radiculopathy. A population-based study from Rochester, Minnesota, 1976 through 1990. <i>Brain</i>. 1994;117(2):325–335. <a href="https://doi.org/10.1093/brain/117.2.325" target="_blank" rel="noopener">doi.org/10.1093/brain/117.2.325</a></li>
        <li>Fountas KN, et al. Anterior cervical discectomy and fusion associated complications. <i>Spine</i>. 2007;32(21):2310–2317. <a href="https://doi.org/10.1097/BRS.0b013e318154c57e" target="_blank" rel="noopener">doi.org/10.1097/BRS.0b013e318154c57e</a></li>
        <li>Fehlings MG, et al. A clinical practice guideline for the management of patients with degenerative cervical myelopathy. <i>Global Spine J</i>. 2017;7(3 Suppl):70S–83S. <a href="https://doi.org/10.1177/2192568217701914" target="_blank" rel="noopener">doi.org/10.1177/2192568217701914</a></li>
        <li>Bono CM, et al. An evidence-based clinical guideline for the diagnosis and treatment of cervical radiculopathy from degenerative disorders. <i>Spine J</i>. 2011;11(1):64–72. <a href="https://doi.org/10.1016/j.spinee.2010.10.023" target="_blank" rel="noopener">doi.org/10.1016/j.spinee.2010.10.023</a></li>
        <li>Huo L, et al. Management of cervical spondylotic radiculopathy: a systematic review. <i>Global Spine J</i>. 2022;12(8):1912–1924. <a href="https://doi.org/10.1177/21925682221075290" target="_blank" rel="noopener">doi.org/10.1177/21925682221075290</a></li>
        <li>Wong JJ, et al. The course and prognostic factors of symptomatic cervical disc herniation with radiculopathy: a systematic review of the literature. <i>Spine J</i>. 2014;14(8):1781–1789. <a href="https://doi.org/10.1016/j.spinee.2014.02.032" target="_blank" rel="noopener">doi.org/10.1016/j.spinee.2014.02.032</a></li>
        <li>May S, Runge N, Aina A. Centralization and directional preference: an updated systematic review with synthesis of previous evidence. <i>Musculoskelet Sci Pract</i>. 2018;38:53–62. <a href="https://doi.org/10.1016/j.msksp.2018.09.006" target="_blank" rel="noopener">doi.org/10.1016/j.msksp.2018.09.006</a></li>
        <li>Baek SH, et al. Long term follow-up of cervical intervertebral disc herniation inpatients treated with integrated complementary and alternative medicine: a prospective case series observational study. <i>BMC Complement Altern Med</i>. 2016;16:52. <a href="https://doi.org/10.1186/s12906-016-1034-z" target="_blank" rel="noopener">doi.org/10.1186/s12906-016-1034-z</a></li>
        <li>Zhao S, Yang J. Network meta-analysis of tuina or acupuncture in combination with adjunctive therapy for cervical spondylotic radiculopathy. <i>Front Neurol</i>. 2025;16:1612024. <a href="https://doi.org/10.3389/fneur.2025.1612024" target="_blank" rel="noopener">doi.org/10.3389/fneur.2025.1612024</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224513248244" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-12.html">칼럼 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL18_URL = 'https://jgkorea8275.co.kr/column-18.html'
COL18_TITLE = "목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법"
COL18_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법", "datePublished": "2026-12-14", "image": ["https://jgkorea8275.co.kr/images/column-18-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-18.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL18_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "목디스크 예방을 위한 5가지 생활습관", "item": "https://jgkorea8275.co.kr/column-18.html"}]}

def column18():
    title = COL18_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "목디스크를 막는 다섯 가지 생활습관. 고개를 60도 숙이면 목에 27kg 가까운 무게가 걸립니다. 스마트폰·컴퓨터·소파 자세, 자세를 자주 바꾸는 법, 내 목에 맞는 베개 높이, 집에서 하는 턱 당기기와 날개뼈 모으기 운동을 정리했습니다."
    toc = [('s1', '고개를 숙이고 있는 시간을 줄이세요'), ('s2', '컴퓨터와 TV를 보는 자세'), ('s3', '오래 같은 자세로 있지 마세요'),
           ('s4', '내 목에 맞는 베개를 쓰세요'), ('s5', '목과 어깨 근육 관리'), ('s6', '꼭 기억하세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL18_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL18_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-18-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-18-hero.jpg">
<meta property="article:published_time" content="2026-12-14">
<script type="application/ld+json">{json.dumps(COL18_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL18_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 목디스크 예방</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-14">2026.12.14</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('고개를 숙일수록 목이 받는 무게')}
      {chk('스마트폰·컴퓨터·소파 자세와 내 목에 맞는 베개')}
      {chk('집에서 하는 턱 당기기·날개뼈 모으기 운동')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-18-hero.jpg" alt="목디스크 예방. “원장님, 다시 안 아프려면 뭘 조심해요?” 목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법. 고개를 숙여 휴대폰을 보는 남성과 휴대폰을 눈높이로 들어 보는 남성" width="743" height="743"></figure>

    <p>안녕하세요, 정관고려한의원 원장 박장우입니다.</p>
    <p><a href="column-17.html">지난 칼럼</a>에서는 목디스크의 증상과 치료를 살펴봤습니다. 오늘은 약속드린 대로, 목디스크를 막기 위해 평소에 어떻게 목을 관리하면 좋은지 이야기해 보겠습니다.</p>
    <p>목디스크로 고생해 보신 분들은 이런 질문을 많이 하십니다.</p>
    <p class="lead-quote">"원장님, 다시 안 아프려면 평소에 뭘 조심해야 해요?"</p>
    <p>목디스크는 나이가 들며 생기는 디스크의 변화에 여러 요인이 겹쳐 생깁니다. 평소 목에 부담을 주는 습관은 목 통증을 일으키거나, 이미 있는 증상을 더 나쁘게 만들 수 있습니다.</p>
    <p class="key">나이는 되돌릴 수 없지만,<br><b>습관은 오늘부터 바꿀 수 있습니다.</b></p>
    <p>그래서 오늘은 목뼈 건강을 지키는 일상 관리법을 다섯 가지로 정리해 보겠습니다.</p>

    <h2 id="s1">고개를 숙이고 있는 시간을 줄이세요</h2>
    <h3 class="sub-h">목은 하루 종일 볼링공을 받치고 있습니다</h3>
    <p>사람 머리의 무게는 4.5~5.5kg 정도입니다. 볼링공 하나 무게와 비슷합니다. 목은 깨어 있는 내내 이 볼링공을 받치고 있습니다.</p>
    <p>목뼈는 옆에서 보면 앞쪽으로 완만하게 휘어 있습니다. 이 곡선이 스프링처럼 머리 무게를 나눠 받고, 걸을 때마다 올라오는 충격을 흡수합니다.</p>
    <p>문제는 고개를 숙일 때입니다. 볼링공을 몸 가까이 안고 있으면 가볍지만, 팔을 뻗어 멀리 들면 훨씬 무겁게 느껴지는 것과 같습니다. 머리가 앞으로 나갈수록 목이 감당해야 하는 무게는 몇 배로 늘어납니다.</p>
    <p>미국의 척추외과 의사가 생체역학 모델로 계산한 결과를 보면, 고개를 똑바로 들고 있을 때 목이 받는 무게는 머리 무게 그대로지만, 휴대폰을 보듯 고개를 60도 숙이면 <b>27kg 가까운 무게</b>가 목에 걸립니다.<sup>1</sup> 초등학생 한 명을 목에 매달고 있는 셈입니다.</p>
    <figure class="tall"><img src="images/column-18-weight.jpg" alt="목디스크 예방 — 고개를 숙일수록 목은 더 무거워집니다. 고개 숙이는 각도에 따라 목이 받는 무게: 0° 약 5kg(머리 무게 그대로), 15° 약 12kg, 30° 약 18kg, 45° 약 22kg, 60° 약 27kg(초등학생 한 명 무게). 자료: Hansraj KK, Surg Technol Int 2014 (계산 모델)" width="743" height="1012" loading="lazy"><figcaption>고개를 숙이는 각도에 따라 목이 받는 무게</figcaption></figure>
    <p>성인에서는 머리를 앞으로 내민 자세가 심할수록 목 통증과 목 기능 장애가 심하다는 분석도 있습니다.<sup>2</sup> 잠깐 고개를 숙이는 것은 괜찮습니다. 문제는 그 자세로 30분, 1시간씩 있는 것입니다.</p>
    <h3 class="sub-h">스마트폰을 볼 때</h3>
    <ul class="checks">
      <li>{ic("check")}<span>휴대폰은 눈높이 가까이 들어 올려서 봅니다.</span></li>
      <li>{ic("check")}<span>팔이 아프면 팔꿈치를 책상이나 팔걸이에 받치거나, 반대 손으로 받쳐 주세요.</span></li>
      <li>{ic("check")}<span>책이나 태블릿은 독서대, 거치대에 세워서 봅니다.</span></li>
    </ul>
    <figure class="tall"><img src="images/column-18-phone.jpg" alt="두 컷 그림. 위: ✕ 고개를 숙이고 내려다보기. 아래: ○ 눈높이로 들고, 팔꿈치는 받치기" width="743" height="929" loading="lazy"><figcaption>고개를 숙인 자세(위)와 눈높이를 맞춘 바른 자세(아래)</figcaption></figure>
    <p class="key">스마트폰을 안 쓸 수는 없습니다.<br>그렇다면 스마트폰에 내 고개를 맞추지 말고, <b>내 눈높이에 스마트폰을 맞추세요.</b></p>

    <h2 id="s2">컴퓨터와 TV를 보는 자세를 살펴보세요</h2>
    <p>하루 종일 컴퓨터 앞에서 일하시는 분이라면 모니터 높이부터 확인해 보세요. 모니터가 너무 낮으면 고개를 숙이게 되고, 화면이 잘 안 보이면 나도 모르게 목을 앞으로 내밀게 됩니다.</p>
    <h3 class="sub-h">컴퓨터를 사용할 때</h3>
    <ul class="checks">
      <li>{ic("check")}<span>모니터 화면의 상단을 눈높이 또는 그보다 약간 낮게 맞추세요.</span></li>
      <li>{ic("check")}<span>엉덩이를 의자 깊숙이 넣고 등받이에 허리를 기대세요.</span></li>
      <li>{ic("check")}<span>어깨에 힘을 빼고 팔꿈치는 몸 가까이에 두세요.</span></li>
      <li>{ic("check")}<span>노트북을 오래 사용할 때는 거치대와 별도의 키보드를 사용하세요.</span></li>
    </ul>
    <figure class="tall"><img src="images/column-18-computer.jpg" alt="네 컷 그림. 노트북 ✕: 화면이 낮아 고개가 숙여집니다. 노트북 ○: 거치대로 화면은 눈높이, 키보드는 따로. 데스크톱 ✕: 몸이 앞으로 쏠리고 등이 굽습니다. 데스크톱 ○: 모니터 윗부분은 눈높이, 등은 등받이에" width="743" height="929" loading="lazy"><figcaption>잘못된 컴퓨터 자세(왼쪽)와 바른 자세(오른쪽) · 노트북(위), 데스크톱(아래)</figcaption></figure>
    <h3 class="sub-h">집에서도 주의해야 합니다</h3>
    <p>소파에 비스듬히 누워 고개만 들어 TV를 보거나, 소파 팔걸이에 머리를 얹고 오랫동안 스마트폰을 보는 분들이 많습니다.</p>
    <figure class="tall"><img src="images/column-18-sofa.jpg" alt="두 컷 그림. ✕ 소파에 비스듬히 누워 TV 보기. ✕ 팔걸이에 머리를 얹고 스마트폰 보기" width="743" height="929" loading="lazy"><figcaption>목이 쉬지 못하는 소파 자세</figcaption></figure>
    <p>몸은 편하게 쉬고 있는 것 같지만, 목은 그렇지 않을 수 있습니다. <b>쉴 때는 목도 함께 쉴 수 있는 자세로 쉬세요.</b></p>

    <h2 id="s3">아무리 좋은 자세라도 오래 있지 마세요</h2>
    <p>바른 자세로 앉아 있으면 몇 시간씩 앉아 있어도 괜찮을까요? 그렇지 않습니다. 같은 자세로 오래 있으면 목과 어깨 근육은 지치고 뻣뻣해집니다.</p>
    <p>사무직 직장인들을 반년 동안 지켜본 연구에서도, 일하는 중간중간 일어나 움직이거나 자세를 자주 바꾼 사람들은 그렇지 않은 사람들보다 목 통증이 훨씬 적게 생겼습니다.<sup>3</sup></p>
    <p>화면을 한참 봤다 싶으면 자리에서 일어나 잠깐 걷거나, 먼 곳을 바라보며 어깨를 가볍게 돌려 주세요. 휴대폰 알림이나 타이머를 맞춰 두면 잊지 않고 챙기기 좋습니다.</p>
    <p class="key"><b>바른 자세만큼 중요한 것이<br>자세를 자주 바꾸는 것입니다.</b></p>

    <h2 id="s4">내 목에 맞는 베개를 쓰세요</h2>
    <p>하루 7~8시간을 잔다면 하루의 3분의 1을 베개 위에서 보내는 셈입니다. 그만큼 베개도 중요합니다.</p>
    <p>진료실에서 환자분들께 자주 드리는 말씀이 있습니다. 바로 <b>'고침단명(高枕短命)'</b>, 베개를 높이 베면 명이 짧아진다는 옛말입니다. 정말 수명이 줄어든다는 뜻이라기보다, 지나치게 높은 베개를 경계하라는 옛사람들의 지혜로 받아들이시면 됩니다.</p>
    <p>바로 누운 채 너무 높은 베개를 베면 밤새 고개를 숙이고 있는 것과 같습니다. 낮에 스마트폰을 내려다보는 자세를 잠자는 동안에도 이어 가는 셈입니다.</p>
    <p>다만 무조건 낮은 베개가 좋은 것도 아닙니다. 자는 자세와 체형에 따라 맞는 높이가 다릅니다.<sup>4</sup></p>
    <ul class="dl">
      <li><b>바로 누울 때</b>턱이 가슴 쪽으로 숙여지거나 고개가 뒤로 젖혀지지 않아야 합니다. 목 뒤 오목한 곳을 편안하게 받쳐 주는 높이가 좋습니다.</li>
      <li><b>옆으로 누울 때</b>어깨와 머리 사이의 빈 공간을 채워 줄 만큼 높아야 합니다. 목이 한쪽으로 꺾이지 않고 등과 일직선이 되어야 합니다.</li>
      <li><b>엎드려 잘 때</b>고개를 한쪽으로 돌린 채 오래 있게 되어 목에 부담이 큽니다. 되도록 바로 눕거나 옆으로 누워 주무시는 것이 좋습니다.</li>
    </ul>
    <p>비싼 경추 베개라고 다 좋은 것은 아닙니다. <b>자고 일어났을 때 목이 편안한 베개가 내게 맞는 베개입니다.</b></p>
    <figure class="tall"><img src="images/column-18-pillow.jpg" alt="네 컷 그림. 바로 누울 때 ✕: 베개가 너무 높아 턱이 가슴 쪽으로. ○: 목 뒤 오목한 곳을 편안하게 받쳐 줍니다. 옆으로 누울 때 ✕: 베개가 낮아 고개가 아래로 꺾입니다. ○: 어깨와 머리 사이를 채워 목과 등이 일직선" width="743" height="929" loading="lazy"><figcaption>목에 맞는 베개 높이 · 바로 누울 때(위), 옆으로 누울 때(아래)</figcaption></figure>
    <p>위 그림처럼 옆으로 누울 때는 베개가 좀 높아야 합니다. 그래서 저는 개인적으로 옆으로 누울 때는 낮은 베개를 하나 더 올려두고 눕습니다.</p>

    <h2 id="s5">목과 어깨 근육을 평소에 관리하세요</h2>
    <p>머리는 목뼈와 디스크만으로 버티는 것이 아닙니다. 목과 어깨 주변의 여러 근육이 함께 머리를 받치고 목의 움직임을 잡아 줍니다. 그래서 이 근육들이 제 역할을 하도록 평소에 관리해 두는 것이 중요합니다.</p>
    <p>목이 아프지 않은 직장인들을 대상으로 한 여러 연구를 모은 분석에서도, 꾸준히 운동한 사람들은 이후 목 통증이 생길 위험이 줄었습니다.<sup>5</sup></p>
    <p>집이나 직장에서 틈틈이 할 수 있는 간단한 운동 두 가지를 소개합니다.</p>
    <h3 class="sub-h">턱 당기기 운동</h3>
    <ol class="steps">
      <li>등을 펴고 앉아 시선은 정면을 봅니다.</li>
      <li>고개를 숙이지 말고, 턱을 수평으로 살짝 뒤로 당깁니다. 머리를 뒤로 밀어 넣는 느낌입니다.</li>
      <li>5초간 버틴 뒤 힘을 뺍니다.</li>
      <li>5~10번 반복합니다.</li>
    </ol>
    <h3 class="sub-h">날개뼈 모으기 운동</h3>
    <ol class="steps">
      <li>어깨에 힘을 빼고 등을 펴고 앉습니다.</li>
      <li>양쪽 날개뼈를 등 가운데로 가볍게 모아 줍니다.</li>
      <li>5초간 버틴 뒤 힘을 뺍니다.</li>
      <li>5~10번 반복합니다.</li>
    </ol>
    <p class="note">어깨를 위로 으쓱하거나 허리를 지나치게 젖히지 않도록 주의하세요.</p>
    <figure class="tall"><img src="images/column-18-exercise.jpg" alt="네 컷 그림. 턱 당기기: 시작 자세 → 턱을 수평으로 살짝 뒤로 당기기. 날개뼈 모으기: 시작 자세 → 날개뼈를 등 가운데로 가볍게 모으기" width="743" height="929" loading="lazy"><figcaption>턱 당기기 운동(위)과 날개뼈 모으기 운동(아래)</figcaption></figure>
    <p>예방을 위한 운동은 안 아플 때 꾸준히 하는 것입니다. <b>목이 심하게 아프거나 운동하는 동안 팔 저림이 심해진다면 바로 멈추고</b>, 통증부터 다스린 뒤에 다시 시작하시기 바랍니다.</p>
    <p>목을 세게 꺾어 뚝뚝 소리를 내거나, 손으로 머리를 세게 잡아당기는 습관도 피하세요.</p>

    <h2 id="s6">꼭 기억하세요</h2>
    <p>오늘 내용을 다섯 가지로 정리하면 이렇습니다.</p>
    <ol class="steps">
      <li><b>고개를 숙이고 있는 시간을 줄이세요.</b><br>스마트폰은 눈높이로 올려서 봅니다.</li>
      <li><b>컴퓨터와 TV를 보는 자세를 살펴보세요.</b><br>모니터는 눈높이로, 소파에서는 목도 쉬게 합니다.</li>
      <li><b>아무리 좋은 자세라도 오래 있지 마세요.</b><br>자주 일어나고 자세를 바꿉니다.</li>
      <li><b>내 목에 맞는 베개를 쓰세요.</b><br>자고 일어났을 때 목이 편안한 높이가 맞는 높이입니다.</li>
      <li><b>목과 어깨 근육을 평소에 관리하세요.</b><br>안 아플 때 턱 당기기와 날개뼈 모으기를 꾸준히 합니다.</li>
    </ol>
    <p>목이 뻐근하고 어깨가 자주 결리는 것은 목에 피로가 쌓였다는 신호일 수 있습니다. 이럴 때는 목에 부담을 주는 습관이 없는지 먼저 돌아보세요.</p>
    <p class="key alert">다만 팔이나 손까지 저리거나 힘이 빠진다면 신경이 눌리고 있지 않은지 확인해 보셔야 합니다.<br><b>특히 손놀림이 둔해지거나 걸음이 불편해질 때는 바로 진료를 받으셔야 합니다.</b></p>
    <p>아무리 열심히 치료받아도 집과 직장에서 계속 목에 무리를 주면 회복이 더딜 수밖에 없습니다. 반대로 평소에 목의 부담을 줄이고 충분히 쉬어 주면, 우리 몸은 스스로 회복하는 힘을 발휘합니다.</p>
    <p class="key">목은 평생 머리를 떠받치는 기둥입니다.<br><b>아플 때만 신경 쓰지 마시고, 아프지 않을 때부터 관리하세요.</b></p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Hansraj KK. Assessment of stresses in the cervical spine caused by posture and position of the head. <i>Surg Technol Int</i>. 2014;25:277–279. (PMID 25393825)</li>
        <li>Mahmoud NF, Hassan KA, Abdelmajeed SF, Moustafa IM, Silva AG. The relationship between forward head posture and neck pain: a systematic review and meta-analysis. <i>Curr Rev Musculoskelet Med</i>. 2019;12(4):562–577. <a href="https://doi.org/10.1007/s12178-019-09594-y" target="_blank" rel="noopener">doi.org/10.1007/s12178-019-09594-y</a></li>
        <li>Waongenngarm P, van der Beek AJ, Akkarakittichoke N, Janwantanakul P. Effects of an active break and postural shift intervention on preventing neck and low-back pain among high-risk office workers: a 3-arm cluster-randomized controlled trial. <i>Scand J Work Environ Health</i>. 2021;47(4):306–317. <a href="https://doi.org/10.5271/sjweh.3949" target="_blank" rel="noopener">doi.org/10.5271/sjweh.3949</a></li>
        <li>Chun-Yiu JP, Man-Ha ST, Chak-Lun AF. The effects of pillow designs on neck pain, waking symptoms, neck disability, sleep quality and spinal alignment in adults: a systematic review and meta-analysis. <i>Clin Biomech (Bristol)</i>. 2021;85:105353. <a href="https://doi.org/10.1016/j.clinbiomech.2021.105353" target="_blank" rel="noopener">doi.org/10.1016/j.clinbiomech.2021.105353</a></li>
        <li>Teichert F, Karner V, Döding R, Saueressig T, Owen PJ, Belavy DL. Effectiveness of exercise interventions for preventing neck pain: a systematic review with meta-analysis of randomized controlled trials. <i>J Orthop Sports Phys Ther</i>. 2023;53(10):594–609. <a href="https://doi.org/10.2519/jospt.2023.12063" target="_blank" rel="noopener">doi.org/10.2519/jospt.2023.12063</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224515352020" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-17.html">칼럼 · 목과 등통증이 팔까지 내려가면 목디스크일까요?{ic("chev")}</a></li>
      <li><a href="column-10.html">칼럼 · 요통을 예방하는 습관 3가지{ic("chev")}</a></li>
      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL19_URL = 'https://jgkorea8275.co.kr/column-19.html'
COL19_TITLE = "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지"
COL19_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지", "datePublished": "2026-12-15", "image": ["https://jgkorea8275.co.kr/images/column-19-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-19.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL19_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?", "item": "https://jgkorea8275.co.kr/column-19.html"}]}

def column19():
    title = COL19_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "뒷머리 두통은 머리 속보다 목·어깨 근육과 신경에서 오는 경우가 많습니다. 근육성 두통, 후두신경통(대후두신경 포착), 경추성 두통, 감기 기운 두통의 특징과 먼저 병원에 가야 하는 위험 신호, 약물과용두통과 아세트아미노펜 중복 복용, 한의원 치료와 집에서 하는 관리를 정리했습니다."
    toc = [('s1', '머리 바깥의 문제인 경우가 많습니다'), ('s2', '근육성 두통'), ('s3', '후두신경통'), ('s4', '경추성 두통'),
           ('s5', '감기 기운이 있을 때 오는 두통'), ('s6', '먼저 병원으로 가야 할 때'), ('s7', '두통약, 자주 드시면'),
           ('s8', '한의원 치료'), ('s9', '꼭 기억하세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL19_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL19_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-19-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-19-hero.jpg">
<meta property="article:published_time" content="2026-12-15">
<script type="application/ld+json">{json.dumps(COL19_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL19_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 뒷머리 두통</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-15">2026.12.15</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('진료실에서 흔히 보는 뒷머리 두통 네 가지')}
      {chk('먼저 병원에 가야 하는 두통의 위험 신호')}
      {chk('두통약을 자주·겹쳐 먹으면 생기는 문제와 한의원 치료')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-19-hero.jpg" alt="뒷머리 두통. “원장님, 혹시 머리 속에 뭐가 생긴 건 아닐까요?” 뒷머리가 찌릿찌릿, 머리 속 문제일까요? — 근육성 두통·후두신경통, 흔한 원인과 위험 신호. 진료실에서 흔히 보는 뒷머리 두통 네 가지: 1 근육성 두통, 2 후두신경통, 3 경추성 두통, 4 감기 기운 두통" width="743" height="743"></figure>

    <p>안녕하세요, 정관고려한의원 원장 박장우입니다.</p>
    <p>얼마 전 한 어머님이 뒷머리를 손으로 감싸 쥐고 진료실에 들어오셨습니다. 며칠 전부터 한쪽 뒷머리가 찌릿찌릿해서, 집에 있던 두통약을 며칠 드셨다고 합니다. 그런데 드실 때만 잠깐 괜찮고 영 낫질 않았답니다.</p>
    <p class="lead-quote">"원장님, 전에도 가끔 이렇게 아프다가 말곤 했거든요. 그런데 이번엔 약을 며칠 먹어도 안 낫네요. 혹시 머리 속에 뭐가 생긴 건 아닐까 싶어서요."</p>
    <p>평소 같으면 하루 이틀 참으면 지나갔을 두통입니다. 그런데 이번에는 며칠째 이어지고 약도 잘 듣지 않으니, 걱정이 하나둘 늘어난 것이죠. 이런 분이 진료실에 참 많습니다.</p>
    <p>제 진료 경험으로 보면, 이렇게 가끔 찾아오는 뒷머리 두통은 목과 어깨 근육이 뭉쳐서 오는 <b>근육성 두통</b>, 뒷머리로 올라가는 신경이 눌려 생기는 <b>후두신경통(대후두신경 포착)</b>, 그리고 <b>감기 기운</b> 때문에 오는 두통인 경우가 많았습니다. 침 치료로 좋아지는 분도 많았습니다.</p>
    <p>오늘은 진료실에서 흔히 만나는 뒷머리 두통을 하나씩 살펴보고, 어떤 두통은 먼저 병원에 가셔야 하는지, 두통약은 어떻게 드셔야 하는지도 함께 짚어 보겠습니다.</p>

    <h2 id="s1">머리 속보다 '머리 바깥'의 문제인 경우가 많습니다</h2>
    <p>머리가 아프면 누구나 머리 속부터 걱정합니다. 하지만 뒷머리 두통은 머리 속보다 머리를 받치고 있는 목, 그리고 그 위를 덮고 있는 근육과 신경에서 시작하는 경우가 많습니다.</p>
    <p>진료실에서 자주 듣는 말씀은 이렇습니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>한쪽 뒷머리에서 옆머리, 귀 위까지 찌릿찌릿합니다.</span></li>
      <li>{ic("check")}<span>전기가 오듯 콕콕 쑤시다가 잠잠해지기를 되풀이합니다.</span></li>
      <li>{ic("check")}<span>뒷목과 어깨가 늘 뻐근하고 무겁습니다.</span></li>
      <li>{ic("check")}<span>머리를 빗거나 베개에 뒷머리가 닿으면 두피가 따끔합니다.</span></li>
      <li>{ic("check")}<span>고개를 오래 숙이고 있으면 더 심해집니다.</span></li>
    </ul>
    <p>진료실에서 흔히 만나는 뒷머리 두통은 크게 네 가지입니다.</p>
    <ol class="steps">
      <li><b>근육성 두통</b><br>목·어깨 근육이 뭉쳐서 옵니다.</li>
      <li><b>후두신경통</b><br>뒷머리 신경이 눌려 아픕니다.</li>
      <li><b>경추성 두통</b><br>목뼈에서 시작합니다.</li>
      <li><b>감기 기운 두통</b><br>감기 기운이 있을 때 옵니다.</li>
    </ol>
    <p>이 네 가지는 따로 오기도 하지만, 두세 가지가 겹쳐 오는 경우도 많습니다.</p>

    <h2 id="s2">목·어깨 근육이 뭉쳐서 오는 두통 (근육성 두통)</h2>
    <h3 class="sub-h">뭉친 자리와 아픈 자리가 다릅니다</h3>
    <p>뒷머리 두통 가운데 가장 흔한 경우입니다. 근육성 두통에는 재미있는 특징이 하나 있는데요.</p>
    <p class="key"><b>뭉친 곳은 목과 어깨인데,<br>아픈 곳은 머리라는 점입니다.</b></p>
    <p>근육이 오래 긴장하면 그 안에 단단하게 뭉친 자리가 생깁니다. 이 자리를 누르면 그 자리만 아픈 게 아니라, 멀리 떨어진 곳까지 통증이 뻗칩니다. 이것을 <b>'연관통'</b>이라고 하고, 근육마다 통증을 보내는 자리가 대체로 정해져 있습니다.<sup>1</sup></p>
    <p>흔히 '긴장형 두통'이라고 부르는 두통에서도 머리와 목 둘레 근육을 누르면 아픈 경우가 많습니다.<sup>2</sup></p>
    <p>아래 그림에서 × 표시는 근육이 뭉치는 자리, 붉은 점은 통증이 느껴지는 자리입니다.</p>
    <figure class="tall"><img src="images/column-19-muscles.jpg" alt="뒷머리 두통 — 뭉친 곳은 목인데, 아픈 곳은 머리입니다. × 뭉친 자리, 붉은 점 통증이 느껴지는 자리. 1 후두하근: 뒤통수·옆머리·눈 뒤. 2 승모근: 목 옆·귀 뒤·관자놀이·뒤통수·턱 모서리. 3 두반극근: 옆머리·이마(띠처럼). 4 흉쇄유돌근: 뒤통수·정수리·눈 주위·이마. 5 두판상근: 정수리. 6 경반극근: 뒤통수. ※ 근육별로 흔히 알려진 연관통 자리를 이해를 돕기 위해 그린 그림입니다. 사람마다 아픈 자리는 조금씩 다를 수 있습니다." width="743" height="1692" loading="lazy"><figcaption>목·어깨 근육이 뭉친 자리(×)와 통증이 느껴지는 자리(붉은 점)</figcaption></figure>
    <p>뒷머리 두통에서 흔히 문제가 되는 근육부터 차례로 보면 이렇습니다.</p>
    <ul class="dl">
      <li><b>① 후두하근</b>머리뼈 바로 아래 숨어 있는 작은 근육들입니다. 고개를 앞으로 내미는 자세에서 가장 먼저 지칩니다. 뒤통수에서 옆머리, 눈 뒤까지 띠처럼 아픕니다.</li>
      <li><b>② 승모근</b>어깨에서 목 옆으로 올라가는 큰 근육입니다. 목 옆과 귀 뒤, 관자놀이, 뒤통수, 턱 모서리까지 아픕니다.</li>
      <li><b>③ 두반극근</b>목 뒤를 세로로 받치며 뒤통수 뼈에 붙는 근육입니다. 옆머리와 이마까지 띠처럼 아픕니다.</li>
      <li><b>④ 흉쇄유돌근</b>귀 뒤에서 앞가슴 쪽으로 비스듬히 내려오는 근육입니다. 뒤통수와 정수리, 눈 주위, 이마까지 아픕니다.</li>
      <li><b>⑤ 두판상근</b>목 뒤에서 머리뼈 옆쪽으로 붙는 근육입니다. 정수리가 아픕니다.</li>
      <li><b>⑥ 경반극근</b>두반극근보다 깊은 곳에서 목뼈를 받치는 근육입니다. 뒤통수가 아픕니다.</li>
    </ul>
    <p>"뒷머리에서 옆머리로 아프다", "눈 뒤가 빠질 것 같다"는 말씀이 바로 이 그림 속 붉은 점 자리와 겹칩니다.</p>
    <h3 class="sub-h">왜 이 근육들이 뭉칠까요?</h3>
    <ul class="checks">
      <li>{ic("check")}<span>고개를 숙이고 휴대폰을 오래 보시는 분</span></li>
      <li>{ic("check")}<span>손주를 안거나 업어 주시는 분</span></li>
      <li>{ic("check")}<span>밭일, 김장, 대청소처럼 고개를 숙이고 오래 일하시는 분</span></li>
      <li>{ic("check")}<span>높은 베개를 베고 주무시는 분</span></li>
      <li>{ic("check")}<span>걱정거리가 있어 늘 어깨에 힘이 들어가 있는 분</span></li>
    </ul>
    <p>가끔 찾아오던 두통이 이번에 유독 오래간다면, 돌아보면 최근에 이런 일이 겹친 경우가 많습니다.</p>
    <p class="key">목은 볼링공 하나 무게의 머리를 하루 종일 받치고 있습니다.<br><b>그 목이 지치면, 머리가 아프다고 신호를 보내는 셈입니다.</b></p>

    <h2 id="s3">뒷머리 신경이 눌려서 오는 두통 (후두신경통)</h2>
    <h3 class="sub-h">근육 사이를 뚫고 올라오는 신경</h3>
    <p>뒷머리의 감각은 <b>'대후두신경'</b>이라는 신경이 맡고 있습니다. 목뼈 위쪽에서 나와 뒷목 근육 사이를 뚫고 올라가 뒤통수 두피에 퍼지는 신경입니다. 뒷머리 신경통의 대부분이 이 신경에서 생깁니다.<sup>3</sup></p>
    <p>그런데 이 신경은 올라가는 길에 근육 몇 겹을 지나갑니다. 목 근육이 단단하게 뭉치면, 그 사이를 지나는 신경이 눌리고 조여집니다. 이것을 <b>'대후두신경 포착'</b>이라고 합니다. '포착'은 붙잡혀 눌린다는 뜻입니다.</p>
    <p>이렇게 뒷머리 신경이 아파서 생기는 두통을 <b>'후두신경통'</b>이라고 합니다. 후두신경통의 원인은 여러 가지인데, 대후두신경 포착이 그 대표적인 원인입니다.</p>
    <figure class="tall"><img src="images/column-19-nerve.jpg" alt="후두신경통 — 신경이 눌리면, 뒷머리가 찌릿합니다. 노란 선 대후두신경: 목 뒤 근육 사이를 뚫고 뒤통수로 올라갑니다. × 신경이 근육 사이에서 눌리는 자리. 붉은 점 신경을 따라 뒤통수에서 정수리 쪽으로 찌릿하게 아픕니다. ※ 이해를 돕기 위해 그린 그림입니다." width="743" height="965" loading="lazy"><figcaption>대후두신경(노란 선)이 눌리는 자리(×)와 통증이 퍼지는 자리(붉은 점)</figcaption></figure>
    <p>위 그림의 × 자리에서 신경이 눌리면, 통증이 신경을 따라 뒤통수에서 정수리 쪽으로 올라갑니다.</p>
    <h3 class="sub-h">찌릿하고 쏘는 통증이 특징입니다</h3>
    <p>근육성 두통이 뻐근하고 무거운 느낌이라면, 후두신경통은 찌릿하고 쏘는 듯한 통증이 특징입니다. 국제두통학회가 꼽는 특징은 이렇습니다.<sup>4</sup></p>
    <ul class="checks">
      <li>{ic("check")}<span>뒷머리 한쪽(또는 양쪽)이 몇 초에서 몇 분씩, 쏘거나 찌르듯이 아프기를 되풀이합니다.</span></li>
      <li>{ic("check")}<span>머리를 빗거나 머리카락을 만지는 가벼운 자극에도 두피가 따끔하고 불편합니다.</span></li>
      <li>{ic("check")}<span>신경이 지나는 자리, 곧 목 뒤 머리카락이 시작되는 곳을 누르면 아픕니다.</span></li>
    </ul>
    <p>통증이 이마나 눈 주위까지 뻗치기도 합니다.<sup>4</sup> 뒷목 신경과 얼굴 감각을 맡은 신경이 뇌의 같은 자리에서 만나기 때문입니다. 그래서 "뒷머리가 아픈데 눈 뒤까지 아프다"는 말씀은 이 두통에서 흔히 듣습니다.</p>
    <p>도입부의 어머님처럼 '찌릿찌릿'하다고 표현하시는 분은 대부분 이 경우이거나, 근육성 두통과 함께 온 경우입니다. <b>근육이 뭉치면 신경이 눌리고, 신경이 아프면 근육은 더 굳기 때문입니다.</b></p>

    <h2 id="s4">목뼈에서 시작하는 두통 (경추성 두통)</h2>
    <p>근육과 신경이 아니라, 목뼈와 그 관절에서 시작하는 두통도 있습니다. 목뼈 위쪽의 작은 관절이나 디스크에 탈이 나면, 그 통증이 뒷머리로 올라옵니다. 가장 흔한 자리는 둘째와 셋째 목뼈 사이의 관절입니다.<sup>5</sup></p>
    <p>경추성 두통은 이런 모습으로 옵니다.<sup>5</sup></p>
    <ul class="checks">
      <li>{ic("check")}<span>목에서 시작해 같은 쪽 뒷머리, 옆머리로 아픕니다. 대개 한쪽만 아픕니다.</span></li>
      <li>{ic("check")}<span>고개를 돌리거나 뒤로 젖히면 두통이 심해집니다.</span></li>
      <li>{ic("check")}<span>아픈 쪽으로 고개가 잘 돌아가지 않습니다.</span></li>
      <li>{ic("check")}<span>고개를 숙이고 오래 일한 뒤에 두통이 찾아옵니다.</span></li>
    </ul>
    <p>목뼈가 닳기 시작하는 중년 이후에 흔하고, 근육성 두통과 함께 오는 경우가 많습니다. 목뼈에 탈이 나면 그 둘레 근육이 목을 지키려고 굳고, 굳은 근육이 다시 두통을 키우기 때문입니다.</p>
    <p>그래서 진료실에서는 아픈 곳만 보지 않고, 고개를 앞뒤 좌우로 움직여 보시게 합니다. 어느 방향에서 두통이 심해지는지, 고개가 얼마나 돌아가는지가 원인을 가리는 데 중요한 단서가 됩니다.</p>

    <h2 id="s5">감기 기운이 있을 때 오는 두통</h2>
    <p class="quote">"감기 기운이 있더니 뒷목이 뻣뻣하고 뒷머리가 아파요."</p>
    <p>이런 말씀도 자주 듣습니다. 감기나 독감 같은 바이러스에 걸리면 몸 전체에 염증 반응이 생기면서 머리가 아플 수 있습니다. 이런 두통은 감기와 함께 시작해서, <b>감기가 나으면 함께 좋아집니다.</b><sup>6</sup></p>
    <p>한의학에서는 이 증상을 이미 1,800여 년 전에 기록해 두었습니다. 감기 치료의 고전인 『상한론』은 감기의 첫 모습을 <b>"두항강통(頭項强痛)"</b>, 곧 머리와 뒷목이 뻣뻣하고 아프다고 적었습니다.<sup>7</sup></p>
    <p>찬 기운을 맞으면 뒷목과 어깨 근육이 움츠러들고 굳으니, 앞에서 본 근육성 두통이 함께 오는 셈입니다. 그래서 감기 기운이 있을 때는 목에 스카프를 두르고 뒷목을 따뜻하게 해 주세요. 그리고 푹 쉬시는 것이 먼저입니다.</p>
    <div class="qbox qalert">
      <p class="qbox-h">이럴 때는 감기 두통이 아닙니다 — 바로 응급실로</p>
      <ul class="checks">
        <li>{ic("check")}<span>열이 높고, 목이 뻣뻣해 고개를 숙여 턱을 가슴에 대기가 어려울 때</span></li>
        <li>{ic("check")}<span>머리가 깨질 듯 아프면서 토할 때</span></li>
        <li>{ic("check")}<span>정신이 흐려지거나, 몸에 붉은 반점이 돋을 때</span></li>
      </ul>
      <p>뇌수막염 같은 병일 수 있으니 기다리지 말고 바로 응급실로 가셔야 합니다.</p>
    </div>

    <h2 id="s6">이럴 때는 먼저 병원으로 가세요</h2>
    <p>가끔 겪던 두통이 늘 아프던 자리에, 늘 비슷한 느낌으로 왔다면 대개 크게 걱정하실 일은 아닙니다. 하지만 평소와 다른 두통이라면 이야기가 다릅니다. <b>50세가 넘어 처음 생긴 두통</b>도 다른 병이 숨어 있지 않은지 먼저 확인해야 합니다.<sup>8</sup></p>
    <figure class="tall"><img src="images/column-19-redflags.jpg" alt="뒷머리 두통 — 이런 두통은 먼저 병원으로 가세요. 평소와 다른 두통, 50세가 넘어 처음 생긴 두통은 확인이 먼저입니다. 바로 119를 부르세요: 벼락 치듯 갑자기 시작해 몇 분 안에 견딜 수 없이 심해지는 두통, 한쪽 팔다리에 힘이 빠지거나 말이 어눌해지거나 얼굴 한쪽이 처질 때, 두통과 함께 심하게 어지럽고 토하고 걸음이 비틀거릴 때, 물건이 둘로 보이거나 시야가 갑자기 흐려질 때. 열이 나면서 이러면 바로 응급실로: 열이 높고 목이 심하게 뻣뻣해 고개를 숙이기 어려울 때, 머리가 깨질 듯 아프면서 토할 때, 정신이 흐려지거나 몸에 붉은 반점이 돋을 때. 빨리 진료를 받으세요: 찌릿한 통증 뒤 그 자리에 붉은 발진·물집이 돋을 때(대상포진이 의심됩니다), 두통이 날이 갈수록 심해지거나 기침하거나 힘줄 때마다 심해질 때, 열과 함께 체중이 줄고 기운이 없을 때. ※ 진단을 대신하지 않는 안내입니다." width="743" height="1302" loading="lazy"><figcaption>이런 두통은 먼저 병원으로</figcaption></figure>
    <div class="qbox qalert">
      <p class="qbox-h">바로 119를 부르세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>벼락 치듯 갑자기 시작해 몇 분 안에 견딜 수 없이 심해지는 두통</span></li>
        <li>{ic("check")}<span>한쪽 팔다리에 힘이 빠지거나, 말이 어눌해지거나, 얼굴 한쪽이 처질 때</span></li>
        <li>{ic("check")}<span>두통과 함께 심하게 어지럽고, 토하고, 걸음이 비틀거릴 때</span></li>
        <li>{ic("check")}<span>물건이 둘로 보이거나 시야가 갑자기 흐려질 때</span></li>
      </ul>
    </div>
    <div class="qbox qwarn">
      <p class="qbox-h">빨리 병원 진료를 받으세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>찌릿한 통증이 며칠 이어지다가 그 자리에 붉은 발진이나 물집이 돋을 때 (대상포진 의심)</span></li>
        <li>{ic("check")}<span>두통이 날이 갈수록 심해지거나, 기침하거나 힘줄 때마다 두통이 심해질 때</span></li>
        <li>{ic("check")}<span>열과 함께 체중이 줄고 기운이 없을 때</span></li>
      </ul>
    </div>
    <p>대상포진은 물집이 나오기 전에 찌릿한 신경통부터 먼저 오는 경우가 있어, 처음에는 뒷머리 신경통과 구분하기 어렵습니다.<sup>9</sup> 물집이 보이면 바로 피부과나 내과에서 항바이러스제를 받으세요. <b>발진이 생기고 72시간 안에 시작하는 것이 좋습니다.</b></p>
    <h3 class="sub-h">혈압 때문에 뒷골이 당기는 걸까요?</h3>
    <p>"혈압이 올라서 뒷골이 당긴다"는 말씀, 어르신들께 참 많이 듣습니다. 하지만 혈압약으로 조절하는 정도의 고혈압은 두통을 잘 일으키지 않습니다. 혈압 때문에 두통이 오는 것은 혈압이 <b>180/120mmHg 넘게 갑자기 치솟을 때</b>입니다.<sup>10</sup></p>
    <p>그래서 뒷골이 당길 때 집에서 혈압을 한번 재 보세요. 위 혈압이 180 이상이거나 아래 혈압이 120 이상이면, 잠시 앉아 쉬었다가 다시 재 보시고 그래도 높으면 바로 병원에 연락하세요.</p>
    <p class="key alert"><b>마비, 말 어눌함, 시야 이상이 함께 있다면<br>다시 잴 것 없이 바로 119를 부르세요.</b></p>
    <p>반대로 혈압이 평소와 비슷하다면, 그 뒷골 당김은 혈압 탓이 아닐 가능성이 큽니다. 앞에서 살펴본 목과 어깨부터 돌아보세요.</p>

    <h2 id="s7">두통약, 자주 드시면 두통이 늘어납니다</h2>
    <h3 class="sub-h">약이 두통을 부르기도 합니다</h3>
    <p>도입부의 어머님처럼, 두통이 있으면 집에 있는 두통약부터 찾게 됩니다. 머리가 아플 때 며칠 드시는 것은 괜찮습니다. 문제는 몇 주, 몇 달씩 자주 드실 때입니다.</p>
    <p>원래 두통이 있는 분이 두통약을 너무 자주 먹으면, 오히려 두통이 거의 매일 오는 <b>'약물과용두통'</b>이 생길 수 있습니다. 약을 줄이거나 끊으면 대개 좋아지는 두통입니다.<sup>11</sup></p>
    <p>국제두통학회는 이렇게 기준을 정해 두었습니다.<sup>11</sup></p>
    <ul class="dl">
      <li><b>타이레놀처럼 한 가지 성분만 든 진통제</b>한 달에 보름 이상</li>
      <li><b>카페인 등 여러 성분을 섞은 진통제</b>한 달에 열흘 이상</li>
    </ul>
    <p>이렇게 석 달 넘게 드시면 약 때문에 두통이 늘어날 수 있습니다. 게보린은 진통 성분 두 가지에 카페인을 더한 복합제입니다.<sup>12</sup> 그래서 한 달에 열흘이 기준입니다. 생각보다 금방 넘는 숫자입니다.</p>
    <figure class="tall"><img src="images/column-19-calendar.jpg" alt="뒷머리 두통 — 머리 아픈 날과 약 먹은 날, 달력에 함께 적어 보세요. 몇 알을 먹었는지보다, 한 달에 며칠 먹었는지가 중요합니다. 예시 달력: 아픈 날 15일, 약 먹은 날 11일. 이런 날이 석 달 넘게 이어지면 주의: 열흘 이상 — 카페인 등 여러 성분을 섞은 진통제(예: 게보린정 같은 복합제), 보름 이상 — 한 가지 성분만 든 진통제(예: 타이레놀 같은 단일 성분 약). 원래 두통이 있는 분이 한 달 기준을 넘겨 약을 계속 드시면, 오히려 두통이 잦아지는 ‘약물과용두통’이 생길 수 있습니다. ※ 국제두통학회 기준(ICHD-3)을 쉽게 풀어 쓴 안내입니다." width="743" height="1231" loading="lazy"><figcaption>머리가 아픈 날과 두통약을 먹은 날을 달력에 함께 표시해 보세요</figcaption></figure>
    <h3 class="sub-h">같은 성분을 겹쳐 드시고 있지 않나요?</h3>
    <p>더 조심하셔야 할 것은 성분이 겹치는 경우입니다. 타이레놀의 성분은 아세트아미노펜입니다. 그런데 게보린에도 아세트아미노펜이 들어 있고,<sup>12</sup> 약국에서 파는 종합감기약에도 많이 들어 있습니다. 그래서 이런 경우가 생깁니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>게보린을 먹었는데 안 들어서 타이레놀을 또 드실 때</span></li>
      <li>{ic("check")}<span>감기 기운에 종합감기약을 먹고, 머리가 아파서 두통약을 더 드실 때</span></li>
    </ul>
    <p class="key alert"><b>아세트아미노펜은 하루 4,000mg을 넘으면 간이 상할 수 있습니다.</b><br>식약처도 감기약과 두통약을 함께 먹을 때는 아세트아미노펜이 겹치지 않는지 꼭 확인하라고 당부합니다.<sup>13</sup> 평소 술을 자주 드시는 분은 더 조심하셔야 합니다.</p>
    <h3 class="sub-h">그렇다고 무조건 참으시라는 말씀은 아닙니다</h3>
    <p>열이 많이 나고 몸살이 심할 때, 통증 때문에 잠을 못 주무실 때는 해열진통제를 정해진 용량대로 드시는 것이 맞습니다. 정해진 양을 짧게 쓰면 비교적 안전한 약입니다.</p>
    <p>다만 게보린정 설명서에는 5~6회 먹어도 나아지지 않으면 복용을 멈추고 의사나 약사와 상의하라고 적혀 있습니다. 의사나 약사의 지시 없이 통증에 10일 넘게 먹지 말라는 내용도 함께 있습니다.<sup>14</sup></p>
    <p class="key">약은 급한 불을 끄는 소방차입니다. 불이 자꾸 나는 원인은 따로 찾아야 합니다.<br><b>가끔 찾아오는 뒷머리 두통이라면, 그 원인은 대개 목과 어깨에 있습니다.</b></p>

    <h2 id="s8">한의원에서는 이렇게 치료합니다</h2>
    <p>한의원 치료는 뭉친 목·어깨 근육을 풀고, 눌린 신경이 숨을 쉴 수 있게 길을 열어 주는 것이 목표입니다.</p>
    <ul class="dl">
      <li><b>침</b>아픈 쪽이 위로 오게 옆으로 누우신 자세에서, 아픈 쪽 뒷목과 뒷머리, 옆머리에 침을 놓습니다. 뭉친 근육의 긴장을 풀고, 눌린 신경 둘레를 편하게 해 줍니다.</li>
      <li><b>전자뜸 · 온찜질</b>굳은 목과 어깨를 따뜻하게 데워 근육을 부드럽게 풀어 줍니다.</li>
      <li><b>습식 부항</b>뭉친 자리에 가볍게 사혈한 뒤 부항을 붙입니다. 그 자리로 혈액순환이 살아나면서 회복을 돕습니다.</li>
      <li><b>건식 부항</b>피를 내지 않고 부항의 당기는 힘으로 뭉친 근육과 근막을 풀어 줍니다.</li>
      <li><b>보험 한약</b>건강보험이 적용되는 한약입니다. 감기 기운과 함께 뒷목이 뻣뻣한 분, 근육이 자꾸 뭉쳐 두통이 되풀이되는 분께 증상에 맞춰 처방합니다.</li>
    </ul>
    <p>이러한 치료를 모두 일률적으로 시행하는 것은 아닙니다. 환자마다 두통의 원인과 몸 상태를 살펴, 그에 맞는 치료를 선택하고 조합합니다.</p>
    <figure class="tall"><img src="images/column-19-treatment.jpg" alt="두 컷 그림. 위: 옆으로 누운 환자의 뒷목을 한의사가 손으로 살펴보는 모습. 아래: 뒷목과 뒷머리에 침을 맞고 옆으로 누워 있는 모습" width="743" height="929" loading="lazy"><figcaption>옆으로 누워 뒷목을 살펴보고(위), 뒷목과 뒷머리, 옆머리에 침을 놓습니다(아래)</figcaption></figure>
    <p>침 치료가 긴장형 두통을 줄이는 데 도움이 된다는 연구는 여럿 나와 있습니다.<sup>15</sup> 뒷머리 신경통에도 침이 도움이 되었다는 분석이 있지만, 아직 연구가 충분하지는 않습니다.<sup>16</sup></p>
    <h3 class="sub-h">집에서 해 보세요</h3>
    <ul class="checks">
      <li>{ic("check")}<span>뒷목에 따뜻한 수건을 10분 정도 올려 두세요.</span></li>
      <li>{ic("check")}<span>휴대폰은 눈높이로 올려서 보고, 고개를 숙이고 있는 시간을 줄이세요.</span></li>
      <li>{ic("check")}<span>베개는 너무 높지 않게, 자고 일어났을 때 목이 편한 높이로 맞추세요.</span></li>
      <li>{ic("check")}<span>한 시간에 한 번은 어깨를 크게 돌리고 먼 곳을 바라보세요.</span></li>
    </ul>
    <p>목을 편하게 하는 습관은 지난 칼럼 <a href="column-18.html">「목디스크 예방을 위한 5가지 생활습관」</a>에 자세히 정리해 두었습니다.</p>

    <h2 id="s9">꼭 기억하세요</h2>
    <ol class="steps">
      <li><b>가끔 찾아오는 뒷머리 두통은 머리 속보다 목과 어깻죽지에서 오는 경우가 많습니다.</b><br>뭉친 근육, 눌린 신경, 지친 목뼈가 원인일 때가 많습니다.</li>
      <li><b>평소와 다른 두통이라면 위험 신호부터 확인하세요.</b><br>갑자기 시작된 극심한 두통, 마비, 심한 어지럼, 물집이 보이면 바로 병원으로 가셔야 합니다.</li>
      <li><b>두통약은 짧게, 성분이 겹치지 않게 드세요.</b><br>약을 며칠 먹어도 낫지 않는다면, 약보다 원인을 다스릴 때입니다.</li>
    </ol>
    <p class="key">머리가 아프다고 머리만 탓하지 마세요.<br>오늘 저녁, <b>따뜻한 수건 한 장을 뒷목에 올려 보세요.</b><br>하루 종일 머리를 받치느라 고생한 목이 한결 가벼워질 겁니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Simons DG, Travell JG, Simons LS. <i>Travell &amp; Simons' Myofascial Pain and Dysfunction: The Trigger Point Manual</i>. Vol. 1, Upper Half of Body. 2nd ed. Baltimore: Williams &amp; Wilkins; 1999.</li>
        <li>Headache Classification Committee of the International Headache Society. ICHD-3, 2. Tension-type headache. <a href="https://ichd-3.org/2-tension-type-headache/" target="_blank" rel="noopener">ichd-3.org</a></li>
        <li>Doddamani RS, Meena RK, Sawarkar D, Aggarwal D, Chandra PS. Management options in occipital neuralgia: a review. <i>J Peripher Nerve Surg</i>. 2020;4(1):7–14.</li>
        <li>Headache Classification Committee of the International Headache Society. ICHD-3, 13.4 Occipital neuralgia. <a href="https://ichd-3.org/13-painful-cranial-neuropathies-and-other-facial-pains/13-4-occipital-neuralgia/" target="_blank" rel="noopener">ichd-3.org</a></li>
        <li>StatPearls. Cervicogenic Headache. <a href="https://www.ncbi.nlm.nih.gov/books/NBK507862/" target="_blank" rel="noopener">ncbi.nlm.nih.gov/books/NBK507862</a></li>
        <li>Headache Classification Committee of the International Headache Society. ICHD-3, 9.2.2 Headache attributed to systemic viral infection. <a href="https://ichd-3.org/9-headache-attributed-to-infection/9-2-headache-attributed-to-systemic-infection/9-2-2-headache-attributed-to-systemic-viral-infection" target="_blank" rel="noopener">ichd-3.org</a></li>
        <li>張仲景. 『傷寒論』 辨太陽病脈證幷治 上 第1條: "太陽之爲病, 脈浮, 頭項强痛而惡寒."</li>
        <li>Headache in the elderly. <i>Aust J Gen Pract</i>. 2021 Oct. <a href="https://www1.racgp.org.au/ajgp/2021/october/headache-in-the-elderly" target="_blank" rel="noopener">racgp.org.au</a></li>
        <li>국민건강보험공단 건강iN 매거진. 닥터에게 물어봐: 극심한 통증과 피부 발진, 대상포진. <a href="https://www.nhis.or.kr/magazin/130/html/c04.html" target="_blank" rel="noopener">nhis.or.kr</a></li>
        <li>Headache Classification Committee of the International Headache Society. ICHD-3, 10.3 Headache attributed to arterial hypertension. <a href="https://ichd-3.org/10-headache-attributed-to-disorder-of-homoeostasis/10-3-headache-attributed-to-arterial-hypertension/" target="_blank" rel="noopener">ichd-3.org</a></li>
        <li>StatPearls. Medication Overuse Headache. <a href="https://www.statpearls.com/point-of-care/24890" target="_blank" rel="noopener">statpearls.com</a></li>
        <li>약학정보원. 게보린정 의약품 정보. <a href="https://health.kr/drug/A11A1270A0060" target="_blank" rel="noopener">health.kr</a></li>
        <li>식품의약품안전처. 감기약 먹을 때 한번 더 확인하세요! 보도자료. 2016.01.07. <a href="https://impfood.mfds.go.kr/CFBBB02F02/getCntntsDetail?cntntsSn=281811" target="_blank" rel="noopener">mfds.go.kr</a></li>
        <li>식품의약품안전처 의약품안전나라. 게보린정 사용상의 주의사항. <a href="https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=197900277" target="_blank" rel="noopener">nedrug.mfds.go.kr</a></li>
        <li>Linde K, Allais G, Brinkhaus B, et al. Acupuncture for the prevention of tension-type headache. <i>Cochrane Database Syst Rev</i>. 2016;4:CD007587. <a href="https://doi.org/10.1002/14651858.CD007587.pub2" target="_blank" rel="noopener">doi.org/10.1002/14651858.CD007587.pub2</a></li>
        <li>Yun JM, Lee SH, Cho JH, Kim KW, Ha IH. The effects of acupuncture on occipital neuralgia: a systematic review and meta-analysis. <i>BMC Complement Med Ther</i>. 2020;20:171. <a href="https://doi.org/10.1186/s12906-020-02955-y" target="_blank" rel="noopener">doi.org/10.1186/s12906-020-02955-y</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224516888900" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-18.html">칼럼 · 목디스크 예방을 위한 5가지 생활습관{ic("chev")}</a></li>
      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>
      <li><a href="column-7.html">칼럼 · 얼굴이 떨리고 저릴 때, 걱정해야 할까요?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL20_URL = 'https://jgkorea8275.co.kr/column-20.html'
COL20_TITLE = "무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법"
COL20_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법", "datePublished": "2026-12-17", "image": ["https://jgkorea8275.co.kr/images/column-20-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-20.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL20_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "무릎 관절염, 꼭 수술해야 하나요?", "item": "https://jgkorea8275.co.kr/column-20.html"}]}

def column20():
    title = COL20_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "퇴행성 무릎 관절염은 나빠지는 속도보다 회복하는 속도가 빠르면 편해지는 '관리하는 병'입니다. 치료 기간, 아플 때 걷기 운동, 무릎에 찬 물, 체중·근력운동·쪼그려 앉기·계단 관리, 한의원 치료와 주사·인공관절 수술을 생각할 때를 정리했습니다."
    toc = [('s1', '나빠지는 속도와 회복하는 속도'), ('s2', '얼마나 치료해야 낫나요?'), ('s3', '아픈데 걷기 운동 해도 되나요?'),
           ('s4', '무릎에 물이 찼다는데, 빼야 하나요?'), ('s5', '집에서 하는 무릎 관리 네 가지'), ('s6', '한의원 치료'),
           ('s7', '주사나 수술은 언제 하나요?'), ('s8', '꼭 기억하세요')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL20_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL20_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-20-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-20-hero.jpg">
<meta property="article:published_time" content="2026-12-17">
<script type="application/ld+json">{json.dumps(COL20_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL20_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 무릎 관절염</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-17">2026.12.17</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('얼마나 치료해야 하는지, 아플 때 걸어도 되는지')}
      {chk('무릎에 찬 물과 집에서 하는 무릎 관리 네 가지')}
      {chk('한의원 치료와 주사·인공관절 수술을 생각할 때')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-20-hero.jpg" alt="무릎 관절염. “원장님, 연골이 닳았다는데요…” 무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복 속도를 높이는 관리법. 소파에 앉아 아픈 무릎을 감싸 쥔 여성" width="743" height="743"></figure>

    <p>안녕하세요, 정관고려한의원 원장 박장우입니다.</p>
    <p>무릎 관절염으로 치료받으시는 분들이 자주 물으시는 질문이 있습니다.</p>
    <p class="quote">"원장님, 연골이 닳았다는데 꼭 수술해야 하나요?"<br>"무릎에 물이 찼다는데, 물을 빼야 하나요?"<br>"아픈데 걷기 운동을 해도 되나요?"<br>"얼마나 치료해야 낫나요?"</p>
    <p>이 질문들 뒤에는 같은 걱정이 숨어 있습니다.</p>
    <p class="lead-quote">'내 무릎, 이제 나빠질 일만 남은 걸까?'</p>
    <p>오늘은 이 질문들에 하나씩 답해 보겠습니다. 먼저 모든 답의 바탕이 되는 이야기부터 시작하겠습니다.</p>

    <h2 id="s1">나빠지는 속도와 회복하는 속도</h2>
    <p>퇴행성 관절염은 나이가 들면서 무릎 관절에 퇴행성 변화가 생기고, 여기에 무리한 사용이나 체중 등의 영향이 더해지면서 진행되는 병입니다.</p>
    <p>여기까지만 들으면 마음이 무거워지실 겁니다. 하지만 우리 몸에는 반대 방향으로 움직이는 힘도 있습니다. 지친 곳을 추스르고 회복하려는 힘, 바로 <b>자생력</b>입니다.</p>
    <p>그러니까 무릎에서는 두 가지 일이 동시에 벌어지고 있는 셈입니다.</p>
    <ul class="dl">
      <li><b>쓰면서 나빠지는 속도</b></li>
      <li><b>몸이 스스로 회복하는 속도</b></li>
    </ul>
    <p>통장과 비슷합니다. 나가는 돈이 많으면 잔고가 줄고, 들어오는 돈이 많으면 잔고가 늘어납니다.</p>
    <p class="key"><b>나빠지는 속도보다 회복하는 속도가 빠르면,<br>무릎은 점차 편해집니다.</b></p>
    <figure class="tall"><img src="images/column-20-speed.jpg" alt="무릎 관절염 — 무릎에서는 두 가지 속도가 함께 움직입니다. 어느 쪽이 더 빠르냐에 따라 무릎이 달라집니다. 점점 아파지는 무릎: 나빠지는 속도가 회복하는 속도보다 빠릅니다. 점차 편해지는 무릎: 회복하는 속도가 나빠지는 속도보다 빠릅니다. 부담은 줄이고: 늘어난 체중 줄이기, 쪼그려 앉지 않기, 계단 피하기, 아플 때 등산 쉬기. 회복은 키우고: 물속에서 걷기, 고정식 자전거, 앉아서 무릎 펴기, 꾸준한 치료" width="743" height="1259" loading="lazy"><figcaption>나빠지는 속도와 회복하는 속도, 어느 쪽이 더 빠르냐에 따라 무릎이 달라집니다</figcaption></figure>
    <p>물론 닳은 연골이 젊을 때처럼 새로 돋아난다는 뜻은 아닙니다. 붓기와 통증이 가라앉고, 무릎을 받치는 근육에 힘이 붙어, 걷고 계단을 오르내리는 일이 수월해진다는 뜻입니다.</p>
    <p>그래서 할 일은 두 가지입니다. <b>무릎에 가는 부담은 줄이고, 회복하는 힘은 키우는 것</b>입니다.</p>

    <h2 id="s2">얼마나 치료해야 낫나요?</h2>
    <p>저는 환자분들께 퇴행성 관절염은 <b>'관리하는 병'</b>이라고 말씀드립니다. 감기처럼 며칠 앓고 끝나는 병이 아니라, 혈압이나 치아처럼 꾸준히 돌보는 쪽에 가깝습니다. 이를 한 번 닦았다고 평생 안 닦아도 되는 것은 아니니까요.</p>
    <p>그렇다고 평생 치료에 매달려야 한다는 말씀은 아닙니다. 많이 아플 때는 치료로 급한 통증부터 줄이고, 편해지면 생활 속 관리로 그 상태를 지켜 가시면 됩니다.</p>
    <p>저희 한의원에서는 통증이 심한 초기에는 대개 일주일에 세 번 정도 치료를 권하고, 무릎 상태에 따라 횟수를 조절합니다. 저희 한의원에 내원하시는 분들을 보면 다음과 같은 경우가 많습니다.</p>
    <ul class="checks">
      <li>{ic("check")}<span>안 좋을 때마다 열 번씩 침을 맞고 가시는 분</span></li>
      <li>{ic("check")}<span>한번 오시면 한두 달 꾸준히 침을 맞고 가시는 분</span></li>
    </ul>
    <p>좋아지면 일주일에 한 번으로 횟수를 줄입니다. 그래도 괜찮으면 치료를 쉬고 그냥 지내시면 됩니다. 그러다 다시 아프면, 그때 또 며칠 이어서 침을 맞으시면 됩니다.</p>
    <p class="key">다시 아프다고 해서 지난 치료가 헛수고였던 것은 아닙니다.<br><b>아플 때 다독이고, 편할 때 지켜 가는 것, 그것이 관리입니다.</b></p>
    <p>참고로 무릎 관절염 환자분들에게 두 달 동안 꾸준히 전침 치료를 한 연구에서는, 통증과 움직임이 개선된 상태가 치료를 마친 뒤에도 몇 달 더 유지되었습니다.<sup>1</sup></p>
    <p>침 치료도 한두 번의 반응만으로 판단하기보다는, 일정 기간 치료하면서 무릎 상태가 어떻게 달라지는지 살펴볼 필요가 있습니다.</p>

    <h2 id="s3">아픈데 걷기 운동 해도 되나요?</h2>
    <p>진료실에서 이 질문을 받으면 저는 늘 이렇게 말씀드립니다.</p>
    <p class="key"><b>아플 때는 당분간 쉬면서 치료받으시고,<br>나아지면 서서히 다시 걸으세요.</b></p>
    <p>평소에 매일 한 시간 이상 걷기 운동 하시던 분이, 아플 때도 평소처럼 무리해서 걸으려고 하시면 안 됩니다. 건강할 때는 거뜬하던 한 시간도, 아픈 무릎에는 무리가 됩니다. 회복할 틈을 주지 않고 계속 걸으면, 나빠지는 속도가 회복하는 속도를 앞지르게 됩니다.</p>
    <p>쉬라는 말씀이 가만히 누워만 계시라는 뜻은 아닙니다. 운동 삼아 걷는 것을 잠시 멈추시고, 집 안에서 움직이는 정도의 생활은 하셔도 됩니다. 허벅지 힘이 빠질까 걱정되시면, 아래에서 소개하는 의자에 앉아서 무릎 펴기를 아프지 않은 만큼만 해 보세요.</p>
    <div class="qbox qgreen">
      <p class="qbox-h">나아지면 이렇게 다시 시작하세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>통증이 가라앉으면 평지를 10분 정도 걷는 것부터 시작하세요.</span></li>
        <li>{ic("check")}<span>며칠 걸어 보고 괜찮으면 조금씩 늘리세요.</span></li>
        <li>{ic("check")}<span>쿠션 있는 신발을 신고, 내리막길과 계단은 피하세요.</span></li>
        <li>{ic("check")}<span>걷고 나서 2시간이 지나도 걷기 전보다 더 아프거나 다음 날 더 부으면, 그날은 많이 걸으신 겁니다.<sup>2</sup> 다음번에는 운동량을 줄이세요.</span></li>
      </ul>
    </div>
    <p>통증이 가라앉은 뒤의 걷기는 무릎에 좋은 운동입니다. 무릎 관절염이 있는 분들을 몇 년 동안 지켜본 연구에서도, 운동 삼아 걷는 분들이 걷지 않는 분들보다 무릎 통증이 새로 생기는 일이 적었습니다.<sup>3</sup> 운동이 통증을 줄이고 움직임을 개선한다는 연구도 많이 나와 있습니다.<sup>4</sup></p>
    <p>그러니 걷기를 그만두시는 것이 아니라, <b>잠시 쉬었다가 다시 시작하시는 겁니다.</b></p>

    <h2 id="s4">무릎에 물이 찼다는데, 빼야 하나요?</h2>
    <p>무릎 안에는 원래 관절을 부드럽게 해 주는 물(관절액)이 조금 있습니다. 관절 안이 자극을 받아 염증이 생기면 이 물이 평소보다 많아집니다. 이것을 "물이 찼다"고 합니다.</p>
    <p class="key"><b>물은 원인이 아니라 결과입니다.</b><br>불이 나서 연기가 나는 것과 같습니다.</p>
    <h3 class="sub-h">꼭 빼지 않아도 될 때</h3>
    <p>퇴행성 관절염 때문에 물이 찬 것으로 확인되었고, 조금 부었지만 무릎을 굽히고 펴는 데 큰 불편이 없다면, 무리하지 않고 염증을 가라앉히면서 지켜보셔도 됩니다.<sup>5</sup></p>
    <h3 class="sub-h">빼는 것이 나을 때</h3>
    <p>무릎이 팽팽하게 부어 굽히기 힘들고 아프다면, 물을 빼는 편이 훨씬 편합니다.<sup>5</sup> 이때는 정형외과에서 빼시면 됩니다.</p>
    <p>"한번 빼면 자꾸 찬다"는 말이 있지만, 물을 빼서 다시 차는 것이 아니라 염증이 남아 있어서 다시 차는 것입니다.<sup>5</sup> 그래서 물을 뺀 뒤에도 무릎을 쉬게 하고 염증을 다스리셔야 합니다.</p>
    <div class="qbox qalert">
      <p class="qbox-h">이럴 때는 바로 병원에 가세요</p>
      <ul class="checks">
        <li>{ic("check")}<span>무릎이 갑자기 심하게 붓고 뜨겁고 아플 때: 세균 감염이나 통풍일 수 있으니 당일 진료를 받으세요. 세균 감염이 있어도 열이 나지 않는 경우가 있습니다.</span></li>
        <li>{ic("check")}<span>열이 나거나 오한이 있을 때: 기다리지 말고 바로 응급 진료를 받으셔야 합니다.</span></li>
        <li>{ic("check")}<span>다친 뒤 갑자기 부었을 때, 물이 한두 달 넘게 계속 차 있을 때: 원인을 꼭 확인하셔야 합니다.<sup>5</sup></span></li>
      </ul>
    </div>

    <h2 id="s5">집에서 꼭 하셔야 할 무릎 관리 네 가지</h2>
    <p>치료실에 계시는 시간보다 집에서 지내는 시간이 훨씬 깁니다. 무릎의 앞날은 이 네 가지에 달려 있다고 해도 지나치지 않습니다.</p>
    <h3 class="sub-h">① 체중이 많이 나가신다면 줄이세요</h3>
    <p>몸무게 1kg을 빼면, 걸을 때 무릎이 받는 힘은 한 걸음마다 약 4kg 줄어듭니다.<sup>6</sup> 3kg만 빼도 한 걸음에 약 12kg입니다. 하루에 몇천 걸음을 걸으니, 무릎 입장에서는 큰 짐을 덜어내는 셈입니다.</p>
    <p>한꺼번에 많이 빼려고 하지 마세요. 저녁밥 두세 숟가락 덜기, 믹스커피 한 잔 줄이기처럼 작은 것부터 시작하시면 됩니다.</p>
    <p class="note">다만 마른 편인 분은 체중을 더 빼지 마세요. 잘 챙겨 드시면서 허벅지 근육을 지키는 것이 먼저입니다.</p>
    <h3 class="sub-h">② 무릎에 체중이 덜 실리는 근력운동을 하세요</h3>
    <p>허벅지 앞쪽 근육(대퇴사두근)은 무릎의 충격을 받아 주는 완충 장치입니다. 무릎에 체중을 덜 실으면서 이 근육을 키우는 운동이 세 가지 있습니다.</p>
    <ul class="dl">
      <li><b>물속에서 걷기</b>물이 몸을 띄워 주어 무릎 부담이 크게 줄어듭니다. 허리에서 가슴 높이 물에서 천천히 걸으세요. 무릎 관절염의 통증을 줄이는 데 도움이 된다는 연구가 있습니다.<sup>7</sup></li>
      <li><b>고정식 자전거 타기</b>체중은 안장이 받아 주고 다리는 움직입니다.<sup>8</sup> 페달이 맨 아래에 왔을 때 무릎이 살짝 굽혀질 만큼 안장을 높이고, 가볍게 돌리세요. 안장이 낮으면 무릎이 많이 꺾여 오히려 아플 수 있습니다.</li>
      <li><b>의자에 앉아서 무릎 펴기 (좌식 무릎 신전 운동)</b>의자에 깊숙이 앉아 한쪽 무릎을 천천히 펴고, 허벅지에 힘을 준 채 5초 버텼다가 천천히 내립니다. 양쪽 10번씩, 하루 두세 번이면 됩니다. 처음에는 모래주머니 같은 무게는 달지 마시고, 끝까지 펼 때 아프면 아프지 않은 데까지만 펴세요.</li>
    </ul>
    <figure class="tall"><img src="images/column-20-exercise.jpg" alt="세 컷 그림. 수영장 물속에서 걷는 여성, 고정식 자전거를 타는 여성, 의자에 앉아 한쪽 무릎을 펴는 여성" width="743" height="1115" loading="lazy"><figcaption>물속에서 걷기(위), 고정식 자전거 타기(가운데), 의자에 앉아서 무릎 펴기(아래)</figcaption></figure>
    <h3 class="sub-h">③ 쪼그려 앉지 마세요</h3>
    <p>쪼그려 앉으면 무릎이 깊이 꺾이면서 관절이 강하게 눌립니다. 쪼그리거나 무릎을 꿇고 오래 일하는 분들에게 무릎 관절염이 더 많다는 연구도 있습니다.<sup>9</sup></p>
    <ul class="checks">
      <li>{ic("check")}<span>밭일할 때는 엉덩이에 다는 작업 의자를 쓰세요.</span></li>
      <li>{ic("check")}<span>걸레질은 손걸레 대신 밀대로 하세요.</span></li>
      <li>{ic("check")}<span>나물은 바닥 대신 식탁에 앉아 다듬으세요.</span></li>
      <li>{ic("check")}<span>방바닥 대신 소파와 침대를, 양반다리 대신 의자를 쓰세요.</span></li>
    </ul>
    <figure class="tall"><img src="images/column-20-squat.jpg" alt="무릎 관절염 — 무릎을 괴롭히는 습관, 이렇게 바꿔 보세요. 한꺼번에 말고, 하나씩만 바꾸셔도 됩니다. ✕ 쪼그려 앉아 밭일하기 → ○ 작업 의자에 앉아 일하기. ✕ 바닥에 엎드려 손걸레질 → ○ 서서 밀대로 닦기. ✕ 바닥에서 나물 다듬기 → ○ 식탁에 앉아 다듬기. ✕ 방바닥에 양반다리 → ○ 의자나 소파에 앉기. ✕ 운동 삼아 계단 오르내리기 → ○ 승강기 타고 평지 걷기. ✕ 아픈데 참고 등산하기 → ○ 다 가라앉을 때까지 쉬기. 계단을 꼭 이용해야 한다면: 올라갈 때는 안 아픈 다리부터, 내려갈 때는 아픈 다리부터 난간을 잡고 천천히" width="743" height="1085" loading="lazy"><figcaption>무릎을 괴롭히는 습관, 이렇게 바꿔 보세요</figcaption></figure>
    <h3 class="sub-h">④ 계단은 피하고, 아플 때는 등산도 쉬세요</h3>
    <p>계단 오르기가 건강에 좋다는 이야기를 많이 들으셨을 겁니다. 무릎이 튼튼한 분에게는 맞는 말이지만, 관절염으로 아픈 무릎에는 짐이 됩니다.</p>
    <p>특히 내려갈 때가 문제입니다. 계단을 내려갈 때는 몸무게의 몇 배나 되는 힘이 무릎에 실립니다.<sup>2</sup></p>
    <ul class="checks">
      <li>{ic("check")}<span>운동 삼아 계단을 오르내리지 마시고, 엘리베이터나 에스컬레이터를 타세요.</span></li>
      <li>{ic("check")}<span>어쩔 수 없이 계단을 이용할 때는 난간을 잡고 한 칸씩 천천히 가세요. 올라갈 때는 안 아픈 다리부터, 내려갈 때는 아픈 다리부터 내디디면 한결 수월합니다.</span></li>
      <li>{ic("check")}<span>무릎이 아프거나 부었을 때는 등산을 쉬세요. 산은 올라간 만큼 내려와야 하고, 긴 내리막길은 계단을 계속 내려가는 것과 비슷합니다.</span></li>
      <li>{ic("check")}<span>통증이 가라앉으면 평평한 공원길부터 걸어 보시고, 괜찮으면 낮고 완만한 산길을 등산 스틱을 짚고 다녀오세요.</span></li>
    </ul>

    <h2 id="s6">한의원에서는 이렇게 치료합니다</h2>
    <p>한방 치료의 목표는 <b>회복하는 속도를 높여 주는 것</b>입니다. 통증과 염증을 가라앉히고, 굳은 근육을 풀고, 혈액순환을 도와 몸이 스스로 회복할 여건을 만들어 드립니다.</p>
    <ul class="dl">
      <li><b>침 · 전침</b>바로 누워 무릎 밑에 베개를 받친 편안한 자세로 침을 맞으십니다. 무릎 주변의 굳은 근육을 풀고 통증을 줄입니다. 전침은 침에 약한 전기 자극을 더해 진통 효과를 높입니다.</li>
      <li><b>봉침 · 약침</b>정제한 봉독이나 한약 추출물을 소량 주입해 통증과 염증을 다스립니다. 봉침은 알레르기를 잘 일으키는 성분을 걸러 낸 정제 봉독(SBV)을 씁니다. 다만 정제 봉독도 드물게 심한 알레르기 반응을 일으킬 수 있습니다. 벌에 쏘이거나 봉침을 맞고 온몸에 두드러기가 나거나 숨이 찼던 적이 있다면 꼭 미리 말씀해 주세요.</li>
      <li><b>전자뜸 · 온찜질</b>무릎을 따뜻하게 데워 뻣뻣함을 풀고 혈액순환을 돕습니다. 무릎이 붓고 뜨거울 때는 피합니다.</li>
      <li><b>습식 부항</b>아픈 부위에 가볍게 사혈한 뒤 부항을 붙여, 그 자리의 순환과 회복을 돕습니다.</li>
      <li><b>물리치료 (간섭파)</b>부드러운 전기 자극으로 통증을 줄이고 긴장한 근육을 풀어 줍니다.</li>
      <li><b>한약</b>무릎 관절에 도움을 주는 한약재를 쓰되, 환자분의 체력과 소화 상태, 드시는 약까지 함께 살펴 처방합니다.</li>
    </ul>
    <p>이러한 치료를 모두 일률적으로 시행하는 것은 아닙니다. 환자마다 무릎 상태와 통증의 정도를 살펴, 그에 맞는 치료를 선택하고 조합합니다.</p>
    <figure class="tall"><img src="images/column-20-treatment.jpg" alt="두 컷 그림. 위: 무릎 밑에 베개를 받치고 바로 누운 환자의 무릎을 한의사가 손으로 살펴보는 모습. 아래: 같은 자세로 무릎 주변에 침을 맞고 있는 모습" width="743" height="929" loading="lazy"><figcaption>무릎 밑에 베개를 받치고 바로 누운 자세로 무릎을 살펴보고(위), 침을 놓습니다(아래)</figcaption></figure>
    <p>침 치료가 무릎 관절염의 통증을 줄이고 움직임을 개선하는 데 도움이 된다는 연구는 여럿 나와 있습니다.<sup>10</sup> 정제 봉독으로도 통증이 줄었다는 임상시험이 있습니다.<sup>11</sup></p>
    <p>물론 이런 치료가 닳은 연골을 되돌린다는 뜻은 아닙니다. 다만 치료 효과에 대해서는 앞으로 더 체계적인 연구가 뒷받침되어야 합니다.</p>

    <h2 id="s7">그럼 주사나 수술은 언제 하나요?</h2>
    <h3 class="sub-h">주사의 도움을 받아도 좋을 때</h3>
    <p>저는 되도록 몸이 스스로 회복하는 쪽을 먼저 권합니다. 하지만 통증이 심해 걷기조차 힘들거나, 쉬지 못하고 일을 하셔야 하는 분이라면 주사의 도움을 받으셔도 됩니다.</p>
    <p>흔히 맞으시는 주사는 두 가지인데요. 역할이 서로 다릅니다.</p>
    <ul class="dl">
      <li><b>스테로이드 주사 (뼈주사)</b>심하게 붓고 아플 때 빠르게 듣습니다. 하지만 석 달 간격으로 2년 동안 되풀이해 맞은 연구에서는 연골이 더 얇아졌다는 결과가 있습니다.<sup>12</sup> 급할 때 짧게 쓰는 약으로 생각하시고, 횟수는 꼭 의사와 상의하세요.</li>
      <li><b>연골주사 (히알루론산)</b>이름 때문에 연골이 생긴다고 여기기 쉽지만, 연골을 새로 만드는 주사는 아닙니다. 편해졌다는 분도 계시지만, 연구를 모아 보면 평균적인 효과는 크지 않았습니다.<sup>13</sup></li>
    </ul>
    <h3 class="sub-h">수술은 사진만 보고 정하지 않습니다</h3>
    <p class="quote">"연골이 닳았다는데 꼭 수술해야 하나요?"</p>
    <p>이제 첫 질문에 답할 차례입니다.</p>
    <p class="key"><b>연골이 닳았다고 해서 모두 수술해야 하는 것은 아닙니다.</b></p>
    <p>엑스레이상 손상이 심해 보여도 일상생활을 무리 없이 하시는 분이 있는 반면, 영상 소견은 양호한데도 통증을 크게 느끼시는 분도 있습니다. 따라서 엑스레이 결과만 단편적으로 보고 수술 여부를 판단해서는 안 됩니다.<sup>14</sup></p>
    <p>인공관절 수술은 대개 다음과 같은 경우에 생각해 봅니다.<sup>15</sup></p>
    <ol class="steps">
      <li>엑스레이에서 관절염이 많이 진행되었고</li>
      <li>약물, 주사, 침, 운동 치료 등을 몇 달 이상 꾸준히 받았는데도</li>
      <li>통증이 계속되고 일상생활이 많이 불편할 때</li>
    </ol>
    <p>건강보험 급여 기준에서도 비슷한 기준을 두고 있습니다. 퇴행성 관절염으로 무릎 관절 전체를 인공관절로 바꾸는 수술(전치환술)은 다음 조건을 갖추었을 때 인정됩니다.<sup>16</sup></p>
    <ul class="checks">
      <li>{ic("check")}<span>석 달 이상 비수술적 치료를 받았는데도 통증과 불편이 이어질 때</span></li>
      <li>{ic("check")}<span>검사에서 연골이 닳아 없어진 것이 확인되고, 다른 수술로는 치료하기 어려울 때</span></li>
      <li>{ic("check")}<span>엑스레이상 관절염이 만 65세 이상은 3단계 이상, 만 60~64세는 가장 심한 4단계일 때</span></li>
    </ul>
    <p>이 조건에 맞지 않더라도, 꼭 필요한 경우에는 환자 상태에 따라 인정되기도 합니다. 인공관절에도 수명이 있어 가급적 65세 이후에 수술을 권하는 경우가 많습니다.<sup>15</sup></p>
    <figure class="tall"><img src="images/column-20-surgery.jpg" alt="무릎 관절염 — 수술은 대개 이럴 때 생각해 봅니다. 연골이 닳았다고 모두 수술하는 것은 아닙니다. 1 엑스레이에서 관절염이 많이 진행되었고, 2 약·주사·침·운동 치료를 몇 달 이상 꾸준히 받았는데도, 3 통증이 계속되고 일상생활이 많이 불편할 때. 이런 상황이고, 본인이 원하시면 정형외과에서 수술을 상의하세요. 이럴 때는 정형외과 진료를 먼저 받으세요: 아파서 밤잠을 깰 때, 다리가 눈에 띄게 휠 때, 무릎이 걸려 펴지지 않을 때. 갑자기 심하게 붓고 뜨겁고 아프면 당일 진료, 열이나 오한까지 있으면 바로 응급 진료. ※ 진단을 대신하지 않는 안내입니다." width="743" height="1199" loading="lazy"><figcaption>수술은 대개 이럴 때 생각해 봅니다</figcaption></figure>
    <p>저 역시 침 치료와 운동, 필요한 경우 주사 치료까지 받아 보았는데도 일상생활이 많이 불편하신 분께는 수술 상담을 권해 드립니다.</p>
    <p class="key">수술은 치료에 실패해서 받는 벌이 아닙니다.<br><b>다시 걷기 위한 또 하나의 방법입니다.</b></p>
    <p>잘 걷지 못하는 시간이 길어지면 다리 근육이 빠지고 몸 전체가 약해지니, 꼭 필요할 때는 너무 미루지 마세요.</p>
    <p class="key alert"><b>밤잠을 깰 만큼 아프거나, 다리가 눈에 띄게 휘거나, 무릎이 걸려 잘 펴지지 않는다면</b><br>정형외과 진료를 먼저 받아 보셔야 합니다.</p>

    <h2 id="s8">꼭 기억하세요</h2>
    <ol class="steps">
      <li><b>퇴행성 관절염은 관리하는 병입니다.</b><br>나빠지는 속도보다 회복하는 속도가 빠르면 무릎은 편해집니다.</li>
      <li><b>체중이 많이 나가신다면, 1kg만 빼도 걸을 때마다 무릎은 약 4kg 가벼워집니다.</b><br>물속 걷기, 고정식 자전거, 앉아서 무릎 펴기로 허벅지 힘을 키우세요. 쪼그려 앉기와 계단은 피하고, 아플 때는 걷기 운동과 등산도 잠시 쉬세요.</li>
      <li><b>수술은 사진만 보고 정하지 않습니다.</b><br>충분히 치료했는데도 일상이 많이 불편하다면, 수술도 하나의 방법으로 상의해 보세요.</li>
    </ol>
    <p class="key">무릎은 평생 우리를 원하는 곳까지 데려다준 고마운 관절입니다.<br>오늘 저녁 텔레비전을 보실 때, <b>의자에 앉아 무릎을 천천히 열 번만 펴 보세요.</b><br>회복하는 속도는 그렇게 조금씩 빨라집니다.</p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>Tu JF, Yang JW, Shi GX, et al. Efficacy of intensive acupuncture versus sham acupuncture in knee osteoarthritis: a randomized controlled trial. <i>Arthritis Rheumatol</i>. 2021;73(3):448–458. <a href="https://doi.org/10.1002/art.41584" target="_blank" rel="noopener">doi.org/10.1002/art.41584</a></li>
        <li>김진구. 무릎이 계절을 먼저 안다, 걷는 힘을 지키는 관절염 치료 사용 설명서. 경기도 소식지. 2026.11. <a href="https://www.gg.go.kr/myggd/vol209/3_2.php" target="_blank" rel="noopener">gg.go.kr</a></li>
        <li>Lo GH, Vinod S, Richard MJ, et al. Association between walking for exercise and symptomatic and structural progression in individuals with knee osteoarthritis. <i>Arthritis Rheumatol</i>. 2022;74(10):1660–1667. <a href="https://doi.org/10.1002/art.42241" target="_blank" rel="noopener">doi.org/10.1002/art.42241</a></li>
        <li>Lawford BJ, Hall M, Hinman RS, et al. Exercise for osteoarthritis of the knee. <i>Cochrane Database Syst Rev</i>. 2024;12:CD004376. <a href="https://doi.org/10.1002/14651858.CD004376.pub4" target="_blank" rel="noopener">doi.org/10.1002/14651858.CD004376.pub4</a></li>
        <li>코메디닷컴. 무릎에 물이 차 있으면 빼야 하나? [스포츠의학 명의 왕준호의 무릎이야기]. 2021.11.01. <a href="https://kormedi.com/1363334/" target="_blank" rel="noopener">kormedi.com</a></li>
        <li>Messier SP, Gutekunst DJ, Davis C, DeVita P. Weight loss reduces knee-joint loads in overweight and obese older adults with knee osteoarthritis. <i>Arthritis Rheum</i>. 2005;52(7):2026–2032. <a href="https://doi.org/10.1002/art.21139" target="_blank" rel="noopener">doi.org/10.1002/art.21139</a></li>
        <li>Bartels EM, Juhl CB, Christensen R, et al. Aquatic exercise for the treatment of knee and hip osteoarthritis. <i>Cochrane Database Syst Rev</i>. 2016;3:CD005523. <a href="https://doi.org/10.1002/14651858.CD005523.pub3" target="_blank" rel="noopener">doi.org/10.1002/14651858.CD005523.pub3</a></li>
        <li>Luan L, Bousie J, Pranata A, Adams R, Han J. Stationary cycling exercise for knee osteoarthritis: a systematic review and meta-analysis. <i>Clin Rehabil</i>. 2021;35(4):522–533. <a href="https://doi.org/10.1177/0269215520971795" target="_blank" rel="noopener">doi.org/10.1177/0269215520971795</a></li>
        <li>Wang X, Perry TA, Arden N, et al. Occupational risk in knee osteoarthritis: a systematic review and meta-analysis of observational studies. <i>Arthritis Care Res</i>. 2020;72(9):1213–1223. <a href="https://doi.org/10.1002/acr.24333" target="_blank" rel="noopener">doi.org/10.1002/acr.24333</a></li>
        <li>Liu CY, Duan YS, Zhou H, et al. Clinical effect and contributing factors of acupuncture for knee osteoarthritis: a systematic review and pairwise and exploratory network meta-analysis. <i>BMJ Evid Based Med</i>. 2024;29(6):374–384. <a href="https://doi.org/10.1136/bmjebm-2023-112626" target="_blank" rel="noopener">doi.org/10.1136/bmjebm-2023-112626</a></li>
        <li>Conrad VJ, Hazan LL, Latorre AJ, Jakubowska A, Kim CMH. Efficacy and safety of honey bee venom (Apis mellifera) dermal injections to treat osteoarthritis knee pain and physical disability: a randomized controlled trial. <i>J Altern Complement Med</i>. 2019;25(8):845–855. <a href="https://doi.org/10.1089/acm.2019.0121" target="_blank" rel="noopener">doi.org/10.1089/acm.2019.0121</a></li>
        <li>McAlindon TE, LaValley MP, Harvey WF, et al. Effect of intra-articular triamcinolone vs saline on knee cartilage volume and pain in patients with knee osteoarthritis: a randomized clinical trial. <i>JAMA</i>. 2017;317(19):1967–1975. <a href="https://doi.org/10.1001/jama.2017.5283" target="_blank" rel="noopener">doi.org/10.1001/jama.2017.5283</a></li>
        <li>Pereira TV, Jüni P, Saadat P, et al. Viscosupplementation for knee osteoarthritis: systematic review and meta-analysis. <i>BMJ</i>. 2022;378:e069722. <a href="https://doi.org/10.1136/bmj-2022-069722" target="_blank" rel="noopener">doi.org/10.1136/bmj-2022-069722</a></li>
        <li>Bedson J, Croft PR. The discordance between clinical and radiographic knee osteoarthritis: a systematic search and summary of the literature. <i>BMC Musculoskelet Disord</i>. 2008;9:116. <a href="https://doi.org/10.1186/1471-2474-9-116" target="_blank" rel="noopener">doi.org/10.1186/1471-2474-9-116</a></li>
        <li>국민건강보험공단. 건강보험 웹진 2023년 12월호(무릎관절염 편). <a href="https://www.nhis.or.kr/static/alim/paper/oldpaper/202312/sub/section1_3.html" target="_blank" rel="noopener">nhis.or.kr</a></li>
        <li>보건복지부 고시 제2023-242호. 요양급여의 적용기준 및 방법에 관한 세부사항: 인공관절치환술-전치환-슬관절의 급여기준.</li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224520298555" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네 가지 요인{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

COL21_URL = 'https://jgkorea8275.co.kr/column-21.html'
COL21_TITLE = "부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요? — 부항 자국이 생기는 이유와 흔한 오해"
COL21_LD = {"@context": "https://schema.org", "@type": "Article", "headline": "부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요? — 부항 자국이 생기는 이유와 흔한 오해", "datePublished": "2026-12-18", "image": ["https://jgkorea8275.co.kr/images/column-21-hero.jpg"], "mainEntityOfPage": "https://jgkorea8275.co.kr/column-21.html", "author": {"@type": "Person", "name": "박장우", "jobTitle": "한의학박사, 한방재활의학과 전문의"}, "publisher": {"@type": "Organization", "name": "정관고려한의원", "logo": {"@type": "ImageObject", "url": "https://jgkorea8275.co.kr/favicon.png"}}}
COL21_CRUMB = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "정관고려한의원", "item": "https://jgkorea8275.co.kr/"},
    {"@type": "ListItem", "position": 2, "name": "칼럼 및 에세이", "item": "https://jgkorea8275.co.kr/#column"},
    {"@type": "ListItem", "position": 3, "name": "부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요?", "item": "https://jgkorea8275.co.kr/column-21.html"}]}

def column21():
    title = COL21_TITLE.replace('"', '&quot;')
    title_plain = title
    title_attr = title
    desc = "부항 자국이 검붉다는 이유만으로 몸 상태가 나쁘다고 판단할 수는 없습니다. 부항 자국이 생기는 원리, 건식부항과 습식부항의 차이, 습식부항에서 나온 피가 '나쁜 피'가 아닌 이유, 알맞은 부항 시간, 부항이 도움이 되는 경우와 집에서 사혈부항을 하면 안 되는 이유를 정리했습니다."
    toc = [('s1', '펠프스의 어깨에 남은 동그란 자국'), ('s2', '부항 자국은 왜 생길까요?'), ('s3', '건식부항과 습식부항'),
           ('s4', '습식부항에서 나온 피는 나쁜 피인가요?'), ('s5', '부항은 오래 붙일수록 좋을까요?'), ('s6', '부항은 어디에 도움이 될까요?'),
           ('s7', '집에서 피를 내는 부항은 하지 마세요'), ('s8', '마치며')]
    chk = lambda t: f'<li>{ic("check")}<span>{t}</span></li>'
    toc_html = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title_plain} | 칼럼 | 정관고려한의원</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171511">
<link rel="canonical" href="{COL21_URL}">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="alternate" type="application/rss+xml" title="정관고려한의원 칼럼·에세이" href="https://jgkorea8275.co.kr/rss.xml">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="정관고려한의원">
<meta property="og:title" content="{title_attr} | 정관고려한의원 칼럼">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{COL21_URL}">
<meta property="og:image" content="https://jgkorea8275.co.kr/images/column-21-hero.jpg">
<meta property="og:image:width" content="743">
<meta property="og:image:height" content="743">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://jgkorea8275.co.kr/images/column-21-hero.jpg">
<meta property="article:published_time" content="2026-12-18">
<script type="application/ld+json">{json.dumps(COL21_LD, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(COL21_CRUMB, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={VER}">
</head>'''

    body = f'''<body class="has-dock">
{SPRITE}
{header('index.html')}
<div class="cbanner">
  <img src="images/column-banner.jpg" alt="" width="1600" height="900">
  <div class="wrap"><p class="ttl">건강 칼럼</p><p>진료실에서 자주 받는 질문을 쉽게 풀어 씁니다.</p></div>
</div>
<main class="art column">
  <a class="back" href="index.html#column">{ic("back")}목록으로</a>
  <header class="art-head">
    <span class="chip">칼럼 · 부항요법</span>
    <h1>{title}</h1>
    
    <p class="art-meta"><span><time datetime="2026-12-18">2026.12.18</time></span><span>정관고려한의원 건강 칼럼</span></p>
  </header>

  <section class="sum" aria-labelledby="sum-h">
    <h2 id="sum-h">이 글에서 알 수 있는 내용</h2>
    <ul>
      {chk('부항 자국이 생기는 이유와 색깔의 의미')}
      {chk('건식부항과 습식부항의 차이, 습식부항에서 나온 피')}
      {chk('알맞은 부항 시간과 집에서 사혈부항을 하면 안 되는 이유')}
    </ul>
    <details class="toc"><summary>목차 보기{ic("down")}</summary><ol>{toc_html}</ol></details>
  </section>

  <div class="prose" data-size="0">
    <figure><img src="images/column-21-hero.jpg" alt="부항요법. “원장님, 여기는 왜 이렇게 시커멓게 됐어요?” 부항 자국이 진하면 나쁜 피가 많은 걸까요? — 부항요법(附缸療法), 자국이 생기는 이유와 흔한 오해. 거울에 비친 어깨의 부항 자국을 보고 놀란 여성" width="743" height="743"></figure>

    <p>안녕하세요, 정관고려한의원 원장 박장우입니다.</p>
    <p>부항을 떼고 거울을 보신 환자분이 깜짝 놀라 물으십니다.</p>
    <p class="lead-quote">"원장님, 여기는 왜 이렇게 시커멓게 됐어요? 나쁜 피가 많이 쌓여 있어서 그런가요?"</p>
    <figure class="tall"><img src="images/column-21-mirror.jpg" alt="거울 앞에서 옷깃을 내리고 어깨에 남은 검붉은 부항 자국을 보며 놀란 여성" width="743" height="929" loading="lazy"></figure>
    <p>예전부터 부항 자국이 검게 올라오면 어혈이 많다는 말을 들어 오셨으니 걱정되실 수 있습니다.</p>
    <p class="key">결론부터 말씀드리면,<br><b>부항 자국이 검붉다는 이유만으로 몸 상태가 더 나쁘거나 병이 깊다고 판단할 수는 없습니다.</b></p>
    <p>부항 자국은 왜 생기는지, 습식부항에서 나오는 피는 무엇인지 하나씩 말씀드리겠습니다.</p>

    <h2 id="s1">펠프스의 어깨에 남은 동그란 자국</h2>
    <p>2016년 리우 올림픽을 기억하시나요? 수영 선수 마이클 펠프스의 어깨와 등에 동그란 자국이 여러 개 보이면서 화제가 됐습니다. 바로 부항을 붙였던 자리였습니다.</p>
    <figure><img src="images/column-21-phelps.jpg" alt="접영으로 물살을 가르는 마이클 펠프스. 어깨와 등에 동그란 부항 자국이 보입니다" width="743" height="495" loading="lazy"><figcaption>2016년 리우 올림픽의 마이클 펠프스<br>사진: Fernando Frazão/Agência Brasil, <a href="https://creativecommons.org/licenses/by/3.0/br/deed.en" target="_blank" rel="noopener">CC BY 3.0 BR</a></figcaption></figure>
    <p>우리에게는 익숙한 부항 자국이지만, 처음 보는 사람들은 "저게 뭐지?" 하고 궁금해했습니다.</p>
    <p>부항은 한자로 붙일 부(附), 항아리 항(缸)을 씁니다. 말 그대로 몸에 작은 항아리를 붙이는 치료입니다.</p>
    <p>부항컵을 피부에 대고 공기를 빼내면 피부가 컵 안쪽으로 볼록하게 당겨집니다. 마사지가 바깥에서 안쪽으로 누르는 치료라면, 부항은 반대로 <b>피부와 그 아래 조직을 위로 당기는 치료</b>입니다.</p>
    <figure class="tall"><img src="images/column-21-mechanism.jpg" alt="네 컷 그림. 위: 손가락으로 피부를 누르는 마사지와 손가락을 뗀 뒤의 피부. 아래: 부항컵이 피부를 위로 당기는 모습과 컵을 뗀 뒤 피부 아래 혈관에 피가 다시 도는 모습" width="743" height="929" loading="lazy"><figcaption>마사지(위)와 부항(아래). 왼쪽은 자극하는 동안, 오른쪽은 자극을 푼 뒤</figcaption></figure>
    <p>누르든 당기든, 자극을 받은 피부에서는 혈류가 달라집니다. 마사지를 받으면 그 부위 피부의 혈류가 늘어납니다.<sup>1</sup></p>
    <p>부항은 조금 다릅니다. 컵을 붙여 두는 동안에는 오히려 그 자리의 피가 잘 드나들지 못합니다. 그러다 컵을 떼면 잠시 멈췄던 피가 한꺼번에 다시 들어오면서, <b>몇 분 사이 피부 혈류가 평소의 몇 배까지 늘었다가 서서히 돌아옵니다.</b><sup>2</sup></p>

    <h2 id="s2">부항 자국은 왜 생길까요?</h2>
    <p>피부가 당겨지면 피부의 가는 혈관에서 피가 조금씩 새어 나와 피부 아래에 고일 수 있습니다. 그러면 동그란 자국이 남는데, 어딘가에 부딪혀 멍이 드는 것과 비슷한 원리입니다.</p>
    <p>자국의 색깔은 컵을 당기는 힘과 붙여 둔 시간, 피부와 혈관의 상태 등에 따라 달라집니다. 같은 사람이라도 등과 어깨의 색이 다르게 올라오기도 합니다.</p>
    <p>피부가 얇거나 멍이 잘 드는 분, 피가 잘 굳지 않게 하는 약을 드시는 분은 자국이 더 진하게 남을 수 있습니다. 자국은 대개 며칠에서 1~2주 사이에 서서히 옅어집니다.</p>
    <p>한의학에서는 예로부터 부항을 붙인 뒤 나타나는 피부의 색깔과 반응을 몸의 상태를 살피는 데 참고해 왔습니다. 자국의 색깔과 체질의 관계를 살펴본 연구도 있는데, 뚜렷한 관련은 찾지 못했습니다.<sup>3</sup></p>
    <p class="key">부항 자국은 컵을 당기는 힘과 시간, 피부와 혈관의 상태에 따라서도 달라집니다.<br><b>자국의 색깔 하나만 보고 몸이 얼마나 나쁜지, 병이 얼마나 깊은지 판단할 수는 없습니다.</b></p>

    <h2 id="s3">건식부항과 습식부항은 무엇이 다른가요?</h2>
    <p>부항은 크게 건식부항과 습식부항으로 나눕니다.</p>
    <figure class="tall"><img src="images/column-21-drywet.jpg" alt="두 컷 그림. 위: 엎드린 환자의 등에 한의사가 부항컵 여러 개를 붙이는 건식부항. 아래: 등의 좁은 부위에 부항컵 두 개를 붙인 습식부항" width="743" height="929" loading="lazy"><figcaption>건식부항(위)과 습식부항(아래)</figcaption></figure>
    <h3 class="sub-h">건식부항: 넓은 부위를 부드럽게</h3>
    <p>건식부항은 피부에 상처를 내지 않고 컵을 붙이는 방법입니다. 컵을 떼고 나면 동그란 자국이 남을 수 있지만, 피가 밖으로 나오지는 않습니다.</p>
    <p>저는 주로 등이나 어깨, 허리처럼 넓은 부위가 뻐근하고 뭉쳐 있을 때 건식부항을 사용합니다. 넓은 부위에 부드럽게 자극을 주어 혈액과 림프의 순환을 돕고, 뻐근한 통증을 덜어 주려는 목적입니다.</p>
    <h3 class="sub-h">습식부항: 아픈 부위를 집중적으로</h3>
    <p>습식부항은 피부를 작은 침으로 가볍게 찌른 뒤 컵을 붙여 소량의 피를 내는 방법입니다. 흔히 <b>사혈부항</b>이라고도 합니다.</p>
    <p>저는 아픈 곳이 좁은 부위에 집중되어 있거나, 치료하고자 하는 부위에 집중적으로 혈액순환을 도와 회복력을 끌어올리고자 할 때 습식부항을 주로 활용합니다. 삐거나 부딪혀 붓고 멍이 든 부위를 치료할 때도 습식부항을 활용합니다.</p>

    <h2 id="s4">습식부항에서 나온 피는 '나쁜 피'인가요?</h2>
    <p>습식부항을 하고 나면 꼭 이렇게 물어보시는 분들이 있습니다.</p>
    <p class="quote">"원장님, 피 많이 나왔어요?"<br>"피 색깔은 검어요?"</p>
    <figure class="tall"><img src="images/column-21-talk.jpg" alt="치료 침대에 누운 여성 환자가 고개를 들어 묻고, 옆에 앉은 한의사가 웃으며 설명하는 모습" width="743" height="929" loading="lazy"></figure>
    <p>피가 많이 나오거나 색이 검붉어야 나쁜 피가 잘 빠졌다고 생각하시는 겁니다. 그럴 때마다 저는 이렇게 말씀드립니다.</p>
    <p class="quote">"이건 나쁜 피를 뽑으려고 하는 게 아닙니다. 아픈 부위의 순환을 도와준다는 개념으로 하는 거예요. 체했을 때 손끝을 따는 것처럼요."<br>"진짜 피를 뽑으려면 주사기로 뽑아야죠.^^"</p>
    <p>습식부항을 하고 나면 컵 안에 검붉은 피가 고이거나 덩어리져 있는 것을 볼 수 있습니다. 한의학에서는 오래전부터 몸의 순환이 원활하지 않은 상태를 <b>'어혈(瘀血)'</b>이라 설명하며, 이를 다스리는 치료로 습식부항을 활용해 왔습니다.</p>
    <p>그렇지만 컵에 나온 피의 색깔이나 덩어리만 보고 나쁜 피나 독소라고 판단할 수는 없습니다.</p>
    <p class="key">피는 원래 산소가 적으면 검붉게 보이고, 몸 밖으로 나오면 시간이 지나면서 굳습니다.<br><b>색이 진하거나 덩어리가 있다고 해서 특별히 더 나쁜 피가 빠져나온 것은 아닙니다.</b></p>

    <h2 id="s5">부항은 오래 붙일수록 좋을까요?</h2>
    <p>오래 붙인다고 더 좋은 것은 아닙니다. 부항을 너무 오래 붙이거나 강하게 당기면 피부에 물집이 생길 수 있습니다.</p>
    <p>그래서 저희 한의원에서는 부항을 <b>대개 3분 정도</b> 붙입니다. 피부 상태를 살피면서 가급적 5분 이내로 치료합니다.</p>
    <p>부항을 붙이는 시간과 관련해 흥미로운 연구도 있습니다. 건강한 성인 12명을 대상으로 부항의 세기와 시간을 달리해 피부 혈류를 살펴봤습니다. 그 결과, 일부 조건에서는 5분 붙였을 때가 10분 붙였을 때보다 피부 혈류 반응이 더 큰 경향을 보였습니다.<sup>2</sup></p>
    <p class="key"><b>부항을 오래 붙여야만 혈액순환이 더 잘되는 것은 아닙니다.</b><br>몸 상태와 피부 반응을 보면서 알맞게 치료하는 것이 중요합니다.</p>

    <h2 id="s6">부항은 어디에 도움이 될까요?</h2>
    <p>목과 어깨가 뻐근하거나 등과 허리가 욱신거릴 때 부항을 받으면 뭉친 곳이 시원해지고 통증이 한결 편해졌다고 말씀하시는 분들이 많습니다.</p>
    <p>특히 목이나 등에 담이 결려 뻣뻣하고 아플 때, 습식부항을 받고 나면 시원하고 한결 편해졌다고 느끼시는 분들이 많습니다. 부항은 이렇게 불편한 부위의 통증과 뻐근함을 덜어 주기 위해 사용하는 치료입니다.</p>
    <p>2025년 발표된 연구 분석에서도 부항이 오래된 근육·관절 통증을 줄이는 데 도움이 될 가능성을 보였습니다.<sup>4</sup> 침이나 뜸 등 다른 치료와 함께 환자분의 증상에 맞춰 활용할 수 있습니다.</p>

    <h2 id="s7">집에서 직접 피를 내는 부항은 하지 마세요</h2>
    <p>진료를 보다 보면 집에서 가족끼리 습식부항을 하고 오시는 분들이 더러 계십니다. 얼마나 불편하셨으면 그러셨을까 싶지만, <b>집에서 직접 피를 내는 부항은 하지 마세요.</b></p>
    <p>습식부항은 피부에 상처를 내고 피를 다루는 시술인 만큼 감염에 주의해야 합니다. 소독이 제대로 되지 않은 도구를 사용하면 상처를 통해 세균이 들어갈 수 있습니다. 피가 묻은 기구를 여러 사람이 함께 쓰면 B형·C형 간염처럼 혈액을 통해 전파되는 감염의 위험도 있습니다.<sup>5</sup></p>
    <p>한의원에서는 습식부항을 할 때 <b>멸균 포장된 일회용 컵</b>을 사용합니다.</p>
    <figure><img src="images/column-21-cups.jpg" alt="멸균 포장된 일회용 부항컵 네 개와 포장을 뜯은 컵 두 개" width="743" height="709" loading="lazy"><figcaption>멸균 포장된 일회용 부항컵</figcaption></figure>

    <h2 id="s8">마치며</h2>
    <p>부항을 받고 나서 "등이 한결 가벼워졌어요", "목을 돌리기가 편해졌어요"라고 말씀하시는 분들이 있습니다. 물론 느끼시는 정도는 사람마다 다를 수 있습니다.</p>
    <p>부항은 이렇게 통증과 뻐근함을 덜어 일상에서 몸을 조금 더 편하게 쓸 수 있도록 돕는 치료입니다.</p>
    <p class="key">부항을 받고 남은 동그란 자국은 몸이 나쁘다는 도장이 아니라,<br><b>아픈 몸을 돌보며 치료받은 훈장이라고 생각하세요.^^</b></p>
    <p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>

    <details class="refs">
      <summary>참고문헌{ic("down")}</summary>
      <ol>
        <li>다리 마사지가 국소 피부 혈류와 전신 혈액순환에 미치는 영향. <a href="https://pubmed.ncbi.nlm.nih.gov/32191595/" target="_blank" rel="noopener">pubmed.ncbi.nlm.nih.gov/32191595</a></li>
        <li>부항의 압력과 시간이 피부 혈류에 미치는 영향. <a href="https://doi.org/10.3389/fbioe.2020.608509" target="_blank" rel="noopener">doi.org/10.3389/fbioe.2020.608509</a></li>
        <li>부항 자국의 색깔과 체질·건강 상태의 관계. <a href="https://www.sciopen.com/article/10.26599/eCMTA.2025.9570012" target="_blank" rel="noopener">sciopen.com</a></li>
        <li>만성 근골격계 통증에 대한 부항 치료의 체계적 문헌고찰 및 메타분석. <a href="https://pubmed.ncbi.nlm.nih.gov/40441767/" target="_blank" rel="noopener">pubmed.ncbi.nlm.nih.gov/40441767</a></li>
        <li>미국 국립보완통합보건센터(NCCIH). 부항 치료 안내. <a href="https://www.nccih.nih.gov/health/cupping" target="_blank" rel="noopener">nccih.nih.gov</a></li>
      </ol>
    </details>
  </div>

  <aside class="ccta" aria-label="진료 안내">
    <div class="ccta-top"><img src="images/c9de5ada.png" alt="" width="220" height="220"><div><b>정관고려한의원 진료 안내</b><p>예약 없이 방문하세요. {ADDR}</p></div></div>
    <div class="acts"><a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의 {TEL}</a><a class="btn-line" href="index.html#hours">진료시간</a></div>
  </aside>

  <p class="src-link"><a href="https://blog.naver.com/jgkorea8275/224521409300" target="_blank" rel="noopener">네이버 블로그에서 원문 보기{ic("ext")}</a></p>

  <div class="tools">
    <a class="back" href="index.html#column">{ic("back")}목록으로</a>
    <div class="r">
      <button type="button" data-share>{ic("share")}공유하기</button>
      <button type="button" data-font aria-label="글자 크기: 보통"><span class="ga" aria-hidden="true">가</span>글자 크기</button>
    </div>
  </div>

  <nav class="related" aria-label="함께 보기">
    <h2>함께 보기</h2>
    <ul>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>
    </ul>
  </nav>
</main>
{footer()}
{dock('index.html')}
<script src="assets/site.js?v={VER}"></script>
{ANALYTICS}
</body>
</html>
'''
    return head + '\n' + body

def v2(html):
    html = html.replace('<body class="has-dock" id="top">', '<body class="v2" id="top">')
    a = '<body class="has-dock">'
    html = html.replace(a, '<body class="v2">')
    for p in ('', 'index.html'):
        html = html.replace(dock(p) + '\n', '').replace(dock(p), '')
    assert 'class="dock"' not in html and 'id="fab"' not in html
    a = f'<a class="btn-gold" href="{TEL_HREF}">{ic("phone")}전화 문의하기{ic("chev","ic chev")}</a>'
    if a in html:
        html = html.replace(a, f'<a class="hero-call" href="{TEL_HREF}"><i>{ic("phone")}</i><span><small>전화 바로 연결</small><b>{TEL}</b></span></a>')
    a = f'{ic("menu","ic bars")}{ic("x","ic x")}</button>'
    assert a in html
    html = html.replace(a, f'{ic("menu","ic bars")}{ic("x","ic x")}<span class="lbl lbl-o">메뉴</span><span class="lbl lbl-c">닫기</span></button>')
    html = html.replace(f'<a class="hd-call" href="{TEL_HREF}">', f'<a class="hd-call" href="{TEL_HREF}" aria-label="전화 {TEL}" title="전화 {TEL}">')
    return html

# ---------------------------------------------------------------- RSS (네이버·검색엔진용 새 글 목록)
SITE = 'https://jgkorea8275.co.kr/'
POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가
    {'url': 'column-21.html', 'title': "부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요? — 부항 자국이 생기는 이유와 흔한 오해", 'date': 'Fri, 18 Dec 2026 11:30:00 +0900', 'cat': '칼럼',
     'desc': "부항 자국이 검붉다는 이유만으로 몸 상태가 나쁘다고 판단할 수는 없습니다. 부항 자국이 생기는 원리, 건식부항과 습식부항의 차이, 습식부항에서 나온 피가 '나쁜 피'가 아닌 이유, 알맞은 부항 시간, 부항이 도움이 되는 경우와 집에서 사혈부항을 하면 안 되는 이유를 정리했습니다.",
     'img': 'images/column-21-hero.jpg'},
    {'url': 'column-20.html', 'title': '무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법', 'date': 'Thu, 17 Dec 2026 09:00:00 +0900', 'cat': '칼럼',
     'desc': "퇴행성 무릎 관절염은 나빠지는 속도보다 회복하는 속도가 빠르면 편해지는 '관리하는 병'입니다. 치료 기간, 아플 때 걷기 운동, 무릎에 찬 물, 체중·근력운동·쪼그려 앉기·계단 관리, 한의원 치료와 주사·인공관절 수술을 생각할 때를 정리했습니다.",
     'img': 'images/column-20-hero.jpg'},
    {'url': 'column-19.html', 'title': '뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지', 'date': 'Tue, 15 Dec 2026 12:32:00 +0900', 'cat': '칼럼',
     'desc': '뒷머리 두통은 머리 속보다 목·어깨 근육과 신경에서 오는 경우가 많습니다. 근육성 두통, 후두신경통(대후두신경 포착), 경추성 두통, 감기 기운 두통의 특징과 먼저 병원에 가야 하는 위험 신호, 약물과용두통과 아세트아미노펜 중복 복용, 한의원 치료와 집에서 하는 관리를 정리했습니다.',
     'img': 'images/column-19-hero.jpg'},
    {'url': 'column-18.html', 'title': '목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법', 'date': 'Mon, 14 Dec 2026 13:20:00 +0900', 'cat': '칼럼',
     'desc': '목디스크를 막는 다섯 가지 생활습관. 고개를 60도 숙이면 목에 27kg 가까운 무게가 걸립니다. 스마트폰·컴퓨터·소파 자세, 자세를 자주 바꾸는 법, 내 목에 맞는 베개 높이, 집에서 하는 턱 당기기와 날개뼈 모으기 운동을 정리했습니다.',
     'img': 'images/column-18-hero.jpg'},
    {'url': 'column-17.html', 'title': '목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지', 'date': 'Sat, 12 Dec 2026 09:23:00 +0900', 'cat': '칼럼',
     'desc': '목디스크(경추 추간판 탈출증)는 뒷목·어깨·날개뼈 안쪽 통증으로 시작해 팔 저림으로 이어지는 경우가 많습니다. 대표 증상과 헷갈리기 쉬운 질환, 수술이 필요한 신호(경추 척수증), 회복 기간과 좋아지는 신호, 디스크 위치별로 팔 저린 곳, 양방·한방 치료를 정리했습니다.',
     'img': 'images/column-17-hero.jpg'},
    {'url': 'column-16.html', 'title': '평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호', 'date': 'Fri, 11 Dec 2026 13:00:00 +0900', 'cat': '칼럼',
     'desc': '수족냉증 2부. 평생 그래 왔고 양쪽이 비슷하며 움직이면 풀리는 손발 냉증은 대개 체질입니다. 어르신 냉증이 젊은 분들과 다른 점, 신경·허리·혈관·약이 원인인 냉증 구별법, 병원 진료와 119가 필요한 신호, 치료와 화상을 피하는 생활 습관을 정리했습니다.',
     'img': 'images/column-16-hero.jpg'},
    {'url': 'column-15.html', 'title': '검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요', 'date': 'Wed, 09 Dec 2026 16:24:00 +0900', 'cat': '칼럼',
     'desc': '수족냉증 1부. 젊은 분들의 손발 냉증은 대부분 손발 혈관이 추위와 긴장에 예민하게 반응하는 체질입니다. 젊은 여성과 남성의 냉증 차이, 병원 진료가 필요한 신호, 냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관을 정리했습니다.',
     'img': 'images/column-15-hero.jpg'},
    {'url': 'column-14.html', 'title': '발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다', 'date': 'Mon, 07 Dec 2026 12:57:00 +0900', 'cat': '칼럼',
     'desc': '발목을 삐었다는 것은 인대가 늘어난 게 아니라 찢어졌다는 뜻입니다. 발목염좌 3단계와 회복 기간, 엑스레이가 필요한 경우와 함께 다치기 쉬운 골절, 처음 일주일 관리법, 침 치료의 역할과 재발 예방을 정리했습니다.',
     'img': 'images/column-14-hero.jpg'},
    {'url': 'column-13.html', 'title': '테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료', 'date': 'Thu, 03 Dec 2026 18:26:00 +0900', 'cat': '칼럼',
     'desc': '테니스엘보(외측상과염)는 염증보다 수리가 덜 된 힘줄, 건병증입니다. 스테로이드 주사가 1년 뒤 역전되는 이유, 침과 전침이 힘줄 회복을 돕는 원리, 회복 기간과 집에서 하는 운동을 정리했습니다.',
     'img': 'images/column-13-hero.jpg'},
    {'url': 'column-12.html', 'title': '젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다', 'date': 'Tue, 01 Dec 2026 15:33:00 +0900', 'cat': '칼럼',
     'desc': '손떨림, 파킨슨병일까요? 손을 쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이, 집에서 해 보는 확인법, 떨림을 키우는 카페인과 약, 치료와 생활 요령을 정리했습니다.',
     'img': 'images/column-12-hero.jpg'},
    {'url': 'column-11.html', 'title': "허리 삐끗했는데, 왜 다음 날 더 아플까요? — 허리 '뜨끔' 뒤 처음 며칠은 이렇게 흘러갑니다", 'date': 'Thu, 26 Nov 2026 15:51:00 +0900', 'cat': '칼럼',
     'desc': "허리를 삐끗한 다음 날 더 아픈 이유는 염증 반응 때문입니다. 같은 '뜨끔'이라도 경과가 갈리는 이유, 침 치료 경과 세 가지 길, 처음 며칠 집에서 지내는 법을 정리했습니다.",
     'img': 'images/column-11-hero.jpg'},
    {'url': 'column-10.html', 'title': '요통을 예방하는 습관 3가지 — 오래 앉지 않기, 바른 자세, 체중 관리', 'date': 'Wed, 25 Nov 2026 01:13:00 +0900', 'cat': '칼럼',
     'desc': '“허리 안 아프려면 뭘 조심해야 하나요?” 오래 앉지 않기(505법칙), 바른 앉기·물건 들기 자세, 체중 관리, 그리고 운동은 안 아플 때. 요통을 예방하는 습관을 정리했습니다.',
     'img': 'images/column-10-hero.jpg'},
    {'url': 'column-9.html', 'title': '허리디스크, 꼭 수술해야 하나요? 치료 기간과 좋아지는 신호', 'date': 'Mon, 23 Nov 2026 18:14:00 +0900', 'cat': '칼럼',
     'desc': '“디스크가 터졌대요.” 허리디스크는 대부분 수술 없이 좋아집니다. 수술이 필요한 경우, 디스크의 자연 흡수, 양·한방 치료와 침치료 연구, 치료 기간과 좋아지는 신호까지 정리했습니다.',
     'img': 'images/column-9-hero.jpg'},
    {'url': 'column-8.html', 'title': '어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요? 치료방법과 회복기간', 'date': 'Sat, 21 Nov 2026 23:22:00 +0900', 'cat': '칼럼',
     'desc': '회전근개 부분 파열은 수술 없이 좋아지는 경우가 많습니다. 수술이 필요한 경우, 치료 기간, 재활운동·침치료·주사치료, 집에서 하는 단계별 어깨 운동까지 정리했습니다.',
     'img': 'images/column-8-hero.jpg'},
    {'url': 'column-7.html', 'title': '얼굴이 떨리고 저릴 때, 걱정해야 할까요? (눈꺼풀 떨림, 안면경련, 구안와사, 뇌졸중 신호)', 'date': 'Thu, 19 Nov 2026 11:38:00 +0900', 'cat': '칼럼',
     'desc': '눈꺼풀 떨림부터 반측성 안면경련, 구안와사, 삼차신경통, 대상포진, 뇌졸중 신호까지. 걱정하지 않아도 될 떨림과 바로 119를 불러야 할 신호를 구분해 정리했습니다.',
     'img': 'images/column-7-hero.jpg'},
    {'url': 'column-6.html', 'title': '침 치료 원리, 과학적으로 쉽게 설명드립니다 (관문조절설, 엔도르핀, 전침)', 'date': 'Tue, 17 Nov 2026 15:50:00 +0900', 'cat': '칼럼',
     'desc': '“원장님, 침은 어떻게 해서 낫는 거예요?” 관문조절설, 몸속 진통물질(엔도르핀), 침 자리의 변화, 뇌·신경 조절까지 침 치료의 원리를 쉽게 풀었습니다.',
     'img': 'images/column-6-hero.jpg'},
    {'url': 'column-5.html', 'title': '자고 일어났더니 목이 안 돌아가요 — 목 담결림(낙침) 원인, 경과, 침치료, 주의사항', 'date': 'Tue, 10 Nov 2026 23:05:00 +0900', 'cat': '칼럼',
     'desc': '자고 일어났더니 목이 안 돌아가는 목 담결림(낙침). 원인 네 가지와 자연경과·침치료 경과, 빨리 회복하는 법, 바로 진료가 필요한 경우를 정리했습니다.',
     'img': 'images/column-5-hero.jpg'},
    {'url': 'column-4.html', 'title': '자다가 종아리에 쥐가 나요 (야간 하지 경련의 원인과 대처법)', 'date': 'Sun, 08 Nov 2026 16:33:00 +0900', 'cat': '칼럼',
     'desc': '밤에 자다가 종아리에 쥐가 나는 야간 하지 경련. 원인과 증상, 쥐가 났을 때 대처법 4가지, 예방 스트레칭과 한방 치료를 정리했습니다.',
     'img': 'images/column-4-hero.jpg'},
    {'url': 'column-3.html', 'title': '어깨가 아프면 다 오십견일까요? (오십견의 특징과 운동법)', 'date': 'Wed, 04 Nov 2026 22:24:00 +0900', 'cat': '칼럼',
     'desc': '어깨가 아프다고 다 오십견은 아닙니다. 오십견의 특징과 혼동하기 쉬운 질환, 경과와 치료, 집에서 하는 운동법까지 정리했습니다.',
     'img': 'images/column-3-hero.jpg'},
    {'url': 'column-2.html', 'title': '"침 한방에 낫게 해주소~" 근육통 회복 속도를 결정하는 네가지 요인', 'date': 'Sun, 01 Nov 2026 23:55:00 +0900', 'cat': '칼럼',
     'desc': '같은 근육통도 회복 속도는 다릅니다. 다친 정도, 일상 관리, 몸의 회복력, 한의사의 역할까지 네 가지 요인을 정리했습니다.',
     'img': 'images/column-2-hero.jpg'},
    {'url': 'essay-4.html', 'title': '[에세이04] 불은 그대로인데 사이렌만 끄고 있지는 않습니까?', 'date': 'Sat, 31 Oct 2026 01:22:00 +0900', 'cat': '에세이',
     'desc': '통증주사에 익숙해진 시대, 통증이 사라져도 몸의 회복은 계속됩니다. 한방재활의학과 전문의 박장우 원장의 에세이.',
     'img': 'images/essay-4-hero.jpg'},
    {'url': 'essay-3.html', 'title': '[에세이03] 몸은 쉬라고 하는데, 삶은 멈출 수 없을 때', 'date': 'Fri, 30 Oct 2026 01:07:00 +0900', 'cat': '에세이',
     'desc': '일을 쉴 수 없는 분들의 근육·힘줄 통증, 과사용 증후군 이야기. 한방재활의학과 전문의 박장우 원장의 에세이.',
     'img': 'images/essay-3-hero.jpg'},
    {'url': 'essay-2.html', 'title': '[에세이02] 내 몸 안의 의사를 믿는다는 것', 'date': 'Wed, 28 Oct 2026 16:39:00 +0900', 'cat': '에세이',
     'desc': '우리는 왜 통증을 없애는 데만 익숙해졌을까요? 통증은 몸이 보내는 편지입니다. 한방재활의학과 전문의 박장우 원장의 에세이.',
     'img': 'images/essay-2-hero.jpg'},
    {'url': 'column-1.html', 'title': '삐끗했는데 왜 이렇게 오래 가죠? 근육·인대·힘줄 손상의 회복 이야기', 'date': 'Sat, 24 Oct 2026 09:00:00 +0900', 'cat': '칼럼',
     'desc': '삐끗한 뒤 회복 기간은 근육 1~4주, 인대 2~8주, 힘줄 6주~3개월. 다친 조직에 따라 다른 이유를 정관고려한의원이 정리했습니다.',
     'img': 'images/column-1-hero.jpg'},
]

def rss():
    from xml.sax.saxutils import escape
    def size(path):
        try: return os.path.getsize(os.path.join(OUT, path))
        except OSError: return 0
    items = ''
    for p in POSTS:
        u = SITE + p['url']; img = SITE + p['img']
        items += f"""
    <item>
      <title>{escape(p['title'])}</title>
      <link>{u}</link>
      <guid isPermaLink="true">{u}</guid>
      <category>{escape(p['cat'])}</category>
      <pubDate>{p['date']}</pubDate>
      <description>{escape('<p><img src="' + img + '" alt=""></p><p>' + p['desc'] + '</p>')}</description>
      <enclosure url="{img}" length="{size(p['img'])}" type="image/jpeg"/>
      <media:content url="{img}" medium="image" type="image/jpeg"/>
    </item>"""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/">
  <channel>
    <title>정관고려한의원</title>
    <link>{SITE}</link>
    <atom:link href="{SITE}rss.xml" rel="self" type="application/rss+xml"/>
    <description>정관고려한의원. 한의학박사·한방재활의학과 전문의 진료. 정관 교통사고 후유증 치료, 허리·목디스크, 근육통·관절통, 담결림, 보약. 예약 없이 방문 가능.</description>
    <language>ko</language>
    <lastBuildDate>{POSTS[0]['date']}</lastBuildDate>
    <image>
      <url>{SITE}og-image-2.jpg</url>
      <title>정관고려한의원</title>
      <link>{SITE}</link>
    </image>{items}
  </channel>
</rss>
"""

def index_fix(html):
    """메인 페이지만: 네이버 대표 사진 보강 (11-25 다른 대화에서 적용한 내용 유지)"""
    R = [('<meta name="twitter:image" content="https://jgkorea8275.co.kr/og-image-2.jpg">\n',
          '<meta name="twitter:image" content="https://jgkorea8275.co.kr/og-image-2.jpg">\n<meta name="thumbnail" content="https://jgkorea8275.co.kr/og-image-2.jpg">\n<link rel="image_src" href="https://jgkorea8275.co.kr/og-image-2.jpg">\n'),
         ('<a class="brand" href="#top" aria-label="정관고려한의원 홈"><img src="images/2e68b0b4.png" alt="정관고려한의원" width="1359" height="200"></a>',
          '<a class="brand" href="#top" aria-label="정관고려한의원 홈"><span class="logo-bg" role="img" aria-label="정관고려한의원"></span></a>'),
         ('<picture><source media="(min-width:1000px)" srcset="images/33607c6a.jpg" width="960" height="640"><img src="images/hero-sign.jpg" alt="정관고려한의원 2층 간판" width="480" height="500" fetchpriority="high"></picture>',
          '<picture><source media="(max-width:999px)" srcset="images/hero-sign.jpg" width="480" height="500"><img src="images/33607c6a.jpg" alt="정관고려한의원 외관과 2층 간판" width="960" height="640" fetchpriority="high"></picture>'),
         ('    <img src="images/2e68b0b4.png" alt="정관고려한의원" width="1359" height="200" loading="lazy">',
          '    <span class="logo-bg" role="img" aria-label="정관고려한의원"></span>')]
    for a, b in R:
        assert html.count(a) == 1, a[:60]
        html = html.replace(a, b)
    return html

# ── 부위별 칼럼 찾기 (인체 그림) ─────────────────────────────
# 새 칼럼을 올리면 여기에 한 줄 추가: 'column-N.html': '부위 키' (여러 부위는 공백으로)
# 부위 키: head 머리·얼굴 / neck 목 / shoulder 어깨 / elbow 팔꿈치 / hand 손 / back 허리
#          knee 무릎 / calf 종아리 / foot 발목·발 / whole 온몸·치료 / essay 에세이(그림 점 없음)
COL_PARTS = {
    'column-1.html': 'whole', 'column-2.html': 'whole', 'column-3.html': 'shoulder',
    'column-4.html': 'calf', 'column-5.html': 'neck', 'column-6.html': 'whole',
    'column-7.html': 'head', 'column-8.html': 'shoulder', 'column-9.html': 'back',
    'column-10.html': 'back', 'column-11.html': 'back', 'column-12.html': 'hand',
    'column-13.html': 'elbow', 'column-14.html': 'foot', 'column-15.html': 'hand foot',
    'column-16.html': 'hand foot', 'column-17.html': 'neck', 'column-18.html': 'neck',
    'column-19.html': 'head neck', 'column-20.html': 'knee', 'column-21.html': 'whole',
    'essay-2.html': 'essay', 'essay-3.html': 'essay', 'essay-4.html': 'essay',
}
BODY_PARTS = [('head', '머리·얼굴'), ('neck', '목'), ('shoulder', '어깨'), ('elbow', '팔꿈치'), ('hand', '손'),
              ('back', '허리'), ('knee', '무릎'), ('calf', '종아리'), ('foot', '발목·발'), ('whole', '온몸·치료'),
              ('essay', '에세이')]
# 인체 그림: 피그마에서 그린 앞모습 실루엣 (파일 '정관고려한의원 · 부위별 칼럼 인체 그림')
BODY_PATH = "M200 60C178 60 165 76 165 99C165 108 167 117 170 125C173 139 180 150 187 155V170C184 178 168 181 153 184C138 187 129 195 125 210C119 232 116 257 110 281C105 302 99 324 94 346L81 400C79 408 74 415 71 422L61 445C59 450 62 453 66 450L75 435C76 433 78 434 77 438L70 470C69 476 75 478 77 472L84 445L81 480C81 486 87 486 88 480L92 447L94 481C94 487 100 486 100 480L101 446L106 471C107 476 112 474 112 469L109 435C109 426 104 417 105 409C110 389 117 370 123 349C129 328 133 306 138 286L145 255C148 274 150 289 153 305C156 321 160 333 159 347C158 366 148 385 145 405C142 425 144 446 146 468L150 534C152 555 156 577 155 598C154 619 150 641 151 663C152 694 159 726 160 754L159 780C155 789 145 797 141 803C138 808 141 814 148 815C157 817 173 815 182 812C188 810 188 805 186 798C182 785 181 772 182 757C184 726 188 695 187 664C186 639 183 618 184 598C185 574 190 550 192 527L197 469C197 461 198 457 200 457C202 457 203 461 203 469L208 527C210 550 215 574 216 598C217 618 214 639 213 664C212 695 216 726 218 757C219 772 218 785 214 798C212 805 212 810 218 812C227 815 243 817 252 815C259 814 262 808 259 803C255 797 245 789 241 780L240 754C241 726 248 694 249 663C250 641 246 619 245 598C244 577 248 555 250 534L254 468C256 446 258 425 255 405C252 385 242 366 241 347C240 333 244 321 247 305C250 289 252 274 255 255L262 286C267 306 271 328 277 349C283 370 290 389 295 409C296 417 291 426 291 435L288 469C288 474 293 476 294 471L299 446L300 480C300 486 306 487 306 481L308 447L312 480C313 486 319 486 319 480L316 445L323 472C325 478 331 476 330 470L323 438C322 434 324 433 325 435L334 450C338 453 341 450 339 445L329 422C326 415 321 408 319 400L306 346C301 324 295 302 290 281C284 257 281 232 275 210C271 195 262 187 247 184C232 181 216 178 213 170V155C220 150 227 139 230 125C233 117 235 108 235 99C235 76 222 60 200 60Z"
# 그림 위 점 위치 (위 그림 좌표)
BODY_DOTS = {'head': [(200, 100)], 'neck': [(200, 166)], 'shoulder': [(147, 200), (253, 200)],
             'elbow': [(121, 300), (279, 300)], 'hand': [(90, 452), (310, 452)], 'back': [(200, 340)],
             'knee': [(170, 600), (230, 600)], 'calf': [(169, 690), (231, 690)], 'foot': [(166, 795), (234, 795)]}


def body_map_html():
    names = dict(BODY_PARTS)
    dots = ''
    for key, pts in BODY_DOTS.items():
        for x, y in pts:
            dots += (f'<g class="bm-dot" data-part="{key}" role="button" tabindex="-1" aria-label="{names[key]}">'
                     f'<circle class="bm-hit" cx="{x}" cy="{y}" r="28"/><circle class="bm-ring" cx="{x}" cy="{y}" r="18"/><circle class="bm-pin" cx="{x}" cy="{y}" r="10"/></g>')
    fig = ('<svg class="bm-fig" viewBox="50 50 300 780" aria-hidden="true" focusable="false">'
           f'<path class="bm-body" d="{BODY_PATH}"/>' + dots + '</svg>')
    chips = '<button type="button" class="bm-chip on" data-part="all" aria-pressed="true">전체<span></span></button>'
    for key, name in BODY_PARTS:
        chips += f'<button type="button" class="bm-chip" data-part="{key}" aria-pressed="false">{name}<span></span></button>'
    return f'''
      <div class="bodymap" id="bodymap">
        <p class="bm-title">아픈 곳을 눌러 보세요</p>
        <p class="bm-sub">그 부위를 다룬 칼럼만 골라 보여 드립니다.</p>
        <div class="bm-stage">{fig}</div>
        <div class="bm-chips" role="group" aria-label="부위별 칼럼">{chips}</div>
        <p class="bm-status" aria-live="polite"></p>
      </div>'''


def bodymap_fix(html):
    """메인 페이지: 칼럼란에 인체 그림을 넣고, 칼럼 카드마다 부위 표시"""
    a = '      <a class="btn-dark" href="https://blog.naver.com/jgkorea8275" target="_blank" rel="noopener" style="margin-top:22px">블로그에서 더 보기'
    assert html.count(a) == 1
    i = html.index(a)
    j = html.index('</a>\n', i) + len('</a>\n')
    html = html[:j] + body_map_html().lstrip('\n') + '\n' + html[j:]
    for url, parts in COL_PARTS.items():
        a = f'<a class="colcard" href="{url}">'
        assert html.count(a) == 1, url
        html = html.replace(a, f'<a class="colcard" href="{url}" data-parts="{parts}">')
    return html


if __name__ == '__main__':
    # 확정안(v2): 대문 전화 바로 연결, 하단 검은 바·떠 있는 메뉴 단추 없음, 로고 키움, 메뉴 글자 표시
    open(os.path.join(OUT, 'index.html'), 'w').write(bodymap_fix(index_fix(v2(index()))))
    open(os.path.join(OUT, 'column-1.html'), 'w').write(v2(column1()))
    open(os.path.join(OUT, 'essay-2.html'), 'w').write(v2(essay2()))
    open(os.path.join(OUT, 'essay-3.html'), 'w').write(v2(essay3()))
    open(os.path.join(OUT, 'essay-4.html'), 'w').write(v2(essay4()))
    open(os.path.join(OUT, 'column-2.html'), 'w').write(v2(column2()))
    open(os.path.join(OUT, 'column-3.html'), 'w').write(v2(column3()))
    open(os.path.join(OUT, 'column-5.html'), 'w').write(v2(column5()))
    open(os.path.join(OUT, 'column-6.html'), 'w').write(v2(column6()))
    open(os.path.join(OUT, 'column-7.html'), 'w').write(v2(column7()))
    open(os.path.join(OUT, 'column-8.html'), 'w').write(v2(column8()))
    open(os.path.join(OUT, 'column-9.html'), 'w').write(v2(column9()))
    open(os.path.join(OUT, 'column-10.html'), 'w').write(v2(column10()))
    open(os.path.join(OUT, 'column-11.html'), 'w').write(v2(column11()))
    open(os.path.join(OUT, 'column-12.html'), 'w').write(v2(column12()))
    open(os.path.join(OUT, 'column-13.html'), 'w').write(v2(column13()))
    open(os.path.join(OUT, 'column-14.html'), 'w').write(v2(column14()))
    open(os.path.join(OUT, 'column-15.html'), 'w').write(v2(column15()))
    open(os.path.join(OUT, 'column-16.html'), 'w').write(v2(column16()))
    open(os.path.join(OUT, 'column-17.html'), 'w').write(v2(column17()))
    open(os.path.join(OUT, 'column-18.html'), 'w').write(v2(column18()))
    open(os.path.join(OUT, 'column-19.html'), 'w').write(v2(column19()))
    open(os.path.join(OUT, 'column-20.html'), 'w').write(v2(column20()))
    open(os.path.join(OUT, 'column-21.html'), 'w').write(v2(column21()))
    open(os.path.join(OUT, 'rss.xml'), 'w').write(rss())
    # 칼럼·에세이는 네이버 블로그 원문과 같은 글 → 네이버 검색에서만 제외 (Yeti noindex, 2026-12-20). 구글은 그대로.
    import re as _re, glob as _glob
    for _f in _glob.glob(os.path.join(OUT, '*.html')):
        if not _re.match(r'(column|essay)-\d+\.html$', os.path.basename(_f)): continue
        _s = open(_f).read()
        if 'name="Yeti"' not in _s:
            _s = _re.sub(r'(<link rel="canonical"[^>]*>)', r'\1\n<meta name="Yeti" content="noindex">', _s, count=1)
            open(_f, 'w').write(_s)
    print('built')
