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
<meta name="theme-color" content="#181818">
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">{extra}
</head>
<body>
<a class="skip" href="#main">본문으로 바로 가기</a>
<header class="top">
  <a class="brand" href="/"><img src="/img/studio-kkiho.png" width="1130" height="96" alt="STUDIO KKIHO"></a>
  <nav aria-label="주 메뉴"><a href="/#game">게임</a><a href="/#contact">문의</a></nav>
</header>
<main id="main">
{body}
</main>
<footer>
  <p>© 2026 STUDIO KKIHO</p>
  <a href="/privacy/">개인정보처리방침</a>
</footer>
</body>
</html>
'''
    open(path, 'w').write(html)

chars = [
 ('서한결', '국어국문학과 동기 · 소꿉친구', '말수가 적고 무던합니다.'),
 ('김철수', '경영학과 선배', '어디까지가 농담인지 알기 어렵습니다.'),
 ('최류진', '물리학과 선배', '무엇이든 관찰하고 측정합니다.'),
 ('박도진', '같은 과 동기 · 라이벌', '나에게만은 지기 싫어합니다.'),
 ('김연우', '현대미술과 후배', '다정하고 답장이 유난히 빠릅니다.'),
 ('강해솔', '체육교육과 후배', '좋아하는 마음을 숨기지 못합니다.'),
]
cards = '\n'.join(f'      <li class="card"><h3>{n}</h3><p class="sub">{r}</p><p>{d}</p></li>' for n, r, d in chars)

def link(name, note, url=None):
    if url:
        return f'      <li><a class="row" href="{url}" rel="noopener"><span class="name">{name}</span><span class="note">{note}</span></a></li>'
    return f'      <li><div class="row off"><span class="name">{name}</span><span class="note">{note}</span></div></li>'

links = '\n'.join([
 link('텀블벅', '2026년 12월 31일 낮 12시부터 2027년 3월 1일까지 펀딩', 'https://tumblbug.com/majorinlove'),
 link('스팀', '상점 페이지 · 로그인과 성인 확인이 필요할 수 있습니다', 'https://store.steampowered.com/app/5624950/'),
 link('스토브', '상점 페이지 준비 중'),
 link('유튜브', '소개 영상', 'https://www.youtube.com/@major_in_love'),
 link('X', '@major_in_love', 'https://x.com/major_in_love'),
 link('인스타그램', '@major.in.love', 'https://www.instagram.com/major.in.love/'),
 link('틱톡', '@major_in_love', 'https://www.tiktok.com/@major_in_love'),
])

page('index.html', 'STUDIO KKIHO · 스튜디오 끼호',
 '1인 개발 스튜디오 STUDIO KKIHO. 첫 게임 『전공은 연애: Who\'s the TOP?』를 만들고 있습니다.', f'''
<section class="hero">
  <h1>스튜디오 끼호</h1>
  <p class="lead">디자이너 혼자 꾸리는 게임 스튜디오입니다.<br>첫 게임 『전공은 연애: Who's the TOP?』를 만들고 있습니다.</p>
  <div class="actions">
    <a class="btn primary" href="https://tumblbug.com/majorinlove" rel="noopener">텀블벅에서 보기</a>
    <a class="btn" href="https://store.steampowered.com/app/5624950/" rel="noopener">스팀에서 보기</a>
  </div>
  <p class="meta">PC · 2027년 5월 출시 예정 · 성인 대상 게임</p>
  <picture>
    <img class="art" src="/img/group-1960.webp" srcset="/img/group-980.webp 980w, /img/group-1960.webp 1960w" sizes="(max-width: 1044px) 100vw, 980px" width="1960" height="919" alt="벚꽃이 핀 캠퍼스에 나란히 선 일곱 명의 남자">
  </picture>
</section>

<section id="game" class="game">
  <h2 class="logo"><img src="/img/title-logo.png" width="900" height="234" alt="전공은 연애: Who's the TOP?"></h2>
  <p class="intro">대학 4년, 80주 동안 주인공을 키우면서 여섯 남자와 가까워지는 BL 육성 연애 시뮬레이션입니다. 평일에는 수업을 듣고 근무를 하고, 주말에는 사람을 만나러 갑니다. 공과 수는 정해져 있지 않고, 선택과 옷차림에 따라 누가 리드할지 달라집니다.</p>
  <p class="warn">남성 간의 연애를 다루며 성적인 장면이 있는 게임입니다. 등장인물은 모두 성인입니다.</p>
  <ul class="cards">
{cards}
  </ul>
  <dl class="facts">
    <div><dt>플랫폼</dt><dd>PC · 스팀과 스토브</dd></div>
    <div><dt>출시</dt><dd>2027년 5월 예정</dd></div>
    <div><dt>등급</dt><dd>청소년이용불가와 15세 이용가, 두 가지로 낼 예정</dd></div>
    <div><dt>언어</dt><dd>한국어, 영어, 일본어, 중국어 간체와 번체, 프랑스어, 스페인어</dd></div>
  </dl>
  <p class="ai">그림, 음악, 효과음, 대본, 번역, 프로그래밍에 생성형 AI를 사용했고, 기획과 선별, 보정, 디자인, 연출은 제작자가 했습니다. 게임 실행 중에 AI가 만드는 내용은 없습니다.</p>
</section>

<section class="links">
  <h2>게임 소식</h2>
  <ul>
{links}
  </ul>
</section>

<section id="contact" class="contact card">
  <h2>문의</h2>
  <p>게임, 취재, 협업 문의는 메일로 보내 주세요.</p>
  <a class="btn primary" href="mailto:studiokkiho@gmail.com">studiokkiho@gmail.com</a>
</section>
''')

page('privacy/index.html', '개인정보처리방침 · STUDIO KKIHO',
 'STUDIO KKIHO 홈페이지와 게임의 개인정보처리방침', '''
<article class="doc">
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
<section class="hero">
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
