# 페이지 틀. 글은 strings.py, 모양은 style.css. 고친 뒤: python3 gen.py (페이지와 글꼴을 다시 만든다)
import os
import subprocess
from strings import S

MAIL = 'studiokkiho@gmail.com'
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


def out(url, label, cls=''):
    return f'<a class="btn {cls}" href="{url}" rel="noopener">{label}</a>'


def page(code, sub, title, desc, body, current='', head=''):
    t = S[code]
    base = '/' + t['path']
    def nav(href, name, key):
        mark = ' aria-current="page"' if key == current else ''
        return f'<a href="{href}"{mark}>{name}</a>'
    alt = ''.join(f'\n<link rel="alternate" hreflang="{v["html"]}" href="https://studiokkiho.com/{v["path"]}{sub}">' for v in S.values())
    cur = ' aria-current="true"'
    langs = ''.join(f'<li><a href="/{v["path"]}{sub}" lang="{v["html"]}"{cur if c == code else ""}>{v["label"]}</a></li>' for c, v in S.items())
    html = f'''<!DOCTYPE html>
<html lang="{t['html']}">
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
<meta name="theme-color" content="#3A3340">{alt}
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">{head}
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{base}"><img src="/img/studio-kkiho.png" width="1130" height="96" alt="STUDIO KKIHO"></a>
  <nav>{nav(base + 'major-in-love/', t['nav'][0], 'game')}{nav(base + 'press/', t['nav'][1], 'press')}{nav('#contact', t['nav'][2], 'contact')}</nav>
  <details class="langs"><summary aria-label="{t['lang']}">{t['label']}</summary><ul>{langs}</ul></details>
</div></header>
<main id="main">
{body}
</main>
<footer id="contact"><div class="wrap">
  <p><strong>{t['studio']}</strong><br>{t['studio_line']}</p>
  <p>{t['contact']} <a href="mailto:{MAIL}">{MAIL}</a><br><a href="{base}privacy/">{t['privacy']}</a> · © 2026 STUDIO KKIHO</p>
</div></footer>
</body>
</html>
'''
    path = t['path'] + sub + 'index.html'
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w') as f:
        f.write(html)
    PAGES.append((code, path))


def dl(rows):
    return '<dl class="facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'


