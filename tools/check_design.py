#!/usr/bin/env python3
"""style.css가 DESIGN.md의 토큰과 중단점을 지키는지 검사한다."""
import os, re, sys

css = open(os.path.join(os.path.dirname(__file__), '..', 'style.css'), encoding='utf-8').read()
body = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
body = re.sub(r':root\{[^}]*\}', '', body)

PROPS = r'(?<![-\w])(margin(?:-top|-bottom|-left|-right)?|padding(?:-top|-bottom|-left|-right)?|row-gap|column-gap|gap|border-radius|font-size|line-height):([^;}]+)'
BREAKS = {'599', '600', '839', '840', '960', '961', '1199'}
bad = []
for m in re.finditer(PROPS, body):
    prop, val = m.groups()
    # 음수(겹침 배치)와 0은 그대로 쓴다
    if re.search(r'(?<![-\w.])[1-9][\d.]*(px|rem|em)\b', val):
        bad.append(f'{prop}:{val}')
for w in re.findall(r'\((?:min|max)-width:(\d+)px\)', body):
    if w not in BREAKS:
        bad.append(f'중단점 {w}px')
for name in sorted(set(re.findall(r'var\((--[srfl]-[\w]+)\)', css))):
    if f'{name}:' not in css:
        bad.append(f'없는 토큰 {name}')
print('\n'.join(bad) if bad else '디자인 기준 통과')
sys.exit(1 if bad else 0)
