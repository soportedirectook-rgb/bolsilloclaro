# -*- coding: utf-8 -*-
from plantilla import pagina, ACTUALIZADO, PROMO_APLICATIVO

RELACION_AGUINALDO = """<h2>Sigue leyendo</h2><div class="rejilla">
<a class="tarjeta" href="/guias/aguinaldo-2026.html"><span class="etiqueta">Guía</span><h3>Aguinaldo 2026: cuánto te toca, cuándo te lo pagan y cuánto ISR te quitan</h3></a>
<a class="tarjeta" href="/guias/que-hacer-con-el-aguinaldo.html"><span class="etiqueta">Guía</span><h3>Qué hacer con tu aguinaldo para no llegar en ceros a la cuesta de enero</h3></a>
</div>"""

AGUINALDO_JS = """<script>
function calcularAguinaldo(e){
  if(e) e.preventDefault();
  var tipo = document.getElementById('tipo').value;
  var sueldo = num('sueldo'), dias = num('dias'), trab = Math.min(num('trabajados'),365);
  if(sueldo<=0 || dias<=0 || trab<=0){ alertaCampos(); return; }
  var diario = tipo==='mensual' ? sueldo/30 : sueldo;
  var bruto = diario*dias*trab/365;
  var exento = Math.min(bruto, FISCAL.aguinaldoExentoUMA*FISCAL.umaDiaria);
  var gravado = bruto-exento;
  var ordinario = diario*30.4;
  var isr96 = isrMensual(ordinario+gravado)-isrMensual(ordinario);
  var prop = gravado/365*30.4;
  var dif = isrMensual(ordinario+prop)-isrMensual(ordinario);
  var isr174 = prop>0 ? gravado*(dif/prop) : 0;
  var menor = Math.min(isr96,isr174);
  document.getElementById('neto').textContent = pesos(bruto-menor);
  document.getElementById('r-diario').textContent = pesos(diario);
  document.getElementById('r-bruto').textContent = pesos(bruto);
  document.getElementById('r-exento').textContent = pesos(exento);
  document.getElementById('r-gravado').textContent = pesos(gravado);
  document.getElementById('r-isr96').textContent = pesos(isr96);
  document.getElementById('r-isr174').textContent = pesos(isr174);
  document.getElementById('r-neto96').textContent = pesos(bruto-isr96);
  document.getElementById('r-neto174').textContent = pesos(bruto-isr174);
  document.getElementById('resultado').classList.add('visible');
}
function alertaCampos(){ document.getElementById('error').textContent='Revisa que todos los campos tengan un número mayor a cero.'; }
document.getElementById('form-aguinaldo').addEventListener('submit', calcularAguinaldo);
</script>"""

