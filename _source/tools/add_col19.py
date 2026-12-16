import re
p = '/home/claude/draft/build.py'
s = open(p).read()
assert 'def column19' not in s and 'def column18' in s

i = s.index("\nCOL18_URL = ")
j = s.index("\ndef column18():") + 5
k = s.index("\ndef ", j)
e = s[i:k]
e = e.replace('COL18', 'COL19').replace('def column18', 'def column19')
e = e.replace('column-18.html', 'column-19.html').replace('column-18-hero.jpg', 'column-19-hero.jpg')

T18 = "목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법"
T = "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지"
D = ("뒷머리 두통은 머리 속보다 목·어깨 근육과 신경에서 오는 경우가 많습니다. 근육성 두통, 후두신경통(대후두신경 포착), "
     "경추성 두통, 감기 기운 두통의 특징과 먼저 병원에 가야 하는 위험 신호, 약물과용두통과 아세트아미노펜 중복 복용, "
     "한의원 치료와 집에서 하는 관리를 정리했습니다.")
assert e.count(T18) >= 2, e.count(T18)
e = e.replace(T18, T)

d0 = e.index("    desc = ")
d1 = e.index("\n", d0)
e = e[:d0] + '    desc = "' + D + '"' + e[d1:]

R = [
    ('"datePublished": "2026-12-14"', '"datePublished": "2026-12-15"'),
    ('"name": "목디스크 예방을 위한 5가지 생활습관", "item"', '"name": "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?", "item"'),
    ('content="2026-12-14"', 'content="2026-12-15"'),
    ('<span class="chip">칼럼 · 목디스크 예방</span>', '<span class="chip">칼럼 · 뒷머리 두통</span>'),
    ('<time datetime="2026-12-14">2026.12.14</time>', '<time datetime="2026-12-15">2026.12.15</time>'),
    ('https://blog.naver.com/jgkorea8275/224515352020', 'https://blog.naver.com/jgkorea8275/224516888900'),
    ("      {chk('고개를 숙일수록 목이 받는 무게')}\n"
     "      {chk('스마트폰·컴퓨터·소파 자세와 내 목에 맞는 베개')}\n"
     "      {chk('집에서 하는 턱 당기기·날개뼈 모으기 운동')}",
     "      {chk('진료실에서 흔히 보는 뒷머리 두통 네 가지')}\n"
     "      {chk('먼저 병원에 가야 하는 두통의 위험 신호')}\n"
     "      {chk('두통약을 자주·겹쳐 먹으면 생기는 문제와 한의원 치료')}"),
    ('      <li><a href="column-17.html">칼럼 · 목과 등통증이 팔까지 내려가면 목디스크일까요?{ic("chev")}</a></li>\n'
     '      <li><a href="column-10.html">칼럼 · 요통을 예방하는 습관 3가지{ic("chev")}</a></li>\n'
     '      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>',
     '      <li><a href="column-18.html">칼럼 · 목디스크 예방을 위한 5가지 생활습관{ic("chev")}</a></li>\n'
     '      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>\n'
     '      <li><a href="column-7.html">칼럼 · 얼굴이 떨리고 저릴 때, 걱정해야 할까요?{ic("chev")}</a></li>'),
]
for a, b in R:
    assert a in e, a[:80]
    e = e.replace(a, b)

a = e[e.index("    toc = ["):e.index("    chk = lambda")]
e = e.replace(a, "    toc = [('s1', '머리 바깥의 문제인 경우가 많습니다'), ('s2', '근육성 두통'), ('s3', '후두신경통'), ('s4', '경추성 두통'),\n"
                 "           ('s5', '감기 기운이 있을 때 오는 두통'), ('s6', '먼저 병원으로 가야 할 때'), ('s7', '두통약, 자주 드시면'),\n"
                 "           ('s8', '한의원 치료'), ('s9', '꼭 기억하세요')]\n")

b0 = e.index('  <div class="prose" data-size="0">\n') + len('  <div class="prose" data-size="0">\n')
b1 = e.index('  </div>\n\n  <aside class="ccta"')
e = e[:b0] + open('/home/claude/tools/column19_body.html').read() + e[b1:]
assert 'column-18-' not in e and '베개 높이' not in e

s = s[:k] + e + s[k:]

a = "    open(os.path.join(OUT, 'column-18.html'), 'w').write(v2(column18()))"
assert a in s
s = s.replace(a, a + "\n    open(os.path.join(OUT, 'column-19.html'), 'w').write(v2(column19()))")

a = '    <div class="col-list">\n'
assert s.count(a) == 1
s = s.replace(a, a + '''    <a class="colcard" href="column-19.html">
      <img src="images/column-19-hero.jpg" alt="뒷머리 두통 · 뒷머리가 찌릿찌릿, 머리 속 문제일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 뒷머리 두통</span>
        <h3>뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지</h3>
        <p>"혹시 머리 속에 뭐가 생긴 건 아닐까요?" 근육성 두통, 후두신경통, 경추성 두통, 감기 두통의 특징과 먼저 병원에 가야 하는 신호, 두통약을 드실 때 조심할 점을 정리했습니다.</p>
        <time datetime="2026-12-15">2026.12.15</time>
      </div>
    </a>
''')

a = "POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s = s.replace(a, a + "    {'url': 'column-19.html', 'title': " + repr(T) + ", 'date': 'Tue, 15 Dec 2026 12:32:00 +0900', 'cat': '칼럼',\n"
              "     'desc': " + repr(D) + ",\n     'img': 'images/column-19-hero.jpg'},\n")

# [근육통·관절통] 목록 창: 9번 추가
a = "              ('8', '발목을 삐면 인대가 늘어난 건가요?', 'column-14.html')]"
assert a in s
s = s.replace(a, "              ('8', '발목을 삐면 인대가 늘어난 건가요?', 'column-14.html'),\n"
                 "              ('9', '뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?', 'column-19.html')]")
a = "'8': '발목염좌'}"
assert s.count(a) == 1
s = s.replace(a, "'8': '발목염좌', '9': '뒷머리 두통'}")

open(p, 'w').write(s)
print('ok')
