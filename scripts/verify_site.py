#!/usr/bin/env python3
"""Verify OjO site: brand separation, AI wording, widget, hreflang and internal links."""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENT = "agent_2201magfmfhmem0vd2ae8s1x72q0"
errors = []


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.hreflangs = {}
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])
        if tag == "a" and "href" in d:
            self.hrefs.append(d["href"])
        if tag == "link" and d.get("rel") == "alternate" and "hreflang" in d:
            self.hreflangs[d["hreflang"]] = d.get("href", "")
        if tag == "link" and d.get("rel") == "canonical":
            self.canonical = d.get("href", "")


def html_files():
    out = []
    for dp, dns, fns in os.walk(ROOT):
        if "/.git" in dp or dp.endswith(".git"):
            continue
        for f in fns:
            if f.endswith(".html"):
                out.append(os.path.join(dp, f))
    return sorted(out)


def url_to_file(path):
    path = unquote(path.split("#")[0].split("?")[0])
    if path in ("", "/"):
        return os.path.join(ROOT, "index.html")
    rel = path.lstrip("/")
    if rel.endswith("/"):
        return os.path.join(ROOT, rel, "index.html")
    candidate = os.path.join(ROOT, rel)
    if os.path.isdir(candidate):
        return os.path.join(candidate, "index.html")
    return candidate


def scan_text_files():
    for dp, dns, fns in os.walk(ROOT):
        if "/.git" in dp or dp.endswith(".git"):
            continue
        for f in fns:
            fp = os.path.join(dp, f)
            if f.endswith((".png", ".jpg", ".webp", ".ico", ".woff2", ".gif")):
                continue
            try:
                text = open(fp, encoding="utf-8").read()
            except Exception:
                continue
            banned = "axi" + "om"
            if re.search(banned, text, re.I):
                errors.append(f"banned brand mention in {os.path.relpath(fp, ROOT)}")
            if f.endswith((".html", ".js", ".css", ".xml", ".txt")):
                # standalone Spanish IA, not inside other tokens
                if re.search(r"(?<![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])IA(?![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])", text):
                    # allow nothing
                    errors.append(f"standalone IA in {os.path.relpath(fp, ROOT)}")
            rel = os.path.relpath(fp, ROOT)
            if rel != os.path.join("scripts", "verify_site.py") and f.endswith((".html", ".py", ".xml", ".js")):
                mainland = re.search(
                    r"\b(chimney|chimenea|chimeneas|gutter|gutters|siding|furnace|furnaces|"
                    r"calefacción|calefaccion|heating|snow|nieve|winterize|basement|sótano|sotano|"
                    r"fireplace|fireplaces|boiler|boilers|freeze|freezes|frozen)\b|"
                    r"ice dam",
                    text,
                    re.I,
                )
                if mainland:
                    errors.append(
                        f"mainland/cold-weather term '{mainland.group(0)}' in {rel}"
                    )


def main():
    scan_text_files()
    pages = html_files()
    if len(pages) < 50:
        errors.append(f"expected many HTML pages, found {len(pages)}")
    parsed = {}
    for fp in pages:
        html = open(fp, encoding="utf-8").read()
        rel = os.path.relpath(fp, ROOT)
        if AGENT not in html:
            errors.append(f"{rel}: missing floating widget agent id")
        if "ojo-ai-widget.js" not in html:
            errors.append(f"{rel}: missing ojo-ai-widget.js")
        if "<elevenlabs-convai" in html and 'disable-banner="true"' not in html:
            errors.append(f"{rel}: floating widget missing disable-banner")
        if 'hreflang="es"' not in html or 'hreflang="en"' not in html or 'hreflang="x-default"' not in html:
            errors.append(f"{rel}: missing hreflang")
        if 'rel="canonical"' not in html:
            errors.append(f"{rel}: missing canonical")
        p = LinkParser()
        p.feed(html)
        parsed[fp] = p
        path = "/" if rel == "index.html" else "/" + os.path.dirname(rel).replace("\\", "/") + "/"
        if path == "//":
            path = "/"
        for href in p.hrefs:
            if href.startswith(("mailto:", "tel:", "https://", "http://", "#")):
                if href.startswith("#") and href[1:] and href[1:] not in p.ids and href not in ("#contenido", "#services", "#contact", "#about", "#top"):
                    # hash on same page
                    if href[1:] not in p.ids:
                        errors.append(f"{rel}: missing id for {href}")
                continue
            if href.startswith("/"):
                target = url_to_file(href)
                hash_id = href.split("#")[1] if "#" in href else ""
                if not os.path.exists(target):
                    errors.append(f"{rel}: broken link {href}")
                elif hash_id:
                    thtml = open(target, encoding="utf-8").read()
                    if f'id="{hash_id}"' not in thtml:
                        errors.append(f"{rel}: missing target id {href}")
        # counterpart files exist
        es = p.hreflangs.get("es", "")
        en = p.hreflangs.get("en", "")
        xd = p.hreflangs.get("x-default", "")
        if es and not os.path.exists(url_to_file(urlparse(es).path)):
            errors.append(f"{rel}: hreflang es target missing {es}")
        if en and not os.path.exists(url_to_file(urlparse(en).path)):
            errors.append(f"{rel}: hreflang en target missing {en}")
        if xd and urlparse(xd).path != urlparse(es).path:
            errors.append(f"{rel}: x-default should point to Spanish URL")

    chrome = open(os.path.join(ROOT, "assets", "ojo-chrome.css"), encoding="utf-8").read()
    if "5.75rem" in chrome:
        errors.append("footer CSS still has extra widget padding-bottom")
    if "max-width: 46rem" in chrome:
        errors.append("footer-area still constrained to 46rem")
    widget_js = open(os.path.join(ROOT, "assets", "ojo-ai-widget.js"), encoding="utf-8").read()
    if 'disable-banner' not in widget_js:
        errors.append("ojo-ai-widget.js missing disable-banner")
    if "Powered by OjO Marketing Group" not in widget_js:
        errors.append("ojo-ai-widget.js missing OjO attribution text")
    if 'https://ojomg.com/' not in widget_js:
        errors.append("ojo-ai-widget.js missing OjO attribution link")
    if "data-ojo-powered" not in widget_js:
        errors.append("ojo-ai-widget.js missing OjO attribution badge")
    tools_js = open(os.path.join(ROOT, "assets", "ojo-ai-tools.js"), encoding="utf-8").read()
    if 'disable-banner' not in tools_js:
        errors.append("ojo-ai-tools.js demo widgets missing disable-banner")

    sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    if ("axi" + "om") in sitemap.lower():
        errors.append("sitemap mentions a banned brand")
    locs = re.findall(r"<loc>(.*?)</loc>", sitemap)
    if len(locs) < 50:
        errors.append(f"sitemap has only {len(locs)} urls")
    for loc in locs:
        path = urlparse(loc).path
        if not os.path.exists(url_to_file(path)):
            errors.append(f"sitemap url missing file: {loc}")
        if 'hreflang="es"' not in sitemap:
            errors.append("sitemap missing hreflang")

    print(f"checked {len(pages)} HTML pages, {len(locs)} sitemap urls")
    if errors:
        print("FAILURES:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