def aguinaldo():
    cuerpo = f"""<div class="articulo">
  <div class="miga"><a href="/">Inicio</a> › Calculadoras</div>
  <h1>Calculadora de aguinaldo 2026 con ISR</h1>
  <div class="meta">Actualizada: {ACTUALIZADO} · UMA 2026 y tarifa ISR del Anexo 8 de la RMF 2026</div>
  <p>Calcula cuánto aguinaldo te corresponde por ley, qué parte está libre de impuestos y cuánto ISR te pueden retener. Te mostramos los dos métodos que puede usar tu patrón, para que sepas en qué rango debe quedar tu pago.</p>

  <form class="calc" id="form-aguinaldo">
    <div class="campos">
      <div class="campo"><label for="tipo">Tu sueldo es</label>
        <select id="tipo"><option value="mensual">Mensual (bruto)</option><option value="diario">Diario</option></select></div>
      <div class="campo"><label for="sueldo">Monto del sueldo ($)</label>
        <input id="sueldo" type="number" min="0" step="0.01" inputmode="decimal" placeholder="Ej. 12000" required>
        <small>Antes de impuestos, como viene en tu contrato.</small></div>
      <div class="campo"><label for="dias">Días de aguinaldo</label>
        <input id="dias" type="number" min="1" step="1" value="15" required>
        <small>La ley marca mínimo 15; tu empresa puede dar más.</small></div>
      <div class="campo"><label for="trabajados">Días trabajados en 2026</label>
        <input id="trabajados" type="number" min="1" max="365" step="1" value="365" required>
        <small>Si entraste este año, pon los días desde tu ingreso.</small></div>
    </div>
    <p id="error" class="nota" role="alert"></p>
    <button class="boton" type="submit">Calcular mi aguinaldo</button>

    <div class="resultado" id="resultado" aria-live="polite">
      <div class="cifra-grande"><span>Recibirías aproximadamente</span><strong id="neto">$0.00</strong></div>
      <table class="desglose">
        <tr><td>Salario diario</td><td id="r-diario"></td></tr>
        <tr><td>Aguinaldo bruto</td><td id="r-bruto"></td></tr>
        <tr><td>Parte exenta (30 UMA = $3,519.30)</td><td id="r-exento"></td></tr>
        <tr><td>Parte gravada</td><td id="r-gravado"></td></tr>
        <tr><td>ISR · método art. 96 LISR</td><td id="r-isr96"></td></tr>
        <tr><td>ISR · método art. 174 RLISR</td><td id="r-isr174"></td></tr>
        <tr class="total"><td>Neto con método art. 96</td><td id="r-neto96"></td></tr>
        <tr class="total"><td>Neto con método art. 174</td><td id="r-neto174"></td></tr>
      </table>
      <p class="nota">La cifra grande usa el método que te retiene menos. Tu patrón elige el método; los dos son legales. Es una estimación: no considera subsidio para el empleo ni otras percepciones del mes.</p>
    </div>
  </form>

  <div class="anuncio"></div>

  <h2>Cómo hace la cuenta esta calculadora</h2>
  <ol>
    <li><strong>Salario diario.</strong> Si das tu sueldo mensual, lo dividimos entre 30.</li>
    <li><strong>Aguinaldo bruto.</strong> Salario diario × días de aguinaldo × (días trabajados ÷ 365).</li>
    <li><strong>Parte exenta.</strong> Hasta 30 veces la UMA diaria no paga ISR. Con la UMA 2026 de $117.31, son $3,519.30.</li>
    <li><strong>ISR de la parte gravada.</strong> Lo calculamos con los dos procedimientos permitidos (ver abajo).</li>
  </ol>

  <h2>¿Por qué hay dos métodos de ISR?</h2>
  <p><strong>Método del artículo 96 de la Ley del ISR.</strong> El patrón suma la parte gravada del aguinaldo a tu sueldo del mes y calcula el impuesto de todo junto. La diferencia contra el ISR de tu sueldo normal es lo que se retiene por el aguinaldo. Como la suma te sube de renglón en la tarifa, a veces la retención sale más alta.</p>
  <p><strong>Método del artículo 174 del Reglamento.</strong> En lugar de sumar todo de golpe, reparte el aguinaldo gravado como si lo cobraras a lo largo del año, obtiene una tasa y la aplica. Con sueldos bajos o medios suele resultar en menos retención; con sueldos altos los dos se parecen.</p>
  <div class="caja"><p><strong>Tip de quien ha hecho nóminas:</strong> si te retuvieron de más, no lo pierdes. En tu declaración anual se recalcula todo el impuesto del año y, si pagaste de más, puedes pedir el saldo a favor.</p></div>

  <h2>Preguntas frecuentes</h2>
  <h3>¿Cuándo me tienen que pagar el aguinaldo?</h3>
  <p>A más tardar el 20 de diciembre, según el artículo 87 de la Ley Federal del Trabajo.</p>
  <h3>¿Me toca aguinaldo si renuncié o me despidieron?</h3>
  <p>Sí. Te corresponde la parte proporcional a los días que trabajaste en el año, y debe venir incluida en tu finiquito.</p>
  <h3>¿Si gano el salario mínimo también me quitan ISR?</h3>
  <p>El salario mínimo en sí no paga ISR, pero si tu aguinaldo supera los $3,519.30, la parte que exceda sí es gravable. Con montos chicos la retención es muy baja.</p>

  {PROMO_APLICATIVO}
  {RELACION_AGUINALDO}
</div>"""
    faq = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"¿Cuándo me tienen que pagar el aguinaldo?","acceptedAnswer":{"@type":"Answer","text":"A más tardar el 20 de diciembre, según el artículo 87 de la Ley Federal del Trabajo."}},
{"@type":"Question","name":"¿Cuánto aguinaldo está exento de ISR en 2026?","acceptedAnswer":{"@type":"Answer","text":"Hasta 30 UMA diarias: $3,519.30 con la UMA 2026 de $117.31."}},
{"@type":"Question","name":"¿Me toca aguinaldo si renuncié?","acceptedAnswer":{"@type":"Answer","text":"Sí, la parte proporcional a los días trabajados en el año, incluida en el finiquito."}}]}</script>"""
    return pagina("Calculadora de aguinaldo 2026 con ISR (México)",
                  "Calcula tu aguinaldo 2026: monto bruto, parte exenta de ISR (30 UMA = $3,519.30), retención por los dos métodos legales y neto a recibir.",
                  "/calculadoras/aguinaldo.html", cuerpo, activo="aguinaldo", scripts=AGUINALDO_JS, extra_head=faq)


SUELDO_JS = """<script>
document.getElementById('form-sueldo').addEventListener('submit', function(e){
  e.preventDefault();
  var m = num('mensual');
  if(m<=0){ document.getElementById('error').textContent='Escribe tu sueldo mensual bruto.'; return; }
  document.getElementById('error').textContent='';
  var diario = m/30;
  var minimo = diario <= FISCAL.salarioMinimo + 0.005;
  var isr = isrMensual(m);
  var subsidio = (m <= FISCAL.subsidioLimite) ? Math.min(FISCAL.subsidioMensual, isr) : 0;
  var isrNeto = minimo ? 0 : isr - subsidio;
  var imss = 0;
  if(!minimo && document.getElementById('imss').checked){
    var sbc = Math.min(diario*FISCAL.factorIntegracion, FISCAL.topeSBC_UMA*FISCAL.umaDiaria);
    imss = sbc*30.4*FISCAL.imssObreroFijo + Math.max(0, sbc-3*FISCAL.umaDiaria)*30.4*FISCAL.imssObreroExcedente;
  }
  var neto = m - isrNeto - imss;
  document.getElementById('neto').textContent = pesos(neto);
  document.getElementById('r-bruto').textContent = pesos(m);
  document.getElementById('r-isr').textContent = '-' + pesos(minimo?0:isr);
  document.getElementById('r-sub').textContent = '+' + pesos(minimo?0:subsidio);
  document.getElementById('r-imss').textContent = '-' + pesos(imss);
  document.getElementById('r-neto').textContent = pesos(neto);
  document.getElementById('r-quincena').textContent = pesos(neto/2);
  document.getElementById('r-tasa').textContent = (m>0 ? ((isrNeto+imss)/m*100).toFixed(2) : '0.00') + ' %';
  document.getElementById('msg-min').style.display = minimo ? 'block' : 'none';
  document.getElementById('resultado').classList.add('visible');
});
</script>"""

def sueldo():
    cuerpo = f"""<div class="articulo">
  <div class="miga"><a href="/">Inicio</a> › Calculadoras</div>
  <h1>Calculadora de sueldo neto 2026: ISR, subsidio e IMSS</h1>
  <div class="meta">Actualizada: {ACTUALIZADO} · Tarifa ISR mensual 2026, subsidio para el empleo 2026 y cuotas IMSS del trabajador</div>
  <p>Escribe tu sueldo mensual bruto y te decimos cuánto te debería llegar realmente después de ISR e IMSS. Sirve para revisar tu recibo de nómina o para comparar una oferta de trabajo.</p>

  <form class="calc" id="form-sueldo">
    <div class="campos">
      <div class="campo"><label for="mensual">Sueldo mensual bruto ($)</label>
        <input id="mensual" type="number" min="0" step="0.01" inputmode="decimal" placeholder="Ej. 18000" required>
        <small>El que aparece en tu contrato, antes de descuentos.</small></div>
    </div>
    <label class="check"><input type="checkbox" id="imss" checked> Descontar cuota obrera del IMSS (trabajador asalariado registrado)</label>
    <p id="error" class="nota" role="alert"></p>
    <button class="boton" type="submit">Calcular sueldo neto</button>

    <div class="resultado" id="resultado" aria-live="polite">
      <div class="cifra-grande"><span>Sueldo neto mensual estimado</span><strong id="neto">$0.00</strong></div>
      <p class="caja" id="msg-min" style="display:none">Con el salario mínimo no se retiene ISR y el patrón cubre tu cuota del IMSS.</p>
      <table class="desglose">
        <tr><td>Sueldo bruto</td><td id="r-bruto"></td></tr>
        <tr><td>ISR según tarifa mensual</td><td id="r-isr"></td></tr>
        <tr><td>Subsidio para el empleo</td><td id="r-sub"></td></tr>
        <tr><td>Cuota obrera IMSS</td><td id="r-imss"></td></tr>
        <tr class="total"><td>Neto al mes</td><td id="r-neto"></td></tr>
        <tr><td>Neto por quincena</td><td id="r-quincena"></td></tr>
        <tr><td>Porcentaje total de descuentos</td><td id="r-tasa"></td></tr>
      </table>
      <p class="nota">Estimación para un trabajador con prestaciones mínimas de ley (factor de integración 1.0493). No incluye Infonavit, Fonacot, caja de ahorro, pensión alimenticia ni otras deducciones particulares.</p>
    </div>
  </form>

  <div class="anuncio"></div>

  <h2>Qué se descuenta de tu sueldo</h2>
  <h3>1. ISR</h3>
  <p>Tu patrón retiene el impuesto con la tarifa mensual del artículo 96 de la Ley del ISR. Busca el renglón donde cae tu sueldo, resta el límite inferior, multiplica el excedente por el porcentaje y le suma la cuota fija. Por ejemplo, con $30,000 al mes el ISR es de unos $4,519.65.</p>
  <h3>2. Subsidio para el empleo</h3>
  <p>Si ganas hasta $11,492.66 al mes, en 2026 se te resta un subsidio de hasta $535.65 del ISR (15.02% de la UMA mensual). Desde 2024 el subsidio solo reduce el impuesto: ya no se entrega como dinero adicional cuando es mayor que el ISR.</p>
  <h3>3. IMSS (cuota obrera)</h3>
  <p>Es tu aportación a la seguridad social: enfermedad y maternidad, invalidez y vida, y cesantía y vejez. Se calcula sobre tu salario base de cotización (tu salario diario integrado con prestaciones) y suele rondar entre 2.4% y 2.8% de tu sueldo.</p>

  <h2>Tarifa mensual de ISR 2026</h2>
  <table>
    <tr><th>Límite inferior</th><th>Cuota fija</th><th>% sobre excedente</th></tr>
    <tr><td>$0.01</td><td>$0.00</td><td>1.92%</td></tr>
    <tr><td>$844.60</td><td>$16.22</td><td>6.40%</td></tr>
    <tr><td>$7,168.52</td><td>$420.95</td><td>10.88%</td></tr>
    <tr><td>$12,598.03</td><td>$1,011.68</td><td>16.00%</td></tr>
    <tr><td>$14,644.65</td><td>$1,339.14</td><td>17.92%</td></tr>
    <tr><td>$17,533.64</td><td>$1,856.84</td><td>21.36%</td></tr>
    <tr><td>$35,362.84</td><td>$5,665.16</td><td>23.52%</td></tr>
    <tr><td>$55,736.69</td><td>$10,457.09</td><td>30.00%</td></tr>
    <tr><td>$106,410.51</td><td>$25,659.23</td><td>32.00%</td></tr>
    <tr><td>$141,880.67</td><td>$37,009.69</td><td>34.00%</td></tr>
    <tr><td>$425,642.00</td><td>$133,488.54</td><td>35.00%</td></tr>
  </table>
  <p class="nota">Fuente: Anexo 8 de la Resolución Miscelánea Fiscal 2026, publicado en el DOF el 28 de diciembre de 2025.</p>

  <h2>Sigue leyendo</h2><div class="rejilla">
  <a class="tarjeta" href="/guias/recibo-de-nomina.html"><span class="etiqueta">Guía</span><h3>Cómo leer tu recibo de nómina sin perderte</h3></a>
  <a class="tarjeta" href="/calculadoras/aguinaldo.html"><span class="etiqueta">Calculadora</span><h3>Calcula tu aguinaldo 2026</h3></a>
  </div>
