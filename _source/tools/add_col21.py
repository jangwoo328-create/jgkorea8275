import re
p = '/home/claude/draft/build.py'
s = open(p).read()
assert 'def column21' not in s and 'def column20' in s

i = s.index("\nCOL20_URL = ")
j = s.index("\ndef column20():") + 5
k = s.index("\ndef ", j)
e = s[i:k]
e = e.replace('COL20', 'COL21').replace('def column20', 'def column21')
e = e.replace('column-20.html', 'column-21.html').replace('column-20-hero.jpg', 'column-21-hero.jpg')

T19 = "무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법"
T = "부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요? — 부항 자국이 생기는 이유와 흔한 오해"
D = ("부항 자국이 검붉다는 이유만으로 몸 상태가 나쁘다고 판단할 수는 없습니다. 부항 자국이 생기는 원리, "
     "건식부항과 습식부항의 차이, 습식부항에서 나온 피가 '나쁜 피'가 아닌 이유, 알맞은 부항 시간, "
     "부항이 도움이 되는 경우와 집에서 사혈부항을 하면 안 되는 이유를 정리했습니다.")
assert e.count(T19) >= 2, e.count(T19)
e = e.replace(T19, T)

d0 = e.index("    desc = ")
d1 = e.index("\n", d0)
e = e[:d0] + '    desc = "' + D + '"' + e[d1:]

R = [
    ('"datePublished": "2026-12-17"', '"datePublished": "2026-12-18"'),
    ('"name": "무릎 관절염, 꼭 수술해야 하나요?", "item"', '"name": "부항 자국이 진하면 정말 \'나쁜 피\'가 많은 걸까요?", "item"'),
    ('content="2026-12-17"', 'content="2026-12-18"'),
    ('<span class="chip">칼럼 · 무릎 관절염</span>', '<span class="chip">칼럼 · 부항요법</span>'),
    ('<time datetime="2026-12-17">2026.12.17</time>', '<time datetime="2026-12-18">2026.12.18</time>'),
    ('https://blog.naver.com/jgkorea8275/224520298555', 'https://blog.naver.com/jgkorea8275/224521409300'),
    ("      {chk('얼마나 치료해야 하는지, 아플 때 걸어도 되는지')}\n"
     "      {chk('무릎에 찬 물과 집에서 하는 무릎 관리 네 가지')}\n"
     "      {chk('한의원 치료와 주사·인공관절 수술을 생각할 때')}",
     "      {chk('부항 자국이 생기는 이유와 색깔의 의미')}\n"
     "      {chk('건식부항과 습식부항의 차이, 습식부항에서 나온 피')}\n"
     "      {chk('알맞은 부항 시간과 집에서 사혈부항을 하면 안 되는 이유')}"),
    ('      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>\n'
     '      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네 가지 요인{ic("chev")}</a></li>\n'
     '      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>',
     '      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>\n'
     '      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>\n'
     '      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>'),
]
for a, b in R:
    assert a in e, a[:80]
    e = e.replace(a, b)

a = e[e.index("    toc = ["):e.index("    chk = lambda")]
e = e.replace(a, "    toc = [('s1', '펠프스의 어깨에 남은 동그란 자국'), ('s2', '부항 자국은 왜 생길까요?'), ('s3', '건식부항과 습식부항'),\n"
                 "           ('s4', '습식부항에서 나온 피는 나쁜 피인가요?'), ('s5', '부항은 오래 붙일수록 좋을까요?'), ('s6', '부항은 어디에 도움이 될까요?'),\n"
                 "           ('s7', '집에서 피를 내는 부항은 하지 마세요'), ('s8', '마치며')]\n")

b0 = e.index('  <div class="prose" data-size="0">\n') + len('  <div class="prose" data-size="0">\n')
b1 = e.index('  </div>\n\n  <aside class="ccta"')
e = e[:b0] + open('/home/claude/tools/column21_body.html').read() + e[b1:]
assert 'column-20-' not in e and '연골' not in e

s = s[:k] + e + s[k:]

a = "    open(os.path.join(OUT, 'column-20.html'), 'w').write(v2(column20()))"
assert a in s
s = s.replace(a, a + "\n    open(os.path.join(OUT, 'column-21.html'), 'w').write(v2(column21()))")

a = '    <div class="col-list">\n'
assert s.count(a) == 1
s = s.replace(a, a + '''    <a class="colcard" href="column-21.html">
      <img src="images/column-21-hero.jpg" alt="부항요법 · 부항 자국이 진하면 나쁜 피가 많은 걸까요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 부항요법</span>
        <h3>부항 자국이 진하면 정말 '나쁜 피'가 많은 걸까요? — 부항 자국이 생기는 이유와 흔한 오해</h3>
        <p>"원장님, 여기는 왜 이렇게 시커멓게 됐어요?" 부항 자국이 생기는 원리, 건식부항과 습식부항의 차이, 습식부항에서 나온 피의 정체, 알맞은 부항 시간을 정리했습니다.</p>
        <time datetime="2026-12-18">2026.12.18</time>
      </div>
    </a>
''')

a = "POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s = s.replace(a, a + "    {'url': 'column-21.html', 'title': " + repr(T) + ", 'date': 'Fri, 18 Dec 2026 11:30:00 +0900', 'cat': '칼럼',\n"
              "     'desc': " + repr(D) + ",\n     'img': 'images/column-21-hero.jpg'},\n")

# 04 치료 방법 · 05 부항요법에 칼럼 링크
a = "    ('부항요법', '건식부항과 습식부항(피 뽑는 부항)을 상태에 맞게 번갈아 시행합니다.'),"
assert s.count(a) == 1
s = s.replace(a, "    ('부항요법', '건식부항과 습식부항(피 뽑는 부항)을 상태에 맞게 번갈아 시행합니다.', ('column-21.html', '칼럼 · 부항 자국이 진하면 정말 나쁜 피가 많은 걸까요?')),")

s = re.sub(r"^VER = '[0-9a-z]+'", "VER = '20261219'", s, flags=re.M)
open(p, 'w').write(s)
print('ok')
