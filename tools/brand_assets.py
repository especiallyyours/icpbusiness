"""Render favicon, app icons and the social share image into public/ (run once, or when the brand changes)."""
import asyncio, io
from PIL import Image
from playwright.async_api import async_playwright
OUT = '/home/claude/icp-landing/public/'
MARK = '<path d="M4 6L16 26L11 26L0 8L4 6Z" fill="#0F7FD6"/><path d="M12 4L24 26L18 26L7 6L12 4Z" fill="#3FD0F0"/><path d="M21 4L33 16L21 28L17 24L25 16L17 8L21 4Z" fill="#14B8CF"/>'

# favicon.svg: the mark on a dark rounded tile so it reads on light and dark browser tabs
open(OUT + 'favicon.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="11" fill="#0b1120"/><g transform="translate(6.5 8) scale(1.0)">{MARK}</g></svg>\n')

def tile(size, pad, radius):
    s = 36 / (size - 2 * pad) if False else (size - 2 * pad) / 36
    return f'''<html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
      <rect width="{size}" height="{size}" rx="{radius}" fill="#0b1120"/>
      <g transform="translate({pad + (size - 2*pad - 36*s)/2 + 0.5*s} {pad + (size - 2*pad - 32*s)/2}) scale({s})">{MARK}</g></svg></body></html>'''

OG = '''<html><head><style>
@font-face{font-family:Inter;font-weight:100 900;src:url(file:///home/claude/icp-landing/dist/fonts/inter-var.woff2)}
body{margin:0;width:1200px;height:630px;font-family:Inter,sans-serif;background:#0b1120;color:#fff;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;opacity:.07;background-image:linear-gradient(#fff 1px,transparent 1px),linear-gradient(90deg,#fff 1px,transparent 1px);background-size:56px 56px}
.glow{position:absolute;right:-120px;top:-160px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(37,99,235,.45),transparent 65%)}
.wrap{position:absolute;inset:0;padding:72px 80px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:600}.brand small{display:block;font-size:18px;color:#3FD0F0;font-weight:500;margin-top:4px}
h1{margin:auto 0 0;font-size:96px;line-height:1.02;letter-spacing:-.045em;font-weight:800}
h1 span{background:linear-gradient(90deg,#38bdf8,#818cf8,#7dd3fc);-webkit-background-clip:text;color:transparent}
p{margin:22px 0 0;font-size:25px;color:#94a3b8;white-space:nowrap}
.chips{display:flex;gap:12px;margin-top:34px}.chips b{font-weight:600;font-size:20px;color:#cbd5e1;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);border-radius:999px;padding:9px 18px}
</style></head><body><div class="grid"></div><div class="glow"></div><div class="wrap">
<div class="brand"><svg width="54" height="48" viewBox="0 0 36 32">MARK</svg><div>ICP Business</div></div>
<h1>We run. <span>You grow.</span></h1>
<p>Development, creative, marketing, SEO, analytics and operations, run by one team.</p>
<div class="chips"><b>Shopify</b><b>Amazon</b><b>Google Ads</b><b>Meta Ads</b><b>Klaviyo</b><b>US · UK · AU</b></div>
</div></body></html>'''.replace('MARK', MARK)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        async def shot(html, size, name):
            pg = await b.new_page(viewport={'width': size, 'height': size}, device_scale_factor=1)
            await pg.set_content(html); png = await pg.screenshot(omit_background=True, clip={'x': 0, 'y': 0, 'width': size, 'height': size}); await pg.close()
            if name: open(OUT + name, 'wb').write(png)
            return png
        await shot(tile(180, 30, 0), 180, 'apple-touch-icon.png')          # iOS rounds the corners itself
        await shot(tile(192, 26, 40), 192, 'icon-192.png')
        await shot(tile(512, 70, 108), 512, 'icon-512.png')
        await shot(tile(512, 120, 0), 512, 'icon-maskable-512.png')          # safe zone for Android masks
        ico = Image.open(io.BytesIO(await shot(tile(64, 8, 14), 64, None)))
        ico.save(OUT + 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        await pg.set_content(OG); await pg.wait_for_timeout(300)
        png = await pg.screenshot()
        Image.open(io.BytesIO(png)).convert('RGB').save(OUT + 'og-image.jpg', quality=88, optimize=True)
        await b.close()
asyncio.run(main())
print('ok')