</div>"""
    return pagina("Calculadora de sueldo neto 2026 (ISR, subsidio e IMSS)",
                  "Calcula tu sueldo neto mensual y quincenal 2026 en México: ISR con la tarifa del Anexo 8, subsidio para el empleo y cuota obrera del IMSS.",
                  "/calculadoras/sueldo-neto.html", cuerpo, activo="sueldo", scripts=SUELDO_JS)


AHORRO_JS = """<script>
document.getElementById('form-ahorro').addEventListener('submit', function(e){
  e.preventDefault();
  var cap = num('capital'), apo = num('aporte'), tasa = num('tasa')/100, anios = Math.round(num('anios'));
  var ret = document.getElementById('retencion').checked;
  if((cap<=0 && apo<=0) || tasa<0 || anios<=0){ document.getElementById('error').textContent='Escribe un monto inicial o un ahorro mensual, la tasa y el plazo.'; return; }
  document.getElementById('error').textContent='';
  if(anios>50) anios=50;
  var saldo = cap, aportado = cap, intereses = 0, retenido = 0, filas = '';
  for(var a=1; a<=anios; a++){
    for(var m=0; m<12; m++){
      var interes = saldo*tasa/12;
      var r = ret ? Math.min(interes, saldo*FISCAL.retencionIntereses/12) : 0;
      saldo += interes - r + apo; aportado += apo; intereses += interes; retenido += r;
    }
    filas += '<tr><td>Año '+a+'</td><td>'+pesos(aportado)+'</td><td>'+pesos(intereses-retenido)+'</td><td>'+pesos(saldo)+'</td></tr>';
  }
  document.getElementById('final').textContent = pesos(saldo);
  document.getElementById('r-aportado').textContent = pesos(aportado);
  document.getElementById('r-intereses').textContent = pesos(intereses);
  document.getElementById('r-retenido').textContent = '-' + pesos(retenido);
  document.getElementById('r-final').textContent = pesos(saldo);
  document.getElementById('tabla').innerHTML = '<tr><th>Periodo</th><th>Aportado</th><th>Intereses netos</th><th>Saldo</th></tr>'+filas;
  document.getElementById('resultado').classList.add('visible');
});
</script>"""

def ahorro():
    cuerpo = f"""<div class="articulo">
  <div class="miga"><a href="/">Inicio</a> › Calculadoras</div>
  <h1>Calculadora de ahorro e interés compuesto</h1>
  <div class="meta">Actualizada: {ACTUALIZADO} · Incluye la retención de ISR sobre intereses de 2026 (0.90% anual)</div>
  <p>Descubre cuánto puede crecer tu dinero si lo dejas trabajando en una cuenta o inversión con rendimiento. Pon lo que tienes hoy, lo que puedes ahorrar cada mes y la tasa anual que te ofrecen.</p>

  <form class="calc" id="form-ahorro">
    <div class="campos">
      <div class="campo"><label for="capital">Monto inicial ($)</label><input id="capital" type="number" min="0" step="0.01" value="10000"></div>
      <div class="campo"><label for="aporte">Ahorro mensual ($)</label><input id="aporte" type="number" min="0" step="0.01" value="1000"></div>
      <div class="campo"><label for="tasa">Tasa anual (%)</label><input id="tasa" type="number" min="0" step="0.01" value="9">
        <small>Usa la GAT nominal o tasa anual que publica la institución.</small></div>
      <div class="campo"><label for="anios">Plazo (años)</label><input id="anios" type="number" min="1" max="50" step="1" value="5"></div>
    </div>
    <label class="check"><input type="checkbox" id="retencion" checked> Aplicar retención provisional de ISR (0.90% anual sobre el capital)</label>
    <p id="error" class="nota" role="alert"></p>
    <button class="boton" type="submit">Calcular</button>

    <div class="resultado" id="resultado" aria-live="polite">
      <div class="cifra-grande"><span>Tendrías al final del plazo</span><strong id="final">$0.00</strong></div>
      <table class="desglose">
        <tr><td>Total que aportaste</td><td id="r-aportado"></td></tr>
        <tr><td>Intereses generados</td><td id="r-intereses"></td></tr>
        <tr><td>ISR retenido</td><td id="r-retenido"></td></tr>
        <tr class="total"><td>Saldo final</td><td id="r-final"></td></tr>
      </table>
      <div style="overflow-x:auto"><table class="desglose" id="tabla" style="margin-top:16px"></table></div>
      <p class="nota">Supone capitalización mensual, tasa fija durante todo el plazo y ahorro depositado al final de cada mes. Las tasas reales cambian con el tiempo. No considera inflación.</p>
    </div>
  </form>

  <div class="anuncio"></div>

  <h2>Qué es el interés compuesto</h2>
  <p>Cuando tu dinero genera intereses y esos intereses se quedan en la cuenta, el siguiente mes ganas intereses sobre una cantidad mayor. Ese efecto bola de nieve es el interés compuesto. En plazos cortos casi no se nota; en plazos de 5, 10 o 20 años es lo que más pesa.</p>
  <h2>La retención de ISR en 2026</h2>
  <p>En 2026 bancos, SOFIPOs y casas de bolsa retienen de forma provisional 0.90% anual sobre el capital que te genera intereses (en 2025 era 0.50%). Es un pago anticipado: en tu declaración anual se calcula el impuesto real sobre tus intereses reales y, si te retuvieron de más, puede salirte saldo a favor.</p>
  <div class="caja aviso"><p><strong>Antes de elegir dónde ahorrar</strong>, revisa que la institución esté autorizada y supervisada por la CNBV y cuánto protege su seguro de depósitos. Te lo explicamos en <a href="/guias/sofipos.html">nuestra guía de SOFIPOs</a>.</p></div>

  <h2>Sigue leyendo</h2><div class="rejilla">
  <a class="tarjeta" href="/guias/interes-compuesto-gat.html"><span class="etiqueta">Guía</span><h3>GAT nominal, GAT real e interés compuesto: cómo comparar rendimientos</h3></a>
  <a class="tarjeta" href="/guias/sofipos.html"><span class="etiqueta">Guía</span><h3>SOFIPOs: qué son, qué tan seguras son y cómo elegir una</h3></a>
  </div>
