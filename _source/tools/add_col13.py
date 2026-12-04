import re
p='/home/claude/draft/build.py';s=open(p).read()
assert 'def column13' not in s
i=s.index("\nCOL12_URL = "); j=s.index("\ndef column12():")+5; k=s.index("\ndef ", j)
e=s[i:k].replace('COL12','COL13').replace('def column12','def column13').replace('column-12.html','column-13.html').replace('column-12-hero.jpg','column-13-hero.jpg')
T12="젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다"
T="테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료"
D="테니스엘보(외측상과염)는 염증보다 수리가 덜 된 힘줄, 건병증입니다. 스테로이드 주사가 1년 뒤 역전되는 이유, 침과 전침이 힘줄 회복을 돕는 원리, 회복 기간과 집에서 하는 운동을 정리했습니다."
assert T12 in e; e=e.replace(T12,T)
d0=e.index("    desc = "); d1=e.index("\n",d0); e=e[:d0]+'    desc = "'+D+'"'+e[d1:]
R=[('"datePublished": "2026-12-01"','"datePublished": "2026-12-03"'),
('"name": "젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?", "item"','"name": "테니스엘보, 왜 자꾸 도질까요?", "item"'),
('content="2026-12-01"','content="2026-12-03"'),
('<span class="chip">칼럼 · 손떨림</span>','<span class="chip">칼럼 · 테니스엘보</span>'),
('<time datetime="2026-12-01">2026.12.01</time>','<time datetime="2026-12-03">2026.12.03</time>'),
('https://blog.naver.com/jgkorea8275/224499825786','https://blog.naver.com/jgkorea8275/224502983472'),
("      {chk('쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이')}\n      {chk('집에서 해 보는 확인법과 신경과 진료가 필요한 경우')}\n      {chk('떨림을 키우는 카페인·약, 치료와 생활 요령')}",
 "      {chk('테니스엘보가 오래가고 자꾸 도지는 이유')}\n      {chk('스테로이드 주사와 침·전침 치료, 연구로 본 효과')}\n      {chk('회복 기간과 집에서 하는 운동 두 가지')}"),
('''      <li><a href="column-7.html">칼럼 · 얼굴이 떨리고 저릴 때, 걱정해야 할까요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-4.html">칼럼 · 자다가 종아리에 쥐가 나요{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>''',
'''      <li><a href="column-8.html">칼럼 · 어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>'''),
]
for a,b in R:
    assert a in e,a[:70]; e=e.replace(a,b)
a=e[e.index("    toc = [("):e.index("    chk = lambda")]
e=e.replace(a,"""    toc = [('s1', "힘줄에 '불'이 난 게 아니라 '수리'가 덜 된 상태입니다"), ('s2', '주사 한 대, 왜 조심해야 할까요?'), ('s3', '침 치료, 무엇이 밝혀졌을까요?'),
           ('s4', '정관고려한의원의 전침 치료'), ('s5', '얼마나 치료하면 나을까요?'), ('s6', '아플 때는 아끼고, 가라앉으면 조금씩 움직이세요'), ('s7', '오늘 꼭 기억하실 3가지')]
""")
b0=e.index('  <div class="prose" data-size="0">\n')+len('  <div class="prose" data-size="0">\n'); b1=e.index('  </div>\n\n  <aside class="ccta"')
e=e[:b0]+open('/home/claude/tools/column13_body.html').read()+e[b1:]
assert 'column-12-' not in e and '파킨슨' not in e
s=s[:k]+e+s[k:]
a="    open(os.path.join(OUT, 'column-12.html'), 'w').write(v2(column12()))"
assert a in s; s=s.replace(a,a+"\n    open(os.path.join(OUT, 'column-13.html'), 'w').write(v2(column13()))")
a='    <div class="col-list">\n'
assert s.count(a)==1
s=s.replace(a,a+'''    <a class="colcard" href="column-13.html">
      <img src="images/column-13-hero.jpg" alt="테니스엘보 · 테니스엘보, 왜 자꾸 도질까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 테니스엘보</span>
        <h3>테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료</h3>
        <p>"원장님, 주사도 맞았는데 또 아파요" 테니스엘보가 오래가고 자꾸 도지는 이유, 주사와 침·전침 치료의 연구 결과, 회복 기간과 집에서 하는 운동을 정리했습니다.</p>
        <time datetime="2026-12-03">2026.12.03</time>
      </div>
    </a>
''')
a="POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s=s.replace(a,a+"    {'url': 'column-13.html', 'title': "+repr(T)+", 'date': 'Thu, 03 Dec 2026 18:26:00 +0900', 'cat': '칼럼',\n     'desc': "+repr(D)+",\n     'img': 'images/column-13-hero.jpg'},\n")
a="              ('6', '허리 삐끗했는데, 왜 다음 날 더 아플까요?', 'column-11.html')]"
assert a in s
s=s.replace(a,"              ('6', '허리 삐끗했는데, 왜 다음 날 더 아플까요?', 'column-11.html'),\n              ('7', '테니스엘보, 왜 자꾸 도질까요?', 'column-13.html')]")
a="'6': '급성요통'}"
assert a in s; s=s.replace(a,"'6': '급성요통', '7': '테니스엘보'}")
s=re.sub(r"^VER = '[0-9a-z]+'","VER = '20261204'",s,flags=re.M)
open(p,'w').write(s); print('ok')
