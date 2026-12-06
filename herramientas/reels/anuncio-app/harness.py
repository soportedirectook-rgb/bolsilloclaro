import json, os, random
from playwright.sync_api import sync_playwright
URL = "file:///home/claude/mis-finanzas-app/www/index.html"
HOY = "2026-12-06T10:30:00-06:00"
def rec(i, t, n, m, freq, **k):
    d = {"id": i, "tipo": t, "clase": "recurrente" if t == "ingreso" else "gasto", "nombre": n, "monto": m, "categoria": k.pop("categoria", "Otros"), "desde": "2026-09-01", "freq": freq, "base": k.pop("base", "2026-09-01"), "apartar": False}
    d.update(k); return d
recs = [rec("n", "ingreso", "Nómina", 11850, "quincenal", categoria="Nómina", nomina=True, base="2026-09-01"),
        rec("g1", "gasto", "Renta", 5200, "mensual", dia=1, categoria="Vivienda"),
        rec("g2", "gasto", "Internet", 389, "mensual", dia=10, categoria="Servicios"),
        rec("g3", "gasto", "Teléfono", 299, "mensual", dia=15, categoria="Servicios"),
        rec("g4", "gasto", "Súper", 1400, "dias", dias=[5, 20], categoria="Súper"),
        rec("a", "ingreso", "Aguinaldo", 14000, "anual", base="2026-12-20", dia=20, categoria="Aguinaldo", desde="2026-12-01")]
deu = [{"id": "t1", "nombre": "Tarjeta Azul", "tipoDeuda": "Tarjeta de crédito", "saldo": 14800, "saldoInicial": 16200, "tasa": 52, "minimo": 780, "modo": "recurrente", "freq": "mensual", "base": "2026-12-18", "dia": 18, "creada": "2026-09-01", "desde": "2026-12-01", "atrasos": []},
       {"id": "c1", "nombre": "Crédito personal", "tipoDeuda": "Crédito", "saldo": 22000, "saldoInicial": 26000, "tasa": 38, "minimo": 1350, "modo": "recurrente", "freq": "mensual", "base": "2026-12-25", "dia": 25, "creada": "2026-09-01", "desde": "2026-12-01", "atrasos": []}]
random.seed(7)
movs = []; n = 0
def mv(t, m, c, f, nota, **k):
    global n; n += 1; d = {"id": f"m{n}", "tipo": t, "monto": m, "categoria": c, "fecha": f, "nota": nota, "deudaId": None}; d.update(k); movs.append(d)
import datetime as dt
d = dt.date(2026, 9, 1)
while d <= dt.date(2026, 12, 5):
    r = random.random(); f = d.isoformat()
    if r < .30: mv("gasto", random.choice([85, 120, 150, 95, 210]), "Comida", f, random.choice(["Comida", "Tacos", "Desayuno"]))
    elif r < .42: mv("gasto", random.choice([40, 60, 90, 120]), "Transporte", f, "Transporte")
    elif r < .47: mv("gasto", random.choice([180, 260, 340]), "Ocio", f, "Salida")
    elif r < .50: mv("gasto", random.choice([220, 450]), "Salud", f, "Farmacia")
    d += dt.timedelta(days=1)
mv("ingreso", 1800, "Ventas", "2026-10-12", "Venta de garage"); mv("ingreso", 950, "Ventas", "2026-11-22", "Trabajo extra")
datos = {"movs": movs, "deudas": deu, "checkins": {}, "recurrentes": recs, "eventos": {}, "apartados": {}, "nominas": [], "ahorros": [],
         "config": {"inicio": "2026-09-01", "hora": 20, "presupuesto": 0, "meta": 10, "periodo": "quincenal", "metodo": "avalancha", "desfase": False, "colchon": 1000}}
INIT = """(()=>{const RD=Date;class D2 extends RD{constructor(...a){if(a.length===0){super('%s')}else super(...a)} static now(){return new RD('%s').getTime()}}window.Date=D2;
 try{sessionStorage.setItem('mf_entrar','1')}catch(e){}
 if(!localStorage.getItem('__s')){localStorage.setItem('misfinanzas_perfiles',JSON.stringify(%s));localStorage.setItem('misfinanzas_v1',JSON.stringify(%s));localStorage.setItem('__s','1')}})()"""
def abrir(pw, w=390, h=844, dsf=2, args=None, video=None):
    b = pw.chromium.launch(args=args or []); ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=dsf, timezone_id="America/Mexico_City", permissions=["camera"], locale="es-MX")
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    reg = {"lista": [{"id": "p0", "nombre": "Ana"}], "activo": "p0", "plan": "plus", "ultimoExport": "2026-12-04"}
    pg.add_init_script(INIT % (HOY, HOY, json.dumps(reg), json.dumps(datos)))
    ctx.route("**/fonts.g*apis.com/**", lambda r: r.abort()); ctx.route("**/*.supabase.co/**", lambda r: r.fulfill(status=200, content_type="application/json", body="[]"))
    pg.goto(URL, wait_until="domcontentloaded"); pg.wait_for_timeout(900)
    # eventos pasados ya cumplidos (como un usuario al día)
    pg.evaluate("""()=>{const m=window.__mf,S=m.S();const hoy='2026-12-05';
      S.recurrentes.forEach(r=>{const f={...r,ref:'r:'+r.id};m.occurrences(f,'2026-09-01',hoy).forEach(fe=>{const key=f.ref+'|'+fe;const id='h'+Math.random().toString(36).slice(2,8);
        S.movs.push({id,tipo:r.tipo==='ingreso'?'ingreso':'gasto',monto:r.monto,categoria:r.categoria,fecha:fe,nota:r.nombre,deudaId:null,eventKey:key});S.eventos[key]={estado:'hecho',movId:id,monto:r.monto};});});
      let d=new Date(2026,8,1);while(d<=new Date(2026,11,5)){const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');if(!S.checkins[k])S.checkins[k]='registrado';d.setDate(d.getDate()+1);}
      localStorage.setItem('misfinanzas_v1',JSON.stringify(S));}""")
    pg.reload(wait_until="domcontentloaded"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
    return b, pg, errs
def ir(pg, v):
    pg.evaluate("(v)=>document.querySelector('nav button[data-v=\"'+v+'\"]').click()", v); pg.wait_for_timeout(350)
def foto(pg, nombre, full=False):
    pg.screenshot(path=f"/home/claude/demo/shots/{nombre}.png", full_page=full)
