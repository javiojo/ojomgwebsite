#!/usr/bin/env python3
"""Build the Spanish service pages and the English home page (/en/) from index.html.

index.html stays the source of truth for the design (CSS) and the ES/EN copy.
Re-run after design changes to index.html:  python3 scripts/build_pages.py
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ojomg.com"
LASTMOD = "2026-12-21"
PORTFOLIO_LASTMOD = "2026-12-21"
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
      "Una página web hoy es su vendedor 24/7. En OjO Marketing Group diseñamos sitios para negocios en todo Puerto Rico, de San Juan a Mayagüez, en español, en inglés o en ambos idiomas. El visitante típico llega desde el celular, muchas veces después de una búsqueda local o de un anuncio, y decide en pocos segundos si llama, escribe por WhatsApp o se va.",
      "Cada proyecto empieza por entender su negocio y a sus clientes. Luego diseñamos, escribimos el contenido con las palabras que la gente realmente busca, y lo dejamos optimizado para Google, con velocidad, estructura y datos del negocio bien configurados. El diseño no es solo verse bien: tiene que explicar qué hace, dónde atiende y cómo contactarlo sin rodeos.",
      "En Puerto Rico muchos negocios todavía dependen de una página vieja, de un perfil en redes o de un directorio. Eso puede servir para existir, pero no reemplaza un sitio propio con su dominio, su correo profesional y páginas que contesten lo que el cliente pregunta antes de llamar. Si su clientela busca en español y en inglés, el sitio tiene que funcionar en ambos idiomas sin copiar y pegar traducciones a medias.",
      "También pensamos en lo que pasa después del lanzamiento. Una página que nadie actualiza se queda atrás: cambian horarios, servicios, fotos y promociones. Por eso dejamos una estructura clara para que usted o nuestro equipo puedan hacer cambios sin romper el sitio, y le explicamos qué conviene medir (llamadas, formularios, clics a WhatsApp) en lugar de solo mirar visitas.",
    ],
    "process": [
      ("Conversación inicial", "Hablamos de su negocio, sus clientes en Puerto Rico, los servicios que más le interesa vender y lo que ya tiene: dominio, logo, fotos, textos y página actual."),
      ("Estructura y contenido", "Definimos las páginas, el orden de la información y los llamados a la acción. Escribimos o editamos el texto en el tono de su marca, en español, inglés o ambos."),
      ("Diseño pensado para el celular", "Diseñamos primero para la pantalla del teléfono, que es donde la mayoría de sus clientes va a ver el sitio, y luego ajustamos la versión de computadora."),
      ("SEO técnico de base", "Configuramos títulos, descripciones, encabezados, datos estructurados del negocio, velocidad, SSL y un sitemap para que Google pueda entender e indexar el sitio."),
      ("Revisión y lanzamiento", "Revisamos formularios, botones de llamada, enlaces y la versión móvil con usted. Publicamos el sitio y le dejamos claro cómo pedir cambios."),
      ("Acompañamiento", "Después del lanzamiento podemos encargarnos del hosting, el correo de Google Workspace, el SEO continuo o los anuncios, según lo que su negocio necesite."),
    ],
    "deliverables": [
      "Sitio a la medida, con diseño pensado primero para el celular",
      "Páginas en español, inglés o bilingües, según su clientela",
      "Textos orientados a lo que sus clientes buscan en Google",
      "Formulario de contacto, botón de llamada y enlace a WhatsApp",
      "SEO básico: títulos, descripciones, datos estructurados y sitemap",
      "Dominio, hosting con SSL y correo profesional, si los necesita",
      "Capacitación breve para actualizar textos o fotos, cuando aplique",
      "Mantenimiento y cambios después del lanzamiento",
    ],
    "industries": [
      "Restaurantes, cafeterías y food trucks",
      "Consultorios médicos, dentales y de salud",
      "Bienes raíces y administración de propiedades",
      "Contratistas, ebanistería y oficios",
      "Comercios, talleres y concesionarios",
      "Servicios profesionales y oficinas",
      "Turismo, hospederías y actividades",
      "Organizaciones y negocios familiares",
    ],
    "related": 'Si su prioridad es aparecer cuando alguien busca su servicio, combine el sitio con <a href="/seo-puerto-rico/">SEO en Puerto Rico</a>. Para el correo con su dominio, vea <a href="/google-workspace/">Google Workspace</a>. Puede ver sitios publicados, como ClasificadosGratisPR y Ebanistería Vicente, en el <a href="/portafolio/">portafolio</a>.',
    "includes": ["Diseño a la medida, pensado primero para el celular", "Sitios en español, inglés o bilingües", "SEO básico incluido: títulos, descripciones y datos estructurados", "Formulario de contacto, botón de llamada y enlace a WhatsApp", "Dominio, hosting con SSL y correo profesional", "Mantenimiento y cambios cuando los necesite"],
    "why": [("Desde el 2000", "Más de dos décadas creando páginas web y mercadeo para negocios."), ("Todo en un solo lugar", "Página, dominio, hosting, correo de Google Workspace, impresos y anuncios con un mismo equipo."), ("Hecho para Google", "Cada página sale con velocidad, estructura y SEO local para Puerto Rico.")],
    "faq": [
      ("¿Cuánto cuesta una página web en Puerto Rico?", "Depende del número de páginas, los idiomas y las funciones (tienda, citas, formularios). Le damos un estimado claro y sin compromiso después de una llamada corta."),
      ("¿Cuánto tiempo toma hacer la página?", "Una página sencilla puede estar lista en pocas semanas desde que tenemos su contenido (textos, logo y fotos). Le damos una fecha estimada al comenzar."),
      ("¿La página va a funcionar bien en el celular?", "Sí. Diseñamos primero para el celular, porque es donde la mayoría de sus clientes la va a ver."),
      ("¿Pueden hacer la página en inglés también?", "Sí. Somos un equipo bilingüe y podemos hacer su página en español, en inglés o en ambos idiomas."),
      ("¿Qué necesito tener listo para empezar?", "Lo ideal es el logo, fotos reales del negocio, una lista de servicios, horarios, pueblos que atiende y cómo quiere que lo contacten. Si falta algo, le ayudamos a organizarlo."),
      ("¿Incluyen hosting y el dominio?", "Podemos registrar o transferir el dominio, configurar el hosting con SSL y dejar el correo profesional funcionando. Usted decide si lo manejamos nosotros o si ya tiene un proveedor."),
      ("¿La página nueva ayuda con el SEO?", "Sí, si sale con buena estructura, velocidad y contenido claro. El SEO continuo —contenido, SEO local y seguimiento en Search Console— es un trabajo aparte que podemos hacer después del lanzamiento."),
      ("¿Pueden rehacer una página que ya tengo?", "Sí. Revisamos lo que funciona, lo que Google ya indexó y lo que conviene redirigir, para no perder las URLs que todavía reciben visitas."),
    ],
  },
  {
    "slug": "seo-puerto-rico", "short": "SEO (posicionamiento en Google)",
    "title": "SEO en Puerto Rico: Posicionamiento en Google | OjO Marketing Group",
    "desc": "SEO en Puerto Rico para que sus clientes lo encuentren en Google y Google Maps: SEO local, técnico y de contenido, con reportes claros. Llame al 787-448-9030.",
    "h1": "SEO en Puerto Rico: aparezca en Google",
    "lead": "Posicionamiento en Google para negocios en Puerto Rico: más visitas de personas que ya están buscando lo que usted ofrece.",
    "body": [
      "Cuando alguien busca su servicio en Google, en San Juan, Bayamón, Caguas o Ponce, los primeros resultados se llevan la mayoría de las llamadas. El SEO es el trabajo de ganarse ese lugar sin pagar por cada clic. No es un truco de una semana: es ordenar la página, el contenido y las señales locales para que Google entienda qué hace su negocio y a quién le sirve.",
      "Trabajamos tres frentes: la parte técnica de su página (velocidad, indexación, datos estructurados), el contenido (páginas que contestan lo que sus clientes buscan, en el español de Puerto Rico) y las señales locales (Perfil de Negocio de Google, reseñas y directorios). En la isla, muchas búsquedas mezclan el servicio con el pueblo o con \"cerca de mí\", así que el SEO local pesa tanto como el contenido.",
      "El mercado de Puerto Rico es bilingüe. Hay clientes que buscan \"dentista en Guaynabo\" y otros que escriben \"dentist near me\". Revisamos las consultas reales de su industria, en español e inglés, y priorizamos las páginas que pueden traer llamadas, no solo tráfico. También miramos si su sitio se puede rastrear: una página lenta, sin títulos claros o bloqueada por error no va a competir aunque el diseño se vea bien.",
      "Somos honestos con el alcance. El SEO no garantiza el primer lugar, y nadie serio debería prometerlo. Lo que sí hacemos es un plan claro, cambios medibles y un reporte que usted pueda leer: qué se corrigió, qué páginas se publicaron y cómo se mueven las impresiones y las consultas en Google Search Console. Si hace falta una landing page nueva o apoyar con Google Ads mientras el SEO madura, lo hablamos con números, no con promesas.",
    ],
    "process": [
      ("Auditoría con datos de Google", "Revisamos indexación, velocidad, Search Console, títulos, contenido y el Perfil de Negocio. Le decimos qué está frenando las búsquedas locales."),
      ("Palabras clave y competencia local", "Identificamos cómo buscan sus clientes en Puerto Rico, en español e inglés, y qué páginas necesita cada servicio."),
      ("Arreglos técnicos", "Corregimos lo que impide rastrear o entender el sitio: canonical, sitemap, datos estructurados, errores 404 útiles y rendimiento en el celular."),
      ("Contenido y páginas de servicio", "Mejoramos o creamos páginas que contestan la búsqueda: qué ofrece, dónde atiende, cómo es el proceso y cómo contactarlo."),
      ("SEO local", "Alineamos nombre, teléfono, área de servicio, categorías y reseñas. El Perfil de Negocio de Google y el sitio tienen que contar la misma historia."),
      ("Seguimiento mensual", "Medimos consultas, páginas e indexación. Ajustamos el plan según lo que Google muestra, no según una lista genérica de tareas."),
    ],
    "deliverables": [
      "Auditoría SEO con datos de Google PageSpeed y Search Console",
      "Lista priorizada de palabras clave para Puerto Rico",
      "Optimización de títulos, descripciones, encabezados y datos estructurados",
      "Revisión de indexación, sitemap y problemas técnicos",
      "Recomendaciones para el Perfil de Negocio de Google y reseñas",
      "Contenido nuevo o reescrito para los servicios que más le interesan",
      "Reporte mensual: qué se hizo, qué cambió y qué sigue",
      "Coordinación con su página web y, si aplica, con Google Ads",
    ],
    "industries": [
      "Negocios locales que dependen de llamadas y visitas",
      "Clínicas y profesionales de la salud",
      "Restaurantes y hospitalidad",
      "Contratistas y servicios a domicilio",
      "Bienes raíces",
      "Talleres, dealers y servicios automotrices",
      "Comercios con clientela en varios pueblos",
      "Empresas que venden en español e inglés",
    ],
    "related": 'Si quiere que Google AI Overviews, ChatGPT, Gemini, Perplexity o Claude citen su negocio, el SEO se complementa con <a href="/aeo-puerto-rico/">AEO (Answer Engine Optimization)</a>. Nuestros planes de SEO están preparados para AEO, con lo básico incluido. <a href="/aeo-puerto-rico/">Añada AEO para que lo citen en las respuestas de AI</a>. El SEO rinde más cuando el sitio está bien hecho: vea <a href="/diseno-de-paginas-web/">diseño de páginas web</a>. Si también publica en redes, el contenido puede apoyar las mismas búsquedas; conozca el <a href="/manejo-de-redes-sociales/">manejo de redes sociales</a>. Hay ejemplos de sitios en el <a href="/portafolio/">portafolio</a>.',
    "includes": ["Auditoría SEO con datos reales de Google PageSpeed y Search Console", "Investigación de palabras clave en español e inglés para Puerto Rico", "Optimización de títulos, descripciones, encabezados y datos estructurados", "SEO local: Perfil de Negocio de Google, reseñas y directorios", "Contenido nuevo para los servicios que más le interesan", "Reporte mensual claro: qué se hizo y qué cambió"],
    "why": [("Honestos con los números", "Le mostramos datos reales de Google, sin promesas de \"primer lugar garantizado\"."), ("Conocemos el mercado", "Más de 20 años haciendo mercadeo para negocios en Puerto Rico."), ("SEO + página + anuncios", "Si hace falta arreglar la página o apoyar con Google Ads, lo hacemos nosotros mismos.")],
    "faq": [
      ("¿Cuánto tiempo toma ver resultados con SEO?", "Normalmente se empiezan a ver cambios en dos a tres meses, y los resultados fuertes en seis meses o más, según la competencia de su industria."),
      ("¿Garantizan el primer lugar en Google?", "No. Nadie puede garantizarlo honestamente. Sí le garantizamos trabajo transparente y reportes con datos reales de Google."),
      ("¿Qué es el SEO local?", "Es optimizar su negocio para búsquedas con ubicación, como \"cerca de mí\" o \"en Bayamón\", incluyendo su Perfil de Negocio de Google y Google Maps."),
      ("¿Necesito una página nueva para hacer SEO?", "No siempre. Primero auditamos su página actual y le decimos qué se puede mejorar y qué conviene rehacer."),
      ("¿El SEO reemplaza a Google Ads?", "No. Google Ads puede traer visitas mientras el SEO madura. Muchos negocios en Puerto Rico usan ambos: anuncios para demanda inmediata y SEO para no pagar cada clic a largo plazo."),
      ("¿Trabajan el SEO en inglés también?", "Sí. Si su clientela busca en inglés, preparamos títulos y contenido para esas consultas, sin descuidar el español."),
      ("¿Qué incluye el reporte mensual?", "Un resumen claro de lo que se hizo, cambios de indexación o consultas en Search Console, y las próximas prioridades. Evitamos reportes llenos de métricas que no ayudan a decidir."),
      ("¿Pueden ayudar con reseñas y el Perfil de Negocio?", "Sí. Le orientamos para completar el perfil, pedir reseñas de forma correcta y mantener nombre, teléfono y área de servicio consistentes con su página."),
    ],
  },
  {
    "slug": "rotulacion-y-letreros", "short": "Impresos, rotulación y letreros",
    "title": "Rotulación, Letreros e Impresos en Puerto Rico | OjO Marketing Group",
    "desc": "Rotulación de vehículos, letreros para negocios, banners, magnéticos, tarjetas de presentación e impresos en Puerto Rico. Diseño incluido. Llame al 787-448-9030.",
    "h1": "Rotulación, letreros e impresos en Puerto Rico",
    "lead": "Llevamos su marca fuera de la pantalla: rotulación de vehículos, letreros para su negocio, banners y todos los impresos que necesita, con diseño incluido.",
    "body": [
      "Su marca tiene que verse igual de bien en la calle que en Internet. Diseñamos y producimos rotulación y materiales impresos para negocios en todo Puerto Rico, con el mismo estilo de su página web y sus redes. Un letrero legible desde la acera, una guagua rotulada o una tarjeta bien impresa siguen siendo la forma en que mucha gente en la isla confirma que el negocio existe y se ve serio.",
      "Desde una caja de tarjetas de presentación hasta la rotulación de su flota o el letrero de su local, nos encargamos del diseño, los materiales y la producción. Antes de imprimir revisamos medidas, contraste, distancia de lectura y el uso real: no es lo mismo un yard sign de fin de semana que un toldo o un letrero de fachada que tiene que aguantar sol y lluvia.",
      "En Puerto Rico el clima y el uso diario importan. Un banner de evento, un mesh para una verja y un magnético para el carro resuelven problemas distintos. Le preguntamos dónde va a estar la pieza, cuánto tiempo debe durar y a qué distancia se tiene que leer. Con eso recomendamos material y tamaño, en lugar de venderle lo más grande o lo más barato sin contexto.",
      "También cuidamos la consistencia. Si su página, sus redes y sus impresos usan logos, colores o teléfonos distintos, el cliente duda. Por eso el diseño de rotulación se alinea con el resto de su mercadeo. Si todavía no tiene logo, lo diseñamos antes de producir. Si ya tiene una marca, la respetamos y la adaptamos al formato de cada pieza.",
    ],
    "process": [
      ("Brief y medidas", "Confirmamos qué pieza necesita, medidas del espacio o del vehículo, cantidad, fecha y dónde se va a instalar o usar."),
      ("Diseño del arte", "Preparamos el arte con su logo, colores y datos de contacto. Le enviamos una prueba para aprobar antes de producir."),
      ("Material y producción", "Elegimos el material según interior, exterior, duración y presupuesto. Producimos tarjetas, banners, letreros, rotulación o bordados."),
      ("Revisión de calidad", "Revisamos color, corte, ortografía y datos de contacto. Un error en el teléfono o en el nombre del pueblo sale caro una vez impreso."),
      ("Entrega e instalación", "Coordinamos la entrega y, cuando aplica, la instalación o la colocación de magnéticos y rotulación en el vehículo."),
      ("Piezas de seguimiento", "Si más adelante necesita reponer tarjetas, un banner nuevo o rotular otra unidad, partimos del mismo arte aprobado."),
    ],
    "deliverables": [
      "Diseño del arte alineado con su marca",
      "Prueba digital para aprobar antes de producir",
      "Rotulación de vehículos y magnéticos para autos",
      "Letreros para negocios, canvas y toldos",
      "Banners, mesh, yard signs y posters",
      "Tarjetas de presentación, postales, volantes y brochures",
      "Bordados en camisas, gorras y uniformes",
      "Recomendación de material según uso y clima",
    ],
    "industries": [
      "Locales comerciales y oficinas",
      "Contratistas y oficios con vehículos de trabajo",
      "Restaurantes y food trucks",
      "Eventos, ferias y actividades",
      "Bienes raíces y proyectos de construcción",
      "Talleres y servicios a domicilio",
      "Equipos deportivos y uniformes",
      "Negocios que abren o renuevan su fachada",
    ],
    "related": 'La rotulación funciona mejor cuando el cliente puede confirmar el negocio en línea: vea <a href="/diseno-de-paginas-web/">diseño de páginas web</a>. Si quiere mostrar las piezas y el local en redes, conozca el <a href="/manejo-de-redes-sociales/">manejo de redes sociales</a>. Vea trabajos publicados en el <a href="/portafolio/">portafolio</a>.',
    "includes": ["Rotulación de vehículos y magnéticos para autos", "Letreros para negocios, canvas y toldos", "Banners, mesh, yard signs y posters", "Tarjetas de presentación, postales, volantes y brochures", "Diseño gráfico y logos", "Bordados en camisas, gorras y uniformes"],
    "why": [("Diseño incluido", "Nuestro equipo diseña cada pieza para que su marca se vea consistente."), ("Un solo proveedor", "Impresos, letreros, página web y redes con el mismo equipo."), ("Experiencia", "Más de dos décadas produciendo impresos y rótulos para negocios.")],
    "faq": [
      ("¿Hacen rotulación de vehículos en Puerto Rico?", "Sí. Diseñamos y producimos rotulación y magnéticos para autos, guaguas y flotas comerciales."),
      ("¿Pueden diseñar el arte si no tengo logo?", "Sí. Diseñamos su logo y el arte de cada pieza antes de producirla."),
      ("¿Qué tipos de letreros hacen?", "Letreros para negocios, banners, mesh, yard signs, posters, canvas y toldos, según el lugar y el uso."),
      ("¿Cómo pido una cotización?", "Llámenos al 787-448-9030 o escríbanos con las medidas y la cantidad que necesita, y le enviamos un estimado."),
      ("¿Qué información debo enviar para cotizar?", "El tipo de pieza, medidas, cantidad, si es interior o exterior, la fecha en que la necesita y, si puede, una foto del espacio o del vehículo."),
      ("¿Pueden igualar los colores de mi marca?", "Sí. Trabajamos con los colores de su logo y le mostramos una prueba. En impresión puede haber una variación leve según el material; se la explicamos antes de producir."),
      ("¿Hacen piezas para un solo evento?", "Sí. Banners, posters y yard signs sirven para actividades de corta duración. Si la pieza va a quedarse meses a la intemperie, recomendamos un material más resistente."),
      ("¿También hacen uniformes bordados?", "Sí. Bordamos camisas, gorras y uniformes con su logotipo, útil para equipos de trabajo, restaurantes y negocios que atienden al público."),
    ],
  },
  {
    "slug": "manejo-de-redes-sociales", "short": "Manejo de redes sociales",
    "title": "Manejo de Redes Sociales en Puerto Rico | OjO Marketing Group",
    "desc": "Manejo de redes sociales para negocios en Puerto Rico: estrategia, contenido, diseño, video y anuncios en Facebook, Instagram y más. Llame al 787-448-9030.",
    "h1": "Manejo de redes sociales en Puerto Rico",
    "lead": "Contenido constante y fiel a su marca en Facebook, Instagram y las redes donde están sus clientes, para que su negocio se mantenga presente.",
    "body": [
      "Publicar de vez en cuando no basta. Planificamos, diseñamos y publicamos contenido para su negocio con un calendario claro, en el tono de su marca y con el español que conecta con su público en Puerto Rico. Las redes no reemplazan una página web ni el SEO, pero sí son el lugar donde mucha gente confirma horarios, ve el trabajo reciente y decide si escribe o llama.",
      "Combinamos el contenido orgánico con anuncios bien dirigidos y medimos qué funciona, para que cada mes sus redes trabajen mejor. Un post bonito que no dice el pueblo, el servicio o cómo contactarlo se queda en likes. Preferimos piezas que muestren el negocio real: el plato, el antes y después, el equipo, la oferta vigente y un llamado claro.",
      "En la isla, Facebook e Instagram siguen siendo el día a día de muchos comercios, restaurantes y profesionales. LinkedIn, TikTok o YouTube entran cuando el tipo de negocio lo justifica, no porque haya que estar en todas partes. También cuidamos el idioma: hay marcas que deben hablar en español, otras en inglés, y otras en ambos sin sonar traducidas.",
      "Usamos herramientas de AI para acelerar borradores, variaciones y recortes, y luego un humano revisa el tono, los datos y lo que no se debe publicar. La AI no sustituye conocer su negocio. Si un comentario pide precio, cita o una queja, el proceso de respuesta tiene que estar claro: qué contestamos nosotros y qué le pasamos a usted.",
    ],
    "process": [
      ("Diagnóstico de sus redes", "Revisamos perfiles, frecuencia, tono, fotos y qué preguntan sus clientes. Definimos metas realistas: mensajes, llamadas, visitas o reservas."),
      ("Estrategia y calendario", "Armamos un calendario mensual con temas, formatos y fechas importantes para su negocio en Puerto Rico."),
      ("Producción de contenido", "Diseñamos publicaciones, reels y videos cortos. Pedimos fotos o videos reales cuando hacen falta; no inventamos testimonios ni resultados."),
      ("Publicación y comunidad", "Publicamos según el calendario. Si el plan incluye comunidad, respondemos comentarios y mensajes frecuentes o se los escalamos."),
      ("Anuncios, si aplican", "Si hay presupuesto de pauta, armamos campañas con un objetivo concreto. La inversión de anuncios se paga a la plataforma; nosotros manejamos la campaña."),
      ("Reporte y ajuste", "Cada mes revisamos qué piezas generaron conversación o clics, y ajustamos temas, horarios y formatos."),
    ],
    "deliverables": [
      "Estrategia y calendario de contenido mensual",
      "Diseño de publicaciones, reels y videos cortos",
      "Redacción en español, inglés o ambos",
      "Guía breve de tono y respuestas frecuentes",
      "Anuncios en redes con presupuesto controlado, si los contrata",
      "Respuesta a comentarios y mensajes, cuando se incluye",
      "Reporte mensual de resultados",
      "Coordinación con su página web, SEO e impresos",
    ],
    "industries": [
      "Restaurantes, cafés y panaderías",
      "Salones, barberías y estudios",
      "Clínicas y profesionales",
      "Tiendas y marcas locales",
      "Contratistas que muestran trabajos",
      "Eventos y hospitalidad",
      "Bienes raíces",
      "Negocios familiares que atienden por mensaje",
    ],
    "related": 'Las redes convierten mejor cuando el perfil enlaza a un sitio claro: vea <a href="/diseno-de-paginas-web/">diseño de páginas web</a>. El contenido también puede apoyar búsquedas locales; conozca el <a href="/seo-puerto-rico/">SEO en Puerto Rico</a>. Para automatizar respuestas repetidas, vea <a href="/inteligencia-artificial/">inteligencia artificial y automatización</a>. Ejemplos de trabajo en el <a href="/portafolio/">portafolio</a>.',
    "includes": ["Estrategia y calendario de contenido mensual", "Diseño de publicaciones, reels y videos cortos", "Redacción en español e inglés", "Anuncios en redes sociales con presupuesto controlado", "Respuesta a comentarios y mensajes (opcional)", "Reporte mensual de resultados"],
    "why": [("Marca consistente", "El mismo equipo que hace su página e impresos maneja sus redes."), ("Producción de video", "Reels y videos promocionales hechos por nuestro equipo."), ("AI que ahorra tiempo", "Usamos herramientas de inteligencia artificial para producir más, sin perder su voz.")],
    "faq": [
      ("¿En qué redes sociales trabajan?", "Principalmente Facebook e Instagram, y también LinkedIn, TikTok y YouTube según su tipo de negocio."),
      ("¿Cuántas publicaciones incluye el manejo?", "Depende del plan. Definimos la frecuencia según sus metas y presupuesto."),
      ("¿El presupuesto de anuncios está incluido?", "No. La inversión en anuncios se paga directamente a cada plataforma; nosotros manejamos las campañas."),
      ("¿Pueden crear el contenido en inglés?", "Sí. Somos bilingües y podemos publicar en español, inglés o ambos."),
      ("¿Tengo que enviar fotos todos los meses?", "Ayuda mucho tener fotos o videos reales del negocio. Si no hay material nuevo, lo planificamos: sesión corta, piezas gráficas o reels con lo que ya existe."),
      ("¿Ustedes contestan los mensajes de clientes?", "Se puede incluir. Definimos qué respuestas son de rutina y cuáles le pasamos a usted, sobre todo precios, citas o quejas."),
      ("¿Las redes sustituyen mi página web?", "No. Las redes generan atención; la página confirma servicios, ubicación y formas de contacto, y es la base del SEO."),
      ("¿Cómo miden si el manejo está funcionando?", "Miramos alcance útil, mensajes, clics al sitio o a WhatsApp, y la calidad de las conversaciones. No nos quedamos solo en likes."),
    ],
  },
  {
    "slug": "google-workspace", "short": "Correo de Google Workspace",
    "title": "Google Workspace en Puerto Rico: Revendedor Autorizado | OjO Marketing Group",
    "desc": "Correo profesional con Google Workspace en Puerto Rico. Revendedor autorizado: configuración, migración de correo y soporte local en español. 787-448-9030.",
    "h1": "Google Workspace en Puerto Rico: correo profesional",
    "lead": "Correo profesional en su propio dominio (usted@sunegocio.com) con Gmail, Drive, Meet y Calendar. Somos revendedor autorizado de Google Workspace.",
    "body": [
      "Un correo con su dominio da confianza desde el primer mensaje. Como revendedores autorizados de Google Workspace, configuramos todo por usted: dominio, cuentas, registros DNS y la app de Gmail en sus celulares. Un cliente en San Juan o en Ponce nota la diferencia entre escribir a un Gmail personal y escribir a info@sunegocio.com, sobre todo si está pidiendo una cotización o enviando documentos.",
      "Si ya tiene correo en otro proveedor, le ayudamos a migrar sus mensajes y contactos sin perder información, y le damos soporte local en español cuando lo necesite. La migración no es solo copiar bandejas: hay que cuidar alias, grupos, firmas, calendarios compartidos y los registros MX, SPF y DKIM para que el correo nuevo llegue y no caiga en spam.",
      "Google Workspace también es Drive, Meet, Calendar y Docs. Para un equipo pequeño en Puerto Rico eso significa dejar de mandar archivos por WhatsApp sin control, compartir una carpeta de cotizaciones y agendar una videollamada con el mismo usuario del correo. Le recomendamos el plan según el número de usuarios y el almacenamiento que de verdad usa, no el plan más caro.",
      "El correo profesional se conecta con el resto de su presencia digital. El dominio del sitio, el correo y a veces los formularios de la página tienen que apuntar al mismo lugar. Si su página todavía usa un correo genérico o un formulario que nadie revisa, lo vemos junto con el sitio. El soporte lo damos en español, por teléfono o videollamada, con alguien que puede entrar a la configuración y resolverlo.",
    ],
    "process": [
      ("Revisión de dominio y correo actual", "Confirmamos quién administra el dominio, dónde está el correo hoy y cuántas cuentas necesita su equipo."),
      ("Elección del plan", "Le recomendamos el plan de Google Workspace según usuarios, almacenamiento y funciones. Sin venderle de más."),
      ("Configuración de DNS", "Creamos o ajustamos MX, SPF, DKIM y los registros que Google pide, para que el correo salga y llegue bien."),
      ("Cuentas y dispositivos", "Creamos usuarios, alias y grupos. Configuramos Gmail en celulares y computadoras del equipo."),
      ("Migración", "Si viene de otro proveedor, migramos mensajes y contactos. Verificamos que no falten carpetas importantes."),
      ("Entrega y soporte", "Le dejamos las cuentas funcionando, una explicación corta de uso y un canal de soporte en español."),
    ],
    "deliverables": [
      "Cuentas de correo con su propio dominio",
      "Configuración de dominio y registros DNS (MX, SPF, DKIM)",
      "Migración de correo y contactos desde otro proveedor",
      "Gmail, Drive, Meet, Calendar y Docs para su equipo",
      "Alias, grupos y firmas, según lo necesite",
      "Configuración en celulares y computadoras",
      "Recomendación de plan según usuarios reales",
      "Soporte en español después de la puesta en marcha",
    ],
    "industries": [
      "Oficinas y servicios profesionales",
      "Clínicas y consultorios",
      "Constructoras y contratistas",
      "Comercios con varios empleados",
      "Bienes raíces",
      "Escuelas, academias y organizaciones",
      "Negocios que envían cotizaciones y facturas",
      "Equipos que trabajan en varios pueblos",
    ],
    "related": 'El correo con su dominio rinde más junto a un sitio propio: vea <a href="/diseno-de-paginas-web/">diseño de páginas web</a>. Si quiere automatizar avisos o seguimiento desde el correo, conozca <a href="/inteligencia-artificial/">inteligencia artificial y automatización</a>. Vea el <a href="/portafolio/">portafolio</a> de sitios publicados.',
    "includes": ["Cuentas de correo con su propio dominio", "Configuración de dominio y registros DNS (MX, SPF, DKIM)", "Migración de correo desde otro proveedor", "Gmail, Drive, Meet, Calendar y Docs para su equipo", "Configuración en celulares y computadoras", "Soporte en español"],
    "why": [("Revendedor autorizado", "Trabajamos directamente con Google Workspace."), ("Soporte local", "Le atendemos en español, por teléfono o videollamada."), ("Dominio y página web", "También manejamos su dominio y su página web.")],
    "faq": [
      ("¿Qué incluye Google Workspace?", "Correo Gmail con su dominio, almacenamiento en Drive, videollamadas con Meet, Calendar, Docs, Sheets y más, según el plan."),
      ("¿Puedo mantener mi dominio actual?", "Sí. Configuramos Google Workspace con el dominio que ya tiene."),
      ("¿Se pierden mis correos al cambiar?", "No. Migramos sus mensajes y contactos desde su proveedor actual."),
      ("¿Cuánto cuesta Google Workspace?", "El precio depende del plan y del número de usuarios. Llámenos y le recomendamos el plan adecuado."),
      ("¿Qué pasa si el dominio lo maneja otra persona?", "Necesitamos acceso a los DNS o que esa persona aplique los registros que le indiquemos. Le decimos exactamente qué hay que cambiar."),
      ("¿Puedo usar Google Workspace en el celular?", "Sí. Configuramos Gmail y Calendar en los teléfonos del equipo para que el correo del negocio no dependa de una sola computadora."),
      ("¿El correo nuevo puede caer en spam al principio?", "Por eso configuramos SPF, DKIM y, cuando aplica, DMARC. También evitamos cambios bruscos de DNS mientras migramos."),
      ("¿Ustedes dan soporte después?", "Sí. Como revendedor autorizado, le atendemos en español si hay un problema de acceso, de DNS o de configuración."),
    ],
  },
  {
    "slug": "inteligencia-artificial", "short": "Inteligencia artificial y automatización",
    "title": "Inteligencia Artificial y Automatización para Negocios en Puerto Rico | OjO",
    "desc": "Inteligencia artificial y automatización para negocios en Puerto Rico: agentes de AI, automatización de procesos, CRM y email. Le ayudamos a ahorrar tiempo. 787-448-9030.",
    "h1": "Inteligencia artificial y automatización para negocios en Puerto Rico",
    "lead": "Le ayudamos a usar AI y automatización para reducir el trabajo repetitivo, ahorrar tiempo y crecer, con soluciones que su equipo puede usar desde el primer día.",
    "body": [
      "La inteligencia artificial ya no es solo para grandes empresas. Identificamos en qué partes de su negocio la AI realmente vale la pena (atención al cliente, seguimiento de prospectos, contenido, reportes) y lo construimos. En un negocio en Puerto Rico, el cuello de botella suele ser el tiempo: mensajes de WhatsApp, cotizaciones, citas y correos que se acumulan mientras usted atiende al público.",
      "Trabajamos con las principales herramientas de AI, como ChatGPT, Claude, Gemini, Grok y Copilot, y las conectamos con su correo, su CRM y su página web. Un agente útil no es un chat de demostración: tiene que conocer sus servicios, sus pueblos de servicio, sus horarios y cuándo debe pasar la conversación a una persona.",
      "Empezamos por un proceso concreto, no por \"poner AI en todo\". Por ejemplo: clasificar formularios de la página, preparar un borrador de respuesta, recordar un seguimiento o armar un resumen semanal de leads. Si el proceso todavía es manual y desordenado, primero lo ordenamos. Automatizar un caos solo produce un caos más rápido.",
      "También hablamos claro de límites. La AI puede equivocarse, inventar un dato o contestar de más. Por eso definimos qué puede decir, qué no puede prometer y cuándo un humano tiene que revisar. Capacitamos a su equipo para usarla en el día a día, en español o en inglés, y dejamos documentado cómo se manejan los datos de sus clientes.",
    ],
    "process": [
      ("Mapa del trabajo repetitivo", "Listamos las tareas que se repiten cada semana: mensajes, citas, cotizaciones, reportes, contenido. Elegimos una o dos donde el ahorro sea real."),
      ("Datos y herramientas actuales", "Revisamos correo, CRM, formularios, hojas de cálculo y la página web. Vemos qué se puede conectar sin cambiar todo el sistema."),
      ("Diseño del flujo", "Definimos el disparador, los pasos, las excepciones y el momento en que una persona toma el control."),
      ("Construcción y pruebas", "Configuramos el agente o el workflow, lo probamos con casos reales de su negocio y corregimos respuestas flojas o riesgosas."),
      ("Capacitación", "Le enseñamos a su equipo a usarlo, a revisar resultados y a pedir un cambio cuando el negocio cambie."),
      ("Soporte y mejora", "Después del arranque ajustamos prompts, conexiones y reportes según lo que de verdad ocurre en la operación."),
    ],
    "deliverables": [
      "Diagnóstico de procesos donde la AI sí ahorra tiempo",
      "Agentes de AI que contestan, organizan y dan seguimiento",
      "Automatización de workflows repetitivos",
      "Conexión con correo, CRM, formularios o la página web",
      "Automatización de email marketing, cuando aplica",
      "Reglas de revisión humana y manejo de datos",
      "Capacitación para su equipo",
      "Soporte y mejoras continuas",
    ],
    "industries": [
      "Oficinas que reciben muchas consultas",
      "Clínicas y citas",
      "Bienes raíces y seguimiento de leads",
      "Comercios que venden por mensaje",
      "Contratistas que cotizan a diario",
      "Equipos de mercadeo pequeños",
      "Negocios bilingües",
      "Empresas que ya usan Google Workspace",
    ],
    "related": 'La automatización se apoya en un correo y un sitio ordenados: vea <a href="/google-workspace/">Google Workspace</a> y <a href="/diseno-de-paginas-web/">diseño de páginas web</a>. Si el contenido de redes se come el tiempo del equipo, conozca el <a href="/manejo-de-redes-sociales/">manejo de redes sociales</a>. Vea el <a href="/portafolio/">portafolio</a>.',
    "includes": ["Agentes de AI que contestan, organizan y dan seguimiento", "Automatización de procesos repetitivos (workflows)", "Automatización de CRM y email marketing", "Mercadeo con AI: contenido, imágenes y anuncios", "Capacitación para su equipo", "Soporte y mejoras continuas"],
    "why": [("Práctico, no teórico", "Solo automatizamos donde ahorra tiempo o dinero de verdad."), ("Bilingüe", "Agentes y contenido en español e inglés para su clientela."), ("Mercadeo + tecnología", "Unimos la AI con su página, sus redes y su correo.")],
    "faq": [
      ("¿Qué puede automatizar un negocio pequeño con AI?", "Respuestas a preguntas frecuentes, seguimiento de prospectos, citas, correos, reportes y creación de contenido, entre otros."),
      ("¿Necesito saber de tecnología?", "No. Nosotros lo configuramos y le enseñamos a su equipo a usarlo."),
      ("¿La AI puede contestar en español?", "Sí. Configuramos agentes que atienden en español, inglés o ambos."),
      ("¿Mis datos están seguros?", "Elegimos herramientas y configuraciones adecuadas para proteger la información de su negocio y le explicamos cómo se usan sus datos."),
      ("¿La AI va a reemplazar a mi equipo?", "No es el objetivo. La usamos para quitar trabajo repetitivo y dejar que su equipo atienda lo que requiere criterio, trato humano o una decisión."),
      ("¿Qué pasa si la AI se equivoca?", "Definimos límites, respuestas permitidas y cuándo escalar a una persona. Revisamos las conversaciones al inicio y ajustamos."),
      ("¿Necesito un CRM para empezar?", "No siempre. A veces basta con el correo, un formulario y una hoja de cálculo. Si ya tiene un CRM, lo conectamos."),
      ("¿Cuánto tiempo toma implementar un primer flujo?", "Un flujo acotado puede quedar listo en pocas semanas, según los accesos, los datos y las pruebas. Le damos un alcance claro antes de empezar."),
    ],
  },
]

FONT_PRELOADS = """  <link rel="preload" href="/assets/fonts/nunito-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/bangers-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/permanent-marker-latin.woff2" as="font" type="font/woff2" crossorigin>"""

EXTRA_CSS = """
    .svc-logo { display: inline-block; margin-bottom: 1.2rem; }
    .svc-logo img { width: 150px; height: auto; filter: drop-shadow(0 0 18px rgba(91,94,222,0.6)); }
    .crumbs { font-size: 0.85rem; font-weight: 700; color: rgba(255,255,255,0.65); margin-bottom: 0.9rem; }
    .crumbs a { color: var(--cyan); text-decoration: none; }
    .crumbs a:hover { text-decoration: underline; }
    .svc-h1 { max-width: none; }
    .svc-lead { font-size: 1.15rem; font-weight: 700; line-height: 1.55; color: rgba(255,255,255,0.88); max-width: none; }
    .svc-body p, .svc-body li { font-size: 1.05rem; font-weight: 700; line-height: 1.65; color: rgba(255,255,255,0.85); max-width: none; }
    .svc-body p { margin-bottom: 1rem; }
    .svc-body a, .svc-related a, .svc-portfolio a { color: var(--cyan); font-weight: 900; text-decoration: underline; text-underline-offset: 0.15em; }
    .svc-body a:hover, .svc-related a:hover, .svc-portfolio a:hover { color: var(--yellow); }
    .svc-cta { display: flex; flex-wrap: wrap; gap: 0.9rem 1.2rem; align-items: center; margin-top: 1.5rem; }
    .lang-toggle a { font-weight: 900; font-size: 0.75rem; letter-spacing: 0.08em; background: var(--panel); color: var(--white); padding: 0.4rem 0.7rem; text-decoration: none; border: 0; }
    .lang-toggle .on { font-weight: 900; font-size: 0.75rem; letter-spacing: 0.08em; background: var(--yellow); color: var(--ink); padding: 0.4rem 0.7rem; }
    .card-link { text-decoration: none; }
    .card-link:hover, .card-link:focus-visible { color: var(--yellow); text-decoration: underline; }
    .svc-steps { list-style: none; display: grid; gap: 1rem; counter-reset: step; }
    .svc-steps li { background: var(--panel); border: 4px solid var(--ink); border-radius: 14px; padding: 1.15rem 1.2rem 1.2rem; box-shadow: 5px 5px 0 var(--ink); }
    .svc-steps h3 { font-size: 1.12rem; font-weight: 900; margin-bottom: 0.4rem; }
    .svc-steps p { margin: 0; color: rgba(255,255,255,0.8); font-weight: 700; line-height: 1.55; }
    .svc-industries { list-style: none; display: grid; gap: 0.7rem; grid-template-columns: 1fr; }
    .svc-industries li { background: var(--panel); border: 3px solid var(--ink); border-radius: 10px; padding: 0.75rem 0.9rem; font-weight: 800; }
    .svc-related, .svc-portfolio { margin-top: 1.4rem; }
    .svc-portfolio a { font-size: 1.05rem; }
    .svc-body .feature-list { margin-top: 0.4rem; }
    .svc-body .feature-list li { color: var(--ink); }
    @media (min-width: 640px) {
      .svc-industries { grid-template-columns: repeat(2, 1fr); }
    }
