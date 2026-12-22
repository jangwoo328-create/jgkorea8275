#!/usr/bin/env python3
"""네이버 제출용 RSS(rss-naver.xml) 만들기.
네이버에 열려 있는 글만 담는다: 교통사고 종합편·연재(traffic-*.html), 한의원 소개(about.html).
칼럼·에세이는 robots.txt로 네이버에서 막아 두었으므로 넣지 않는다(그쪽은 rss.xml).
실행: 저장소 맨 위 폴더에서  python3 _source/tools/naver_rss.py
교통사고 연재를 새로 올리거나 고칠 때마다 다시 실행한다."""
import glob, re, sys
from datetime import datetime, timezone, timedelta
from email.utils import format_datetime
from html import escape
from urllib.parse import urljoin
from bs4 import BeautifulSoup, Comment

B = 'https://jgkorea8275.co.kr/'
KST = timezone(timedelta(hours=9))
blocked = set(re.findall(r'^Disallow:\s*/(\S+)', open('robots.txt', encoding='utf-8').read(), re.M))
ABOUT_DATE = '2026-12-19'
items = []
for f in ['about.html', 'traffic-accident.html'] + glob.glob('traffic-series-*.html'):
    if f in blocked:
        sys.exit(f'{f} 은 robots.txt에서 막혀 있습니다. 확인하세요.')
    s = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
    pub = s.find('meta', property='article:published_time')
    d = datetime.strptime(pub['content'][:10] if pub else ABOUT_DATE, '%Y-%m-%d').replace(hour=9, tzinfo=KST)
    p = s.find(class_='prose')
    for t in p.select('script,style,svg,button,input,form,.calc,.ab-cta,nav'):
        t.decompose()
    for c in p.find_all(string=lambda x: isinstance(x, Comment)):
        c.extract()
    for t in p.find_all(True):
        if t.name in ('details', 'summary', 'section', 'article'):
            t.name = 'div'
        keep = {}
        for a in ('href', 'src'):
            if t.get(a):
                keep[a] = urljoin(B + f, t[a])
        if t.name == 'img':
            keep['alt'] = t.get('alt', '')
        t.attrs = keep
    # 네이버 규칙: RSS 안의 주소는 모두 같은 도메인이어야 함 → 외부 링크는 글자만 남김
    for t in p.find_all('a'):
        if not t.get('href', '').startswith(B):
            t.unwrap()
    img = s.find('meta', property='og:image')['content']
    body = re.sub(r'\n\s*\n+', '\n', p.decode_contents()).strip()
    if img not in body:
        body = f'<p><img src="{img}" alt=""></p>\n' + body
    items.append((d, f, s.title.string.strip(), body))
num = lambda f: int((re.findall(r'\d+', f) or [0])[0])
items.sort(key=lambda x: (x[0], num(x[1])), reverse=True)
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0">', '<channel>',
       '<title>정관고려한의원</title>', f'<link>{B}</link>',
       '<description>정관고려한의원 교통사고 후유증 안내와 한의원 소개</description>', '<language>ko</language>',
       f'<lastBuildDate>{format_datetime(items[0][0])}</lastBuildDate>']
for d, f, t, b in items:
    out += ['<item>', f'<title>{escape(t)}</title>', f'<link>{B}{f}</link>', f'<guid isPermaLink="true">{B}{f}</guid>',
            f'<pubDate>{format_datetime(d)}</pubDate>', f'<description>{escape(b)}</description>', '</item>']
out += ['</channel>', '</rss>', '']
open('rss-naver.xml', 'w', encoding='utf-8').write('\n'.join(out))
print(len(items), '편')
