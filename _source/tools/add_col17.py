import re
p = '/home/claude/draft/build.py'
s = open(p).read()
assert 'def column17' not in s

i = s.index("\nCOL16_URL = ")
j = s.index("\ndef column16():") + 5
k = s.index("\ndef ", j)
e = s[i:k]
e = e.replace('COL16', 'COL17').replace('def column16', 'def column17')
e = e.replace('column-16.html', 'column-17.html').replace('column-16-hero.jpg', 'column-17-hero.jpg')

T16 = "평생 손이 찼는데, 나이 들어서도 괜찮을까요? — 어르신 손발 냉증, 젊은 분들과 다른 점과 꼭 살펴봐야 할 신호"
T = "목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지"
D = ("목디스크(경추 추간판 탈출증)는 뒷목·어깨·날개뼈 안쪽 통증으로 시작해 팔 저림으로 이어지는 경우가 많습니다. "
     "대표 증상과 헷갈리기 쉬운 질환, 수술이 필요한 신호(경추 척수증), 회복 기간과 좋아지는 신호, "
     "디스크 위치별로 팔 저린 곳, 양방·한방 치료를 정리했습니다.")
assert e.count(T16) == 2, e.count(T16)
e = e.replace(T16, T)

d0 = e.index("    desc = ")
d1 = e.index("\n", d0)
e = e[:d0] + '    desc = "' + D + '"' + e[d1:]

R = [
    ('"datePublished": "2026-12-10"', '"datePublished": "2026-12-12"'),
    ('"name": "평생 손이 찼는데, 나이 들어서도 괜찮을까요?", "item"', '"name": "목과 등통증이 팔까지 내려가면 목디스크일까요?", "item"'),
    ('content="2026-12-10"', 'content="2026-12-12"'),
    ('<span class="chip">칼럼 · 수족냉증 2부</span>', '<span class="chip">칼럼 · 목디스크</span>'),
    ('<time datetime="2026-12-10">2026.12.10</time>', '<time datetime="2026-12-12">2026.12.12</time>'),
    ('https://blog.naver.com/jgkorea8275/224511414073', 'https://blog.naver.com/jgkorea8275/224513248244'),
    ("      {chk('어르신 손발 냉증이 젊은 분들과 다른 점')}\n"
     "      {chk('체질·신경·허리·혈관·약, 원인별로 구별하는 법')}\n"
     "      {chk('꼭 살펴봐야 할 신호와 치료, 화상을 피하는 생활 습관')}",
     "      {chk('목디스크의 대표 증상과 헷갈리기 쉬운 질환')}\n"
     "      {chk('수술을 미루면 안 되는 신호와 회복 기간')}\n"
     "      {chk('디스크 위치별로 팔 저린 곳, 양방·한방 치료')}"),
    ('      <li><a href="column-15.html">칼럼 · 수족냉증 1부 · 검사는 괜찮다는데, 손발은 왜 이렇게 찰까요?{ic("chev")}</a></li>\n'
     '      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>\n'
     '      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>',
     '      <li><a href="column-9.html">칼럼 · 허리디스크, 꼭 수술해야 하나요?{ic("chev")}</a></li>\n'
     '      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>\n'
     '      <li><a href="column-12.html">칼럼 · 젓가락질할 때 손이 떨려요, 혹시 파킨슨병일까요?{ic("chev")}</a></li>'),
]
for a, b in R:
    assert a in e, a[:80]
    e = e.replace(a, b)

a = e[e.index("    toc = ["):e.index("    chk = lambda")]
e = e.replace(a, "    toc = [('s1', '목디스크란?'), ('s2', '이런 증상이 나타납니다'), ('s3', '목디스크 생기면 수술해야 하나요?'),\n"
                 "           ('s4', '얼마나 치료하면 낫나요?'), ('s5', '디스크 위치에 따라 팔 저린 곳이 다릅니다'), ('s6', '양방 치료와 한방 치료'), ('s7', '꼭 기억하세요')]\n")

b0 = e.index('  <div class="prose" data-size="0">\n') + len('  <div class="prose" data-size="0">\n')
b1 = e.index('  </div>\n\n  <aside class="ccta"')
e = e[:b0] + open('/home/claude/tools/column17_body.html').read() + e[b1:]
assert 'column-16-' not in e and '수족냉증' not in e and '어르신' not in e

s = s[:k] + e + s[k:]

a = "    open(os.path.join(OUT, 'column-16.html'), 'w').write(v2(column16()))"
assert a in s
s = s.replace(a, a + "\n    open(os.path.join(OUT, 'column-17.html'), 'w').write(v2(column17()))")

a = '    <div class="col-list">\n'
assert s.count(a) == 1
s = s.replace(a, a + '''    <a class="colcard" href="column-17.html">
      <img src="images/column-17-hero.jpg" alt="목디스크 · 목과 등통증이 팔까지 내려가면 목디스크일까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 목디스크</span>
        <h3>목과 등통증이 팔까지 내려가면 목디스크일까요? — 증상부터 수술이 필요한 경우, 좋아지는 신호까지</h3>
        <p>"한 달째 뒷목이 뻐근했는데, 요 며칠은 팔까지 찌릿찌릿합니다." 목디스크의 대표 증상, 수술을 미루면 안 되는 신호, 회복 기간과 좋아지는 신호, 디스크 위치별로 팔 저린 곳을 정리했습니다.</p>
        <time datetime="2026-12-12">2026.12.12</time>
      </div>
    </a>
''')

a = "POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s = s.replace(a, a + "    {'url': 'column-17.html', 'title': " + repr(T) + ", 'date': 'Sat, 12 Dec 2026 09:23:00 +0900', 'cat': '칼럼',\n"
              "     'desc': " + repr(D) + ",\n     'img': 'images/column-17-hero.jpg'},\n")

# [허리·목디스크] 목록 창: 칼럼 11 다음에 추가
a = "            ('칼럼', '허리 삐끗했는데, 왜 다음 날 더 아플까요?', 'column-11.html', '급성요통'),\n"
assert a in s
s = s.replace(a, a + "            ('칼럼', '목과 등통증이 팔까지 내려가면 목디스크일까요?', 'column-17.html', '목디스크'),\n")

s = re.sub(r"^VER = '[0-9a-z]+'", "VER = '20261214'", s, flags=re.M)
open(p, 'w').write(s)
print('ok')
