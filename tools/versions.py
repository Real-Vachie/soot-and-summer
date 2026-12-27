#!/usr/bin/env python3
"""Fresh ?v= on every picture and clip link, from the file's own content, so browsers fetch changed art
instead of the copy they kept. Run after images.py / media.sh:
    python3 tools/versions.py                                  this site's pages
    python3 tools/versions.py ~/Projects/real-vachie.github.io/index.html   the portfolio too (it shows our pictures)
Only links to files in docs/media are touched; an unchanged file keeps the same number."""
import hashlib, re, sys
from pathlib import Path
DOCS = Path(__file__).resolve().parent.parent / 'docs'
LINK = re.compile(r'(?P<pre>(?:https://soot-and-summer\.com/|/soot-and-summer/|(?<=["\'(])|(?<=\.\./))media/)(?P<f>[\w./-]+\.(?:webp|png|jpg|svg|mp4))(?:\?v=\w+)?')
def ver(m):
    f = DOCS / 'media' / m['f']
    if not f.exists(): return m[0]            # the portfolio's own media/ folder: left alone
    return f"{m['pre']}{m['f']}?v={hashlib.sha256(f.read_bytes()).hexdigest()[:8]}"
for page in [Path(a) for a in sys.argv[1:]] or sorted(DOCS.glob('**/*.html')):
    old = page.read_text(); new = LINK.sub(ver, old)
    if new != old: page.write_text(new)
    print(f"{page.name}: {sum(a[0] != b[0] for a, b in zip(LINK.finditer(old), LINK.finditer(new)))} links renewed, {len(LINK.findall(new))} links")
