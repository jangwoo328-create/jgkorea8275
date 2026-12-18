import re
p = '/home/claude/draft/build.py'
s = open(p).read()
assert 'def column20' not in s and 'def column19' in s

i = s.index("\nCOL19_URL = ")
j = s.index("\ndef column19():") + 5
k = s.index("\ndef ", j)
e = s[i:k]
e = e.replace('COL19', 'COL20').replace('def column19', 'def column20')
e = e.replace('column-19.html', 'column-20.html').replace('column-19-hero.jpg', 'column-20-hero.jpg')

T19 = "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요? — 진료실에서 흔히 보는 뒷머리 두통 네 가지"
T = "무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법"
D = ("퇴행성 무릎 관절염은 나빠지는 속도보다 회복하는 속도가 빠르면 편해지는 '관리하는 병'입니다. "
     "치료 기간, 아플 때 걷기 운동, 무릎에 찬 물, 체중·근력운동·쪼그려 앉기·계단 관리, "
     "한의원 치료와 주사·인공관절 수술을 생각할 때를 정리했습니다.")
assert e.count(T19) >= 2, e.count(T19)
e = e.replace(T19, T)

d0 = e.index("    desc = ")
d1 = e.index("\n", d0)
e = e[:d0] + '    desc = "' + D + '"' + e[d1:]

R = [
    ('"datePublished": "2026-12-15"', '"datePublished": "2026-12-17"'),
    ('"name": "뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?", "item"', '"name": "무릎 관절염, 꼭 수술해야 하나요?", "item"'),
    ('content="2026-12-15"', 'content="2026-12-17"'),
    ('<span class="chip">칼럼 · 뒷머리 두통</span>', '<span class="chip">칼럼 · 무릎 관절염</span>'),
    ('<time datetime="2026-12-15">2026.12.15</time>', '<time datetime="2026-12-17">2026.12.17</time>'),
    ('https://blog.naver.com/jgkorea8275/224516888900', 'https://blog.naver.com/jgkorea8275/224520298555'),
    ("      {chk('진료실에서 흔히 보는 뒷머리 두통 네 가지')}\n"
     "      {chk('먼저 병원에 가야 하는 두통의 위험 신호')}\n"
     "      {chk('두통약을 자주·겹쳐 먹으면 생기는 문제와 한의원 치료')}",
     "      {chk('얼마나 치료해야 하는지, 아플 때 걸어도 되는지')}\n"
     "      {chk('무릎에 찬 물과 집에서 하는 무릎 관리 네 가지')}\n"
     "      {chk('한의원 치료와 주사·인공관절 수술을 생각할 때')}"),
    ('      <li><a href="column-18.html">칼럼 · 목디스크 예방을 위한 5가지 생활습관{ic("chev")}</a></li>\n'
     '      <li><a href="column-5.html">칼럼 · 자고 일어났더니 목이 안 돌아가요 (목 담결림){ic("chev")}</a></li>\n'
     '      <li><a href="column-7.html">칼럼 · 얼굴이 떨리고 저릴 때, 걱정해야 할까요?{ic("chev")}</a></li>',
     '      <li><a href="column-1.html">칼럼 · 삐끗했는데 왜 이렇게 오래 가죠?{ic("chev")}</a></li>\n'
     '      <li><a href="column-2.html">칼럼 · 근육통 회복 속도를 결정하는 네 가지 요인{ic("chev")}</a></li>\n'
     '      <li><a href="column-6.html">칼럼 · 침 치료 원리, 과학적으로 쉽게 설명드립니다{ic("chev")}</a></li>'),
]
for a, b in R:
    assert a in e, a[:80]
    e = e.replace(a, b)

a = e[e.index("    toc = ["):e.index("    chk = lambda")]
e = e.replace(a, "    toc = [('s1', '나빠지는 속도와 회복하는 속도'), ('s2', '얼마나 치료해야 낫나요?'), ('s3', '아픈데 걷기 운동 해도 되나요?'),\n"
                 "           ('s4', '무릎에 물이 찼다는데, 빼야 하나요?'), ('s5', '집에서 하는 무릎 관리 네 가지'), ('s6', '한의원 치료'),\n"
                 "           ('s7', '주사나 수술은 언제 하나요?'), ('s8', '꼭 기억하세요')]\n")

b0 = e.index('  <div class="prose" data-size="0">\n') + len('  <div class="prose" data-size="0">\n')
b1 = e.index('  </div>\n\n  <aside class="ccta"')
e = e[:b0] + open('/home/claude/tools/column20_body.html').read() + e[b1:]
assert 'column-19-' not in e and '두통' not in e

s = s[:k] + e + s[k:]

a = "    open(os.path.join(OUT, 'column-19.html'), 'w').write(v2(column19()))"
assert a in s
s = s.replace(a, a + "\n    open(os.path.join(OUT, 'column-20.html'), 'w').write(v2(column20()))")

a = '    <div class="col-list">\n'
assert s.count(a) == 1
s = s.replace(a, a + '''    <a class="colcard" href="column-20.html">
      <img src="images/column-20-hero.jpg" alt="무릎 관절염 · 무릎 관절염, 꼭 수술해야 하나요?" width="743" height="743" loading="lazy">
      <div class="body">
        <span class="chip">칼럼 · 무릎 관절염</span>
        <h3>무릎 관절염, 꼭 수술해야 하나요? — 퇴행성 무릎 관절염, 회복하는 속도를 높이는 관리법</h3>
        <p>"원장님, 연골이 닳았다는데 꼭 수술해야 하나요?" 치료 기간, 아플 때 걷기 운동, 무릎에 찬 물, 집에서 하는 무릎 관리, 주사와 수술을 생각할 때까지 하나씩 답했습니다.</p>
        <time datetime="2026-12-17">2026.12.17</time>
      </div>
    </a>
''')

a = "POSTS = [  # 최신 글이 위로. 새 칼럼·에세이를 올리면 여기에 한 줄 추가\n"
assert a in s
s = s.replace(a, a + "    {'url': 'column-20.html', 'title': " + repr(T) + ", 'date': 'Thu, 17 Dec 2026 09:00:00 +0900', 'cat': '칼럼',\n"
              "     'desc': " + repr(D) + ",\n     'img': 'images/column-20-hero.jpg'},\n")

# [근육통·관절통] 목록 창: 10번 추가
a = "              ('9', '뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?', 'column-19.html')]"
assert a in s
s = s.replace(a, "              ('9', '뒷머리가 찌릿찌릿, 머리 속에 문제가 생긴 걸까요?', 'column-19.html'),\n"
                 "              ('10', '무릎 관절염, 꼭 수술해야 하나요?', 'column-20.html')]")
a = "'9': '뒷머리 두통'}"
assert s.count(a) == 1
s = s.replace(a, "'9': '뒷머리 두통', '10': '무릎 관절염'}")

s = re.sub(r"^VER = '[0-9a-z]+'", "VER = '20261218'", s, flags=re.M)
open(p, 'w').write(s)
print('ok')
