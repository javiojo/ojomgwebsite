#!/usr/bin/env python3
"""Build the Spanish service pages and the English home page (/en/) from index.html.

index.html stays the source of truth for the design (CSS) and the ES/EN copy.
Re-run after design changes to index.html:  python3 scripts/build_pages.py
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ojomg.com"
LASTMOD = "2026-11-30"
src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
CSS = re.search(r"<style>(.*?)</style>", src, re.S).group(1)

BUSINESS = {
    "@type": "ProfessionalService", "@id": SITE + "/#business", "name": "OjO Marketing Group",
    "url": SITE + "/", "telephone": "+1-787-448-9030", "email": "info@ojomg.com",
    "address": {"@type": "PostalAddress", "addressLocality": "San Juan", "addressRegion": "PR", "addressCountry": "US"},
}
CITIES = ["San Juan", "Bayamón", "Guaynabo", "Carolina", "Caguas", "Ponce", "Mayagüez"]
AREA = [{"@type": "AdministrativeArea", "name": "Puerto Rico"}] + [{"@type": "City", "name": c} for c in CITIES]

SERVICES = [
  {
    "slug": "diseno-de-paginas-web", "short": "Diseño de páginas web",
    "title": "Diseño de Páginas Web en Puerto Rico | OjO Marketing Group",
    "desc": "Diseño de páginas web en Puerto Rico: sitios rápidos, bilingües y pensados para el celular, con SEO desde el primer día. Agencia en mercadeo desde el 2000. 787-448-9030.",
    "h1": "Diseño de páginas web en Puerto Rico",
    "lead": "Creamos páginas web rápidas, claras y pensadas para el celular, para que los clientes que lo buscan en Google lo encuentren, confíen en usted y lo llamen.",
    "body": [
      "Una página web hoy es su vendedor 24/7. En OjO Marketing Group diseñamos sitios para negocios en todo Puerto Rico, de San Juan a Mayagüez, en español, en inglés o en ambos idiomas.",
      "Cada proyecto empieza por entender su negocio y a sus clientes. Luego diseñamos, escribimos el contenido con las palabras que la gente realmente busca, y lo dejamos optimizado para Google, con velocidad, estructura y datos del negocio bien configurados.",
    ],
    "includes": ["Diseño a la medida, pensado primero para el celular", "Sitios en español, inglés o bilingües", "SEO básico incluido: títulos, descripciones y datos estructurados", "Formulario de contacto, botón de llamada y enlace a WhatsApp", "Dominio, hosting con SSL y correo profesional", "Mantenimiento y cambios cuando los necesite"],
    "why": [("Desde el 2000", "Más de dos décadas creando páginas web y mercadeo para negocios."), ("Todo en un solo lugar", "Página, dominio, hosting, correo de Google Workspace, impresos y anuncios con un mismo equipo."), ("Hecho para Google", "Cada página sale con velocidad, estructura y SEO local para Puerto Rico.")],
    "faq": [("¿Cuánto cuesta una página web en Puerto Rico?", "Depende del número de páginas, los idiomas y las funciones (tienda, citas, formularios). Le damos un estimado claro y sin compromiso después de una llamada corta."),
            ("¿Cuánto tiempo toma hacer la página?", "Una página sencilla puede estar lista en pocas semanas desde que tenemos su contenido (textos, logo y fotos). Le damos una fecha estimada al comenzar."),
            ("¿La página va a funcionar bien en el celular?", "Sí. Diseñamos primero para el celular, porque es donde la mayoría de sus clientes la va a ver."),
            ("¿Pueden hacer la página en inglés también?", "Sí. Somos un equipo bilingüe y podemos hacer su página en español, en inglés o en ambos idiomas.")],
  },
  {
    "slug": "seo-puerto-rico", "short": "SEO (posicionamiento en Google)",
    "title": "SEO en Puerto Rico: Posicionamiento en Google | OjO Marketing Group",
    "desc": "SEO en Puerto Rico para que sus clientes lo encuentren en Google y Google Maps: SEO local, técnico y de contenido, con reportes claros. Llame al 787-448-9030.",
    "h1": "SEO en Puerto Rico: aparezca en Google",
    "lead": "Posicionamiento en Google para negocios en Puerto Rico: más visitas de personas que ya están buscando lo que usted ofrece.",
    "body": [
      "Cuando alguien busca su servicio en Google, en San Juan, Bayamón, Caguas o Ponce, los primeros resultados se llevan la mayoría de las llamadas. El SEO es el trabajo de ganarse ese lugar sin pagar por cada clic.",
      "Trabajamos tres frentes: la parte técnica de su página (velocidad, indexación, datos estructurados), el contenido (páginas que contestan lo que sus clientes buscan, en el español de Puerto Rico) y las señales locales (Perfil de Negocio de Google, reseñas y directorios).",
    ],
    "includes": ["Auditoría SEO con datos reales de Google PageSpeed y Search Console", "Investigación de palabras clave en español e inglés para Puerto Rico", "Optimización de títulos, descripciones, encabezados y datos estructurados", "SEO local: Perfil de Negocio de Google, reseñas y directorios", "Contenido nuevo para los servicios que más le interesan", "Reporte mensual claro: qué se hizo y qué cambió"],
    "why": [("Honestos con los números", "Le mostramos datos reales de Google, sin promesas de \"primer lugar garantizado\"."), ("Conocemos el mercado", "Más de 20 años haciendo mercadeo para negocios en Puerto Rico."), ("SEO + página + anuncios", "Si hace falta arreglar la página o apoyar con Google Ads, lo hacemos nosotros mismos.")],
    "faq": [("¿Cuánto tiempo toma ver resultados con SEO?", "Normalmente se empiezan a ver cambios en dos a tres meses, y los resultados fuertes en seis meses o más, según la competencia de su industria."),
            ("¿Garantizan el primer lugar en Google?", "No. Nadie puede garantizarlo honestamente. Sí le garantizamos trabajo transparente y reportes con datos reales de Google."),
            ("¿Qué es el SEO local?", "Es optimizar su negocio para búsquedas con ubicación, como \"cerca de mí\" o \"en Bayamón\", incluyendo su Perfil de Negocio de Google y Google Maps."),
            ("¿Necesito una página nueva para hacer SEO?", "No siempre. Primero auditamos su página actual y le decimos qué se puede mejorar y qué conviene rehacer.")],
  },
  {
    "slug": "rotulacion-y-letreros", "short": "Impresos, rotulación y letreros",
    "title": "Rotulación, Letreros e Impresos en Puerto Rico | OjO Marketing Group",
    "desc": "Rotulación de vehículos, letreros para negocios, banners, magnéticos, tarjetas de presentación e impresos en Puerto Rico. Diseño incluido. Llame al 787-448-9030.",
    "h1": "Rotulación, letreros e impresos en Puerto Rico",
    "lead": "Llevamos su marca fuera de la pantalla: rotulación de vehículos, letreros para su negocio, banners y todos los impresos que necesita, con diseño incluido.",
    "body": [
      "Su marca tiene que verse igual de bien en la calle que en Internet. Diseñamos y producimos rotulación y materiales impresos para negocios en todo Puerto Rico, con el mismo estilo de su página web y sus redes.",
      "Desde una caja de tarjetas de presentación hasta la rotulación de su flota o el letrero de su local, nos encargamos del diseño, los materiales y la producción.",
    ],
    "includes": ["Rotulación de vehículos y magnéticos para autos", "Letreros para negocios, canvas y toldos", "Banners, mesh, yard signs y posters", "Tarjetas de presentación, postales, volantes y brochures", "Diseño gráfico y logos", "Bordados en camisas, gorras y uniformes"],
    "why": [("Diseño incluido", "Nuestro equipo diseña cada pieza para que su marca se vea consistente."), ("Un solo proveedor", "Impresos, letreros, página web y redes con el mismo equipo."), ("Experiencia", "Más de dos décadas produciendo impresos y rótulos para negocios.")],
    "faq": [("¿Hacen rotulación de vehículos en Puerto Rico?", "Sí. Diseñamos y producimos rotulación y magnéticos para autos, guaguas y flotas comerciales."),
            ("¿Pueden diseñar el arte si no tengo logo?", "Sí. Diseñamos su logo y el arte de cada pieza antes de producirla."),
            ("¿Qué tipos de letreros hacen?", "Letreros para negocios, banners, mesh, yard signs, posters, canvas y toldos, según el lugar y el uso."),
            ("¿Cómo pido una cotización?", "Llámenos al 787-448-9030 o escríbanos con las medidas y la cantidad que necesita, y le enviamos un estimado.")],
  },
  {
    "slug": "manejo-de-redes-sociales", "short": "Manejo de redes sociales",
    "title": "Manejo de Redes Sociales en Puerto Rico | OjO Marketing Group",
    "desc": "Manejo de redes sociales para negocios en Puerto Rico: estrategia, contenido, diseño, video y anuncios en Facebook, Instagram y más. Llame al 787-448-9030.",
    "h1": "Manejo de redes sociales en Puerto Rico",
    "lead": "Contenido constante y fiel a su marca en Facebook, Instagram y las redes donde están sus clientes, para que su negocio se mantenga presente.",
    "body": [
      "Publicar de vez en cuando no basta. Planificamos, diseñamos y publicamos contenido para su negocio con un calendario claro, en el tono de su marca y con el español que conecta con su público en Puerto Rico.",
      "Combinamos el contenido orgánico con anuncios bien dirigidos y medimos qué funciona, para que cada mes sus redes trabajen mejor.",
    ],
    "includes": ["Estrategia y calendario de contenido mensual", "Diseño de publicaciones, reels y videos cortos", "Redacción en español e inglés", "Anuncios en redes sociales con presupuesto controlado", "Respuesta a comentarios y mensajes (opcional)", "Reporte mensual de resultados"],
    "why": [("Marca consistente", "El mismo equipo que hace su página e impresos maneja sus redes."), ("Producción de video", "Reels y videos promocionales hechos por nuestro equipo."), ("AI que ahorra tiempo", "Usamos herramientas de inteligencia artificial para producir más, sin perder su voz.")],
    "faq": [("¿En qué redes sociales trabajan?", "Principalmente Facebook e Instagram, y también LinkedIn, TikTok y YouTube según su tipo de negocio."),
            ("¿Cuántas publicaciones incluye el manejo?", "Depende del plan. Definimos la frecuencia según sus metas y presupuesto."),
            ("¿El presupuesto de anuncios está incluido?", "No. La inversión en anuncios se paga directamente a cada plataforma; nosotros manejamos las campañas."),
            ("¿Pueden crear el contenido en inglés?", "Sí. Somos bilingües y podemos publicar en español, inglés o ambos.")],
  },
  {
    "slug": "google-workspace", "short": "Correo de Google Workspace",
    "title": "Google Workspace en Puerto Rico: Revendedor Autorizado | OjO Marketing Group",
    "desc": "Correo profesional con Google Workspace en Puerto Rico. Revendedor autorizado: configuración, migración de correo y soporte local en español. 787-448-9030.",
    "h1": "Google Workspace en Puerto Rico: correo profesional",
    "lead": "Correo profesional en su propio dominio (usted@sunegocio.com) con Gmail, Drive, Meet y Calendar. Somos revendedor autorizado de Google Workspace.",
    "body": [
      "Un correo con su dominio da confianza desde el primer mensaje. Como revendedores autorizados de Google Workspace, configuramos todo por usted: dominio, cuentas, registros DNS y la app de Gmail en sus celulares.",
      "Si ya tiene correo en otro proveedor, le ayudamos a migrar sus mensajes y contactos sin perder información, y le damos soporte local en español cuando lo necesite.",
    ],
    "includes": ["Cuentas de correo con su propio dominio", "Configuración de dominio y registros DNS (MX, SPF, DKIM)", "Migración de correo desde otro proveedor", "Gmail, Drive, Meet, Calendar y Docs para su equipo", "Configuración en celulares y computadoras", "Soporte en español"],
    "why": [("Revendedor autorizado", "Trabajamos directamente con Google Workspace."), ("Soporte local", "Le atendemos en español, por teléfono o videollamada."), ("Dominio y página web", "También manejamos su dominio y su página web.")],
    "faq": [("¿Qué incluye Google Workspace?", "Correo Gmail con su dominio, almacenamiento en Drive, videollamadas con Meet, Calendar, Docs, Sheets y más, según el plan."),
            ("¿Puedo mantener mi dominio actual?", "Sí. Configuramos Google Workspace con el dominio que ya tiene."),
            ("¿Se pierden mis correos al cambiar?", "No. Migramos sus mensajes y contactos desde su proveedor actual."),
            ("¿Cuánto cuesta Google Workspace?", "El precio depende del plan y del número de usuarios. Llámenos y le recomendamos el plan adecuado.")],
  },
  {
    "slug": "inteligencia-artificial", "short": "Inteligencia artificial y automatización",
    "title": "Inteligencia Artificial y Automatización para Negocios en Puerto Rico | OjO",
    "desc": "Inteligencia artificial y automatización para negocios en Puerto Rico: agentes de AI, automatización de procesos, CRM y email. Le ayudamos a ahorrar tiempo. 787-448-9030.",
    "h1": "Inteligencia artificial y automatización para negocios en Puerto Rico",
    "lead": "Le ayudamos a usar AI y automatización para reducir el trabajo repetitivo, ahorrar tiempo y crecer, con soluciones que su equipo puede usar desde el primer día.",
    "body": [
      "La inteligencia artificial ya no es solo para grandes empresas. Identificamos en qué partes de su negocio la AI realmente vale la pena (atención al cliente, seguimiento de prospectos, contenido, reportes) y lo construimos.",
      "Trabajamos con las principales herramientas de AI, como ChatGPT, Claude, Gemini, Grok y Copilot, y las conectamos con su correo, su CRM y su página web.",
    ],
    "includes": ["Agentes de AI que contestan, organizan y dan seguimiento", "Automatización de procesos repetitivos (workflows)", "Automatización de CRM y email marketing", "Mercadeo con AI: contenido, imágenes y anuncios", "Capacitación para su equipo", "Soporte y mejoras continuas"],
    "why": [("Práctico, no teórico", "Solo automatizamos donde ahorra tiempo o dinero de verdad."), ("Bilingüe", "Agentes y contenido en español e inglés para su clientela."), ("Mercadeo + tecnología", "Unimos la AI con su página, sus redes y su correo.")],
    "faq": [("¿Qué puede automatizar un negocio pequeño con AI?", "Respuestas a preguntas frecuentes, seguimiento de prospectos, citas, correos, reportes y creación de contenido, entre otros."),
            ("¿Necesito saber de tecnología?", "No. Nosotros lo configuramos y le enseñamos a su equipo a usarlo."),
            ("¿La AI puede contestar en español?", "Sí. Configuramos agentes que atienden en español, inglés o ambos."),
            ("¿Mis datos están seguros?", "Elegimos herramientas y configuraciones adecuadas para proteger la información de su negocio y le explicamos cómo se usan sus datos.")],
  },
]

FONT = "https://fonts.googleapis.com/css2?family=Bangers&family=Permanent+Marker&family=Nunito:wght@700;900&display=swap"
EXTRA_CSS = """
    .svc-logo { display: inline-block; margin-bottom: 1.2rem; }
    .svc-logo img { width: 150px; height: auto; filter: drop-shadow(0 0 18px rgba(91,94,222,0.6)); }
    .crumbs { font-size: 0.85rem; font-weight: 700; color: rgba(255,255,255,0.65); margin-bottom: 0.9rem; }
    .crumbs a { color: var(--cyan); text-decoration: none; }
    .crumbs a:hover { text-decoration: underline; }
    .svc-h1 { max-width: 22ch; }
    .svc-lead { font-size: 1.15rem; font-weight: 700; line-height: 1.55; color: rgba(255,255,255,0.88); max-width: 60ch; }
    .svc-body p { font-size: 1.05rem; font-weight: 700; line-height: 1.65; color: rgba(255,255,255,0.85); max-width: 70ch; margin-bottom: 1rem; }
    .svc-cta { display: flex; flex-wrap: wrap; gap: 0.9rem 1.2rem; align-items: center; margin-top: 1.5rem; }
    .lang-toggle a { font-weight: 900; font-size: 0.75rem; letter-spacing: 0.08em; background: var(--panel); color: var(--white); padding: 0.4rem 0.7rem; text-decoration: none; border: 0; }
    .lang-toggle .on { font-weight: 900; font-size: 0.75rem; letter-spacing: 0.08em; background: var(--yellow); color: var(--ink); padding: 0.4rem 0.7rem; }
    .card-link { text-decoration: none; }
    .card-link:hover, .card-link:focus-visible { color: var(--yellow); text-decoration: underline; }
