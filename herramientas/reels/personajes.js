/* Personajes originales de Bolsillo Claro para reels animados.
   CLARA: ordenada con su dinero, explica. BETO: impulsivo, pregunta lo que todos se preguntan.
   Uso: crearPersonaje(svgPadre, 'clara'|'beto', x, y, escala) y luego animarPersonaje(p, t, estado). */
const PALETAS = {
  clara: {piel:'#f0c8a0', pelo:'#3b2416', ropa:'#2ec4b6', ropa2:'#1f9d8f', pantalon:'#1d2520', zapato:'#0f1512', lentes:true},
  beto:  {piel:'#c98b5e', pelo:'#1b1410', ropa:'#e07a3f', ropa2:'#c4612a', pantalon:'#2d3a4a', zapato:'#141a22', lentes:false}
};

function crearPersonaje(padre, nombre, x, y, s){
  const c = PALETAS[nombre], NS='http://www.w3.org/2000/svg';
  const g = document.createElementNS(NS,'g');
  const pelo = nombre==='clara'
    ? `<path d="M70 215 Q70 85 200 85 Q330 85 330 215 L330 300 Q300 250 300 190 L100 190 Q100 250 70 300 Z" fill="${c.pelo}"/>`
    : `${[...Array(9)].map((_,i)=>`<circle cx="${95+i*26}" cy="${118+ (i%2)*14}" r="34" fill="${c.pelo}"/>`).join('')}`;
  g.innerHTML = `
  <g class="cuerpo">
    <ellipse cx="200" cy="752" rx="150" ry="18" fill="rgba(0,0,0,.18)"/>
    <rect x="125" y="560" width="62" height="180" rx="26" fill="${c.pantalon}"/>
    <rect x="213" y="560" width="62" height="180" rx="26" fill="${c.pantalon}"/>
    <rect x="110" y="720" width="85" height="32" rx="16" fill="${c.zapato}"/>
    <rect x="205" y="720" width="85" height="32" rx="16" fill="${c.zapato}"/>
    <g class="brazoI"><rect x="62" y="345" width="56" height="210" rx="28" fill="${c.ropa2}"/><circle cx="90" cy="560" r="30" fill="${c.piel}"/></g>
    <g class="brazoD"><rect x="282" y="345" width="56" height="210" rx="28" fill="${c.ropa2}"/><circle cx="310" cy="560" r="30" fill="${c.piel}"/></g>
    <rect x="95" y="320" width="210" height="270" rx="70" fill="${c.ropa}"/>
    <rect x="175" y="300" width="50" height="40" rx="12" fill="${c.piel}"/>
    <g class="cabeza">
      ${nombre==='clara'?`<path d="M75 230 Q60 330 120 330 L120 230 Z M325 230 Q340 330 280 330 L280 230 Z" fill="${c.pelo}"/>`:''}
      <circle cx="200" cy="215" r="122" fill="${c.piel}"/>
      ${pelo}
      <g class="cejas"><rect class="cejaI" x="138" y="168" width="46" height="10" rx="5" fill="${c.pelo}"/><rect class="cejaD" x="216" y="168" width="46" height="10" rx="5" fill="${c.pelo}"/></g>
      <g class="ojos">
        <g class="ojo"><ellipse cx="161" cy="212" rx="17" ry="21" fill="#fff"/><circle class="pupila" cx="163" cy="215" r="10" fill="#1b1410"/></g>
        <g class="ojo"><ellipse cx="239" cy="212" rx="17" ry="21" fill="#fff"/><circle class="pupila" cx="241" cy="215" r="10" fill="#1b1410"/></g>
      </g>
      ${c.lentes?`<g fill="none" stroke="#1d2520" stroke-width="7"><circle cx="161" cy="212" r="32"/><circle cx="239" cy="212" r="32"/><path d="M193 210 L207 210"/></g>`:''}
      <ellipse cx="128" cy="252" rx="18" ry="11" fill="#e88b7a" opacity=".45"/><ellipse cx="272" cy="252" rx="18" ry="11" fill="#e88b7a" opacity=".45"/>
      <ellipse class="boca" cx="200" cy="275" rx="28" ry="6" fill="#7a2e2a"/>
    </g>
  </g>`;
  padre.appendChild(g);
  return {g, x, y, s, nombre,
    cuerpo:g.querySelector('.cuerpo'), cabeza:g.querySelector('.cabeza'),
    brazoD:g.querySelector('.brazoD'), brazoI:g.querySelector('.brazoI'),
    ojos:[...g.querySelectorAll('.ojo')], boca:g.querySelector('.boca'),
    cejaI:g.querySelector('.cejaI'), cejaD:g.querySelector('.cejaD')};
}

