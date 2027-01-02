# 페이지 틀. 글은 strings.py, 모양은 style.css. 고친 뒤: python3 gen.py (페이지와 글꼴을 다시 만든다)
import html
import json
import os
import subprocess
from PIL import Image
from strings import S

MAIL = 'studiokkiho@gmail.com'


def asset(name):
    # 파일이 바뀌면 주소도 바뀌어 옛 캐시를 쓰지 않는다
    import hashlib
    return f"/{name}?v={hashlib.md5(open(name, 'rb').read()).hexdigest()[:8]}"
KK = open('img/studio-kkiho.svg', encoding='utf-8').read().strip().replace('<svg ', '<svg class="kk" ')
TUMBLBUG = 'https://tumblbug.com/majorinlove'
STEAM = 'https://store.steampowered.com/app/5624950/'
PRESSKIT = 'https://drive.google.com/drive/folders/1wp1BSslI51UsvlsJg-HL758GsuMZ_AJG'
GITHUB_PV = 'https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement'
SUB = "Who's the TOP?"
SNS = [('YouTube', 'https://www.youtube.com/@major_in_love'), ('X', 'https://x.com/major_in_love'),
       ('Instagram', 'https://www.instagram.com/major.in.love/'), ('TikTok', 'https://www.tiktok.com/@major_in_love')]
CHARS = ['hg', 'cs', 'rj', 'dj', 'yw', 'hs']
LOGO = {'ko': 'ko', 'en': 'en', 'ja': 'ja', 'zh-hans': 'zh_Hans', 'zh-hant': 'zh_Hant', 'es': 'es', 'fr': 'fr'}
LOGO_SIZE = {}
PAGES = []


def logo(code, t, cls=''):
    name = t['title'].replace(": " + SUB, '')
    return (f'<span class="logo {cls}"><img src="/img/logo-{code}.png" width="{LOGO_SIZE[code][0]}" height="{LOGO_SIZE[code][1]}" alt="{name}">'
            f'<span class="who">{SUB}</span></span>')


def shot(code, t, key, cls='shot'):
    w, h = (462, 934) if key == 'phone' else (1200, 675)
    extra = ' phone' if key == 'phone' else ''
    return f'<img class="{cls}{extra}" src="/img/scr/{code}-{key}.webp" width="{w}" height="{h}" alt="{t["shot_alt"][key]}" loading="lazy">'


NEWS = [  # 새 기사는 위에 더한다: (매체, 제목, 주소, 그림, 날짜)
    ('덕후브', "연애 상대 6명에 엔딩 56종! '전공은 연애' 펀딩 시작 1시간 만에 텀블벅 인기 3위", 'https://www.duckhub.co.kr/news/articleView.html?idxno=3337', 'news-walk', '2026.12.31'),
    ('덕후브', "연애도 육성도 정해진 공식은 없다! BL 육성 게임 '전공은 연애' 31일 텀블벅 펀딩", 'https://www.duckhub.co.kr/news/articleView.html?idxno=3229', 'news-logo', '2026.12.28'),
    ('위키트리', "‘전공은 연애’, 1인 개발 게임이 엔딩 56종 들고 12월 31일 텀블벅서 먼저 만난다", 'https://www.wikitree.co.kr/articles/1187088', 'news-koogi', '2026.12.28'),
    ('게임메카', "BL 연애 시뮬레이션 신작 '전공은 연애' 펀딩 예고", 'https://www.gamemeca.com/view.php?gid=1786474', 'news-title', '2026.12.28'),
    ('게임포커스', "1인 개발사 STUDIO KKIHO '전공은 연애: Who\'s the TOP?' 텀블벅 펀딩 31일부터 진행", 'https://gamefocus.co.kr/detail.php?number=181593', 'news-key', '2026.12.28'),
    ('루리웹', "STUDIO KKIHO, BL 육성 게임 ‘전공은 연애’ 12월 31일 텀블벅 펀딩 시작", 'https://bbs.ruliweb.com/news/read/233901', 'news-group', '2026.12.28'),
]


def news(t, code):
    tag = '' if code == 'ko' else f' · {t["news_ko"]}'
    return ''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><img src="/img/{i}.webp" width="720" height="405" alt="" loading="lazy">'
                   f'<span class="outlet">{o} · {d}{tag}</span><span class="headline" lang="ko">{h}</span></a></li>' for o, h, u, i, d in NEWS)


