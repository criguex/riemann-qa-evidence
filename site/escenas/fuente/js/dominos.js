/* Dominós: cada ficha es un paso de la prueba. Primero una fila completa; después una con un hueco («sorry»). Todo es un dibujo, sin cifras de datos. */
const DUR = 12, T_QUIETO = 9.4;
const NF = 11, S = 62, W = 16, H = 100, BASE = 330, X0 = 64, HUECO = 6;
const APOYO = Math.asin((S - W) / H) * 180 / Math.PI;
const TA = 0.6, TB = 5.8, PASO_T = 0.3, CAE = 0.26;
function ficha(i, ang, color) {
  const x = X0 + i * S, px = x + W, cx = x + W / 2;
  const relleno = color === "verde" ? "var(--verde-suave)" : "var(--ficha)";
  const borde = color === "verde" ? "var(--verde)" : color === "gris" ? "var(--gris)" : "var(--tinta)";
  return '<g transform="rotate(' + ang.toFixed(2) + " " + px + " " + BASE + ')">' +
    '<rect x="' + x + '" y="' + (BASE - H) + '" width="' + W + '" height="' + H + '" rx="3" fill="' + relleno + '" stroke="' + borde + '" stroke-width="3"/>' +
    '<line x1="' + x + '" y1="' + (BASE - H / 2) + '" x2="' + px + '" y2="' + (BASE - H / 2) + '" stroke="' + borde + '" stroke-width="2"/>' +
    '<circle cx="' + cx + '" cy="' + (BASE - H * 0.75) + '" r="3" fill="' + borde + '"/>' +
    '<circle cx="' + cx + '" cy="' + (BASE - H * 0.32) + '" r="3" fill="' + borde + '"/><circle cx="' + cx + '" cy="' + (BASE - H * 0.18) + '" r="3" fill="' + borde + '"/></g>';
}
function fila(t, t0, hueco) {
  let s = "", ultimaCaida = -1;
  for (let i = 0; i < NF; i++) {
    if (i === hueco) {
      const x = X0 + i * S;
      s += '<rect x="' + x + '" y="' + (BASE - H) + '" width="' + W + '" height="' + H + '" rx="3" fill="none" stroke="var(--rojo)" stroke-width="3" stroke-dasharray="7 5"/>';
      s += texto(x + W / 2, BASE + 30, "hueco", { c: "f-rojo", f: 19, w: 700 });
      continue;
    }
    const llega = hueco >= 0 && i > hueco;
    const ti = t0 + i * PASO_T;
    const sinSiguiente = i === NF - 1 || i + 1 === hueco;
    const fin = i === NF - 1 ? 70 : sinSiguiente ? 84 : APOYO;
    const f = llega ? 0 : suave(fase(t, ti, ti + (sinSiguiente ? 0.45 : CAE)));
    if (f > 0.5) ultimaCaida = i;
    s += ficha(i, f * fin, f > 0.5 ? "verde" : llega && t > t0 + hueco * PASO_T ? "gris" : "tinta");
    if (f >= 1) s += texto(X0 + i * S + W / 2, BASE - H - 22, "✓", { c: "f-verde", f: 26, w: 800 });
    if (i !== hueco) s += texto(X0 + i * S + W / 2, BASE + 30, String(i + 1), { c: "suave", f: 17 });
  }
  return s;
}
function dibujar(t) {
  let s = "";
  s += '<line x1="40" y1="' + (BASE + 2) + '" x2="760" y2="' + (BASE + 2) + '" stroke="var(--tinta-suave)" stroke-width="3"/>';
  if (t < 5.2) {
    s += titulo("Lean revisa paso por paso");
    const op = 1 - suave(fase(t, 4.9, 5.2));
    s += '<g opacity="' + op.toFixed(3) + '">' + fila(t, TA, -1);
    const fMeta = suave(fase(t, TA + (NF - 1) * PASO_T + 0.45, TA + (NF - 1) * PASO_T + 0.8));
    s += texto(400, 134, "¡Llegó al final! ✓", { c: "f-verde", f: 32, w: 800, op: fMeta }) + "</g>";
    const empuje = suave(fase(t, 0.1, 0.5)) * (1 - suave(fase(t, 0.7, 0.9)));
    s += texto(X0 - 30, BASE - 70, "→", { f: 34, w: 800, op: empuje });
    s += cartel(["Cada ficha es un paso de la prueba.", "Lean revisa que cada una empuje a la otra."]);
  } else {
    s += titulo(t < 10.6 ? "¿Y si falta una ficha?" : "Lean avisa si falta una ficha");
    const op = suave(fase(t, 5.2, 5.5));
    s += '<g opacity="' + op.toFixed(3) + '">' + fila(t, TB, HUECO);
    const xh = X0 + HUECO * S + W / 2;
    s += texto(xh, BASE - H - 56, "«sorry»", { c: "f-rojo", f: 26, w: 800 });
    const fPara = suave(fase(t, TB + (HUECO - 1) * PASO_T + 0.5, TB + (HUECO - 1) * PASO_T + 0.8));
    s += texto(400, 134, "¡Se paró aquí!", { c: "f-rojo", f: 32, w: 800, op: fPara }) + "</g>";
    const empuje = suave(fase(t, 5.3, 5.7)) * (1 - suave(fase(t, 5.9, 6.1)));
    s += texto(X0 - 30, BASE - 70, "→", { f: 34, w: 800, op: empuje });
    if (t < 10.6) s += cartel(["Aquí falta una ficha: un «sorry».", "«Sorry» es «créeme, lo hago después»."]);
    else s += cartel(["Lean avisa dónde falta una ficha.", "Después le preguntamos qué «créeme» usó."], suave(fase(t, 10.6, 11)));
  }
  return s;
}
