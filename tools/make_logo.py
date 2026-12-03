#!/usr/bin/env python3
"""Regenerates the Rethink Ravenhall logo set in assets/img/ (SVG + PNG + ICO + OG image).
Needs: python3, fontTools, Pillow, playwright (+ Chromium) and the Open Sauce Sans fonts (OFL).
Not needed to run or deploy the site. Usage: python3 tools/make_logo.py  (add --og-only to rebuild just og-image.jpg)
The wordmark is converted to outlines so the SVGs do not depend on installed fonts."""
import os, sys, base64
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'img')
FONTDIR = os.environ.get('RR_FONTDIR', '/usr/share/fonts/truetype/sand-box/custom/Open Sauce Sans')
# Pistachio ramp (see assets/css/style.css)
P = {50:'#f9f7ec',100:'#eeecd9',200:'#d1d0af',300:'#b5b486',400:'#989a5e',500:'#7c8033',600:'#616727',700:'#484f1b',800:'#31380f',900:'#1c2305'}

def text_path(txt, font, size, x, y, tracking=0):
    f = TTFont(os.path.join(FONTDIR, font)); gs = f.getGlyphSet(); cmap = f.getBestCmap()
    upm = f['head'].unitsPerEm; s = size/upm; d = []; cx = x
    for ch in txt:
        g = gs[cmap[ord(ch)]]; pen = SVGPathPen(gs)
        g.draw(TransformPen(pen, (s,0,0,-s,cx,y))); d.append(pen.getCommands())
        cx += g.width*s + tracking
    return ' '.join(d), cx

def mark_inner(disc, hill, cut, leaf, cid):
    return f'''<clipPath id="{cid}"><circle cx="32" cy="32" r="32"/></clipPath>
<circle cx="32" cy="32" r="32" fill="{disc}"/>
<g clip-path="url(#{cid})"><path d="M0 64V47C12 41 22 33.5 32 33.5S52 41 64 47V64Z" fill="{hill}"/>
<path d="M6 51.5C20 44.5 44 44.5 58 51.5" fill="none" stroke="{cut}" stroke-width="2.2" stroke-linecap="round"/>
<path d="M14 58.5C25 53.5 39 53.5 50 58.5" fill="none" stroke="{cut}" stroke-width="2.2" stroke-linecap="round"/></g>
<path d="M32 34V21" stroke="{leaf}" stroke-width="2.8" stroke-linecap="round"/>
<path d="M32 26C24 26 19 21 19 14.5 26 14.5 32 19 32 26Z" fill="{leaf}"/>
<path d="M32 22C32 14 38 8.5 46 8.5 46 15.5 41 22 32 22Z" fill="{leaf}"/>'''

DARK  = dict(disc=P[900], hill=P[400], cut=P[900], leaf=P[100])   # for light backgrounds
LIGHT = dict(disc=P[100], hill=P[500], cut=P[100], leaf=P[800])   # for dark backgrounds

def mark_svg(v, cid, title='Rethink Ravenhall'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="{title}"><title>{title}</title>{mark_inner(cid=cid, **v)}</svg>\n'

def lockup_svg(v, textcol, cid):
    d1, _ = text_path('Rethink', 'OpenSauceSans-Medium.ttf', 25, 78, 27, 0.6)
    d2, x2 = text_path('Ravenhall', 'OpenSauceSans-ExtraBold.ttf', 33, 77, 58.5, 0)
    w = int(x2 + 4)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 64" role="img" aria-label="Rethink Ravenhall"><title>Rethink Ravenhall</title>'
            f'{mark_inner(cid=cid, **v)}<path d="{d1}" fill="{textcol}"/><path d="{d2}" fill="{textcol}"/></svg>\n'), w

def write(name, s):
    with open(os.path.join(OUT, name), 'w') as fh: fh.write(s)

def build_svgs():
    write('logo-mark.svg', mark_svg(DARK, 'c1'))
    write('logo-mark-light.svg', mark_svg(LIGHT, 'c2'))
    s, w = lockup_svg(DARK, P[900], 'c3'); write('logo-lockup.svg', s)
    s, w = lockup_svg(LIGHT, P[50], 'c4'); write('logo-lockup-light.svg', s)
    write('favicon.svg', mark_svg(DARK, 'c5').replace(' role="img" aria-label="Rethink Ravenhall"', '').replace('<title>Rethink Ravenhall</title>', ''))
    return w