def out(url, label, cls=''):
    return f'<a class="btn {cls}" href="{url}" rel="noopener">{label}</a>'


SITE = 'https://studiokkiho.com'
OG_SIZE = Image.open('img/og.jpg').size
OG_LOCALE = {'ko': 'ko_KR', 'en': 'en_US', 'ja': 'ja_JP', 'zh-hans': 'zh_CN', 'zh-hant': 'zh_TW', 'es': 'es_ES', 'fr': 'fr_FR'}


# 검색엔진용 구조화 데이터. 확정된 사실만 넣는다(평점 · 후기 · 값 · 출시일 · 등급은 넣지 않음)
def jsonld(code, sub, url, desc):
    t = S[code]
    studio = {'@type': 'Organization', 'name': 'STUDIO KKIHO', 'url': SITE + '/', 'sameAs': [u for n, u in SNS]}
    if sub == '':
        return {'@context': 'https://schema.org', **studio}
    if sub != 'major-in-love/':
        return None
    return {'@context': 'https://schema.org', '@type': 'VideoGame', 'name': t['title'], 'description': desc, 'url': url,
            'image': SITE + '/img/og.jpg', 'inLanguage': [v['html'] for v in S.values()], 'gamePlatform': 'PC',
            'genre': ['BL', 'Dating sim', 'Raising sim'], 'author': studio, 'publisher': studio,
            'sameAs': [TUMBLBUG, STEAM]}


def page(code, sub, title, desc, body, current='', head=''):
    t = S[code]
    base = '/' + t['path']
    def nav(href, name, key):
        mark = ' aria-current="page"' if key == current else ''
        return f'<a href="{href}"{mark}>{name}</a>'
    alt = ''.join(f'\n<link rel="alternate" hreflang="{v["html"]}" href="https://studiokkiho.com/{v["path"]}{sub}">' for v in S.values())
    alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/{S["en"]["path"]}{sub}">'
    url = f'{SITE}/{t["path"]}{sub}'
    ld = jsonld(code, sub, url, desc)
    if ld:
        head += '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>'
    cur = ' aria-current="true"'
    langs = ''.join(f'<li><a href="/{v["path"]}{sub}" lang="{v["html"]}"{cur if c == code else ""}>{v["label"]}</a></li>' for c, v in S.items())
    doc = f'''<!DOCTYPE html>
<html lang="{t['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://studiokkiho.com/img/og.jpg">
<meta property="og:image:width" content="{OG_SIZE[0]}">
<meta property="og:image:height" content="{OG_SIZE[1]}">
<meta property="og:image:alt" content="{html.escape(t['group_alt'])}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="STUDIO KKIHO">
<meta property="og:locale" content="{OG_LOCALE[code]}">
<link rel="canonical" href="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBF7F2">{alt}
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="{asset('style.css')}">
<script>document.documentElement.className='js'</script>
<script src="{asset('fx.js')}" defer></script>{head}
</head>
<body class="p-{current or ('home' if not sub else 'doc')}">
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{base}">{KK}</a>
  <nav>{nav(base + 'major-in-love/', t['nav'][0], 'game')}{nav(base + 'press/', t['nav'][1], 'press')}{nav(base + 'contact/', t['nav'][2], 'contact')}</nav>
  <details class="langs"><summary aria-label="{t['lang']}">{t['label']}</summary><ul>{langs}</ul></details>
</div></header>
<main id="main">
{body}
</main>
<footer id="contact"><div class="wrap">
  <img class="koogi" src="/img/koogi-sit.webp" width="341" height="360" alt="" loading="lazy">
  {KK}
  <ul class="follow">{''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in SNS)}</ul>
  <a class="mail" href="mailto:{MAIL}" aria-label="{t['contact']} {MAIL}">{MAIL}</a>
  <p class="legal">© 2026 STUDIO KKIHO<span></span><a href="{base}privacy/">{t['privacy']}</a></p>
</div></footer>
</body>
</html>
'''
    path = t['path'] + sub + 'index.html'
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w') as f:
        f.write(doc)
    PAGES.append((code, path))


def dl(rows):
    return '<dl class="facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'


WALL = (('a', 'b', 'c', 'd'), ('e', 'f', 'g', 'h'), ('i', 'j', 'k', 'l'))


def wall():
    from PIL import Image
    def card(n):
        w, h = Image.open(f'img/wall/{n}.webp').size
        return f'<img src="/img/wall/{n}.webp" width="{w}" height="{h}" alt="">'
    cols = ''.join('<div class="col"><div>' + ''.join(card(n) for n in col) * 2 + '</div></div>' for col in WALL)
    return f'<div class="wall" aria-hidden="true"><div class="tilt">{cols}</div></div>'


