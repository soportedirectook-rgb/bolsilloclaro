from harness import *
import base64, subprocess, json
TEXTO = subprocess.run(["tesseract","ticket.png","-","-l","spa"],capture_output=True,text=True).stdout
B64 = base64.b64encode(open("ticket.png","rb").read()).decode()
def click(pg, sel): pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(400)
R = lambda pg, sel: pg.evaluate("(s)=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return [r.x/390,r.y/844,r.width/390,r.height/844].map(v=>+v.toFixed(3))}", sel)
out = {}
with sync_playwright() as pw:
    b, pg, errs = abrir(pw, args=["--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream","--use-file-for-fake-video-capture=/home/claude/demo/camticket.y4m"])
    ir(pg,"inicio"); out["scanBtn"]=R(pg,"#scanBtn"); out["tIng"]=R(pg,"#tIng"); out["tPag"]=R(pg,"#tPag"); out["tSob"]=R(pg,"#tSob")
    click(pg,"#scanBtn"); out["scCam"]=R(pg,"#scCam")
    click(pg,"#scCam"); pg.wait_for_timeout(1500); out["camShot"]=R(pg,"#camShot"); out["camZ"]=R(pg,"#camZ")
    pg.evaluate("document.getElementById('dCam').close()")
    pg.evaluate("""async([b64,t])=>{const bin=atob(b64);const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
      window.__mf.procesarTicket(new File([u],'ticket.png',{type:'image/png'}),'gasto',t);}""",[B64,TEXTO]); pg.wait_for_timeout(2500)
    for k in ["#mMonto","#mFecha","#mNota","#mCat"]: out[k]=R(pg,k)
    out["mSave"]=R(pg,"#fMov button[type=submit]")
    pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
    ir(pg,"ajustes"); pg.evaluate("document.querySelectorAll('.card[data-ac]').forEach(c=>c.classList.add('acCerrada'))"); pg.evaluate("window.scrollTo(0,0)")
    out["nubeH"]=R(pg,'[data-ac="aj-nube"] h2')
    print(json.dumps(out)); b.close()
