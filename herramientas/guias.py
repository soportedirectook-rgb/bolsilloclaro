# -*- coding: utf-8 -*-
from plantilla import articulo, PROMO_APLICATIVO

R_AGUI = ("/calculadoras/aguinaldo.html", "Calculadora", "Calcula tu aguinaldo 2026 con ISR")
R_SUEL = ("/calculadoras/sueldo-neto.html", "Calculadora", "Calcula tu sueldo neto 2026")
R_AHO = ("/calculadoras/ahorro.html", "Calculadora", "Calculadora de ahorro e interés compuesto")
R_G_AGUI = ("/guias/aguinaldo-2026.html", "Guía", "Aguinaldo 2026: cuánto te toca y cuánto ISR te quitan")
R_G_QUE = ("/guias/que-hacer-con-el-aguinaldo.html", "Guía", "Qué hacer con tu aguinaldo")
R_G_REC = ("/guias/recibo-de-nomina.html", "Guía", "Cómo leer tu recibo de nómina")
R_G_SOF = ("/guias/sofipos.html", "Guía", "SOFIPOs: qué son y qué tan seguras son")
R_G_GAT = ("/guias/interes-compuesto-gat.html", "Guía", "GAT nominal, GAT real e interés compuesto")
R_G_FIN = ("/guias/finiquito-y-liquidacion.html", "Guía", "Finiquito y liquidación: qué te toca y cómo se calcula")
R_G_VAC = ("/guias/vacaciones-y-prima-vacacional.html", "Guía", "Vacaciones y prima vacacional 2026")
R_G_PTU = ("/guias/ptu-reparto-de-utilidades.html", "Guía", "PTU: cómo se calcula tu reparto de utilidades")
R_G_TAR = ("/guias/salir-de-deudas-de-tarjeta.html", "Guía", "Cómo salir de deudas de tarjeta de crédito")
R_G_DEC = ("/guias/declaracion-anual-asalariados.html", "Guía", "Declaración anual para asalariados")
R_G_BURO = ("/guias/buro-de-credito.html", "Guía", "Buró de Crédito: qué es, cuándo se borran los atrasos y cómo consultarlo gratis")
R_G_MIN = ("/guias/pago-minimo-tarjeta.html", "Guía", "La trampa del pago mínimo de tu tarjeta")

GUIAS = []

def guia(slug, titulo, desc, h1, resumen, contenido, rel, etiqueta, intro):
    GUIAS.append((slug, etiqueta, h1, intro))
    return slug, articulo(titulo, desc, f"/guias/{slug}", h1, resumen, contenido, rel)


