import re
p='/home/claude/draft/build.py';s=open(p).read()
assert 'def column12' not in s
i=s.index("\nCOL11_URL = "); j=s.index("\ndef column11():")+5; k=s.index("\ndef ", j)
e=s[i:k].replace('COL11','COL12').replace('def column11','def column12').replace('column-11.html','column-12.html').replace('column-11-hero.jpg','column-12-hero.jpg')
T11="허리 삐끗했는데, 왜 다음 날 더 아플까요? — 허리 '뜨끔' 뒤 처음 며칠은 이렇게 흘러갑니다"
T="젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다"
D="손떨림, 파킨슨병일까요? 손을 쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이, 집에서 해 보는 확인법, 떨림을 키우는 카페인과 약, 치료와 생활 요령을 정리했습니다."
assert T11 in e; e=e.replace(T11,T)
d0=e.index("    desc = "); d1=e.index("\n",d0); e=e[:d0]+'    desc = "'+D+'"'+e[d1:]
R=[('"datePublished": "2026-11-26"','"datePublished": "2026-12-01"'),
('"name": "허리 삐끗했는데, 왜 다음 날 더 아플까요?", "item"','"name": "젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?", "item"'),
('content="2026-11-26"','content="2026-12-01"'),
('<span class="chip">칼럼 · 급성 요통</span>','<span class="chip">칼럼 · 손떨림</span>'),
('<time datetime="2026-11-26">2026.11.26</time>','<time datetime="2026-12-01">2026.12.01</time>'),
('https://blog.naver.com/jgkorea8275/224493215411','https://blog.naver.com/jgkorea8275/224499825786'),
("      {chk('허리를 삐끗한 다음 날 더 아픈 이유')}\n      {chk('같은 뜨끔인데 사람마다 경과가 다른 이유와 침 치료 경과 세 가지')}\n      {chk('처음 며칠 집에서 지내는 법과 바로 진료가 필요한 경우')}",
 "      {chk('쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이')}\n      {chk('집에서 해 보는 확인법과 신경과 진료가 필요한 경우')}\n      {chk('떨림을 키우는 카페인·약, 치료와 생활 요령')}"),
('''      <li><a href="column-10.html">칼럼 · 요통을 예방하는 습관 3가지{ic("chev")}</a></li>
      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="index.html#area">허리·목디스크 진료 안내{ic("chev")}</a></li>''',
'''      <li><a href="column-7.html">칼럼 · 얼굴이 떨리고 저릴 때, 걱정해야 할까요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-4.html">칼럼 · 자다가 종아리에 쥐가 나요{ic("chev")}</a></li>
      <li><a href="index.html#treatment">치료 방법 안내{ic("chev")}</a></li>'''),
]
for a,b in R:
    assert a in e,a[:70]; e=e.replace(a,b)
a=e[e.index("    toc = [("):e.index("    chk = lambda")]
e=e.replace(a,"""    toc = [('s1', '본태성 떨림, 어떤 병인가요?'), ('s2', '파킨슨병 손떨림은 무엇이 다를까요?'), ('s3', '집에서 해 볼 수 있는 간단한 확인법'),
           ('s4', '떨림을 키우는 것들, 먼저 점검해 보세요'), ('s5', '치료는 어떻게 하나요?'), ('s6', '오늘 꼭 기억하실 3가지')]
""")
b0=e.index('  <div class="prose" data-size="0">\n')+len('  <div class="prose" data-size="0">\n'); b1=e.index('  </div>\n\n  <aside class="ccta"')
e=e[:b0]+open('/home/claude/tools/column12_body.html').read()+e[b1:]
assert 'column-11-' not in e and '뜨끔' not in e, [x for x in ('column-11-','뜨끔') if x in e]
s=s[:k]+e+s[k:]
a="    open(os.path.join(OUT, 'column-11.html'), 'w').write(v2(column11()))"
assert a in s; s=s.replace(a,a+"\n    open(os.path.join(OUT, 'column-12.html'), 'w').write(v2(column12()))")
a='    <div class="col-list">\n'
assert s.count(a)==1
s=s.replace(a,a+'''    <a class="colcard" href="column-12.html">
      <img src="images/column-12-hero.jpg" alt="손떨림 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 손떨림</span>
        <h3>젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요? — 본태성 떨림과 파킨슨병, 이렇게 다릅니다</h3>
        <p>"원장님, 요새 손이 자꾸 떨리는데요… 큰 병은 아니지요?" 쓸 때 떨리는 본태성 떨림과 쉴 때 떨리는 파킨슨병의 차이, 집에서 해 보는 확인법과 생활 요령을 정리했습니다.</p>
        <time datetime="2026-12-01">2026.12.01</time>
      </div>
    </a>
''')
a="POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s=s.replace(a,a+"    {'url': 'column-12.html', 'title': "+repr(T)+", 'date': 'Tue, 01 Dec 2026 15:33:00 +0900', 'cat': '칼럼',\n     'desc': "+repr(D)+",\n     'img': 'images/column-12-hero.jpg'},\n")
s=re.sub(r"^VER = '[0-9a-z]+'","VER = '20261202'",s,flags=re.M)
open(p,'w').write(s); print('ok')
