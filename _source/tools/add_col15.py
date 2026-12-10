import re
p='/home/claude/draft/build.py';s=open(p).read()
assert 'def column15' not in s
i=s.index("\nCOL14_URL = "); j=s.index("\ndef column14():")+5; k=s.index("\ndef ", j)
e=s[i:k].replace('COL14','COL15').replace('def column14','def column15').replace('column-14.html','column-15.html').replace('column-14-hero.jpg','column-15-hero.jpg')
T14="발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다"
T="검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요"
D="수족냉증 1부. 젊은 분들의 손발 냉증은 대부분 손발 혈관이 추위와 긴장에 예민하게 반응하는 체질입니다. 젊은 여성과 남성의 냉증 차이, 병원 진료가 필요한 신호, 냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관을 정리했습니다."
assert T14 in e; e=e.replace(T14,T)
d0=e.index("    desc = "); d1=e.index("\n",d0); e=e[:d0]+'    desc = "'+D+'"'+e[d1:]
R=[('"datePublished": "2026-12-07"','"datePublished": "2026-12-09"'),
('"name": "발목을 삐면 인대가 늘어난 건가요?", "item"','"name": "검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?", "item"'),
('content="2026-12-07"','content="2026-12-09"'),
('<span class="chip">칼럼 · 발목염좌</span>','<span class="chip">칼럼 · 수족냉증 1부</span>'),
('<time datetime="2026-12-07">2026.12.07</time>','<time datetime="2026-12-09">2026.12.09</time>'),
('https://blog.naver.com/jgkorea8275/224507088159','https://blog.naver.com/jgkorea8275/224510029715'),
("      {chk('발목염좌 3단계와 단계별 회복 기간')}\n      {chk('엑스레이가 필요한 경우와 함께 다치기 쉬운 골절')}\n      {chk('처음 일주일 관리법, 침 치료의 역할과 재발 예방')}",
 "      {chk('젊은 분들의 손발이 찬 이유')}\n      {chk('병원 진료를 받아 봐야 하는 신호')}\n      {chk('냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관')}"),
('''      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-13.html">칼럼 · 테니스엘보, 왜 자꾸 도질까요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>''',
'''      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-12.html">칼럼 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?{ic("chev")}</a></li>
      <li><a href="column-2.html">칼럼 · "침 한방에 낫게 해주소~" 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>'''),
]
for a,b in R:
    assert a in e,a[:70]; e=e.replace(a,b)
a=e[e.index("    toc = [("):e.index("    chk = lambda")]
e=e.replace(a,"""    toc = [('s1', '손발이 찬 것도 병인가요?'), ('s2', '젊은 사람이 왜 손발이 찰까요?'), ('s3', '그래도 한 번은 확인해 볼 신호'),
           ('s4', '내 냉증은 어떤 유형일까요?'), ('s5', '치료는 어떻게 하나요?'), ('s6', '오늘부터 해 볼 작은 습관'), ('s7', '오늘 꼭 기억하실 3가지')]
""")
b0=e.index('  <div class="prose" data-size="0">\n')+len('  <div class="prose" data-size="0">\n'); b1=e.index('  </div>\n\n  <aside class="ccta"')
e=e[:b0]+open('/home/claude/tools/column15_body.html').read()+e[b1:]
assert 'column-14-' not in e and '인대' not in e and '염좌' not in e
s=s[:k]+e+s[k:]
a="    open(os.path.join(OUT, 'column-14.html'), 'w').write(v2(column14()))"
assert a in s; s=s.replace(a,a+"\n    open(os.path.join(OUT, 'column-15.html'), 'w').write(v2(column15()))")
a='    <div class="col-list">\n'
assert s.count(a)==1
s=s.replace(a,a+'''    <a class="colcard" href="column-15.html">
      <img src="images/column-15-hero.jpg" alt="수족냉증 1편 · 검사는 괜찮다는데, 손발은 왜 찰까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 수족냉증 1부</span>
        <h3>검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요</h3>
        <p>"원장님, 저는 왜 이렇게 손발이 찰까요?" 젊은 분들의 손발이 찬 이유, 병원 진료가 필요한 신호, 냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관을 정리했습니다.</p>
        <time datetime="2026-12-09">2026.12.09</time>
      </div>
    </a>
''')
a="POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s=s.replace(a,a+"    {'url': 'column-15.html', 'title': "+repr(T)+", 'date': 'Wed, 09 Dec 2026 16:24:00 +0900', 'cat': '칼럼',\n     'desc': "+repr(D)+",\n     'img': 'images/column-15-hero.jpg'},\n")
s=re.sub(r"^VER = '[0-9a-z]+'","VER = '20261210'",s,flags=re.M)
open(p,'w').write(s); print('ok')