/* estado: {habla:bool, emocion:'normal'|'preocupado'|'feliz', saluda:bool, entra:0..1} */
function animarPersonaje(p, t, e){
  e = e || {};
  const entra = e.entra===undefined?1:e.entra;
  const rebote = Math.sin(t*3.2 + (p.nombre==='beto'?1.3:0))*6;
  const tiembla = e.emocion==='preocupado' ? Math.sin(t*40)*4 : 0;
  const dy = (1-entra)*900;
  p.g.setAttribute('transform', `translate(${p.x+tiembla} ${p.y+rebote+dy}) scale(${p.s})`);
  // parpadeo cada ~3.1 s
  const ciclo = (t + (p.nombre==='beto'?1.1:0)) % 3.1, abierto = ciclo<0.12 ? 0.1 : 1;
  p.ojos.forEach(o=>{o.setAttribute('transform',`translate(0 ${212*(1-abierto)}) scale(1 ${abierto})`);});
  // boca
  let ry = 6;
  if(e.habla) ry = 8 + Math.abs(Math.sin(t*14))*16;
  else if(e.emocion==='feliz') ry = 12;
  else if(e.emocion==='preocupado') ry = 14;
  p.boca.setAttribute('ry', ry);
  // cejas
  const ang = e.emocion==='preocupado' ? 14 : (e.emocion==='feliz' ? -6 : 0);
  p.cejaI.setAttribute('transform',`rotate(${-ang} 161 173)`);
  p.cejaD.setAttribute('transform',`rotate(${ang} 239 173)`);
  // cabeza
  p.cabeza.setAttribute('transform',`rotate(${Math.sin(t*2)*3} 200 300)`);
  // brazos
  const saludo = e.saluda ? -150 + Math.sin(t*10)*22 : (e.habla ? Math.sin(t*5)*10 : 0);
  p.brazoD.setAttribute('transform',`rotate(${saludo} 310 360)`);
  p.brazoI.setAttribute('transform',`rotate(${e.emocion==='preocupado'? 160 + Math.sin(t*9)*8 : 0} 90 360)`);
}