</div>"""
    return pagina("Calculadora de ahorro e interés compuesto (México 2026)",
                  "Calcula cuánto crece tu ahorro con interés compuesto, aportaciones mensuales y la retención de ISR sobre intereses 2026 (0.90%).",
                  "/calculadoras/ahorro.html", cuerpo, activo="ahorro", scripts=AHORRO_JS)


REGLA_JS = """<script>
(function(){
  // [id, nombre, recorte máximo sugerido, grupo]
  var CATS = [
    ['antojos','Comida fuera y antojos',0.50,'flex'],
    ['salidas','Entretenimiento y salidas',0.40,'flex'],
    ['suscripciones','Suscripciones',0.50,'flex'],
    ['compras','Ropa y compras',0.50,'flex'],
    ['otros','Otros gastos',0.30,'flex'],
    ['super','Súper y despensa',0.10,'base'],
    ['servicios','Luz, agua, gas, teléfono e internet',0.10,'base'],
    ['transporte','Transporte',0.10,'base'],
    ['vivienda','Renta o hipoteca',0,'fijo'],
    ['salud','Salud',0,'fijo'],
    ['educacion','Educación y cuidado de hijos',0,'fijo']
  ];
  function $(id){ return document.getElementById(id); }
  function val(id){ return Math.max(0, num(id)); }
  function fila(c){ return '<tr' + (c[4] ? ' class="total"' : '') + '><td>' + c[0] + '</td><td>' + c[1] + '</td><td>' + c[2] + '</td><td>' + c[3] + '</td></tr>'; }
  function m(n){ return n.toLocaleString('es-MX', {style:'currency', currency:'MXN', maximumFractionDigits:0, minimumFractionDigits:0}); }
  function pct(x, ing){ return Math.round(x / ing * 100) + '%'; }
  function meses(n){ return n === 1 ? '1 mes' : n + ' meses'; }

  $('form-regla').addEventListener('submit', function(e){
    e.preventDefault();
    var ing = val('ingreso'), meta = val('meta'), ya = val('ahorrado'), plazo = Math.floor(val('plazo')), deudas = val('deudas');
    var gastos = CATS.map(function(c){ return {id:c[0], nombre:c[1], max:c[2], grupo:c[3], hoy:val(c[0]), recorte:0}; });
    var vida = gastos.reduce(function(s,g){ return s + g.hoy; }, 0);
    var res = $('resultado');
    if (ing <= 0 || meta <= 0 || plazo < 1 || vida <= 0) {
      $('error').textContent = 'Escribe tu ingreso mensual, al menos un gasto, el monto de tu meta y en cuántos meses la quieres.';
      res.classList.remove('visible'); return;
    }
    $('error').textContent = '';
    var falta = Math.max(0, meta - ya);
    var necesario = falta / plazo;
    var libre = ing - vida - deudas;
    var porCubrir = Math.max(0, necesario - libre);

    // Recorta primero lo flexible y, solo si no basta, un poco de lo básico
    ['flex','base'].forEach(function(grupo){
      var lista = gastos.filter(function(g){ return g.grupo === grupo; });
      var posible = lista.reduce(function(s,g){ return s + g.hoy * g.max; }, 0);
      if (porCubrir <= 0 || posible <= 0) return;
      var parte = Math.min(1, porCubrir / posible);
      lista.forEach(function(g){ g.recorte = g.hoy * g.max * parte; });
      porCubrir -= posible * parte;
    });
    var recorte = gastos.reduce(function(s,g){ return s + g.recorte; }, 0);
    var libreNuevo = libre + recorte;
    var alcanza = libreNuevo + 0.005 >= necesario;
    var aporte = alcanza ? Math.max(necesario, 0) : Math.max(libreNuevo, 0);

    var titulo, cifra, texto;
    if (falta === 0) {
      titulo = 'Tu meta ya está cubierta'; cifra = pesos(ya);
      texto = 'Lo que ya tienes ahorrado alcanza para tu meta.';
    } else if (libre >= necesario) {
      titulo = 'Sí te alcanza. Aparta cada mes'; cifra = pesos(necesario);
      texto = 'Con tus gastos de hoy llegas en ' + meses(plazo) + '. Apártalo el día que recibes tu ingreso, antes de gastar.';
    } else if (alcanza) {
      titulo = 'Sí llegas, ajustando tus gastos. Aparta cada mes'; cifra = pesos(necesario);
      texto = 'Necesitas liberar ' + pesos(recorte) + ' al mes. Abajo ves de dónde.';
    } else if (libreNuevo > 0) {
      var real = Math.ceil(falta / libreNuevo);
      titulo = 'En ' + meses(plazo) + ' no alcanza. Con los ajustes llegas en'; cifra = meses(real);
      texto = 'Ahorrando ' + pesos(libreNuevo) + ' al mes. Para lograrlo en ' + meses(plazo) + ' te faltarían ' + pesos(necesario - libreNuevo) + ' más cada mes, con ingreso extra o bajando la meta a ' + pesos(ya + libreNuevo * plazo) + '.';
    } else {
      titulo = 'Primero hay que dejar de gastar de más'; cifra = pesos(-libreNuevo) + ' al mes';
      texto = 'Aun con los ajustes, tus gastos y pagos superan tu ingreso. Revisa tus gastos fijos, busca un ingreso extra o habla con tu acreedor para bajar tus pagos antes de fijar la meta.';
    }
    $('r-titulo').textContent = titulo;
    $('r-cifra').textContent = cifra;
    $('r-texto').textContent = texto;

    var vidaN = vida - recorte, ahorroH = Math.max(libre, 0), ahorroN = Math.max(libreNuevo, 0);
    $('t-regla').innerHTML =
      '<tr><th>Destino</th><th>La regla</th><th>Hoy</th><th>Con el plan</th></tr>' +
      fila(['Gastos de vida (70%)', m(ing*0.7), m(vida) + '<br><small>' + pct(vida,ing) + '</small>', m(vidaN) + '<br><small>' + pct(vidaN,ing) + '</small>']) +
      fila(['Ahorro y meta (20%)', m(ing*0.2), m(ahorroH) + '<br><small>' + pct(ahorroH,ing) + '</small>', m(ahorroN) + '<br><small>' + pct(ahorroN,ing) + '</small>']) +
      fila(['Deudas o extra (10%)', m(ing*0.1), m(deudas) + '<br><small>' + pct(deudas,ing) + '</small>', m(deudas) + '<br><small>' + pct(deudas,ing) + '</small>']);

    var filas = gastos.filter(function(g){ return g.recorte >= 0.005; });
    $('bloque-ajustes').style.display = filas.length ? '' : 'none';
    function f3(a,b,c,total){ return '<tr' + (total ? ' class="total"' : '') + '><td>' + a + '</td><td>' + b + '</td><td>' + c + '</td></tr>'; }
    $('t-ajustes').innerHTML = '<tr><th>Gasto</th><th>Propuesto</th><th>Liberas</th></tr>' +
      filas.map(function(g){ return f3(g.nombre, m(g.hoy - g.recorte) + '<br><small>hoy ' + m(g.hoy) + '</small>', m(g.recorte)); }).join('') +
      f3('Total al mes', '', m(recorte), true);

    var avisos = [];
    if (libre < 0) avisos.push('Hoy gastas ' + pesos(-libre) + ' más de lo que ganas cada mes.');
    if (vida > ing*0.7) avisos.push('Tus gastos de vida usan ' + pct(vida,ing) + ' de tu ingreso; la regla sugiere no pasar de 70%.');
    if (deudas > ing*0.1) avisos.push('Tus deudas se llevan ' + pct(deudas,ing) + ' de tu ingreso, más del 10%. No dejes de pagarlas; evita contratar otra y abona primero a la de tasa más alta.');
    if (deudas === 0) avisos.push('Sin deudas, tu 10% puede ir a un fondo para emergencias o sumarse a la meta.');
    if (aporte > ing*0.2 + 0.005) avisos.push('Tu meta pide más del 20% de tu ingreso. Se puede, pero un plazo más largo sería más fácil de sostener.');
    $('r-avisos').innerHTML = avisos.map(function(a){ return '<li>' + a + '</li>'; }).join('');
    res.classList.add('visible');
    res.scrollIntoView({behavior:'smooth', block:'start'});
  });
})();
</script>"""


def regla_70_20_10():
    def campo(i, etiqueta, ayuda="", extra='step="0.01"', minimo=0):
        nota = f"<small>{ayuda}</small>" if ayuda else ""
        return f'<div class="campo"><label for="{i}">{etiqueta}</label><input id="{i}" type="number" inputmode="decimal" min="{minimo}" {extra}>{nota}</div>'
    flex = "".join([campo("antojos", "Comida fuera y antojos ($)"), campo("salidas", "Entretenimiento y salidas ($)"),
                    campo("suscripciones", "Suscripciones ($)"), campo("compras", "Ropa y compras ($)"), campo("otros", "Otros gastos ($)")])
    base = "".join([campo("vivienda", "Renta o hipoteca ($)"), campo("super", "Súper y despensa ($)"),
                    campo("servicios", "Servicios ($)", "Luz, agua, gas, teléfono e internet."), campo("transporte", "Transporte ($)"),
                    campo("salud", "Salud ($)"), campo("educacion", "Educación y cuidado de hijos ($)")])
    cuerpo = f"""<div class="articulo">
  <div class="miga"><a href="/">Inicio</a> › Calculadoras</div>
  <h1>Regla 70-20-10: plan para alcanzar tu meta</h1>
  <p>Divide tu ingreso en tres partes: <strong>70&nbsp;%</strong> para tus gastos de vida, <strong>20&nbsp;%</strong> para ahorrar hacia tus metas y <strong>10&nbsp;%</strong> para pagar deudas (si no tienes, para emergencias o un extra). Escribe lo que ganas y lo que gastas, y te decimos si llegas a tu meta y qué ajustar.</p>

  <style>.regla-tabla{{font-size:.76rem;width:100%;margin:8px 0}}.regla-tabla td,.regla-tabla th{{padding:6px 3px;white-space:nowrap;text-align:right;line-height:1.35}}.regla-tabla td:first-child,.regla-tabla th:first-child{{text-align:left;white-space:normal}}.regla-tabla th{{white-space:normal}}</style>
  <form class="calc" id="form-regla" novalidate>
    <h3>1. Tu ingreso y tu meta</h3>
    <div class="campos">
      {campo("ingreso", "Ingreso mensual ($)", "Lo que recibes, ya sin impuestos.")}
      {campo("meta", "Monto de tu meta ($)", "Viaje, enganche, fondo de emergencias…")}
      {campo("plazo", "¿En cuántos meses?", "", 'step="1"', 1)}
      {campo("ahorrado", "Ya tengo ahorrado ($)", "Opcional.")}
    </div>
    <h3>2. Gastos al mes que puedes ajustar</h3>
    <div class="campos">{flex}</div>
    <h3>3. Gastos básicos al mes</h3>
    <div class="campos">{base}</div>
    <h3>4. Deudas</h3>
    <div class="campos">{campo("deudas", "Pagos de deudas al mes ($)", "Tarjetas y préstamos. No incluyas la hipoteca.")}</div>
    <p id="error" class="nota" role="alert"></p>
    <button class="boton" type="submit">Ver mi plan</button>

    <div class="resultado" id="resultado" aria-live="polite">
      <div class="cifra-grande"><span id="r-titulo"></span><strong id="r-cifra"></strong></div>
      <p id="r-texto"></p>
      <h3>Tu ingreso frente a la regla</h3>
      <div style="overflow-x:auto"><table class="desglose regla-tabla" id="t-regla"></table></div>
      <div id="bloque-ajustes"><h3>Gastos que conviene ajustar</h3>
        <div style="overflow-x:auto"><table class="desglose regla-tabla" id="t-ajustes"></table></div></div>
      <ul id="r-avisos"></ul>
      <p class="nota">Los recortes son una propuesta: primero lo flexible (hasta la mitad de cada rubro) y, si no basta, hasta 10&nbsp;% del súper, servicios y transporte. No se tocan renta, salud, educación ni tus pagos de deudas. No considera rendimientos ni inflación. Lo que escribes no se envía ni se guarda.</p>
      <p><a class="boton" href="/app/">Dar seguimiento en la app gratis</a></p>
    </div>
  </form>

  <div class="anuncio"></div>

  <h2>Cómo usar la regla</h2>
  <p>La regla 70-20-10 es una guía, no una ley: si hoy tus gastos pasan del 70&nbsp;%, baja unos puntos cada mes en lugar de cambiar todo de golpe. Aparta el ahorro el mismo día que recibes tu ingreso y revisa el plan cuando cambien tus ingresos o gastos.</p>
  <h2>Sigue leyendo</h2><div class="rejilla">
  <a class="tarjeta" href="/calculadoras/ahorro.html"><span class="etiqueta">Calculadora</span><h3>Ahorro e interés compuesto: cuánto crece lo que apartas</h3></a>
  <a class="tarjeta" href="/guias/salir-de-deudas-de-tarjeta.html"><span class="etiqueta">Guía</span><h3>Cómo salir de deudas de tarjeta</h3></a>
  </div>
