/* Equilibristas: cada uno es un cero. Dónde va cada uno sale de las alturas de los 7 primeros ceros de verdad,
   copiadas tal cual de site/datos/ceros.json («gamma», tabla zeros1 de Odlyzko, evidence/A/zeros1.gz). El equilibrista rojo es IMAGINARIO. */
const DUR = 12, T_QUIETO = 11.4;
const GAMMA = ["14.134725142", "21.022039639", "25.010857580", "30.424876126", "32.935061588", "37.586178159", "40.918719012"];
const G0 = +GAMMA[0], G1 = +GAMMA[GAMMA.length - 1];
const XE = g => 110 + (g - G0) / (G1 - G0) * 580;
const Y0 = 250, XF = 400;
function vaiven(t) { return t < 6.3 ? 0 : t > 9.6 ? 0 : Math.exp(-(t - 6.3) * 0.9) * Math.min(1, (t - 6.3) * 4); }
function yCuerda(x, t) { return Y0 + 12 * vaiven(t) * Math.sin(Math.PI * (x - 60) / 680) * Math.sin(t * 11); }
function equilibrista(x, y, ang, op, imaginario) {
  const trazo = imaginario ? 'stroke="var(--rojo)" stroke-dasharray="5 4"' : 'stroke="var(--tinta)"';
  const cabeza = imaginario ? 'fill="var(--rojo-suave)" stroke="var(--rojo)" stroke-dasharray="4 3"' : 'fill="var(--amarillo)" stroke="var(--tinta)"';
  return '<g opacity="' + op.toFixed(3) + '" transform="rotate(' + ang.toFixed(2) + " " + x.toFixed(1) + " " + y.toFixed(1) + ')" stroke-width="3.5" stroke-linecap="round" fill="none">' +
    '<path d="M' + (x - 8) + " " + y + " L" + x + " " + (y - 26) + " L" + (x + 8) + " " + y + '" ' + trazo + "/>" +
    '<path d="M' + x + " " + (y - 26) + " L" + x + " " + (y - 52) + '" ' + trazo + "/>" +
    '<path d="M' + (x - 34) + " " + (y - 40) + " L" + (x + 34) + " " + (y - 40) + '" ' + trazo + ' stroke-width="3"/>' +
    '<path d="M' + (x - 16) + " " + (y - 40) + " L" + x + " " + (y - 47) + " L" + (x + 16) + " " + (y - 40) + '" ' + trazo + "/>" +
    '<circle cx="' + (x - 34) + '" cy="' + (y - 40) + '" r="4" ' + cabeza.replace(/stroke-dasharray="[^"]*"/, "") + ' stroke-width="2"/>' +
    '<circle cx="' + (x + 34) + '" cy="' + (y - 40) + '" r="4" ' + cabeza.replace(/stroke-dasharray="[^"]*"/, "") + ' stroke-width="2"/>' +
    '<circle cx="' + x + '" cy="' + (y - 64) + '" r="11" ' + cabeza + ' stroke-width="2.5"/></g>';
}
function dibujar(t) {
  let s = "";
  if (t < 5) s += titulo("Cada equilibrista es un cero");
  else if (t < 9.4) s += titulo("¿Y si uno se saliera de la cuerda?");
  else s += titulo("Todos los ceros hallados están en la cuerda");
  // Postes y cuerda
  s += '<path d="M60 ' + Y0 + " L60 352 M740 " + Y0 + ' L740 352 M44 352 L76 352 M724 352 L756 352" stroke="var(--tinta-suave)" stroke-width="5" stroke-linecap="round"/>';
  let cuerda = "";
  for (let k = 0; k <= 40; k++) { const x = 60 + k * 17; cuerda += (k ? " L" : "M") + x + " " + yCuerda(x, t).toFixed(1); }
  s += '<path d="' + cuerda + '" stroke="var(--rojo)" stroke-width="5" fill="none" stroke-linecap="round"/>';
  s += texto(30, Y0 + 14, "½", { c: "f-rojo", f: 42, w: 800 });
  const v = vaiven(t);
  GAMMA.forEach((g, i) => {
    const x = XE(+g), a = 0.3 + i * 0.6, f = suave(fase(t, a, a + 0.45));
    if (f <= 0) return;
    const y = yCuerda(x, t) - (1 - f) * 70;
    const ang = Math.sin(t * 2.4 + i * 1.7) * (3 + 26 * v);
    s += equilibrista(x, y, ang, f, false);
    s += texto(x, Y0 + 30, (+g).toFixed(2).replace(".", ","), { c: "suave", f: 17, op: f });
  });
  const fN = t < 5 ? suave(fase(t, 4.3, 4.8)) : t > 9.4 ? suave(fase(t, 9.4, 9.9)) : 0;
  s += texto(400, Y0 + 62, "Dibujo. Los números dicen dónde está cada cero de verdad.", { c: "suave", f: 18, op: fN, max: 640 });
  // El imaginario
  if (t >= 5 && t < 9.6) {
    const op = suave(fase(t, 5, 5.4)) * (1 - suave(fase(t, 9.0, 9.5)));
    const baja = suave(fase(t, 5.6, 6.3));
    const y = Y0 + baja * 92;
    s += equilibrista(XF, y, baja * 28, op, true);
    s += texto(XF + 58, y - 34, "imaginario", { c: "f-rojo", f: 22, w: 700, a: "start", op: op * baja });
    s += texto(XF + 58, y - 8, "nadie ha visto uno así", { c: "f-rojo", f: 17, a: "start", op: op * baja });
  }
  if (t < 5) s += cartel(["Todos caminan sobre la misma cuerda: ½."]);
  else if (t < 9.4) s += cartel(["Todo se tambalea:", "la hipótesis sería falsa."]);
  else s += cartel(["La hipótesis dice: nunca se sale ninguno."]);
  return s;
}
