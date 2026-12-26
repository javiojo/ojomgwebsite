#!/usr/bin/env python3
"""Shared chrome, SEO helpers and URL maps for OjO Marketing Group pages."""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ojomg.com"
LASTMOD = "2026-12-23"
FORM = "https://formsubmit.co/ajax/7cbbb606fe5fa0373ffbc75c86ce14c3"
AGENT = "agent_2201magfmfhmem0vd2ae8s1x72q0"
e = html.escape

CITIES = ["San Juan", "Bayamón", "Guaynabo", "Carolina", "Caguas", "Ponce", "Mayagüez"]
AREA = [{"@type": "AdministrativeArea", "name": "Puerto Rico"}] + [{"@type": "City", "name": c} for c in CITIES]
BUSINESS = {
    "@type": "ProfessionalService",
    "@id": SITE + "/#business",
    "name": "OjO Marketing Group",
    "legalName": "OjO Marketing Group, Inc.",
    "url": SITE + "/",
    "telephone": "+1-787-448-9030",
    "email": "info@ojomg.com",
    "foundingDate": "2000",
    "address": {"@type": "PostalAddress", "addressLocality": "San Juan", "addressRegion": "PR", "addressCountry": "US"},
    "areaServed": AREA,
}

# Spanish path -> English path
PAIRS = {
    "/": "/en/",
    "/portafolio/": "/en/portfolio/",
    "/inteligencia-artificial/": "/en/ai-automation/",
    "/inteligencia-artificial/ai-receptionist/": "/en/ai-automation/ai-receptionist/",
    "/inteligencia-artificial/ai-voice-agents/": "/en/ai-automation/ai-voice-agents/",
    "/inteligencia-artificial/ai-website-assistants/": "/en/ai-automation/ai-website-assistants/",
    "/inteligencia-artificial/ai-sales-automation/": "/en/ai-automation/ai-sales-automation/",
    "/inteligencia-artificial/workflow-automation/": "/en/ai-automation/workflow-automation/",
    "/inteligencia-artificial/ai-marketing-automation/": "/en/ai-automation/ai-marketing-automation/",
    "/inteligencia-artificial/ai-business-intelligence/": "/en/ai-automation/ai-business-intelligence/",
    "/inteligencia-artificial/ai-consulting-integration/": "/en/ai-automation/ai-consulting-integration/",
    "/industrias/": "/en/industries/",
    "/industrias/concesionarios-de-autos/": "/en/industries/auto-dealers/",
    "/industrias/plomeria/": "/en/industries/plumbing/",
    "/industrias/aire-acondicionado/": "/en/industries/air-conditioning/",
    "/industrias/tratamiento-de-agua/": "/en/industries/water-treatment/",
    "/industrias/electricistas/": "/en/industries/electrical/",
    "/industrias/soldadura/": "/en/industries/welding/",
    "/industrias/jardineria-y-paisajismo/": "/en/industries/landscaping/",
    "/industrias/techos-y-roofing/": "/en/industries/roofing/",
    "/industrias/puertas-de-garaje/": "/en/industries/garage-doors/",
    "/industrias/servicio-de-piscinas/": "/en/industries/pool-service/",
    "/industrias/control-de-plagas/": "/en/industries/pest-control/",
    "/industrias/pintura/": "/en/industries/painting/",
    "/industrias/remodelacion/": "/en/industries/remodeling/",
    "/industrias/reparacion-de-enseres/": "/en/industries/appliance-repair/",
    "/industrias/cerrajeria/": "/en/industries/locksmith/",
    "/industrias/handyman/": "/en/industries/handyman/",
    "/industrias/alarmas-y-seguridad/": "/en/industries/alarm-security/",
    "/industrias/pozos-septicos-e-irrigacion/": "/en/industries/septic-irrigation/",
    "/industrias/servicios-legales/": "/en/industries/legal-services/",
    "/industrias/finanzas-y-seguros/": "/en/industries/financial-insurance/",
    "/industrias/bienes-raices/": "/en/industries/real-estate/",
    "/industrias/odontologia-y-ortodoncia/": "/en/industries/dental/",
    "/industrias/clinicas-medicas/": "/en/industries/medical-clinics/",
    "/industrias/estetica-y-bienestar/": "/en/industries/aesthetics-wellness/",
    "/industrias/talleres-y-detailing/": "/en/industries/auto-repair-detailing/",
    "/industrias/mudanzas-y-gruas/": "/en/industries/moving-towing/",
    "/industrias/limpieza-e-interiores/": "/en/industries/cleaning-interior/",
    "/industrias/restaurantes-y-hospitalidad/": "/en/industries/food-beverage/",
    "/industrias/eventos-y-entretenimiento/": "/en/industries/events-entertainment/",
    "/recursos-ai/": "/en/ai-resources/",
    "/recursos-ai/guia-automatizacion-ai-pequenos-negocios/": "/en/ai-resources/small-business-ai-automation-guide/",
    "/recursos-ai/guia-ai-receptionist/": "/en/ai-resources/ai-receptionist-guide/",
    "/recursos-ai/como-estimar-el-roi-de-ai/": "/en/ai-resources/how-to-estimate-ai-roi/",
    "/recursos-ai/preparar-su-equipo-para-ai/": "/en/ai-resources/preparing-your-team-for-ai/",
    "/recursos-ai/ai-agents-vs-chatbots/": "/en/ai-resources/ai-agents-vs-chatbots/",
    "/privacidad/": "/en/privacy/",
    "/diseno-de-paginas-web/": "/en/web-design/",
    "/seo-puerto-rico/": "/en/seo/",
    "/aeo-puerto-rico/": "/en/aeo/",
    "/rotulacion-y-letreros/": "/en/printing-and-signs/",
    "/manejo-de-redes-sociales/": "/en/social-media/",
    "/google-workspace/": "/en/google-workspace/",
}
EN_TO_ES = {v: k for k, v in PAIRS.items()}

