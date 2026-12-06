from harness import *
import base64, subprocess
TEXTO = subprocess.run(["tesseract","ticket.png","-","-l","spa"],capture_output=True,text=True).stdout
B64 = base64.b64encode(open("ticket.png","rb").read()).decode()
def click(pg, sel): pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(400)
def fill(pg, sel, v): pg.evaluate("([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",[sel,v])
with sync_playwright() as pw:
    b, pg, errs = abrir(pw, args=["--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream","--use-file-for-fake-video-capture=/home/claude/demo/camticket.y4m"])
    ir(pg,"inicio"); foto(pg,"v-inicio0")
    click(pg,"#scanBtn"); foto(pg,"v-scan")
    click(pg,"#scCam"); pg.wait_for_timeout(1500); click(pg,'#camZ button[data-z="1"]'); pg.wait_for_timeout(600); foto(pg,"v-cam")
    pg.evaluate("document.getElementById('dCam').close()"); pg.wait_for_timeout(200)
    pg.evaluate("document.getElementById('scEst').textContent='Leyendo el ticket… 38%'"); foto(pg,"v-lee1")
    pg.evaluate("document.getElementById('scEst').textContent='Leyendo el ticket… 87%'"); foto(pg,"v-lee2")
    pg.evaluate("""async([b64,t])=>{const bin=atob(b64);const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
      window.__mf.procesarTicket(new File([u],'ticket.png',{type:'image/png'}),'gasto',t);}""",[B64,TEXTO]); pg.wait_for_timeout(2500)
    foto(pg,"v-form")
    pg.evaluate("document.getElementById('mCat').value='Papelería'") if False else None
    pg.evaluate("document.querySelector('#fMov button[type=submit]').click()"); pg.wait_for_timeout(600); foto(pg,"v-guardado")
    # ingreso rapido
    click(pg,"#tIng"); click(pg,"#iRap"); pg.wait_for_timeout(300)
    fill(pg,"#mMonto","850"); fill(pg,"#mNota","Venta de libretas"); foto(pg,"v-ing-lleno")
    pg.evaluate("document.querySelector('#fMov button[type=submit]').click()"); pg.wait_for_timeout(500); foto(pg,"v-ing-lista")
    ir(pg,"inicio"); click(pg,"#tPag"); click(pg,"#gRap"); pg.wait_for_timeout(300)
    fill(pg,"#mMonto","320"); fill(pg,"#mNota","Comida de la semana"); foto(pg,"v-gas-lleno")
    pg.evaluate("document.querySelector('#fMov button[type=submit]').click()"); pg.wait_for_timeout(500); foto(pg,"v-gas-lista")
    ir(pg,"inicio"); foto(pg,"v-inicio1")
    ir(pg,"deudas"); pg.evaluate("document.getElementById('planSalida').scrollIntoView()"); pg.wait_for_timeout(300); foto(pg,"v-plan")
    # historial alto
    ir(pg,"inicio"); click(pg,"#histBtn"); pg.wait_for_timeout(500)
    pg.add_style_tag(content="nav,.ajListoBar{display:none!important} body{padding-bottom:0!important}")
    pg.evaluate("document.getElementById('histProyCard').querySelector('details')&&0"); pg.wait_for_timeout(200)
    pg.screenshot(path="/home/claude/demo/shots/v-hist-alto.png", full_page=True)
    ir(pg,"ajustes"); pg.evaluate("document.querySelectorAll('.card[data-ac]').forEach(c=>c.classList.add('acCerrada'))"); pg.evaluate("window.scrollTo(0,0)"); foto(pg,"v-ajustes")
    click(pg,'[data-ac="aj-nube"] h2'); pg.evaluate("document.querySelector('[data-ac=aj-nube]').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300); foto(pg,"v-nube")
    print(errs); b.close()
