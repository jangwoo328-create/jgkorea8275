import re
p = '/home/claude/draft/build.py'
s = open(p).read()
assert 'def column18' not in s

i = s.index("\nCOL17_URL = ")
j = s.index("\ndef column17():") + 5
k = s.index("\ndef ", j)
e = s[i:k]
e = e.replace('COL17', 'COL18').replace('def column17', 'def column18')
e = e.replace('column-17.html', 'column-18.html').replace('column-17-hero.jpg', 'column-18-hero.jpg')

T17 = "목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지"
T = "목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법"
D = ("목디스크를 막는 다섯 가지 생활습관. 고개를 60도 숙이면 목에 27kg 가까운 무게가 걸립니다. "
     "스마트폰·컴퓨터·소파 자세, 자세를 자주 바꾸는 법, 내 목에 맞는 베개 높이, "
     "집에서 하는 턱 당기기와 날개뼈 모으기 운동을 정리했습니다.")
assert e.count(T17) == 2, e.count(T17)
e = e.replace(T17, T)

d0 = e.index("    desc = ")
d1 = e.index("\n", d0)
e = e[:d0] + '    desc = "' + D + '"' + e[d1:]

R = [
    ('"datePublished": "2026-12-12"', '"datePublished": "2026-12-14"'),
    ('"name": "목과 등통증이 팔까지 내려가면 목디스크일까요?", "item"', '"name": "목디스크 예방을 위한 5가지 생활습관", "item"'),
    ('content="2026-12-12"', 'content="2026-12-14"'),
    ('<span class="chip">칼럼 · 목디스크</span>', '<span class="chip">칼럼 · 목디스크 예방</span>'),
    ('<time datetime="2026-12-12">2026.12.12</time>', '<time datetime="2026-12-14">2026.12.14</time>'),
    ('https://blog.naver.com/jgkorea8275/224513248244', 'https://blog.naver.com/jgkorea8275/224515352020'),
    ("      {chk('목디스크의 대표 증상과 헷갈리기 쉬운 질환')}\n"
     "      {chk('수술을 미루면 안 되는 신호와 회복 기간')}\n"
     "      {chk('디스크 위치별로 팔 저린 곳, 양방·한방 치료')}",
     "      {chk('고개를 숙일수록 목이 받는 무게')}\n"
     "      {chk('스마트폰·컴퓨터·소파 자세와 내 목에 맞는 베개')}\n"
     "      {chk('집에서 하는 턱 당기기·날개뼈 모으기 운동')}"),
    ('      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>\n'
     '      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>\n'
     '      <li><a href="column-12.html">칼럼 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?{ic("chev")}</a></li>',
     '      <li><a href="column-17.html">칼럼 · 목과 등통증이 팔까지 내려가면 목디스크일까요?{ic("chev")}</a></li>\n'
     '      <li><a href="column-10.html">칼럼 · 요통을 예방하는 습관 3가지{ic("chev")}</a></li>\n'
     '      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>'),
]
for a, b in R:
    assert a in e, a[:80]
    e = e.replace(a, b)

a = e[e.index("    toc = ["):e.index("    chk = lambda")]
e = e.replace(a, "    toc = [('s1', '고개를 숙이고 있는 시간을 줄이세요'), ('s2', '컴퓨터와 TV를 보는 자세'), ('s3', '오래 같은 자세로 있지 마세요'),\n"
                 "           ('s4', '내 목에 맞는 베개를 쓰세요'), ('s5', '목과 어깨 근육 관리'), ('s6', '꼭 기억하세요')]\n")

b0 = e.index('  <div class="prose" data-size="0">\n') + len('  <div class="prose" data-size="0">\n')
b1 = e.index('  </div>\n\n  <aside class="ccta"')
e = e[:b0] + open('/home/claude/tools/column18_body.html').read() + e[b1:]
assert 'column-17-' not in e and '경추 척수증' not in e

s = s[:k] + e + s[k:]

# 17편 끝 안내 문장을 18편으로 연결
a = '    <p class="note">다음 칼럼에서는 일상에서 실천할 수 있는 구체적인 목뼈 건강 관리법을 이어서 살펴보겠습니다.</p>'
assert s.count(a) == 1
s = s.replace(a, '    <p class="note"><a href="column-18.html">다음 칼럼</a>에서는 일상에서 실천할 수 있는 구체적인 목뼈 건강 관리법을 이어서 살펴봅니다.</p>')

a = "    open(os.path.join(OUT, 'column-17.html'), 'w').write(v2(column17()))"
assert a in s
s = s.replace(a, a + "\n    open(os.path.join(OUT, 'column-18.html'), 'w').write(v2(column18()))")

a = '    <div class="col-list">\n'
assert s.count(a) == 1
s = s.replace(a, a + '''    <a class="colcard" href="column-18.html">
      <img src="images/column-18-hero.jpg" alt="목디스크 예방 · 목디스크 예방을 위한 5가지 생활습관" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 목디스크 예방</span>
        <h3>목디스크 예방을 위한 5가지 생활습관 — 목뼈 건강을 지키는 일상 관리법</h3>
        <p>"원장님, 다시 안 아프려면 평소에 뭘 조심해야 해요?" 고개 숙이는 시간 줄이기, 컴퓨터·소파 자세, 자세 자주 바꾸기, 내 목에 맞는 베개, 목·어깨 근육 운동까지 정리했습니다.</p>
        <time datetime="2026-12-14">2026.12.14</time>
      </div>
    </a>
''')

a = "POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s = s.replace(a, a + "    {'url': 'column-18.html', 'title': " + repr(T) + ", 'date': 'Mon, 14 Dec 2026 13:20:00 +0900', 'cat': '칼럼',\n"
              "     'desc': " + repr(D) + ",\n     'img': 'images/column-18-hero.jpg'},\n")

# [허리·목디스크] 목록 창: 목디스크 다음에 추가
a = "            ('칼럼', '목과 등통증이 팔까지 내려가면 목디스크일까요?', 'column-17.html', '목디스크'),\n"
assert a in s
s = s.replace(a, a + "            ('칼럼', '목디스크 예방을 위한 5가지 생활습관', 'column-18.html', '목디스크 예방'),\n")

s = re.sub(r"^VER = '[0-9a-z]+'", "VER = '20261216'", s, flags=re.M)
open(p, 'w').write(s)
print('ok')