AI_SOLUTIONS = [
    ("ai-receptionist", "AI Receptionist", "AI Receptionist"),
    ("ai-voice-agents", "AI Voice Agents", "AI Voice Agents"),
    ("ai-website-assistants", "AI Website Assistants", "AI Website Assistants"),
    ("ai-sales-automation", "AI Sales Automation", "AI Sales Automation"),
    ("workflow-automation", "Workflow Automation", "Workflow Automation"),
    ("ai-marketing-automation", "AI Marketing Automation", "AI Marketing Automation"),
    ("ai-business-intelligence", "AI Business Intelligence", "AI Business Intelligence"),
    ("ai-consulting-integration", "AI Consulting e Integration", "AI Consulting & Integration"),
]


def counterpart(path):
    if path in PAIRS:
        return PAIRS[path]
    if path in EN_TO_ES:
        return EN_TO_ES[path]
    return "/en/" if not path.startswith("/en/") else "/"


def lang_of(path):
    return "en" if path.startswith("/en/") else "es"


def nav_html(path):
    lang = lang_of(path)
    es = lang == "es"
    home = "/" if es else "/en/"
    ai = "/inteligencia-artificial/" if es else "/en/ai-automation/"
    services_href = "/#services" if es else "/en/#services"
    industries = "/industrias/" if es else "/en/industries/"
    resources = "/recursos-ai/" if es else "/en/ai-resources/"
    portfolio = "/portafolio/" if es else "/en/portfolio/"
    contact = "/#contact" if es else "/en/#contact"
    other = counterpart(path)
    current_ai = path.startswith("/inteligencia-artificial/") or path.startswith("/en/ai-automation/")
    current_svc = path in (
        "/diseno-de-paginas-web/", "/seo-puerto-rico/", "/aeo-puerto-rico/", "/rotulacion-y-letreros/",
        "/manejo-de-redes-sociales/", "/google-workspace/",
        "/en/web-design/", "/en/seo/", "/en/aeo/", "/en/printing-and-signs/",
        "/en/social-media/", "/en/google-workspace/",
    )
    ai_items = [("/inteligencia-artificial/" if es else "/en/ai-automation/", "Resumen" if es else "Overview")]
    for slug, es_name, en_name in AI_SOLUTIONS:
        href = f"/inteligencia-artificial/{slug}/" if es else f"/en/ai-automation/{slug}/"
        ai_items.append((href, es_name if es else en_name))
    svc_items = [
        ("/diseno-de-paginas-web/" if es else "/en/web-design/", "Diseño de páginas web" if es else "Web Design"),
        ("/seo-puerto-rico/" if es else "/en/seo/", "SEO" if es else "SEO"),
        ("/aeo-puerto-rico/" if es else "/en/aeo/", "AEO" if es else "AEO"),
        ("/manejo-de-redes-sociales/" if es else "/en/social-media/", "Social Media" if es else "Social Media"),
        ("/rotulacion-y-letreros/" if es else "/en/printing-and-signs/", "Impresos y rotulación" if es else "Printing & Signs"),
        ("/google-workspace/" if es else "/en/google-workspace/", "Google Workspace",),
    ]
    def item(href, label):
        cur = ' aria-current="page"' if href == path else ""
        return f'<li><a href="{href}"{cur}>{e(label)}</a></li>'
    ai_menu = "\n        ".join(item(h, n) for h, n in ai_items)
    svc_menu = "\n        ".join(item(h, n[0] if isinstance(n, tuple) else n) for h, n in [(a, b) for a, b in svc_items])
    # fix svc_items - google workspace tuple has 2 items
    svc_menu = "\n        ".join(
        item(h, lab if isinstance(lab, str) else lab[0]) for h, lab in svc_items
    )
    es_href = path if es else counterpart(path)
    en_href = counterpart(path) if es else path
    es_on = '<span class="on" aria-current="true">ES</span>' if es else f'<a href="{es_href}" hreflang="es" lang="es">ES</a>'
    en_on = '<span class="on" aria-current="true">EN</span>' if not es else f'<a href="{en_href}" hreflang="en" lang="en">EN</a>'
    if es:
        lang_toggle = f'{en_on}\n      {es_on}'
    else:
        lang_toggle = f'{en_on}\n      {es_on}'
    return f'''  <a class="skip" href="#contenido">{"Saltar al contenido" if es else "Skip to content"}</a>
  <nav class="nav-float" aria-label="{"Principal" if es else "Main"}">
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-menu" aria-label="{"Abrir menú" if es else "Open menu"}">{"Menú" if es else "Menu"}</button>
    <div class="nav-menu" id="nav-menu">
    <a href="{home}"{" aria-current=\"page\"" if path in ("/", "/en/") else ""}>{"Inicio" if es else "Home"}</a>
    <div class="nav-drop{" is-current" if current_ai else ""}">
      <a class="nav-drop-link" href="{ai}"{" aria-current=\"page\"" if path == ai else ""}>{"AI y Automatización" if es else "AI &amp; Automation"}</a>
      <button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="nav-ai" aria-label="{"Menú de AI y Automatización" if es else "AI and Automation menu"}"><span class="nav-drop-caret" aria-hidden="true"></span></button>
      <ul class="nav-drop-menu" id="nav-ai">
        {ai_menu}
      </ul>
    </div>
    <div class="nav-drop{" is-current" if current_svc else ""}">
      <a class="nav-drop-link" href="{services_href}">{"Servicios" if es else "Services"}</a>
      <button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="nav-services" aria-label="{"Menú de Servicios" if es else "Services menu"}"><span class="nav-drop-caret" aria-hidden="true"></span></button>
      <ul class="nav-drop-menu" id="nav-services">
        {svc_menu}
      </ul>
    </div>
    <a href="{industries}"{" aria-current=\"page\"" if path == industries else ""}>{"Industrias" if es else "Industries"}</a>
    <a href="{resources}"{" aria-current=\"page\"" if path == resources else ""}>{"Recursos AI" if es else "AI Resources"}</a>
    <a href="{portfolio}"{" aria-current=\"page\"" if path == portfolio else ""}>{"Portafolio" if es else "Portfolio"}</a>
    <a href="{contact}">{"Contacto" if es else "Contact"}</a>
    <div class="lang-toggle" role="group" aria-label="{"Idioma" if es else "Language"}">
      {lang_toggle}
    </div>
    </div>
  </nav>
'''


