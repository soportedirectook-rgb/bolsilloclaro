# -*- coding: utf-8 -*-
import os
from plantilla import pagina, URL_BASE, ACTUALIZADO
import calculadoras, guias

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "WebBolsillo")

def escribir(ruta, html):
    p = os.path.join(RAIZ, ruta.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(html)

paginas = []  # rutas para sitemap

def add(ruta, html):
    escribir(ruta, html)
    if not ruta.endswith("404.html"):
        paginas.append(ruta.replace("index.html", ""))

# Calculadoras
add("/calculadoras/aguinaldo.html", calculadoras.aguinaldo())
add("/calculadoras/sueldo-neto.html", calculadoras.sueldo())
add("/calculadoras/ahorro.html", calculadoras.ahorro())
add("/calculadoras/regla-70-20-10.html", calculadoras.regla_70_20_10())
add("/calculadoras/salir-de-deudas.html", calculadoras.plan_deudas())
add("/calculadoras/pago-minimo.html", calculadoras.pago_minimo())

# Guías
for slug, html in guias.todas():
    add(f"/guias/{slug}", html)

tarjetas_guias = "".join(
    f'<a class="tarjeta" href="/guias/{s}"><span class="etiqueta">{e}</span><h3>{t}</h3><p>{i}</p></a>'
    for s, e, t, i in guias.GUIAS)

add("/guias/index.html", pagina("Guías de finanzas personales para México",
    "Guías claras sobre aguinaldo, nómina, ahorro, SOFIPOs e inversión en México, actualizadas a 2026.",
    "/guias/", f"""<section class="bloque"><div class="contenedor">
<h1 class="titulo-seccion">Guías</h1><p class="sub">Explicaciones claras sobre tu dinero, con datos vigentes en 2026.</p>
<div class="rejilla">{tarjetas_guias}</div></div></section>""", activo="guias"))

# Inicio
inicio = f"""<section class="portada"><div class="contenedor">
  <h1>Tus cuentas de dinero, claras y sin letras chiquitas</h1>
  <p>Calculadoras gratuitas y guías de finanzas personales para México: aguinaldo, sueldo neto, ahorro e impuestos, actualizadas a 2026.</p>
  <a class="boton" href="/#herramientas">Herramientas de salud financiera</a>
  <a class="boton secundario" href="/app/">Usa la app gratis</a>
</div></section>

<section class="bloque" id="app" ><div class="contenedor">
  <div class="app-promo">
    <div class="app-texto">
      <span class="etiqueta">App gratuita</span>
      <h2 class="titulo-seccion">Bolsillo Claro: la app para cuidar tu salud financiera</h2>
      <p>Te recomendamos usarla para saber, cada quincena o cada mes, si tu dinero te alcanza antes de gastarlo. <strong>Es 100&nbsp;% gratis</strong>, no pide cuenta ni tarjeta, y tus datos se quedan en tu teléfono.</p>
      <p class="app-deuda"><strong>¿Tienes deudas?</strong> Su objetivo es ayudarte a cerrarlas: te dice cuánto puedes abonar, a cuál conviene pagarle primero y cuánto te falta para quedar en cero.</p>
      <ul class="app-lista"><li>Cuánto te sobra o te falta en tu periodo</li><li>Avisos de cada pago y depósito</li><li>Apartados para los pagos grandes y plan para salir de deudas</li></ul>
      <a class="boton" href="/app/">Usar la app gratis</a>
      <a class="boton secundario" href="/guia-app.html">Ver guía de uso</a>
      <span class="app-pronto">Android: muy pronto en Google Play</span>
    </div>
    <div class="app-capturas"><img src="/media/app/guia/03-inicio.webp" width="216" height="432" alt="Pantalla de inicio de la app Bolsillo Claro" loading="lazy"><img src="/media/app/guia/08-deudas.webp" width="216" height="432" alt="Pantalla de deudas de la app" loading="lazy"></div>
  </div>
</div></section>

<section class="bloque" id="herramientas"><div class="contenedor">
  <h2 class="titulo-seccion">Herramientas y calculadoras</h2>
  <p class="sub">Haz la cuenta en segundos. No pedimos registro ni guardamos lo que escribes.</p>
  <div class="rejilla">
    <a class="tarjeta" href="/calculadoras/regla-70-20-10.html"><span class="etiqueta">Meta</span><h3>Regla 70-20-10</h3><p>Escribe tu ingreso y tus gastos: te decimos cómo llegar a tu meta.</p></a>
    <a class="tarjeta" href="/calculadoras/salir-de-deudas.html"><span class="etiqueta">Deudas</span><h3>Plan para salir de deudas</h3><p>A cuál abonar primero y en cuánto tiempo quedas en cero.</p></a>
    <a class="tarjeta" href="/calculadoras/pago-minimo.html"><span class="etiqueta">Tarjeta</span><h3>Pago mínimo</h3><p>Cuánto te cuesta en realidad y cuánto ahorras pagando más.</p></a>
    <a class="tarjeta" href="/calculadoras/aguinaldo.html"><span class="etiqueta">Temporada</span><h3>Aguinaldo 2026 con ISR</h3><p>Monto bruto, parte exenta y retención con los dos métodos legales.</p></a>
    <a class="tarjeta" href="/calculadoras/sueldo-neto.html"><span class="etiqueta">Nómina</span><h3>Sueldo neto 2026</h3><p>Cuánto te llega después de ISR, subsidio e IMSS.</p></a>
    <a class="tarjeta" href="/calculadoras/ahorro.html"><span class="etiqueta">Ahorro</span><h3>Ahorro e interés compuesto</h3><p>Cuánto crece tu dinero con aportaciones mensuales.</p></a>
  </div>
</div></section>


<div class="contenedor"><div class="anuncio"></div></div>

<section class="bloque" style="padding-top:8px"><div class="contenedor">
  <h2 class="titulo-seccion">Guías recientes</h2>
  <p class="sub">Lo que necesitas saber, explicado por gente que trabaja con nóminas y finanzas todos los días.</p>
  <div class="rejilla">{tarjetas_guias}</div>
</div></section>"""
ld = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Bolsillo Claro","url":"%s/","inLanguage":"es-MX","publisher":{"@type":"Organization","name":"Bolsillo Claro","sameAs":["https://www.facebook.com/profile.php?id=61597091157291","https://www.instagram.com/bolsillo_claro","https://www.tiktok.com/@bolsillo.claro7","https://www.youtube.com/@Bolsillo_Claro"]}}</script>""" % URL_BASE
add("/index.html", pagina("Bolsillo Claro: calculadoras y guías de finanzas personales para México",
    "Calculadoras gratuitas de aguinaldo, sueldo neto y ahorro, y guías de finanzas personales para México actualizadas a 2026.",
    "/", inicio, activo="inicio", extra_head=ld))

# Guía de la app
from guia_app_datos import PASOS, CONSEJOS, PREGUNTAS
def _pasos_html():
    out = []
    for i, (img, tit, txt, plus) in enumerate(PASOS, 1):
        etq = ' <span class="etiqueta">Plus</span>' if plus else ""
        out.append(f'<li class="paso"><img src="/media/app/guia/{img}.webp" width="216" height="468" alt="{tit}" loading="lazy"><div><h2>{i}. {tit}{etq}</h2><p>{txt}</p></div></li>')
    return "".join(out)
_cons = "".join(f"<li>{c}</li>" for c in CONSEJOS)
_faq = "".join(f"<h3>{q}</h3><p>{r}</p>" for q, r in PREGUNTAS)
add("/guia-app.html", pagina("Guía de uso de la app Bolsillo Claro",
    "Guía completa de la app gratuita Bolsillo Claro: perfiles, ingresos, gastos, deudas, apartados, escaneo de tickets, historial con proyección a 12 meses y respaldo en la nube.",
    "/guia-app.html", f"""<div class="articulo guia-app">
<h1>Guía de uso de la app Bolsillo Claro</h1>
<p>Bolsillo Claro es una app para que sepas, antes de gastar, si tu dinero te alcanza. Si tienes deudas, está pensada para ayudarte a cerrarlas. No necesitas cuenta: tus datos se guardan en tu teléfono. Esta guía recorre todo lo que puedes hacer, paso a paso. Lo marcado con <span class="etiqueta">Plus</span> es de la versión Plus.</p>
<p><a class="boton" href="/guia-bolsillo-claro.pdf" download>Descargar la guía en PDF</a> <a class="boton secundario" href="/app/">Usar la app gratis</a></p>
<ol class="pasos">{_pasos_html()}</ol>
<h2>Consejos para sacarle provecho</h2>
<ul>{_cons}</ul>
<h2>Preguntas frecuentes</h2>
{_faq}
<p><a class="boton" href="/guia-bolsillo-claro.pdf" download>Descargar la guía en PDF</a> <a class="boton secundario" href="/app/">Usar la app gratis</a></p>
</div>"""))

# Acerca de
add("/acerca.html", pagina("Acerca de Bolsillo Claro",
    "Quiénes hacemos Bolsillo Claro, cómo elaboramos los contenidos y cómo nos financiamos.",
    "/acerca.html", f"""<div class="articulo">
<h1>Acerca de Bolsillo Claro</h1>
<p>Bolsillo Claro nació de una pregunta que escuchamos cada diciembre: “¿por qué me llegó menos aguinaldo del que pensaba?”. Detrás de esa duda hay tablas de ISR, UMAs, subsidios y cuotas que casi nadie explica en lenguaje normal.</p>
<h2>Quién está detrás</h2>
<p>El sitio lo dirige un profesional de finanzas con experiencia práctica en nómina, contabilidad, cálculo de cuotas del IMSS, planeación financiera y operación de entidades de ahorro y crédito popular en México. Esa experiencia diaria es la base de las calculadoras y guías que publicamos.</p>
<h2>Cómo hacemos los contenidos</h2>
<ul>
<li>Los cálculos usan parámetros oficiales: tarifas del Anexo 8 de la Resolución Miscelánea Fiscal, UMA publicada por el INEGI, Ley Federal del Trabajo y Ley del ISR.</li>
<li>Usamos herramientas de inteligencia artificial para apoyar la investigación y la redacción, y cada texto y cada fórmula se revisa y valida antes de publicarse.</li>
<li>Actualizamos las cifras cuando cambian (normalmente en enero y febrero de cada año) e indicamos la fecha de actualización en cada página.</li>
</ul>
<h2>Cómo nos financiamos</h2>
<p>Bolsillo Claro es gratuito. Para sostenerlo podemos mostrar anuncios de Google AdSense. Los anuncios no influyen en nuestros contenidos ni en nuestras recomendaciones, y no recomendamos instituciones financieras específicas a cambio de pago.</p>
<h2>Independencia</h2>
<p>Quien escribe trabaja en el sector de ahorro y crédito popular. Por eso no promovemos ninguna institución en particular: explicamos cómo evaluarlas para que tú decidas.</p>
<p>¿Encontraste un error o tienes una sugerencia? <a href="/contacto.html">Escríbenos</a>.</p>
</div>"""))

# Contacto (Netlify Forms)
add("/contacto.html", pagina("Contacto",
    "Escríbenos para reportar un error, sugerir un tema o hacer una pregunta sobre Bolsillo Claro.",
    "/contacto.html", """<div class="articulo">
<h1>Contacto</h1>
<p>¿Encontraste un error en una calculadora, quieres sugerir un tema o tienes una duda? Escríbenos con este formulario. Respondemos en cuanto podemos.</p>
<p class="nota">No damos asesoría personalizada fiscal, legal ni de inversión. Para casos particulares, consulta a un contador o abogado.</p>
<form class="contacto" name="contacto" method="POST" data-netlify="true" netlify-honeypot="campo-trampa" action="/gracias.html">
  <input type="hidden" name="form-name" value="contacto">
  <p class="oculto"><label>No llenar: <input name="campo-trampa"></label></p>
  <label>Nombre<input name="nombre" required></label>
  <label>Correo electrónico<input name="correo" type="email" required></label>
  <label>Mensaje<textarea name="mensaje" required></textarea></label>
  <label class="check"><input type="checkbox" name="acepto" required> He leído el <a href="/privacidad.html">aviso de privacidad</a>.</label>
  <button class="boton" type="submit">Enviar mensaje</button>
</form>
</div>"""))

escribir("/gracias.html", pagina("Mensaje enviado", "Gracias por escribirnos.", "/gracias.html",
    """<div class="articulo"><h1>¡Gracias por escribirnos!</h1><p>Recibimos tu mensaje. Mientras tanto, puedes <a href="/">volver al inicio</a>.</p></div>"""))

# Privacidad
add("/privacidad.html", pagina("Aviso de privacidad y política de cookies",
    "Aviso de privacidad de Bolsillo Claro: qué datos tratamos, uso de cookies y publicidad de Google AdSense, y cómo ejercer tus derechos.",
    "/privacidad.html", f"""<div class="articulo">
<h1>Aviso de privacidad y política de cookies</h1>
<div class="meta">Última actualización: 6 de diciembre de 2026</div>
<p>Este aviso aplica al sitio <strong>bolsilloclaro.net</strong> y a la <strong>app Bolsillo Claro</strong> para Android y su versión web. Primero explicamos lo que aplica al sitio y después lo que aplica a la app.</p>
<h2>Responsable</h2>
<p>El responsable del tratamiento de tus datos personales es el titular de Bolsillo Claro, con domicilio en México. Puedes contactarlo en la página de <a href="/contacto.html">contacto</a> o al correo <a href="mailto:soportedirecto.ok@gmail.com">soportedirecto.ok@gmail.com</a>.</p>
<h2>Sitio web</h2>
<h3>Datos que tratamos y para qué</h3>
<p><strong>Calculadoras:</strong> los montos que escribes se procesan solo en tu navegador. No se envían ni se guardan en nuestros servidores.</p>
<p><strong>Formulario de contacto:</strong> si nos escribes, tratamos tu nombre, correo y mensaje únicamente para responderte. El formulario lo procesa nuestro proveedor de alojamiento (Netlify). Conservamos estos datos solo el tiempo necesario para atender tu mensaje.</p>
<p><strong>Datos de navegación:</strong> nuestro proveedor de alojamiento y, en su caso, las herramientas de medición pueden registrar datos técnicos como dirección IP, navegador y páginas visitadas, con fines de seguridad y estadística.</p>
<h3>Cookies y publicidad</h3>
<p>Este sitio puede mostrar anuncios de Google AdSense. Google y sus socios utilizan cookies para mostrar anuncios basados en tus visitas anteriores a este y otros sitios web. El uso de cookies de publicidad permite a Google y a sus socios mostrarte anuncios según tu navegación.</p>
<p>Puedes desactivar la publicidad personalizada en la <a href="https://adssettings.google.com" rel="nofollow noopener" target="_blank">configuración de anuncios de Google</a>, y consultar cómo usa Google los datos en <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener" target="_blank">policies.google.com/technologies/partner-sites</a>. También puedes bloquear o borrar cookies desde la configuración de tu navegador.</p>
<h2 id="app">App Bolsillo Claro</h2>
<p><strong>Tus datos financieros se quedan en tu teléfono.</strong> La app guarda tus ingresos, gastos, deudas, apartados, perfiles, imágenes de perfil y ajustes en la memoria de tu dispositivo. Si no activas el respaldo en la nube, no los enviamos a ningún servidor y no tenemos acceso a ellos. Si desinstalas la app o borras sus datos se pierden, salvo que hayas exportado un respaldo o activado el de la nube. Los archivos que exportas quedan bajo tu control.</p>
<p><strong>Respaldo en la nube (opcional):</strong> si decides activarlo, entras con tu correo electrónico y un código de un solo uso. Guardamos tu correo y una copia de los datos de tus perfiles (movimientos, deudas, apartados y ajustes), junto con la versión de la app y un identificador anónimo de tu dispositivo, únicamente para que puedas recuperarlos en otro teléfono. Los datos se almacenan en Supabase y el código llega por correo mediante Resend, ambos proveedores de infraestructura; la conexión viaja cifrada y cada persona solo puede ver su propio respaldo. No usamos tus datos financieros para publicidad ni perfiles, y no los vendemos.</p>
<p><strong>Eliminar tu cuenta y tus datos:</strong> puedes hacerlo cuando quieras desde la app, en Ajustes → Respaldo en la nube → «Eliminar mi cuenta», lo que borra tu correo y todo tu respaldo en la nube de forma inmediata. También puedes pedirlo en <a href="/eliminar-cuenta.html">esta página</a>. Los datos guardados en tu teléfono no se tocan; los borras desinstalando la app.</p>
<p><strong>Bloqueo de la app (opcional):</strong> si lo activas, la app pide la huella, el rostro o el bloqueo de tu teléfono (o un PIN que se guarda solo en tu teléfono) para abrirse. La app nunca recibe tu huella: la verifica el sistema Android.</p>
<p><strong>Archivos que importas:</strong> los recibos de nómina, tablas de amortización y listas de deudas se leen dentro del teléfono con herramientas incluidas en la app; el contenido de tus archivos no se envía a nadie.</p>
<p><strong>Sugerencias:</strong> solo si usas «Enviar sugerencia» recibimos el texto que escribes, el tipo de sugerencia, la captura de pantalla si la adjuntas, tu correo si decides darlo, la versión de la app, el modelo de tu teléfono y un código anónimo generado por la app para mostrarte nuestras respuestas. Nunca se envían tus montos ni tus datos financieros. Usamos esta información solo para atender y responder tu sugerencia; se guarda en un servicio de base de datos (Supabase) con conexión cifrada.</p>
<p><strong>Notificaciones y widget:</strong> los recordatorios se programan dentro de tu teléfono. El widget, si lo activas, muestra en tu pantalla de inicio lo que te sobra y tu próximo pago; puedes apagarlo en Ajustes en cualquier momento.</p>
<p><strong>Publicidad:</strong> la app no muestra anuncios ni usa cookies de publicidad.</p>
<h2>Transferencias</h2>
<p>No vendemos ni compartimos tus datos personales con terceros, salvo con los proveedores mencionados (alojamiento, publicidad del sitio, y base de datos y correo del respaldo y las sugerencias de la app) para su funcionamiento, o cuando lo exija una autoridad competente.</p>
<h2>Tus derechos</h2>
<p>Puedes solicitar el acceso, rectificación, cancelación u oposición al tratamiento de tus datos (derechos ARCO), o revocar tu consentimiento, escribiéndonos desde la página de contacto o a soportedirecto.ok@gmail.com. En la app, puedes borrar los datos de un perfil desde Ajustes o desinstalándola; para que borremos una sugerencia que nos enviaste, escríbenos indicando su texto y fecha. Responderemos en los plazos que marca la legislación mexicana de protección de datos personales en posesión de particulares.</p>
<h2>Cambios</h2>
<p>Cualquier cambio a este aviso se publicará en esta página con su nueva fecha de actualización.</p>
</div>"""))

# Eliminar cuenta (requisito de Google Play)
add("/eliminar-cuenta.html", pagina("Eliminar mi cuenta y mis datos",
    "Cómo eliminar tu cuenta de Bolsillo Claro y el respaldo en la nube.",
    "/eliminar-cuenta.html", """<div class="articulo">
<h1>Eliminar mi cuenta y mis datos</h1>
<div class="meta">Última actualización: 6 de diciembre de 2026</div>
<p>La app Bolsillo Claro funciona sin cuenta. Solo si activaste el <strong>respaldo en la nube</strong> existe una cuenta (tu correo y tu respaldo).</p>
<h2>Opción 1: desde la app (inmediato)</h2>
<p>Abre Bolsillo Claro → <strong>Ajustes</strong> → <strong>Respaldo en la nube</strong> → <strong>Eliminar mi cuenta</strong> y confirma. Se borran tu correo y todo tu respaldo de forma definitiva.</p>
<h2>Opción 2: por correo</h2>
<p>Si ya no tienes la app, escríbenos desde la página de <a href="/contacto.html">contacto</a> indicando el correo con el que entraste. Eliminaremos tu cuenta y tu respaldo en un máximo de 15 días hábiles.</p>
<h2>Qué se elimina</h2>
<p>Tu correo, los respaldos de tus perfiles y su historial. Los datos guardados únicamente en tu teléfono no están en nuestros servidores; los quitas desinstalando la app.</p>
<p>Más información en el <a href="/privacidad.html">aviso de privacidad</a>.</p>
</div>"""))

# Aviso legal
add("/aviso-legal.html", pagina("Aviso legal y descargo de responsabilidad",
    "Términos de uso de Bolsillo Claro y alcance de la información y las calculadoras.",
    "/aviso-legal.html", f"""<div class="articulo">
<h1>Aviso legal y descargo de responsabilidad</h1>
<div class="meta">Última actualización: {ACTUALIZADO}</div>
<h2>Información educativa</h2>
<p>Los contenidos y calculadoras de Bolsillo Claro tienen fines informativos y educativos. No constituyen asesoría fiscal, contable, legal ni de inversión, ni sustituyen la consulta con un profesional que conozca tu caso.</p>
<h2>Exactitud de los cálculos</h2>
<p>Las calculadoras ofrecen estimaciones con los parámetros oficiales vigentes a la fecha indicada en cada página. Los resultados pueden diferir de los de tu patrón o institución por prestaciones particulares, redondeos, otros ingresos del periodo o cambios en la normativa.</p>
<h2>Enlaces y anuncios</h2>
<p>Este sitio puede contener enlaces a sitios de terceros y anuncios. No somos responsables de su contenido ni de los productos que ofrecen. La aparición de un anuncio no implica recomendación.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos, diseño y código de este sitio son propiedad de Bolsillo Claro. Puedes citar fragmentos breves con un enlace a la fuente.</p>
</div>"""))

# 404
escribir("/404.html", pagina("Página no encontrada", "La página que buscas no existe.", "/404.html",
    """<div class="articulo"><h1>No encontramos esta página</h1><p>Puede que haya cambiado de dirección. Prueba desde el <a href="/">inicio</a> o revisa las <a href="/guias/">guías</a>.</p></div>"""))

# favicon, robots, sitemap
# favicon.svg: es el diseño propio del usuario; no se regenera.
escribir("/ads.txt", "google.com, pub-6805796411477463, DIRECT, f08c47fec0942fa0\n")
escribir("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {URL_BASE}/sitemap.xml\n")
urls = "".join(f"  <url><loc>{URL_BASE}{p}</loc><lastmod>2026-11-26</lastmod></url>\n" for p in sorted(paginas))
escribir("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

print("Páginas:", len(paginas))
for p in sorted(paginas): print(" ", p)
