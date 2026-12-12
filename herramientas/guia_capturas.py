import json, os, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
RAIZ="/home/claude/mis-finanzas-app"; URL="file://"+RAIZ+"/www/index.html"; base="2026-12-01"
def rec(i,t,n,m,freq,cat="Otros",**k):
    d={"id":i,"tipo":t,"clase":"recurrente" if t=="ingreso" else "gasto","nombre":n,"monto":m,"categoria":cat,"desde":"2026-11-16","freq":freq,"base":k.pop("base",base),"apartar":False}; d.update(k); return d
recs=[rec("n","ingreso","Nómina",11850,"quincenal",nomina=True,base="2026-11-16"),
 rec("g1","gasto","Renta",5200,"mensual","Casa",dia=1),rec("g2","gasto","Internet",389,"mensual","Servicios",dia=10),
 rec("g3","gasto","Teléfono",299,"mensual","Servicios",dia=15),rec("g4","gasto","Súper",1400,"dias","Súper",dias=[5,20]),
 rec("a","ingreso","Aguinaldo",14000,"anual",base="2026-12-20",dia=20)]
deu=[{"id":"d1","nombre":"Tarjeta Azul","tipoDeuda":"Tarjeta de crédito","saldo":14500,"saldoInicial":18000,"tasa":52,"minimo":900,"modo":"recurrente","freq":"mensual","base":"2026-12-18","dia":18,"creada":base,"desde":base,"atrasos":[]},
     {"id":"d2","nombre":"Crédito personal","tipoDeuda":"Crédito","saldo":26000,"saldoInicial":30000,"tasa":32,"minimo":1230,"modo":"recurrente","freq":"mensual","base":"2026-12-25","dia":25,"creada":base,"desde":base,"atrasos":[]}]
def mv(i,f,t,m,c,n=""): return {"id":i,"fecha":f,"tipo":t,"monto":m,"categoria":c,"nota":n}
movs=[mv("m2","2026-12-02","gasto",412.5,"Comida","Tacos y café"),
 mv("m3","2026-12-04","gasto",186.5,"Educación","Papelería El Sol"),
 mv("m5","2026-12-07","gasto",320,"Transporte","Gasolina"),mv("m6","2026-12-08","ingreso",800,"Ventas","Venta de libretas")]
# historial de 6 meses para gráficas
for k,(f,ing,gas) in enumerate([("2026-06-15",23000,9800),("2026-07-15",23500,10400),("2026-08-15",24200,11200),("2026-09-15",23800,9900),("2026-10-15",24600,10800),("2026-11-15",24100,10100)]):
    movs.append(mv(f"h{k}i",f,"ingreso",ing,"Sueldo","Nómina")); movs.append(mv(f"h{k}g",f,"gasto",gas,"Casa","Gastos del mes"))
datos={"movs":movs,"deudas":deu,"checkins":{f"2026-12-{d:02d}":"sin_movimientos" for d in range(1,10)} | {f"2026-11-{d:02d}":"sin_movimientos" for d in range(1,31)},"recurrentes":recs,"eventos":{"2026-12-12":[{"id":"e1","texto":"Cumpleaños de mamá"}]},"apartados":{},"nominas":[],"ahorros":[],
 "config":{"inicio":base,"hora":20,"presupuesto":0,"meta":10,"periodo":"quincenal","metodo":"avalancha","desfase":True,
  "catG":["Casa","Comida","Súper","Transporte","Servicios","Educación","Salud","Otros"],"catI":["Sueldo","Ventas","Otros ingresos"]}}
reg={"lista":[{"id":"p0","nombre":"Ana"}],"activo":"p0","plan":"plus","avRespHasta":"2027-06-01","guiaOculta":True}
FECHA="2026-12-09T10:00:00-06:00"
def guardar(n,pg):
    b=pg.screenshot(); im=Image.open(io.BytesIO(b)).convert("RGB"); im.save(f"/tmp/guia/{n}.png")