def todas():
    out = []
    out.append(guia("aguinaldo-2026.html",
        "Aguinaldo 2026: cuánto te toca, cuándo se paga y cuánto ISR te quitan",
        "Guía del aguinaldo 2026 en México: mínimo de 15 días, fecha límite del 20 de diciembre, parte exenta de 30 UMA ($3,519.30) y cómo se calcula el ISR.",
        "Aguinaldo 2026: cuánto te toca, cuándo te lo pagan y cuánto ISR te quitan",
        "<li>Mínimo 15 días de salario, pagados a más tardar el 20 de diciembre.</li><li>Los primeros $3,519.30 no pagan ISR (30 UMA de 2026).</li><li>Si no trabajaste todo el año, te toca la parte proporcional.</li>",
        """
<p>El aguinaldo es probablemente el ingreso extra más esperado del año, y también uno de los que más dudas genera: por qué llegó menos de lo que pensabas, por qué a tu compañero le retuvieron diferente o si te toca aunque hayas entrado en septiembre. Aquí lo resolvemos con números de 2026.</p>

<h2>Qué dice la ley</h2>
<p>El artículo 87 de la Ley Federal del Trabajo establece que todo trabajador tiene derecho a un aguinaldo anual de <strong>al menos 15 días de salario</strong>, que debe pagarse <strong>antes del 20 de diciembre</strong>. Muchas empresas y el gobierno dan más días (20, 30 o hasta 40), pero 15 es el piso: nadie te puede dar menos.</p>
<p>Si no trabajaste el año completo (entraste a mitad de año, renunciaste o te despidieron), te corresponde la parte proporcional a los días trabajados.</p>

<h2>Cómo calcular tu aguinaldo bruto</h2>
<p>La fórmula es sencilla:</p>
<div class="caja"><p><strong>Aguinaldo = salario diario × días de aguinaldo × (días trabajados ÷ 365)</strong></p></div>
<p>Ejemplo: si ganas $12,000 al mes, tu salario diario es $400. Con 15 días y el año completo trabajado, tu aguinaldo bruto es $6,000. Si entraste el 1 de julio (184 días trabajados), serían $400 × 15 × 184 ÷ 365 = $3,024.66.</p>

<h2>Cuánto está libre de impuestos</h2>
<p>La Ley del ISR exenta el aguinaldo hasta por <strong>30 veces la UMA diaria</strong>. En 2026 la UMA vale $117.31, así que los primeros <strong>$3,519.30</strong> de tu aguinaldo no pagan impuesto. Solo lo que pase de esa cantidad es gravable.</p>
<table>
<tr><th>Aguinaldo bruto</th><th>Parte exenta</th><th>Parte gravada</th></tr>
<tr><td>$3,000</td><td>$3,000.00</td><td>$0.00</td></tr>
<tr><td>$6,000</td><td>$3,519.30</td><td>$2,480.70</td></tr>
<tr><td>$15,000</td><td>$3,519.30</td><td>$11,480.70</td></tr>
<tr><td>$40,000</td><td>$3,519.30</td><td>$36,480.70</td></tr>
</table>

<h2>Cómo te calculan el ISR</h2>
<p>Aquí está la razón de que dos personas con el mismo sueldo reciban montos distintos: <strong>el patrón puede elegir entre dos procedimientos</strong>.</p>
<ul>
<li><strong>Artículo 96 de la Ley del ISR:</strong> suma la parte gravada a tu sueldo del mes y retiene la diferencia de impuesto. Es el más común en sistemas de nómina, pero puede retenerte más.</li>
<li><strong>Artículo 174 del Reglamento:</strong> reparte el aguinaldo gravado en el año para obtener una tasa más justa. Suele retener menos en sueldos bajos y medios.</li>
</ul>
<p>Lo que te retengan no es definitivo: en la declaración anual se recalcula todo tu impuesto del año. Si te retuvieron de más, puede salirte saldo a favor.</p>

<h2>Qué hacer si no te pagan</h2>
<p>Si llega el 20 de diciembre y no has recibido tu aguinaldo, primero pídelo por escrito a tu área de recursos humanos. Si no hay respuesta, puedes acudir a la Procuraduría Federal de la Defensa del Trabajo (PROFEDET), que da asesoría gratuita, o al centro de conciliación laboral de tu estado.</p>

""" + PROMO_APLICATIVO + """
<h2>Calcúlalo en un minuto</h2>
<p>Nuestra <a href="/calculadoras/aguinaldo.html">calculadora de aguinaldo 2026</a> hace toda la cuenta y te muestra el ISR con los dos métodos, para que sepas en qué rango debe caer lo que te depositen.</p>
""", [R_AGUI, R_G_QUE, R_G_REC], "Aguinaldo", "Mínimo de ley, fecha límite, parte exenta y cómo se calcula el ISR."))

    out.append(guia("que-hacer-con-el-aguinaldo.html",
        "Qué hacer con tu aguinaldo para no llegar en ceros a enero",
        "Plan práctico para usar el aguinaldo en México: pagar deudas caras, fondo de emergencia, gastos de diciembre y cómo sobrevivir a la cuesta de enero.",
        "Qué hacer con tu aguinaldo para no llegar en ceros a la cuesta de enero",
        "<li>Primero liquida las deudas más caras, como las tarjetas que no pagas completas.</li><li>Luego aparta un fondo de emergencia, aunque sea pequeño.</li><li>Pon un tope a los gastos de diciembre antes de que llegue el depósito.</li>",
        """
<p>Diciembre tiene una trampa: llega más dinero que en cualquier otro mes, y también más gastos. Posadas, regalos, viajes, ofertas. Y en enero, cuando vuelven la renta, las colegiaturas, el predial y el pago de la tarjeta de todo lo de diciembre, el aguinaldo ya no está. Este plan te ayuda a evitarlo.</p>

<h2>1. Decide antes de que llegue</h2>
<p>El mejor momento para planear el aguinaldo es antes de recibirlo. Calcula cuánto te va a llegar con nuestra <a href="/calculadoras/aguinaldo.html">calculadora</a> y escribe en papel cuánto irá a cada cosa. Lo que no tiene destino se gasta solo.</p>

<h2>2. Paga primero lo que más intereses te cobra</h2>
<p>Si tienes tarjetas de crédito con saldo que arrastras mes a mes, ese es el mejor “rendimiento” que puedes conseguir: una tarjeta puede cobrarte más de 50% anual, y ninguna inversión segura te da eso. Ordena tus deudas de la tasa más alta a la más baja y ataca la primera.</p>
<div class="caja"><p><strong>Ojo:</strong> pagar el “pago mínimo” mantiene la deuda viva casi indefinidamente. Si vas a usar parte del aguinaldo, que sea para bajar el saldo de verdad.</p></div>

<h2>3. Arma o refuerza tu fondo de emergencia</h2>
<p>Un fondo de emergencia es dinero apartado solo para imprevistos: una consulta médica, una reparación, quedarte sin empleo. La meta clásica es de 3 a 6 meses de gastos, pero no tienes que llegar de golpe. Si hoy tienes cero, apartar una parte del aguinaldo ya es un gran avance.</p>
<p>Ponlo en un lugar separado de tu cuenta de uso diario, que sea fácil de retirar y que esté protegido por un seguro de depósitos. Así no lo gastas por error y no pierde tanto frente a la inflación.</p>

<h2>4. Separa los compromisos de enero</h2>
<p>Haz una lista de lo que sabes que vas a pagar en enero y febrero: predial, tenencia o refrendo, inscripciones, seguros, anualidad de la tarjeta. Aparta ese dinero desde ahora. Así la cuesta de enero se vuelve una bajada.</p>

<h2>5. Ponle tope a diciembre</h2>
<p>Disfrutar está bien; el problema es gastar sin límite. Define una cantidad para regalos y fiestas y retírala o pásala a una cuenta aparte. Cuando se acabe, se acabó. Si vas a comprar a meses sin intereses, súmalo como si lo pagaras hoy: comprometer los ingresos de 2027 también cuenta.</p>

<h2>Una forma sencilla de repartirlo</h2>
<table>
<tr><th>Situación</th><th>Reparto sugerido</th></tr>
<tr><td>Tienes deudas caras</td><td>50% deudas · 20% emergencia · 15% enero · 15% gustos</td></tr>
<tr><td>Sin deudas, sin fondo</td><td>40% emergencia · 20% enero · 20% meta de ahorro · 20% gustos</td></tr>
<tr><td>Sin deudas y con fondo</td><td>40% inversión o meta · 20% enero · 40% gustos o proyectos</td></tr>
</table>
<p>No son reglas fijas: adáptalas a tu realidad. Lo importante es que cada peso tenga un destino antes de que llegue.</p>

<h2>Y si quieres ponerlo a crecer</h2>
<p>Con nuestra <a href="/calculadoras/ahorro.html">calculadora de ahorro</a> puedes ver cuánto crece una parte de tu aguinaldo si la dejas trabajando, y en la guía de <a href="/guias/sofipos.html">SOFIPOs</a> te explicamos qué revisar antes de elegir dónde ponerlo.</p>
""", [R_AGUI, R_AHO, R_G_SOF], "Ahorro", "Un plan sencillo para repartirlo y sobrevivir a la cuesta de enero."))

    out.append(guia("recibo-de-nomina.html",
        "Cómo leer tu recibo de nómina: ISR, IMSS, subsidio y deducciones",
        "Aprende a leer tu recibo de nómina en México: percepciones, deducciones, ISR, subsidio para el empleo, cuota IMSS, Infonavit y cómo verificar tu CFDI en el SAT.",
        "Cómo leer tu recibo de nómina sin perderte",
        "<li>Tu recibo tiene dos columnas: lo que ganas (percepciones) y lo que te descuentan (deducciones).</li><li>Los descuentos de ley son el ISR y la cuota del IMSS; el resto depende de tu caso.</li><li>Puedes revisar en el portal del SAT que tu patrón timbró tu nómina.</li>",
        """
<p>Mucha gente solo mira una cifra de su recibo: el neto. Pero entender el resto te sirve para detectar errores, comparar ofertas de trabajo y saber si te están registrando bien ante el IMSS y el SAT. Así se lee, de arriba abajo.</p>

<h2>Datos generales</h2>
<p>Arriba vienen tus datos y los de la empresa: RFC, CURP, número de seguridad social (NSS), fecha de ingreso, periodo de pago y días pagados. Revisa dos cosas: que tu <strong>NSS</strong> sea el tuyo (es la prueba de que estás dado de alta en el IMSS) y que tu <strong>salario diario integrado</strong> o salario base de cotización sea congruente con lo que ganas. Si aparece mucho más bajo, tus futuras incapacidades, crédito Infonavit y pensión se calcularán sobre ese monto menor.</p>

<h2>Percepciones: lo que ganas</h2>
<ul>
<li><strong>Sueldo:</strong> el pago por los días del periodo.</li>
<li><strong>Horas extra, prima dominical, bonos o comisiones</strong>, si aplican.</li>
<li><strong>Prestaciones:</strong> vales de despensa, fondo de ahorro, prima vacacional, aguinaldo cuando corresponde.</li>
</ul>
<p>Algunas percepciones están total o parcialmente exentas de ISR (por ejemplo, parte del aguinaldo, la prima vacacional y los vales de despensa dentro de sus topes). Por eso tu recibo puede separar “gravado” y “exento”.</p>

<h2>Deducciones: lo que te descuentan</h2>
<h3>ISR</h3>
<p>Es el impuesto que tu patrón retiene y entera al SAT por ti. Se calcula sobre la parte gravada de tus percepciones con la tarifa del periodo (semanal, quincenal o mensual).</p>
<h3>Subsidio para el empleo</h3>
<p>Si ganas hasta $11,492.66 al mes, en 2026 se te descuenta del ISR un subsidio de hasta $535.65 mensuales. En tu recibo puede aparecer como una línea aparte o ya restado del ISR.</p>
<h3>IMSS</h3>
<p>Es tu parte de las cuotas de seguridad social (la empresa paga la mayor parte). Para un sueldo típico ronda entre 2.4% y 2.8% del salario.</p>
<h3>Otras deducciones posibles</h3>
<ul>
<li><strong>Crédito Infonavit</strong>, si tienes uno activo.</li>
<li><strong>Crédito Fonacot.</strong></li>
<li><strong>Pensión alimenticia</strong> por orden judicial.</li>
<li><strong>Caja o fondo de ahorro</strong>, préstamos de la empresa, seguros voluntarios.</li>
</ul>

<h2>Verifica que tu nómina esté timbrada</h2>
<p>Desde hace años, todo recibo de nómina debe emitirse como factura electrónica (CFDI de nómina). Puedes consultar tus recibos en el portal del SAT, en la sección de facturas recibidas, con tu RFC y contraseña. Si tu patrón te retiene ISR pero no timbra tu nómina, ese impuesto podría no estar llegando al SAT, y lo notarías en tu declaración anual.</p>

<div class="caja"><p><strong>Comprueba tu neto:</strong> con nuestra <a href="/calculadoras/sueldo-neto.html">calculadora de sueldo neto</a> puedes ver si los descuentos de ISR e IMSS de tu recibo están dentro de lo esperado.</p></div>

""" + PROMO_APLICATIVO.replace("aguinaldos o nóminas","nóminas") + """
<h2>Señales de alerta</h2>
<ul>
<li>No aparece tu NSS o no puedes consultar tus semanas cotizadas en el IMSS.</li>
<li>Tu salario de cotización es mucho menor que tu sueldo real.</li>
<li>Te descuentan ISR pero no encuentras tus CFDI de nómina en el SAT.</li>
<li>Te pagan una parte “por fuera” sin recibo.</li>
</ul>
<p>Cualquiera de estas puede afectar tu pensión, tus créditos y tus derechos laborales. Pide aclaración por escrito a recursos humanos.</p>
""", [R_SUEL, R_G_AGUI, R_AGUI], "Nómina", "Percepciones, deducciones, ISR, subsidio, IMSS y señales de alerta."))

    out.append(guia("sofipos.html",
        "SOFIPOs: qué son, qué tan seguras son y cómo elegir una (2026)",
        "Guía de SOFIPOs en México: qué son, cómo las regula la CNBV, el seguro PROSOFIPO de 25,000 UDIS, el NICAP y qué revisar antes de depositar tu dinero.",
        "SOFIPOs: qué son, qué tan seguras son y cómo elegir una",
        "<li>Son entidades de ahorro y crédito autorizadas y supervisadas por la CNBV.</li><li>Tu dinero está protegido hasta 25,000 UDIS por persona en cada SOFIPO, a través del PROSOFIPO.</li><li>Antes de depositar, revisa que esté en el padrón de la CNBV y su nivel de capitalización (NICAP).</li>",
        """
<p>Las tasas altas de algunas apps de ahorro han puesto de moda a las SOFIPOs. Pero detrás de un buen rendimiento hay preguntas que conviene hacerse: quién vigila a esa institución, qué pasa si quiebra y cuánto de tu dinero está realmente protegido. Esta guía la escribe alguien que trabaja dentro del sector de ahorro y crédito popular; por eso no recomendamos ninguna institución en particular, sino cómo evaluarlas tú.</p>

<h2>Qué es una SOFIPO</h2>
<p>Una Sociedad Financiera Popular (SOFIPO) es una institución que capta ahorro y otorga créditos, regulada por la Ley de Ahorro y Crédito Popular. Necesita autorización de la Comisión Nacional Bancaria y de Valores (CNBV), que además la supervisa. Nacieron para atender a personas y pequeños negocios con poco acceso a la banca tradicional, y hoy muchas operan también de forma digital.</p>

<h2>SOFIPO vs. banco: la diferencia clave</h2>
<table>
<tr><th></th><th>Banco</th><th>SOFIPO</th></tr>
<tr><td>Regulador</td><td>CNBV y Banco de México</td><td>CNBV</td></tr>
<tr><td>Seguro de depósitos</td><td>IPAB, hasta 400,000 UDIS</td><td>PROSOFIPO, hasta 25,000 UDIS</td></tr>
<tr><td>Tasas de ahorro</td><td>Suelen ser menores</td><td>Suelen ser mayores</td></tr>
</table>
<p>La diferencia más importante es el <strong>tope del seguro</strong>. Una UDI cambia de valor todos los días con la inflación; 25,000 UDIS equivalen a poco más de 200 mil pesos. Consulta el valor del día en el sitio de Banco de México para saber el monto exacto.</p>

<h2>Cómo funciona el PROSOFIPO</h2>
<p>El Fondo de Protección de Sociedades Financieras Populares y de Protección a sus Ahorradores (PROSOFIPO) se forma con aportaciones de las propias SOFIPOs. Si a una SOFIPO le revocan la autorización y entra en liquidación, el fondo paga a cada ahorrador hasta 25,000 UDIS. Esto no es teórico: en septiembre de 2025 la CNBV revocó la autorización de una SOFIPO y anunció que los pagos a los ahorradores se harían con recursos de este fondo.</p>
<div class="caja aviso"><p><strong>Regla práctica:</strong> si tienes más de lo que cubre el seguro, repártelo entre varias instituciones para que cada parte quede protegida.</p></div>

<h2>Qué revisar antes de depositar</h2>
<ol>
<li><strong>Que esté autorizada.</strong> Búscala en el padrón de entidades supervisadas de la CNBV. Si no aparece, no deposites.</li>
<li><strong>Su nivel de capitalización (NICAP).</strong> Mide qué tan preparada está la institución para absorber pérdidas. La CNBV clasifica a las SOFIPOs en categorías según este indicador; prefiere las que están en la categoría más alta y llevan tiempo ahí.</li>
<li><strong>Su comportamiento con usuarios.</strong> En el Buró de Entidades Financieras de la CONDUSEF puedes ver reclamaciones y sanciones.</li>
<li><strong>Que la tasa tenga sentido.</strong> Una tasa muy por encima del resto del mercado no siempre es una mala señal, pero sí una razón para revisar con más cuidado.</li>
<li><strong>Las condiciones reales.</strong> Muchas tasas promocionales aplican solo hasta cierto monto o a plazos fijos. Lee la GAT y el contrato.</li>
</ol>

<h2>Lo que cambió en 2026</h2>
<p>El mercado se movió este año: algunas de las apps más conocidas obtuvieron licencia bancaria y sus depósitos pasaron a estar cubiertos por el IPAB en lugar del PROSOFIPO. Si usas una app de ahorro, entra a su sitio y confirma qué tipo de institución es hoy y qué seguro te cubre. Además, en 2026 la retención provisional de ISR sobre intereses subió a 0.90% anual del capital, tanto en bancos como en SOFIPOs.</p>

<h2>Entonces, ¿son seguras?</h2>
<p>Una SOFIPO autorizada, bien capitalizada y con tu dinero dentro del tope del seguro es una opción razonable para ahorrar con mejores tasas que un banco. El riesgo aparece cuando pones todo tu dinero, por encima del tope, en una sola institución que no revisaste. Diversifica y verifica.</p>
""", [R_AHO, R_G_GAT, R_G_QUE], "Ahorro", "Qué son, cómo funciona el seguro PROSOFIPO y qué revisar antes de depositar."))

    out.append(guia("interes-compuesto-gat.html",
        "GAT nominal, GAT real e interés compuesto: cómo comparar rendimientos",
        "Qué son la GAT nominal y la GAT real, cómo funciona el interés compuesto y cómo comparar cuentas de ahorro e inversiones en México sin confundirte.",
        "GAT nominal, GAT real e interés compuesto: cómo comparar rendimientos",
        "<li>La GAT nominal es el rendimiento anual antes de inflación; la GAT real descuenta la inflación estimada.</li><li>Para comparar opciones, usa siempre el mismo tipo de GAT, el mismo plazo y el mismo monto.</li><li>El interés compuesto premia el tiempo: empezar antes pesa más que aportar mucho después.</li>",
        """
<p>Cuando comparas cuentas de ahorro o inversiones en México, todas presumen un porcentaje. Pero no todos los porcentajes significan lo mismo. Estos tres conceptos te ayudan a no comparar peras con manzanas.</p>

<h2>Qué es la GAT</h2>
<p>La Ganancia Anual Total (GAT) es el indicador que las instituciones deben publicar en sus productos de ahorro e inversión. Expresa, en porcentaje anual, cuánto ganarías considerando intereses y comisiones. Existen dos versiones:</p>
<ul>
<li><strong>GAT nominal:</strong> el rendimiento antes de considerar la inflación.</li>
<li><strong>GAT real:</strong> el rendimiento después de restar la inflación estimada. Es la que te dice si tu dinero de verdad gana poder de compra.</li>
</ul>
<div class="caja"><p><strong>Ejemplo:</strong> una cuenta con GAT nominal de 8% cuando la inflación ronda 4% tiene una GAT real cercana a 4%. Si la GAT real es negativa, tu dinero pierde valor aunque el saldo suba.</p></div>

<h2>Cómo funciona el interés compuesto</h2>
<p>Con interés simple, ganas siempre sobre la misma cantidad. Con interés compuesto, los intereses se suman al saldo y al siguiente periodo también generan intereses. Con el tiempo la diferencia es enorme.</p>
<table>
<tr><th>Ahorro de $1,000 al mes al 9% anual</th><th>Aportado</th><th>Saldo aproximado</th></tr>
<tr><td>5 años</td><td>$60,000</td><td>≈ $75,000</td></tr>
<tr><td>10 años</td><td>$120,000</td><td>≈ $193,000</td></tr>
<tr><td>20 años</td><td>$240,000</td><td>≈ $668,000</td></tr>
</table>
<p class="nota">Cifras redondeadas, sin impuestos, con capitalización mensual y tasa constante. Haz tu propio cálculo en la <a href="/calculadoras/ahorro.html">calculadora de ahorro</a>.</p>
<p>Fíjate en la última fila: en 20 años, más de la mitad del saldo son intereses, no lo que aportaste. Por eso empezar temprano importa más que aportar mucho.</p>

<h2>Cómo comparar dos opciones correctamente</h2>
<ol>
<li><strong>Mismo tipo de GAT.</strong> No compares la nominal de una con la real de otra.</li>
<li><strong>Mismo plazo.</strong> Una tasa a 1 día y otra a 365 días no son equivalentes: la segunda te amarra el dinero.</li>
<li><strong>Mismo monto.</strong> Muchas tasas altas solo aplican hasta cierto saldo; lo que exceda gana menos.</li>
<li><strong>Liquidez.</strong> Pregúntate si podrás sacar el dinero cuando lo necesites y con qué penalización.</li>
<li><strong>Seguro de depósitos.</strong> Revisa quién protege tu dinero y hasta cuánto (IPAB en bancos, PROSOFIPO en SOFIPOs).</li>
</ol>

<h2>Y del lado de los créditos: el CAT</h2>
<p>Así como la GAT resume lo que ganas, el Costo Anual Total (CAT) resume lo que pagas en un crédito: intereses más comisiones. Cuando compares préstamos o tarjetas, mira el CAT, no solo la tasa de interés. Un crédito con tasa baja pero comisiones altas puede salir más caro.</p>
""", [R_AHO, R_G_SOF, R_G_QUE], "Inversión", "Cómo comparar rendimientos sin confundirte y por qué el tiempo pesa tanto."))

    out.append(guia("finiquito-y-liquidacion.html",
        "Finiquito y liquidación 2026: qué te toca y cómo se calcula",
        "Diferencia entre finiquito y liquidación en México: qué conceptos incluye cada uno, cómo se calculan la indemnización y la prima de antigüedad, y cuánto está exento de ISR.",
        "Finiquito y liquidación: qué te toca y cómo se calcula",
        "<li>El finiquito te toca siempre que termina tu trabajo; la liquidación, solo si te despiden sin causa justificada.</li><li>La liquidación suma al finiquito 3 meses de salario y la prima de antigüedad, entre otros conceptos.</li><li>Las indemnizaciones están exentas de ISR hasta 90 UMA por cada año trabajado.</li>",
        """
<p>Cuando una relación de trabajo termina, mucha gente usa “finiquito” y “liquidación” como si fueran lo mismo. No lo son, y confundirlos puede hacer que firmes por menos de lo que te corresponde. Esta guía te explica la diferencia con la Ley Federal del Trabajo en la mano.</p>

<h2>Finiquito: lo que te deben siempre</h2>
<p>El finiquito es el pago de lo que ya ganaste y aún no te han pagado. Te corresponde <strong>sin importar por qué terminó el trabajo</strong>: renuncia, despido, fin de contrato o acuerdo entre las partes. Incluye:</p>
<ul>
<li><strong>Días trabajados pendientes</strong> de pago.</li>
<li><strong>Aguinaldo proporcional</strong> a los días trabajados en el año.</li>
<li><strong>Vacaciones no disfrutadas</strong>, las del año en curso en proporción y las de periodos anteriores que no hayas tomado.</li>
<li><strong>Prima vacacional</strong> sobre esas vacaciones (mínimo 25%).</li>
<li>Otras prestaciones pendientes: comisiones, bonos, horas extra, fondo de ahorro.</li>
<li><strong>Prima de antigüedad</strong>, solo si renuncias y tienes 15 años o más en la empresa.</li>
</ul>

<h2>Liquidación: cuando te despiden sin causa justificada</h2>
<p>Si el patrón te despide sin una causa de las que marca la ley, además del finiquito te corresponde una indemnización. La base es:</p>
<ul>
<li><strong>Indemnización constitucional:</strong> 3 meses de salario (90 días de salario diario integrado).</li>
<li><strong>Prima de antigüedad:</strong> 12 días de salario por cada año trabajado, sin importar cuántos años tengas.</li>
<li><strong>20 días por año trabajado:</strong> aplican en supuestos específicos, por ejemplo cuando el patrón se niega a reinstalarte después de un juicio. En muchos convenios no se incluyen, así que pregunta y revisa tu caso.</li>
</ul>
<div class="caja"><p><strong>Tope de la prima de antigüedad:</strong> el salario para calcularla no puede ser mayor al doble del salario mínimo. Con el mínimo general de 2026 ($315.04), el tope es de $630.08 diarios.</p></div>

<h2>Ejemplo</h2>
<p>Una persona que gana $12,000 al mes ($400 diarios), con 3 años en la empresa, es despedida sin causa a mitad de año. De forma simplificada (sin integrar prestaciones al salario):</p>
<table>
<tr><th>Concepto</th><th>Cálculo</th><th>Monto</th></tr>
<tr><td>Aguinaldo proporcional</td><td>$400 × 15 × 0.5</td><td>$3,000</td></tr>
<tr><td>3 meses de indemnización</td><td>$400 × 90</td><td>$36,000</td></tr>
<tr><td>Prima de antigüedad</td><td>$400 × 12 × 3</td><td>$14,400</td></tr>
</table>
<p>A eso se suman vacaciones, prima vacacional y días pendientes. En un cálculo real, la indemnización usa el salario diario integrado, que es un poco mayor que el salario base.</p>

<h2>¿Cuánto ISR pagan?</h2>
<p>La indemnización y la prima de antigüedad están exentas de ISR hasta <strong>90 veces la UMA por cada año de servicio</strong>. Con la UMA 2026 ($117.31), son $10,557.90 por año trabajado. Lo que exceda paga impuesto. El aguinaldo, las vacaciones y la prima vacacional del finiquito siguen sus propias reglas de exención.</p>

<h2>Antes de firmar</h2>
<ol>
<li>Pide el desglose por escrito, concepto por concepto.</li>
<li>Revisa que el salario usado sea el correcto y que estén todos tus días de vacaciones.</li>
<li>No firmes una renuncia “voluntaria” si en realidad te están despidiendo: perderías la indemnización.</li>
<li>Si tienes dudas, la Procuraduría Federal de la Defensa del Trabajo (PROFEDET) da asesoría gratuita.</li>
</ol>
""", [R_G_VAC, R_G_AGUI, R_G_DEC], "Nómina", "La diferencia entre ambos, qué incluye cada uno y cuánto ISR pagan."))

    out.append(guia("vacaciones-y-prima-vacacional.html",
        "Vacaciones y prima vacacional 2026: cuántos días te tocan",
        "Tabla de días de vacaciones en México desde la reforma de 2023 (12 días el primer año), cómo se calcula la prima vacacional del 25% y cuánto está exento de ISR.",
        "Vacaciones y prima vacacional 2026: cuántos días te tocan",
        "<li>Desde 2023, el primer año trabajado te da derecho a 12 días de vacaciones.</li><li>La prima vacacional es de al menos 25% del salario de esos días.</li><li>La prima vacacional está exenta de ISR hasta 15 UMA ($1,759.65 en 2026).</li>",
        """
<p>La reforma conocida como “vacaciones dignas”, vigente desde 2023, duplicó los días de descanso del primer año. Si tu empresa sigue dándote 6 días, está incumpliendo la ley.</p>

<h2>Cuántos días te corresponden</h2>
<table>
<tr><th>Años de servicio</th><th>Días de vacaciones</th></tr>
<tr><td>1</td><td>12</td></tr>
<tr><td>2</td><td>14</td></tr>
<tr><td>3</td><td>16</td></tr>
<tr><td>4</td><td>18</td></tr>
<tr><td>5</td><td>20</td></tr>
<tr><td>6 a 10</td><td>22</td></tr>
<tr><td>11 a 15</td><td>24</td></tr>
<tr><td>16 a 20</td><td>26</td></tr>
<tr><td>21 a 25</td><td>28</td></tr>
<tr><td>26 a 30</td><td>30</td></tr>
</table>
<p>A partir de ahí, se suman 2 días por cada 5 años más. Son mínimos de ley: tu contrato puede darte más, nunca menos.</p>

<h2>Reglas que conviene conocer</h2>
<ul>
<li>Al menos 12 días deben ser <strong>continuos</strong>, si así lo quieres; el resto se puede repartir como acuerdes con tu patrón.</li>
<li>Las vacaciones <strong>no se pueden cambiar por dinero</strong> mientras sigas trabajando. Solo se pagan si termina la relación laboral.</li>
<li>Deben darse dentro de los 6 meses siguientes a que cumpliste el año de servicio.</li>
</ul>

<h2>Cómo se calcula la prima vacacional</h2>
<p>La prima vacacional es un pago adicional de al menos <strong>25% del salario</strong> que corresponde a tus días de vacaciones.</p>
<div class="caja"><p><strong>Prima vacacional = salario diario × días de vacaciones × 25%</strong></p></div>
<p>Ejemplo: con $400 diarios y 12 días de vacaciones, la prima vacacional es $400 × 12 × 0.25 = <strong>$1,200</strong>.</p>

<h2>¿Paga impuestos?</h2>
<p>La prima vacacional está exenta de ISR hasta 15 veces la UMA diaria al año: <strong>$1,759.65 en 2026</strong>. En el ejemplo anterior, los $1,200 están completamente exentos. Si tu prima es mayor, solo el excedente paga ISR.</p>

<h2>Si renuncias o te despiden</h2>
<p>Las vacaciones que no tomaste, y la parte proporcional del año en curso, se te deben pagar en tu finiquito junto con su prima vacacional. Revisa la <a href="/guias/finiquito-y-liquidacion.html">guía de finiquito y liquidación</a>.</p>
""", [R_G_FIN, R_G_REC, R_SUEL], "Nómina", "La tabla de días desde 2023 y cómo se calcula la prima del 25%."))

    out.append(guia("ptu-reparto-de-utilidades.html",
        "PTU 2027: cómo se calcula tu reparto de utilidades y cuándo se paga",
        "Guía del reparto de utilidades (PTU) en México: quién tiene derecho, cómo se calcula, el tope de 3 meses de salario, fechas límite de pago y cuánto está exento de ISR.",
        "PTU: cómo se calcula tu reparto de utilidades y cuándo se paga",
        "<li>Las empresas reparten entre sus trabajadores el 10% de su utilidad fiscal.</li><li>Tu parte tiene un tope: 3 meses de salario o el promedio de lo que recibiste en los últimos 3 años, lo que te convenga más.</li><li>Se paga a más tardar el 30 de mayo si tu patrón es una empresa, o el 29 de junio si es persona física.</li>",
        """
<p>La Participación de los Trabajadores en las Utilidades (PTU) es tu derecho a recibir una parte de las ganancias de la empresa donde trabajas. No es un bono ni un regalo: está en la Constitución y en la Ley Federal del Trabajo.</p>

<h2>Quién tiene derecho</h2>
<ul>
<li>Trabajadores de planta y eventuales que hayan trabajado al menos 60 días en el año.</li>
<li>Extrabajadores que laboraron en el año que se reparte, aunque ya no estén en la empresa.</li>
</ul>
<p>No reciben PTU los directores, administradores y gerentes generales, ni los trabajadores domésticos. Tampoco reparten las empresas de nueva creación durante su primer año, ni las que no tuvieron utilidad fiscal.</p>

<h2>Cómo se calcula</h2>
<p>La empresa toma el 10% de su utilidad fiscal del año anterior y lo divide en dos partes iguales:</p>
<ol>
<li><strong>50% según los días trabajados</strong> de cada persona en el año.</li>
<li><strong>50% según el salario</strong> que cada persona recibió en el año.</li>
</ol>
<p>Tu PTU es la suma de lo que te toca en cada parte. Por eso dos personas con el mismo sueldo pueden recibir montos diferentes si una faltó más o entró después.</p>

<h2>El tope individual</h2>
<p>Desde la reforma de 2021, lo que recibe cada trabajador no puede ser mayor a lo que resulte más favorable de:</p>
<ul>
<li>3 meses de su salario, o</li>
<li>el promedio de la PTU que recibió en los últimos 3 años.</li>
</ul>

<h2>Cuándo se paga</h2>
<table>
<tr><th>Tu patrón es</th><th>Fecha límite</th></tr>
<tr><td>Empresa (persona moral)</td><td>30 de mayo</td></tr>
<tr><td>Persona física con actividad empresarial</td><td>29 de junio</td></tr>
</table>
<p>Así, la PTU de lo que la empresa ganó en 2026 se paga entre abril y junio de 2027.</p>

<h2>¿Paga impuestos?</h2>
<p>La PTU está exenta de ISR hasta 15 veces la UMA diaria. Con la UMA 2026 son <strong>$1,759.65</strong>; lo que pase de esa cantidad es gravable. Para la PTU de 2027 se usará la UMA vigente en ese momento.</p>

<h2>Si no te pagan</h2>
<p>Pide por escrito una explicación a tu empresa: tienes derecho a conocer la declaración anual que usaron como base. Si no hay respuesta, puedes acudir a la PROFEDET, que da asesoría gratuita.</p>
""", [R_G_AGUI, R_G_REC, R_G_QUE], "Nómina", "Quién tiene derecho, cómo se calcula, el tope y las fechas de pago."))

    out.append(guia("salir-de-deudas-de-tarjeta.html",
        "Cómo salir de deudas de tarjeta de crédito: un plan en 6 pasos",
        "Plan práctico para salir de deudas de tarjeta de crédito en México: métodos avalancha y bola de nieve, negociación con el banco, el CAT y cómo evitar fraudes de despachos.",
        "Cómo salir de deudas de tarjeta de crédito: un plan en 6 pasos",
        "<li>El pago mínimo mantiene la deuda viva por años: paga siempre más.</li><li>Ordena tus deudas y ataca primero la más cara (avalancha) o la más chica (bola de nieve).</li><li>Si ya no puedes pagar, negocia directamente con el banco antes de caer en mora.</li>",
        """
<p>Las tarjetas de crédito son útiles, pero también son de las deudas más caras que existen. Si sientes que pagas y pagas y el saldo no baja, no es tu imaginación: los intereses se están comiendo tu pago. Este plan te ayuda a salir.</p>

<h2>1. Haz la lista completa</h2>
<p>Escribe todas tus deudas: tarjeta, saldo total, tasa de interés o CAT, pago mínimo y fecha de pago. Lo encuentras en tu estado de cuenta. Ver todo junto, aunque asuste, es el primer paso.</p>

<h2>2. Deja de agrandar el hoyo</h2>
<p>Mientras estés saliendo de la deuda, no uses las tarjetas para compras nuevas. Si necesitas una para emergencias, deja solo una y guárdala. Paga lo diario con débito o efectivo.</p>

<h2>3. Paga más que el mínimo</h2>
<p>El pago mínimo está diseñado para cubrir poco más que los intereses. Si solo pagas el mínimo, una deuda de unos miles de pesos puede tardar años en liquidarse y costarte varias veces lo que compraste. Tu estado de cuenta muestra cuánto tardarías y cuánto pagarías con el mínimo: revísalo.</p>

<h2>4. Elige tu método</h2>
<ul>
<li><strong>Método avalancha:</strong> pagas el mínimo en todas y todo lo extra a la de <strong>tasa más alta</strong>. Es el que menos intereses te cuesta.</li>
<li><strong>Método bola de nieve:</strong> pagas el mínimo en todas y todo lo extra a la de <strong>saldo más chico</strong>. Ves resultados rápido y eso motiva.</li>
</ul>
<p>Cuando liquidas una, lo que pagabas en ella pasa a la siguiente. Los dos funcionan; lo importante es elegir uno y no soltarlo.</p>

<h2>5. Busca dinero extra para la deuda</h2>
<p>El aguinaldo, la PTU o un ingreso extra pueden adelantar meses. Usar parte del aguinaldo para bajar una tarjeta cara es de las mejores “inversiones” que puedes hacer: ninguna inversión segura te paga lo que una tarjeta te cobra.</p>

<h2>6. Si ya no puedes pagar, negocia</h2>
<p>Llama a tu banco <strong>antes</strong> de atrasarte. Pregunta por reestructura, plazos fijos o quitas. Si te ofrecen consolidar varias deudas en un préstamo personal, compara el CAT: solo conviene si es claramente menor que el de tus tarjetas y si no vuelves a usarlas.</p>
<div class="caja aviso"><p><strong>Cuidado con los “despachos” que prometen borrar tu deuda</strong> o limpiar tu historial a cambio de un anticipo. Muchos son fraudes. Negocia directamente con tu banco y, si tienes problemas, acude a la CONDUSEF, que es gratuita.</p></div>

<h2>Después de salir</h2>
<p>Usa la tarjeta solo para lo que puedas pagar completo cada mes (“pago para no generar intereses”). Así conservas los beneficios y no pagas un peso de interés. Y arma un fondo de emergencia para no volver a depender del crédito cuando algo falla: te explicamos cómo en <a href="/guias/que-hacer-con-el-aguinaldo.html">qué hacer con tu aguinaldo</a>.</p>
""", [R_G_QUE, R_G_GAT, R_AHO], "Deudas", "Avalancha o bola de nieve, negociar con el banco y evitar fraudes."))

    out.append(guia("declaracion-anual-asalariados.html",
        "Declaración anual para asalariados: quién debe presentarla y cómo sacar saldo a favor",
        "Quién está obligado a presentar la declaración anual si eres asalariado en México, la fecha límite de abril, las deducciones personales y su tope, y cómo obtener saldo a favor.",
        "Declaración anual para asalariados: quién debe presentarla y cómo sacar saldo a favor",
        "<li>Si solo tuviste un patrón y ganaste $400,000 o menos al año, normalmente no estás obligado.</li><li>Sí estás obligado si ganaste más de $400,000, tuviste dos o más patrones o dejaste de trabajar antes del 31 de diciembre.</li><li>Aunque no estés obligado, presentarla con tus deducciones puede darte saldo a favor.</li>",
        """
<p>Cada abril se repite la pregunta: “¿yo tengo que hacer declaración anual si solo trabajo de empleado?”. La respuesta depende de tu caso, y aunque no estés obligado, puede convenirte presentarla.</p>

<h2>Quién está obligado</h2>
<p>Si tus ingresos son por salarios, debes presentar la declaración anual si en el año:</p>
<ul>
<li>Ganaste <strong>más de $400,000</strong>.</li>
<li>Trabajaste para <strong>dos o más patrones</strong> al mismo tiempo.</li>
<li><strong>Dejaste de trabajar</strong> para tu patrón antes del 31 de diciembre.</li>
<li>Tuviste <strong>otros ingresos</strong> además del sueldo (rentas, actividad profesional, plataformas digitales, entre otros).</li>
<li>Pediste por escrito a tu patrón que no hiciera el cálculo anual por ti.</li>
</ul>
<p>Si solo tuviste un patrón todo el año, ganaste $400,000 o menos y tu patrón timbró correctamente tu nómina, normalmente no estás obligado.</p>

<h2>Cuándo se presenta</h2>
<p>Durante el mes de abril del año siguiente. La declaración del ejercicio 2026 se presenta del 1 al 30 de abril de 2027, en el portal del SAT, con tu RFC y contraseña o e.firma.</p>

<h2>Por qué puede convenirte aunque no estés obligado</h2>
<p>Al presentar la declaración puedes restar tus <strong>deducciones personales</strong>. Eso baja el impuesto del año y, si tu patrón ya te retuvo más, el SAT te devuelve la diferencia como <strong>saldo a favor</strong>.</p>

<h2>Deducciones personales más comunes</h2>
<ul>
<li>Honorarios médicos, dentales, de psicología y nutrición, y gastos hospitalarios.</li>
<li>Primas de seguros de gastos médicos mayores.</li>
<li>Intereses reales de tu crédito hipotecario.</li>
<li>Aportaciones voluntarias a tu afore o planes de retiro.</li>
<li>Colegiaturas, con límites por nivel escolar.</li>
<li>Gastos funerarios y donativos a instituciones autorizadas.</li>
</ul>
<div class="caja"><p><strong>Requisitos clave:</strong> cada gasto debe tener factura (CFDI) a tu RFC y, en el caso de gastos médicos, pagarse con tarjeta, transferencia o cheque, no en efectivo. Pide tus facturas desde ahora; en abril es tarde para conseguirlas.</p></div>

<h2>El tope de deducciones</h2>
<p>En general, el total de tus deducciones personales no puede superar lo que sea menor entre <strong>5 UMA anuales</strong> (alrededor de $214,000 con la UMA 2026) y el <strong>15% de tus ingresos totales</strong>. Las colegiaturas y las aportaciones voluntarias al retiro tienen sus propias reglas.</p>

<h2>Si no presentas estando obligado</h2>
<p>El SAT puede imponerte multas y cobrarte recargos y actualizaciones sobre el impuesto que hubieras tenido que pagar. Si se te pasó la fecha, preséntala cuanto antes: es mejor hacerlo antes de que te llegue un requerimiento.</p>
""", [R_G_REC, R_SUEL, R_G_FIN], "Impuestos", "Quién está obligado, la fecha de abril y cómo obtener saldo a favor."))
    out.append(guia("buro-de-credito.html",
        "Buró de Crédito: qué es, cuándo se borran los atrasos y cómo consultarlo gratis",
        "Guía del Buró de Crédito en México: no es una lista negra, plazos para borrar atrasos según el monto en UDIS, reporte gratuito cada 12 meses, cómo reclamar y el fraude de 'te borramos del Buró'.",
        "Buró de Crédito: qué es, cuándo se borran los atrasos y cómo consultarlo gratis",
        "<li>El Buró no es una lista negra: es tu historial de pagos, bueno o malo.</li><li>Los atrasos se borran con el tiempo según el monto: de 1 a 6 años.</li><li>Puedes consultar tu reporte gratis una vez cada 12 meses.</li>",
        """
<p>“Estoy en Buró” suele decirse como si fuera una condena. En realidad, todos los que alguna vez tuvimos una tarjeta, un préstamo o un celular a plazos aparecemos ahí. Lo que importa no es estar, sino <strong>cómo</strong> apareces.</p>

<h2>Qué es el Buró de Crédito</h2>
<p>Es una sociedad de información crediticia: una empresa que recibe de bancos, SOFIPOs, tiendas departamentales, financieras y compañías de telefonía el registro de <strong>cómo pagas</strong> tus créditos. Con esa información arma tu historial, que los otorgantes consultan (con tu autorización) antes de prestarte.</p>
<p>No es una lista negra ni “castiga” a nadie: si pagas a tiempo, tu historial es bueno y te abre la puerta a mejores tasas, más crédito y hasta un crédito hipotecario.</p>

<h2>Qué aparece en tu historial</h2>
<ul>
<li>Tus créditos abiertos y cerrados: tarjetas, préstamos personales, automotrices, hipotecarios, de nómina, de tiendas y de telefonía.</li>
<li>El límite o monto de cada crédito y lo que debes.</li>
<li>Si pagas a tiempo o con atraso, y de cuántos días.</li>
<li>Las consultas que han hecho las instituciones a tu historial.</li>
</ul>

<h2>Cuándo se borran los atrasos</h2>
<p>Los registros con atraso no se quedan para siempre. El plazo depende del monto del adeudo, medido en UDIS (unidades de inversión que se actualizan con la inflación):</p>
<table>
<tr><th>Monto del adeudo</th><th>Aproximado en pesos*</th><th>Se elimina después de</th></tr>
<tr><td>Hasta 25 UDIS</td><td>~$220</td><td>1 año</td></tr>
<tr><td>Más de 25 y hasta 500 UDIS</td><td>~$4,400</td><td>2 años</td></tr>
<tr><td>Más de 500 y hasta 1,000 UDIS</td><td>~$8,800</td><td>4 años</td></tr>
<tr><td>Más de 1,000 UDIS</td><td>más de ~$8,800</td><td>6 años</td></tr>
</table>
<p class="nota">*Con la UDI de alrededor de $8.81 de septiembre de 2026. La eliminación aplica siempre que el crédito no esté en un proceso judicial ni relacionado con un fraude, y los adeudos muy grandes (mayores a 400,000 UDIS) tienen reglas distintas.</p>
<div class="caja"><p><strong>Ojo:</strong> que un atraso se borre del Buró <strong>no</strong> significa que la deuda desaparezca. Lo que debes lo sigues debiendo, y el acreedor puede seguir cobrándolo por las vías legales.</p></div>

<h2>Cómo consultar tu reporte gratis</h2>
<p>Tienes derecho a un <strong>Reporte de Crédito Especial gratuito una vez cada 12 meses</strong>. Lo solicitas en <strong>burodecredito.com.mx</strong> con tus datos y la información de algún crédito que tengas o hayas tenido. Si lo pides más de una vez en el año, tiene costo.</p>

<h2>Qué revisar en tu reporte</h2>
<ul>
<li>Que todos los créditos sean tuyos: un crédito que no reconoces puede ser señal de robo de identidad.</li>
<li>Que los créditos que ya liquidaste aparezcan como cerrados y sin saldo.</li>
<li>Que los atrasos que aparecen sean reales.</li>
</ul>

<h2>Si encuentras un error</h2>
<p>Puedes presentar una <strong>reclamación</strong> directamente con el Buró de Crédito; ellos la turnan a la institución que reportó el dato para que lo corrija o lo justifique. Si no se resuelve, puedes acudir a la CONDUSEF.</p>

<h2>Cuidado con el fraude de “te borramos del Buró”</h2>
<p>Nadie puede borrarte del Buró a cambio de dinero. Los registros solo se eliminan por los plazos de ley o porque se corrija un error mediante reclamación. Si alguien te ofrece “limpiar tu historial” por un pago, es un fraude.</p>

<h2>Cómo construir un buen historial</h2>
<ul>
<li>Paga a tiempo, aunque sea el mínimo; y mejor aún, el pago para no generar intereses.</li>
<li>Usa poco de tu línea de crédito: no la tengas al tope.</li>
<li>No pidas créditos en muchos lugares al mismo tiempo.</li>
<li>Si vas a atrasarte, negocia antes con tu institución.</li>
</ul>
""", [R_G_TAR, R_G_MIN, R_G_SOF], "Crédito", "No es una lista negra: plazos para borrar atrasos, reporte gratis y fraudes."))
    out.append(guia("pago-minimo-tarjeta.html",
        "La trampa del pago mínimo de tu tarjeta de crédito: cómo se calcula y cómo salir",
        "Qué es el pago mínimo de la tarjeta de crédito, cómo lo calcula la regla de Banxico, por qué tu deuda baja tan lento y tres pasos para salir de la trampa.",
        "La trampa del pago mínimo: cómo se calcula y cómo salir",
        "<li>El pago mínimo evita el atraso, pero lo que no pagas sigue generando intereses.</li><li>Banxico fija cómo se calcula: un porcentaje pequeño del saldo o del límite, más intereses e IVA.</li><li>Pagar más del mínimo y atacar la tasa más alta acorta la deuda.</li>",
        """
<p>En tu estado de cuenta aparecen varias cantidades. La más baja, el <strong>pago mínimo</strong>, se ve muy cómoda. Pero pagar solo eso, mes tras mes, es una de las formas más caras de usar una tarjeta.</p>

<h2>Qué es el pago mínimo</h2>
<p>Es lo menos que debes pagar para que tu tarjeta no caiga en atraso y no te reporten como moroso. No es un descuento: todo lo que no pagas sigue generando intereses (más IVA) al mes siguiente.</p>

<h2>Cómo se calcula</h2>
<p>Banco de México establece que el pago mínimo debe ser la cantidad <strong>mayor</strong> entre:</p>
<ul>
<li>El <strong>1.5% del saldo</strong> deudor al corte, más los intereses del periodo y su IVA, y</li>
<li>El <strong>1.25% del límite de crédito</strong>, más los intereses del periodo y su IVA.</li>
</ul>
<p>Como buena parte de ese pago se va en intereses, el saldo que realmente debes baja muy despacio.</p>

<h2>Cuánto tiempo puede tardar</h2>
<p>Un ejemplo de la CONDUSEF, con una deuda de <strong>$10,000</strong> y una tasa anual de <strong>55%</strong>, mostró que pagando solo el mínimo se necesitaban <strong>234 mensualidades: unos 19 años y medio</strong>. Es un escenario de ejemplo; el tiempo real depende de tu tasa, tu límite y tu banco, pero ilustra por qué el mínimo es una trampa.</p>

<h2>Los otros pagos de tu estado de cuenta</h2>
<ul>
<li><strong>Pago para no generar intereses:</strong> si cubres esta cantidad, no pagas intereses por tus compras del periodo. Es la meta.</li>
<li><strong>Pago mínimo:</strong> evita el atraso, pero te cobra intereses sobre todo lo demás.</li>
</ul>

<h2>Tres pasos para salir de la trampa</h2>
<ol>
<li><strong>Deja de usar la tarjeta mientras la pagas.</strong> Si sigues comprando con ella, la deuda nunca baja.</li>
<li><strong>Paga más del mínimo, aunque sea un poco.</strong> Fija una cantidad cada mes y no la bajes.</li>
<li><strong>Si tienes varias tarjetas, ataca primero la de tasa más alta</strong> (método avalancha), sin dejar de pagar el mínimo en las demás. Si te motiva más ver avances rápidos, empieza por la de saldo más pequeño (bola de nieve).</li>
</ol>
<div class="caja"><p><strong>¿No puedes ni con el mínimo?</strong> Habla con tu banco <em>antes</em> de atrasarte. Muchas instituciones ofrecen reestructuras o planes de pago, y es mejor negociar que dañar tu historial.</p></div>
""", [R_G_TAR, R_G_BURO, R_AHO], "Crédito", "Cómo se calcula el mínimo, cuánto puede tardar tu deuda y 3 pasos para salir."))
    return out