def build(code):
    t = S[code]
    base = '/' + t['path']
    game = t['title']
    faces = ''.join(f'<li class="{c}"><img src="{asset(f"img/face-{c}.webp")}" width="168" height="168" alt="{n}" loading="lazy"></li>'
                    for c, (n, r, q) in zip(CHARS, t['cast']))
    page(code, '', t['home_title'], t['home_desc'].format(game=game), f'''
<section class="hero">
  {wall()}
  <div class="wrap">
    <div class="say">
      <h1 class="co">{KK}</h1>
      <p class="lead">{t['home_lead']}</p>
      <div class="actions"><a class="btn primary" href="{base}major-in-love/">{t['see_game']}</a></div>
    </div>
  </div>
</section>
<section class="wrap block made">
  <h2 data-up>{t['made']}</h2>
  <a class="feature-game" href="{base}major-in-love/" data-up>
    <span class="art-box"><img src="/img/group-square.webp" width="1024" height="1024" alt="{html.escape(t['group_alt'])}" loading="lazy"></span>
    <span class="info">
      {logo(code, t)}
      <span class="desc">{t['genre_line']}</span>
      <ul class="faces">{faces}</ul>
      <span class="meta">{t['meta']}</span>
      <span class="btn primary">{t['see_game']}</span>
    </span>
  </a>
</section>
''')

    panels = '\n'.join(
        f'''    <article class="panel {c}" id="c-{c}" role="tabpanel" aria-label="{n}">
      <div class="wrap">
        <div class="txt">
          <p class="role">{r}</p>
          <h3>{n}</h3>
          <p class="quote">{q}</p>
        </div>
        <img class="snap s1" src="/img/wall/{c}-1.webp" width="400" height="600" alt="" loading="lazy">
        <img class="body" src="{asset(f"img/full-{c}.webp")}" width="800" height="1200" alt="{n}" loading="lazy">
        <img class="snap s2" src="/img/wall/{c}-2.webp" width="400" height="600" alt="" loading="lazy">
      </div>
    </article>''' for c, (n, r, q) in zip(CHARS, t['cast']))
    tabs = ''.join(
        f'<button type="button" role="tab" class="{c}" aria-controls="c-{c}" aria-label="{n}">'
        f'<img src="{asset(f"img/face-{c}.webp")}" width="168" height="168" alt="" loading="lazy"></button>'
        for c, (n, r, q) in zip(CHARS, t['cast']))
    (h1, p1), (h2, p2), (h3, p3) = t['feats']
    steam = f'{STEAM}?l={t["steam"]}'
    cta = out(TUMBLBUG, t['tumblbug'], 'primary') + out(steam, t['steam_btn'])
    page(code, 'major-in-love/', f"{game} · {t['seo_tag']}", t['seo_desc'], f'''
<section class="hero">
  {wall()}
  <div class="wrap">
    <div class="say">
      <p class="bigl">{logo(code, t)}</p>
      <h1>{t['h1']}</h1>
      <div class="actions">{cta}</div>
      <p class="meta">{t['meta']}</p>
    </div>
  </div>
</section>

<section class="wrap statement">
  <img class="deco d1" src="/img/wall/hg-2.webp" width="400" height="600" alt="" loading="lazy">
  <img class="deco d2" src="/img/wall/cs-2.webp" width="400" height="600" alt="" loading="lazy">
  <img class="deco d3" src="/img/wall/yw-2.webp" width="400" height="600" alt="" loading="lazy">
  <img class="deco d4" src="/img/wall/hs-2.webp" width="400" height="600" alt="" loading="lazy">
  <p class="words">{t['lead'].replace('<br>', '')}</p>
</section>

<section class="cast" aria-labelledby="cast-h">
  <h2 id="cast-h" class="wrap">{t['cast_h']}</h2>
  <div class="panels">
{panels}
  </div>
  <div class="tabs" role="tablist" aria-labelledby="cast-h">{tabs}</div>
</section>

<section class="night">
  <div class="wrap video-wrap" data-up>
    <a class="video" href="https://youtu.be/{t['yt']}" data-video="{t['yt']}" data-title="{t['video']}" rel="noopener">
      <img src="/img/video.webp" width="1280" height="600" alt="{t['video']}" loading="lazy"><span class="play" aria-hidden="true"></span>
    </a>
    <p class="meta">{t['video_note']}</p>
  </div>
</section>

<section class="wrap block about">
  <h2 data-up>{t['about']}</h2>
  <div class="f-map" data-up>
    <div class="cap"><h3>{h1}</h3><p>{p1}</p></div>
    {shot(code, t, 'map')}
  </div>
</section>

<section class="f-choice">
  <div class="cap wrap-l" data-up><h3>{h2}</h3><p>{p2}</p></div>
  <div class="bleed" data-up>{shot(code, t, 'choice')}</div>
</section>

<section class="f-phone">
  <div class="wrap">
    <div class="cap" data-up><h3>{h3}</h3><p>{p3}</p></div>
    <div class="hand" data-up>{shot(code, t, 'phone')}</div>
  </div>
</section>

<section class="wrap block">
  <h2 data-up>{t['shots_h']}</h2>
  <div class="collage">
    <div class="c1" data-up>{shot(code, t, 'title')}</div>
    <div class="c2" data-up>{shot(code, t, 'report')}</div>
    <div class="c3" data-up>{shot(code, t, 'closet')}</div>
  </div>
</section>

<section class="band">
  <div class="wrap block info-grid">
    <div class="side" data-up>
      <h2>{t['info_h']}</h2>
      <div class="actions">{cta}</div>
      <img class="scene" src="/img/walk.webp" width="900" height="506" alt="" loading="lazy">
    </div>
    <div data-up>
      {dl(t['info'])}
      <p class="small">{t['info_note']}</p>
      <p class="small">{t['adult']}</p>
      <p class="small">{t['ai']}</p>
    </div>
  </div>
</section>
''', current='game', head='\n<script src="' + asset('video.js') + '" defer></script>')

    page(code, 'press/', t['press_title'], t['press_desc'].format(game=game), f'''
<div class="wrap banner"><img src="/img/campus.webp" width="1440" height="540" alt=""></div>
<article class="wrap doc press">
  <header class="phead">
    <h1>{t['press_h']}</h1>
    <p>{t['press_lead']}</p>
    <div class="actions">{out(PRESSKIT, t['press_dl'], 'primary')}{out(base + 'contact/?type=0', t['press_ask'])}</div>
    <p class="sub">{t['press_drive']}</p>
  </header>

  <section class="psec">
    <h2>{t['intro_h']}</h2>
    <div>
      <h3>{t['one_h']}</h3>
      <p class="big">{t['one']}</p>
      <h3>{t['short_h']}</h3>
      <p>{t['short']}</p>
    </div>
  </section>

  <section class="psec">
    <h2>{t['facts_h']}</h2>
    <div>{dl(t['facts'])}</div>
  </section>

  <section class="psec">
    <h2>{t['kit_h']}</h2>
    <div>
      <h3>{t['inside_h']}</h3>
      <ul class="inside">{''.join(f'<li>{x}</li>' for x in t['inside'])}</ul>
      <h3>{t['thumbs_h']}</h3>
      <div class="thumbs">
        <img src="/img/group-square.webp" width="1024" height="1024" alt="{t['group_alt']}" loading="lazy">
        <img src="/img/logo-{code}.png" width="{LOGO_SIZE[code][0]}" height="{LOGO_SIZE[code][1]}" alt="{game}" loading="lazy">
      </div>
      <p><a class="get" href="/img/studio-kkiho.svg" download>{t['logo_dl']}</a></p>
    </div>
  </section>

  <section class="psec">
    <h2>{t['news_h']}</h2>
    <div>
      <ul class="news">{news(t, code)}</ul>
      <p class="morenews" hidden><button type="button" class="btn">{t['news_more']}</button></p>
    </div>
  </section>

  <div class="pnote">
    <h2>{t['note_h']}</h2>
    <p>{t['adult']} {t['ai']} {t['dev_note']}</p>
  </div>
</article>
''', current='press')

    base = '/' + t['path']
    types = ''.join(f'<option>{x}</option>' for x in t['c_types'])
    page(code, 'contact/', f"{t['c_h']} · STUDIO KKIHO", t['c_lead'], f'''
<article class="wrap doc contact">
  <h1>{t['c_h']}</h1>
  <p>{t['c_lead']}</p>
  <form id="ask" data-api="/api/contact" data-sending="{t['c_sending']}" data-sent="{t['c_sent']}" data-fail="{t['c_fail']}">
    <label>{t['c_type']}<select name="type">{types}</select></label>
    <label>{t['c_name']}<input name="who" autocomplete="name" maxlength="60"></label>
    <label>{t['c_mail']}<input name="email" type="email" autocomplete="email" maxlength="200" required></label>
    <label>{t['c_body']}<textarea name="body" rows="8" maxlength="5000" required></textarea></label>
    <p class="trap" aria-hidden="true"><label>website<input name="website" tabindex="-1" autocomplete="off"></label></p>
    <div class="actions left"><button class="btn primary" type="submit">{t['c_send']}</button></div>
    <p class="status" role="status"></p>
    <p class="sub">{t['c_note']} <a href="{base}privacy/">{t['privacy']}</a></p>
  </form>
  <p class="addr"><a href="mailto:{MAIL}">{MAIL}</a></p>
</article>
''', current='contact', head='\n<script src="' + asset('contact.js') + '" defer></script>')

    github = f'<a href="{GITHUB_PV}">{t["pv_github"]}</a>'
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    secs = ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{p.format(github=github, mail=mail)}</p>' for p in ps) for h, ps in t['pv'])
    note = f'<p class="sub">{t["pv_note"]}</p>' if t['pv_note'] else ''
    page(code, 'privacy/', f"{t['pv_title']} · STUDIO KKIHO", t['pv_intro'], f'''
<article class="wrap doc">
  <h1>{t['pv_title']}</h1>
  <p class="sub">{t['pv_date']}</p>
  <p>{t['pv_intro']}</p>
  {secs}{note}
</article>
''')


