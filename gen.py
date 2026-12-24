# 페이지 셋을 만드는 도구. 글을 고치면: python3 gen.py
def page(path, title, desc, body, extra=''):
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://studiokkiho.com/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBF6F0">
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">{extra}
</head>
<body>
<a class="skip" href="#main">본문으로 바로 가기</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><img src="/img/studio-kkiho.png" width="1130" height="96" alt="STUDIO KKIHO"></a>
  <nav aria-label="주 메뉴"><a href="/#game">게임</a><a href="/#contact">문의</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <p><strong>STUDIO KKIHO 스튜디오 끼호</strong><br>디자이너 혼자 꾸리는 게임 스튜디오입니다.</p>
  <p><a href="mailto:studiokkiho@gmail.com">studiokkiho@gmail.com</a> · <a href="/privacy/">개인정보처리방침</a><br>© 2026 STUDIO KKIHO</p>
</div></footer>
</body>
</html>
'''
    open(path, 'w').write(html)

chars = [
 ('hg', '서한결', '국어국문학과 동기 · 소꿉친구', '같이 가자. 어차피 같은 방향이잖아.'),
 ('cs', '김철수', '경영학과 선배', '잘 나왔네. 신입 표정이 제일 솔직하거든.'),
 ('rj', '최류진', '물리학과 선배', '심박 142. 안정 시의 두 배. ……원인 불명.'),
 ('dj', '박도진', '같은 과 동기 · 라이벌', '1점 차더라? 아깝겠다, 2등.'),
 ('yw', '김연우', '현대미술과 후배', '답장은 천천히 해도 돼요. 저는 빨리 하겠지만.'),
 ('hs', '강해솔', '체육교육과 후배', '우와~! 선배, 그거 받았어요?!'),
]
cards = '\n'.join(f'    <li class="char {c}"><img src="/img/char-{c}.webp" alt="{n}" loading="lazy"><div class="say"><p class="quote">{q}</p><h3>{n}</h3><p class="role">{r}</p></div></li>' for c, n, r, q in chars)

shots = [
 ('scr-plan', 1200, 570, '일주일 계획을 직접 짭니다'),
 ('scr-map', 1200, 675, '주말에는 사람을 만나러 갑니다'),
 ('scr-toast', 790, 380, '선택이 리드를 바꿉니다'),
 ('scr-report', 1160, 695, '한 주가 끝나면 성과를 확인합니다'),
]
figs = '\n'.join(f'    <figure><img src="/img/{f}.webp" width="{w}" height="{h}" alt="게임 화면: {c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, w, h, c in shots)

def link(cls, name, note, url=None):
    inner = f'<span class="name">{name}</span><span class="note">{note}</span>'
    if url:
        return f'      <li><a class="chan {cls}" href="{url}" rel="noopener">{inner}</a></li>'
    return f'      <li><div class="chan off">{inner}</div></li>'

links = '\n'.join([
 link('tb', '텀블벅', '12월 31일 펀딩 시작', 'https://tumblbug.com/majorinlove'),
 link('st', '스팀', '성인 확인 필요', 'https://store.steampowered.com/app/5624950/'),
 link('', '스토브', '상점 페이지 준비 중'),
 link('yt', '유튜브', '소개 영상', 'https://www.youtube.com/@major_in_love'),
 link('', 'X', '@major_in_love', 'https://x.com/major_in_love'),
 link('', '인스타그램', '@major.in.love', 'https://www.instagram.com/major.in.love/'),
 link('', '틱톡', '@major_in_love', 'https://www.tiktok.com/@major_in_love'),
])

page('index.html', 'STUDIO KKIHO · 스튜디오 끼호',
 '1인 개발 스튜디오 STUDIO KKIHO. 첫 게임 『전공은 연애: Who\'s the TOP?』를 만들고 있습니다.', f"""
<section class="hero">
  <picture>
    <source media="(max-width: 640px)" srcset="/img/group-square.webp">
    <img class="art" src="/img/group-1960.webp" srcset="/img/group-980.webp 980w, /img/group-1960.webp 1960w" sizes="100vw" width="1960" height="919" alt="벚꽃이 핀 캠퍼스에 나란히 선 일곱 명의 남자">
  </picture>
  <div class="wrap">
    <p class="logo"><img src="/img/title-logo.png" width="900" height="234" alt="전공은 연애: Who's the TOP?"></p>
    <h1>누가 공이고 누가 수일까요?</h1>
    <p class="lead">대학 4년을 어떻게 보냈는지가 누가 리드할지를 가릅니다. <br>나를 키우면서 여섯 남자와 연애하는 BL 육성 연애 시뮬레이션.</p>
    <div class="actions">
      <a class="btn primary" href="https://tumblbug.com/majorinlove" rel="noopener">텀블벅에서 보기</a>
      <a class="btn" href="https://store.steampowered.com/app/5624950/" rel="noopener">스팀에서 보기</a>
    </div>
    <p class="meta">PC · 2027년 5월 출시 예정 · 성인 대상 게임</p>
  </div>
</section>

<section id="game" class="wrap block">
  <h2>여섯 남자</h2>
  <ul class="chars">
{cards}
  </ul>
</section>

<section class="band">
  <div class="wrap block">
    <h2>80주의 대학 생활</h2>
    <div class="shots">
{figs}
    </div>
  </div>
</section>

<section class="wrap block">
  <h2>게임 소식</h2>
  <ul class="chans">
{links}
  </ul>
  <dl class="facts">
    <div><dt>개발</dt><dd>STUDIO KKIHO (1인 개발)</dd></div>
    <div><dt>플랫폼</dt><dd>PC · 스팀과 스토브</dd></div>
    <div><dt>출시</dt><dd>2027년 5월 예정</dd></div>
    <div><dt>등급</dt><dd>청소년이용불가와 15세 이용가, 두 가지로 낼 예정</dd></div>
    <div><dt>언어</dt><dd>한국어, 영어, 일본어, 중국어 간체와 번체, 프랑스어, 스페인어</dd></div>
  </dl>
  <p class="small">남성 간의 연애를 다루며 성적인 장면이 있는 게임입니다. 등장인물은 모두 성인입니다.</p>
  <p class="small">그림, 음악, 효과음, 대본, 번역, 프로그래밍에 생성형 AI를 사용했고, 기획과 선별, 보정, 디자인, 연출은 제작자가 했습니다. 게임 실행 중에 AI가 만드는 내용은 없습니다.</p>
</section>

<section id="contact" class="wrap contact">
  <img src="/img/koogi.webp" width="120" height="195" alt="토끼 인형 꾸기" loading="lazy">
  <h2>문의</h2>
  <p>게임, 취재, 협업 문의는 메일로 보내 주세요.</p>
  <a class="btn primary" href="mailto:studiokkiho@gmail.com">studiokkiho@gmail.com</a>
</section>
""")

page('privacy/index.html', '개인정보처리방침 · STUDIO KKIHO',
 'STUDIO KKIHO 홈페이지와 게임의 개인정보처리방침', '''