def footer_html(path):
    es = lang_of(path) == "es"
    ai = "/inteligencia-artificial/" if es else "/en/ai-automation/"
    industries = "/industrias/" if es else "/en/industries/"
    resources = "/recursos-ai/" if es else "/en/ai-resources/"
    portfolio = "/portafolio/" if es else "/en/portfolio/"
    privacy = "/privacidad/" if es else "/en/privacy/"
    assess = ai + "#assessment"
    if es:
        return f'''  <footer class="page-footer">
    <p class="footer-links"><a href="{ai}">AI y Automatización</a> · <a href="{industries}">Industrias</a> · <a href="{resources}">Recursos AI</a> · <a href="{portfolio}">Portafolio</a> · <a href="{assess}">Evaluación de AI gratis</a> · <a href="{privacy}">Privacidad</a></p>
    <p>&copy; 2026 OjO Marketing Group, Inc. · San Juan, Puerto Rico · <a href="mailto:info@ojomg.com">info@ojomg.com</a> · <a href="tel:+17874489030">787-448-9030</a></p>
    <p class="footer-area">Servimos a negocios en todo Puerto Rico: San Juan, Bayamón, Guaynabo, Carolina, Caguas, Ponce, Mayagüez y el resto de la isla, en persona, por teléfono o videollamada.</p>
  </footer>
'''
    return f'''  <footer class="page-footer">
    <p class="footer-links"><a href="{ai}">AI &amp; Automation</a> · <a href="{industries}">Industries</a> · <a href="{resources}">AI Resources</a> · <a href="{portfolio}">Portfolio</a> · <a href="{assess}">Free AI Assessment</a> · <a href="{privacy}">Privacy</a></p>
    <p>&copy; 2026 OjO Marketing Group, Inc. · San Juan, Puerto Rico · <a href="mailto:info@ojomg.com">info@ojomg.com</a> · <a href="tel:+17874489030">787-448-9030</a></p>
    <p class="footer-area">We serve businesses across Puerto Rico: San Juan, Bayamón, Guaynabo, Carolina, Caguas, Ponce, Mayagüez and the rest of the island, in person, by phone or video call.</p>
  </footer>
'''


