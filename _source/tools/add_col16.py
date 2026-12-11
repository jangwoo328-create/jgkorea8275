import re
p='/home/claude/draft/build.py';s=open(p).read()
assert 'def column16' not in s
i=s.index("\nCOL15_URL = "); j=s.index("\ndef column15():")+5; k=s.index("\ndef ", j)
e=s[i:k].replace('COL15','COL16').replace('def column15','def column16').replace('column-15.html','column-16.html').replace('column-15-hero.jpg','column-16-hero.jpg')
T15="검사는 괜찮다는데, 손발은 왜 이렇게 찰까요? — 젊은 분들의 손발 냉증, 병이 아니라고 그냥 참지 마세요"
T="평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호"
D="수족냉증 2부. 평생 그래 왔고 양쪽이 비슷하며 움직이면 풀리는 손발 냉증은 대개 체질입니다. 어르신 냉증이 젊은 분들과 다른 점, 신경·허리·혈관·약이 원인인 냉증 구별법, 병원 진료와 119가 필요한 신호, 치료와 화상을 피하는 생활 습관을 정리했습니다."
assert T15 in e; e=e.replace(T15,T)
d0=e.index("    desc = "); d1=e.index("\n",d0); e=e[:d0]+'    desc = "'+D+'"'+e[d1:]
R=[('"datePublished": "2026-12-09"','"datePublished": "2026-12-10"'),
('"name": "검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?", "item"','"name": "평생 손이 찼는데, 나이 들어서도 괜찮을까요?", "item"'),
('content="2026-12-09"','content="2026-12-10"'),
('<span class="chip">칼럼 · 수족냉증 1부</span>','<span class="chip">칼럼 · 수족냉증 2부</span>'),
('<time datetime="2026-12-09">2026.12.09</time>','<time datetime="2026-12-10">2026.12.10</time>'),
('https://blog.naver.com/jgkorea8275/224510029715','https://blog.naver.com/jgkorea8275/224511414073'),
("      {chk('젊은 분들의 손발이 찬 이유')}\n      {chk('병원 진료를 받아 봐야 하는 신호')}\n      {chk('냉증의 네 가지 유형과 치료, 오늘부터 해 볼 습관')}",
 "      {chk('어르신 손발 냉증이 젊은 분들과 다른 점')}\n      {chk('체질·신경·허리·혈관·약, 원인별로 구별하는 법')}\n      {chk('꼭 살펴봐야 할 신호와 치료, 화상을 피하는 생활 습관')}"),
('''      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>
      <li><a href="column-12.html">칼럼 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?{ic("chev")}</a></li>
      <li><a href="column-2.html">칼럼 · "침 한방에 낫게 해주소~" 근육통 회복 속도를 결정하는 네가지 요인{ic("chev")}</a></li>''',
'''      <li><a href="column-15.html">칼럼 · 수족냉증 1부 · 검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?{ic("chev")}</a></li>
      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>'''),
]
for a,b in R:
    assert a in e,a[:70]; e=e.replace(a,b)
a=e[e.index("    toc = [("):e.index("    chk = lambda")]
e=e.replace(a,"""    toc = [('s1', '어르신 손발 냉증, 젊은 분들과 무엇이 다를까요?'), ('s2', '만져 보면 따뜻한데 시린 손발'), ('s3', '정말로 차가워지는 손발'),
           ('s4', '드시는 약도 살펴보세요'), ('s5', '꼭 살펴봐야 할 신호'), ('s6', '치료는 어떻게 하나요?'), ('s7', '어르신 손발을 지키는 생활 습관'), ('s8', '오늘 꼭 기억하실 3가지')]
""")
b0=e.index('  <div class="prose" data-size="0">\n')+len('  <div class="prose" data-size="0">\n'); b1=e.index('  </div>\n\n  <aside class="ccta"')
e=e[:b0]+open('/home/claude/tools/column16_body.html').read()+e[b1:]
assert 'column-15-' not in e and '젊은 여성' not in e
s=s[:k]+e+s[k:]
a="    open(os.path.join(OUT, 'column-15.html'), 'w').write(v2(column15()))"
assert a in s; s=s.replace(a,a+"\n    open(os.path.join(OUT, 'column-16.html'), 'w').write(v2(column16()))")
# 1부 끝 안내에 2부 링크
a='<p class="note">다음 글에서는 어르신들의 손발 냉증을 다루겠습니다. 젊은 분들의 손발 냉증과는 조금 다른 점들도 있고, 꼭 살펴봐야 할 점도 있습니다.</p>'
assert s.count(a)==1
s=s.replace(a,'<p class="note">어르신들의 손발 냉증은 <a href="column-16.html">수족냉증 2부 「평생 손이 찼는데, 나이 들어서도 괜찮을까요?」</a>에서 이어집니다. 젊은 분들의 손발 냉증과는 조금 다른 점들도 있고, 꼭 살펴봐야 할 점도 있습니다.</p>')
a='    <div class="col-list">\n'
assert s.count(a)==1
s=s.replace(a,a+'''    <a class="colcard" href="column-16.html">
      <img src="images/column-16-hero.jpg" alt="수족냉증 2편 · 평생 손이 찼는데, 괜찮을까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 수족냉증 2부</span>
        <h3>평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호</h3>
        <p>"원장님, 나이 들어서도 손발이 차요" 어르신 냉증이 젊은 분들과 다른 점, 신경·허리·혈관·약이 원인인 냉증 구별법, 꼭 살펴봐야 할 신호와 생활 습관을 정리했습니다.</p>
        <time datetime="2026-12-10">2026.12.10</time>
      </div>
    </a>
''')
a="POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s=s.replace(a,a+"    {'url': 'column-16.html', 'title': "+repr(T)+", 'date': 'Fri, 11 Dec 2026 13:00:00 +0900', 'cat': '칼럼',\n     'desc': "+repr(D)+",\n     'img': 'images/column-16-hero.jpg'},\n")
s=re.sub(r"^VER = '[0-9a-z]+'","VER = '20261211'",s,flags=re.M)
open(p,'w').write(s); print('ok')
