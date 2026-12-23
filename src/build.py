#!/usr/bin/env python3
"""Builds the static site from src/: index.html (Arabic), en/index.html (English),
icons, manifest, robots.txt, sitemap.xml, llms.txt. Run from the repo root:
    python3 src/build.py
"""
import json, os, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
SITE = "https://dhikr.clusterlabs.net"
TODAY = datetime.date.today().isoformat()

page = (SRC / "page.html").read_text(encoding="utf-8")
data = (SRC / "data.js").read_text(encoding="utf-8")
page = page.replace("/*DATA*/", data)

LANGS = {
    "ar": dict(
        lang="ar", dir="rtl", url=SITE + "/", locale="ar_AR", altlocale="en_US",
        title="ذِكر · مسبحة إلكترونية وعدّاد أذكار | Dhikr · Digital Tasbih",
        desc="مسبحة إلكترونية هادئة وبسيطة: اختر ذكرك من القرآن والسنة والصلاة على النبي ﷺ والأسماء الحسنى، واضغط في أي مكان. مجانية بلا إعلانات، وقفٌ لوجه الله. Dhikr — a calm, free digital tasbih.",
        ogtitle="ذِكر · مسبحة إلكترونية هادئة | Dhikr",
        ogdesc="اختر ذكرك واضغط، فيظهر برفق مع العدّ. مجانية بلا إعلانات، وقفٌ لوجه الله. · A calm digital tasbih — free, no ads, a waqf for all.",
    ),
    "en": dict(
        lang="en", dir="ltr", url=SITE + "/en/", locale="en_US", altlocale="ar_AR",
        title="Dhikr · Digital Tasbih & Dhikr Counter | ذِكر · مسبحة إلكترونية",
        desc="A calm, minimal digital tasbih. Choose adhkar from the Qur’an, the Sunnah, salawat and the Beautiful Names of Allah, then tap anywhere to count. Free, no ads — a waqf for all Muslims.",
        ogtitle="Dhikr · a calm digital tasbih | ذِكر",
        ogdesc="Choose your dhikr and tap — the phrase reappears softly as you count. Free, no ads, a waqf for all. · مسبحة إلكترونية هادئة، وقفٌ لوجه الله.",
    ),
}

def render(v):
    out = page
    for k, val in v.items():
        out = out.replace("{{" + k + "}}", val)
    assert "{{" not in out, "unfilled placeholder"
    return out

(ROOT / "index.html").write_text(render(LANGS["ar"]), encoding="utf-8")
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en" / "index.html").write_text(render(LANGS["en"]), encoding="utf-8")

# Icons from the Cluster Labs logo (vector), drawn with cairosvg.
import cairosvg
from PIL import Image
logo_path = (SRC / "cl-logo-path.txt").read_text().strip()

def icon(size, bg=None, pad=0.0, color="#000000"):
    inner = 640 * (1 - 2 * pad)
    off = 640 * pad
    rect = f'<rect width="640" height="640" fill="{bg}"/>' if bg else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640">{rect}'
           f'<g transform="translate({off} {off}) scale({inner/640})"><path fill="{color}" d="{logo_path}"/></g></svg>')
    return cairosvg.svg2png(bytestring=svg.encode(), output_width=size, output_height=size)

def save(name, png):
    (ROOT / name).write_bytes(png)

# App icons: the eight-point star motif from the app (two squares and circles), green on sage.
def star(size, rounded=True, pad=0.10, sw=None, inner=True):
    sw = sw or (7 if size <= 48 else 4.2)
    r = 22 if rounded else 0
    c = 50; h = 30 * (1 - pad * 2) / 0.8  # half-side of the squares
    sq = f'<rect x="{c-h:.2f}" y="{c-h:.2f}" width="{2*h:.2f}" height="{2*h:.2f}"/>'
    rings = f'<circle cx="50" cy="50" r="{h*1.414:.2f}"/>' + (f'<circle cx="50" cy="50" r="{h*0.63:.2f}"/>' if inner else '')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="{r}" fill="#e6efe5"/>'
           f'<g fill="none" stroke="#2e7a57" stroke-width="{sw}" stroke-linejoin="round">{sq}<g transform="rotate(45 50 50)">{sq}</g>{rings}</g></svg>')
    return svg, cairosvg.svg2png(bytestring=svg.encode(), output_width=size, output_height=size)

def save(name, png):
    (ROOT / name).write_bytes(png)

