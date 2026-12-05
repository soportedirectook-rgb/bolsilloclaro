# -*- coding: utf-8 -*-
"""Plantilla común de Bolsillo Claro."""

SITIO = "Bolsillo Claro"
URL_BASE = "https://bolsilloclaro.net"
ACTUALIZADO = "26 de noviembre de 2026"

# Google AdSense (cuenta soportedirecto, editor pub-6805796411477463)
ADSENSE = """<meta name="google-adsense-account" content="ca-pub-6805796411477463">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6805796411477463" crossorigin="anonymous"></script>"""

MENU = [
    ("/", "Inicio", "inicio"),
    ("/calculadoras/aguinaldo.html", "Aguinaldo", "aguinaldo"),
    ("/calculadoras/sueldo-neto.html", "Sueldo neto", "sueldo"),
    ("/calculadoras/ahorro.html", "Ahorro", "ahorro"),
    ("/guias/", "Guías", "guias"),
]


def pagina(titulo, descripcion, ruta, cuerpo, activo="", scripts="", tipo="website", extra_head=""):
    canonical = URL_BASE + ruta
    menu = "".join(
        f'<a href="{h}"{" class=\"activo\"" if k == activo else ""}>{t}</a>' for h, t, k in MENU
    )
    titulo_completo = titulo if titulo.endswith(SITIO) else f"{titulo} | {SITIO}"
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo_completo}</title>
<meta name="description" content="{descripcion}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{tipo}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{SITIO}">
<meta property="og:locale" content="es_MX">
<meta name="theme-color" content="#0f3d2e">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/estilos.css">
{extra_head}
{ADSENSE}
</head>
<body>
<header class="cabecera">
  <div class="contenedor">
    <a class="logo" href="/"><span class="logo-marca">$</span><span>Bolsillo<span class="claro">Claro</span></span></a>
    <nav class="menu" aria-label="Principal">{menu}</nav>
  </div>
</header>
<main>
{cuerpo}
</main>
<footer class="pie">
  <div class="contenedor">
    <div>
      <h4>Bolsillo Claro</h4>
      <p>Calculadoras y guías de finanzas personales para México, explicadas sin rodeos.</p>
    </div>
    <div>
      <h4>Calculadoras</h4>
      <a href="/calculadoras/aguinaldo.html">Aguinaldo 2026</a>
      <a href="/calculadoras/sueldo-neto.html">Sueldo neto 2026</a>
      <a href="/calculadoras/ahorro.html">Ahorro e interés compuesto</a>
    </div>
    <div>
      <h4>Sitio</h4>
      <a href="/acerca.html">Acerca de</a>
      <a href="/contacto.html">Contacto</a>
      <a href="/#app">App Bolsillo Claro</a>
      <a href="/guia-app.html">Guía de uso de la app</a>
      <a href="/privacidad.html">Aviso de privacidad y cookies</a>
      <a href="/aviso-legal.html">Aviso legal</a>
    </div>
    <div>
      <h4>Síguenos</h4>
      <a href="https://www.facebook.com/profile.php?id=61597091157291" target="_blank" rel="noopener">Facebook</a>
      <a href="https://www.instagram.com/bolsillo_claro" target="_blank" rel="noopener">Instagram · @bolsillo_claro</a>
      <a href="https://www.tiktok.com/@bolsillo.claro7" target="_blank" rel="noopener">TikTok · @bolsillo.claro7</a>
      <a href="https://www.youtube.com/@Bolsillo_Claro" target="_blank" rel="noopener">YouTube · @Bolsillo_Claro</a>
    </div>
    <p class="legal">La información de este sitio es educativa y no constituye asesoría fiscal, legal ni de inversión. Los cálculos son estimaciones con los parámetros vigentes en {ACTUALIZADO[-4:]}. © {ACTUALIZADO[-4:]} Bolsillo Claro.</p>
  </div>
</footer>
<script src="/js/fiscal2026.js"></script>
{scripts}
</body>
</html>
"""


def articulo(titulo, descripcion, ruta, h1, resumen, contenido, relacionados, seccion="Guías"):
    rel = "".join(
        f'<a class="tarjeta" href="{h}"><span class="etiqueta">{e}</span><h3>{t}</h3></a>'
        for h, e, t in relacionados
    )
    ld = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{h1}","description":"{descripcion}","dateModified":"2026-11-26","inLanguage":"es-MX","publisher":{{"@type":"Organization","name":"Bolsillo Claro"}},"mainEntityOfPage":"{URL_BASE + ruta}"}}</script>"""
    cuerpo = f"""<article class="articulo">
  <div class="miga"><a href="/">Inicio</a> › <a href="/guias/">{seccion}</a></div>
  <h1>{h1}</h1>
  <div class="meta">Actualizado: {ACTUALIZADO} · Revisado por el equipo de Bolsillo Claro</div>
  <div class="resumen"><strong>En resumen</strong><ul>{resumen}</ul></div>
  {contenido}
  <div class="anuncio"></div>
  <h2>Sigue leyendo</h2>
  <div class="rejilla">{rel}</div>
</article>"""
    return pagina(titulo, descripcion, ruta, cuerpo, activo="guias", tipo="article", extra_head=ld)


PROMO_APLICATIVO = """<aside class="promo">
  <span class="promo-etiqueta">Para patrones y contadores</span>
  <h3>¿Calculas aguinaldos o nóminas de muchos trabajadores?</h3>
  <p>Nuestras calculadoras resuelven un caso a la vez. Si llevas la nómina de una empresa, en <strong>Aplicativo en Red</strong> cargas los datos de toda tu plantilla y obtienes los cálculos de todos tus trabajadores de una sola vez.</p>
  <a class="boton" href="https://aplicativoenred.netlify.app" target="_blank" rel="noopener">Conocer Aplicativo en Red</a>
</aside>"""
