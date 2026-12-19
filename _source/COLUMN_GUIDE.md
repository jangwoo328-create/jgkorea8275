# 정관고려한의원 홈페이지 칼럼 게시 지침

의료칼럼 프로젝트에서 쓴 칼럼을 홈페이지(jgkorea8275.co.kr)에 올릴 때 따르는 지침입니다.
이 파일은 저장소의 `_source/COLUMN_GUIDE.md`에 있습니다. 칼럼을 올리기 전에 저장소를 받은 뒤 이 파일을 먼저 읽고, 고칠 일이 생기면 이 파일을 고쳐 함께 올립니다.
홈페이지 프로젝트에서 칼럼 1~21편을 올리던 방식을 그대로 옮겼습니다. (2026-12-19 고침: 부위별 칼럼 찾기 추가)

---

## 1. 꼭 지킬 원칙

1. **먼저 미리보기, 올리기는 나중에.** 페이지를 만들어 보여드리고, 원장님이 **"반영하자"**라고 하실 때만 GitHub에 올립니다.
2. **두 저장소에 함께 올립니다.**
   - `jangwoo328-create/jgkorea8275` : 실제 홈페이지 (jgkorea8275.co.kr)
   - `jangwoo328-create/jgkr1` : 복사본. 세 가지 조건이 있습니다.
     - 대표 썸네일(og:image)은 흰 가운 원장 사진 `images/db6368d7.jpg`를 유지합니다.
     - 페이지 안의 주소는 GitHub 주소(`https://jangwoo328-create.github.io/jgkr1/`)로 바꿉니다.
     - 단, 원본 표시(canonical)는 index.html만 jgkr1 자신이고, 칼럼·에세이·연재·소개 등 나머지 페이지는 `https://jgkorea8275.co.kr/…`를 가리킵니다. sync_jgkr1.py가 자동으로 처리합니다.
     - CNAME 파일은 넣지 않습니다.
3. **다른 대화에서 바꾼 내용을 지킵니다.** 홈페이지 프로젝트 등 다른 대화에서도 같은 저장소에 올립니다. 작업을 시작할 때와 올리기 직전에 반드시 `git pull`로 최신 상태를 받고, 최근 커밋을 확인합니다. 다른 대화의 변경을 덮어쓰면 안 됩니다.
4. **같은 칼럼을 두 곳에서 올리지 않습니다.** 시작 전에 저장소에 이미 `column-N.html`이 있는지 확인합니다.
5. **교통사고 후유증 연재는 칼럼이 아닙니다.** `traffic-accident.html`, `traffic-series-N.html`은 칼럼 목록·RSS에 넣지 않고 건드리지 않습니다.
6. 원장님께는 한국어로 답합니다.

## 2. 글쓰기 원칙 (본문 옮길 때)

- 내원 권유·쾌유 기원 같은 마무리 문구("가까운 한의원에서 진료를…", "하루빨리 일상으로…")는 쓰지 않습니다.
- 각주는 `[1]` 대괄호가 아니라 작은 위첨자 숫자 `<sup>1</sup>`로 씁니다.
- 의학 정보는 정확하게, 환자가 이해하기 쉽게. 원문의 뜻을 바꾸지 않습니다.
- 블로그 PDF에 있는 한의원 배너, 지도, 해시태그, "의료법 56조" 문구, 홈페이지 링크 카드는 홈페이지 본문에 넣지 않습니다 (페이지 아래에 진료 안내가 따로 있습니다).

## 3. 저장소 구조

- 저장소 루트 : 실제 페이지들 (`index.html`, `column-N.html`, `rss.xml`, `sitemap.xml`, `assets/`, `images/`)
- `_source/build.py` : 메인 페이지, 칼럼 페이지, RSS를 만드는 원본 (파이썬)
  - `VER` : 버전 번호(날짜, 예: `'20261211'`). 새로 만들 때마다 올립니다.
  - `POSTS` : RSS 목록. 맨 위에 새 글 한 줄 추가.
  - 칼럼 목록 카드 : `<div class="col-list">` 바로 아래에 새 카드 추가.
  - `COL_MUSCLE`, `COL_MUSCLE_TOPIC` : [근육통·관절통] 목록 창.
  - `TV_SPINE` : [허리·목디스크] 목록 창. `TV_BOYAK` : [보약] 목록 창.
  - `COL_PARTS` : 칼럼란 '부위별 칼럼 찾기' 인체 그림. 칼럼마다 어느 부위인지 적는 표입니다.
  - `TREAT` : 04 치료 방법 목록. 항목에 칼럼 버튼을 달 수 있습니다 (예: 02 침과 전침 → 6편, 05 부항요법 → 21편).
  - `TV_TRAFFIC` : 교통사고 연재 (칼럼 작업에서는 건드리지 않음).