def scripts_html(extra=""):
    return f'''  <elevenlabs-convai agent-id="{AGENT}" override-language="{{lang}}" data-ojo-float="1" disable-banner="true"></elevenlabs-convai>
  <script src="/assets/ojo-nav.js" defer></script>
  <script src="/assets/ojo-ai-widget.js" defer></script>
{extra}</body>
</html>
'''


def head_html(title, desc, path, extra_ld=None, og_type="website"):
    lang = lang_of(path)
    es_path = path if lang == "es" else counterpart(path)
    en_path = counterpart(path) if lang == "es" else path
    url = SITE + path
    locale = "es_PR" if lang == "es" else "en_US"
    alt_locale = "en_US" if lang == "es" else "es_PR"
    ld = extra_ld or {"@context": "https://schema.org", "@graph": [BUSINESS]}
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#0A0A12">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="es" href="{SITE}{es_path}">
  <link rel="alternate" hreflang="en" href="{SITE}{en_path}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{es_path}">
  <link rel="icon" type="image/png" href="/assets/favicon.png?v=2">
  <link rel="apple-touch-icon" href="/assets/favicon.png?v=2">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="OjO Marketing Group">
  <meta property="og:locale" content="{locale}">
  <meta property="og:locale:alternate" content="{alt_locale}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="OjO Marketing Group, estudio de Digital Marketing en Puerto Rico">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
  <link rel="preload" href="/assets/fonts/nunito-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/bangers-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/permanent-marker-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/ojo-pages.css">
  <link rel="stylesheet" href="/assets/ojo-chrome.css">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
  </script>
</head>
<body>
'''


def write_page(path, html_text):
    rel = path.strip("/")
    dest_dir = os.path.join(ROOT, rel) if rel else ROOT
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "index.html") if rel else os.path.join(ROOT, "index.html")
    # path "/" is homepage; generated pages always live in folders except we never overwrite homepage here
    if path == "/":
        dest = os.path.join(ROOT, "index.html")
    open(dest, "w", encoding="utf-8").write(html_text)
    return dest


def crumbs(path, items):
    es = lang_of(path) == "es"
    parts = []
    for i, (href, label) in enumerate(items):
        if i:
            parts.append(" / ")
        if href:
            parts.append(f'<a href="{href}">{e(label)}</a>')
        else:
            parts.append(e(label))
    return '<p class="crumbs">' + "".join(parts) + "</p>"


def page_shell(path, title, desc, body, extra_ld=None, extra_scripts="", og_type="website"):
    lang = lang_of(path)
    html_text = (
        head_html(title, desc, path, extra_ld, og_type)
        + nav_html(path)
        + body
        + footer_html(path)
        + scripts_html(extra_scripts).replace("{lang}", lang)
    )
    return html_text
