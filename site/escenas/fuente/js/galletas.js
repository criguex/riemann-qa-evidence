/* Galletas: 12 se reparte parejo de varias formas; 7 no. Los números 12 y 7 son un ejemplo y todo se calcula aquí mismo. */
const DUR = 12, T_QUIETO = 11.4;
const FASES = [
  { t: 0, n: 12, g: 0 }, { t: 1.2, n: 12, g: 2 }, { t: 2.6, n: 12, g: 3 }, { t: 4.0, n: 12, g: 4 }, { t: 5.4, n: 12, g: 6 },
  { t: 6.8, n: 7, g: 0 }, { t: 7.6, n: 7, g: 2 }, { t: 9.0, n: 7, g: 3 }, { t: 10.4, n: 7, g: 1 }
];
const PASO = 54, R = 21, YC = 258, FILA = 50;
function acomodo(n, g) {
  const pos = [], platos = [], caras = [], sobran = [];
  if (g === 0) {
    for (let j = 0; j < n; j++) pos.push([400 + (j - (n - 1) / 2) * PASO, YC]);
    return { pos, platos, caras, sobran };
  }
  const k = Math.floor(n / g), r = n - g * k;
  const cx = r ? 360 : 410;
  for (let i = 0; i < g; i++) {
    const y = YC + (i - (g - 1) / 2) * FILA;
    const x0 = cx - (k * PASO) / 2;
    platos.push([x0 - 8, y - 24, k * PASO + 16, 48]);
    caras.push([x0 - 36, y]);
    for (let j = 0; j < k; j++) pos.push([cx + (j - (k - 1) / 2) * PASO, y]);
  }
  for (let m = 0; m < r; m++) { const p = [cx + (k * PASO) / 2 + 90 + m * PASO, YC]; pos.push(p); sobran.push(p); }
  return { pos, platos, caras, sobran };
}
function galleta(x, y, op, esc = 1) {
  const r = R * esc;
  return '<g opacity="' + op.toFixed(3) + '"><circle class="galleta" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '"/>' +
    [[-7, -6], [6, -4], [-1, 7]].map(([a, b]) => '<circle class="chispa" cx="' + (x + a * esc).toFixed(1) + '" cy="' + (y + b * esc).toFixed(1) + '" r="' + (3 * esc).toFixed(1) + '"/>').join("") + "</g>";
}
function cara(x, y, op) {
  return '<g opacity="' + op.toFixed(3) + '"><circle cx="' + x + '" cy="' + y + '" r="15" fill="var(--amarillo)" stroke="var(--tinta)" stroke-width="2"/>' +
    '<circle cx="' + (x - 5) + '" cy="' + (y - 3) + '" r="2" fill="var(--sobre-amarillo)"/><circle cx="' + (x + 5) + '" cy="' + (y - 3) + '" r="2" fill="var(--sobre-amarillo)"/>' +
    '<path d="M' + (x - 6) + " " + (y + 4) + " Q" + x + " " + (y + 10) + " " + (x + 6) + " " + (y + 4) + '" stroke="var(--sobre-amarillo)" stroke-width="2" fill="none"/></g>';
}
function estado(f) {
  if (f.n === 12 && f.g === 0) return ["¿Cómo las reparto parejo entre amigos?", "suave"];
  if (f.n === 12) return [f.g + " amigos: " + 12 / f.g + " para cada uno ✓", "f-verde"];
  if (f.g === 0) return ["Ahora pruebo con 7 galletas.", "suave"];
  if (f.g === 1) return ["Solo se puede todas juntas ✓", "f-verde"];
  return [f.g + " amigos: " + Math.floor(7 / f.g) + " para cada uno… ¡sobra 1! ✗", "f-rojo"];
}
function dibujar(t) {
  let p = 0; while (p + 1 < FASES.length && t >= FASES[p + 1].t) p++;
  const F = FASES[p], A = p > 0 ? FASES[p - 1] : null;
  const f = suave(fase(t, F.t, F.t + 0.6));
  const ahora = acomodo(F.n, F.g), antes = A && A.n === F.n ? acomodo(A.n, A.g) : null;
  let s = "";
  s += titulo(F.n + " galletas");
  const [est, clase] = estado(F);
  s += texto(400, 94, est, { c: clase, f: 27, w: 700, op: f, max: 740 });
  if (antes) {
    antes.platos.forEach(([x, y, w, h]) => { s += '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="24" fill="var(--gris-suave)" stroke="var(--borde)" stroke-width="2" opacity="' + (1 - f).toFixed(3) + '"/>'; });
    antes.caras.forEach(([x, y]) => { s += cara(x, y, 1 - f); });
  }
  if (A && A.n !== F.n) { const se = 1 - suave(fase(t, F.t, F.t + 0.3)); acomodo(A.n, A.g).pos.forEach(([x, y]) => { s += galleta(x, y, se); }); }
  const entra = suave(fase(t, F.t + 0.25, F.t + 0.7));
  ahora.platos.forEach(([x, y, w, h]) => { s += '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="24" fill="var(--gris-suave)" stroke="var(--borde)" stroke-width="2" opacity="' + f.toFixed(3) + '"/>'; });
  if (F.g > 1) ahora.caras.forEach(([x, y]) => { s += cara(x, y, f); });
  ahora.pos.forEach(([x, y], i) => {
    if (antes) { const [x0, y0] = antes.pos[i]; s += galleta(mezcla(x0, x, f), mezcla(y0, y, f), 1); }
    else s += galleta(x, mezcla(y - 50, y, entra), entra);
  });
  ahora.sobran.forEach(([x, y]) => {
    const pulso = 1 + 0.08 * Math.sin(t * 10);
    s += '<circle cx="' + x + '" cy="' + y + '" r="' + (32 * pulso).toFixed(1) + '" fill="none" stroke="var(--rojo)" stroke-width="3.5" stroke-dasharray="7 5" opacity="' + f.toFixed(3) + '"/>';
    s += texto(x, y + 60, "sobra", { c: "f-rojo", f: 24, w: 700, op: f });
  });
  if (F.n === 7 && F.g === 1) s += texto(400, YC + 62, "1 grupo de 7", { c: "f-verde", f: 24, w: 700, op: f });
  if (t < 1.2) s += cartel(["Vamos a repartir galletas entre amigos."]);
  else if (t < 6.8) s += cartel(["12 sí se deja repartir parejo."]);
  else if (t < 10.4) s += cartel(["Con 7 galletas, siempre sobra una."]);
  else s += cartel(["7 es un número primo:", "no se deja repartir parejo."], suave(fase(t, 10.4, 10.8)));
  return s;
}