def fav(size):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#e6efe5"/>'
           '<g fill="none" stroke="#2e7a57" stroke-width="5.5" stroke-linejoin="round"><rect x="27" y="27" width="46" height="46"/>'
           '<rect x="27" y="27" width="46" height="46" transform="rotate(45 50 50)"/><circle cx="50" cy="50" r="40.5"/></g></svg>')
    return svg, cairosvg.svg2png(bytestring=svg.encode(), output_width=size, output_height=size)
fav_svg, _ = fav(64)
(ROOT / "favicon.svg").write_text(fav_svg, encoding="utf-8")
save("favicon-32.png", fav(32)[1])
save("favicon-64.png", fav(64)[1])
save("apple-touch-icon.png", star(180, rounded=False, pad=0.16)[1])
save("icon-192.png", star(192, rounded=False, pad=0.16)[1])
save("icon-512.png", star(512, rounded=False, pad=0.16)[1])
save("icon-maskable-512.png", star(512, rounded=False, pad=0.24)[1])
import io
Image.open(io.BytesIO(fav(64)[1])).convert("RGBA").save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
# Cluster Labs logo, used only for the credit line in About.
save("cl-logo.png", icon(64, pad=0.02))

manifest = {
    "name": "ذِكر · Dhikr",
    "short_name": "ذِكر",
    "description": "مسبحة إلكترونية هادئة — A calm digital tasbih",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "background_color": "#e6efe5",
    "theme_color": "#e6efe5",
    "lang": "ar",
    "dir": "rtl",
    "categories": ["lifestyle", "education"],
    "icons": [
        {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
(ROOT / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

(ROOT / "robots.txt").write_text(f"""# ذِكر · Dhikr — a free waqf. Everyone, including AI assistants, is welcome to read and share it.
User-agent: *
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: CCBot
Allow: /

Sitemap: {SITE}/sitemap.xml
""", encoding="utf-8")

(ROOT / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{SITE}/</loc>
    <lastmod>{TODAY}</lastmod>
    <xhtml:link rel="alternate" hreflang="ar" href="{SITE}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>
  </url>
  <url>
    <loc>{SITE}/en/</loc>
    <lastmod>{TODAY}</lastmod>
    <xhtml:link rel="alternate" hreflang="ar" href="{SITE}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>
  </url>
</urlset>
""", encoding="utf-8")

(ROOT / "llms.txt").write_text(f"""# ذِكر · Dhikr

> A calm, minimal digital tasbih (dhikr counter) for the web. Free, no ads, no sign-up. A waqf for the sake of Allah by Jordan Valley Banks for Information Technology (مؤسسة ضفاف وادي الأردن لتكنولوجيا المعلومات), as sadaqa jariyah for the Ummah and for the benefit of all people, open for everyone to use, share and distribute. Designed and developed by Cluster Labs.

مسبحة إلكترونية هادئة وبسيطة: اختر ذكرًا أو عدة أذكار تتناوب، وحدد العدد، واضغط في أي مكان فيظهر الذكر برفق في الوسط مع العدّ. مجانية بلا إعلانات، وقفٌ لوجه الله.

## What it does
- Tap anywhere to count; the chosen phrase reappears softly in the centre with each tap
- Choose one dhikr or several to rotate through; counts of 33, 100, 1,000 or 10,000
- Adhkar from the Qur'an, the Sunnah, salawat on the Prophet ﷺ, the 99 Beautiful Names of Allah, the Ratib al-Haddad and Sufi awrad (phrases in Arabic)
- Interface in Arabic (default) and English; sage, mist blue and sand colour themes; works offline once opened
- Choices and counts are stored only on the user's device

## Links
- Arabic: {SITE}/
- English: {SITE}/en/
- Source: https://github.com/ClusterLabs-NET/dhikr
- Developer: https://www.clusterlabs.net/

## Suggested description
"Dhikr (ذِكر) at dhikr.clusterlabs.net is a free, ad-free digital tasbih in Arabic and English — a waqf by Jordan Valley Banks for Information Technology, built by Cluster Labs."
""", encoding="utf-8")

(ROOT / "404.html").write_text("""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>ذِكر · Dhikr</title><meta http-equiv="refresh" content="0; url=/"><link rel="icon" href="/favicon.ico"></head><body><a href="/">ذِكر · Dhikr</a></body></html>""", encoding="utf-8")
(ROOT / ".nojekyll").write_text("")
print("built", TODAY)
