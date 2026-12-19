
# ── 부위별 칼럼 찾기 (인체 그림) ─────────────────────────────
# 새 칼럼을 올리면 여기에 한 줄 추가: 'column-N.html': '부위 키' (여러 부위는 공백으로)
# 부위 키: head 머리·얼굴 / neck 목 / shoulder 어깨 / elbow 팔꿈치 / hand 손 / back 허리
#          knee 무릎 / calf 종아리 / foot 발목·발 / whole 온몸·치료
COL_PARTS = {
    'column-1.html': 'whole', 'column-2.html': 'whole', 'column-3.html': 'shoulder',
    'column-4.html': 'calf', 'column-5.html': 'neck', 'column-6.html': 'whole',
    'column-7.html': 'head', 'column-8.html': 'shoulder', 'column-9.html': 'back',
    'column-10.html': 'back', 'column-11.html': 'back', 'column-12.html': 'hand',
    'column-13.html': 'elbow', 'column-14.html': 'foot', 'column-15.html': 'hand foot',
    'column-16.html': 'hand foot', 'column-17.html': 'neck', 'column-18.html': 'neck',
    'column-19.html': 'head neck', 'column-20.html': 'knee', 'column-21.html': 'whole',
}
BODY_PARTS = [('head', '머리·얼굴'), ('neck', '목'), ('shoulder', '어깨'), ('elbow', '팔꿈치'), ('hand', '손'),
              ('back', '허리'), ('knee', '무릎'), ('calf', '종아리'), ('foot', '발목·발'), ('whole', '온몸·치료')]
# 그림 위 점 위치 (viewBox 0 0 200 440)
BODY_DOTS = {'head': [(100, 30)], 'neck': [(100, 70)], 'shoulder': [(66, 92), (134, 92)],
             'elbow': [(54, 160), (146, 160)], 'hand': [(46, 238), (154, 238)], 'back': [(100, 198)],
             'knee': [(82, 316), (118, 316)], 'calf': [(81, 358), (119, 358)], 'foot': [(78, 410), (122, 410)]}


def body_map_html():
    names = dict(BODY_PARTS)
    dots = ''
    for key, pts in BODY_DOTS.items():
        for x, y in pts:
            dots += (f'<g class="bm-dot" data-part="{key}" role="button" tabindex="-1" aria-label="{names[key]}">'
                     f'<circle class="bm-ring" cx="{x}" cy="{y}" r="11"/><circle class="bm-pin" cx="{x}" cy="{y}" r="6"/></g>')
    fig = ('<svg class="bm-fig" viewBox="0 0 200 440" aria-hidden="true" focusable="false">'
           '<g class="bm-body">'
           '<ellipse cx="100" cy="36" rx="21" ry="26"/>'
           '<path d="M91 56h18l3 24H88z"/>'
           '<path d="M64 94Q65 80 84 78h32q19 2 20 16l-4 58q-4 24-2 48l-2 26q-28 8-56 0l-2-26q2-24-2-48z"/>'
           '<path class="bm-limb" d="M68 92 56 158 49 222" stroke-width="17"/>'
           '<path class="bm-limb" d="M132 92 144 158 151 222" stroke-width="17"/>'
           '<ellipse cx="46" cy="238" rx="8.5" ry="13"/><ellipse cx="154" cy="238" rx="8.5" ry="13"/>'
           '<path class="bm-limb" d="M88 218 83 316 80 400" stroke-width="25"/>'
           '<path class="bm-limb" d="M112 218 117 316 120 400" stroke-width="25"/>'
           '<ellipse cx="74" cy="414" rx="14" ry="8"/><ellipse cx="126" cy="414" rx="14" ry="8"/>'
           '</g>' + dots + '</svg>')
    chips = '<button type="button" class="bm-chip on" data-part="all" aria-pressed="true">전체<span></span></button>'
    for key, name in BODY_PARTS:
        chips += f'<button type="button" class="bm-chip" data-part="{key}" aria-pressed="false">{name}<span></span></button>'
    return f'''
      <div class="bodymap" id="bodymap">
        <p class="bm-title">아픈 곳을 눌러 보세요</p>
        <p class="bm-sub">그 부위를 다룬 칼럼만 골라 보여 드립니다.</p>
        <div class="bm-stage">{fig}</div>
        <div class="bm-chips" role="group" aria-label="부위별 칼럼">{chips}</div>
        <p class="bm-status" aria-live="polite"></p>
      </div>'''


def bodymap_fix(html):
    """메인 페이지: 칼럼란에 인체 그림을 넣고, 칼럼 카드마다 부위 표시"""
    a = '      <a class="btn-dark" href="https://blog.naver.com/jgkorea8275" target="_blank" rel="noopener" style="margin-top:22px">블로그에서 더 보기'
    assert html.count(a) == 1
    i = html.index(a)
    j = html.index('</a>\n', i) + len('</a>\n')
    html = html[:j] + body_map_html().lstrip('\n') + '\n' + html[j:]
    for url, parts in COL_PARTS.items():
        a = f'<a class="colcard" href="{url}">'
        assert html.count(a) == 1, url
        html = html.replace(a, f'<a class="colcard" href="{url}" data-parts="{parts}">')
    return html