def build(code):
    t = S[code]
    base = '/' + t['path']
    game = t['title']
    page(code, '', t['home_title'], t['home_desc'].format(game=game), f'''
<section class="hero">
  <a href="{base}major-in-love/"><img class="art home" src="/img/home-1960.webp" width="1960" height="1103" alt="{t['home_alt']}"></a>
</section>
<section class="wrap intro">
  <h1>{t['home_h1']}</h1>
  <p class="lead">{t['home_lead']}</p>
</section>
<section class="wrap block">
  <h2>{t['made']}</h2>
  <a class="gamecard" href="{base}major-in-love/">
    <img src="/img/group-square.webp" width="1024" height="1024" alt="">
    <span class="info">
      {logo(code, t)}
      <span class="desc">{t['genre_line']}</span>
      <span class="meta">{t['meta']}</span>
      <span class="btn primary">{t['see_game']}</span>
    </span>
  </a>
</section>
''')

    cards = '\n'.join(
        f'    <li class="char {c}"><img src="/img/char-{c}.webp" width="520" height="650" alt="{n}" loading="lazy">'
        f'<div class="say"><p class="quote">{q}</p><h3>{n}</h3><p class="role">{r}</p></div></li>'
        for c, (n, r, q) in zip(CHARS, t['cast']))
    feats = ''
    for i, ((h, p), key) in enumerate(zip(t['feats'], ('map', 'choice', 'phone'))):
        flip = ' flip' if i == 1 else ''
        feats += f'  <div class="feature{flip}">\n    {shot(code, t, key)}\n    <div><h3>{h}</h3><p>{p}</p></div>\n  </div>\n'
    steam = f'{STEAM}?l={t["steam"]}'
    cta = out(TUMBLBUG, t['tumblbug'], 'primary') + out(steam, t['steam_btn'])
    page(code, 'major-in-love/', f'{game} · STUDIO KKIHO', t['genre_line'], f'''
<section class="hero">
  <picture>
    <source media="(max-width: 640px)" srcset="/img/group-square.webp">
    <img class="art" src="/img/group-1960.webp" srcset="/img/group-980.webp 980w, /img/group-1960.webp 1960w" sizes="100vw" width="1960" height="919" alt="{t['group_alt']}">
  </picture>
  <div class="wrap">
    <p class="bigl">{logo(code, t)}</p>
    <h1>{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    <div class="actions">{cta}</div>
    <p class="meta">{t['meta']}</p>
  </div>
</section>

<section class="wrap video-wrap">
  <a class="video" href="https://youtu.be/{t['yt']}" data-video="{t['yt']}" data-title="{t['video']}" rel="noopener">
    <img src="/img/video.webp" width="1280" height="600" alt="{t['video']}" loading="lazy"><span class="play" aria-hidden="true"></span>
  </a>
  <p class="meta">{t['video_note']}</p>
</section>

<section class="wrap block features">
  <h2>{t['about']}</h2>
{feats}</section>

<section class="band">
  <div class="wrap block">
    <h2>{t['cast_h']}</h2>
    <ul class="chars">
{cards}
    </ul>
  </div>
</section>

<section class="wrap block">
  <h2>{t['shots_h']}</h2>
  <div class="shots">
    {shot(code, t, 'title', 'shot wide')}
    {shot(code, t, 'report')}
    {shot(code, t, 'closet')}
  </div>
</section>

<section class="band">
  <div class="wrap block">
    <h2>{t['info_h']}</h2>
    {dl(t['info'])}
    <div class="actions">{cta}{''.join(out(u, n) for n, u in SNS)}</div>
    <p class="small">{t['info_note']}</p>
    <p class="small">{t['adult']}</p>
    <p class="small">{t['ai']}</p>
  </div>
</section>
''', current='game', head='\n<script src="/video.js" defer></script>')

    page(code, 'press/', t['press_title'], t['press_desc'].format(game=game), f'''
<article class="wrap doc">
  <h1>{t['press_h']}</h1>
  <p>{t['press_lead']}</p>
  <div class="actions left">{out(PRESSKIT, t['press_dl'], 'primary')}{out('mailto:' + MAIL, t['press_ask'])}</div>
  <p class="sub">{t['press_drive']}</p>

  <h2>{t['facts_h']}</h2>
  {dl(t['facts'])}

  <h2>{t['one_h']}</h2>
  <p>{t['one']}</p>
  <h2>{t['short_h']}</h2>
  <p>{t['short']}</p>

  <h2>{t['thumbs_h']}</h2>
  <div class="thumbs">
    <img src="/img/group-square.webp" width="1024" height="1024" alt="{t['group_alt']}" loading="lazy">
    <img src="/img/logo-{code}.png" width="{LOGO_SIZE[code][0]}" height="{LOGO_SIZE[code][1]}" alt="{game}" loading="lazy">
    <img class="dark" src="/img/studio-kkiho.png" width="1130" height="96" alt="STUDIO KKIHO" loading="lazy">
  </div>

  <h2>{t['note_h']}</h2>
  <p>{t['adult']} {t['ai']} {t['dev_note']}</p>
</article>
''', current='press')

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


from PIL import Image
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
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/"><img src="/img/studio-kkiho.png" width="1130" height="96" alt="STUDIO KKIHO"></a></div></header>
<main class="wrap doc">
  <h1>찾는 페이지가 없습니다</h1>
  <p lang="en">Page not found.</p>
  <div class="actions left">{links}</div>
</main>
</body>
</html>
''')

# 글꼴: 한국어 · 영어 · 스페인어 · 프랑스어 페이지의 글자만 잘라 담는다(일본어 · 중국어는 기기 글꼴)
text = ''.join(open(p).read() for c, p in PAGES if c in ('ko', 'en', 'es', 'fr')) + open('404.html').read()
for weight, name in (('400', 'Regular'), ('600', 'SemiBold')):
    subprocess.run([os.path.expanduser('~/Library/Python/3.9/bin/pyftsubset'),
                    os.path.expanduser(f'~/Library/Fonts/Pretendard-{name}.otf'), '--text=' + text,
                    '--unicodes=U+0020-007E', '--flavor=woff2',
                    f'--output-file=fonts/pretendard-{weight}.woff2'], check=True)
