/* Parámetros fiscales 2026 (México). Revisar cada enero/febrero.
   Fuentes: Anexo 8 RMF 2026 (DOF 28/12/2025), UMA 2026 (INEGI, DOF 09/01/2026),
   Decreto de subsidio para el empleo (DOF 31/12/2025), LIF 2026 art. 24. */
var FISCAL = {
  anio: 2026,
  umaDiaria: 117.31,
  umaMensual: 3566.22,
  salarioMinimo: 315.04,            // zona general, diario
  aguinaldoExentoUMA: 30,           // art. 93 LISR
  subsidioMensual: 535.65,          // 15.02% UMA mensual (feb-dic 2026)
  subsidioLimite: 11492.66,         // ingreso mensual máximo para subsidio
  retencionIntereses: 0.009,        // 0.90% anual sobre capital
  factorIntegracion: 1.0493,        // prestaciones mínimas: 15 días aguinaldo, 12 vacaciones, 25% prima
  imssObreroFijo: 0.0025 + 0.00375 + 0.00625 + 0.01125, // prest. en dinero, GMP, IV, CyV
  imssObreroExcedente: 0.004,       // sobre SBC que exceda 3 UMA
  topeSBC_UMA: 25,
  tarifaMensual: [
    [0.01, 0, 0.0192],
    [844.60, 16.22, 0.0640],
    [7168.52, 420.95, 0.1088],
    [12598.03, 1011.68, 0.1600],
    [14644.65, 1339.14, 0.1792],
    [17533.64, 1856.84, 0.2136],
    [35362.84, 5665.16, 0.2352],
    [55736.69, 10457.09, 0.3000],
    [106410.51, 25659.23, 0.3200],
    [141880.67, 37009.69, 0.3400],
    [425642.00, 133488.54, 0.3500]
  ]
};

function isrMensual(base){
  if (!(base > 0)) return 0;
  var t = FISCAL.tarifaMensual, fila = t[0];
  for (var i = 0; i < t.length; i++){ if (base >= t[i][0]) fila = t[i]; }
  return fila[1] + (base - fila[0]) * fila[2];
}

function pesos(n){
  return n.toLocaleString('es-MX', {style:'currency', currency:'MXN', minimumFractionDigits:2, maximumFractionDigits:2});
}

function num(id){
  var v = parseFloat(String(document.getElementById(id).value).replace(/[, $]/g,''));
  return isNaN(v) ? 0 : v;
}