</div>"""
    return pagina("Regla 70-20-10: calcula cómo alcanzar tu meta de ahorro",
                  "Escribe tu ingreso y tus gastos y calcula con la regla 70-20-10 cuánto ahorrar cada mes y qué gastos ajustar para alcanzar tu meta.",
                  "/calculadoras/regla-70-20-10.html", cuerpo, activo="", scripts=REGLA_JS)


UTIL_JS = """function m(n){ return n.toLocaleString('es-MX', {style:'currency', currency:'MXN', maximumFractionDigits:0, minimumFractionDigits:0}); }
  function $(id){ return document.getElementById(id); }
  function v(id){ return Math.max(0, num(id)); }
  function plazo(n){ var a = Math.floor(n/12), r = n%12, t = []; if(a) t.push(a + (a===1?' año':' años')); if(r) t.push(r + (r===1?' mes':' meses')); return t.join(' y ') || '0 meses'; }
  function mostrar(){ $('error').textContent=''; $('resultado').classList.add('visible'); $('resultado').scrollIntoView({behavior:'smooth', block:'start'}); }
  function fallo(t){ $('error').textContent=t; $('resultado').classList.remove('visible'); }"""

DEUDAS_JS = """<script>
(function(){
  """ + UTIL_JS + """
  function simular(deudas, extra, iva, orden){
    var d = deudas.map(function(x){ return {n:x.n, s:x.s, t:x.t, p:x.p, fin:0}; });
    var bolsa = d.reduce(function(a,x){ return a + x.p; }, 0) + extra, interes = 0, mes = 0;
    var cola = d.slice().sort(orden);
    while (d.some(function(x){ return x.s > 0.005; })) {
      if (++mes > 600) return null;
      var resto = bolsa;
      d.forEach(function(x){
        if (x.s <= 0.005) return;
        var i = x.s * x.t / 1200 * (iva ? 1.16 : 1); interes += i; x.s += i;
        var pago = Math.min(x.p, x.s, resto); x.s -= pago; resto -= pago;
      });
      cola.forEach(function(x){
        if (x.s <= 0.005 || resto <= 0) return;
        var pago = Math.min(x.s, resto); x.s -= pago; resto -= pago;
      });
      d.forEach(function(x){ if (x.s <= 0.005 && !x.fin) x.fin = mes; });
    }
    return {meses:mes, interes:interes, deudas:d, bolsa:bolsa};
  }
  $('form-deudas').addEventListener('submit', function(e){
    e.preventDefault();
    var deudas = [];
    for (var i=1; i<=6; i++) {
      var s = v('saldo'+i); if (s <= 0) continue;
      var p = v('pago'+i);
      if (p <= 0) return fallo('Escribe el pago mensual de la deuda ' + i + '.');
      var nombre = $('nombre'+i).value.trim().replace(/[<>&]/g,'') || ('Deuda ' + i);
      deudas.push({n:nombre, s:s, t:v('tasa'+i), p:p});
    }
    if (!deudas.length) return fallo('Escribe al menos una deuda con su saldo, tasa y pago mensual.');
    var extra = v('extra'), iva = $('iva').checked;
    var ava = simular(deudas, extra, iva, function(a,b){ return b.t - a.t || a.s - b.s; });
    var bola = simular(deudas, extra, iva, function(a,b){ return a.s - b.s || b.t - a.t; });
    if (!ava || !bola) return fallo('Con esos pagos las deudas no terminan en 50 años: los intereses se comen el abono. Aumenta el pago extra o negocia una tasa menor.');
    var ahorro = bola.interes - ava.interes;
    var total = deudas.reduce(function(a,x){ return a + x.s; }, 0);
    $('r-titulo').textContent = 'Quedas sin deudas en';
    $('r-cifra').textContent = plazo(ava.meses);
    $('r-texto').textContent = 'Debes ' + m(total) + '. Paga ' + m(ava.bolsa) + ' cada mes, en total, aunque vayas liquidando deudas: lo que se libera pasa a la siguiente.';
    $('t-metodos').innerHTML = '<tr><th>Método</th><th>Tiempo</th><th>Intereses</th></tr>' +
      '<tr><td>Avalancha (primero la tasa más alta)</td><td>' + plazo(ava.meses) + '</td><td>' + m(ava.interes) + '</td></tr>' +
      '<tr><td>Bola de nieve (primero el saldo más chico)</td><td>' + plazo(bola.meses) + '</td><td>' + m(bola.interes) + '</td></tr>';
    $('r-consejo').textContent = ahorro >= 1 ? 'Con avalancha pagas ' + m(ahorro) + ' menos de intereses. Si te motiva más cerrar pronto una deuda, bola de nieve también funciona.' : 'En tu caso los dos métodos cuestan casi lo mismo: elige el que más te motive.';
    var idx = ava.deudas.map(function(x,i){ return i; }).sort(function(a,b){ return ava.deudas[a].fin - ava.deudas[b].fin; });
    $('t-orden').innerHTML = '<tr><th>Deuda</th><th>Avalancha: mes</th><th>Bola de nieve: mes</th></tr>' +
      idx.map(function(i){ return '<tr><td>' + ava.deudas[i].n + '</td><td>' + ava.deudas[i].fin + '</td><td>' + bola.deudas[i].fin + '</td></tr>'; }).join('');
    mostrar();
  });
})();
</script>"""

MINIMO_JS = """<script>
(function(){
  """ + UTIL_JS + """
  // Circular 13/2011 de Banxico: el mayor entre 1.5% del saldo + intereses + IVA y 1.25% del límite
  function simular(saldo, limite, tasa, fijo){
    var s = saldo, mes = 0, interes = 0, total = 0, primero = 0;
    while (s > 0.005) {
      if (++mes > 600) return null;
      var i = s * tasa / 1200 * 1.16;
      var min = Math.min(Math.max(0.015*s + i, 0.0125*limite), s + i);
      var pago = Math.min(Math.max(min, fijo), s + i);
      if (mes === 1) primero = pago;
      s += i - pago; interes += i; total += pago;
    }
    return {meses:mes, interes:interes, total:total, primero:primero};
  }
  $('form-minimo').addEventListener('submit', function(e){
    e.preventDefault();
    var saldo = v('saldo'), limite = v('limite'), tasa = v('tasa'), fijo = v('fijo');
    if (saldo <= 0 || limite <= 0 || tasa <= 0) return fallo('Escribe tu saldo, tu límite de crédito y la tasa anual.');
    var min = simular(saldo, limite, tasa, 0);
    if (!min) return fallo('Con esos datos la deuda no termina en 50 años pagando el mínimo.');
    var sugerido = fijo > 0 ? fijo : Math.ceil(min.primero * 2 / 10) * 10;
    var otro = simular(saldo, limite, tasa, sugerido);
    $('r-titulo').textContent = 'Pagando solo el mínimo terminas en';
    $('r-cifra').textContent = plazo(min.meses);
    $('r-texto').textContent = 'Tu primer pago mínimo sería de ' + m(min.primero) + ' y va bajando cada mes; por eso la deuda dura tanto.';
    $('t-comp').innerHTML = '<tr><th></th><th>Solo el mínimo</th><th>' + m(sugerido) + ' al mes</th></tr>' +
      '<tr><td>Tiempo</td><td>' + plazo(min.meses) + '</td><td>' + plazo(otro.meses) + '</td></tr>' +
      '<tr><td>Intereses e IVA</td><td>' + m(min.interes) + '</td><td>' + m(otro.interes) + '</td></tr>' +
      '<tr class="total"><td>Total que pagas</td><td>' + m(min.total) + '</td><td>' + m(otro.total) + '</td></tr>';
    var ahorro = min.interes - otro.interes;
    $('r-consejo').textContent = ahorro >= 1 ? 'Pagando ' + m(sugerido) + ' fijos ahorras ' + m(ahorro) + ' y terminas ' + plazo(min.meses - otro.meses) + ' antes.' : 'Ese pago no supera al mínimo. Prueba con una cantidad mayor.';
    mostrar();
  });
})();
</script>"""


def _campo(i, etiqueta, ayuda="", valor="", tipo="number"):
    nota = f"<small>{ayuda}</small>" if ayuda else ""
    extra = 'inputmode="decimal" min="0" step="0.01"' if tipo == "number" else 'maxlength="30"'
    return f'<div class="campo"><label for="{i}">{etiqueta}</label><input id="{i}" type="{tipo}" {extra} value="{valor}">{nota}</div>'


def plan_deudas():
    def bloque(n):
        campos = (_campo(f"nombre{n}", "Nombre", tipo="text") + _campo(f"saldo{n}", "Cuánto debes ($)")
                  + _campo(f"tasa{n}", "Tasa anual (%)") + _campo(f"pago{n}", "Pago al mes ($)"))
        return f'<h3>Deuda {n}</h3><div class="campos">{campos}</div>'
    primeras = bloque(1) + bloque(2)
    demas = "".join(bloque(n) for n in range(3, 7))
    cuerpo = f"""<div class="articulo">
  <div class="miga"><a href="/">Inicio</a> › Herramientas</div>
  <h1>Plan para salir de deudas</h1>
  <p>Anota tus deudas y cuánto puedes pagar de más cada mes. Te decimos en cuánto tiempo quedas en cero, a cuál abonar primero y cuánto pagarás de intereses.</p>
  <form class="calc" id="form-deudas" novalidate>
    {primeras}
    <details><summary>Agregar más deudas (hasta 6)</summary>{demas}</details>
    <h3>Tu esfuerzo extra</h3>
    <div class="campos">{_campo("extra", "Pago extra al mes ($)", "Además de los pagos de arriba. Puede ser 0.")}</div>
    <label class="check"><input type="checkbox" id="iva" checked> Sumar IVA (16&nbsp;%) a los intereses, como en las tarjetas</label>
    <p id="error" class="nota" role="alert"></p>
    <button class="boton" type="submit">Ver mi plan</button>
    <div class="resultado" id="resultado" aria-live="polite">
      <div class="cifra-grande"><span id="r-titulo"></span><strong id="r-cifra"></strong></div>
      <p id="r-texto"></p>
      <table class="desglose tabla-cel" id="t-metodos"></table>
      <p id="r-consejo"></p>
      <h3>En qué mes liquidas cada una</h3>
      <table class="desglose tabla-cel" id="t-orden"></table>
      <p class="nota">Es una estimación: supone tasa fija, el mismo pago cada mes y que no haces compras nuevas. No incluye comisiones ni seguros. Lo que escribes no se envía ni se guarda.</p>
      <p><a class="boton" href="/app/">Dar seguimiento en la app gratis</a></p>
    </div>
  </form>
  <div class="anuncio"></div>
  <h2>Sigue leyendo</h2><div class="rejilla">
  <a class="tarjeta" href="/guias/salir-de-deudas-de-tarjeta.html"><span class="etiqueta">Guía</span><h3>Cómo salir de deudas de tarjeta</h3></a>
  <a class="tarjeta" href="/calculadoras/pago-minimo.html"><span class="etiqueta">Calculadora</span><h3>Pago mínimo: cuánto te cuesta en realidad</h3></a>
  </div>
