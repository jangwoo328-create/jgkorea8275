# jgkr1 → jgkorea8275.co.kr 이전: 모든 페이지를 공식 홈페이지의 같은 주소로 넘김
import os,sys,html
SRC,OUT=sys.argv[1],sys.argv[2]
os.makedirs(OUT,exist_ok=True)
for n in sorted(os.listdir(SRC)):
    if not n.endswith('.html'): continue
    t = '' if n in ('index.html','404.html') else n
    url='https://jgkorea8275.co.kr/'+t
    page=f'''<!doctype html>
<html lang="ko"><head>
<meta charset="utf-8">
<title>정관고려한의원 홈페이지로 이동합니다</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>location.replace("{url}"+location.hash);</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#f8f5ee;color:#171511;font:16px/1.7 "Noto Sans KR",sans-serif;text-align:center}}a{{color:#80652a;font-weight:700}}</style>
</head><body><p>정관고려한의원 홈페이지 주소가 바뀌었습니다.<br><a href="{url}">jgkorea8275.co.kr</a>로 이동합니다.</p></body></html>
'''
    open(os.path.join(OUT,n),'w').write(page)
print('ok')
