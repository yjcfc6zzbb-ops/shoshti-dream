#!/usr/bin/env python3
"""Generate the transparent Starry Night overlay for Shoshti Dream.
Run from the repository root: python3 tools/generate_night_sky.py
Only Python's standard library is required. Output: assets/night-sky.svg
"""
from pathlib import Path
from random import Random
from math import sin, pi

W, H = 1600, 2400
rng = Random(20261219)
svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<defs>
 <radialGradient id="blue"><stop stop-color="#8cc9e8" stop-opacity=".22"/><stop offset=".5" stop-color="#527fbd" stop-opacity=".1"/><stop offset="1" stop-color="#263b78" stop-opacity="0"/></radialGradient>
 <radialGradient id="gold"><stop stop-color="#f2d38b" stop-opacity=".18"/><stop offset=".5" stop-color="#9b83c8" stop-opacity=".09"/><stop offset="1" stop-color="#6c75b4" stop-opacity="0"/></radialGradient>
 <radialGradient id="halo"><stop stop-color="#fffde8" stop-opacity=".95"/><stop offset=".22" stop-color="#c8eaff" stop-opacity=".45"/><stop offset="1" stop-color="#9bcfff" stop-opacity="0"/></radialGradient>
 <linearGradient id="way" x1="0" y1="0" x2="1" y2=".3"><stop stop-color="#6c9ac8" stop-opacity="0"/><stop offset=".25" stop-color="#9bc9e3" stop-opacity=".16"/><stop offset=".53" stop-color="#d9d7ed" stop-opacity=".27"/><stop offset=".78" stop-color="#8db8d9" stop-opacity=".14"/><stop offset="1" stop-color="#688bbd" stop-opacity="0"/></linearGradient>
 <pattern id="stars" width="97" height="131" patternUnits="userSpaceOnUse">
  <circle cx="8" cy="17" r="1.1" fill="#fff8e6" opacity=".8"/><circle cx="38" cy="42" r=".7" fill="#d8efff" opacity=".7"/><circle cx="72" cy="13" r="1.4" fill="#f5dca5" opacity=".8"/><circle cx="58" cy="91" r=".8" fill="#c5c8f2" opacity=".65"/><circle cx="17" cy="112" r=".7" fill="#a8d8e9" opacity=".8"/><circle cx="89" cy="72" r="1" fill="#fff8e6" opacity=".6"/><circle cx="43" cy="122" r=".6" fill="#d8efff" opacity=".7"/><path d="M79 46v7m-3.5-3.5h7" stroke="#f8e8bd" stroke-width=".8" opacity=".65"/>
 </pattern>
</defs>
<ellipse cx="440" cy="510" rx="420" ry="310" fill="url(#blue)"/><ellipse cx="1180" cy="760" rx="430" ry="330" fill="url(#gold)"/><ellipse cx="720" cy="1180" rx="500" ry="250" fill="url(#blue)"/><ellipse cx="250" cy="1460" rx="300" ry="220" fill="url(#gold)"/>
<path d="M-100 930C250 690 420 1120 760 930S1270 660 1710 840V1320C1280 1120 1110 1430 760 1260S250 1370-100 1530Z" fill="url(#way)" opacity=".78"/><path d="M-80 1080C260 820 450 1250 800 1050S1280 850 1690 1020" fill="none" stroke="#b8d9ec" stroke-opacity=".11" stroke-width="95"/>
<rect width="1600" height="1800" fill="url(#stars)"/><g fill="#b8d9ec" opacity=".34">''']
for _ in range(95):
    x = rng.uniform(0, W); t = x / W
    y = 1110 + 190*sin(t*2*pi*1.18 + .25) + rng.gauss(0, 105)
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.choice([.7,1,1.3,1.8])}"/>')
svg.append('</g><g>')
for x,y,r in [(245,270,17),(1240,320,20),(1020,650,13),(390,870,11),(1420,1110,15),(820,145,10),(760,760,9)]:
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r*3.8}" fill="url(#halo)" opacity=".58"/><circle cx="{x}" cy="{y}" r="{max(2,r*.22):.1f}" fill="#fffbe9"/><path d="M{x} {y-r}Q{x+1} {y-1} {x+r*.62:.1f} {y}Q{x+1} {y+1} {x} {y+r}Q{x-1} {y+1} {x-r*.62:.1f} {y}Q{x-1} {y-1} {x} {y-r}Z" fill="#fff4cf" opacity=".88"/>')
svg.append('</g><g fill="none" stroke="#b8d9ed" stroke-width="2" stroke-opacity=".22">')
constellations=[[(130,520),(205,450),(300,485),(365,395),(450,430)],[(690,280),(760,340),(850,300),(930,385),(1010,350)],[(1080,500),(1160,455),(1250,490),(1320,420),(1410,460)],[(210,1030),(285,970),(365,1010),(430,930),(505,965)]]
for pts in constellations:
    svg.append('<path d="'+' '.join(('M' if i==0 else 'L')+f'{x} {y}' for i,(x,y) in enumerate(pts))+'"/>')
svg.append('</g><g fill="#f7edc8">')
for pts in constellations:
    for x,y in pts: svg.append(f'<circle cx="{x}" cy="{y}" r="3.2"/>')
svg.append('</g><g fill="none" stroke="#d8efff" stroke-opacity=".5" stroke-width="2" stroke-linecap="round">')
for x,y,dx,dy in [(1180,220,-150,58),(470,690,-110,44),(1450,850,-125,52),(850,1180,-135,49)]:
    svg.append(f'<path d="M{x} {y}l{dx} {dy}"/><circle cx="{x}" cy="{y}" r="3.5" fill="#fffbe9" stroke="none"/>')
svg.append('</g></svg>')
Path('assets/night-sky.svg').write_text('\n'.join(svg), encoding='utf-8')
print('Generated assets/night-sky.svg')