/* ===== Personajes llamativos: Pesito (mascota) y Tarjetón (villano) ===== */
function _nodo(padre, html){
  const NS='http://www.w3.org/2000/svg', g=document.createElementNS(NS,'g');
  g.innerHTML=html; padre.appendChild(g); return g;
}
function crearPesito(padre, x, y, s){
  const g=_nodo(padre,`
  <defs><radialGradient id="pz_oro" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#fff3b0"/><stop offset=".45" stop-color="#f7c23a"/><stop offset="1" stop-color="#c7860f"/></radialGradient></defs>
  <g class="cuerpo">
    <ellipse cx="210" cy="438" rx="120" ry="14" fill="rgba(0,0,0,.18)"/>
    <rect x="160" y="330" width="22" height="80" rx="11" fill="#5a3a00"/><rect x="238" y="330" width="22" height="80" rx="11" fill="#5a3a00"/>
    <path d="M128 412 q10-26 52-22 q20 2 22 28 h-74z" fill="#ff7a45"/><rect x="128" y="414" width="76" height="12" rx="6" fill="#fff"/>
    <path d="M216 418 q2-26 22-28 q42-4 52 22 h-74z" fill="#ff7a45"/><rect x="216" y="414" width="76" height="12" rx="6" fill="#fff"/>
    <g class="brazoI"><path d="M86 220 q-46 10 -54 -40" stroke="#5a3a00" stroke-width="16" fill="none" stroke-linecap="round"/><circle cx="32" cy="176" r="26" fill="#fff" stroke="#d8d2c4" stroke-width="3"/></g>
    <g class="brazoD"><path d="M334 225 q40 20 42 60" stroke="#5a3a00" stroke-width="16" fill="none" stroke-linecap="round"/><circle cx="378" cy="296" r="24" fill="#fff" stroke="#d8d2c4" stroke-width="3"/></g>
    <circle cx="210" cy="215" r="140" fill="#a86c06"/>
    <circle cx="210" cy="207" r="140" fill="url(#pz_oro)" stroke="#8a5a00" stroke-width="7"/>
    <circle cx="210" cy="207" r="114" fill="none" stroke="#d99a1c" stroke-width="6" stroke-dasharray="3 12" stroke-linecap="round"/>
    <ellipse cx="150" cy="125" rx="46" ry="24" fill="#fff" opacity=".55" transform="rotate(-30 150 125)"/>
    <text x="210" y="122" text-anchor="middle" font-size="46" font-weight="900" fill="#b97a0a" font-family="Arial">$</text>
    <path class="cejaI" d="M140 162 q22 -16 44 -4" stroke="#5a3a00" stroke-width="9" fill="none" stroke-linecap="round"/>
    <path class="cejaD" d="M236 158 q22 -12 44 4" stroke="#5a3a00" stroke-width="9" fill="none" stroke-linecap="round"/>
    <g class="ojo"><ellipse cx="166" cy="202" rx="30" ry="36" fill="#fff"/><circle cx="172" cy="210" r="18" fill="#1d2520"/><circle cx="178" cy="202" r="7" fill="#fff"/></g>
    <g class="ojo"><ellipse cx="256" cy="202" rx="30" ry="36" fill="#fff"/><circle cx="262" cy="210" r="18" fill="#1d2520"/><circle cx="268" cy="202" r="7" fill="#fff"/></g>
    <ellipse cx="128" cy="250" rx="20" ry="11" fill="#ff8a6b" opacity=".55"/><ellipse cx="292" cy="250" rx="20" ry="11" fill="#ff8a6b" opacity=".55"/>
    <g class="boca"><path d="M168 250 q42 52 86 0 z" fill="#7a2e2a"/><path d="M188 272 q22 14 44 0 q-22 -14 -44 0" fill="#ff7a8a"/></g>
  </g>`);
  return {g,x,y,s,nombre:'pesito',cx:210,cy:250,ojos:[...g.querySelectorAll('.ojo')],ojoY:202,boca:g.querySelector('.boca'),bocaY:250,
          brazoD:g.querySelector('.brazoD'),brazoI:g.querySelector('.brazoI'),hD:[334,225],hI:[86,220]};
}
function crearTarjeton(padre, x, y, s){
  const g=_nodo(padre,`
  <defs><linearGradient id="tj_m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7b3cf0"/><stop offset=".6" stop-color="#b13bd0"/><stop offset="1" stop-color="#e3368a"/></linearGradient>
  <linearGradient id="tj_c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe38a"/><stop offset="1" stop-color="#c7860f"/></linearGradient></defs>
  <g class="cuerpo">
    <ellipse cx="210" cy="438" rx="130" ry="14" fill="rgba(0,0,0,.18)"/>
    <rect x="150" y="340" width="22" height="78" rx="11" fill="#2b1446"/><rect x="246" y="340" width="22" height="78" rx="11" fill="#2b1446"/>
    <path d="M118 424 q6-22 44-22 q16 0 16 22z" fill="#1d1030"/><path d="M240 424 q0-22 16-22 q38 0 44 22z" fill="#1d1030"/>
    <g class="brazoI"><path d="M70 250 q-34 6 -40 -36" stroke="#2b1446" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="30" cy="210" r="16" fill="#2b1446"/></g>
    <g class="brazoD"><path d="M352 236 q40 -6 40 -60" stroke="#2b1446" stroke-width="14" fill="none" stroke-linecap="round"/>
      <g transform="rotate(10 388 140)"><rect x="344" y="96" width="76" height="70" rx="12" fill="#fff" stroke="#e3364a" stroke-width="5"/><text x="382" y="148" text-anchor="middle" font-size="44" font-weight="900" fill="#e3364a" font-family="Arial">%</text></g></g>
    <g transform="rotate(-8 210 230)">
      <path d="M90 92 q-20 -50 10 -70 q-2 40 30 58z" fill="#e3364a"/><path d="M330 92 q20 -50 -10 -70 q2 40 -30 58z" fill="#e3364a"/>
      <rect x="58" y="78" width="304" height="268" rx="34" fill="#4a1a7a"/>
      <rect x="58" y="70" width="304" height="268" rx="34" fill="url(#tj_m)" stroke="#3a1263" stroke-width="7"/>
      <rect x="58" y="96" width="304" height="34" fill="#2b1446" opacity=".75"/>
      <rect x="92" y="150" width="62" height="46" rx="9" fill="url(#tj_c)" stroke="#8a5a00" stroke-width="3"/><path d="M92 173 h62 M123 150 v46" stroke="#8a5a00" stroke-width="3"/>
      <text x="300" y="302" text-anchor="end" font-size="26" font-weight="800" fill="#fff" opacity=".85" letter-spacing="3" font-family="Arial">**** 70%</text>
      <path class="cejaI" d="M190 160 l50 18" stroke="#1d0d33" stroke-width="10" stroke-linecap="round"/><path class="cejaD" d="M326 160 l-50 18" stroke="#1d0d33" stroke-width="10" stroke-linecap="round"/>
      <g class="ojo"><ellipse cx="218" cy="200" rx="22" ry="20" fill="#fff"/><circle cx="224" cy="204" r="11" fill="#1d0d33"/></g>
      <g class="ojo"><ellipse cx="296" cy="200" rx="22" ry="20" fill="#fff"/><circle cx="290" cy="204" r="11" fill="#1d0d33"/></g>
      <g class="boca"><path d="M196 240 q62 50 120 -4 q-58 18 -120 4z" fill="#1d0d33"/>
      <path d="M212 246 l8 14 l8-12 l8 14 l8-13 l8 14 l8-13 l8 13 l8-14 l8 11" stroke="#fff" stroke-width="5" fill="none" stroke-linejoin="round"/></g>
    </g>
  </g>`);
  return {g,x,y,s,nombre:'tarjeton',cx:210,cy:230,ojos:[...g.querySelectorAll('.ojo')],ojoY:200,boca:g.querySelector('.boca'),bocaY:250,
          brazoD:g.querySelector('.brazoD'),brazoI:g.querySelector('.brazoI'),hD:[352,236],hI:[70,250]};
}
/* e: {entra 0..1, habla, saluda, sale 0..1, salto} */
function animarMascota(p,t,e){
  e=e||{}; const entra=e.entra===undefined?1:e.entra, sale=e.sale||0;
  const rebote=Math.sin(t*4+(p.nombre==='tarjeton'?2:0))*8 - (e.salto?Math.abs(Math.sin(t*6))*30:0);
  const dy=(1-entra)*900, gira=sale*-40, esc=p.s*(1-sale*0.85);
  p.g.setAttribute('transform',`translate(${p.x+sale*300} ${p.y+rebote+dy+sale*-200}) rotate(${gira}) scale(${esc})`);
  p.g.style.opacity = 1-sale;
  const ciclo=(t+(p.nombre==='tarjeton'?0.7:0))%2.8, ab=ciclo<0.12?0.1:1;
  p.ojos.forEach(o=>o.setAttribute('transform',`translate(0 ${p.ojoY*(1-ab)}) scale(1 ${ab})`));
  const m = e.habla ? 0.75+Math.abs(Math.sin(t*13))*0.45 : 1;
  p.boca.setAttribute('transform',`translate(0 ${p.bocaY*(1-m)}) scale(1 ${m})`);
  const sd = e.saluda ? -40+Math.sin(t*10)*25 : (e.habla?Math.sin(t*6)*12:0);
  p.brazoD.setAttribute('transform',`rotate(${sd} ${p.hD[0]} ${p.hD[1]})`);
}
