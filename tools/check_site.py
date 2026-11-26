# Usage: python3 tools/check_site.py .   (checks HTML structure, internal links/anchors, head tags; writes external-urls.txt)
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
ROOT=sys.argv[1]
VOID={"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}
errors=[]; ext=set(); ids={}; links=[]
class P(HTMLParser):
    def __init__(s,fn): super().__init__(); s.fn=fn; s.stack=[]; s.ids=set(); s.imgs_noalt=0; s.h1=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t not in VOID: s.stack.append((t,s.getpos()))
        if 'id' in a:
            if a['id'] in s.ids: errors.append(f"{s.fn}: duplicate id {a['id']}")
            s.ids.add(a['id'])
        if t=='img' and 'alt' not in a: errors.append(f"{s.fn}: img without alt")
        if t=='h1': s.h1+=1
        for k in (() if t=='base' else ('href','src','action')):
            if k in a and a[k]: links.append((s.fn,a[k]))
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.stack: errors.append(f"{s.fn}: stray </{t}> at {s.getpos()}"); return
        if s.stack[-1][0]==t: s.stack.pop(); return
        # tolerate implicit p/li closes
        names=[x[0] for x in s.stack]
        if t in names:
            while s.stack and s.stack[-1][0]!=t:
                x=s.stack.pop()
                if x[0] not in ('p','li'): errors.append(f"{s.fn}: unclosed <{x[0]}> at {x[1]} before </{t}>")
            s.stack.pop()
        else: errors.append(f"{s.fn}: unexpected </{t}> at {s.getpos()}")
files=[]
for d,_,fs in os.walk(ROOT):
    if '.git' in d: continue
    for f in fs:
        if f.endswith('.html'): files.append(os.path.join(d,f))
for fn in files:
    p=P(fn); txt=open(fn).read(); p.feed(txt); p.close()
    for x in p.stack:
        if x[0] not in ('p','li'): errors.append(f"{fn}: unclosed <{x[0]}> at {x[1]}")
    ids[os.path.abspath(fn)]=p.ids
    if p.h1!=1: errors.append(f"{fn}: {p.h1} h1 elements")
    if '<title>' not in txt or 'name="description"' not in txt or 'og:title' not in txt or 'rel="canonical"' not in txt: errors.append(f"{fn}: missing head meta")
    if 'Last updated' not in txt: errors.append(f"{fn}: no Last updated")
    if txt.count('btn-lg')<1: errors.append(f"{fn}: no primary CTA")
bad=0
for fn,h in links:
    if h.startswith(('http://','https://')): ext.add(h); continue
    if h.startswith(('mailto:','tel:','#')) :
        if h.startswith('#') and h[1:] and h[1:] not in ids[os.path.abspath(fn)]: errors.append(f"{fn}: missing anchor {h}")
        continue
    if fn.endswith('404.html'): base=ROOT
    else: base=os.path.dirname(fn)
    path,_,frag=h.partition('#')
    tgt=os.path.abspath(os.path.join(base,unquote(path))) if path else os.path.abspath(fn)
    if not os.path.exists(tgt): errors.append(f"{fn}: broken link {h}"); continue
    if frag and tgt.endswith('.html') and frag not in ids.get(tgt,set()): errors.append(f"{fn}: missing anchor {h}")
print(f"{len(files)} html files, {len(links)} links, {len(ext)} unique external URLs")
print("\n".join(errors) if errors else "NO ERRORS")
open("external-urls.txt","w").write("\n".join(sorted(ext)))
