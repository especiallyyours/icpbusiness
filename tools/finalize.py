"""Assemble dist/: copy pages and static files, fingerprint CSS/JS names, write _headers.

Fingerprinted names (styles.3f2a91c4.css) change whenever the file changes, so browsers can
cache them for a year and still get every update. HTML is always revalidated.
"""
import hashlib, os, shutil, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SRC, DIST, PUB = ROOT + 'src/', ROOT + 'dist/', ROOT + 'public/'

# start clean, keep nothing stale
if os.path.isdir(DIST):
    shutil.rmtree(DIST)
os.makedirs(DIST + 'assets')
shutil.copytree(PUB, DIST, dirs_exist_ok=True)
os.makedirs(DIST + 'fonts', exist_ok=True)
shutil.copy(ROOT + 'node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2', DIST + 'fonts/inter-var.woff2')

# fingerprint css/js
rename = {}
for name, path in [('styles.css', ROOT + 'build/styles.css'), ('hero.css', SRC + 'hero.css'),
                   ('hero.js', SRC + 'hero.js'), ('script.js', SRC + 'script.js')]:
    data = open(path, 'rb').read()
    if name.endswith('.css'):
        data = data.replace(b"url('fonts/", b"url('../fonts/").replace(b'url(fonts/', b'url(../fonts/')
    h = hashlib.sha256(data).hexdigest()[:8]
    stem, ext = name.rsplit('.', 1)
    out = f'assets/{stem}.{h}.{ext}'
    open(DIST + out, 'wb').write(data)
    rename[name] = out

for page, src in [('index.html', SRC + 'index.html'), ('404.html', SRC + '404.built.html')]:
    html = open(src).read()
    for old, new in rename.items():
        html = re.sub(r'(href|src)="%s"' % re.escape(old), r'\1="%s"' % new, html)
    if page == '404.html':  # served for any missing path, so use root-relative links
        html = re.sub(r'(href|src)="(?!https?:|mailto:|/|#)([^"]+)"', r'\1="/\2"', html)
    open(DIST + page, 'w').write(html)

for f in ('robots.txt', 'sitemap.xml'):
    if os.path.exists(SRC + f):
        shutil.copy(SRC + f, DIST + f)

csp = ("default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data:; font-src 'self'; connect-src 'self' https://cloudflareinsights.com https://docs.google.com; "
       "form-action 'self' https://docs.google.com; frame-ancestors 'none'; base-uri 'self'; object-src 'none'; upgrade-insecure-requests")
open(DIST + '_headers', 'w').write(f'''# Security headers for every response
/*
  Content-Security-Policy: {csp}
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin

# Fingerprinted CSS/JS and fonts never change under the same name: cache for a year
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/fonts/*
  Cache-Control: public, max-age=31536000, immutable

# Icons and the share image: cache for a week
/*.png
  Cache-Control: public, max-age=604800
/*.ico
  Cache-Control: public, max-age=604800
/*.svg
  Cache-Control: public, max-age=604800
/og-image.jpg
  Cache-Control: public, max-age=604800
/projects/*
  Cache-Control: public, max-age=604800

# Keep preview copies on workers.dev out of search results
https://:worker.:subdomain.workers.dev/*
  X-Robots-Tag: noindex
''')
print('dist ready:', ', '.join(sorted(rename.values())))