"""

e = html.escape
ALLOWED_A = re.compile(r'<a href="(/[a-z0-9\-/]+/)">([^<]+)</a>')


def rich(text):
    parts = []
    last = 0
    for m in ALLOWED_A.finditer(text):
        parts.append(e(text[last:m.start()]))
        parts.append(f'<a href="{m.group(1)}">{e(m.group(2))}</a>')
        last = m.end()
    parts.append(e(text[last:]))
    return "".join(parts)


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
{FONT_PRELOADS}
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
    steps = "\n".join(
        f'          <li><h3>{n}. {e(t)}</h3><p>{e(d)}</p></li>'
        for n, (t, d) in enumerate(svc["process"], 1)
    )
    delivers = "\n".join(f"            <li>{e(i)}</li>" for i in svc["deliverables"])
    industries = "\n".join(f"          <li>{e(i)}</li>" for i in svc["industries"])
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
        <p class="svc-related">{rich(svc['related'])}</p>
        <p class="svc-portfolio"><a href="/portafolio/">Ver portafolio</a></p>
      </div>
    </section>

    <section aria-labelledby="proceso-h">
      <div class="wrap">
        <p class="eyebrow">Cómo trabajamos</p>
        <h2 class="section-title" id="proceso-h">El proceso, paso a paso</h2>
        <ol class="svc-steps">
{steps}
        </ol>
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

    <section aria-labelledby="entrega-h">
      <div class="wrap svc-body">
        <p class="eyebrow">Entregables</p>
        <h2 class="section-title" id="entrega-h">Lo que recibe su negocio</h2>
        <ul class="feature-list">
{delivers}
        </ul>
      </div>
    </section>

    <section aria-labelledby="industrias-h">
      <div class="wrap">
        <p class="eyebrow">Puerto Rico</p>
        <h2 class="section-title" id="industrias-h">Industrias que atendemos</h2>
        <p class="svc-lead" style="margin-bottom:1.2rem">Trabajamos con negocios en San Juan, Bayamón, Guaynabo, Carolina, Caguas, Ponce, Mayagüez y el resto de la isla. Estas son algunas de las industrias con las que más hablamos:</p>
        <ul class="svc-industries">
{industries}
        </ul>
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
        <p class="svc-portfolio"><a href="/portafolio/">Ver portafolio</a></p>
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
    urls = [("/", LASTMOD), ("/en/", LASTMOD)] + [(f"/{x['slug']}/", LASTMOD) for x in SERVICES] + [("/portafolio/", PORTFOLIO_LASTMOD), ("/en/portfolio/", PORTFOLIO_LASTMOD)]
    alt = ('\n    <xhtml:link rel="alternate" hreflang="es" href="https://ojomg.com/"/>'
           '\n    <xhtml:link rel="alternate" hreflang="en" href="https://ojomg.com/en/"/>'
           '\n    <xhtml:link rel="alternate" hreflang="x-default" href="https://ojomg.com/"/>')
    items = []
    for u, lastmod in urls:
        extra = alt if u in ("/", "/en/") else ""
        if u in ("/portafolio/", "/en/portfolio/"):
            extra = alt.replace('href="https://ojomg.com/"', 'href="https://ojomg.com/portafolio/"').replace('href="https://ojomg.com/en/"', 'href="https://ojomg.com/en/portfolio/"')
        items.append(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{lastmod}</lastmod>{extra}\n  </url>")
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
