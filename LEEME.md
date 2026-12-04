# Bolsillo Claro

Sitio de finanzas personales para México (calculadoras + guías), monetizado con AdSense.

## Estructura

| Carpeta | Qué es | ¿Se sube a Netlify? |
|---|---|---|
| `WebBolsillo/` | El sitio publicado: HTML, css, js, sitemap, robots | **Sí, solo esta** |
| `herramientas/` | Scripts de Python que generan las páginas | No |
| `LEEME.md` | Este archivo | No |

## Publicar o actualizar

En Netlify: *Deploys* → arrastra **la carpeta `WebBolsillo`** (no la carpeta `BolsilloClaro`).

## Editar contenido

Las páginas se generan con `herramientas/construir.py`
(textos en `guias.py` y `calculadoras.py`, encabezado y pie en `plantilla.py`).
Después de editar, ejecuta:

    python herramientas/construir.py

y vuelve a subir `WebBolsillo`.
Los estilos (`WebBolsillo/css/estilos.css`) y los parámetros fiscales
(`WebBolsillo/js/fiscal2026.js`) se editan directamente en `WebBolsillo`.

## Actualizar cada año (enero-febrero)

- `WebBolsillo/js/fiscal2026.js`: UMA, salario mínimo, tarifa ISR, subsidio y retención de intereses.
- Cifras escritas en guías y calculadoras (buscar "2026").

## AdSense

En `herramientas/plantilla.py`, variable `ADSENSE`: pega tu `ca-pub-...`,
quita las marcas de comentario y vuelve a generar.
Cuando tengas dominio propio, cambia `URL_BASE` en el mismo archivo.

## App Bolsillo Claro (carpeta `WebBolsillo/app/`)

Es la versión web de la app de Android. **No se edita aquí**: viene del repositorio privado
`mis-finanzas-app` (carpeta `www/`) y se copia cada vez que hay versión nueva.
El aviso de privacidad del sitio (`privacidad.html`) incluye la sección de la app (`#app`),
que es la dirección que usa Google Play.
