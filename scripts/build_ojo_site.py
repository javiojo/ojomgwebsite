#!/usr/bin/env python3
"""Generate OjO AI, industry, resource, privacy and English service pages."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ojo_chrome import (
    AGENT, AREA, BUSINESS, FORM, LASTMOD, PAIRS, ROOT, SITE, AI_SOLUTIONS,
    crumbs, e, footer_html, lang_of, page_shell, write_page,
)
from ojo_industries import HUB_CATEGORIES, MORE_TRADES, NEW_INDUSTRIES

CHECK = '<svg class="aia-icon" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/></svg>'


def ld_graph(*nodes):
    return {"@context": "https://schema.org", "@graph": list(nodes)}


def service_ld(path, name, desc):
    url = SITE + path
    return {
        "@type": "Service",
        "@id": url + "#service",
        "name": name,
        "description": desc,
        "url": url,
        "inLanguage": "es-PR" if lang_of(path) == "es" else "en",
        "areaServed": AREA,
        "provider": BUSINESS,
        "availableLanguage": ["Spanish", "English"],
    }


def crumbs_ld(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + href}
            for i, (href, name) in enumerate(items)
        ],
    }


def faq_ld(pairs):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


def cards(items, cols="3"):
    lis = []
    for title, text, href in items:
        more = f'<a class="aia-more" href="{href}">{"Ver más" if True else ""}</a>' if href else ""
        heading = f'<h3><a href="{href}">{e(title)}</a></h3>' if href else f"<h3>{e(title)}</h3>"
        lis.append(f'<li class="aia-card">{CHECK}{heading}<p>{e(text)}</p>{more}</li>')
    return f'<ul class="aia-grid aia-grid--{cols}">' + "".join(lis) + "</ul>"


def faq_html(pairs, heading):
    blocks = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in pairs)
    return f'''<section class="page-section" id="faq" aria-labelledby="faq-h"><div class="wrap narrow"><h2 id="faq-h">{e(heading)}</h2><div class="aia-faq">{blocks}</div></div></section>'''


def cta_band(path):
    es = lang_of(path) == "es"
    ai = "/inteligencia-artificial/" if es else "/en/ai-automation/"
    if es:
        return f'''<section class="page-section" id="get-started"><div class="wrap"><p class="eyebrow">Evaluación de AI gratis</p><h2>Descubramos lo que la AI puede hacer por su negocio.</h2><p class="aia-intro">Automatice tareas. Empodere a su equipo. Transforme su negocio. Cuéntenos sus metas y le recomendamos próximos pasos, con un estimado y sin compromiso.</p><p class="svc-cta"><a class="btn-ink" href="{ai}#assessment">Pida su evaluación de AI gratis</a> <a class="btn-link" href="{ai}#calculator">Estime su ROI de AI</a></p></div></section>'''
    return f'''<section class="page-section" id="get-started"><div class="wrap"><p class="eyebrow">Free AI Business Assessment</p><h2>Let’s discover what AI can do for your business.</h2><p class="aia-intro">Automate tasks. Empower people. Transform businesses. Tell us about your goals and we’ll recommend practical next steps, with a custom quote and no obligation.</p><p class="svc-cta"><a class="btn-ink" href="{ai}#assessment">Get Your Free AI Business Assessment</a> <a class="btn-link" href="{ai}#calculator">Estimate your AI ROI</a></p></div></section>'''


def hero(path, eyebrow, h1, lead, crumb_items, cta_href="#assessment"):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    cta = "Pida un estimado" if es else "Get a free assessment"
    call = "Llame al 787-448-9030" if es else "Call 787-448-9030"
    return f'''<header class="hero" id="top"><div class="wrap">
      <a class="svc-logo" href="{home}"><picture><source type="image/webp" srcset="/assets/logo.webp"><img src="/assets/logo.png" width="784" height="467" alt="OjO Marketing Group"></picture></a>
      {crumbs(path, crumb_items)}
      <p class="eyebrow">{e(eyebrow)}</p>
      <h1 class="section-title svc-h1">{h1}</h1>
      <p class="svc-lead">{lead}</p>
      <div class="svc-cta"><a class="btn-ink" href="{cta_href}">{cta}</a><a class="btn-link" href="tel:+17874489030">{call}</a></div>
    </div></header>'''


# ---------- AI HUB ----------
def hub_page(path):
    es = lang_of(path) == "es"
    ai = path
    home = "/" if es else "/en/"
    if es:
        title = "AI y Automatización para Negocios en Puerto Rico | OjO Marketing Group"
        desc = "AI y automatización para negocios en Puerto Rico: AI Agents, AI Receptionist, workflows y ROI. Evaluación gratis. Llame al 787-448-9030."
        h1 = "AI y automatización. Valor real para su negocio."
        lead = "Transforme su negocio con automatización inteligente diseñada para ahorrar tiempo, reducir costos, aumentar ingresos y mejorar el desempeño. Servimos a negocios en todo Puerto Rico."
        faq = [
            ("¿Qué es un AI Agent?", "Un AI Agent planifica, crea workflows, usa herramientas inteligentes y toma acciones autónomas hacia una meta. Lo configuramos para tareas reales de su negocio, con supervisión humana donde importa."),
            ("¿Necesito saber de tecnología?", "No. Encontramos dónde encaja la AI, lo construimos y lo dejamos listo para que su equipo lo use desde el primer día."),
            ("¿La AI es solo para empresas grandes?", "No. Los negocios pequeños y medianos en Puerto Rico se benefician mucho al automatizar tareas repetitivas, comunicación con clientes y trabajo administrativo."),
            ("¿La AI va a reemplazar a mi equipo?", "Nuestro enfoque es humano: la AI toma tareas repetitivas para que su gente se enfoque en clientes, creatividad y trabajo de más valor. Empoderamos al equipo; no lo reemplazamos."),
            ("¿Puede la AI trabajar con el software que ya uso?", "En muchos casos, sí. Las soluciones de AI a menudo se conectan con CRM, calendarios, páginas web y otras apps, según lo que cada una permita."),
            ("¿Cuánto cuesta la automatización con AI?", "Depende de la solución, el uso y lo que su negocio necesita. La evaluación de AI gratis ayuda a identificar las soluciones y un estimado antes de comprometerse."),
            ("¿Cuánto toma implementar?", "Varía. Automatizaciones sencillas pueden estar listas en días; integraciones más complejas pueden tomar varias semanas."),
            ("¿La AI puede atender en español e inglés?", "Sí. Construimos soluciones bilingües para clientes que hablan español e inglés en Puerto Rico."),
            ("¿Cómo protegen la información de mi negocio?", "Cada solución se diseña con salvaguardas de privacidad, controles de acceso, reglas claras de manejo de datos y supervisión humana."),
            ("¿Una persona se mantiene al mando?", "Sí. Usted decide qué tareas la AI hace sola. Las decisiones importantes o solicitudes sensibles pasan a una persona de su equipo."),
            ("¿Mis clientes sabrán que hablan con AI?", "Sí. Recomendamos que los AI Agents se identifiquen como AI y siempre ofrezcan una forma fácil de hablar con una persona."),
        ]
    else:
        title = "AI & Automation for Businesses in Puerto Rico | OjO Marketing Group"
        desc = "AI and automation for businesses in Puerto Rico: AI Agents, AI Receptionist, workflows and ROI. Free assessment. Call 787-448-9030."
        h1 = "Artificial Intelligence. Real Business Value."
        lead = "Transform your business with intelligent automation designed to save time, reduce costs, increase revenue and improve performance. We serve businesses across Puerto Rico."
        faq = [
            ("What is an AI Agent?", "An AI Agent plans, creates workflows, uses smart tools and takes autonomous actions toward a goal. We set them up for real tasks in your business, with human oversight where it matters."),
            ("Do I need technical knowledge?", "No. We find where AI fits, build it and set it up so your team can use it from day one."),
            ("Is AI only for large businesses?", "No. Small and medium-sized businesses in Puerto Rico benefit a lot from automating repetitive tasks, customer communication and administrative work."),
            ("Will AI replace my employees?", "Our approach is human-centered: AI takes on repetitive tasks so your people can focus on customers, creativity and higher-value work. We empower your team; we do not replace it."),
            ("Can AI work with my existing software?", "In many cases, yes. AI solutions can often connect with CRM systems, calendars, websites and other business apps, depending on what each one supports."),
            ("How much does AI automation cost?", "It depends on the solution, usage and what your business needs. The free AI Business Assessment helps identify the right solutions and an estimate before you commit."),
            ("How long does implementation take?", "It varies. Simple automations can be ready in days; more complex integrations may take several weeks."),
            ("Can AI communicate in English and Spanish?", "Yes. We build bilingual AI solutions for customers who speak English and Spanish in Puerto Rico."),
            ("How do you protect my business information?", "Each solution is designed with privacy safeguards, access controls, clear data-handling rules and human oversight."),
            ("Will a person stay in control?", "Yes. You decide which tasks AI handles on its own. Important decisions or sensitive requests go to a person on your team."),
            ("Will my customers know they are talking to AI?", "Yes. We recommend that AI Agents identify themselves as AI and always offer an easy way to reach a real person."),
        ]

    solutions = []
    for slug, es_name, en_name in AI_SOLUTIONS:
        href = f"/inteligencia-artificial/{slug}/" if es else f"/en/ai-automation/{slug}/"
        solutions.append((es_name if es else en_name, href))

    finder_challenges = [
        ("rec sched", "Perdemos demasiadas llamadas" if es else "We miss too many phone calls"),
        ("wf doc asst", "Pasamos mucho tiempo en tareas repetitivas" if es else "We spend too much time on repetitive tasks"),
        ("mkt web", "Necesitamos más clientes" if es else "We need more customers"),
        ("sales crm email", "Nos cuesta dar seguimiento a los leads" if es else "We struggle to follow up with leads"),
        ("wf doc rep", "Queremos optimizar gastos operacionales" if es else "We want to reduce operating expenses"),
        ("web rec email", "Necesitamos mejor servicio al cliente" if es else "We need better customer service"),
        ("sched", "Tenemos muchas citas a las que el cliente no llega" if es else "We have too many appointment no-shows"),
        ("rep", "Necesitamos mejores reportes del negocio" if es else "We need better business reports"),
        ("crm wf", "Nuestros sistemas no se comunican" if es else "Our software systems don't communicate"),
        ("consult", "No sabemos por dónde empezar con AI" if es else "We don't know where to start with AI"),
    ]
    chips = "".join(
        f'<label class="aia-chip"><input type="checkbox" name="challenge" data-svc="{svc}"> <span>{e(label)}</span></label>'
        for svc, label in finder_challenges
    )
    svc_meta = {
        "rec": ("AI Receptionist y AI Voice Agents", "Contesta llamadas 24/7, califica a quien llama, agenda citas y pasa las llamadas urgentes a su equipo.") if es else ("AI Receptionist & Voice Agents", "Answers calls 24/7, qualifies callers, books appointments and routes urgent calls to your team."),
        "web": ("AI Website Assistants", "Contesta las preguntas de sus visitantes a toda hora y captura leads desde su página web.") if es else ("AI Website Assistants", "Answers visitor questions around the clock and captures leads from your website."),
        "sales": ("AI Sales Automation", "Responde a nuevos leads en minutos y les da seguimiento hasta que estén listos para comprar.") if es else ("Sales Automation & Lead Follow-up", "Responds to new leads in minutes and follows up until they are ready to buy."),
        "sched": ("Agenda de citas y recordatorios", "Agenda citas en su calendario y envía recordatorios para reducir ausencias.") if es else ("Appointment Scheduling & Reminders", "Books appointments into your calendar and sends reminders to reduce no-shows."),
        "wf": ("Workflow Automation", "Conecta las aplicaciones que ya usa y automatiza los pasos entre ellas.") if es else ("Custom Workflow Automation", "Connects the apps you already use and automates the steps in between."),
        "doc": ("Procesamiento de documentos", "Extrae y organiza información de formularios, facturas y documentos.") if es else ("Document Processing", "Extracts and organizes information from forms, invoices and documents."),
        "crm": ("Automatización de CRM", "Mantiene al día los récords de clientes y el pipeline, y conecta sus sistemas.") if es else ("CRM Automation & Integration", "Keeps customer records and pipelines up to date and gets your systems talking."),
        "mkt": ("AI Marketing Automation", "Corre campañas, nutre leads y mantiene a los clientes conectados.") if es else ("Marketing Automation", "Runs campaigns, nurtures leads and keeps customers engaged."),
        "rep": ("AI Business Intelligence", "Convierte datos del negocio en reportes claros e indicadores.") if es else ("AI Reporting & Analytics", "Turns business data into clear reports and performance indicators."),
        "asst": ("AI Business Assistants", "Asistentes internos que contestan preguntas de su equipo con el conocimiento de su empresa.") if es else ("AI Business Assistants", "Internal assistants that answer your team’s questions using your company’s own knowledge."),
        "email": ("Automatización de email", "Clasifica, contesta y enruta correos de rutina para responder más rápido.") if es else ("Email Automation", "Sorts, answers and routes routine emails so responses go out faster."),
        "consult": ("Evaluación de AI gratis", "Revisamos su negocio con usted y trazamos los primeros pasos, sin compromiso.") if es else ("Free AI Business Assessment", "We review your business with you and map the best first steps, with no obligation."),
    }
    hidden = "".join(f'<span hidden id="svc-{k}" data-name="{e(n)}" data-desc="{e(d)}"></span>' for k, (n, d) in svc_meta.items())

    ready_qs = [
        "Usamos un CRM para manejar clientes y leads." if es else "We use a CRM to manage customers and leads.",
        "Nuestros procesos de negocio están documentados." if es else "Our business processes are documented.",
        "Usamos calendarios y herramientas digitales de citas." if es else "We use digital calendars and scheduling tools.",
        "Nuestras aplicaciones de negocio permiten integraciones." if es else "Our business applications support integrations.",
        "Tenemos tareas repetitivas que se podrían automatizar." if es else "We have repetitive tasks that could be automated.",
        "Medimos el desempeño del negocio y los costos operacionales." if es else "We track business performance and operational costs.",
        "Nuestro equipo está abierto a usar tecnología de AI." if es else "Our team is open to using AI technology.",
        "Tenemos objetivos claros de negocio para la automatización." if es else "We have clear business objectives for automation.",
    ]
    yes, part, no = (("Sí", "Parcialmente", "No") if es else ("Yes", "Partially", "No"))
    ready_html = "".join(
        f'<fieldset><legend>{i}. {e(q)}</legend><div class="aia-opts"><label><input type="radio" name="q{i-1}" value="2"> {yes}</label><label><input type="radio" name="q{i-1}" value="1"> {part}</label><label><input type="radio" name="q{i-1}" value="0"> {no}</label></div></fieldset>'
        for i, q in enumerate(ready_qs, 1)
    )

    sol_cards = "".join(
        f'<li class="aia-card">{CHECK}<h3><a href="{href}">{e(name)}</a></h3><p>{"Conozca cómo esta solución puede ahorrarle tiempo y captar más oportunidades en Puerto Rico." if es else "See how this solution can save time and capture more opportunities in Puerto Rico."}</p><a class="aia-more" href="{href}">{"Conocer más" if es else "Learn more"} →</a></li>'
        for name, href in solutions
    )

    benefits = [
        ("Añadir valor" if es else "Add Value", "Mejore sus productos, servicios y capacidades actuales." if es else "Enhance your existing products, services and business capabilities."),
        ("Ahorrar dinero" if es else "Save Money", "Optimice costos operacionales y simplifique trabajo manual repetitivo." if es else "Optimize operational costs and simplify repetitive manual work."),
        ("Ahorrar tiempo" if es else "Save Time", "Simplifique tareas repetitivas y recupere tiempo valioso." if es else "Simplify repetitive, time-consuming tasks and reclaim valuable time."),
        ("Aumentar ingresos" if es else "Increase Revenue", "Capture más leads y convierta más de ellos en ventas." if es else "Capture more leads and turn more of them into sales."),
        ("Mejorar el desempeño" if es else "Improve Performance", "Aumente productividad, consistencia y eficiencia." if es else "Increase productivity, consistency and efficiency."),
        ("Mejor experiencia" if es else "Enhance Customer Experience", "Responda más rápido y ayude a sus clientes a toda hora." if es else "Respond faster and help customers around the clock."),
        ("Más precisión" if es else "Enhance Accuracy", "Los procesos repetitivos se hacen igual cada vez." if es else "Streamline repetitive processes so work is done the same way every time."),
        ("Crecer con orden" if es else "Accelerate Growth", "Escale operaciones sin escalar los gastos al mismo ritmo." if es else "Scale operations without scaling overhead at the same pace."),
    ]
    benefit_html = "".join(f'<li class="aia-card">{CHECK}<h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in benefits)

    ba = [
        ("Llamadas perdidas fuera de horas", "AI Receptionist 24/7") if es else ("Missed calls after hours", "24/7 AI Receptionist"),
        ("Seguimiento manual de clientes", "Seguimiento automatizado") if es else ("Manual customer follow-ups", "Automated follow-ups"),
        ("Horas de entrada de datos", "Procesamiento automatizado") if es else ("Hours of data entry", "Automated data processing"),
        ("Respuestas lentas", "Respuestas inmediatas de rutina") if es else ("Delayed customer responses", "Immediate routine responses"),
        ("Citas agendadas a mano", "Agenda inteligente") if es else ("Manual appointment booking", "Intelligent scheduling"),
        ("Aplicaciones desconectadas", "Workflows integrados") if es else ("Disconnected applications", "Integrated workflows"),
        ("Tareas repetitivas del equipo", "Más tiempo para trabajo de valor") if es else ("Repetitive team tasks", "More time for valuable work"),
        ("Reportes manuales", "Insights automatizados") if es else ("Manual performance reports", "Automated business insights"),
    ]
    ba_html = "".join(f'<div class="aia-ba-row"><span class="aia-ba-old">{e(a)}</span><span class="aia-ba-new">{e(b)}</span></div>' for a, b in ba)

    calc_labels = [
        ("emp", "Miembros del equipo apoyados por AI" if es else "Team Members Supported by AI", "3"),
        ("hrs", "Tiempo ahorrado al día por miembro (h)" if es else "Daily Time Saved per Team Member (hrs)", "2"),
        ("rate", "Costo promedio por hora ($)" if es else "Average hourly cost per team member ($)", "20"),
        ("days", "Días laborables al mes" if es else "Working days per month", "22"),
        ("leads", "Leads adicionales al mes" if es else "Additional leads captured per month", "10"),
        ("conv", "Tasa de conversión (%)" if es else "Lead conversion rate (%)", "20"),
        ("profit", "Ganancia promedio por venta ($)" if es else "Average profit per sale ($)", "500"),
        ("mc", "Inversión mensual en AI ($)" if es else "Monthly AI Investment ($)", "0"),
        ("setup", "Inversión inicial de implementación ($)" if es else "Initial implementation investment ($)", "0"),
    ]
    calc_inputs = "".join(f'<label>{e(lab)}<input type="number" id="c-{i}" name="{i}" value="{val}" min="0" step="1" inputmode="decimal"></label>' for i, lab, val in calc_labels)
    calc_outs = [
        ("mh", "Horas productivas recuperadas al mes" if es else "Productive hours reclaimed per month"),
        ("ah", "Horas productivas recuperadas al año" if es else "Productive hours reclaimed per year"),
        ("lv", "Valor de productividad mensual" if es else "Monthly Productivity Value"),
        ("lp", "Ganancia mensual adicional" if es else "Additional monthly profit"),
        ("tm", "Valor potencial mensual para el negocio" if es else "Potential monthly business value"),
        ("nm", "Valor neto mensual potencial" if es else "Potential net monthly value"),
        ("fi", "Inversión en AI el primer año" if es else "First-year AI Investment"),
        ("fn", "Valor neto potencial el primer año" if es else "Potential first-year net value"),
        ("roi", "ROI estimado" if es else "Estimated ROI"),
        ("pb", "Período estimado de recuperación" if es else "Estimated payback period"),
    ]
    calc_dl = "".join(f'<div class="aia-res{" aia-res--big" if k in ("tm","nm","fn","roi") else ""}"><dt>{e(lab)}</dt><dd id="r-{k}">–</dd></div>' for k, lab in calc_outs)

    demo_lang = "es" if es else "en"
    if es:
        demo_block = f'''<section class="page-section" id="demo"><div class="wrap">
        <p class="eyebrow">Demos en vivo</p>
        <h2>No solo lea sobre AI. Experiméntela.</h2>
        <div class="aia-voice" id="aia-voice" data-lang="{demo_lang}" data-t-ready="{{name}} está listo. Pulse “Iniciar llamada” en la esquina inferior derecha." data-t-closed="Demo cerrado. Puede elegir otro demo cuando quiera." data-t-error="El demo de voz no pudo cargar. Use el enlace para abrirlo en otra pestaña.">
          <p class="tag"><span class="aia-vlive">Demo en vivo · Pruébelo ahora</span></p>
          <p class="aia-intro">Elija un demo y empiece a hablar. El navegador le pedirá usar el micrófono. Habla con un AI Agent, en español o inglés.</p>
          <ul class="aia-modes">
            <li class="aia-vmode"><h3>OjO AI Business Consultant</h3><p>Hable de su negocio y descubra oportunidades de automatización.</p><p class="aia-vactions"><button type="button" class="btn-ink aia-vbtn" data-agent="agent_2201magfmfhmem0vd2ae8s1x72q0" data-name="OjO AI Business Consultant" aria-pressed="false">Hablar con el Consultant</button><a class="btn-link" href="https://elevenlabs.io/app/talk-to?agent_id=agent_2201magfmfhmem0vd2ae8s1x72q0" target="_blank" rel="noopener">Abrir en otra pestaña</a></p></li>
            <li class="aia-vmode"><h3>OjO AI Receptionist</h3><p>Vea cómo un AI Agent contesta las llamadas de un negocio.</p><p class="aia-vactions"><button type="button" class="btn-ink aia-vbtn" data-agent="agent_5601magfmn1peyat8zw3q62py0g0" data-name="OjO AI Receptionist" aria-pressed="false">Llamar a la AI Receptionist</button><a class="btn-link" href="https://elevenlabs.io/app/talk-to?agent_id=agent_5601magfmn1peyat8zw3q62py0g0" target="_blank" rel="noopener">Abrir en otra pestaña</a></p></li>
            <li class="aia-vmode"><h3>OjO AI Sales Assistant</h3><p>Experimente la calificación de leads y el agendamiento de citas.</p><p class="aia-vactions"><button type="button" class="btn-ink aia-vbtn" data-agent="agent_1401magfmst8f8fvheg08wwdb087" data-name="OjO AI Sales Assistant" aria-pressed="false">Hablar con el Sales Assistant</button><a class="btn-link" href="https://elevenlabs.io/app/talk-to?agent_id=agent_1401magfmst8f8fvheg08wwdb087" target="_blank" rel="noopener">Abrir en otra pestaña</a></p></li>
          </ul>
          <p class="aia-vstatus" role="status" aria-live="polite"></p>
          <p><button type="button" class="aia-vstop" hidden>Cerrar demo</button></p>
          <p class="aia-note">Las conversaciones de demo las maneja nuestro socio de voz con AI y pueden grabarse para mejorar el servicio. No comparta información sensible.</p>
        </div></div></section>'''
    else:
        demo_block = f'''<section class="page-section" id="demo"><div class="wrap">
        <p class="eyebrow">Live demos</p>
        <h2>Don’t just read about AI. Experience it.</h2>
        <div class="aia-voice" id="aia-voice" data-lang="{demo_lang}" data-t-ready="{{name}} is ready. Click “Start a call” in the bottom-right corner of your screen." data-t-closed="Demo closed. Pick another demo anytime." data-t-error="The voice demo could not load. Please try the Open in new tab link.">
          <p class="tag"><span class="aia-vlive">Live demo · Try it now</span></p>
          <p class="aia-intro">Pick a demo and start talking. Your browser will ask to use your microphone. You are speaking with an AI Agent, in English or Spanish.</p>
          <ul class="aia-modes">
            <li class="aia-vmode"><h3>OjO AI Business Consultant</h3><p>Discuss your business and discover automation opportunities.</p><p class="aia-vactions"><button type="button" class="btn-ink aia-vbtn" data-agent="agent_2201magfmfhmem0vd2ae8s1x72q0" data-name="OjO AI Business Consultant" aria-pressed="false">Talk to the Consultant</button><a class="btn-link" href="https://elevenlabs.io/app/talk-to?agent_id=agent_2201magfmfhmem0vd2ae8s1x72q0" target="_blank" rel="noopener">Open in new tab</a></p></li>
            <li class="aia-vmode"><h3>OjO AI Receptionist</h3><p>Experience how an AI Agent answers business calls.</p><p class="aia-vactions"><button type="button" class="btn-ink aia-vbtn" data-agent="agent_5601magfmn1peyat8zw3q62py0g0" data-name="OjO AI Receptionist" aria-pressed="false">Call the AI Receptionist</button><a class="btn-link" href="https://elevenlabs.io/app/talk-to?agent_id=agent_5601magfmn1peyat8zw3q62py0g0" target="_blank" rel="noopener">Open in new tab</a></p></li>
            <li class="aia-vmode"><h3>OjO AI Sales Assistant</h3><p>Experience lead qualification and appointment scheduling.</p><p class="aia-vactions"><button type="button" class="btn-ink aia-vbtn" data-agent="agent_1401magfmst8f8fvheg08wwdb087" data-name="OjO AI Sales Assistant" aria-pressed="false">Talk to Sales</button><a class="btn-link" href="https://elevenlabs.io/app/talk-to?agent_id=agent_1401magfmst8f8fvheg08wwdb087" target="_blank" rel="noopener">Open in new tab</a></p></li>
          </ul>
          <p class="aia-vstatus" role="status" aria-live="polite"></p>
          <p><button type="button" class="aia-vstop" hidden>Close demo</button></p>
          <p class="aia-note">Demo conversations are handled by our AI voice partner and may be recorded to improve the service. Please do not share sensitive information.</p>
        </div></div></section>'''

    industries = [
        ("/industrias/concesionarios-de-autos/" if es else "/en/industries/auto-dealers/", "Concesionarios de autos" if es else "Auto Dealers", "Responda leads de internet más rápido, conteste preguntas de inventario y agende más citas." if es else "Respond to internet leads faster, answer inventory questions and set more showroom appointments."),
        ("/industrias/plomeria/" if es else "/en/industries/plumbing/", "Plomería y Cisternas" if es else "Plumbing & Cisterns", "Conteste fugas, cisternas, bombas de agua y emergencias de plomería, y dé seguimiento a estimados." if es else "Answer leak, cistern, water-pump and plumbing-emergency calls, and follow up on estimates."),
        ("/industrias/aire-acondicionado/" if es else "/en/industries/air-conditioning/", "Aire Acondicionado (A/C)" if es else "A/C & Cooling", "Atienda llamadas de A/C, mini-splits e inverters, mantenga mantenimientos al día y dé seguimiento a estimados." if es else "Handle A/C, mini-split and inverter calls, keep maintenance visits on schedule and follow up on estimates."),
        ("/industrias/electricistas/" if es else "/en/industries/electrical/", "Electricistas" if es else "Electricians", "Conteste apagones y fallas de panel, enrute emergencias y dé seguimiento a estimados." if es else "Answer outage and panel calls, route emergencies and follow up on estimates."),
        ("/industrias/techos-y-roofing/" if es else "/en/industries/roofing/", "Sellado de Techos y Roofing" if es else "Roofing & Roof Sealing", "Conteste filtraciones, sellado de techos e impermeabilización, agende inspecciones y dé seguimiento a estimados." if es else "Answer leak, roof-sealing and waterproofing calls, book inspections and follow up on estimates."),
        ("/industrias/jardineria-y-paisajismo/" if es else "/en/industries/landscaping/", "Jardinería y paisajismo" if es else "Landscaping", "Llene rutas de mantenimiento y dé seguimiento a estimados de paisajismo." if es else "Fill maintenance routes and follow up on landscaping estimates."),
    ]
    ind_html = "".join(f'<li class="aia-card">{CHECK}<h3><a href="{h}">{e(n)}</a></h3><p>{e(d)}</p></li>' for h, n, d in industries)
    ind_more = (
        f'<p class="aia-intro"><a href="{"/industrias/" if es else "/en/industries/"}">{"Vea todos los oficios e industrias que atendemos" if es else "See every trade and industry we serve"}</a></p>'
    )

    privacy = "/privacidad/" if es else "/en/privacy/"
    resources = "/recursos-ai/" if es else "/en/ai-resources/"
    form_subject = "Evaluación de AI desde ojomg.com" if es else "AI Assessment request from ojomg.com"

    if es:
        form = f'''<section class="page-section contact" id="assessment"><div class="wrap contact-grid">
        <div class="contact-box"><p class="eyebrow">El futuro de su negocio empieza hoy</p><h2 class="section-title" id="form-h">Descubramos lo que la AI puede hacer por su negocio.</h2>
        <p class="lead-plain">Agende una evaluación de AI gratis y encuentre oportunidades para reducir gastos, mejorar productividad y aumentar rentabilidad. Atendemos todo Puerto Rico.</p>
        <ul class="info"><li><span>Email</span><a href="mailto:info@ojomg.com">info@ojomg.com</a></li><li><span>Teléfono</span><a href="tel:+17874489030">787-448-9030</a></li></ul></div>
        <form id="form" class="form" action="{FORM}" method="POST">
          <input type="hidden" name="_subject" value="{form_subject}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="page" value="{SITE}{path}">
          <h3>Evaluación de AI gratis</h3>
          <label>Nombre<input name="name" autocomplete="name" required></label>
          <label>Email<input type="email" name="email" autocomplete="email" required></label>
          <label>Teléfono <small>(opcional)</small><input type="tel" name="phone" autocomplete="tel"></label>
          <label>Nombre del negocio <small>(opcional)</small><input name="company" autocomplete="organization"></label>
          <label>Industria<select name="industry"><option>Concesionario de autos</option><option>Plomería y Cisternas</option><option>Aire Acondicionado (A/C)</option><option>Electricistas</option><option>Soldadura</option><option>Jardinería y paisajismo</option><option>Sellado de Techos y Roofing</option><option>Puertas de garaje</option><option>Servicio de piscinas</option><option>Control de plagas</option><option>Pintura</option><option>Remodelación</option><option>Reparación de enseres</option><option>Cerrajería</option><option>Handyman</option><option>Alarmas y seguridad</option><option>Pozos sépticos e irrigación</option><option>Tratamiento de agua</option><option>Salud o dental</option><option>Bienes raíces</option><option>Servicios profesionales</option><option>Comercio</option><option>Restaurante</option><option>Otra</option></select></label>
          <label>Número de empleados<select name="employees"><option>1–5</option><option>6–20</option><option>21–50</option><option>51–200</option><option>Más de 200</option></select></label>
          <label>Software que usa hoy <small>(opcional)</small><input name="software" placeholder="Por ejemplo: CRM, Google Workspace, QuickBooks"></label>
          <label>Me gustaría<select name="request" id="req"><option>Una evaluación de AI gratis</option><option>Una propuesta personalizada</option><option>Un demo de voz con AI</option><option>Una llamada de consulta</option></select></label>
          <label>¿Cuáles son sus mayores retos operacionales?<textarea name="message" rows="3" required></textarea></label>
          <label>Tareas repetitivas de su equipo <small>(opcional)</small><textarea name="tasks" rows="2"></textarea></label>
          <label>¿Qué le gustaría lograr con automatización? <small>(opcional)</small><textarea name="goals" rows="2"></textarea></label>
          <label class="aia-check"><input type="checkbox" id="inc-calc" checked> Incluir mis resultados de la calculadora, el Solutions Finder y la evaluación de preparación</label>
          <input type="hidden" name="calculator_results" id="calc-results" value=""><input type="hidden" name="finder_results" id="finder-results" value=""><input type="hidden" name="readiness_results" id="ready-results" value="">
          <label class="aia-check"><input type="checkbox" name="consent" value="Yes" required> Acepto que OjO Marketing Group me contacte por email o teléfono sobre mi solicitud. Nunca vendemos su información. Vea nuestra <a href="{privacy}">política de privacidad</a>.</label>
          <label><span id="verify-label">Verificación: ¿Cuánto es 3 + 4?</span><input type="text" name="verify" id="verify" inputmode="numeric" autocomplete="off" required></label>
          <input type="text" name="_honey" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
          <button class="btn-send" type="submit">Enviar mi solicitud</button>
          <p class="status" id="status" role="status" aria-live="polite"></p>
        </form></div></section>'''
        body_mid = f'''
<section class="page-section" id="benefits"><div class="wrap"><p class="eyebrow">Beneficios</p><h2>¿Qué puede hacer la AI por su negocio?</h2><p class="aia-intro">La automatización inteligente convierte operaciones diarias en ventajas medibles.</p><ul class="aia-grid aia-grid--4">{benefit_html}</ul></div></section>
<section class="page-section" id="philosophy"><div class="wrap aia-philo"><div><p class="eyebrow">Nuestra filosofía</p><h2>Empoderando Personas. Potenciando Negocios.</h2><p>En OjO Marketing Group creemos que la inteligencia artificial debe empoderar a las personas, ampliar las capacidades humanas y crear oportunidades para los negocios en Puerto Rico.</p><p>Al automatizar tareas repetitivas, ayudamos a los equipos a dedicar más tiempo a creatividad, relaciones con clientes y trabajo con sentido. Desde el 2000 unimos mercadeo y tecnología para negocios en toda la isla.</p><p class="aia-slogan">Automatice tareas. Empodere personas. Transforme negocios.</p></div><div class="aia-card"><h3>Los AI Agents</h3><p>Los AI Agents planifican, crean workflows, usan herramientas inteligentes y toman acciones autónomas hacia una meta. Los configuramos con límites claros y supervisión humana.</p></div></div></section>
<section class="page-section" id="problem"><div class="wrap"><p class="eyebrow">El problema</p><h2>¿Cuánto le está costando la ineficiencia a su negocio?</h2><p class="aia-intro">Cada llamada perdida, respuesta tardía, tarea repetitiva y seguimiento olvidado es tiempo, dinero u oportunidad perdida.</p>
<ul class="aia-problems"><li>{CHECK}<div><h3>Llamadas perdidas</h3><p>Quien llega al voicemail a menudo llama al próximo negocio de la lista.</p></div></li><li>{CHECK}<div><h3>Respuestas lentas</h3><p>Los leads se enfrían cuando toma horas contestar una pregunta.</p></div></li><li>{CHECK}<div><h3>Trabajo manual</h3><p>Entrada de datos, citas y copiar-pegar se comen el día del equipo.</p></div></li><li>{CHECK}<div><h3>Seguimientos olvidados</h3><p>Cotizaciones y prospectos se pierden sin un recordatorio.</p></div></li></ul>
<p class="aia-punch">Su negocio no necesita trabajar más duro. Necesita trabajar más inteligente.</p></div></section>
<section class="page-section" id="before-after"><div class="wrap"><p class="eyebrow">Antes y después</p><h2>Imagine su negocio con AI</h2><div class="aia-ba"><div class="aia-ba-head"><span>Operación tradicional</span><span>Operación con AI</span></div>{ba_html}</div></div></section>
<section class="page-section" id="finder"><div class="wrap"><p class="eyebrow">AI Solutions Finder</p><h2>¿Qué retos enfrenta su negocio?</h2><p class="aia-intro">Seleccione todos los que apliquen. No hace falta dejar contacto para ver resultados.</p>
<div class="aia-tool"><form id="finder-form" onsubmit="return false"><fieldset><legend>Seleccione los retos de su negocio</legend><div class="aia-chips">{chips}</div></fieldset></form>
<div class="aia-tool-side"><h3>Soluciones recomendadas</h3><div id="finder-out" aria-live="polite"></div>{hidden}<a class="btn-ink" href="#assessment" data-req="0">Enviar mis recomendaciones a OjO</a><p class="aia-note">Las recomendaciones son un punto de partida. Confirmamos el ajuste en su evaluación gratis.</p></div></div></div></section>
<section class="page-section" id="solutions"><div class="wrap"><p class="eyebrow">Soluciones</p><h2>Soluciones de automatización con AI</h2><p class="aia-intro">Trece soluciones, adaptadas a su negocio, sus retos y sus metas en Puerto Rico.</p><ul class="aia-grid aia-grid--3">{sol_cards}
<li class="aia-card">{CHECK}<h3>Agenda de citas</h3><p>Agende citas y envíe recordatorios para reducir ausencias.</p></li>
<li class="aia-card">{CHECK}<h3>Automatización de email</h3><p>Clasifique, conteste y enrute correos para que el inbox deje de frenarlo.</p></li>
<li class="aia-card">{CHECK}<h3>Automatización de CRM</h3><p>Mantenga récords y pipelines al día sin entrada manual.</p></li>
<li class="aia-card">{CHECK}<h3>Manejo de reputación</h3><p>Invite a cada cliente a dejar una reseña y prepare respuestas profesionales.</p></li>
<li class="aia-card">{CHECK}<h3>Procesamiento de documentos</h3><p>Extraiga y organice información de formularios, facturas y documentos.</p></li>
</ul></div></section>
<section class="page-section" id="calculator"><div class="wrap"><p class="eyebrow">AI ROI Calculator</p><h2>¿Cuánto podría valer la AI para su negocio?</h2><p class="aia-intro">Entre sus números para estimar valor de productividad, ganancia adicional y retorno. Luego pida una propuesta personalizada.</p>
<div class="aia-calc"><form class="form aia-calc-inputs" id="calc" onsubmit="return false">{calc_inputs}</form>
<div class="aia-calc-out" aria-live="polite"><dl>{calc_dl}</dl>
<div class="aia-bars"><p>Primer año de un vistazo</p><div class="aia-bar"><span>Valor para el negocio</span><span class="aia-bar-track"><i class="aia-bar-fill" id="b-ta"></i><b id="bv-ta"></b></span></div><div class="aia-bar"><span>Inversión en AI</span><span class="aia-bar-track"><i class="aia-bar-fill aia-bar-fill--inv" id="b-fi"></i><b id="bv-fi"></b></span></div><div class="aia-bar"><span>Valor neto</span><span class="aia-bar-track"><i class="aia-bar-fill" id="b-fn"></i><b id="bv-fn"></b></span></div></div>
<div class="aia-calc-actions"><a class="btn-ink" href="#assessment" data-req="1">Quiero mi propuesta personalizada</a><button type="button" class="aia-print-btn" data-print-report>Imprimir o guardar mi reporte (PDF)</button></div></div></div>
<p class="aia-note">Estimados ilustrativos, no garantías. El valor de productividad es el tiempo recuperado para trabajo de más valor; no es necesariamente un ahorro directo en efectivo.</p></div></section>
<section class="page-section" id="readiness"><div class="wrap"><p class="eyebrow">Evaluación de preparación para AI</p><h2>¿Está su negocio listo para la AI?</h2><p class="aia-intro">Conteste 8 preguntas rápidas y reciba una puntuación preliminar y próximos pasos.</p>
<div class="aia-tool"><form id="ready" class="aia-q" onsubmit="return false">{ready_html}</form>
<div class="aia-tool-side"><div class="aia-progress"><span>Progreso</span><span class="aia-progress-track"><span id="ready-bar"></span></span><span><span id="ready-n">0</span> / 8</span></div><h3>Sus resultados</h3><div id="ready-out" aria-live="polite"></div><a class="btn-ink" href="#assessment">Enviar mis resultados a OjO</a><p class="aia-note">Autoevaluación preliminar, no una evaluación técnica validada.</p></div></div></div></section>
'''
        process = '''<section class="page-section" id="how"><div class="wrap"><p class="eyebrow">Cómo trabajamos</p><h2>Su camino a un negocio más inteligente</h2><ol class="aia-steps"><li><span class="aia-step-n">01</span><h3>Descubrir</h3><p>Revisamos su negocio, entendemos sus retos y encontramos las mejores oportunidades de automatización.</p></li><li><span class="aia-step-n">02</span><h3>Diseñar</h3><p>Diseñamos una estrategia de AI y AI Agents a la medida de sus metas.</p></li><li><span class="aia-step-n">03</span><h3>Implementar</h3><p>Construimos, conectamos, probamos y lanzamos las soluciones dentro de su operación.</p></li><li><span class="aia-step-n">04</span><h3>Optimizar</h3><p>Medimos resultados y seguimos mejorando con el tiempo.</p></li></ol></div></section>'''
        trust = '''<section class="page-section" id="trust"><div class="wrap"><p class="eyebrow">Confianza y seguridad</p><h2>AI responsable, con personas al mando</h2><ul class="aia-grid aia-grid--4"><li class="aia-card"><h3>Protección de datos</h3><p>Acceso solo a lo que cada solución necesita, credenciales seguras y reglas claras de manejo de datos.</p></li><li class="aia-card"><h3>Supervisión humana</h3><p>Usted decide qué puede hacer la AI sola. Decisiones importantes y solicitudes sensibles pasan a su equipo.</p></li><li class="aia-card"><h3>Soporte continuo</h3><p>Nos quedamos después del lanzamiento para monitorear, ajustar y mejorar.</p></li><li class="aia-card"><h3>Medición</h3><p>Acordamos los números que importan, como llamadas contestadas o citas agendadas, y los revisamos con usted.</p></li></ul><p class="aia-note">Las conversaciones con AI se identifican siempre como AI, con una forma fácil de hablar con una persona.</p></div></section>'''
        res_links = f'''<section class="page-section"><div class="wrap"><p class="eyebrow">Recursos AI</p><h2>Guías prácticas para dueños de negocio</h2><ul class="aia-linklist aia-linklist--grid"><li><a href="/recursos-ai/guia-automatizacion-ai-pequenos-negocios/">Guía de automatización con AI para pequeños negocios</a></li><li><a href="/recursos-ai/guia-ai-receptionist/">Guía del AI Receptionist 24/7</a></li><li><a href="/recursos-ai/como-estimar-el-roi-de-ai/">Cómo estimar el ROI de AI</a></li><li><a href="/recursos-ai/preparar-su-equipo-para-ai/">Preparar a su equipo para AI</a></li><li><a href="/recursos-ai/ai-agents-vs-chatbots/">AI Agents vs. chatbots tradicionales</a></li></ul><p><a class="btn-link" href="{resources}">Visitar el centro de Recursos AI</a></p></div></section>'''
    else:
        form = f'''<section class="page-section contact" id="assessment"><div class="wrap contact-grid">
        <div class="contact-box"><p class="eyebrow">The future of your business starts today</p><h2 class="section-title" id="form-h">Let’s discover what AI can do for your business.</h2>
        <p class="lead-plain">Schedule a free AI Business Assessment and find opportunities to reduce expenses, improve productivity and increase profitability. We serve all of Puerto Rico.</p>
        <ul class="info"><li><span>Email</span><a href="mailto:info@ojomg.com">info@ojomg.com</a></li><li><span>Phone</span><a href="tel:+17874489030">787-448-9030</a></li></ul></div>
        <form id="form" class="form" action="{FORM}" method="POST">
          <input type="hidden" name="_subject" value="{form_subject}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="page" value="{SITE}{path}">
          <h3>Free AI Business Assessment</h3>
          <label>Name<input name="name" autocomplete="name" required></label>
          <label>Email<input type="email" name="email" autocomplete="email" required></label>
          <label>Phone <small>(optional)</small><input type="tel" name="phone" autocomplete="tel"></label>
          <label>Business name <small>(optional)</small><input name="company" autocomplete="organization"></label>
          <label>Industry<select name="industry"><option>Auto dealership</option><option>Plumbing &amp; Cisterns</option><option>A/C &amp; Cooling</option><option>Electrical</option><option>Welding</option><option>Landscaping</option><option>Roofing &amp; Roof Sealing</option><option>Garage doors</option><option>Pool service</option><option>Pest control</option><option>Painting</option><option>Remodeling</option><option>Appliance repair</option><option>Locksmith</option><option>Handyman</option><option>Alarm and security</option><option>Septic and irrigation</option><option>Water treatment</option><option>Healthcare or dental</option><option>Real estate</option><option>Professional services</option><option>Retail</option><option>Restaurant</option><option>Other</option></select></label>
          <label>Number of employees<select name="employees"><option>1–5</option><option>6–20</option><option>21–50</option><option>51–200</option><option>More than 200</option></select></label>
          <label>Business software you use today <small>(optional)</small><input name="software" placeholder="For example: CRM, Google Workspace, QuickBooks"></label>
          <label>I would like<select name="request" id="req"><option>A Free AI Business Assessment</option><option>A personalized proposal</option><option>A live AI voice demo</option><option>A consultation call</option></select></label>
          <label>What are your biggest operational challenges?<textarea name="message" rows="3" required></textarea></label>
          <label>Repetitive tasks your team handles <small>(optional)</small><textarea name="tasks" rows="2"></textarea></label>
          <label>What would you like to achieve with automation? <small>(optional)</small><textarea name="goals" rows="2"></textarea></label>
          <label class="aia-check"><input type="checkbox" id="inc-calc" checked> Include my calculator, Solutions Finder and Readiness Assessment results</label>
          <input type="hidden" name="calculator_results" id="calc-results" value=""><input type="hidden" name="finder_results" id="finder-results" value=""><input type="hidden" name="readiness_results" id="ready-results" value="">
          <label class="aia-check"><input type="checkbox" name="consent" value="Yes" required> I agree that OjO Marketing Group may contact me by email or phone about my request. We never sell your information. See our <a href="{privacy}">Privacy Policy</a>.</label>
          <label><span id="verify-label">Verification: What is 3 + 4?</span><input type="text" name="verify" id="verify" inputmode="numeric" autocomplete="off" required></label>
          <input type="text" name="_honey" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
          <button class="btn-send" type="submit">Send my request</button>
          <p class="status" id="status" role="status" aria-live="polite"></p>
        </form></div></section>'''
        body_mid = f'''
<section class="page-section" id="benefits"><div class="wrap"><p class="eyebrow">Benefits</p><h2>What can AI do for your business?</h2><p class="aia-intro">Intelligent automation turns everyday operations into measurable business advantages.</p><ul class="aia-grid aia-grid--4">{benefit_html}</ul></div></section>
<section class="page-section" id="philosophy"><div class="wrap aia-philo"><div><p class="eyebrow">Our philosophy</p><h2>Empowering People. Enhancing Businesses.</h2><p>At OjO Marketing Group, we believe artificial intelligence should empower people, enhance human capabilities and create new opportunities for businesses in Puerto Rico.</p><p>By automating repetitive tasks, we help teams dedicate more time to creativity, customer relationships and meaningful work. Since 2000 we have combined marketing and technology for businesses across the island.</p><p class="aia-slogan">Automate tasks. Empower people. Transform businesses.</p></div><div class="aia-card"><h3>AI Agents</h3><p>AI Agents plan, create workflows, use smart tools and take autonomous actions toward a goal. We configure them with clear limits and human oversight.</p></div></div></section>
<section class="page-section" id="problem"><div class="wrap"><p class="eyebrow">The problem</p><h2>How much is inefficiency costing your business?</h2><p class="aia-intro">Every missed call, delayed response, repetitive task and forgotten follow-up is lost time, lost money or a lost opportunity.</p>
<ul class="aia-problems"><li>{CHECK}<div><h3>Missed calls</h3><p>Callers who reach voicemail often call the next business on the list.</p></div></li><li>{CHECK}<div><h3>Slow responses</h3><p>Leads go cold when it takes hours to answer a question.</p></div></li><li>{CHECK}<div><h3>Manual busywork</h3><p>Data entry, scheduling and copy-and-paste eat up your team’s day.</p></div></li><li>{CHECK}<div><h3>Forgotten follow-ups</h3><p>Quotes and prospects slip through the cracks without a reminder.</p></div></li></ul>
<p class="aia-punch">Your business doesn’t need to work harder. It needs to work smarter.</p></div></section>
<section class="page-section" id="before-after"><div class="wrap"><p class="eyebrow">Before and after</p><h2>Imagine your business with AI</h2><div class="aia-ba"><div class="aia-ba-head"><span>Traditional operations</span><span>AI-enhanced operations</span></div>{ba_html}</div></div></section>
<section class="page-section" id="finder"><div class="wrap"><p class="eyebrow">AI Solutions Finder</p><h2>What challenges is your business facing?</h2><p class="aia-intro">Select all that apply. No contact information needed to see your results.</p>
<div class="aia-tool"><form id="finder-form" onsubmit="return false"><fieldset><legend>Select your business challenges</legend><div class="aia-chips">{chips}</div></fieldset></form>
<div class="aia-tool-side"><h3>Your recommended solutions</h3><div id="finder-out" aria-live="polite"></div>{hidden}<a class="btn-ink" href="#assessment" data-req="0">Send my recommendations to OjO</a><p class="aia-note">Recommendations are a starting point. We confirm the right fit during your free assessment.</p></div></div></div></section>
<section class="page-section" id="solutions"><div class="wrap"><p class="eyebrow">Solutions</p><h2>AI automation solutions</h2><p class="aia-intro">Thirteen solutions, customized around your business, challenges and goals in Puerto Rico.</p><ul class="aia-grid aia-grid--3">{sol_cards}
<li class="aia-card">{CHECK}<h3>Appointment Scheduling</h3><p>Book appointments and send reminders to reduce no-shows.</p></li>
<li class="aia-card">{CHECK}<h3>Email Automation</h3><p>Sort, answer and route emails so your inbox stops slowing you down.</p></li>
<li class="aia-card">{CHECK}<h3>CRM Automation</h3><p>Keep customer records and sales pipelines up to date without manual entry.</p></li>
<li class="aia-card">{CHECK}<h3>Reputation Management</h3><p>Invite every customer to leave a review and draft professional responses.</p></li>
<li class="aia-card">{CHECK}<h3>Document Processing</h3><p>Extract and organize information from forms, invoices and documents.</p></li>
</ul></div></section>
<section class="page-section" id="calculator"><div class="wrap"><p class="eyebrow">AI ROI Calculator</p><h2>What could AI be worth to your business?</h2><p class="aia-intro">Enter your own numbers to estimate productivity value, added profit and return. Then request a personalized proposal.</p>
<div class="aia-calc"><form class="form aia-calc-inputs" id="calc" onsubmit="return false">{calc_inputs}</form>
<div class="aia-calc-out" aria-live="polite"><dl>{calc_dl}</dl>
<div class="aia-bars"><p>First year at a glance</p><div class="aia-bar"><span>Business value</span><span class="aia-bar-track"><i class="aia-bar-fill" id="b-ta"></i><b id="bv-ta"></b></span></div><div class="aia-bar"><span>AI Investment</span><span class="aia-bar-track"><i class="aia-bar-fill aia-bar-fill--inv" id="b-fi"></i><b id="bv-fi"></b></span></div><div class="aia-bar"><span>Net value</span><span class="aia-bar-track"><i class="aia-bar-fill" id="b-fn"></i><b id="bv-fn"></b></span></div></div>
<div class="aia-calc-actions"><a class="btn-ink" href="#assessment" data-req="1">Get my personalized proposal</a><button type="button" class="aia-print-btn" data-print-report>Print or save my report (PDF)</button></div></div></div>
<p class="aia-note">Illustrative estimates, not guarantees. Productivity Value is the value of team time reclaimed for higher-value work; it is not necessarily a direct cash saving.</p></div></section>
<section class="page-section" id="readiness"><div class="wrap"><p class="eyebrow">AI Readiness Assessment</p><h2>Is your business ready for AI?</h2><p class="aia-intro">Answer 8 quick questions to get a preliminary score and recommended next steps.</p>
<div class="aia-tool"><form id="ready" class="aia-q" onsubmit="return false">{ready_html}</form>
<div class="aia-tool-side"><div class="aia-progress"><span>Progress</span><span class="aia-progress-track"><span id="ready-bar"></span></span><span><span id="ready-n">0</span> / 8</span></div><h3>Your results</h3><div id="ready-out" aria-live="polite"></div><a class="btn-ink" href="#assessment">Send my results to OjO</a><p class="aia-note">Preliminary self-assessment for guidance only, not a validated technical evaluation.</p></div></div></div></section>
'''
        process = '''<section class="page-section" id="how"><div class="wrap"><p class="eyebrow">How it works</p><h2>Your journey to a smarter business</h2><ol class="aia-steps"><li><span class="aia-step-n">01</span><h3>Discover</h3><p>We review your business, understand your challenges and find the best opportunities for automation.</p></li><li><span class="aia-step-n">02</span><h3>Design</h3><p>We design a customized AI strategy and AI Agents around your goals.</p></li><li><span class="aia-step-n">03</span><h3>Implement</h3><p>We build, connect, test and launch the solutions inside your existing operations.</p></li><li><span class="aia-step-n">04</span><h3>Optimize</h3><p>We measure results and keep improving your solutions over time.</p></li></ol></div></section>'''
        trust = '''<section class="page-section" id="trust"><div class="wrap"><p class="eyebrow">Trust and security</p><h2>Responsible AI, with people in control</h2><ul class="aia-grid aia-grid--4"><li class="aia-card"><h3>Business data protection</h3><p>Access only to what each solution needs, secure credentials and clear rules for how your data is handled.</p></li><li class="aia-card"><h3>Human oversight</h3><p>You decide what AI can do on its own. Important decisions and sensitive requests go to a person on your team.</p></li><li class="aia-card"><h3>Ongoing support</h3><p>We stay with you after launch to monitor, adjust and improve your solutions.</p></li><li class="aia-card"><h3>Performance measurement</h3><p>We agree on the numbers that matter, such as calls answered or appointments booked, and review them with you.</p></li></ul><p class="aia-note">AI conversations are always identified as AI, with an easy way to reach a real person.</p></div></section>'''
        res_links = f'''<section class="page-section"><div class="wrap"><p class="eyebrow">AI Resources</p><h2>Practical guides for business owners</h2><ul class="aia-linklist aia-linklist--grid"><li><a href="/en/ai-resources/small-business-ai-automation-guide/">The Small Business AI Automation Guide</a></li><li><a href="/en/ai-resources/ai-receptionist-guide/">The 24/7 AI Receptionist Guide</a></li><li><a href="/en/ai-resources/how-to-estimate-ai-roi/">How to Estimate the ROI of AI Automation</a></li><li><a href="/en/ai-resources/preparing-your-team-for-ai/">Preparing Your Team for AI Automation</a></li><li><a href="/en/ai-resources/ai-agents-vs-chatbots/">AI Agents vs. Traditional Chatbots</a></li></ul><p><a class="btn-link" href="{resources}">Visit the AI Resource Center</a></p></div></section>'''

    crumb_items = [(home, "Inicio" if es else "Home"), (None, "AI y Automatización" if es else "AI & Automation")]
    body = hero(path, "AI Business Solutions" if not es else "Soluciones de AI para negocios", h1, lead, crumb_items) + f'<main id="contenido">{body_mid}{demo_block}<section class="page-section" id="industries"><div class="wrap"><p class="eyebrow">{"Industrias" if es else "Industries"}</p><h2>{"Soluciones para negocios en Puerto Rico" if es else "Solutions for Puerto Rico businesses"}</h2><ul class="aia-grid aia-grid--2">{ind_html}</ul>{ind_more}</div></section>{process}{trust}{faq_html(faq, "Preguntas frecuentes" if es else "Frequently asked questions")}{res_links}{form}</main>'
    extra_ld = ld_graph(
        service_ld(path, "AI y Automatización" if es else "AI & Automation", desc),
        crumbs_ld([(home, "Inicio" if es else "Home"), (path, "AI y Automatización" if es else "AI & Automation")]),
        faq_ld(faq),
    )
    write_page(path, page_shell(path, title, desc, body, extra_ld, extra_scripts='  <script src="/assets/ojo-ai-tools.js" defer></script>\n'))


def sub_ai_page(path, slug, data):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    hub = "/inteligencia-artificial/" if es else "/en/ai-automation/"
    title, desc, h1, lead = data["title"], data["desc"], data["h1"], data["lead"]
    benefits = data["benefits"]
    features = data["features"]
    example_h, steps = data["example"]
    faq = data["faq"]
    ben = "".join(f'<li class="aia-card">{CHECK}<h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in benefits)
    feat = "".join(f"<li>{e(x)}</li>" for x in features)
    flow = "".join(f'<li><span class="aia-n">{i}</span><div><h4>{e(t)}</h4><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(steps, 1))
    others = []
    for s, esn, enn in AI_SOLUTIONS:
        if s == slug:
            continue
        href = f"/inteligencia-artificial/{s}/" if es else f"/en/ai-automation/{s}/"
        others.append(f'<li><a href="{href}">{e(esn if es else enn)}</a></li>')
    process = (
        [("Descubrir", "Revisamos su negocio y dónde encaja esta solución."), ("Diseñar", "Diseñamos el workflow, las reglas y el pase a su equipo."), ("Implementar", "Construimos, conectamos, probamos y lanzamos."), ("Optimizar", "Medimos resultados y seguimos mejorando.")]
        if es else
        [("Discover", "We review your business and where this solution fits best."), ("Design", "We design the workflow, rules and handoffs to your team."), ("Implement", "We build, connect, test and launch."), ("Optimize", "We measure results and keep improving.")]
    )
    steps_html = "".join(f'<li><span class="aia-step-n">0{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(process, 1))
    crumb = [(home, "Inicio" if es else "Home"), (hub, "AI y Automatización" if es else "AI & Automation"), (None, data["short"])]
    body = hero(path, "Servicio de AI" if es else "AI Automation Service", h1, lead, crumb, hub + "#assessment") + f'''<main id="contenido">
<section class="page-section"><div class="wrap"><p class="eyebrow">{"Beneficios" if es else "Benefits"}</p><h2>{"Por qué los negocios eligen " + e(data["short"]) if es else "Why businesses choose " + e(data["short"])}</h2><ul class="aia-grid aia-grid--3">{ben}</ul></div></section>
<section class="page-section"><div class="wrap"><p class="eyebrow">{"Cómo funciona" if es else "How it works"}</p><h2>{"De la primera conversación a resultados medibles" if es else "From first conversation to measurable results"}</h2><ol class="aia-steps">{steps_html}</ol></div></section>
<section class="page-section"><div class="wrap"><p class="eyebrow">{"Ejemplo ilustrativo" if es else "Illustrative workflow"}</p><div class="aia-usecase"><p class="tag">{"Escenario de ejemplo" if es else "Example scenario"}</p><h2>{e(example_h)}</h2><ol class="aia-flow">{flow}</ol></div><p class="aia-note">{"Este es un ejemplo ilustrativo. No es un resultado de un cliente específico." if es else "This is an illustrative example. It is not a result from a specific client."}</p></div></section>
<section class="page-section"><div class="wrap aia-cols"><div><p class="eyebrow">{"Qué incluye" if es else "What's included"}</p><h2>{"Funciones y capacidades" if es else "Features and capabilities"}</h2><ul class="feature-list">{feat}</ul></div><div><h3>{"Otras soluciones" if es else "Other AI services"}</h3><ul class="aia-linklist">{"".join(others)}</ul></div></div></section>
{faq_html(faq, "Preguntas frecuentes" if es else "Frequently asked questions")}
{cta_band(path)}
</main>'''
    extra = ld_graph(
        service_ld(path, data["short"], desc),
        crumbs_ld([(home, "Inicio" if es else "Home"), (hub, "AI y Automatización" if es else "AI & Automation"), (path, data["short"])]),
        faq_ld(faq),
    )
    write_page(path, page_shell(path, title, desc, body, extra))


AI_PAGES = {
    "ai-receptionist": {
        "es": {
            "short": "AI Receptionist",
            "title": "AI Receptionist en Puerto Rico | OjO Marketing Group",
            "desc": "AI Receptionist bilingüe para negocios en Puerto Rico: contesta llamadas 24/7, agenda citas y pasa llamadas urgentes a su equipo. 787-448-9030.",
            "h1": "AI Receptionist para negocios en Puerto Rico",
            "lead": "Conteste cada llamada, de día o de noche, en español o inglés. Un AI Receptionist saluda, recoge lo que su equipo necesita y pasa las llamadas urgentes a una persona.",
            "benefits": [("Menos llamadas perdidas", "Las llamadas en el almuerzo, fuera de horas y fines de semana siguen recibiendo respuesta."), ("Respuestas más rápidas", "Quien llama recibe ayuda de inmediato en vez de esperar un callback."), ("Bilingüe", "Atienda clientes en español e inglés con la misma calidad."), ("Mejores récords", "Cada llamada puede resumirse con los datos y la solicitud."), ("Equipo apoyado por AI", "Su personal pasa menos tiempo en llamadas repetitivas."), ("Escalamiento humano", "Las llamadas urgentes o sensibles se transfieren a su equipo.")],
            "features": ["Saludo, voz y guion a la medida de su negocio", "Respuestas con información que usted aprueba", "Resúmenes y datos del lead enviados a su equipo", "Agenda de citas con calendarios compatibles", "Reglas de transferencia que usted controla", "Integración opcional con su CRM"],
            "example": ("AI Receptionist para un negocio de servicios en Puerto Rico", [("El cliente llama", "Durante o fuera del horario regular."), ("El AI Receptionist contesta", "Saluda, se identifica como AI y pregunta cómo puede ayudar."), ("Se califica la solicitud", "Se recogen tipo de servicio, pueblo y urgencia."), ("Cita o transferencia", "Agenda un horario o transfiere llamadas urgentes."), ("Se envía confirmación", "El cliente recibe los detalles por texto o email."), ("Se notifica al equipo", "Un resumen entra al CRM y llega a la persona indicada.")]),
            "faq": [("¿Quien llama sabrá que habla con AI?", "Sí. Recomendamos que el AI Receptionist se identifique como AI y siempre ofrezca hablar con una persona."), ("¿Puede transferir llamadas a mi equipo?", "Sí. Usted decide cuáles se transfieren, cuándo y a quién."), ("¿Puedo conservar mi número?", "En muchos casos, sí. Las llamadas pueden desviarse al AI Receptionist en ciertos horarios."), ("¿Cuánto cuesta?", "Depende del volumen, las funciones y las integraciones. Damos un estimado después de la evaluación gratis.")],
        },
        "en": {
            "short": "AI Receptionist",
            "title": "AI Receptionist in Puerto Rico | OjO Marketing Group",
            "desc": "Bilingual AI Receptionist for Puerto Rico businesses: answers calls 24/7, books appointments and routes urgent calls to your team. 787-448-9030.",
            "h1": "AI Receptionist for Puerto Rico Businesses",
            "lead": "Answer every call, day or night, in English or Spanish. An AI Receptionist greets callers, collects what your team needs and routes urgent calls to a real person.",
            "benefits": [("Fewer missed calls", "Calls during lunch, after hours and weekends still get a consistent answer."), ("Faster responses", "Callers get help right away instead of waiting for a callback."), ("Bilingual by design", "Serve English- and Spanish-speaking customers with the same quality."), ("Better customer records", "Every call can be summarized with the caller’s details and request."), ("Team supported by AI", "Staff spend less time on repetitive calls."), ("Human escalation", "Urgent or sensitive calls are transferred to your team.")],
            "features": ["Custom greeting, voice and call scripts", "Answers from information you approve", "Call summaries and lead details sent to your team", "Appointment booking with compatible calendars", "Urgent-call routing rules you control", "Optional CRM integration"],
            "example": ("AI Receptionist for a Puerto Rico service business", [("Customer calls", "During or outside regular business hours."), ("AI Receptionist answers", "Greets the caller, identifies itself as AI and asks how it can help."), ("Request is qualified", "Service type, town and urgency are collected."), ("Appointment or transfer", "Books a time or transfers urgent calls."), ("Confirmation is sent", "The customer receives details by text or email."), ("Team is notified", "A summary is added to your CRM and sent to the right person.")]),
            "faq": [("Will callers know they are talking to AI?", "Yes. We recommend the AI Receptionist identifies itself as AI and always offers a way to reach a person."), ("Can it transfer calls to my team?", "Yes. You decide which calls are transferred, when, and to whom."), ("Can I keep my current phone number?", "In many cases, yes. Calls can be forwarded to the AI Receptionist at certain times."), ("What does it cost?", "It depends on call volume, features and integrations. We provide a quote after the free assessment.")],
        },
    },
}



def clip_lead(text, limit=110):
    """Shorten a lead for the meta description without cutting a word in half."""
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(" ,;:.") + "."

def generic_ai(slug, es_short, en_short, es_lead, en_lead, es_bens, en_bens, es_feat, en_feat, es_ex, en_ex, es_faq, en_faq):
    return {
        "es": {
            "short": es_short,
            "title": f"{es_short} en Puerto Rico | OjO Marketing Group",
            "desc": f"{es_short} para negocios en Puerto Rico. {clip_lead(es_lead)} 787-448-9030.",
            "h1": f"{es_short} para negocios en Puerto Rico",
            "lead": es_lead,
            "benefits": es_bens, "features": es_feat, "example": es_ex, "faq": es_faq,
        },
        "en": {
            "short": en_short,
            "title": f"{en_short} in Puerto Rico | OjO Marketing Group",
            "desc": f"{en_short} for businesses in Puerto Rico. {clip_lead(en_lead)} 787-448-9030.",
            "h1": f"{en_short} for Puerto Rico Businesses",
            "lead": en_lead,
            "benefits": en_bens, "features": en_feat, "example": en_ex, "faq": en_faq,
        },
    }


AI_PAGES["ai-voice-agents"] = generic_ai(
    "ai-voice-agents", "AI Voice Agents", "AI Voice Agents",
    "Más allá de contestar el teléfono. Los AI Voice Agents sostienen conversaciones naturales para calificar leads, contestar preguntas, dar seguimiento y agendar citas, en español e inglés.",
    "Go beyond answering the phone. AI Voice Agents hold natural conversations to qualify leads, answer questions, follow up and book appointments, in English and Spanish.",
    [("Conversaciones naturales", "La voz suena conversacional y sigue el guion que usted aprueba."), ("Calificación por teléfono", "Hace las preguntas correctas y pasa leads organizados a su equipo."), ("Seguimiento a tiempo", "Devuelve consultas mientras el interés está alto."), ("Consistencia", "Cada llamada recibe la misma información y el mismo tono."), ("Escala con la demanda", "Atiende picos de llamadas sin largas esperas."), ("Personas al mando", "Usted define qué puede hacer el agente y cuándo entra una persona.")],
    [("Natural conversations", "Modern voice technology sounds conversational and follows the script you approve."), ("Lead qualification by phone", "Asks the right questions and passes organized leads to your team."), ("Prompt follow-up", "Returns inquiries while interest is high."), ("Consistent every time", "Every caller gets the same accurate information."), ("Scales with demand", "Handles call spikes without long hold times."), ("People stay in control", "You set what the agent can do and when a person takes over.")],
    ["Conversaciones entrantes y salientes con permiso", "Base de conocimiento con su información aprobada", "Preguntas de calificación y reglas", "Agenda y confirmaciones", "Resúmenes de llamada donde esté permitido", "Avisos, consentimiento y transferencia humana"],
    ["Inbound and permission-based outbound conversations", "Knowledge base from your approved information", "Lead qualification questions and scoring rules", "Calendar booking and confirmations", "Call summaries where permitted", "Disclosures, consent handling and human transfer"],
    ("AI Voice Agent dando seguimiento a una consulta web", [("El lead envía un formulario", "Un prospecto pide información en su página."), ("El agente llama", "Con permiso, el AI Voice Agent llama en minutos."), ("Se califican las necesidades", "Se confirman presupuesto, tiempo y servicio."), ("Se agenda la cita", "El agente ofrece horarios y confirma uno."), ("Se actualiza el CRM", "Notas y próximos pasos quedan registrados."), ("Se avisa al vendedor", "Su equipo recibe un resumen antes de la cita.")]),
    ("AI Voice Agent following up on a web inquiry", [("Lead submits a form", "A prospect requests information on your website."), ("Agent calls back", "With permission, the AI Voice Agent calls within minutes."), ("Needs are qualified", "Budget, timing and service needs are confirmed."), ("Appointment is booked", "The agent offers times and confirms one."), ("CRM is updated", "Notes and next steps are recorded."), ("Salesperson is notified", "Your team receives a summary before the appointment.")]),
    [("¿En qué se diferencia de un AI Receptionist?", "El AI Receptionist se enfoca en contestar y enrutar. Los AI Voice Agents manejan conversaciones más largas, orientadas a una meta."), ("¿Sigue las reglas de llamadas?", "Las llamadas salientes deben respetar consentimiento. Diseñamos workflows con contacto basado en permiso."), ("¿Puedo probar un demo?", "Sí. Visite los demos en vivo en la página de AI y Automatización."), ("¿Puede hablar español?", "Sí. Se configuran para español, inglés o ambos.")],
    [("How is this different from an AI Receptionist?", "An AI Receptionist focuses on answering and routing. AI Voice Agents handle longer, goal-driven conversations."), ("Do they follow calling rules?", "Outbound calls must respect consent. We design permission-based workflows."), ("Can I try a demo?", "Yes. Visit the live demos on the AI & Automation page."), ("Can the agent speak Spanish?", "Yes. Agents can be configured for English, Spanish or both.")],
)

AI_PAGES["ai-website-assistants"] = generic_ai(
    "ai-website-assistants", "AI Website Assistants", "AI Website Assistants",
    "Convierta su página web en un canal de servicio y captura de leads 24/7. Los AI Website Assistants entienden preguntas naturales, contestan con su información aprobada y pasan la conversación a su equipo cuando hace falta.",
    "Turn your website into a 24/7 customer service and lead-capture channel. AI Website Assistants understand natural questions, answer from your approved information and hand off to your team when needed.",
    [("Servicio 24/7", "Los visitantes reciben respuestas a cualquier hora."), ("Más leads capturados", "Las conversaciones se convierten en leads organizados."), ("Más flexibles que menús rígidos", "Los AI Agents entienden preguntas naturales."), ("Respuestas bilingües", "Contestan en el idioma del visitante."), ("Menos email repetitivo", "Las preguntas comunes se contestan antes de llegar a su inbox."), ("Insights", "Aprenda qué preguntan más sus clientes.")],
    [("24/7 customer service", "Visitors get accurate answers at any hour."), ("More leads captured", "Conversations become organized leads."), ("More flexible than rigid menus", "AI Agents understand natural questions."), ("Bilingual answers", "Respond in the visitor’s language."), ("Less repetitive email", "Common questions are answered before they reach your inbox."), ("Insights from questions", "Learn what customers ask most.")],
    ["Entrenado con su página, servicios y preguntas frecuentes", "Captura de leads con consentimiento", "Agenda de citas con herramientas compatibles", "Pase a una persona por email, texto o chat", "Diseño alineado a su marca", "Reportes de conversaciones"],
    ["Trained on your website, services and FAQs", "Lead capture with consent language", "Appointment booking with compatible tools", "Handoff to a person by email, text or chat", "Brand-matched design", "Conversation reports"],
    ("AI Website Assistant para un negocio de servicios", [("El visitante pregunta", "¿Atienden mi pueblo y cuándo pueden venir?"), ("El asistente contesta", "Usa su área de servicio, horarios y políticas aprobadas."), ("Se identifica la necesidad", "Hace unas preguntas para entender la solicitud."), ("Se captura el lead", "Recoge nombre, teléfono y horario preferido con consentimiento."), ("Se pide la cita", "Agenda o solicita un horario en su calendario."), ("El equipo da seguimiento", "La conversación llega a su equipo y al CRM.")]),
    ("AI Website Assistant for a service business", [("Visitor asks a question", "Do you service my area, and how soon can you come?"), ("Assistant answers", "Uses your approved service area, hours and policies."), ("Need is identified", "Asks a few questions to understand the request."), ("Lead is captured", "Collects name, phone and preferred time with consent."), ("Appointment requested", "Books or requests a time in your calendar."), ("Team follows up", "The conversation is sent to your team and CRM.")]),
    [("¿El asistente puede inventar datos?", "Lo configuramos para contestar con su información aprobada y decir cuando no sabe, ofreciendo conectar al visitante con su equipo."), ("¿Funciona con mi página?", "La mayoría de las páginas pueden añadir un asistente. Confirmamos compatibilidad en la evaluación."), ("¿Puede capturar leads?", "Sí. Puede recoger datos de contacto con consentimiento y enviarlos a su email o CRM."), ("¿En qué se diferencia de un chatbot tradicional?", "Los chatbots tradicionales siguen menús fijos. Los AI Website Assistants entienden lenguaje natural y pueden tomar acciones como agendar citas.")],
    [("Will the assistant make things up?", "We configure it to answer from your approved information and to say when it doesn’t know, offering to connect the visitor with your team."), ("Does it work with my website?", "Most websites can add an assistant. We confirm compatibility during the assessment."), ("Can it collect leads?", "Yes. It can collect contact details with consent and send them to your email or CRM."), ("How is it different from a traditional chatbot?", "Traditional chatbots follow fixed menus. AI Website Assistants understand natural language and can take actions such as booking appointments.")],
)

AI_PAGES["ai-sales-automation"] = generic_ai(
    "ai-sales-automation", "AI Sales Automation", "AI Sales Automation",
    "Califique leads y dé seguimiento automático para que más prospectos se conviertan en clientes. Incluye agenda de citas, recordatorios y automatización de CRM.",
    "Qualify leads and follow up automatically so more prospects become customers. Includes appointment scheduling, reminders and CRM automation.",
    [("Respuesta más rápida al lead", "Las consultas nuevas reciben respuesta en minutos."), ("Seguimiento consistente", "Las secuencias evitan que un lead o estimado se olvide."), ("Más citas", "Los leads pueden agendar en su calendario, con recordatorios."), ("CRM más limpio", "Contactos, notas y etapas se actualizan sin entrada manual."), ("Seguimiento de estimados", "Recupere ventas potenciales con recordatorios a tiempo."), ("Equipo de ventas apoyado", "Sus vendedores usan el tiempo en conversaciones, no en data entry.")],
    [("Faster speed to lead", "New inquiries get a helpful response in minutes."), ("Consistent follow-up", "Sequences make sure no lead or estimate is forgotten."), ("More appointments", "Leads can book into your calendar, with reminders."), ("A cleaner CRM", "Contacts, notes and stages update without manual entry."), ("Estimate follow-up", "Recover potential sales with timely reminders."), ("Sales teams supported by AI", "Salespeople spend time on conversations, not data entry.")],
    ["Respuesta inmediata por texto y email", "Reglas de calificación y enrutamiento", "Agenda de citas y recordatorios", "Secuencias de seguimiento de estimados", "Automatización de CRM y pipeline", "Clasificación de email y borradores para el inbox de ventas"],
    ["Instant lead response by text and email", "Lead qualification and routing rules", "Appointment scheduling and reminders", "Estimate follow-up sequences", "CRM automation and pipeline updates", "Email sorting and suggested replies for sales inboxes"],
    ("Seguimiento automático de estimados", [("Se envía el estimado", "Su equipo envía una cotización."), ("La AI rastrea la oportunidad", "El estimado queda en el CRM con un calendario de seguimiento."), ("Recordatorios amables", "Salen textos o emails en los días que usted elija."), ("Se contestan preguntas", "Las preguntas comunes se contestan; las complejas van a su equipo."), ("El cliente agenda", "El cliente aprueba o pide un horario para hablar."), ("El dueño ve el pipeline", "Un reporte muestra estimados abiertos, ganados y perdidos.")]),
    ("Automatic estimate follow-up", [("Estimate is sent", "Your team sends a quote."), ("AI tracks the opportunity", "The quote is logged in your CRM with a follow-up schedule."), ("Friendly reminders", "Texts or emails go out on the days you choose."), ("Questions are answered", "Common questions are answered; complex ones go to your team."), ("Customer books", "The customer approves or books a time to talk."), ("Owner sees the pipeline", "A report shows open, won and lost estimates.")]),
    [("¿Puede funcionar con mi CRM?", "Muchos CRM permiten integraciones. Confirmamos opciones en la evaluación."), ("¿La AI puede negociar precios?", "Recomendamos compartir solo información aprobada y dejar la negociación a su equipo."), ("¿Incluye agenda de citas?", "Sí. Podemos agendar citas y enviar recordatorios para reducir ausencias.")],
    [("Does it work with my CRM?", "Many CRMs support integrations. We confirm options during the assessment."), ("Can AI negotiate prices?", "We recommend sharing only approved information and leaving negotiation to your team."), ("Does it include appointment scheduling?", "Yes. We can book appointments and send reminders to reduce no-shows.")],
)

AI_PAGES["workflow-automation"] = generic_ai(
    "workflow-automation", "Workflow Automation", "Workflow Automation",
    "Conecte las apps que ya usa y automatice los pasos entre ellas: email, documentos, formularios y tareas repetitivas, con revisión humana donde importa.",
    "Connect the apps you already use and automate the steps in between: email, documents, forms and repetitive tasks, with human review where it matters.",
    [("Menos data entry", "La información fluye entre formularios, CRM, hojas y contabilidad."), ("Más precisión", "Los pasos repetitivos se hacen igual cada vez."), ("Documentos", "Extraiga datos de facturas, formularios y documentos."), ("Inbox más inteligente", "Clasifique, enrute y prepare borradores de correos de rutina."), ("Tiempo recuperado", "Su equipo se enfoca en clientes y trabajo de más valor."), ("Hecho para crecer", "Añada automatizaciones según cambien su negocio y herramientas.")],
    [("Less manual data entry", "Information flows between forms, CRM, spreadsheets and accounting tools."), ("More accuracy", "Repetitive steps are done the same way every time."), ("Document processing", "Extract details from invoices, forms and documents."), ("Smarter inboxes", "Classify, route and draft replies to routine emails."), ("Reclaimed time", "Your team focuses on customers and higher-value work."), ("Built to grow", "Add automations as your business and tools change.")],
    ["Diseño y documentación del workflow", "Conexiones con plataformas como n8n, Make o Zapier, según evaluación", "Extracción de datos de documentos y facturas", "Clasificación, enrutamiento y borradores de email", "Pasos de aprobación y revisión humana", "Monitoreo, alertas y optimización"],
    ["Workflow design and documentation", "App connections using platforms such as n8n, Make or Zapier, subject to assessment", "Document and invoice data extraction", "Email classification, routing and drafting", "Approval steps and human review", "Monitoring, error alerts and ongoing optimization"],
    ("Procesamiento de facturas y documentos", [("Llega el documento", "Una factura de proveedor llega por email."), ("La AI lee el documento", "Se extraen proveedor, monto, fecha y partidas."), ("Se revisan reglas", "Los totales se comparan con lo esperado."), ("Una persona revisa excepciones", "Lo inusual se marca para aprobación."), ("Se actualizan sistemas", "Los datos aprobados pasan a contabilidad u hojas."), ("Se comparte un resumen", "Un resumen diario muestra lo procesado.")]),
    ("Invoice and document processing", [("Document arrives", "A vendor invoice arrives by email."), ("AI reads the document", "Vendor, amount, due date and line items are extracted."), ("Rules are checked", "Totals are compared with expected amounts."), ("A person reviews exceptions", "Anything unusual is flagged for approval."), ("Systems are updated", "Approved data is sent to accounting or spreadsheets."), ("Summary is shared", "A daily summary shows what was processed.")]),
    [("¿Tengo que cambiar todo mi software?", "No. Primero conectamos lo que ya usa, cuando la plataforma lo permite."), ("¿Quién aprueba excepciones?", "Usted define qué se automatiza y qué requiere revisión humana."), ("¿Pueden automatizar el email?", "Sí. Clasificar, enrutar y preparar borradores de correos de rutina es un caso común.")],
    [("Do I have to replace my software?", "No. We first connect what you already use, when the platform allows it."), ("Who approves exceptions?", "You define what is automated and what needs human review."), ("Can you automate email?", "Yes. Sorting, routing and drafting routine emails is a common use case.")],
)

AI_PAGES["ai-marketing-automation"] = generic_ai(
    "ai-marketing-automation", "AI Marketing Automation", "AI Marketing Automation",
    "Automatice campañas, nutra leads y mantenga a sus clientes conectados, en español e inglés, con revisión de su equipo antes de publicar.",
    "Automate campaigns, nurture leads and keep customers engaged, in English and Spanish, with your team reviewing content before it goes out.",
    [("Nutrición de leads", "Mensajes útiles y a tiempo que acercan al prospecto a una decisión."), ("Mejor reputación", "Invite a cada cliente a dejar una reseña y prepare respuestas."), ("Retención", "Recordatorios de servicio y seguimiento traen clientes de vuelta."), ("Apoyo de contenido", "Borradores de posts, emails y ofertas, revisados por su equipo."), ("Campañas bilingües", "Llegue a clientes en español e inglés."), ("Reportes claros", "Vea qué campañas generan respuestas y citas.")],
    [("Lead nurturing", "Helpful, timely messages that move prospects toward a decision."), ("Stronger reputation", "Invite every customer to leave a review and draft responses."), ("Customer retention", "Service reminders and check-ins bring customers back."), ("Content support", "Drafts of posts, emails and offers, reviewed by your team."), ("Bilingual campaigns", "Reach English- and Spanish-speaking customers."), ("Clear reporting", "See which campaigns generate responses and appointments.")],
    ["Secuencias de email y texto", "Invitaciones a reseñas y borradores de respuesta", "Recordatorios de servicio y mantenimiento", "Borradores de Social Media y email para aprobación humana", "Segmentación y personalización", "Reportes de campañas"],
    ["Email and text nurturing sequences", "Review invitations and response drafts", "Service and maintenance reminders", "Social Media and email drafts for human approval", "Audience segmentation and personalization", "Campaign performance reports"],
    ("Solicitudes de reseñas", [("Se completa el trabajo", "Un servicio o venta se marca como completado."), ("Mensaje de agradecimiento", "El cliente recibe un agradecimiento por texto o email."), ("Invitación a reseña", "Cada cliente es invitado a compartir su experiencia."), ("Se enruta el feedback", "Las preocupaciones llegan a un manager."), ("Se preparan respuestas", "La AI redacta respuestas para que su equipo apruebe."), ("Se miden resultados", "Un reporte mensual muestra actividad y tendencias.")]),
    ("Customer review requests", [("Job is completed", "A service or sale is marked complete."), ("Thank-you message", "The customer receives a thank-you by text or email."), ("Review invitation", "Every customer is invited to share feedback."), ("Feedback is routed", "Concerns go to a manager for personal follow-up."), ("Responses are drafted", "AI drafts replies for your team to approve."), ("Results are tracked", "A monthly report shows review activity and trends.")]),
    [("¿La AI publica sola en redes?", "Podemos preparar borradores; su equipo aprueba antes de publicar."), ("¿Pueden pedir reseñas a todos los clientes?", "Sí. Invitamos a cada cliente, sin filtrar solo a quienes sabemos que están contentos."), ("¿Funciona con Social Media?", "Sí. Combinamos automatización con su manejo de redes cuando aplica.")],
    [("Does AI post to social on its own?", "We can prepare drafts; your team approves before publishing."), ("Can you request reviews from every customer?", "Yes. We invite every customer, without filtering only happy ones."), ("Does this work with Social Media?", "Yes. We combine automation with your social media work when it fits.")],
)

AI_PAGES["ai-business-intelligence"] = generic_ai(
    "ai-business-intelligence", "AI Business Intelligence", "AI Business Intelligence",
    "Convierta datos del negocio en reportes claros, insights e indicadores. Menos tiempo armando hojas de cálculo y más tiempo decidiendo.",
    "Turn business data into clear reports, insights and performance indicators. Less time assembling spreadsheets and more time deciding.",
    [("Reportes diarios", "Empiece el día con los números que importan, entregados solos."), ("Insights en lenguaje claro", "Pregunte sobre sus datos y reciba respuestas claras."), ("Una vista del negocio", "Combine información de varias herramientas en un panel."), ("Tendencias a tiempo", "Vea cambios en leads, ventas o costos antes de que crezcan."), ("Mejores decisiones", "Mida los indicadores conectados a sus metas."), ("Menos tiempo en reportes", "Deje de armar hojas a mano cada semana.")],
    [("Daily performance reports", "Start each day with the numbers that matter, delivered automatically."), ("Plain-language insights", "Ask questions about your data and get clear answers."), ("One view of the business", "Combine information from multiple tools into one dashboard."), ("Spot trends earlier", "See changes in leads, sales or costs before they grow."), ("Better decisions", "Track the indicators connected to your goals."), ("Less time building reports", "Stop assembling spreadsheets by hand every week.")],
    ["Planificación de indicadores (KPI)", "Reportes diarios, semanales y mensuales", "Paneles con sus herramientas actuales, según evaluación", "Resúmenes y preguntas en lenguaje claro", "Alertas cuando cambian números importantes", "Controles de acceso y privacidad"],
    ["KPI planning", "Automated daily, weekly and monthly reports", "Dashboards from your existing tools, subject to assessment", "Plain-language summaries and Q&A", "Alerts when important numbers change", "Data access controls and privacy safeguards"],
    ("Reporte diario de desempeño", [("Se recogen datos", "Durante la noche se toman datos del CRM, calendario y contabilidad."), ("Se organizan números", "Se calculan leads, citas, ventas y estimados abiertos."), ("La AI resume", "Un resumen corto destaca qué cambió y qué necesita atención."), ("Se entrega el reporte", "Dueños y managers lo reciben por email."), ("Se contestan preguntas", "Los managers pueden preguntar sobre los datos."), ("Se revisan metas", "Las tendencias del mes se comparan con sus objetivos.")]),
    ("Daily business performance report", [("Data is collected", "Overnight, data is pulled from CRM, calendar and accounting tools."), ("Numbers are organized", "Leads, appointments, sales and open estimates are calculated."), ("AI summarizes", "A short summary highlights what changed and what needs attention."), ("Report is delivered", "Owners and managers receive it by email."), ("Questions are answered", "Managers can ask follow-up questions about the data."), ("Goals are reviewed", "Monthly trends are compared with your targets.")]),
    [("¿Necesito un sistema de BI caro?", "No siempre. A menudo empezamos con las herramientas que ya usa."), ("¿La AI puede inventar números?", "Los reportes se basan en sus datos. Revisamos fuentes y dejamos claro qué es estimado."), ("¿Puedo preguntar en español?", "Sí. Los resúmenes pueden prepararse en español, inglés o ambos.")],
    [("Do I need an expensive BI system?", "Not always. We often start with the tools you already use."), ("Can AI invent numbers?", "Reports are based on your data. We review sources and make estimates clear."), ("Can I ask questions in Spanish?", "Yes. Summaries can be prepared in English, Spanish or both.")],
)

AI_PAGES["ai-consulting-integration"] = generic_ai(
    "ai-consulting-integration", "AI Consulting e Integration", "AI Consulting & Integration",
    "Una hoja de ruta clara, AI Business Assistants internos, integración con sus herramientas y capacitación para su equipo, con personas al mando.",
    "A clear AI roadmap, internal AI Business Assistants, integration with your tools and team training, with people in control.",
    [("Hoja de ruta clara", "Priorice las oportunidades con mejor valor potencial."), ("AI Business Assistants", "Asistentes internos que contestan con sus políticas y conocimiento."), ("Implementación segura", "Controles de acceso, reglas de datos y supervisión humana desde el día uno."), ("Capacitación", "Ayude a su gente a usar AI con confianza."), ("Integración", "Conecte AI con CRM, Google Workspace, calendarios y apps, según evaluación."), ("Optimización continua", "Mida resultados y mejore con el tiempo.")],
    [("A clear AI roadmap", "Prioritize the opportunities with the best potential value."), ("AI Business Assistants", "Internal assistants that answer using your policies and knowledge."), ("Safe implementation", "Access controls, data rules and human oversight from day one."), ("Team training", "Help your people use AI confidently."), ("Integration", "Connect AI with CRM, Google Workspace, calendars and apps, subject to assessment."), ("Ongoing optimization", "Measure results and improve over time.")],
    ["Evaluación de oportunidades y preparación", "Plan de 30/60/90 días", "AI Business Assistants para conocimiento interno", "Integración con software existente, según evaluación", "Capacitación y guías de uso", "Políticas de protección de datos y supervisión humana"],
    ["AI opportunity and readiness assessment", "Prioritized 30/60/90-day plan", "Custom AI Business Assistants for internal knowledge", "Integration with existing software, subject to assessment", "Team training and usage guidelines", "Data protection and human oversight policies"],
    ("Asistente de conocimiento para empleados", [("Se reúne el conocimiento", "Políticas, procedimientos, listas de precios y preguntas frecuentes."), ("Se configura el asistente", "Un asistente privado con reglas de acceso."), ("El equipo pregunta", "¿Cuál es nuestro proceso de garantía?"), ("Las respuestas citan fuentes", "Las respuestas apuntan al documento interno."), ("Se marcan huecos", "Las preguntas sin respuesta muestran dónde falta documentación."), ("Baja el tiempo de adiestramiento", "Los nuevos encuentran respuestas más rápido.")]),
    ("Employee knowledge assistant", [("Knowledge is gathered", "Policies, procedures, price lists and FAQs."), ("Assistant is configured", "A private assistant with access rules."), ("Team asks questions", "What is our warranty process?"), ("Answers cite sources", "Responses point to the internal document."), ("Gaps are flagged", "Unanswered questions show where documentation needs updating."), ("Training time is reduced", "New team members find answers faster.")]),
    [("¿Por dónde empiezo?", "Con la evaluación de AI gratis. Trazamos primeros pasos sin compromiso."), ("¿Capacitan al equipo?", "Sí. Incluimos adiestramiento práctico y guías de uso."), ("¿Trabajan con Google Workspace?", "Sí. Somos revendedor autorizado y podemos conectar AI con su correo y documentos cuando aplica.")],
    [("Where do I start?", "With the free AI Business Assessment. We map first steps with no obligation."), ("Do you train the team?", "Yes. We include practical training and usage guidelines."), ("Do you work with Google Workspace?", "Yes. We are an authorized reseller and can connect AI with your email and documents when it fits.")],
)


def industry_page(path, data):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    hub = "/industrias/" if es else "/en/industries/"
    ai = "/inteligencia-artificial/" if es else "/en/ai-automation/"
    chal = "".join(f'<li class="aia-card">{CHECK}<h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in data["challenges"])
    sols = "".join(f'<li class="aia-card">{CHECK}<h3><a href="{h}">{e(t)}</a></h3><p>{e(d)}</p></li>' for t, d, h in data["solutions"])
    flow = "".join(f'<li><span class="aia-n">{i}</span><div><h4>{e(t)}</h4><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(data["example"][1], 1))
    kpis = "".join(f"<li>{e(x)}</li>" for x in data["kpis"])
    crumb = [(home, "Inicio" if es else "Home"), (hub, "Industrias" if es else "Industries"), (None, data["short"])]
    body = hero(path, "Soluciones por industria" if es else "Industry solutions", data["h1"], data["lead"], crumb, ai + "#assessment") + f'''<main id="contenido">
<section class="page-section"><div class="wrap"><p class="eyebrow">{"Retos comunes" if es else "Common challenges"}</p><h2>{e(data["chal_h"])}</h2><ul class="aia-grid aia-grid--3">{chal}</ul></div></section>
<section class="page-section"><div class="wrap"><p class="eyebrow">{"Soluciones de AI" if es else "AI solutions"}</p><h2>{"Dónde puede ayudar la AI" if es else "Where AI can help"}</h2><ul class="aia-grid aia-grid--2">{sols}</ul></div></section>
<section class="page-section"><div class="wrap"><div class="aia-usecase"><p class="tag">{"Ejemplo ilustrativo" if es else "Illustrative example"}</p><h2>{e(data["example"][0])}</h2><ol class="aia-flow">{flow}</ol></div></div></section>
<section class="page-section"><div class="wrap"><h2>{"Indicadores que podemos ayudarle a medir" if es else "Performance indicators we can help you track"}</h2><ul class="feature-list">{kpis}</ul><p class="aia-note">{"No prometemos resultados específicos; cada negocio es distinto." if es else "We don’t promise specific results; every business is different."}</p></div></section>
{faq_html(data["faq"], "Preguntas frecuentes" if es else "Frequently asked questions")}
{cta_band(path)}
</main>'''
    extra = ld_graph(
        service_ld(path, data["short"], data["desc"]),
        crumbs_ld([(home, "Inicio" if es else "Home"), (hub, "Industrias" if es else "Industries"), (path, data["short"])]),
        faq_ld(data["faq"]),
    )
    write_page(path, page_shell(path, data["title"], data["desc"], body, extra))


def industries_hub(path):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    more_label = "Conocer más" if es else "Learn more"
    jumps = []
    sections = []
    for cat in HUB_CATEGORIES:
        heading = cat["es"] if es else cat["en"]
        cid = cat["id_es"] if es else cat["id_en"]
        jumps.append(f'<a href="#{cid}">{e(heading)}</a>')
        cards = []
        for es_href, en_href, es_name, en_name, es_blurb, en_blurb in cat["items"]:
            href = es_href if es else en_href
            name = es_name if es else en_name
            blurb = es_blurb if es else en_blurb
            cards.append(
                f'<li class="aia-card">{CHECK}<h3><a href="{href}">{e(name)}</a></h3><p>{e(blurb)}</p><a class="aia-more" href="{href}">{more_label} →</a></li>'
            )
        sections.append(
            f'<section class="page-section" id="{cid}"><div class="wrap"><p class="eyebrow">{"Industrias" if es else "Industries"}</p><h2>{e(heading)}</h2><ul class="aia-grid aia-grid--2">{"".join(cards)}</ul></div></section>'
        )
    jump_nav = (
        f'<section class="page-section" id="categorias"><div class="wrap"><p class="eyebrow">{"Categorías" if es else "Categories"}</p>'
        f'<nav class="hub-jump" aria-label="{"Categorías de industrias" if es else "Industry categories"}">{"".join(jumps)}</nav></div></section>'
    )
    sections.insert(0, jump_nav)
    more_items = "".join(f"<li>{e(es_name if es else en_name)}</li>" for es_name, en_name in MORE_TRADES)
    assess = "/inteligencia-artificial/#assessment" if es else "/en/ai-automation/#assessment"
    more_heading = "Más Oficios que Atendemos" if es else "More Trades We Serve"
    more_lead = (
        "También ayudamos a estos oficios y contratistas de servicio en Puerto Rico. Si su negocio no tiene página propia todavía, pida una evaluación de AI gratis y le recomendamos próximos pasos."
        if es
        else "We also help these trades and service contractors in Puerto Rico. If your business does not have its own page yet, request a free AI Business Assessment and we will recommend next steps."
    )
    more_cta = "Pida su evaluación de AI gratis" if es else "Get Your Free AI Business Assessment"
    extra_note = "¿No ve su industria? Pida una evaluación de AI gratis y le recomendamos próximos pasos." if es else "Don’t see your industry? Request a free AI Business Assessment and we will recommend next steps."
    sections.append(
        f'<section class="page-section" id="mas-oficios"><div class="wrap"><p class="eyebrow">{"Oficios" if es else "Trades"}</p><h2>{e(more_heading)}</h2><p class="aia-intro">{e(more_lead)}</p><ul class="feature-list">{more_items}</ul><p class="aia-intro">{e(extra_note)}</p><p class="svc-cta"><a class="btn-ink" href="{assess}">{more_cta}</a></p></div></section>'
    )
    title = "AI por Industria en Puerto Rico | OjO Marketing Group" if es else "AI Automation by Industry in Puerto Rico | OjO Marketing Group"
    desc = (
        "AI y automatización por industria en Puerto Rico: Aire Acondicionado (A/C), mini-splits, inverters, plomería y cisternas, sellado de techos, salud, servicios profesionales y más."
        if es
        else "AI automation by industry in Puerto Rico: A/C and cooling, mini-splits, inverters, plumbing and cisterns, roof sealing, health, professional services and more."
    )
    h1 = "AI y automatización por industria en Puerto Rico" if es else "AI Automation by Industry in Puerto Rico"
    lead = (
        "Soluciones prácticas para oficios del hogar, propiedad y limpieza, servicios profesionales, salud, automotriz y hospitalidad, desde la primera llamada hasta el seguimiento. Para negocios en San Juan, Bayamón, Guaynabo, Carolina, Caguas, Ponce, Mayagüez y toda la isla."
        if es
        else "Practical AI solutions for home services, property and cleaning, professional services, health, automotive and hospitality, from the first call to the follow-up. For businesses in San Juan, Bayamón, Guaynabo, Carolina, Caguas, Ponce, Mayagüez and across the island."
    )
    crumb = [(home, "Inicio" if es else "Home"), (None, "Industrias" if es else "Industries")]
    body = hero(path, "Industrias" if es else "Industries", h1, lead, crumb, assess) + f'<main id="contenido">{"".join(sections)}{cta_band(path)}</main>'
    extra = ld_graph(
        {"@type": "CollectionPage", "name": h1, "description": desc, "url": SITE + path, "inLanguage": "es-PR" if es else "en", "publisher": BUSINESS},
        crumbs_ld([(home, "Inicio" if es else "Home"), (path, "Industrias" if es else "Industries")]),
    )
    write_page(path, page_shell(path, title, desc, body, extra))


INDUSTRY = {}

def add_ind(es_path, en_path, es, en):
    INDUSTRY[es_path] = es
    INDUSTRY[en_path] = en

add_ind("/industrias/concesionarios-de-autos/", "/en/industries/auto-dealers/",
    {"short": "Concesionarios de autos", "title": "AI para Concesionarios de Autos en Puerto Rico | OjO", "desc": "AI para concesionarios en Puerto Rico: leads de internet, inventario y citas en español e inglés.", "h1": "AI para concesionarios de autos en Puerto Rico", "lead": "Responda cada lead de internet en minutos, conteste preguntas de inventario a toda hora y agende más citas, mientras su equipo de ventas se enfoca en los clientes.",
     "chal_h": "Retos que escuchamos de concesionarios",
     "challenges": [("Respuesta lenta a leads", "Los leads de la página y marketplaces se enfrían si nadie contesta fuera de horas."), ("Preguntas repetidas de inventario", "¿Sigue disponible? y ¿cuál es el precio? se comen tiempo de ventas."), ("Llamadas perdidas", "Fines de semana y noches traen más compradores y más llamadas perdidas."), ("Seguimiento inconsistente", "Quien no compró hoy se olvida fácil."), ("Citas sin llegar", "Las citas sin confirmar desperdician tiempo."), ("Clientes bilingües", "Los compradores que hablan español merecen el mismo servicio rápido.")],
     "solutions": [("Seguimiento de leads de internet", "Responda en minutos con detalles del vehículo y un enlace para agendar.", "/inteligencia-artificial/ai-sales-automation/"), ("Asistente de inventario", "Conteste disponibilidad y características con datos aprobados.", "/inteligencia-artificial/ai-website-assistants/"), ("AI Receptionist fuera de horas", "Conteste llamadas, capture datos y pase leads calientes al vendedor.", "/inteligencia-artificial/ai-receptionist/"), ("Servicio y reseñas", "Envíe recordatorios de servicio e invite a dejar una reseña.", "/inteligencia-artificial/ai-marketing-automation/")],
     "example": ("Seguimiento de un lead de internet", [("Llega el lead", "Un comprador pregunta por un vehículo a las 9:40 PM."), ("Respuesta inmediata", "La AI confirma disponibilidad y contesta preguntas básicas."), ("Se califica al comprador", "Pregunta por trade-in, tiempo y forma de contacto."), ("Se agenda la prueba", "Ofrece horarios y confirma uno."), ("Se envía recordatorio", "Confirmación y recordatorio antes de la visita."), ("El vendedor llega preparado", "El CRM queda actualizado con la conversación.")]),
     "kpis": ["Tiempo promedio de respuesta al lead", "Tasa de lead a cita", "Tasa de asistencia a citas", "Consultas fuera de horas capturadas", "Seguimientos completados a tiempo", "Solicitudes de reseña enviadas"],
     "faq": [("¿La AI puede cotizar precios o financiamiento?", "Recomendamos compartir solo información publicada y pasar negociaciones y financiamiento a su equipo."), ("¿Funciona con el CRM del dealer?", "Muchos CRM de concesionarios permiten integraciones. Lo confirmamos en la evaluación."), ("¿Ayuda también al departamento de servicio?", "Sí. Recordatorios, citas y actualizaciones de estatus son oportunidades comunes.")]},
    {"short": "Auto Dealers", "title": "AI for Auto Dealers in Puerto Rico | OjO Marketing Group", "desc": "AI for auto dealerships in Puerto Rico: internet leads, inventory questions and appointments in English and Spanish.", "h1": "AI Automation for Auto Dealerships in Puerto Rico", "lead": "Respond to every internet lead in minutes, answer inventory questions around the clock and set more appointments, while your sales team focuses on customers.",
     "chal_h": "Challenges we hear from auto dealers",
     "challenges": [("Slow internet lead response", "Leads from your website and marketplaces cool off when no one replies after hours."), ("Repetitive inventory questions", "Is it still available? and What’s the price? take up sales time."), ("Missed calls during busy hours", "Weekends and evenings bring the most shoppers and the most missed calls."), ("Inconsistent follow-up", "Shoppers who didn’t buy today are easily forgotten."), ("Appointment no-shows", "Unconfirmed appointments waste salespeople’s time."), ("Bilingual customers", "Spanish-speaking shoppers need the same fast service.")],
     "solutions": [("Internet lead follow-up", "Reply in minutes with vehicle details and a link to book.", "/en/ai-automation/ai-sales-automation/"), ("Inventory assistant", "Answer availability and features from approved inventory data.", "/en/ai-automation/ai-website-assistants/"), ("After-hours AI Receptionist", "Answer calls, capture details and route hot leads.", "/en/ai-automation/ai-receptionist/"), ("Service and review follow-up", "Send service reminders and invite every customer to leave a review.", "/en/ai-automation/ai-marketing-automation/")],
     "example": ("Dealership internet lead follow-up", [("Lead arrives", "A shopper asks about a vehicle at 9:40 PM."), ("Instant reply", "AI confirms availability and answers basic questions."), ("Shopper qualified", "Asks about trade-in, timing and preferred contact."), ("Test drive booked", "Offers times and confirms one."), ("Reminder sent", "Confirmation and reminder go out before the visit."), ("Salesperson prepared", "The CRM is updated with the full conversation.")]),
     "kpis": ["Average lead response time", "Lead-to-appointment rate", "Appointment show rate", "After-hours inquiries captured", "Follow-up tasks completed on time", "Review requests sent"],
     "faq": [("Can AI quote prices or financing terms?", "We recommend AI share only approved, published information and route negotiations and financing to your team."), ("Does it work with my dealership CRM?", "Many dealership CRMs support integrations. We confirm options during the assessment."), ("Can it help my service department too?", "Yes. Service reminders, scheduling and status updates are common opportunities.")]},
)

add_ind("/industrias/plomeria/", "/en/industries/plumbing/",
    {"short": "Plomería y Cisternas", "title": "AI para Plomería y Cisternas en Puerto Rico | OjO", "desc": "AI para plomeros y compañías de cisternas en Puerto Rico: fugas, cisternas, bombas de agua, emergencias y seguimiento de estimados.", "h1": "AI para compañías de plomería y cisternas en Puerto Rico", "lead": "Conteste fugas, cisternas, bombas de agua, falta de servicio y emergencias de plomería, enrute lo urgente al plomero de turno, mantenga la agenda llena y dé seguimiento a cada estimado.",
     "chal_h": "Retos que escuchamos de negocios de plomería y cisternas",
     "challenges": [("Llamadas perdidas en el trabajo", "Técnicos y oficina no siempre pueden contestar fugas, cisternas o bombas."), ("Emergencias fuera de horas", "Las fugas, las cisternas vacías y las bombas dañadas no esperan al horario de oficina."), ("Despacho manual", "Recoger dirección, si hay agua, estado de la cisterna y urgencia toma tiempo."), ("Estimados sin respuesta", "Cotizaciones de cisternas, bombas y reparaciones de plomería sin seguimiento son ventas perdidas."), ("Citas de ida y vuelta", "Encontrar un horario para plomería o cisterna toma varias llamadas."), ("Reputación", "Los equipos ocupados olvidan pedir reseñas.")],
     "solutions": [("AI Receptionist 24/7", "Conteste llamadas de fugas, cisternas, bombas y emergencias de plomería, recoja detalles y agende citas de servicio.", "/inteligencia-artificial/ai-receptionist/"), ("Enrutamiento de emergencias", "Identifique fugas activas, falta de agua o una bomba dañada y transfiéralas al plomero de turno.", "/inteligencia-artificial/ai-voice-agents/"), ("Seguimiento de estimados", "Envíe recordatorios de estimados abiertos de plomería, cisternas y bombas.", "/inteligencia-artificial/ai-sales-automation/"), ("Solicitudes de reseña", "Invite a cada cliente a dejar una reseña después del trabajo.", "/inteligencia-artificial/ai-marketing-automation/")],
     "example": ("Enrutamiento de una emergencia de cisterna", [("El cliente llama de noche", "La cisterna está vacía y no hay agua en la casa."), ("El AI Receptionist contesta", "Se identifica como AI y recoge dirección y detalles."), ("Se evalúa la urgencia", "Sus reglas clasifican la falta de agua como emergencia."), ("Se contacta al plomero", "La llamada se transfiere o se alerta de inmediato."), ("Se actualiza al cliente", "El cliente recibe un texto con los próximos pasos."), ("La oficina tiene el récord", "Un resumen espera en el CRM en la mañana.")]),
     "kpis": ["Llamadas contestadas vs. perdidas", "Emergencias de plomería y cisternas capturadas", "Tiempo hasta el despacho", "Seguimiento de estimados", "Tasa de aprobación de estimados", "Solicitudes de reseña"],
     "faq": [("¿Cómo sabe la AI qué es una emergencia?", "Usted define las reglas, como fugas activas, falta de agua o una bomba de cisterna dañada. La AI las sigue y pasa lo urgente a una persona."), ("¿Puede agendar en mi software de campo?", "Muchas plataformas lo permiten. Confirmamos con su sistema en la evaluación."), ("¿Puede dar precios por teléfono?", "Recomendamos compartir solo información aprobada y dejar el precio del trabajo a su equipo.")]},
    {"short": "Plumbing & Cisterns", "title": "AI for Plumbing & Cisterns in Puerto Rico | OjO Marketing Group", "desc": "AI for plumbing and cistern companies in Puerto Rico: leaks, cisterns, water pumps, emergencies and estimate follow-up.", "h1": "AI Automation for Plumbing & Cistern Companies in Puerto Rico", "lead": "Answer leak, cistern, water-pump, no-water and plumbing-emergency calls, route urgent jobs to your on-call plumber, keep your schedule full and follow up on every estimate.",
     "chal_h": "Challenges we hear from plumbing and cistern businesses",
     "challenges": [("Missed calls while on jobs", "Technicians and office staff can’t always answer leak, cistern or pump calls."), ("After-hours emergencies", "Leaks, empty cisterns and failed pumps don’t wait for business hours."), ("Manual dispatch", "Collecting the address, water status, cistern details and urgency takes time."), ("Unanswered estimates", "Cistern, pump and plumbing repair quotes without follow-up are potential lost sales."), ("Scheduling back-and-forth", "Finding a time for plumbing or cistern work takes several calls."), ("Reputation", "Busy teams forget to ask for reviews.")],
     "solutions": [("24/7 AI Receptionist", "Answer leak, cistern, pump and plumbing-emergency calls, collect details and book service appointments.", "/en/ai-automation/ai-receptionist/"), ("Emergency call routing", "Identify active leaks, no water or a failed pump and transfer them to the on-call plumber.", "/en/ai-automation/ai-voice-agents/"), ("Estimate follow-up", "Send timely reminders on open plumbing, cistern and pump estimates.", "/en/ai-automation/ai-sales-automation/"), ("Review requests", "Invite every customer to leave a review after each job.", "/en/ai-automation/ai-marketing-automation/")],
     "example": ("Cistern emergency call routing", [("Customer calls at night", "The cistern is empty and the house has no water."), ("AI Receptionist answers", "Identifies itself as AI and gathers address and details."), ("Urgency is assessed", "Your rules classify no water as an emergency."), ("On-call plumber is reached", "The call is transferred or the plumber is alerted."), ("Customer is updated", "The customer receives a confirmation text."), ("Office has the record", "A summary is waiting in your CRM in the morning.")]),
     "kpis": ["Calls answered vs. missed", "Plumbing and cistern emergencies captured", "Time to dispatch", "Estimate follow-up completion", "Estimate approval rate", "Review requests sent"],
     "faq": [("How does the AI know what counts as an emergency?", "You define the rules, such as active leaks, no water or a failed cistern pump. The AI follows those rules and routes urgent calls to a person."), ("Can it book into my field service software?", "Many platforms support integrations. We confirm what’s possible during the assessment."), ("Can it give price estimates by phone?", "We recommend sharing only approved information and leaving job pricing to your team.")]},
)

add_ind("/industrias/aire-acondicionado/", "/en/industries/air-conditioning/",
    {"short": "Aire Acondicionado (A/C)", "title": "AI para Aire Acondicionado (A/C) en Puerto Rico | OjO", "desc": "AI para compañías de Aire Acondicionado (A/C) en Puerto Rico: mini-splits, inverters, enfriamiento residencial y comercial, mantenimientos y seguimiento de estimados.", "h1": "AI para compañías de Aire Acondicionado (A/C), mini-splits e inverters en Puerto Rico", "lead": "Atienda llamadas de A/C residencial y comercial, mini-splits e inverters, mantenga a los clientes de mantenimiento en agenda y dé seguimiento a cada estimado, con AI bilingüe que apoya a oficina y técnicos.",
     "chal_h": "Retos que escuchamos de negocios de A/C, mini-splits e inverters",
     "challenges": [("Picos de calor y humedad", "Una ola de calor o un A/C que deja de enfriar puede saturar los teléfonos."), ("Renovaciones de mantenimiento", "Los recordatorios y renovaciones de A/C, mini-splits e inverters se olvidan fácil."), ("Decisiones largas de estimado", "Los reemplazos de inverters, mini-splits y sistemas de A/C necesitan seguimiento paciente."), ("Cambios de horario", "Los clientes quieren avisos cuando cambia la hora de llegada."), ("Preguntas repetidas", "Horario, área de servicio y políticas se repiten todo el día."), ("Clientes bilingües", "Hogares y comercios en Puerto Rico piden servicio de A/C en español o inglés.")],
     "solutions": [("AI Receptionist en temporada de calor", "Conteste cada llamada de A/C, mini-split o inverter en olas de calor y agende servicio.", "/inteligencia-artificial/ai-receptionist/"), ("Recordatorios de mantenimiento", "Recuerde tune-ups de A/C, mini-splits e inverters de forma automática.", "/inteligencia-artificial/ai-marketing-automation/"), ("Seguimiento de estimados de reemplazo", "Mantenga contacto con quien decide un A/C, mini-split o inverter nuevo.", "/inteligencia-artificial/ai-sales-automation/"), ("Reportes de temporada", "Mida volumen de llamadas, citas y estimados por semana.", "/inteligencia-artificial/ai-business-intelligence/")],
     "example": ("Recordatorio y agenda de mantenimiento", [("Toca el tune-up", "Su sistema marca clientes con mantenimiento de A/C, mini-split o inverter pendiente."), ("Se envía el recordatorio", "Un texto o email invita a agendar."), ("El cliente responde", "Elige un horario o hace una pregunta."), ("Se agenda la cita", "La AI agenda y confirma la visita."), ("Recordatorio el día antes", "Un recordatorio automático reduce ausencias."), ("El técnico llega listo", "El historial del equipo va en la orden de trabajo.")]),
     "kpis": ["Llamadas de A/C contestadas en semanas de calor", "Visitas de mantenimiento agendadas", "Tasa de renovación", "Seguimiento de estimados", "Asistencia a citas", "Tiempo promedio de respuesta"],
     "faq": [("¿La AI ayuda en olas de calor?", "Sí. Un AI Receptionist puede atender alto volumen de llamadas de A/C, recoger detalles y priorizar equipos que no enfrían según sus reglas."), ("¿Puede enviar recordatorios desde mi lista?", "Sí, con consentimiento de sus clientes y una fuente de datos compatible."), ("¿Funciona con mi software de agenda?", "Muchas plataformas de agenda para A/C, mini-splits e inverters permiten integraciones. Lo confirmamos en la evaluación.")]},
    {"short": "A/C & Cooling", "title": "AI for A/C & Cooling Companies in Puerto Rico | OjO Marketing Group", "desc": "AI for A/C and cooling companies in Puerto Rico: mini-splits, inverters, residential and commercial cooling, maintenance and estimate follow-up.", "h1": "AI Automation for A/C, Mini-Split & Inverter Companies in Puerto Rico", "lead": "Handle residential and commercial A/C, mini-split and inverter calls, keep maintenance customers on schedule and follow up on every estimate, with bilingual AI that supports your office and technicians.",
     "chal_h": "Challenges we hear from A/C and cooling businesses",
     "challenges": [("Heat and humidity call spikes", "A heat wave or an A/C that stops cooling can overwhelm your phones."), ("Maintenance plan renewals", "Tune-up reminders for A/C units, mini-splits and inverters are easy to miss."), ("Long estimate decisions", "Inverter, mini-split and A/C replacements need patient follow-up."), ("Technician schedule changes", "Customers want quick updates when arrival times change."), ("Repetitive questions", "Hours, service area and policy questions repeat all day."), ("Bilingual customers", "Homes and businesses in Puerto Rico ask for A/C service in Spanish or English.")],
     "solutions": [("Heat-season AI Receptionist", "Answer every A/C, mini-split or inverter call during heat waves and book service.", "/en/ai-automation/ai-receptionist/"), ("Maintenance reminders", "Remind customers about A/C, mini-split and inverter tune-ups automatically.", "/en/ai-automation/ai-marketing-automation/"), ("Replacement estimate follow-up", "Keep in touch with homeowners and businesses deciding on a new A/C, mini-split or inverter.", "/en/ai-automation/ai-sales-automation/"), ("Seasonal reporting", "Track call volume, bookings and open estimates by week.", "/en/ai-automation/ai-business-intelligence/")],
     "example": ("Maintenance reminder and booking", [("Tune-up is due", "Your system flags customers due for A/C, mini-split or inverter maintenance."), ("Reminder is sent", "A text or email invites them to book."), ("Customer replies", "They choose a time or ask a question."), ("Appointment is booked", "AI books the visit and confirms it."), ("Day-before reminder", "An automatic reminder reduces no-shows."), ("Technician is ready", "Equipment history is attached to the work order.")]),
     "kpis": ["A/C calls answered during heat weeks", "Maintenance visits booked", "Plan renewal rate", "Estimate follow-up completion", "Appointment show rate", "Average response time"],
     "faq": [("Can AI help during heat waves?", "Yes. An AI Receptionist can answer high volumes of A/C calls, collect details and prioritize units that are not cooling, based on your rules."), ("Can it send maintenance reminders from my customer list?", "Yes, with customer consent and a compatible data source."), ("Will it work with my scheduling software?", "Many scheduling platforms for A/C, mini-splits and inverters support integrations. We confirm compatibility during the assessment.")]},
)

add_ind("/industrias/tratamiento-de-agua/", "/en/industries/water-treatment/",
    {"short": "Tratamiento de agua", "title": "AI para Tratamiento de Agua en Puerto Rico | OjO", "desc": "AI para compañías de tratamiento de agua en Puerto Rico: consultas, pruebas de agua y recordatorios de servicio.", "h1": "AI para compañías de tratamiento de agua en Puerto Rico", "lead": "Convierta más consultas en citas calificadas, agende pruebas de agua y mantenga a cada cliente al día con cambios de filtro y visitas de servicio.",
     "chal_h": "Retos que escuchamos de negocios de tratamiento de agua",
     "challenges": [("Citas poco calificadas", "Consultas sin la información correcta desperdician tiempo del técnico."), ("Respuesta lenta", "Quien investiga calidad de agua contacta a varias compañías."), ("Recordatorios de servicio", "Los clientes olvidan sal, filtros y mantenimiento."), ("Educar al cliente", "Las mismas preguntas sobre dureza, olor y pozo se repiten."), ("Seguimiento después de la consulta", "Las propuestas necesitan seguimiento consistente."), ("Hogares bilingües", "Explicar opciones con claridad en español genera confianza.")],
     "solutions": [("Asistente de calidad de agua", "Conteste preguntas con su información aprobada e invite a pedir una prueba.", "/inteligencia-artificial/ai-website-assistants/"), ("Agenda de consultas", "Califique consultas y agende pruebas o citas en el hogar.", "/inteligencia-artificial/ai-sales-automation/"), ("Recordatorios de servicio", "Automatice recordatorios de filtro, sal y mantenimiento.", "/inteligencia-artificial/ai-marketing-automation/"), ("AI Receptionist", "Conteste llamadas, agende servicio y enrute asuntos de clientes actuales.", "/inteligencia-artificial/ai-receptionist/")],
     "example": ("Agenda de una consulta de tratamiento de agua", [("El dueño de casa consulta", "El agua huele y deja manchas."), ("Se hacen preguntas", "Agua de acueducto o pozo, tamaño del hogar y preocupaciones."), ("Se califica el lead", "Se confirman área de servicio y si es dueño."), ("Se agenda la prueba", "Se agenda una prueba o consulta en el hogar."), ("Mensaje de preparación", "El cliente recibe qué esperar antes de la visita."), ("Seguimiento de la propuesta", "Continúan seguimientos útiles después de la consulta.")]),
     "kpis": ["Tiempo de respuesta a consultas", "Consultas agendadas", "Tasa de citas calificadas", "Seguimiento de propuestas", "Recordatorios de servicio entregados", "Retención de clientes"],
     "faq": [("¿La AI puede explicar problemas de calidad de agua?", "Puede compartir su información educativa aprobada. Las pruebas y recomendaciones deben venir de su equipo calificado."), ("¿Puede agendar servicios recurrentes?", "Sí. Cambios de filtro, sal y mantenimiento se prestan a recordatorios y agenda automática."), ("¿Ayuda también a clientes actuales?", "Sí. Puede contestar preguntas de servicio, tomar solicitudes y pasar asuntos a su equipo.")]},
    {"short": "Water Treatment", "title": "AI for Water Treatment Companies in Puerto Rico | OjO Marketing Group", "desc": "AI for water treatment companies in Puerto Rico: inquiries, water tests and service reminders.", "h1": "AI Automation for Water Treatment Companies in Puerto Rico", "lead": "Turn more inquiries into qualified consultations, schedule water tests automatically and keep every customer on track with filter changes and service visits.",
     "chal_h": "Challenges we hear from water treatment businesses",
     "challenges": [("Unqualified appointments", "Consultations without the right information waste technician time."), ("Slow inquiry response", "Homeowners researching water quality contact several companies."), ("Service and filter reminders", "Customers forget salt, filter changes and maintenance."), ("Educating customers", "The same questions about hardness, odor and well water repeat often."), ("Follow-up after consultations", "Proposals need consistent follow-up."), ("Bilingual households", "Explaining options clearly in Spanish builds trust.")],
     "solutions": [("Water quality assistant", "Answer common questions from approved information and invite a test request.", "/en/ai-automation/ai-website-assistants/"), ("Consultation booking", "Qualify inquiries and book in-home water tests.", "/en/ai-automation/ai-sales-automation/"), ("Service reminders", "Automate filter, salt and maintenance reminders.", "/en/ai-automation/ai-marketing-automation/"), ("AI Receptionist", "Answer calls, schedule service and route existing-customer issues.", "/en/ai-automation/ai-receptionist/")],
     "example": ("Water treatment consultation booking", [("Homeowner inquires", "Our water smells and leaves spots."), ("Questions are asked", "City or well water, household size and main concerns."), ("Lead is qualified", "Service area and homeowner status are confirmed."), ("Water test is booked", "An in-home test or consultation is scheduled."), ("Preparation message", "The customer receives what to expect before the visit."), ("Proposal follow-up", "Helpful follow-ups continue after the consultation.")]),
     "kpis": ["Inquiry response time", "Consultations booked", "Qualified appointment rate", "Proposal follow-up completion", "Service reminders delivered", "Customer retention"],
     "faq": [("Can the AI explain water quality issues?", "It can share your approved educational information. Testing and treatment recommendations should come from your qualified team."), ("Can it schedule recurring services?", "Yes. Recurring filter changes, salt deliveries and maintenance visits suit automated reminders and scheduling."), ("Can it help existing customers too?", "Yes. It can answer service questions, take requests and route issues to your service team.")]},
)

for es_path, en_path, es_data, en_data in NEW_INDUSTRIES:
    add_ind(es_path, en_path, es_data, en_data)


def resources_hub(path):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    ai = "/inteligencia-artificial/" if es else "/en/ai-automation/"
    guides = [
        ("/recursos-ai/guia-automatizacion-ai-pequenos-negocios/" if es else "/en/ai-resources/small-business-ai-automation-guide/", "Guía de automatización con AI para pequeños negocios" if es else "The Small Business AI Automation Guide", "Una guía práctica, paso a paso, para empezar con AI." if es else "A practical, step-by-step guide to AI automation for small businesses."),
        ("/recursos-ai/guia-ai-receptionist/" if es else "/en/ai-resources/ai-receptionist-guide/", "Guía del AI Receptionist 24/7" if es else "The 24/7 AI Receptionist Guide", "Cómo funciona, qué puede y no puede hacer, y cómo estimar el costo de llamadas perdidas." if es else "How AI Receptionists work, what they can and can’t do, and how to estimate the cost of missed calls."),
        ("/recursos-ai/como-estimar-el-roi-de-ai/" if es else "/en/ai-resources/how-to-estimate-ai-roi/", "Cómo estimar el ROI de AI" if es else "How to Estimate the ROI of AI Automation", "Un método claro para estimar el retorno de la automatización con AI." if es else "A clear method to estimate the return on investment of AI automation."),
        ("/recursos-ai/preparar-su-equipo-para-ai/" if es else "/en/ai-resources/preparing-your-team-for-ai/", "Preparar a su equipo para AI" if es else "Preparing Your Team for AI Automation", "Cómo presentar la automatización de forma centrada en las personas." if es else "How to introduce AI automation in a human-centered way."),
        ("/recursos-ai/ai-agents-vs-chatbots/" if es else "/en/ai-resources/ai-agents-vs-chatbots/", "AI Agents vs. chatbots tradicionales" if es else "AI Agents vs. Traditional Chatbots", "La diferencia entre chatbots de reglas y AI Agents que planifican, crean workflows y actúan hacia una meta." if es else "The difference between rule-based chatbots and AI Agents that plan, create workflows and take actions toward a goal."),
    ]
    cards_html = "".join(f'<li class="aia-card">{CHECK}<h3><a href="{h}">{e(n)}</a></h3><p>{e(d)}</p><a class="aia-more" href="{h}">{"Leer la guía" if es else "Read the guide"} →</a></li>' for h, n, d in guides)
    tools = f'''<ul class="aia-grid aia-grid--2">
      <li class="aia-card"><h3><a href="{ai}#finder">AI Solutions Finder</a></h3><p>{"Seleccione sus retos y vea soluciones sugeridas." if es else "Select your challenges and see suggested solutions."}</p></li>
      <li class="aia-card"><h3><a href="{ai}#calculator">AI ROI Calculator</a></h3><p>{"Estime valor de productividad, ganancia, ROI y recuperación." if es else "Estimate productivity value, added profit, ROI and payback."}</p></li>
      <li class="aia-card"><h3><a href="{ai}#readiness">{"Evaluación de preparación" if es else "AI Readiness Assessment"}</a></h3><p>{"Conteste ocho preguntas y reciba una puntuación preliminar." if es else "Answer eight questions and get a preliminary score."}</p></li>
      <li class="aia-card"><h3><a href="{ai}#demo">{"Demos de AI en vivo" if es else "Live AI Demonstration"}</a></h3><p>{"Hable con los AI Agents de OjO." if es else "Talk with OjO’s AI Agents."}</p></li>
    </ul>'''
    title = "Centro de Recursos AI | OjO Marketing Group" if es else "AI Resource Center | OjO Marketing Group"
    desc = "Guías gratis de AI para negocios en Puerto Rico: por dónde empezar, AI Receptionist, ROI, equipo y AI Agents vs. chatbots." if es else "Free AI guides for Puerto Rico businesses: where to start, AI Receptionists, ROI, team readiness and AI Agents vs. chatbots."
    h1 = "Centro de Recursos AI para negocios en Puerto Rico" if es else "AI Resource Center for Puerto Rico Businesses"
    lead = "Guías prácticas, sin hype, para entender la automatización con AI, estimar su valor y empezar con confianza." if es else "Practical, no-hype guides to help business owners understand AI automation, estimate its value and get started with confidence."
    crumb = [(home, "Inicio" if es else "Home"), (None, "Recursos AI" if es else "AI Resources")]
    body = hero(path, "Recursos AI" if es else "AI Resource Center", h1, lead, crumb, ai + "#assessment") + f'<main id="contenido"><section class="page-section"><div class="wrap"><h2>{"Guías prácticas" if es else "Practical AI guides"}</h2><ul class="aia-grid aia-grid--3">{cards_html}</ul></div></section><section class="page-section"><div class="wrap"><h2>{"Pruebe las herramientas" if es else "Try our interactive tools"}</h2>{tools}</div></section>{cta_band(path)}</main>'
    extra = ld_graph(
        {"@type": "CollectionPage", "name": h1, "description": desc, "url": SITE + path, "publisher": BUSINESS},
        crumbs_ld([(home, "Inicio" if es else "Home"), (path, "Recursos AI" if es else "AI Resource Center")]),
    )
    write_page(path, page_shell(path, title, desc, body, extra))


def article_page(path, data):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    hub = "/recursos-ai/" if es else "/en/ai-resources/"
    sections = "".join(f'<h2 id="s{i}">{e(h)}</h2>{html}' for i, (h, html) in enumerate(data["sections"], 1))
    others = "".join(f'<li><a href="{h}">{e(n)}</a></li>' for h, n in data["more"])
    crumb = [(home, "Inicio" if es else "Home"), (hub, "Recursos AI" if es else "AI Resource Center"), (None, data["h1"])]
    body = hero(path, "Recursos AI" if es else "AI Resource Center", data["h1"], data["lead"], crumb, ("/inteligencia-artificial/#assessment" if es else "/en/ai-automation/#assessment")) + f'''<main id="contenido"><article class="page-section aia-article"><div class="wrap narrow"><p class="aia-art-meta">OjO Marketing Group · {e(data["read"])}</p>{sections}<h2>{"Siga aprendiendo" if es else "Keep learning"}</h2><ul class="aia-linklist">{others}</ul></div></article>{cta_band(path)}</main>'''
    extra = ld_graph(
        {"@type": "Article", "headline": data["h1"], "description": data["desc"], "inLanguage": "es-PR" if es else "en", "datePublished": "2026-12-23", "dateModified": LASTMOD, "author": BUSINESS, "publisher": {"@type": "Organization", "name": "OjO Marketing Group", "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo.webp"}}, "image": SITE + "/assets/og-image.jpg", "mainEntityOfPage": SITE + path},
        crumbs_ld([(home, "Inicio" if es else "Home"), (hub, "Recursos AI" if es else "AI Resource Center"), (path, data["h1"])]),
    )
    write_page(path, page_shell(path, data["title"], data["desc"], body, extra, og_type="article"))


def privacy_page(path):
    es = lang_of(path) == "es"
    home = "/" if es else "/en/"
    if es:
        title, desc, h1 = "Política de privacidad | OjO Marketing Group", "Cómo OjO Marketing Group, Inc. maneja la información que usted envía por ojomg.com.", "Política de privacidad"
        body_txt = f'''<p>OjO Marketing Group, Inc. (“nosotros”) es un estudio de Digital Marketing establecido en el 2000 en San Juan, Puerto Rico. Esta página explica, en lenguaje sencillo, qué sucede con la información cuando usted usa ojomg.com.</p>
<h2>Qué información recopilamos</h2><p>Recopilamos lo que usted decide enviarnos por los formularios de este sitio: nombre, email, teléfono opcional, servicio o industria, y su mensaje. En la evaluación de AI también podemos recibir resultados de las herramientas interactivas si usted elige incluirlos.</p>
<h2>Cómo funcionan los formularios</h2><p>Cuando usted envía un formulario, el mensaje pasa por FormSubmit, un servicio de terceros, que lo entrega a nuestro email. Usamos lo que usted envía solo para responderle y conversar sobre los servicios que consultó.</p>
<h2>Demos de voz con AI</h2><p>Los demos de voz y el widget de AI usan un proveedor de agentes de voz. Esas conversaciones pueden grabarse para operar y mejorar el servicio. No comparta información sensible en un demo.</p>
<h2>Protección contra spam</h2><p>Los formularios usan un campo oculto, una pregunta de matemáticas, una verificación de tiempo mínimo y un límite de enlaces. Estas verificaciones corren en su navegador y no lo rastrean.</p>
<h2>Fuentes, cookies y rastreo</h2><p>Este sitio aloja sus propias fuentes e imágenes. No usamos cookies de publicidad. El widget de AI y FormSubmit solo se contactan cuando usted usa esas funciones.</p>
<h2>No vendemos sus datos</h2><p>No vendemos, alquilamos ni intercambiamos su información personal. La compartimos solo con proveedores necesarios para entregar su mensaje o el demo, y cuando la ley lo exija.</p>
<h2>Cuánto tiempo la conservamos</h2><p>Conservamos su mensaje el tiempo necesario para responderle y mantener un registro de nuestra conversación. Puede pedirnos que lo eliminemos.</p>
<h2>Sus opciones</h2><p>Puede pedirnos qué información tenemos, corregirla o eliminarla, o pedirnos que dejemos de contactarlo.</p>
<h2>Menores de edad</h2><p>Este sitio es para negocios y no está dirigido a menores.</p>
<h2>Cambios</h2><p>Si cambiamos esta política, actualizaremos la fecha al inicio de esta página.</p>
<h2>Contáctenos</h2><p>Escriba a <a href="mailto:info@ojomg.com">info@ojomg.com</a> o llame al <a href="tel:+17874489030">787-448-9030</a>. OjO Marketing Group, Inc., San Juan, Puerto Rico.</p>'''
        updated = "Última actualización: 23 de diciembre de 2026"
    else:
        title, desc, h1 = "Privacy Policy | OjO Marketing Group", "How OjO Marketing Group, Inc. handles information you send through ojomg.com.", "Privacy Policy"
        body_txt = f'''<p>OjO Marketing Group, Inc. (“we”) is a Digital Marketing studio established in 2000 in San Juan, Puerto Rico. This page explains, in plain language, what happens to information when you use ojomg.com.</p>
<h2>What we collect</h2><p>We collect what you choose to send through the forms on this site: name, email, optional phone, service or industry, and your message. On the AI assessment we may also receive interactive tool results if you choose to include them.</p>
<h2>How the forms work</h2><p>When you submit a form, your message is sent through FormSubmit, a third-party form service, which delivers it to our email inbox. We use what you send only to reply and discuss the services you asked about.</p>
<h2>AI voice demos</h2><p>Voice demos and the AI widget use a voice-agent provider. Those conversations may be recorded to operate and improve the service. Please do not share sensitive information in a demo.</p>
<h2>Spam protection</h2><p>Forms use a hidden field, a short math question, a minimum-time check and a link limit. These checks run in your browser and do not track you.</p>
<h2>Fonts, cookies and tracking</h2><p>This site hosts its own fonts and images. We do not run advertising cookies. The AI widget and FormSubmit are contacted only when you use those features.</p>
<h2>We do not sell your data</h2><p>We do not sell, rent or trade your personal information. We share it only with providers needed to deliver your message or demo, and where the law requires it.</p>
<h2>How long we keep it</h2><p>We keep your message for as long as needed to respond and keep a record of our conversation. You can ask us to delete it.</p>
<h2>Your choices</h2><p>You can ask what information we have, ask us to correct or delete it, or ask us to stop contacting you.</p>
<h2>Children</h2><p>This site is for businesses and is not directed to children.</p>
<h2>Changes</h2><p>If we change this policy, we will update the date at the top of this page.</p>
<h2>Contact us</h2><p>Email <a href="mailto:info@ojomg.com">info@ojomg.com</a> or call <a href="tel:+17874489030">787-448-9030</a>. OjO Marketing Group, Inc., San Juan, Puerto Rico.</p>'''
        updated = "Last updated: December 23, 2026"
    crumb = [(home, "Inicio" if es else "Home"), (None, h1)]
    body = hero(path, "Legal", h1, updated, crumb, home + ("#contact" if not es else "#contact")) + f'<main id="contenido"><section class="page-section aia-article"><div class="wrap narrow">{body_txt}</div></section></main>'
    extra = ld_graph(BUSINESS, crumbs_ld([(home, "Inicio" if es else "Home"), (path, h1)]))
    write_page(path, page_shell(path, title, desc, body, extra))


def english_service(path, es_path, title, desc, h1, lead, paragraphs, includes):
    home = "/en/"
    crumb = [(home, "Home"), (None, h1)]
    paras = "".join(f"<p>{e(p)}</p>" for p in paragraphs)
    inc = "".join(f"<li>{e(x)}</li>" for x in includes)
    body = hero(path, "Services", h1, lead, crumb, "/en/#contact") + f'''<main id="contenido"><section class="page-section"><div class="wrap svc-body">{paras}<p class="svc-related">See also <a href="/en/ai-automation/">AI &amp; Automation</a>, <a href="/en/portfolio/">Portfolio</a> and <a href="{es_path}">esta página en español</a>.</p></div></section>
<section class="page-section"><div class="wrap"><article class="feature"><div><p class="tag">What’s included</p><h2 class="section-title" style="color:var(--ink);text-shadow:none;max-width:none">What we do for you</h2></div><ul class="feature-list">{inc}</ul><a class="btn-ink" href="/en/#contact">Let’s talk</a></article></div></section>
<section class="page-section contact" id="contacto"><div class="wrap"><div class="contact-box"><p class="eyebrow">Contact</p><h2 class="section-title">Let’s talk about your business.</h2><p class="lead-plain">We serve businesses across Puerto Rico, in English or Spanish, in person, by phone or video call.</p><ul class="info"><li><span>Phone</span><a href="tel:+17874489030">787-448-9030</a></li><li><span>Email</span><a href="mailto:info@ojomg.com">info@ojomg.com</a></li></ul><div class="svc-cta"><a class="btn-ink" href="/en/#contact">Send a message</a></div></div></div></section></main>'''
    extra = ld_graph(service_ld(path, h1, desc), crumbs_ld([(home, "Home"), (path, h1)]))
    write_page(path, page_shell(path, title, desc, body, extra))


def redirect_page(old_path, new_path, title, desc, fallback):
    lang = lang_of(old_path)
    es_new = "/industrias/aire-acondicionado/"
    en_new = "/en/industries/air-conditioning/"
    html_text = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="robots" content="noindex, follow">
  <meta http-equiv="refresh" content="0; url={new_path}">
  <link rel="canonical" href="{SITE}{new_path}">
  <link rel="alternate" hreflang="es" href="{SITE}{es_new}">
  <link rel="alternate" hreflang="en" href="{SITE}{en_new}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{es_new}">
  <link rel="icon" type="image/png" href="/assets/favicon.png?v=2">
  <link rel="stylesheet" href="/assets/ojo-pages.css">
  <link rel="stylesheet" href="/assets/ojo-chrome.css">
</head>
<body>
  <main id="contenido" class="page-section"><div class="wrap">
    <h1 class="section-title">{e(title)}</h1>
    <p>{e(fallback)} <a href="{new_path}">{e(title)}</a></p>
  </div></main>
{footer_html(old_path)}  <elevenlabs-convai agent-id="{AGENT}" override-language="{lang}" data-ojo-float="1" disable-banner="true"></elevenlabs-convai>
  <script src="/assets/ojo-nav.js" defer></script>
  <script src="/assets/ojo-ai-widget.js" defer></script>
</body>
</html>
'''
    write_page(old_path, html_text)


def sitemap():
    urls = []
    for es, en in PAIRS.items():
        urls.append(es)
        urls.append(en)
    items = []
    for u in urls:
        es = u if not u.startswith("/en/") else PAIRS and [k for k, v in PAIRS.items() if v == u][0]
        if u.startswith("/en/"):
            es = [k for k, v in PAIRS.items() if v == u][0]
            en = u
        else:
            es = u
            en = PAIRS[u]
        extra = (
            f'\n    <xhtml:link rel="alternate" hreflang="es" href="{SITE}{es}"/>'
            f'\n    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>'
            f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{es}"/>'
        )
        items.append(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>{extra}\n  </url>")
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(items) + "\n</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)


def build_articles():
    ai_es, ai_en = "/inteligencia-artificial/", "/en/ai-automation/"
    articles = {
        "/recursos-ai/guia-automatizacion-ai-pequenos-negocios/": {
            "title": "Guía de automatización con AI para pequeños negocios | OjO",
            "desc": "Guía práctica de automatización con AI para pequeños negocios en Puerto Rico: qué automatizar primero, herramientas, equipo y resultados.",
            "h1": "Guía de automatización con AI para pequeños negocios",
            "lead": "Una guía práctica, sin hype, para encontrar dónde encaja la AI, elegir el primer proyecto y medir resultados en Puerto Rico.",
            "read": "8 min de lectura",
            "sections": [
                ("Qué significa la automatización con AI para un negocio pequeño", "<p>La automatización con AI combina dos cosas: <strong>automatización</strong>, que mueve información y tareas entre sus herramientas, e <strong>inteligencia artificial</strong>, que entiende lenguaje, lee documentos y toma decisiones simples según reglas que usted define. Juntas pueden contestar preguntas, dar seguimiento a leads, procesar papeles y preparar reportes.</p><p>La meta no es tecnología por sí misma. La meta es valor de negocio: ahorrar tiempo, optimizar costos, aumentar ingresos y mejorar la experiencia del cliente.</p>"),
                ("Paso 1: Liste sus tareas repetitivas", "<p>Durante una semana, pida a su equipo que anote tareas repetitivas. Ejemplos comunes:</p><ul class=\"feature-list\"><li>Contestar las mismas preguntas por teléfono o email</li><li>Devolver llamadas y voicemails</li><li>Dar seguimiento a leads y estimados</li><li>Agendar, confirmar y cambiar citas</li><li>Copiar datos entre formularios, hojas y el CRM</li><li>Procesar facturas</li><li>Pedir reseñas</li><li>Preparar reportes semanales</li></ul>"),
                ("Paso 2: Puntúe cada oportunidad", f"<p>Para cada tarea, estime frecuencia, tiempo y costo cuando sale mal. Los mejores primeros proyectos son de <strong>alto volumen, basados en reglas y fáciles de medir</strong>.</p><div class=\"aia-callout\"><p>¿No sabe qué retos puede ayudar la AI? Use el AI Solutions Finder.</p><p><a class=\"btn-ink\" href=\"{ai_es}#finder\">Probar el AI Solutions Finder</a></p></div>"),
                ("Paso 3: Revise su preparación", f"<p>La AI funciona mejor cuando la información de clientes está en un sistema, los procesos están documentados y hay calendarios digitales.</p><div class=\"aia-callout\"><p>Conteste ocho preguntas y reciba una puntuación preliminar.</p><p><a class=\"btn-ink\" href=\"{ai_es}#readiness\">Hacer la evaluación de preparación</a></p></div>"),
                ("Paso 4: Empiece con un piloto enfocado", f"<p>Elija un proceso, defina éxito y corra un piloto de 30 a 60 días. Ejemplos: un <a href=\"{ai_es}ai-receptionist/\">AI Receptionist</a> para llamadas fuera de horas, <a href=\"{ai_es}ai-sales-automation/\">seguimiento de leads</a> o <a href=\"{ai_es}workflow-automation/\">procesamiento de documentos</a>.</p>"),
                ("Paso 5: Mida y expanda", f"<p>Mida tiempo de respuesta, llamadas contestadas, citas o horas recuperadas. Compare con su punto de partida.</p><div class=\"aia-callout\"><p>Use la calculadora de ROI para estimar valor. Los resultados son estimados, no garantías.</p><p><a class=\"btn-ink\" href=\"{ai_es}#calculator\">Estimar su ROI de AI</a></p></div>"),
                ("Errores comunes", f"<ul class=\"feature-list\"><li>Automatizar un proceso roto sin arreglarlo primero</li><li>Empezar demasiados proyectos a la vez</li><li>Saltar la capacitación del equipo</li><li>Dejar que la AI tome decisiones sensibles sin revisión</li><li>No decirle al cliente que habla con AI</li><li>No medir contra una línea base</li></ul><p>Si quiere ayuda, nuestro servicio de <a href=\"{ai_es}ai-consulting-integration/\">AI Consulting e Integration</a> empieza con una evaluación gratis.</p>"),
            ],
            "more": [("/recursos-ai/guia-ai-receptionist/", "Guía del AI Receptionist 24/7"), ("/recursos-ai/como-estimar-el-roi-de-ai/", "Cómo estimar el ROI de AI"), ("/recursos-ai/preparar-su-equipo-para-ai/", "Preparar a su equipo para AI"), ("/recursos-ai/ai-agents-vs-chatbots/", "AI Agents vs. chatbots tradicionales")],
        },
        "/en/ai-resources/small-business-ai-automation-guide/": {
            "title": "Small Business AI Automation Guide | OjO Marketing Group",
            "desc": "A practical AI automation guide for small businesses in Puerto Rico: what to automate first, tools, team buy-in and results.",
            "h1": "The Small Business AI Automation Guide",
            "lead": "A practical, no-hype guide to finding where AI fits, choosing the first project and measuring results for a business in Puerto Rico.",
            "read": "8 min read",
            "sections": [
                ("What AI automation means for a small business", "<p>AI automation combines <strong>automation</strong>, which moves information between your tools, and <strong>artificial intelligence</strong>, which can understand language, read documents and make simple decisions based on rules you set.</p><p>The goal is business value: saving time, optimizing costs, increasing revenue and improving the customer experience.</p>"),
                ("Step 1: List your repetitive tasks", "<p>For one week, ask your team to note repetitive tasks. Common examples:</p><ul class=\"feature-list\"><li>Answering the same questions by phone or email</li><li>Returning missed calls</li><li>Following up with leads and estimates</li><li>Scheduling appointments</li><li>Copying data between forms, spreadsheets and your CRM</li><li>Processing invoices</li><li>Requesting reviews</li><li>Preparing weekly reports</li></ul>"),
                ("Step 2: Score each opportunity", f"<p>Estimate frequency, time and cost when it goes wrong. The best first projects are <strong>high-volume, rules-based and easy to measure</strong>.</p><div class=\"aia-callout\"><p>Not sure which challenges AI can help with?</p><p><a class=\"btn-ink\" href=\"{ai_en}#finder\">Try the AI Solutions Finder</a></p></div>"),
                ("Step 3: Check your readiness", f"<p>AI works best when customer information lives in one system, processes are documented and calendars are digital.</p><div class=\"aia-callout\"><p>Answer eight quick questions for a preliminary score.</p><p><a class=\"btn-ink\" href=\"{ai_en}#readiness\">Take the AI Readiness Assessment</a></p></div>"),
                ("Step 4: Start with one focused pilot", f"<p>Choose one process, define success and run a 30- to 60-day pilot. Examples include an <a href=\"{ai_en}ai-receptionist/\">AI Receptionist</a>, <a href=\"{ai_en}ai-sales-automation/\">lead follow-up</a> or <a href=\"{ai_en}workflow-automation/\">document processing</a>.</p>"),
                ("Step 5: Measure and expand", f"<p>Track response time, calls answered, appointments booked or hours reclaimed. Compare them with your starting point.</p><div class=\"aia-callout\"><p>Use the ROI calculator to estimate value. Results are estimates, not guarantees.</p><p><a class=\"btn-ink\" href=\"{ai_en}#calculator\">Estimate your AI ROI</a></p></div>"),
                ("Common mistakes to avoid", f"<ul class=\"feature-list\"><li>Automating a broken process instead of fixing it first</li><li>Starting too many projects at once</li><li>Skipping team training</li><li>Letting AI handle sensitive decisions without review</li><li>Not telling customers they are talking to AI</li><li>Not measuring against a baseline</li></ul><p>Our <a href=\"{ai_en}ai-consulting-integration/\">AI Consulting &amp; Integration</a> service starts with a free assessment.</p>"),
            ],
            "more": [("/en/ai-resources/ai-receptionist-guide/", "The 24/7 AI Receptionist Guide"), ("/en/ai-resources/how-to-estimate-ai-roi/", "How to Estimate the ROI of AI Automation"), ("/en/ai-resources/preparing-your-team-for-ai/", "Preparing Your Team for AI Automation"), ("/en/ai-resources/ai-agents-vs-chatbots/", "AI Agents vs. Traditional Chatbots")],
        },
    }
    # remaining articles added below
    rec_es = {
        "title": "Guía del AI Receptionist 24/7 | OjO Marketing Group",
        "desc": "Cómo funciona un AI Receptionist, qué puede y no puede hacer, y cómo estimar el costo de llamadas perdidas en Puerto Rico.",
        "h1": "Guía del AI Receptionist 24/7",
        "lead": "Cómo un AI Receptionist contesta llamadas, agenda citas y pasa lo urgente a su equipo, con prácticas responsables.",
        "read": "7 min de lectura",
        "sections": [
            ("¿Qué es un AI Receptionist?", "<p>Un AI Receptionist es un agente de voz que contesta el teléfono de su negocio, conversa con naturalidad, recoge información y toma acciones que usted aprueba, como agendar una cita o transferir una llamada urgente. Puede trabajar en español e inglés.</p>"),
            ("Cómo funciona una llamada", "<ol class=\"feature-list\"><li><strong>Saludo:</strong> contesta, se identifica como AI y pregunta cómo puede ayudar.</li><li><strong>Comprensión:</strong> escucha y pregunta servicio, pueblo y urgencia.</li><li><strong>Respuesta:</strong> usa información aprobada: horario, área y políticas.</li><li><strong>Acción:</strong> agenda, toma un mensaje o transfiere según sus reglas.</li><li><strong>Récord:</strong> un resumen llega a su equipo y, si hay integración, al CRM.</li></ol>"),
            ("¿Cuánto le cuestan las llamadas perdidas?", f"<p>Una forma simple: <strong>llamadas perdidas al mes × porcentaje de clientes nuevos × tasa de cierre × ganancia promedio por trabajo.</strong></p><p>Ejemplo ilustrativo: 40 llamadas perdidas, 50% de clientes nuevos, 30% de cierre y $200 de ganancia = <strong>$1,200 de ganancia mensual potencial</strong>.</p><div class=\"aia-callout\"><p>Ponga sus números en la calculadora de ROI.</p><p><a class=\"btn-ink\" href=\"{ai_es}#calculator\">Calcular su valor potencial</a></p></div>"),
            ("Qué puede y no puede hacer", "<p><strong>Buen ajuste:</strong> preguntas frecuentes, datos del que llama, citas, llamadas fuera de horas, enrutamiento y servicio bilingüe.</p><p><strong>Deje con personas:</strong> negociaciones complejas, situaciones sensibles, precio final de trabajos a la medida y juicio profesional.</p>"),
            ("Cómo configurarlo con responsabilidad", "<ul class=\"feature-list\"><li>Informar que se habla con un AI Agent</li><li>Usar solo información aprobada</li><li>Definir reglas para llamadas urgentes</li><li>Seguir reglas de consentimiento y grabación</li><li>Revisar resúmenes y mejorar el guion</li><li>Proteger datos con controles de acceso</li></ul>"),
            ("¿Es para usted?", f"<p>Suele ser un buen ajuste si pierde llamadas en horas pico, recibe muchas fuera de horas o atiende clientes en español e inglés. Conozca nuestro <a href=\"{ai_es}ai-receptionist/\">AI Receptionist</a> o pruebe los <a href=\"{ai_es}#demo\">demos en vivo</a>.</p>"),
        ],
        "more": [("/recursos-ai/guia-automatizacion-ai-pequenos-negocios/", "Guía para pequeños negocios"), ("/recursos-ai/como-estimar-el-roi-de-ai/", "Cómo estimar el ROI de AI"), ("/recursos-ai/preparar-su-equipo-para-ai/", "Preparar a su equipo"), ("/recursos-ai/ai-agents-vs-chatbots/", "AI Agents vs. chatbots")],
    }
    rec_en = {
        "title": "The 24/7 AI Receptionist Guide | OjO Marketing Group",
        "desc": "How an AI Receptionist works, what it can and can’t do, and how to estimate the cost of missed calls in Puerto Rico.",
        "h1": "The 24/7 AI Receptionist Guide",
        "lead": "How an AI Receptionist answers calls, books appointments and routes urgent calls to your team, with responsible practices.",
        "read": "7 min read",
        "sections": [
            ("What is an AI Receptionist?", "<p>An AI Receptionist is a voice agent that answers your business phone, has a natural conversation, collects information and takes actions you approve, such as booking an appointment or transferring an urgent call. It can work in English and Spanish.</p>"),
            ("How a call works, step by step", "<ol class=\"feature-list\"><li><strong>Greeting:</strong> answers, identifies itself as AI and asks how it can help.</li><li><strong>Understanding:</strong> listens and asks about service, town and urgency.</li><li><strong>Answering:</strong> uses approved information such as hours and service area.</li><li><strong>Action:</strong> books, takes a message or transfers based on your rules.</li><li><strong>Record:</strong> a summary goes to your team and, where integrated, your CRM.</li></ol>"),
            ("How much are missed calls costing you?", f"<p>A simple estimate: <strong>missed calls per month × share that are new customers × close rate × average profit per job.</strong></p><p>Illustration only: 40 missed calls, 50% new customers, 30% close rate and $200 profit = <strong>$1,200 in potential monthly profit</strong>.</p><div class=\"aia-callout\"><p>Plug your numbers into the ROI calculator.</p><p><a class=\"btn-ink\" href=\"{ai_en}#calculator\">Calculate your potential value</a></p></div>"),
            ("What an AI Receptionist can and can’t do", "<p><strong>Good fit:</strong> FAQs, caller details, appointments, after-hours calls, routing and bilingual service.</p><p><strong>Keep with people:</strong> complex negotiations, sensitive situations, final pricing on custom jobs and professional judgment.</p>"),
            ("Setting one up responsibly", "<ul class=\"feature-list\"><li>Disclose that the caller is speaking with AI</li><li>Use only approved information</li><li>Define rules for urgent calls</li><li>Follow consent and recording rules</li><li>Review summaries and improve the script</li><li>Protect customer data with access controls</li></ul>"),
            ("Is an AI Receptionist right for you?", f"<p>It is often a good fit if you miss calls during busy hours, get many after-hours calls or serve English- and Spanish-speaking customers. Learn more about our <a href=\"{ai_en}ai-receptionist/\">AI Receptionist</a> or try the <a href=\"{ai_en}#demo\">live demos</a>.</p>"),
        ],
        "more": [("/en/ai-resources/small-business-ai-automation-guide/", "Small Business AI Automation Guide"), ("/en/ai-resources/how-to-estimate-ai-roi/", "How to Estimate AI ROI"), ("/en/ai-resources/preparing-your-team-for-ai/", "Preparing Your Team for AI"), ("/en/ai-resources/ai-agents-vs-chatbots/", "AI Agents vs. Chatbots")],
    }
    articles["/recursos-ai/guia-ai-receptionist/"] = rec_es
    articles["/en/ai-resources/ai-receptionist-guide/"] = rec_en
    articles["/recursos-ai/como-estimar-el-roi-de-ai/"] = {
        "title": "Cómo estimar el ROI de AI | OjO Marketing Group",
        "desc": "Método paso a paso para estimar el ROI de la automatización con AI en un negocio en Puerto Rico.",
        "h1": "Cómo estimar el ROI de la automatización con AI",
        "lead": "Separe valor de productividad y ganancia adicional, use fórmulas claras y mantenga el estimado honesto.",
        "read": "7 min de lectura",
        "sections": [
            ("Dos tipos de valor", "<ul class=\"feature-list\"><li><strong>Valor de productividad:</strong> horas que su equipo recupera, valoradas al costo laboral. No es necesariamente ahorro en efectivo.</li><li><strong>Ganancia adicional:</strong> ingresos nuevos de leads que de otro modo se perderían.</li></ul>"),
            ("Las fórmulas", "<ol class=\"feature-list\"><li><strong>Horas al mes</strong> = personas apoyadas × horas ahorradas al día × días laborables</li><li><strong>Valor de productividad</strong> = horas al mes × costo por hora</li><li><strong>Ganancia adicional</strong> = leads adicionales × conversión × ganancia por venta</li><li><strong>Valor neto mensual</strong> = productividad + ganancia adicional − inversión mensual</li><li><strong>Inversión del primer año</strong> = inversión mensual × 12 + implementación</li><li><strong>ROI</strong> = (valor del primer año − inversión) ÷ inversión</li></ol>"),
            ("Un ejemplo ilustrativo", f"<p>Números hipotéticos, no precios de OjO. 2 personas, 1 hora al día, 22 días: <strong>44 horas al mes</strong>. A $20 la hora: <strong>$880</strong>. 4 leads × 25% × $200 = <strong>$200</strong>. Inversión hipotética $400 al mes + $2,000 de setup. Valor neto $680. ROI aproximado <strong>91%</strong>. Recuperación cerca de <strong>3 meses</strong>.</p><div class=\"aia-callout\"><p>La calculadora corre estas fórmulas con sus números.</p><p><a class=\"btn-ink\" href=\"{ai_es}#calculator\">Abrir la calculadora de ROI</a></p></div>"),
            ("Haga el estimado realista", "<ul class=\"feature-list\"><li>Use horas conservadoras</li><li>Use su tasa de cierre y ganancia reales</li><li>Incluya capacitación y setup</li><li>Pruebe un escenario a la mitad</li><li>Las horas recuperadas valen cuando se redirigen a trabajo productivo</li></ul>"),
            ("Más allá de los números", f"<p>Respuestas más rápidas, servicio consistente y menos estrés también importan. Pida una <a href=\"{ai_es}#assessment\">evaluación de AI gratis</a>.</p>"),
        ],
        "more": [("/recursos-ai/guia-automatizacion-ai-pequenos-negocios/", "Guía para pequeños negocios"), ("/recursos-ai/guia-ai-receptionist/", "Guía del AI Receptionist"), ("/recursos-ai/preparar-su-equipo-para-ai/", "Preparar a su equipo"), ("/recursos-ai/ai-agents-vs-chatbots/", "AI Agents vs. chatbots")],
    }
    articles["/en/ai-resources/how-to-estimate-ai-roi/"] = {
        "title": "How to Estimate the ROI of AI Automation | OjO Marketing Group",
        "desc": "A step-by-step method to estimate the ROI of AI automation for a business in Puerto Rico.",
        "h1": "How to Estimate the ROI of AI Automation",
        "lead": "Separate productivity value from additional profit, use clear formulas and keep the estimate honest.",
        "read": "7 min read",
        "sections": [
            ("Two kinds of value", "<ul class=\"feature-list\"><li><strong>Productivity value:</strong> hours your team reclaims, valued at labor cost. This is not necessarily cash savings.</li><li><strong>Additional profit:</strong> new revenue from leads that would otherwise be lost.</li></ul>"),
            ("The formulas", "<ol class=\"feature-list\"><li><strong>Monthly hours</strong> = people supported × hours saved per day × working days</li><li><strong>Productivity value</strong> = monthly hours × hourly cost</li><li><strong>Additional profit</strong> = extra leads × conversion × profit per sale</li><li><strong>Net monthly value</strong> = productivity + additional profit − monthly investment</li><li><strong>First-year investment</strong> = monthly investment × 12 + setup</li><li><strong>ROI</strong> = (first-year value − investment) ÷ investment</li></ol>"),
            ("An illustrative example", f"<p>Hypothetical numbers, not OjO prices. 2 people, 1 hour a day, 22 days: <strong>44 hours a month</strong>. At $20/hour: <strong>$880</strong>. 4 leads × 25% × $200 = <strong>$200</strong>. Hypothetical investment $400/month + $2,000 setup. Net value $680. ROI about <strong>91%</strong>. Payback about <strong>3 months</strong>.</p><div class=\"aia-callout\"><p>The calculator runs these formulas with your numbers.</p><p><a class=\"btn-ink\" href=\"{ai_en}#calculator\">Open the AI ROI calculator</a></p></div>"),
            ("Make your estimate realistic", "<ul class=\"feature-list\"><li>Use conservative hours saved</li><li>Use your actual close rate and profit</li><li>Include training and setup</li><li>Test a half-results scenario</li><li>Reclaimed hours create value when redirected to productive work</li></ul>"),
            ("Beyond the numbers", f"<p>Faster responses, consistent service and less stress also matter. Request a <a href=\"{ai_en}#assessment\">free AI Business Assessment</a>.</p>"),
        ],
        "more": [("/en/ai-resources/small-business-ai-automation-guide/", "Small Business Guide"), ("/en/ai-resources/ai-receptionist-guide/", "AI Receptionist Guide"), ("/en/ai-resources/preparing-your-team-for-ai/", "Preparing Your Team"), ("/en/ai-resources/ai-agents-vs-chatbots/", "AI Agents vs. Chatbots")],
    }
    articles["/recursos-ai/preparar-su-equipo-para-ai/"] = {
        "title": "Preparar a su equipo para AI | OjO Marketing Group",
        "desc": "Cómo presentar la automatización con AI de forma centrada en las personas en un negocio en Puerto Rico.",
        "h1": "Cómo preparar a su equipo para la automatización con AI",
        "lead": "La adopción funciona cuando el equipo entiende cómo la AI le ayuda: menos trabajo repetitivo y más tiempo para lo que requiere su criterio.",
        "read": "6 min de lectura",
        "sections": [
            ("Empiece por el porqué", "<p>Explique la meta en términos humanos: menos trabajo repetitivo, menos interrupciones, respuestas más rápidas y más tiempo para el trabajo que necesita su destreza. Nuestra filosofía: <strong>Automatice tareas. Empodere personas. Transforme negocios.</strong></p>"),
            ("Sea transparente", "<p>La automatización puede cambiar cómo se organizan algunas tareas. Sea honesto sobre qué cambia, qué no, y cómo se tomarán decisiones.</p>"),
            ("Involucre a quien hace el trabajo", "<ul class=\"feature-list\"><li>Pregunte qué tareas les gustaría automatizar</li><li>Mapeen juntos el proceso actual</li><li>Nombre un campeón por piloto</li><li>Deje que el equipo pruebe y sugiera mejoras</li></ul>"),
            ("Capacite para generar confianza", f"<p>La capacitación corta funciona mejor: qué hace la AI, qué no hace, cómo revisar su trabajo y cómo escalar. Un <a href=\"{ai_es}ai-consulting-integration/\">AI Business Assistant</a> interno también puede ayudar.</p>"),
            ("Mantenga a las personas al mando", "<p>Defina qué hace la AI sola y qué necesita aprobación. Decisiones sensibles y excepciones van a una persona.</p>"),
            ("Celebre el tiempo recuperado", f"<p>Comparta qué hizo el equipo con el tiempo recuperado.</p><div class=\"aia-callout\"><p>Una pregunta de la evaluación de preparación pregunta si su equipo está abierto a la AI.</p><p><a class=\"btn-ink\" href=\"{ai_es}#readiness\">Revisar la preparación de su equipo</a></p></div>"),
        ],
        "more": [("/recursos-ai/guia-automatizacion-ai-pequenos-negocios/", "Guía para pequeños negocios"), ("/recursos-ai/guia-ai-receptionist/", "Guía del AI Receptionist"), ("/recursos-ai/como-estimar-el-roi-de-ai/", "Cómo estimar el ROI"), ("/recursos-ai/ai-agents-vs-chatbots/", "AI Agents vs. chatbots")],
    }
    articles["/en/ai-resources/preparing-your-team-for-ai/"] = {
        "title": "Preparing Your Team for AI Automation | OjO Marketing Group",
        "desc": "How to introduce AI automation in a human-centered way for a business in Puerto Rico.",
        "h1": "Preparing Your Team for AI Automation",
        "lead": "Adoption works when people understand how AI helps them: less repetitive work and more time for work that needs their judgment.",
        "read": "6 min read",
        "sections": [
            ("Start with the why", "<p>Explain the goal in human terms: less repetitive work, fewer interruptions, faster answers and more time for skilled work. Our philosophy: <strong>Automate tasks. Empower people. Transform businesses.</strong></p>"),
            ("Be transparent", "<p>Automation can change how some tasks are organized. Be honest about what will change, what won’t, and how decisions will be made.</p>"),
            ("Involve the people who do the work", "<ul class=\"feature-list\"><li>Ask which tasks they would most like to automate</li><li>Map the current process together</li><li>Name a champion for each pilot</li><li>Let the team test and suggest improvements</li></ul>"),
            ("Train for confidence", f"<p>Short training works best: what AI does, what it doesn’t, how to review its work and how to escalate. An internal <a href=\"{ai_en}ai-consulting-integration/\">AI Business Assistant</a> can also help.</p>"),
            ("Keep people in control", "<p>Define which tasks AI handles on its own and which need approval. Sensitive decisions and exceptions go to a person.</p>"),
            ("Celebrate reclaimed time", f"<p>Share what the team did with the time they reclaimed.</p><div class=\"aia-callout\"><p>One readiness question asks whether your team is open to AI.</p><p><a class=\"btn-ink\" href=\"{ai_en}#readiness\">Check your team’s AI readiness</a></p></div>"),
        ],
        "more": [("/en/ai-resources/small-business-ai-automation-guide/", "Small Business Guide"), ("/en/ai-resources/ai-receptionist-guide/", "AI Receptionist Guide"), ("/en/ai-resources/how-to-estimate-ai-roi/", "How to Estimate AI ROI"), ("/en/ai-resources/ai-agents-vs-chatbots/", "AI Agents vs. Chatbots")],
    }
    articles["/recursos-ai/ai-agents-vs-chatbots/"] = {
        "title": "AI Agents vs. chatbots tradicionales | OjO Marketing Group",
        "desc": "Diferencia entre chatbots de reglas y AI Agents que planifican, crean workflows, usan herramientas y actúan hacia una meta.",
        "h1": "AI Agents vs. chatbots tradicionales",
        "lead": "Los AI Agents planifican, crean workflows, usan herramientas inteligentes y toman acciones autónomas hacia una meta. Un chatbot tradicional sigue un árbol de decisiones.",
        "read": "5 min de lectura",
        "sections": [
            ("Chatbots tradicionales", "<p>Siguen árboles de decisión: el visitante pulsa un botón o escribe una palabra clave y el bot responde con un texto preescrito. Son predecibles pero rígidos. Cuando la pregunta no coincide con el guion, la conversación suele terminar en frustración.</p>"),
            ("AI Agents", "<p>Los AI Agents entienden lenguaje natural, siguen el hilo de la conversación y trabajan hacia una meta, como agendar una cita. Pueden usar herramientas conectadas —calendario, CRM o base de conocimiento— y seguir las reglas que usted define.</p>"),
            ("Comparación lado a lado", "<ul class=\"feature-list\"><li><strong>Comprensión:</strong> los chatbots buscan palabras clave; los AI Agents entienden intención y contexto</li><li><strong>Flexibilidad:</strong> los chatbots siguen caminos fijos; los AI Agents se adaptan</li><li><strong>Acciones:</strong> los chatbots sobre todo contestan; los AI Agents pueden agendar, actualizar récords y disparar workflows</li><li><strong>Idiomas:</strong> los chatbots necesitan guiones separados; los AI Agents pueden conversar en español e inglés</li><li><strong>Mantenimiento:</strong> los chatbots necesitan cada camino escrito; los AI Agents trabajan con su información aprobada</li></ul>"),
            ("Dónde ayudan más los AI Agents", f"<p>Servicio en la página web, llamadas, calificación de leads, citas y conocimiento interno. Vea <a href=\"{ai_es}ai-website-assistants/\">AI Website Assistants</a>, <a href=\"{ai_es}ai-voice-agents/\">AI Voice Agents</a> y <a href=\"{ai_es}ai-receptionist/\">AI Receptionist</a>.</p>"),
            ("Los límites importan", f"<p>Como los AI Agents pueden tomar acciones, necesitan límites: fuentes aprobadas, acciones permitidas, escalamiento humano, aviso de que se habla con AI y revisión regular.</p><div class=\"aia-callout\"><p>Use el AI Solutions Finder para ver qué AI Agents encajan con sus retos.</p><p><a class=\"btn-ink\" href=\"{ai_es}#finder\">Encontrar la solución de AI</a></p></div>"),
        ],
        "more": [("/recursos-ai/guia-automatizacion-ai-pequenos-negocios/", "Guía para pequeños negocios"), ("/recursos-ai/guia-ai-receptionist/", "Guía del AI Receptionist"), ("/recursos-ai/como-estimar-el-roi-de-ai/", "Cómo estimar el ROI"), ("/recursos-ai/preparar-su-equipo-para-ai/", "Preparar a su equipo")],
    }
    articles["/en/ai-resources/ai-agents-vs-chatbots/"] = {
        "title": "AI Agents vs. Traditional Chatbots | OjO Marketing Group",
        "desc": "The difference between rule-based chatbots and AI Agents that plan, create workflows, use smart tools and take actions toward a goal.",
        "h1": "AI Agents vs. Traditional Chatbots",
        "lead": "AI Agents plan, create workflows, use smart tools and take autonomous actions toward a goal. A traditional chatbot follows a decision tree.",
        "read": "5 min read",
        "sections": [
            ("Traditional chatbots", "<p>They follow decision trees: the visitor clicks a button or types a keyword, and the bot replies with a pre-written answer. They are predictable but rigid. When a question doesn’t match the script, the conversation often ends in frustration.</p>"),
            ("AI Agents", "<p>AI Agents understand natural language, keep track of the conversation and work toward a goal, such as booking an appointment. They can use tools you connect — calendar, CRM or knowledge base — and follow the rules you set.</p>"),
            ("Side-by-side comparison", "<ul class=\"feature-list\"><li><strong>Understanding:</strong> chatbots match keywords; AI Agents understand intent and context</li><li><strong>Flexibility:</strong> chatbots follow fixed paths; AI Agents adapt</li><li><strong>Actions:</strong> chatbots mostly answer; AI Agents can book, update records and trigger workflows</li><li><strong>Languages:</strong> chatbots need separate scripts; AI Agents can converse in English and Spanish</li><li><strong>Maintenance:</strong> chatbots need every path written; AI Agents work from your approved information</li></ul>"),
            ("Where AI Agents help most", f"<p>Website customer service, phone calls, lead qualification, appointments and internal knowledge. See <a href=\"{ai_en}ai-website-assistants/\">AI Website Assistants</a>, <a href=\"{ai_en}ai-voice-agents/\">AI Voice Agents</a> and <a href=\"{ai_en}ai-receptionist/\">AI Receptionist</a>.</p>"),
            ("Guardrails matter", f"<p>Because AI Agents can take actions, they need limits: approved sources, allowed actions, human escalation, disclosure that the customer is talking to AI, and regular review.</p><div class=\"aia-callout\"><p>Use the AI Solutions Finder to see which AI Agents fit your challenges.</p><p><a class=\"btn-ink\" href=\"{ai_en}#finder\">Find the right AI solution</a></p></div>"),
        ],
        "more": [("/en/ai-resources/small-business-ai-automation-guide/", "Small Business Guide"), ("/en/ai-resources/ai-receptionist-guide/", "AI Receptionist Guide"), ("/en/ai-resources/how-to-estimate-ai-roi/", "How to Estimate AI ROI"), ("/en/ai-resources/preparing-your-team-for-ai/", "Preparing Your Team")],
    }
    for path, data in articles.items():
        article_page(path, data)


def main():
    hub_page("/inteligencia-artificial/")
    hub_page("/en/ai-automation/")
    for slug, pair in AI_PAGES.items():
        sub_ai_page(f"/inteligencia-artificial/{slug}/", slug, pair["es"])
        sub_ai_page(f"/en/ai-automation/{slug}/", slug, pair["en"])
    industries_hub("/industrias/")
    industries_hub("/en/industries/")
    for path, data in INDUSTRY.items():
        industry_page(path, data)
    redirect_page(
        "/industrias/hvac/",
        "/industrias/aire-acondicionado/",
        "Aire Acondicionado (A/C)",
        "Esta página se movió a Aire Acondicionado (A/C), mini-splits e inverters.",
        "Esta página se movió. Continúe a",
    )
    redirect_page(
        "/en/industries/hvac/",
        "/en/industries/air-conditioning/",
        "A/C & Cooling",
        "This page moved to A/C and cooling, mini-splits and inverters.",
        "This page has moved. Continue to",
    )
    resources_hub("/recursos-ai/")
    resources_hub("/en/ai-resources/")
    build_articles()
    privacy_page("/privacidad/")
    privacy_page("/en/privacy/")
    english_service("/en/web-design/", "/diseno-de-paginas-web/", "Web Design in Puerto Rico | OjO Marketing Group", "Web Design in Puerto Rico: fast, bilingual, mobile-first websites with SEO from day one. Call 787-448-9030.", "Web Design in Puerto Rico", "We create fast, clear, mobile-first websites so customers who search on Google find you, trust you and call you.", ["A website today is your 24/7 salesperson. We design sites for businesses across Puerto Rico, in Spanish, English or both.", "Each project starts by understanding your business and customers. Then we design, write content in the words people actually search, and leave the site ready for Google.", "After launch we keep a clear structure so you or our team can update hours, services and photos without breaking the site."], ["Custom design, mobile-first", "Spanish, English or bilingual pages", "SEO basics: titles, descriptions and structured data", "Contact form, call button and WhatsApp link", "Domain, SSL hosting and professional email if needed", "Maintenance and updates after launch"])
    english_service("/en/seo/", "/seo-puerto-rico/", "SEO in Puerto Rico | OjO Marketing Group", "SEO in Puerto Rico so customers find you on Google and Google Maps. Local, technical and content SEO. Call 787-448-9030.", "SEO in Puerto Rico: show up on Google", "Search engine optimization for businesses in Puerto Rico: more visits from people already looking for what you offer.", ["When someone searches for your service in San Juan, Bayamón, Caguas or Ponce, the first results get most of the calls.", "We work on technical SEO, content in the language your customers use, and local signals such as your Google Business Profile.", "Puerto Rico is bilingual. We review real queries in Spanish and English and prioritize pages that can bring calls."], ["SEO audit with Google data", "Keyword and local competitor research", "Technical fixes", "Service pages and content", "Local SEO alignment", "Monthly tracking"])
    english_service("/en/printing-and-signs/", "/rotulacion-y-letreros/", "Printing & Signs in Puerto Rico | OjO Marketing Group", "Printing, signs, vehicle graphics and banners in Puerto Rico. Call 787-448-9030.", "Printing & Signs in Puerto Rico", "Business cards, flyers, banners, storefront signs and vehicle graphics that carry your brand offline.", ["Print and signs still close the loop after someone finds you online.", "We design and produce materials that match your brand, from business cards to vehicle wraps.", "We serve businesses across the island and can coordinate printing with your website and campaigns."], ["Business cards, flyers and brochures", "Banners, mesh and yard signs", "Storefront and event signage", "Vehicle graphics and magnets", "Brand-matched design", "Delivery coordination in Puerto Rico"])
    english_service("/en/social-media/", "/manejo-de-redes-sociales/", "Social Media Management in Puerto Rico | OjO Marketing Group", "Social Media management in Puerto Rico: consistent, on-brand content in Spanish and English. Call 787-448-9030.", "Social Media management in Puerto Rico", "Consistent, on-brand content that builds an audience and keeps your business top of mind.", ["Social Media works when posts are regular, useful and true to your brand.", "We plan content, write in Spanish, English or both, and keep your profiles active.", "We connect Social Media with your website, ads and AI follow-up when that helps you capture more leads."], ["Content calendar", "Posts in Spanish, English or both", "Community replies according to your guidelines", "Creative aligned with your brand", "Reporting on what is working", "Coordination with ads and your website"])
    english_service("/en/google-workspace/", "/google-workspace/", "Google Workspace Business Email in Puerto Rico | OjO", "Professional Google Workspace email at your domain, set up by an authorized reseller in Puerto Rico. Call 787-448-9030.", "Google Workspace business email", "Professional email at your own domain, set up and ready to use. We are an authorized Google Workspace reseller.", ["Email at your domain looks more professional than a free inbox and keeps your brand consistent.", "We set up Google Workspace, migrate mail when needed and help your team start using Gmail, Calendar and Drive.", "Workspace also becomes the base for later AI and automation work."], ["Google Workspace setup", "Email at your domain", "Migration assistance when needed", "User accounts and basic training", "Authorized reseller support", "Coordination with your website and domain"])
    sitemap()
    print("built AI, industry, resource, privacy and English service pages + sitemap")


if __name__ == "__main__":
    main()

