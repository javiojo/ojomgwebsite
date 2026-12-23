#!/usr/bin/env python3
"""Update nav, footer, hreflang, widget and chrome on existing OjO pages."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ojo_chrome import AGENT, PAIRS, ROOT, SITE, counterpart, footer_html, lang_of, nav_html

EXISTING = [
    ("/", os.path.join(ROOT, "index.html")),
    ("/en/", os.path.join(ROOT, "en", "index.html")),
    ("/diseno-de-paginas-web/", os.path.join(ROOT, "diseno-de-paginas-web", "index.html")),
    ("/seo-puerto-rico/", os.path.join(ROOT, "seo-puerto-rico", "index.html")),
    ("/rotulacion-y-letreros/", os.path.join(ROOT, "rotulacion-y-letreros", "index.html")),
    ("/manejo-de-redes-sociales/", os.path.join(ROOT, "manejo-de-redes-sociales", "index.html")),
    ("/google-workspace/", os.path.join(ROOT, "google-workspace", "index.html")),
    ("/portafolio/", os.path.join(ROOT, "portafolio", "index.html")),
    ("/en/portfolio/", os.path.join(ROOT, "en", "portfolio", "index.html")),
]


def hreflang_block(path):
    es = path if lang_of(path) == "es" else counterpart(path)
    en = counterpart(path) if lang_of(path) == "es" else path
    return (
        f'  <link rel="alternate" hreflang="es" href="{SITE}{es}">\n'
        f'  <link rel="alternate" hreflang="en" href="{SITE}{en}">\n'
        f'  <link rel="alternate" hreflang="x-default" href="{SITE}{es}">\n'
    )


def patch(path, filepath):
    html = open(filepath, encoding="utf-8").read()
    lang = lang_of(path)

    if 'href="/assets/ojo-chrome.css"' not in html:
        html = html.replace("</style>\n</head>", '</style>\n  <link rel="stylesheet" href="/assets/ojo-chrome.css">\n</head>', 1)
        if 'href="/assets/ojo-chrome.css"' not in html:
            html = html.replace("</head>", '  <link rel="stylesheet" href="/assets/ojo-chrome.css">\n</head>', 1)

    # hreflang
    html = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]+">', "", html)
    html = html.replace(
        f'<link rel="canonical" href="{SITE}{path}">',
        f'<link rel="canonical" href="{SITE}{path}">\n' + hreflang_block(path).rstrip(),
        1,
    )

    html = re.sub(r'<nav class="nav-float"[\s\S]*?</nav>', nav_html(path).split("<nav", 1)[1].rsplit("</nav>", 1)[0].join(["<nav", "</nav>"]), html, count=1)
    # The above is messy; do a cleaner replace:
    html = open(filepath, encoding="utf-8").read()  # restart from original then apply sequentially
    return html  # placeholder, replaced below


def patch_file(path, filepath):
    html = open(filepath, encoding="utf-8").read()
    lang = lang_of(path)

    if 'href="/assets/ojo-chrome.css"' not in html:
        if "</style>" in html:
            html = html.replace("</style>", '</style>\n  <link rel="stylesheet" href="/assets/ojo-chrome.css">', 1)
        else:
            html = html.replace("</head>", '  <link rel="stylesheet" href="/assets/ojo-chrome.css">\n</head>', 1)

    html = re.sub(r'\n?\s*<link rel="alternate" hreflang="[^"]+" href="[^"]+">', "", html)
    canon = f'<link rel="canonical" href="{SITE}{path}">'
    if canon in html:
        html = html.replace(canon, canon + "\n" + hreflang_block(path).rstrip(), 1)
    else:
        html = html.replace("</title>", "</title>\n" + hreflang_block(path), 1)

    nav = nav_html(path)
    # nav_html includes skip link; keep existing skip if present
    nav_only = "<nav" + nav.split("<nav", 1)[1]
    html = re.sub(r'<nav class="nav-float"[\s\S]*?</nav>', nav_only.strip(), html, count=1)

    html = re.sub(r'<footer class="page-footer">[\s\S]*?</footer>', footer_html(path).strip(), html, count=1)

    widget = f'<elevenlabs-convai agent-id="{AGENT}" override-language="{lang}" disable-banner="true" data-ojo-float="1"></elevenlabs-convai>'
    if AGENT not in html:
        html = html.replace("</body>", f"  {widget}\n  <script src=\"/assets/ojo-nav.js\" defer></script>\n  <script src=\"/assets/ojo-ai-widget.js\" defer></script>\n</body>", 1)
    else:
        if "ojo-nav.js" not in html:
            html = html.replace("</body>", '  <script src="/assets/ojo-nav.js" defer></script>\n  <script src="/assets/ojo-ai-widget.js" defer></script>\n</body>', 1)

    # Home pages: stop in-page language buttons from fighting the new toggle links
    html = html.replace(
        '''    document.querySelectorAll(".lang-toggle [data-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var l = btn.getAttribute("data-lang");
        if (l !== currentLang) window.location.href = l === "en" ? "/en/" : "/";
      });
    });''',
        "    /* Language toggle uses counterpart links in the shared nav. */",
    )
    html = html.replace(
        'document.getElementById("btn-en").setAttribute("aria-pressed", lang === "en" ? "true" : "false");\n      document.getElementById("btn-es").setAttribute("aria-pressed", lang === "es" ? "true" : "false");',
        "/* language pressed state lives on the shared toggle links */",
    )

    # Point homepage AI cards at the hub
    if path == "/":
        html = html.replace('href="#contact" data-i18n="startAi"', 'href="/inteligencia-artificial/" data-i18n="startAi"')
        html = html.replace('href="/inteligencia-artificial/"', 'href="/inteligencia-artificial/"')
    if path == "/en/":
        html = html.replace('href="#contact" data-i18n="startAi"', 'href="/en/ai-automation/" data-i18n="startAi"')

    open(filepath, "w", encoding="utf-8").write(html)
    print("patched", path)


if __name__ == "__main__":
    for path, fp in EXISTING:
        patch_file(path, fp)
