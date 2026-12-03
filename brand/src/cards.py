# SPDX-License-Identifier: GPL-3.0-or-later
# Writes the HTML for the social card (1200 x 630), the README banner (2560 x 720) and the avatar (1024 x 1024),
# each built from the VH mark (brand/vh-mark.svg) and set in Gloock, Literata and Familjen Grotesk.
# Render each page at its own size in headless Chrome and save the screenshot as the PNG.
# Usage: python3 cards.py <output folder>
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
mark = re.sub(r'<title>.*?</title>', '', open(os.path.join(HERE, '..', 'vh-mark.svg')).read())

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock'
         '&family=Literata:ital,opsz,wght@1,7..72,400&family=Familjen+Grotesk:wght@600&display=swap">')

def inline(svg, style):
    return svg.replace('class="vh"', 'class="vh" style="%s"' % style, 1)

def page(name, w, h, css, body):
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>%s</title>%s<style>'
            'html,body{margin:0;width:%dpx;height:%dpx;overflow:hidden;background:#fff}'
            '*{box-sizing:border-box}%s</style></head><body>%s</body></html>') % (name, FONTS, w, h, css, body)
    open(os.path.join(OUT, name + '.html'), 'w').write(html)

INK = '--ink:#121212;--grey:#8c8c8c;--frame:#c2c2c2'

# social card: the flag of the site's masthead, large, over a double rule, with the tagline below
page('social-card-1200x630', 1200, 630, '''
.c{position:absolute;inset:0;padding:70px 80px;display:flex;flex-direction:column;justify-content:space-between}
.flag{display:flex;align-items:center;gap:44px}
.flag svg{width:250px;height:250px;flex:none}
.name{font:400 112px/.92 Gloock,serif;color:#121212;letter-spacing:-.01em}
.foot{border-top:1px solid #121212;padding-top:4px}
.foot .rule{border-top:1px solid #121212;margin-bottom:16px}
.foot p{margin:0;display:flex;justify-content:space-between;align-items:baseline}
.tag{font:italic 400 34px Literata,serif;color:#121212}
.where{font:600 18px "Familjen Grotesk",sans-serif;color:#5c5c5c;text-transform:uppercase;letter-spacing:.06em}
''', '<div class="c"><div class="flag">%s<div class="name">Vector<br>Humanities</div></div>'
     '<div class="foot"><div class="rule"></div><p><span class="tag">Humanities research in and on the vector medium</span></p>'
     '<p style="margin-top:10px"><span class="where">A research lab at the University of Sussex</span>'
     '<span class="where" style="text-transform:none;letter-spacing:0">vector-humanities.github.io</span></p></div></div>' % inline(mark, INK))

# README banner: the flag at the left, the tagline at the right, double rule beneath
page('banner-2560x720', 2560, 720, '''
.c{position:absolute;inset:0;padding:0 150px;display:flex;align-items:center;justify-content:space-between}
.flag{display:flex;align-items:center;gap:70px}
.flag svg{width:380px;height:380px;flex:none}
.name{font:400 190px/.9 Gloock,serif;color:#121212;letter-spacing:-.01em}
.r{text-align:right}
.tag{font:italic 400 58px/1.25 Literata,serif;color:#121212;margin:0}
.where{font:600 30px "Familjen Grotesk",sans-serif;color:#5c5c5c;text-transform:uppercase;letter-spacing:.06em;margin:22px 0 0}
.rule{position:absolute;left:150px;right:150px;bottom:70px;border-top:2px solid #121212;padding-top:8px}
.rule::after{content:"";display:block;border-top:2px solid #121212}
''', '<div class="c"><div class="flag">%s<div class="name">Vector<br>Humanities</div></div>'
     '<div class="r"><p class="tag">Humanities research in<br>and on the vector medium</p>'
     '<p class="where">A research lab at the University of Sussex</p></div></div><div class="rule"></div>' % inline(mark, INK))

# avatar: the mark in white on the ultramarine of the site's logo box
page('avatar-1024', 1024, 1024, '''
body{background:#1d2770}
.c{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.c svg{width:800px;height:800px}
''', '<div class="c">%s</div>' % inline(mark, '--ink:#ffffff;--grey:rgba(255,255,255,.75);--frame:rgba(255,255,255,.45)'))
print('written to', OUT)