</div>"""
    return pagina("Plan para salir de deudas: calculadora avalancha y bola de nieve",
                  "Calcula en cuánto tiempo sales de tus deudas, a cuál abonar primero y cuántos intereses pagas con los métodos avalancha y bola de nieve.",
                  "/calculadoras/salir-de-deudas.html", cuerpo, scripts=DEUDAS_JS)


def pago_minimo():
    campos = (_campo("saldo", "Cuánto debes en la tarjeta ($)", "Sin contar meses sin intereses.")
              + _campo("limite", "Límite de crédito ($)") + _campo("tasa", "Tasa anual (%)", "Sin IVA. Viene en tu estado de cuenta.")
              + _campo("fijo", "Pago fijo que quieres comparar ($)", "Opcional. Si lo dejas vacío, comparamos con el doble del mínimo."))
    cuerpo = f"""<div class="articulo">
  <div class="miga"><a href="/">Inicio</a> › Herramientas</div>
  <h1>Calculadora del pago mínimo de tu tarjeta</h1>
  <p>Mira cuánto tardas y cuánto pagas si solo cubres el mínimo, y cuánto ahorras pagando una cantidad fija.</p>
  <form class="calc" id="form-minimo" novalidate>
    <div class="campos">{campos}</div>
    <p id="error" class="nota" role="alert"></p>
    <button class="boton" type="submit">Calcular</button>
    <div class="resultado" id="resultado" aria-live="polite">
      <div class="cifra-grande"><span id="r-titulo"></span><strong id="r-cifra"></strong></div>
      <p id="r-texto"></p>
      <table class="desglose tabla-cel" id="t-comp"></table>
      <p id="r-consejo"></p>
      <p class="nota">Usa la regla de Banco de México (el mayor entre 1.5&nbsp;% del saldo más intereses e IVA, y 1.25&nbsp;% del límite). Tu banco puede pedir más. Supone tasa fija y sin compras nuevas ni comisiones. Lo que escribes no se envía ni se guarda.</p>
      <p><a class="boton" href="/calculadoras/salir-de-deudas.html">Armar mi plan para salir de deudas</a></p>
    </div>
  </form>
  <div class="anuncio"></div>
  <h2>Sigue leyendo</h2><div class="rejilla">
  <a class="tarjeta" href="/guias/pago-minimo-tarjeta.html"><span class="etiqueta">Guía</span><h3>La trampa del pago mínimo</h3></a>
  <a class="tarjeta" href="/guias/salir-de-deudas-de-tarjeta.html"><span class="etiqueta">Guía</span><h3>Cómo salir de deudas de tarjeta</h3></a>
  </div>
</div>"""
    return pagina("Calculadora de pago mínimo de tarjeta de crédito",
                  "Calcula cuánto tardas y cuántos intereses pagas si solo cubres el pago mínimo de tu tarjeta, y cuánto ahorras con un pago fijo.",
                  "/calculadoras/pago-minimo.html", cuerpo, scripts=MINIMO_JS)