<article class="wrap doc">
  <h1>개인정보처리방침</h1>
  <p class="sub">STUDIO KKIHO · 시행일 2026년 12월 24일</p>
  <p>STUDIO KKIHO의 홈페이지(studiokkiho.com)와 STUDIO KKIHO가 만든 게임(체험판 포함)에 적용합니다.</p>
  <h2>홈페이지</h2>
  <p>회원가입, 글 입력칸, 방문 분석 도구, 광고 쿠키를 두지 않습니다. 홈페이지는 GitHub Pages에서 제공하며, GitHub이 보안을 위해 방문자의 IP 주소를 기록할 수 있습니다. 자세한 내용은 <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub 개인정보 보호 정책</a>에 있습니다.</p>
  <h2>문의 메일</h2>
  <p>메일을 보내시면 보낸 주소와 내용을 받습니다. 답장과 문의 처리에만 쓰고, 처리에 필요한 동안만 보관합니다. 지워 달라고 하시면 지웁니다. 메일은 Google의 Gmail에 보관됩니다.</p>
  <h2>게임</h2>
  <p>게임에는 회원가입이 없습니다. 게임에서 정한 이름, 게임 속 메신저에 쓴 글, 저장 파일은 쓰시는 컴퓨터에만 남고 STUDIO KKIHO로 보내지 않습니다.</p>
  <p>공개 체험판과 상점에서 받는 게임은 STUDIO KKIHO로 아무것도 보내지 않습니다. 참여 코드를 받아 하는 비공개 테스트 파일은 게임 기록과 의견을 보내고, 업데이트를 확인하려고 Google 드라이브에 접속합니다. 테스트 참가자에게는 그때 따로 알리고 동의를 받습니다.</p>
  <h2>상점과 펀딩</h2>
  <p>스팀, 스토브, 텀블벅 같은 곳에서 계정을 만들거나 결제할 때의 정보는 각 서비스의 방침에 따라 처리됩니다.</p>
  <h2>문의와 요청</h2>
  <p>개인정보에 관한 문의, 열람이나 삭제 요청은 <a href="mailto:studiokkiho@gmail.com">studiokkiho@gmail.com</a>으로 보내 주세요. 방침이 바뀌면 이 페이지에서 알립니다.</p>
</article>
''')

page('404.html', '찾는 페이지가 없습니다 · STUDIO KKIHO', '찾는 페이지가 없습니다.', '''
<section class="wrap doc">
  <h1>찾는 페이지가 없습니다</h1>
  <p class="lead">주소가 바뀌었거나 잘못 입력된 것 같습니다.</p>
  <div class="actions"><a class="btn primary" href="/">처음으로 가기</a></div>
</section>
''', '\n<meta name="robots" content="noindex">')

# 글꼴: 세 페이지에 나오는 글자만 다시 잘라 담는다
import os, subprocess
text = ''.join(open(p).read() for p in ('index.html', 'privacy/index.html', '404.html'))
for w, f in (('400', 'Regular'), ('600', 'SemiBold')):
    subprocess.run([os.path.expanduser('~/Library/Python/3.9/bin/pyftsubset'),
        os.path.expanduser(f'~/Library/Fonts/Pretendard-{f}.otf'), '--text=' + text,
        '--unicodes=U+0020-007E', '--flavor=woff2', f'--output-file=fonts/pretendard-{w}.woff2'], check=True)
