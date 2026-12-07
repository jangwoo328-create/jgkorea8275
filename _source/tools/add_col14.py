import re
p='/home/claude/draft/build.py';s=open(p).read()
assert 'def column14' not in s
i=s.index("\nCOL13_URL = "); j=s.index("\ndef column13():")+5; k=s.index("\ndef ", j)
e=s[i:k].replace('COL13','COL14').replace('def column13','def column14').replace('column-13.html','column-14.html').replace('column-13-hero.jpg','column-14-hero.jpg')
T13="테니스엘보, 왜 자꾸 도질까요? — 테니스엘보와 같은 건병증이 오래가는 이유와 치료"
T="발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다"
D="발목을 삐었다는 것은 인대가 늘어난 게 아니라 찢어졌다는 뜻입니다. 발목염좌 3단계와 회복 기간, 엑스레이가 필요한 경우와 함께 다치기 쉬운 골절, 처음 일주일 관리법, 침 치료의 역할과 재발 예방을 정리했습니다."
assert T13 in e; e=e.replace(T13,T)
d0=e.index("    desc = "); d1=e.index("\n",d0); e=e[:d0]+'    desc = "'+D+'"'+e[d1:]
R=[('"datePublished": "2026-12-03"','"datePublished": "2026-12-07"'),
('"name": "테니스엘보, 왜 자꾸 도질까요?", "item"','"name": "발목을 삐면 인대가 늘어난 건가요?", "item"'),
('content="2026-12-03"','content="2026-12-07"'),
('<span class="chip">칼럼 · 테니스엘보</span>','<span class="chip">칼럼 · 발목염좌</span>'),
('<time datetime="2026-12-03">2026.12.03</time>','<time datetime="2026-12-07">2026.12.07</time>'),
('https://blog.naver.com/jgkorea8275/224502983472','https://blog.naver.com/jgkorea8275/224507088159'),
("      {chk('테니스엘보가 오래가고 자꾸 도지는 이유')}\n      {chk('스테로이드 주사와 침·전침 치료, 연구로 본 효과')}\n      {chk('회복 기간과 집에서 하는 운동 두 가지')}",
 "      {chk('발목염좌 3단계와 단계별 회복 기간')}\n      {chk('엑스레이가 필요한 경우와 함께 다치기 쉬운 골절')}\n      {chk('처음 일주일 관리법, 침 치료의 역할과 재발 예방')}"),
('''      <li><a href="column-8.html">칼럼 · 어깨 힘줄(회전근개) 부분 파열, 수술해야 하나요?{ic("chev")}</a></li>
      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>''',
'''      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>
      <li><a href="column-13.html">칼럼 · 테니스엘보, 왜 자꾸 도질까요?{ic("chev")}</a></li>'''),
]
for a,b in R:
    assert a in e,a[:70]; e=e.replace(a,b)
a=e[e.index("    toc = [("):e.index("    chk = lambda")]
e=e.replace(a,"""    toc = [('s1', "'삐었다'는 것, 정확히 무슨 뜻일까요?"), ('s2', '얼마나 찢어졌느냐에 따라 세 단계로 나눕니다'), ('s3', '인대만 다쳤을까요? 뼈부터 확인합니다'),
           ('s4', '처음 일주일, 어떻게 관리할까요?'), ('s5', '침 치료는 어떤 도움을 주나요?'), ('s6', '같은 1단계인데, 누구는 빨리 낫고 누구는 오래 갑니다'), ('s7', '오늘 꼭 기억하실 3가지')]
""")
b0=e.index('  <div class="prose" data-size="0">\n')+len('  <div class="prose" data-size="0">\n'); b1=e.index('  </div>\n\n  <aside class="ccta"')
e=e[:b0]+open('/home/claude/tools/column14_body.html').read()+e[b1:]
assert 'column-13-' not in e and '테니스엘보' not in e.replace('칼럼 · 테니스엘보, 왜 자꾸 도질까요?','')
s=s[:k]+e+s[k:]
a="    open(os.path.join(OUT, 'column-13.html'), 'w').write(v2(column13()))"
assert a in s; s=s.replace(a,a+"\n    open(os.path.join(OUT, 'column-14.html'), 'w').write(v2(column14()))")
a='    <div class="col-list">\n'
assert s.count(a)==1
s=s.replace(a,a+'''    <a class="colcard" href="column-14.html">
      <img src="images/column-14-hero.jpg" alt="발목염좌 · 발목 삐면 인대가 늘어난 건가요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 발목염좌</span>
        <h3>발목을 삐면 인대가 늘어난 건가요? — 발목염좌, 늘어난 게 아니라 찢어진 것입니다</h3>
        <p>"원장님, 침 몇 번 맞으면 낫죠?" 발목염좌 3단계와 회복 기간, 엑스레이가 필요한 경우, 처음 일주일 관리법과 침 치료의 역할, 다시 삐지 않는 법을 정리했습니다.</p>
        <time datetime="2026-12-07">2026.12.07</time>
      </div>
    </a>
''')
a="POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s=s.replace(a,a+"    {'url': 'column-14.html', 'title': "+repr(T)+", 'date': 'Mon, 07 Dec 2026 12:57:00 +0900', 'cat': '칼럼',\n     'desc': "+repr(D)+",\n     'img': 'images/column-14-hero.jpg'},\n")
a="              ('7', '테니스엘보, 왜 자꾸 도질까요?', 'column-13.html')]"
assert a in s
s=s.replace(a,"              ('7', '테니스엘보, 왜 자꾸 도질까요?', 'column-13.html'),\n              ('8', '발목을 삐면 인대가 늘어난 건가요?', 'column-14.html')]")
a="'7': '테니스엘보'}"
assert a in s; s=s.replace(a,"'7': '테니스엘보', '8': '발목염좌'}")
s=re.sub(r"^VER = '[0-9a-z]+'","VER = '20261207'",s,flags=re.M)
open(p,'w').write(s); print('ok')
