# ذِكر · Dhikr

مسبحة إلكترونية هادئة وبسيطة. اختر ذكرًا أو عدة أذكار تتناوب، وحدد العدد، ثم اضغط في أي مكان فيظهر الذكر برفق في الوسط مع العدّ.

**وقفٌ لوجه الله تعالى** من مؤسسة ضفاف وادي الأردن لتكنولوجيا المعلومات، صدقةً جاريةً للأمة ولنفع الناس جميعًا. مجاني بلا إعلانات، ومتاح للجميع للاستخدام والنشر والتوزيع.

---

A calm, minimal digital tasbih. Choose one remembrance or several to rotate through, set a count (33, 100, 1,000 or 10,000), and tap anywhere — the phrase reappears softly in the centre with each count.

**A waqf for the sake of Allah** by Jordan Valley Banks for Information Technology, as sadaqa jariyah for the Ummah and for the benefit of all people. Free, no ads, open for everyone to use, share and distribute.

- Live: **https://dhikr.clusterlabs.net** (Arabic) · **https://dhikr.clusterlabs.net/en/** (English)
- Adhkar from the Qur'an, the Sunnah, salawat on the Prophet ﷺ, the Beautiful Names of Allah, morning and evening, protection, healing, relief, provision, the Ratib al-Haddad and other adhkar, plus your own custom adhkar saved on your device
- Arabic and English interface, three calm colour themes, works offline once opened
- Choices, counts and personal adhkar stay on the user's device; anonymous statistics on usage (e.g. most chosen and repeated adhkar) and app performance only; the text of personal adhkar is never sent

Designed and developed by [Cluster Labs](https://www.clusterlabs.net).

## Editing

The pages are generated. Edit `src/page.html` (layout, text, script) or `src/data.js` (the adhkar), then run:

```
pip install cairosvg pillow
python3 src/build.py
```

This writes `index.html`, `en/index.html`, the icons, `manifest.webmanifest`, `robots.txt`, `sitemap.xml` and `llms.txt`. `og.png` is the social preview image (source: `src/og.html`).