def build_pngs(w):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    def svgfile(n): return 'file://' + os.path.abspath(os.path.join(OUT, n))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('RR_CHROME') or None, args=['--no-sandbox'])  # set RR_CHROME=/usr/bin/google-chrome if Playwright's own browser is missing
        def shot(html, W, H, out, transparent=True):
            import tempfile
            pg = b.new_page(viewport={'width': W, 'height': H})
            with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as tf: tf.write(html)
            pg.goto('file://' + tf.name); pg.wait_for_timeout(300); os.unlink(tf.name)
            pg.screenshot(path=os.path.join(OUT, out), omit_background=transparent); pg.close()
        def img(n, W, H, out):
            shot(f'<body style="margin:0;background:transparent"><img src="{svgfile(n)}" width="{W}" height="{H}" style="display:block">', W, H, out)
        OG_ONLY = '--og-only' in sys.argv
        if not OG_ONLY:
          img('logo-mark.svg', 512, 512, 'logo-mark.png')
          img('logo-mark-light.svg', 512, 512, 'logo-mark-light.png')
          img('favicon.svg', 32, 32, 'favicon-32.png')
          img('favicon.svg', 192, 192, 'icon-192.png')
          img('logo-lockup.svg', w*8, 512, 'logo-lockup.png')
          img('logo-lockup-light.svg', w*8, 512, 'logo-lockup-light.png')
          # apple-touch-icon: opaque square (iOS does not allow transparency)
          shot(f'<body style="margin:0;background:{P[900]}"><div style="width:180px;height:180px;display:grid;place-items:center"><img src="{svgfile("logo-mark-light.svg")}" width="140" height="140"></div>', 180, 180, 'apple-touch-icon.png', False)
        # OG image 1200x630
        fd = FONTDIR
        font = lambda n, wt: f"@font-face{{font-family:OS;font-weight:{wt};src:url('file://{fd}/{n}')}}"
        html = f'''<style>{font("OpenSauceSans-Regular.ttf",400)}{font("OpenSauceSans-ExtraBold.ttf",800)}
body{{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;font-family:OS,sans-serif;background:{P[900]}}}
.photo{{position:absolute;inset:0;width:1200px;height:630px;object-fit:cover;object-position:50% 62%}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(28,35,5,.95) 0,rgba(28,35,5,.9) 60%,rgba(28,35,5,.35) 100%)}}
.credit{{position:absolute;right:24px;bottom:18px;font-size:18px;color:{P[50]};background:rgba(28,35,5,.7);padding:4px 10px;border-radius:6px}}
.t{{position:absolute;left:80px;top:70px;color:{P[50]}}}
.t img{{height:96px}}
.t h1{{font-weight:800;font-size:66px;line-height:1.08;margin:44px 0 16px;max-width:1000px;letter-spacing:-.5px}}
.t p{{font-size:30px;margin:0;color:{P[200]}}}</style>
<img class="photo" src="{'file://' + os.path.abspath(os.path.join(OUT, 'photos', 'ravenhall-view-mt-atkinson-4-1600.webp'))}">
<div class="shade"></div>
<div class="credit">Photo: Karthik, Dec 2026</div>
<div class="t"><img src="{svgfile("logo-lockup-light.svg")}"><h1>No further expansion. A public nature reserve.</h1><p>An independent community campaign</p></div>'''
        shot(html, 1200, 630, 'og-image-tmp.png', False)
        b.close()
    og = Image.open(os.path.join(OUT, 'og-image-tmp.png')).convert('RGB')
    og.save(os.path.join(OUT, 'og-image.jpg'), quality=84, optimize=True, progressive=True)
    os.unlink(os.path.join(OUT, 'og-image-tmp.png'))
    if '--og-only' in sys.argv: return
    m = Image.open(os.path.join(OUT, 'logo-mark.png')).convert('RGBA')
    m.save(os.path.join(OUT, 'favicon.ico'), sizes=[(16,16),(32,32),(48,48)])

if __name__ == '__main__':
    w = build_svgs() if '--og-only' not in sys.argv else 0; build_pngs(w); print('done', w)
