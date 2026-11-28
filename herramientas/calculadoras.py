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