"""

e = html.escape


def head(title, desc, url, lang, ld, og_locale):
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#0A0A12">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/png" href="/assets/favicon.png?v=2">
  <link rel="apple-touch-icon" href="/assets/favicon.png?v=2">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="OjO Marketing Group">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONT}" rel="stylesheet" media="print" onload="this.media='all'"/>
  <noscript><link href="{FONT}" rel="stylesheet"/></noscript>
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
  </script>
  <style>{CSS}{EXTRA_CSS}</style>
</head>
"""


def nav():
    return """<body>
  <a class="skip" href="#contenido">Saltar al contenido</a>
  <nav class="nav-float" aria-label="Principal">
    <a href="/">Inicio</a>
    <a href="/#services">Servicios</a>
    <a href="/portafolio/">Portafolio</a>
    <a href="#contacto">Contacto</a>
    <div class="lang-toggle" role="group" aria-label="Idioma">
      <a href="/en/" hreflang="en" lang="en">EN</a>
      <span class="on" aria-current="true">ES</span>
    </div>
  </nav>
"""


def footer():
    return """  <footer class="page-footer">
    <p>&copy; 2026 OjO Marketing Group &middot; Servimos a negocios en todo Puerto Rico</p>
  </footer>
</body>
</html>
"""


def service_page(svc):
    url = f"{SITE}/{svc['slug']}/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": svc["h1"], "serviceType": svc["short"],
         "description": svc["desc"], "url": url, "inLanguage": "es-PR", "areaServed": AREA, "provider": BUSINESS},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": svc["short"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in svc["faq"]]},
    ]}
    inc = "\n".join(f"            <li>{e(i)}</li>" for i in svc["includes"])
    why = "\n".join(f'          <li class="card"><span class="num" aria-hidden="true">{n:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for n, (t, d) in enumerate(svc["why"], 1))
    faq = "\n".join(f'          <li class="card"><h3>{e(q)}</h3><p>{e(a)}</p></li>' for q, a in svc["faq"])
    others = "\n".join(f'          <li class="card"><h3><a class="card-link" href="/{o["slug"]}/">{e(o["short"])} <span aria-hidden="true">&rarr;</span></a></h3></li>' for o in SERVICES if o is not svc)
    body = "\n".join(f"          <p>{e(p)}</p>" for p in svc["body"])
    return head(svc["title"], svc["desc"], url, "es", ld, "es_PR") + nav() + f"""
  <header class="hero" id="top">
    <div class="wrap">
      <a class="svc-logo" href="/"><picture><source type="image/webp" srcset="/assets/logo.webp"><img src="/assets/logo.png" width="784" height="467" alt="OjO Marketing Group, inicio"></picture></a>
      <p class="crumbs"><a href="/">Inicio</a> / <a href="/#services">Servicios</a> / {e(svc['short'])}</p>
      <h1 class="section-title svc-h1">{e(svc['h1'])}</h1>
      <p class="svc-lead">{e(svc['lead'])}</p>
      <div class="svc-cta">
        <a class="btn-ink" href="#contacto">Pida un estimado</a>
        <a class="btn-link" href="tel:+17874489030">Llame al 787-448-9030</a>
      </div>
    </div>
  </header>

  <main id="contenido">
    <section aria-labelledby="sobre-h">
      <div class="wrap svc-body">
        <h2 class="section-title" id="sobre-h">{e(svc['short'])} para su negocio</h2>
{body}
      </div>
    </section>

    <section aria-labelledby="incluye-h">
      <div class="wrap">
        <article class="feature">
          <div>
            <p class="tag">Qué incluye</p>
            <h2 class="section-title" id="incluye-h" style="color:var(--ink);text-shadow:none;max-width:none">Lo que hacemos por usted</h2>
          </div>
          <ul class="feature-list">
{inc}
          </ul>
          <a class="btn-ink" href="#contacto">Hablemos de su proyecto</a>
        </article>
      </div>
    </section>

    <section aria-labelledby="porque-h">
      <div class="wrap">
        <p class="eyebrow">Por qué OjO</p>
        <h2 class="section-title" id="porque-h">Por qué elegirnos</h2>
        <ul class="grid">
{why}
        </ul>
      </div>
    </section>

    <section aria-labelledby="faq-h">
      <div class="wrap">
        <p class="eyebrow">Preguntas frecuentes</p>
        <h2 class="section-title" id="faq-h">Preguntas frecuentes</h2>
        <ul class="grid">
{faq}
        </ul>
      </div>
    </section>

    <section aria-labelledby="otros-h">
      <div class="wrap">
        <h2 class="sub" id="otros-h">Otros servicios</h2>
        <ul class="grid">
{others}
        </ul>
      </div>
    </section>

    <section class="contact" id="contacto" aria-labelledby="contacto-h">
      <div class="wrap">
        <div class="contact-box">
          <p class="eyebrow">Contacto</p>
          <h2 class="section-title" id="contacto-h">Hablemos de su negocio.</h2>
          <p class="lead-plain">Atendemos negocios en todo Puerto Rico, en español o inglés, en persona, por teléfono o videollamada.</p>
          <ul class="info">
            <li><span>Teléfono</span><a href="tel:+17874489030">787-448-9030</a></li>
            <li><span>Email</span><a href="mailto:info@ojomg.com">info@ojomg.com</a></li>
          </ul>
          <div class="svc-cta"><a class="btn-ink" href="/#contact">Enviar un mensaje</a></div>
        </div>
      </div>
    </section>
  </main>
""" + footer()


def parse_dict(lang):
    a = src.index("      en: {") if lang == "en" else src.index("      es: {")
    b = src.index("      es: {") if lang == "en" else src.index("var PAGE_LANG")
    out = {}
    for m in re.finditer(r'\n\s+(\w+): "((?:[^"\\]|\\.)*)"', src[a:b]):
        out[m.group(1)] = m.group(2).replace('\\"', '"')
    return out


def english_home():
    en = parse_dict("en")
    s = src
    def sub_el(m):
        key = m.group(2)
        return m.group(1) + en[key] + m.group(4) if key in en else m.group(0)
    for tag in ["h1", "h2", "h3", "p", "a", "li", "option", "span", "button"]:
        s = re.sub(r'(<' + tag + r'\b[^>]*data-i18n="(\w+)"[^>]*>)(.*?)(</' + tag + r'>)', sub_el, s, flags=re.S)
    s = s.replace('<html lang="es">', '<html lang="en">', 1)
    s = s.replace('var PAGE_LANG = "es";', 'var PAGE_LANG = "en";', 1)
    s = re.sub(r"<title>.*?</title>", "<title>" + en["docTitle"] + "</title>", s, 1)
    desc = "OjO Marketing Group is a bilingual digital marketing agency serving Puerto Rico since 2000: web design, SEO, Google Ads, AI and automation, printing, signs and Google Workspace. Call 787-448-9030."
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, 1)
    s = s.replace('<link rel="canonical" href="https://ojomg.com/">', '<link rel="canonical" href="https://ojomg.com/en/">', 1)
    s = s.replace('<meta property="og:url" content="https://ojomg.com/">', '<meta property="og:url" content="https://ojomg.com/en/">', 1)
    s = s.replace('<meta property="og:locale" content="es_PR">\n  <meta property="og:locale:alternate" content="en_US">', '<meta property="og:locale" content="en_US">\n  <meta property="og:locale:alternate" content="es_PR">', 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Marketing Agency &amp; Web Design in Puerto Rico | OjO Marketing Group">', s, 1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, 1)
    s = s.replace('"inLanguage": "es-PR"', '"inLanguage": "en"', 1)
    s = s.replace('aria-pressed="false" data-lang="en"', 'aria-pressed="true" data-lang="en"', 1)
    s = s.replace('aria-pressed="true" data-lang="es"', 'aria-pressed="false" data-lang="es"', 1)
    s = s.replace('aria-label="Principal"', 'aria-label="Main"', 1).replace('aria-label="Idioma"', 'aria-label="Language"', 1)
    s = s.replace('<a href="/" aria-current="page" data-i18n="navHome">', '<a href="/en/" aria-current="page" data-i18n="navHome">', 1)
    s = s.replace('<a href="/portafolio/" data-i18n="navPortfolio">', '<a href="/en/portfolio/" data-i18n="navPortfolio">', 1)
    s = re.sub(r'(src|href|srcset)="assets/', r'\1="/assets/', s)
    s = re.sub(r'(\d+w, )assets/', r'\1/assets/', s)
    s = s.replace('href="assets/', 'href="/assets/')
    return s


def sitemap():
    urls = [("/", None), ("/en/", None)] + [(f"/{x['slug']}/", None) for x in SERVICES] + [("/portafolio/", None), ("/en/portfolio/", None)]
    alt = ('\n    <xhtml:link rel="alternate" hreflang="es" href="https://ojomg.com/"/>'
           '\n    <xhtml:link rel="alternate" hreflang="en" href="https://ojomg.com/en/"/>'
           '\n    <xhtml:link rel="alternate" hreflang="x-default" href="https://ojomg.com/"/>')
    items = []
    for u, _ in urls:
        extra = alt if u in ("/", "/en/") else ""
        if u in ("/portafolio/", "/en/portfolio/"):
            extra = alt.replace('href="https://ojomg.com/"', 'href="https://ojomg.com/portafolio/"').replace('href="https://ojomg.com/en/"', 'href="https://ojomg.com/en/portfolio/"')
        items.append(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>{extra}\n  </url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(items) + "\n</urlset>\n")


if __name__ == "__main__":
    for svc in SERVICES:
        d = os.path.join(ROOT, svc["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(service_page(svc))
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8").write(english_home())
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap())
    print("built", len(SERVICES), "service pages + /en/ + sitemap.xml")