- `_source/tools/columnN_body.html` : 각 칼럼 본문 원고
- `_source/tools/add_colN.py` : 칼럼 N편을 build.py에 넣는 스크립트 (앞 편 것을 복사해 고쳐 씀)
- `_source/tools/sync_jgkr1.py` : jgkr1용 변환
- `_source/tools/precheck.sh` : 올리기 전 점검 (경로는 작업 환경에 맞게 고쳐 씀)

## 4. 작업 순서

### ① 준비
```bash
git clone https://github.com/jangwoo328-create/jgkorea8275.git
git clone https://github.com/jangwoo328-create/jgkr1.git
mkdir -p draft/site
cp jgkorea8275/_source/build.py draft/
cp -r jgkorea8275/*.html jgkorea8275/rss.xml jgkorea8275/assets jgkorea8275/images draft/site/
cd jgkorea8275 && git log --oneline -8   # 최근 커밋 확인
```

### ② PDF 읽기
- 제목, 블로그 주소(`blog.naver.com/jgkorea8275/숫자`), 블로그 게시 날짜, 본문, 참고문헌을 확인합니다.
- 이미지(썸네일·표·그림)는 원장님이 따로 보내 주신 원본 파일을 씁니다. 가로 1080px 이하 JPG(품질 86 안팎)로 `images/column-N-이름.jpg`에 저장합니다. 썸네일은 `column-N-hero.jpg`.

### ③ 본문 원고 만들기 (`tools/columnN_body.html`)
앞 편 원고를 참고해 같은 형식으로 씁니다. 첫 줄은 썸네일 figure입니다. 쓰는 요소:

| 용도 | 마크업 |
|---|---|
| 소제목 (목차 항목) | `<h2 id="s1">…</h2>` (s1, s2 … 순서대로) |
| 작은 소제목 | `<h3 class="sub-h">…</h3>` |
| 환자의 말 (크게) | `<p class="lead-quote">"…"</p>` |
| 인용 | `<p class="quote">"…"</p>` |
| 강조 상자 | `<p class="key"><b>…</b><br>…</p>` / 경고는 `class="key alert"` |
| 작은 안내 | `<p class="note">…</p>` |
| 체크 목록 상자 | `<div class="qbox qwarn"><p class="qbox-h">제목</p><ul class="checks"><li>{ic("check")}<span>…</span></li></ul></div>` (qgreen, qalert도 있음) |
| 점 목록 | `<ul class="dl"><li>…</li></ul>` — 굵은 글씨 뒤에 "— "를 붙이지 않습니다 |
| 번호 단계 | `<ol class="steps"><li><b>…</b><br>…</li></ol>` |
| 그림 | `<figure class="tall"><img src="images/…" alt="그림 속 글자 전체" width height loading="lazy"><figcaption>…</figcaption></figure>` |
| 서명 | `<p class="sign">한의학박사 · 한방재활의학과 전문의 <b>박장우</b></p>` |
| 참고문헌 | `<details class="refs"><summary>참고문헌{ic("down")}</summary><ol><li>…</li></ol></details>` |

- 본문은 파이썬 f-string 안에 들어가므로 `{` `}`를 글자로 쓰면 안 됩니다 (`{ic(...)}`만 사용).
- 그림 안에 이미 들어 있는 문장(예: "※ 참고용이며 진단이 아닙니다")은 본문에 다시 쓰지 않습니다.
- 그림의 alt에는 그림 속 글자를 모두 옮겨 적습니다 (검색·음성 안내용).

### ④ build.py에 넣기 (`tools/add_colN.py`)
앞 편의 `add_col(N-1).py`를 복사해 고칩니다. 하는 일:
1. `column(N-1)` 함수를 복사해 `columnN`으로 만들고 바꿉니다: 제목, 설명(desc), 날짜(datePublished, meta, time), 칩(`칼럼 · 주제`), 블로그 주소, "이 글에서 알 수 있는 내용" 3줄(chk), 목차(toc), 함께 보기 링크 3개.
2. 본문을 `  <div class="prose" data-size="0">\n` 과 `  </div>\n\n  <aside class="ccta"` 사이에 넣습니다.
3. 맨 아래 쓰기 줄 추가: `open(os.path.join(OUT, 'column-N.html'), 'w').write(v2(columnN()))`
4. 칼럼 목록 맨 위에 카드 추가, `POSTS` 맨 위에 RSS 항목 추가 (날짜는 블로그 게시 시각, 예: `'Thu, 10 Dec 2026 17:26:00 +0900'`).
5. `VER`를 오늘 날짜로.
6. 원장님이 [근육통·관절통] 등 진료 분야 목록에도 넣으라고 하시면 `COL_MUSCLE`에 `('번호', 제목, 'column-N.html')`, `COL_MUSCLE_TOPIC`에 짧은 이름을 추가합니다.
7. 시리즈 글(예: 1부·2부)이면 앞 편 끝에서 새 편으로 링크를 걸어 줍니다.
8. **부위 지정 (매번 꼭 합니다):** `COL_PARTS`에 `'column-N.html': '부위 키'`를 한 줄 추가합니다. 빠뜨리면 새 칼럼이 인체 그림에서 '전체'에만 보입니다.
   - 부위 키: `head` 머리·얼굴 / `neck` 목 / `shoulder` 어깨 / `elbow` 팔꿈치 / `hand` 손 / `back` 허리 / `knee` 무릎 / `calf` 종아리 / `foot` 발목·발 / `whole` 온몸·치료(치료법·회복 원리처럼 특정 부위가 없는 글) / `essay` 에세이(에세이는 칼럼 대신 이 키, 그림에 점 없음)
   - 여러 부위에 걸치면 공백으로 함께 적습니다. 예: 수족냉증 `'hand foot'`, 뒷머리 두통 `'head neck'`
   - 새로운 부위(예: 고관절, 가슴)가 필요하면 `BODY_PARTS`와 `BODY_DOTS`(그림 위 점 위치)에 함께 추가하고, 휴대폰 화면에서 점 위치를 확인합니다.
