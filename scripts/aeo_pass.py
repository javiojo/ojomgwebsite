#!/usr/bin/env python3
"""Re-apply the AEO pass after a rebuild: answer-first summaries, FAQ sections with FAQPage
schema, and WebPage nodes that point to the existing https://ojomg.com/#business entity.

Idempotent: a page that already contains its answer summary is left unchanged.
The generators overwrite the committed HTML, so after running scripts/build_pages.py,
scripts/build_ojo_site.py and scripts/patch_existing.py, run:  python3 scripts/aeo_pass.py
The text lives in scripts/aeo_content.py.
"""
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aeo_content import PAGES, SITE, BIZ, WEB

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LD = re.compile(r'<script type="application/ld\+json">\s*(.*?)\s*<\/script>', re.S)
CLOSE = "</" + "script>"


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in faq]}


def faq_html(p):
    es = p["lang"] == "es"
    if p["faq_style"] == "cards":
        items = "".join(f'<li class="card"><h3>{q}</h3><p>{a}</p></li>' for q, a in p["faq"])
        eyebrow = "Preguntas frecuentes" if es else "FAQ"
        return (f'    <section class="aeo-faq" id="faq" aria-labelledby="faq-h">\n      <div class="wrap">\n'
                f'        <p class="eyebrow">{eyebrow}</p>\n        <h2 class="section-title" id="faq-h">{p["faq_h"]}</h2>\n'
                f'        <ul class="grid">{items}</ul>\n      </div>\n    </section>\n')
    items = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p["faq"])
    return (f'<section class="page-section aeo-faq" id="faq" aria-labelledby="faq-h"><div class="wrap narrow"><h2 id="faq-h">{p["faq_h"]}</h2>'
            f'<div class="aia-faq">{items}</div></div></section>')


def block(obj, indent=None):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=indent) + '\n' + CLOSE


def apply(f, p):
    fp = os.path.join(ROOT, f)
    s = open(fp, encoding="utf-8").read()
    if "aeo-answer" in s:
        return False
    ans = f'<p class="aeo-answer">{p["answer"]}</p>'
    if p["place"] == "about":
        m = re.search(r'<h2 class="section-title" id="about-h"[^>]*>.*?</h2>', s, re.S)
        assert m, f
        s = s[:m.end()] + "\n          " + ans + s[m.end():]
    else:
        h1 = s.find("<h1")
        m = re.compile(r'<p class="svc-lead">.*?</p>', re.S).search(s, h1)
        assert m, f
        s = s[:m.end()] + ans + s[m.end():]
    if "faq" in p and "FAQPage" not in s:
        if f in ("index.html", "en/index.html"):
            anchor = '<section class="contact" id="contact"'
        elif f in ("industrias/index.html", "en/industries/index.html"):
            anchor = '<section class="page-section" id="get-started">'
        else:
            anchor = '<section class="page-section contact" id="contacto">'
        i = s.find(anchor)
        assert i > 0, (f, anchor)
        s = s[:i] + faq_html(p) + s[i:]
    lang = "es-PR" if p["lang"] == "es" else "en"
    url = SITE + p["path"]
    add = ""
    if f in ("index.html", "en/index.html"):
        b = list(LD.finditer(s))[0]
        d = json.loads(b.group(1))
        ids = [x.get("@id") for x in d["@graph"]]
        assert BIZ in ids and WEB in ids
        if not any(x.get("@type") == "WebPage" for x in d["@graph"]):
            d["@graph"].append({"@type": "WebPage", "@id": url + "#webpage", "url": url, "inLanguage": lang,
                                "isPartOf": {"@id": WEB}, "about": {"@id": BIZ}})
        s = s[:b.start()] + block(d, 1) + s[b.end():]
    elif "#webpage" not in s:
        wp = {"@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage", "url": url,
              "inLanguage": lang, "isPartOf": {"@id": WEB}, "about": {"@id": BIZ}}
        add += block(wp) + "\n"
    if "faq" in p and "FAQPage" not in s:
        add += block(faq_ld(p["faq"])) + "\n"
    if add:
        i = s.find("</head>")
        s = s[:i] + add + s[i:]
    open(fp, "w", encoding="utf-8").write(s)
    return True


def main():
    for f, p in PAGES.items():
        print("aeo" if apply(f, p) else "unchanged", f)


if __name__ == "__main__":
    main()
