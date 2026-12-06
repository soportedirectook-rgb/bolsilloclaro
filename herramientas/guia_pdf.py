# -*- coding: utf-8 -*-
"""Genera WebBolsillo/guia-bolsillo-claro.pdf a partir de guia_app_datos.py (necesita playwright)."""
import os, base64
from guia_app_datos import PASOS, CONSEJOS, PREGUNTAS
from playwright.sync_api import sync_playwright
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "WebBolsillo")
def b64(n):
    return "data:image/webp;base64," + base64.b64encode(open(os.path.join(RAIZ, "media/app/guia", n + ".webp"), "rb").read()).decode()
filas = []
for i, (img, tit, txt, plus) in enumerate(PASOS, 1):
    etq = '<span class="plus">Plus</span>' if plus else ""
    filas.append(f'<section class="paso"><img src="{b64(img)}" alt=""><div><h2>{i}. {tit} {etq}</h2><p>{txt}</p></div></section>')
html = f"""<!doctype html><html lang="es"><meta charset="utf-8"><style>
@page{{size:A4;margin:16mm 14mm}}
body{{font-family:'DejaVu Sans',Arial,sans-serif;color:#17332b;font-size:11pt;line-height:1.5}}
.portada{{background:#0f3d2e;color:#fff;border-radius:14px;padding:26px 28px;margin-bottom:18px}}
.portada h1{{margin:0 0 6px;font-size:25pt}} .portada p{{margin:0;font-size:12pt;opacity:.92}}
.paso{{display:flex;gap:18px;align-items:center;margin:0 0 14px;padding:12px 0;border-bottom:1px solid #dfe8e4;break-inside:avoid}}
.paso:nth-child(even){{flex-direction:row-reverse}}
.paso img{{width:150px;border-radius:14px;border:4px solid #17332b;flex-shrink:0}}
.paso h2{{font-size:13.5pt;margin:0 0 4px;color:#0f3d2e}} .paso p{{margin:0}}
.plus{{background:#ffd54a;color:#4a3a00;border-radius:8px;padding:1px 8px;font-size:9pt;font-weight:bold;vertical-align:middle}}
h2.sec{{color:#0f3d2e;margin:18px 0 6px}} h3{{margin:10px 0 2px;font-size:11.5pt}} p{{margin:0 0 6px}}
.pie{{margin-top:18px;text-align:center;color:#587068;font-size:9.5pt}}
</style><body>
<div class="portada"><h1>Guía de uso</h1><p><strong>Bolsillo Claro</strong> · Tu dinero, claro. Perfiles, ingresos, gastos, deudas, tickets con cámara, historial con proyección y respaldo en la nube.</p></div>
<p>Bolsillo Claro es una app para que sepas, antes de gastar, si tu dinero te alcanza. Si tienes deudas, está pensada para ayudarte a cerrarlas. No necesitas cuenta: tus datos se guardan en tu teléfono. Lo marcado con <span class="plus">Plus</span> es de la versión Plus.</p>
{''.join(filas)}
<h2 class="sec">Consejos para sacarle provecho</h2><ul>{''.join(f'<li>{c}</li>' for c in CONSEJOS)}</ul>
<h2 class="sec">Preguntas frecuentes</h2>{''.join(f'<h3>{q}</h3><p>{r}</p>' for q, r in PREGUNTAS)}
<div class="pie">bolsilloclaro.net · Guía actualizada a diciembre de 2026 · La app hace cuentas con lo que tú registras; no es asesoría financiera.</div>
</body></html>"""
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_content(html); pg.wait_for_timeout(500)
    pg.pdf(path=os.path.join(RAIZ, "guia-bolsillo-claro.pdf"), format="A4", print_background=True, margin={"top": "14mm", "bottom": "14mm", "left": "12mm", "right": "12mm"}); b.close()
print("PDF listo")