with sync_playwright() as pw:
    b=pw.chromium.launch(); ctx=b.new_context(viewport={"width":390,"height":844},timezone_id="America/Mexico_City",device_scale_factor=1); pg=ctx.new_page()
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.add_init_script("""(()=>{const d=%s,R=%s;
      if(!localStorage.getItem('__s')){localStorage.setItem('misfinanzas_nube',JSON.stringify({licencia:true,email:'ana@correo.com'}));localStorage.setItem('misfinanzas_perfiles',JSON.stringify(R));localStorage.setItem('misfinanzas_v1',JSON.stringify(d));localStorage.setItem('__s','1')}
      try{sessionStorage.setItem('mf_entrar','1')}catch(e){}
      const RD=Date;class D2 extends RD{constructor(...a){if(a.length===0){super('%s')}else super(...a)} static now(){return new RD('%s').getTime()}}window.Date=D2;})()""" % (json.dumps(datos),json.dumps(reg),FECHA,FECHA))
    ctx.route("**/fonts.g*apis.com/**",lambda r:r.abort()); ctx.route("**/*.supabase.co/**",lambda r:r.fulfill(status=200,content_type="application/json",body="[]"))
    pg.goto(URL,wait_until="domcontentloaded"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
    ir=lambda v:(pg.evaluate(f"window.__mf.irA('{v}')"),pg.wait_for_timeout(500))
    ir("perfiles"); guardar("01-perfiles",pg)
    ir("inicio"); guardar("03-inicio",pg)
    ir("ingresos"); guardar("04-ingresos",pg)
    ir("pagar"); guardar("05-gastos",pg)
    ir("movs"); guardar("06-movimientos",pg)
    pg.evaluate("document.querySelector('#v-movs [data-mv=cal]').click()"); pg.wait_for_timeout(500); guardar("07-calendario",pg)
    pg.evaluate("document.querySelector('#v-cal [data-mv=movs]')&&document.querySelector('#v-cal [data-mv=movs]').click()")
    ir("deudas"); pg.evaluate("document.querySelector('#v-deudas').dataset.dv='plan'; document.querySelector('button[data-dv=plan]')&&document.querySelector('button[data-dv=plan]').click()"); pg.wait_for_timeout(500); guardar("08-deudas",pg)
    ir("inicio"); pg.evaluate("document.querySelector('#tApartar').click()"); pg.wait_for_timeout(500); guardar("09-apartar",pg)
    pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
    ir("hist"); pg.wait_for_timeout(500); guardar("13-historial",pg)
    pg.evaluate("window.scrollTo(0,0);document.querySelector('#v-hist').scrollIntoView(); const e=[...document.querySelectorAll('#v-hist h2,#v-hist h3')].find(x=>/próximos 12/i.test(x.textContent)); e&&e.scrollIntoView()"); pg.wait_for_timeout(400); guardar("12-proyeccion",pg)
    def ajuste(ac,n):
        ir("ajustes")
        pg.evaluate("(a)=>{document.querySelectorAll('#v-ajustes .card[data-ac]').forEach(c=>c.classList.add('acCerrada'));const c=document.querySelector('#v-ajustes .card[data-ac='+a+']');c.classList.remove('acCerrada');window.scrollTo(0,0);c.scrollIntoView({block:'start'});window.scrollBy(0,-70)}",ac); pg.wait_for_timeout(400); guardar(n,pg)
    ajuste("aj-nube","14-nube"); ajuste("aj-informes","15-informes"); ajuste("aj-bloqueo","16-bloqueo")
    ir("ajustes"); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300); guardar("02-ajustes",pg)
    ir("plus"); guardar("17-plus",pg)
    # ticket leído con IA (contexto aparte con sesión iniciada)
    ctx2=b.new_context(viewport={"width":390,"height":844},timezone_id="America/Mexico_City",device_scale_factor=1); pg=ctx2.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.add_init_script("""(()=>{const d=%s,R=%s;
      if(!localStorage.getItem('__s')){localStorage.setItem('misfinanzas_nube',JSON.stringify({licencia:true,email:'ana@correo.com',access:'tok',refresh:'r',vence:4102444800000}));localStorage.setItem('misfinanzas_perfiles',JSON.stringify(R));localStorage.setItem('misfinanzas_v1',JSON.stringify(d));localStorage.setItem('__s','1')}
      try{sessionStorage.setItem('mf_entrar','1')}catch(e){}
      const RD=Date;class D2 extends RD{constructor(...a){if(a.length===0){super('%s')}else super(...a)} static now(){return new RD('%s').getTime()}}window.Date=D2;})()""" % (json.dumps(datos),json.dumps(reg),FECHA,FECHA))
    ctx2.route("**/fonts.g*apis.com/**",lambda r:r.abort()); ctx2.route("**/*.supabase.co/**",lambda r:r.fulfill(status=200,content_type="application/json",body="[]"))
    resp={"monto":186.5,"fecha":"2026-12-05","comercio":"Papelería El Sol","categoria":"Educación","quedan":20,"conceptos":[{"concepto":"Cuaderno profesional","importe":78.0},{"concepto":"Paquete de plumas","importe":42.5},{"concepto":"Carpeta de argollas","importe":36.0},{"concepto":"Hojas de color","importe":4.28}]}
    ctx2.route("**/functions/v1/leer-ticket",lambda r:r.fulfill(status=200,content_type="application/json",body=json.dumps(resp),headers={"access-control-allow-origin":"*"}))
    pg.goto(URL,wait_until="domcontentloaded"); pg.wait_for_timeout(1200); pg.on("dialog",lambda d:d.accept())
    pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close()); window.__mf.irA('inicio'); window.__mf.openMov(null,'2026-12-05',{tipo:'gasto'})"); pg.wait_for_timeout(300)
    foto=base64.b64encode(open("/tmp/guia/ticket.jpg","rb").read()).decode()
    pg.evaluate("""async(b)=>{const bin=atob(b);const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);await window.__mf.procesarTicket(new File([u],'t.jpg',{type:'image/jpeg'}),'gasto',"")}""",foto); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('#mScanIA').click()"); pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelector('#mItems')&&document.querySelector('#mItems').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300); guardar("11-ticket-leido",pg)
    print("errores:",errs); b.close()