9. **주의:** 메인 페이지(`index.html`)를 저장소에서 직접 고치지 않습니다. 반드시 `build.py`를 고쳐 다시 만듭니다. 직접 고친 내용은 다음 build 때 사라집니다.

그다음 `python3 build.py` 실행. 교통사고 페이지는 build.py가 만들지 않으므로, VER가 바뀌면 `sed -i 's/v=이전/v=새것/g' site/traffic-*.html`로 버전만 맞춥니다.

### ⑤ 확인하고 보여드리기
- 휴대폰 화면(iPhone 13 크기)으로 페이지 전체를 캡처해 확인합니다. 페이지를 끝까지 스크롤한 뒤 캡처해야 그림이 모두 나타납니다.
- 위첨자 각주 수, 남은 `{ic`·`{chk` 같은 깨진 글자가 없는지, 칼럼 목록·RSS에 새 글이 있는지 확인합니다.
- 원장님께 캡처나 미리보기로 보여드리고 "반영하자"를 기다립니다.

### ⑥ 올리기 ("반영하자" 이후)
1. **점검**: 두 저장소 `git pull`. 최근 커밋에 다른 대화의 변경이 있으면, 그 내용을 내 draft에 먼저 반영한 뒤 다시 build합니다. 저장소 페이지와 내 페이지를 비교해 의도하지 않은 차이가 없는지 봅니다.
2. **jgkorea8275**: 바뀐 html·rss.xml·assets·새 이미지를 저장소 루트로 복사. `build.py`, 새 `columnN_body.html`, `add_colN.py`를 `_source/`에 복사.
3. **sitemap.xml**: 새 칼럼 주소를 앞 편 바로 위에 lastmod와 함께 추가, 홈(루트) lastmod도 오늘로.
4. **jgkr1**: 각 html과 rss.xml을 `python3 sync_jgkr1.py 원본 파일이름 jgkr1/파일이름`으로 변환해 넣고, assets·새 이미지 복사.
5. **검증**:
   - `grep -h "jgkorea8275.co.kr" jgkr1/*.html jgkr1/rss.xml | grep -v 'rel="canonical"'` → 아무것도 나오지 않아야 함 (canonical 줄만 공식 주소)
   - jgkr1의 og:image가 `https://jangwoo328-create.github.io/jgkr1/images/db6368d7.jpg`
   - jgkr1에 CNAME 없음
6. 두 저장소 커밋·푸시. 커밋 메시지 예: `칼럼 16편 수족냉증 2부 '평생 손이 찼는데, …' 게시`
7. 원장님께 결과를 짧게 알리고, 네이버 서치어드바이저 [요청] → [웹 페이지 수집]에 넣을 주소(`https://jgkorea8275.co.kr/column-N.html`)를 알려 드립니다.

## 5. 지금까지 올린 칼럼 (2026-12-19 기준)

- 칼럼 1~21편 게시 완료. 다음 칼럼은 **22편**(`column-22.html`)입니다. 시작 전에 저장소에서 꼭 다시 확인하세요.
- 15편(수족냉증 1부)과 16편(수족냉증 2부)은 서로 링크되어 있습니다.
- 17편(목디스크)과 18편(목디스크 예방)도 서로 링크되어 있습니다.
- [근육통·관절통] 목록 1~10: 칼럼 1, 2, 4, 3, 8, 11(급성요통), 13(테니스엘보), 14(발목염좌), 19(뒷머리 두통), 20(무릎 관절염)
- [허리·목디스크] 목록의 칼럼: 9, 10, 11, 17(목디스크), 18(목디스크 예방)
