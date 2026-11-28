/* Personajes de Bolsillo Claro (estilo tierno, redibujados con base en las imágenes de Muse):
   - Cerdito: alcancía verde menta con manchas durazno, collar y moño naranja, moneda en la ranura (héroe)
   - Monedita: moneda dorada con estrella, pestañas y botitas (ayudante)
   - Tarjetita: tarjeta de crédito coral, traviesa pero adorable, con botitas (villana) — sin marcas reales
   Requiere animarMascota() de personajes.js. */
function _nodoM(padre, html){
  const NS='http://www.w3.org/2000/svg', g=document.createElementNS(NS,'g');
  g.innerHTML=html; padre.appendChild(g); return g;
}
/* ojo grande: esclerótica blanca, iris café, pupila y brillos */
function _ojoMuse(cx,cy,r,pestanas){
  const p = pestanas ? `<path d="M${cx-r*1.05} ${cy-r*0.9} l-${r*.45} -${r*.35} M${cx-r*.55} ${cy-r*1.25} l-${r*.25} -${r*.45} M${cx+r*.05} ${cy-r*1.38} l0 -${r*.45}" stroke="#3a2a1a" stroke-width="${r*.18}" stroke-linecap="round"/>` : '';
  return `<g class="ojo">${p}<ellipse cx="${cx}" cy="${cy}" rx="${r*1.12}" ry="${r*1.3}" fill="#fff" stroke="#3a2a1a" stroke-width="${r*.12}"/>
    <circle cx="${cx+r*.12}" cy="${cy+r*.15}" r="${r*.82}" fill="#8a4b22"/><circle cx="${cx+r*.12}" cy="${cy+r*.15}" r="${r*.48}" fill="#1d120a"/>
    <circle cx="${cx+r*.42}" cy="${cy-r*.22}" r="${r*.3}" fill="#fff"/><circle cx="${cx-r*.2}" cy="${cy+r*.5}" r="${r*.13}" fill="#fff"/></g>`;
}
function crearCerdito(padre,x,y,s){
  const g=_nodoM(padre,`
  <defs><radialGradient id="cm_c" cx="38%" cy="28%" r="82%"><stop offset="0" stop-color="#e6fbf1"/><stop offset=".5" stop-color="#a8e6cf"/><stop offset="1" stop-color="#6fc7a3"/></radialGradient>
  <radialGradient id="cm_o" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff3b0"/><stop offset="1" stop-color="#d99a1c"/></radialGradient></defs>
  <g>
    <ellipse cx="210" cy="440" rx="150" ry="14" fill="rgba(0,0,0,.18)"/>
    <rect x="114" y="350" width="52" height="80" rx="24" fill="#7fcfae"/><rect x="254" y="350" width="52" height="80" rx="24" fill="#7fcfae"/>
    <ellipse cx="140" cy="428" rx="30" ry="12" fill="#f2a06a"/><ellipse cx="280" cy="428" rx="30" ry="12" fill="#f2a06a"/>
    <path d="M372 260 q42 -8 28 -38 q-14 -20 -28 -2 q-8 14 12 20" stroke="#7fcfae" stroke-width="10" fill="none" stroke-linecap="round"/>
    <!-- moneda en la ranura -->
    <g><ellipse cx="236" cy="86" rx="30" ry="32" fill="url(#cm_o)" stroke="#a86c06" stroke-width="5"/><text x="236" y="98" text-anchor="middle" font-size="30" font-weight="900" fill="#a86c06" font-family="Arial">$</text></g>
    <path d="M104 132 q-18 -60 18 -76 q34 14 46 52 z" fill="#a8e6cf" stroke="#4fae86" stroke-width="5" stroke-linejoin="round"/>
    <path d="M118 120 q-8 -36 12 -46 q20 10 26 36 z" fill="#f4b58e"/>
    <path d="M316 132 q18 -60 -18 -76 q-34 14 -46 52 z" fill="#a8e6cf" stroke="#4fae86" stroke-width="5" stroke-linejoin="round"/>
    <path d="M302 120 q8 -36 -12 -46 q-20 10 -26 36 z" fill="#f4b58e"/>
    <g class="brazoI"><ellipse cx="80" cy="300" rx="28" ry="40" fill="#8fd8b8" stroke="#4fae86" stroke-width="5"/><ellipse cx="80" cy="334" rx="20" ry="14" fill="#f2a06a"/></g>
    <ellipse cx="210" cy="245" rx="170" ry="148" fill="url(#cm_c)" stroke="#4fae86" stroke-width="6"/>
    <ellipse cx="270" cy="330" rx="62" ry="40" fill="#f4b58e" opacity=".85"/>
    <ellipse cx="96" cy="200" rx="28" ry="40" fill="#f4b58e" opacity=".75"/>
    <ellipse cx="150" cy="158" rx="50" ry="24" fill="#fff" opacity=".55" transform="rotate(-25 150 158)"/>
    <rect x="200" y="108" width="72" height="14" rx="7" fill="#3c8a69"/>
    <path d="M140 178 q22 -14 42 0" stroke="#7a4a22" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M238 176 q22 -14 42 0" stroke="#7a4a22" stroke-width="6" fill="none" stroke-linecap="round"/>
    ${_ojoMuse(160,222,24,false)}${_ojoMuse(258,222,24,false)}
    <ellipse cx="118" cy="268" rx="22" ry="12" fill="#ff9fb0" opacity=".75"/><ellipse cx="300" cy="268" rx="22" ry="12" fill="#ff9fb0" opacity=".75"/>
    <ellipse cx="208" cy="276" rx="46" ry="34" fill="#f6a58c" stroke="#d9785e" stroke-width="5"/>
    <ellipse cx="194" cy="276" rx="8" ry="12" fill="#b8584a"/><ellipse cx="222" cy="276" rx="8" ry="12" fill="#b8584a"/>
    <g class="boca"><path d="M184 318 q24 26 48 0 z" fill="#8a2e2a"/><path d="M196 330 q12 8 24 0 q-12 -6 -24 0" fill="#ff7a8a"/></g>
    <!-- collar y moño -->
    <path d="M84 340 q126 64 252 0" stroke="#f08a3c" stroke-width="16" fill="none" stroke-linecap="round"/>
    <g transform="translate(210 372)"><path d="M0 0 l-40 -22 v44z" fill="#f08a3c" stroke="#c4612a" stroke-width="4" stroke-linejoin="round"/><path d="M0 0 l40 -22 v44z" fill="#f08a3c" stroke="#c4612a" stroke-width="4" stroke-linejoin="round"/><circle r="11" fill="#f7a35c" stroke="#c4612a" stroke-width="4"/>
      <circle cx="-22" cy="-6" r="3" fill="#fff"/><circle cx="-26" cy="8" r="3" fill="#fff"/><circle cx="22" cy="-6" r="3" fill="#fff"/><circle cx="26" cy="8" r="3" fill="#fff"/></g>
    <g class="brazoD"><ellipse cx="342" cy="300" rx="28" ry="40" fill="#8fd8b8" stroke="#4fae86" stroke-width="5"/><ellipse cx="342" cy="334" rx="20" ry="14" fill="#f2a06a"/></g>
  </g>`);
  return {g,x,y,s,nombre:'cerdito',ojos:[...g.querySelectorAll('.ojo')],ojoY:222,boca:g.querySelector('.boca'),bocaY:320,
          brazoD:g.querySelector('.brazoD'),brazoI:g.querySelector('.brazoI'),hD:[336,268],hI:[86,268]};
}
function crearMonedita(padre,x,y,s){
  const g=_nodoM(padre,`
  <defs><radialGradient id="mn_o" cx="36%" cy="30%" r="78%"><stop offset="0" stop-color="#fff6c4"/><stop offset=".5" stop-color="#f7c23a"/><stop offset="1" stop-color="#d0920f"/></radialGradient></defs>
  <g>
    <ellipse cx="210" cy="440" rx="100" ry="13" fill="rgba(0,0,0,.18)"/>
    <rect x="172" y="340" width="16" height="66" rx="8" fill="#c7860f"/><rect x="232" y="340" width="16" height="66" rx="8" fill="#c7860f"/>
    <path d="M146 426 q0-28 26-30 h22 v30z" fill="#e0603a"/><rect x="144" y="420" width="54" height="9" rx="4" fill="#9c3a1e"/>
    <path d="M226 426 v-30 h22 q26 2 26 30z" fill="#e0603a"/><rect x="222" y="420" width="54" height="9" rx="4" fill="#9c3a1e"/>
    <g class="brazoI"><path d="M94 250 q-34 4 -40 -34" stroke="#c7860f" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="54" cy="214" r="16" fill="#f7c23a" stroke="#c7860f" stroke-width="4"/></g>
    <g class="brazoD"><path d="M326 250 q34 4 40 -34" stroke="#c7860f" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="366" cy="214" r="16" fill="#f7c23a" stroke="#c7860f" stroke-width="4"/></g>
    <circle cx="210" cy="232" r="126" fill="#b97a0a"/>
    <circle cx="210" cy="224" r="126" fill="url(#mn_o)" stroke="#a86c06" stroke-width="7"/>
    <circle cx="210" cy="224" r="104" fill="none" stroke="#e0a21c" stroke-width="5"/>
    <ellipse cx="160" cy="150" rx="38" ry="20" fill="#fff" opacity=".6" transform="rotate(-30 160 150)"/>
    <path d="M210 120 l8 16 l18 3 l-13 12 l3 18 l-16 -9 l-16 9 l3 -18 l-13 -12 l18 -3z" fill="none" stroke="#b97a0a" stroke-width="4" stroke-linejoin="round"/>
    <path d="M150 190 q20 -12 40 -2" stroke="#8a5a1a" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M230 188 q20 -10 40 2" stroke="#8a5a1a" stroke-width="5" fill="none" stroke-linecap="round"/>
    ${_ojoMuse(170,224,20,true)}${_ojoMuse(250,224,20,true)}
    <ellipse cx="210" cy="256" rx="7" ry="5" fill="#c7860f"/>
    <ellipse cx="142" cy="264" rx="18" ry="10" fill="#ff8a6b" opacity=".6"/><ellipse cx="278" cy="264" rx="18" ry="10" fill="#ff8a6b" opacity=".6"/>
    <g class="boca"><path d="M190 272 q20 24 40 0 z" fill="#7a2e2a"/><path d="M200 282 q10 6 20 0 q-10 -6 -20 0" fill="#ff7a8a"/></g>
    <path d="M352 96 l7 18 l18 7 l-18 7 l-7 18 l-7-18 l-18-7 l18-7z" fill="#fff"/>
  </g>`);
  return {g,x,y,s,nombre:'monedita',ojos:[...g.querySelectorAll('.ojo')],ojoY:224,boca:g.querySelector('.boca'),bocaY:272,
          brazoD:g.querySelector('.brazoD'),brazoI:g.querySelector('.brazoI'),hD:[326,250],hI:[94,250]};
}
function crearTarjetita(padre,x,y,s){
  const g=_nodoM(padre,`
  <defs><linearGradient id="tt_r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9a7a"/><stop offset=".55" stop-color="#f2603f"/><stop offset="1" stop-color="#d4452a"/></linearGradient>
  <linearGradient id="tt_c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe38a"/><stop offset="1" stop-color="#c7860f"/></linearGradient></defs>
  <g>
    <ellipse cx="210" cy="440" rx="120" ry="13" fill="rgba(0,0,0,.18)"/>
    <rect x="154" y="330" width="18" height="70" rx="9" fill="#e8603f"/><rect x="248" y="330" width="18" height="70" rx="9" fill="#e8603f"/>
    <path d="M126 432 q0-34 28-38 h24 v38z" fill="#e8603f"/><rect x="124" y="424" width="58" height="10" rx="5" fill="#9c3a1e"/><rect x="152" y="392" width="28" height="8" rx="4" fill="#c4482a"/>
    <path d="M240 432 v-38 h24 q28 4 28 38z" fill="#e8603f"/><rect x="238" y="424" width="58" height="10" rx="5" fill="#9c3a1e"/><rect x="240" y="392" width="28" height="8" rx="4" fill="#c4482a"/>
    <g class="brazoI"><path d="M74 236 q-34 6 -38 -30" stroke="#e8603f" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="36" cy="202" r="16" fill="#f2785a"/></g>
    <g transform="rotate(-6 210 220)">
      <rect x="64" y="86" width="292" height="248" rx="40" fill="#b8391f"/>
      <rect x="64" y="78" width="292" height="248" rx="40" fill="url(#tt_r)" stroke="#b8391f" stroke-width="6"/>
      <ellipse cx="130" cy="118" rx="44" ry="18" fill="#fff" opacity=".35" transform="rotate(-12 130 118)"/>
      <rect x="92" y="122" width="58" height="44" rx="9" fill="url(#tt_c)" stroke="#8a5a00" stroke-width="3"/><path d="M92 144 h58 M121 122 v44" stroke="#8a5a00" stroke-width="3"/>
      <path d="M186 176 q24 -18 50 2" stroke="#6a2414" stroke-width="8" fill="none" stroke-linecap="round"/>
      <path d="M262 168 q24 2 42 20" stroke="#6a2414" stroke-width="8" fill="none" stroke-linecap="round"/>
      ${_ojoMuse(214,214,20,false)}${_ojoMuse(282,214,20,false)}
      <path d="M190 200 q24 -10 48 0" stroke="#d4452a" stroke-width="10" fill="none"/><path d="M258 200 q24 -10 48 0" stroke="#d4452a" stroke-width="10" fill="none"/>
      <ellipse cx="190" cy="256" rx="18" ry="10" fill="#ffc2b0" opacity=".9"/><ellipse cx="310" cy="256" rx="18" ry="10" fill="#ffc2b0" opacity=".9"/>
      <g class="boca"><path d="M226 256 q30 26 60 -6 q-30 12 -60 6z" fill="#6a2414"/><path d="M270 258 l6 12 l6 -14z" fill="#fff"/></g>
      <text x="320" y="306" text-anchor="end" font-size="22" font-weight="800" fill="#fff" opacity=".85" letter-spacing="3" font-family="Arial">**** MSI</text>
    </g>
    <g class="brazoD"><path d="M346 232 q36 -4 40 -46" stroke="#e8603f" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="386" cy="184" r="16" fill="#f2785a"/></g>
  </g>`);
  return {g,x,y,s,nombre:'tarjeton',ojos:[...g.querySelectorAll('.ojo')],ojoY:214,boca:g.querySelector('.boca'),bocaY:256,
          brazoD:g.querySelector('.brazoD'),brazoI:g.querySelector('.brazoI'),hD:[346,232],hI:[74,236]};
}