for code in S:
    LOGO_SIZE[code] = Image.open(f'img/logo-{code}.png').size
    build(code)

# GitHub Pages는 맨 위 404.html 하나만 쓴다
links = ''.join(f'<a class="btn" href="/{v["path"]}" lang="{v["html"]}">{v["label"]}</a>' for v in S.values())
with open('404.html', 'w') as f:
    f.write(f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>404 · STUDIO KKIHO</title>
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="stylesheet" href="{asset('style.css')}">
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/">{KK}</a></div></header>
<main class="wrap doc">
  <img class="lost" src="/img/koogi-stand.webp" width="301" height="360" alt="" loading="lazy">
  <h1>찾는 페이지가 없습니다</h1>
  <p lang="en">Page not found.</p>
  <div class="actions left">{links}</div>
</main>
</body>
</html>
''')

# sitemap.xml · robots.txt (404는 뺀다)
subs = [p[len(S['ko']['path']):-len('index.html')] for c, p in PAGES if c == 'ko']
urls = []
for sub in subs:
    links = ''.join(f'<xhtml:link rel="alternate" hreflang="{v["html"]}" href="{SITE}/{v["path"]}{sub}"/>' for v in S.values())
    links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{S["en"]["path"]}{sub}"/>'
    urls += [f'<url><loc>{SITE}/{v["path"]}{sub}</loc>{links}</url>' for v in S.values()]
with open('sitemap.xml', 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
with open('robots.txt', 'w') as f:
    f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')

# 글꼴: 한국어 · 영어 · 스페인어 · 프랑스어 페이지의 글자만 잘라 담는다(일본어 · 중국어는 기기 글꼴)
text = ''.join(open(p).read() for c, p in PAGES if c in ('ko', 'en', 'es', 'fr')) + open('404.html').read()
for weight, name in (('400', 'Regular'), ('600', 'SemiBold'), ('700', 'Bold')):
    subprocess.run([os.path.expanduser('~/Library/Python/3.9/bin/pyftsubset'),
                    os.path.expanduser(f'~/Library/Fonts/Pretendard-{name}.otf'), '--text=' + text,
                    '--unicodes=U+0020-007E', '--flavor=woff2',
                    f'--output-file=fonts/pretendard-{weight}.woff2'], check=True)

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
serif = instantiateVariableFont(TTFont(os.path.expanduser('~/MajorInLove/assets/fonts/NotoSerifKR.ttf')), {'wght': 500})
serif.save('/tmp/kkiho-serif.ttf')
subprocess.run([os.path.expanduser('~/Library/Python/3.9/bin/pyftsubset'), '/tmp/kkiho-serif.ttf', '--text=' + text,
                '--unicodes=U+0020-007E', '--flavor=woff2', '--output-file=fonts/serif-500.woff2'], check=True)
os.remove('/tmp/kkiho-serif.ttf')
