/* El cocinero que pone sal a propósito. Las 10 galletas con sal son las 10 trampas (M1 a M10) de TC015.
   Quién atrapa cada una sale de experiments/TC015/RESULTADOS.md (tabla «Veredictos»):
   catador 1 = escáner de tamnd (S-tamnd) atrapa M1, M2, M3, M6, M9 y M10 (6);
   catador 2 = nuestro escáner (S-nuestro) atrapa además M7 (7 en total);
   a los dos se les escapan M4, M5 y M8 (3 de 10). */
const DUR = 12, T_QUIETO = 11.4;
const QUIEN = [1, 1, 1, 0, 0, 1, 2, 0, 1, 1];   // 1 = la atrapa el catador 1; 2 = solo el catador 2; 0 = se escapa
const V = 150, XS = 116, XC = [0, 300, 520], XFIN = 640, YB = 300, YG = 282;
const SALE = i => 0.5 + i * 0.62;
const LLEGA = (i, x) => SALE(i) + (x - XS) / V;
const plan = (() => {
  const c = [0, 0, 0], e = { n: 0 }, p = [];
  QUIEN.forEach((q, i) => { if (q) p.push({ q, puesto: c[q]++ }); else p.push({ q, puesto: e.n++ }); });
  return p;
})();
function galletaSal(x, y, r, op) {
  let s = '<g opacity="' + op.toFixed(3) + '"><circle class="galleta" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '"/>';
  [[-6, -6], [6, -4], [-2, 5], [7, 6], [-8, 3]].forEach(([a, b]) => {
    const k = r / 17;
    s += '<rect x="' + (x + a * k - 2.2 * k).toFixed(1) + '" y="' + (y + b * k - 2.2 * k).toFixed(1) + '" width="' + (4.4 * k).toFixed(1) + '" height="' + (4.4 * k).toFixed(1) + '" fill="var(--sal)" stroke="var(--tinta-suave)" stroke-width="0.8"/>';
  });
  return s + "</g>";
}
function cocinero(t) {
  const x = 52, y = 230;
  const sacude = Math.sin(t * 16) * 12 * (t < 6.3 ? 1 : 0);
  return '<g stroke="var(--tinta)" stroke-width="2.5">' +
    '<path d="M' + (x - 24) + " " + (y - 30) + " q-8 -26 12 -26 q12 -16 24 0 q20 0 12 26 z" + '" fill="#ffffff"/>' +
    '<rect x="' + (x - 22) + '" y="' + (y - 32) + '" width="44" height="10" fill="#ffffff"/>' +
    '<circle cx="' + x + '" cy="' + y + '" r="22" fill="var(--amarillo)"/>' +
    '<circle cx="' + (x - 7) + '" cy="' + (y - 4) + '" r="2" fill="var(--sobre-amarillo)" stroke="none"/><circle cx="' + (x + 7) + '" cy="' + (y - 4) + '" r="2" fill="var(--sobre-amarillo)" stroke="none"/>' +
    '<path d="M' + (x - 8) + " " + (y + 8) + " q8 6 16 0" + '" fill="none"/>' +
    '<g transform="rotate(' + sacude.toFixed(1) + " " + (x + 40) + " " + (y + 10) + ')"><rect x="' + (x + 30) + '" y="' + (y - 6) + '" width="20" height="30" rx="5" fill="#ffffff"/>' +
    '<text x="' + (x + 40) + '" y="' + (y + 14) + '" font-size="11" text-anchor="middle" stroke="none" style="fill:#1b2a49" font-weight="700">SAL</text></g></g>' +
    texto(x, y + 56, "Cocinero", { f: 18, w: 700 });
}
function catador(k, t) {
  const x = XC[k], y = 192;
  let reaccion = null;
  QUIEN.forEach((q, i) => {
    const pasa = k === 1 || q !== 1;   // al catador 2 solo llegan las que el 1 no atrapó
    const ll = LLEGA(i, x);
    if (pasa && t >= ll && t < ll + 0.75) reaccion = q === k ? "sal" : "rica";
  });
  const atrapadas = QUIEN.filter((q, i) => q === k && t >= LLEGA(i, x)).length;
  let s = '<g stroke="var(--tinta)" stroke-width="2.5"><circle cx="' + x + '" cy="' + y + '" r="30" fill="var(--amarillo)"/>';
  if (reaccion === "sal") {
    s += '<path d="M' + (x - 13) + " " + (y - 10) + " l6 4 l-6 4 M" + (x + 13) + " " + (y - 10) + " l-6 4 l6 4" + '" fill="none" stroke="var(--sobre-amarillo)"/>';
    s += '<path d="M' + (x - 12) + " " + (y + 13) + " q4 -6 8 0 q4 6 8 0 q4 -6 8 0" + '" fill="none" stroke="var(--sobre-amarillo)"/>';
  } else {
    s += '<circle cx="' + (x - 10) + '" cy="' + (y - 6) + '" r="3" fill="var(--sobre-amarillo)" stroke="none"/><circle cx="' + (x + 10) + '" cy="' + (y - 6) + '" r="3" fill="var(--sobre-amarillo)" stroke="none"/>';
    s += '<path d="M' + (x - 11) + " " + (y + 9) + " q11 " + (reaccion === "rica" ? 12 : 6) + " 22 0" + '" fill="none" stroke="var(--sobre-amarillo)"/>';
  }
  s += "</g>";
  if (reaccion) {
    const ok = reaccion === "sal";
    s += '<rect x="' + (x - 56) + '" y="' + (y - 92) + '" width="112" height="44" rx="14" fill="' + (ok ? "var(--verde-suave)" : "var(--naranja-suave)") + '" stroke="' + (ok ? "var(--verde)" : "var(--naranja)") + '" stroke-width="2.5"/>';
    s += texto(x, y - 61, ok ? "¡Sal!" : "¡Rica!", { c: ok ? "f-verde" : "f-naranja", f: 26, w: 800 });
  }
  s += texto(x, y + 54, "Catador " + k, { f: 20, w: 700 });
  // Bandeja de las atrapadas, debajo de la banda
  s += '<rect x="' + (x - 82) + '" y="' + (YB + 26) + '" width="164" height="50" rx="12" fill="var(--verde-suave)" stroke="var(--verde)" stroke-width="2"/>';
  s += texto(x, YB + 98, "atrapó " + atrapadas, { c: "f-verde", f: 20, w: 700 });
  return s;
}
function dibujar(t) {
  let s = titulo("¿El catador nota la sal?");
  const puestas = QUIEN.filter((q, i) => t >= SALE(i)).length;
  const atrap = QUIEN.filter((q, i) => q && t >= LLEGA(i, XC[q])).length;
  const esc = QUIEN.filter((q, i) => !q && t >= LLEGA(i, XFIN)).length;
  s += texto(400, 84, "Trampas: " + puestas + "  ·  Atrapadas: " + atrap + "  ·  Se escaparon: " + esc, { f: 24, w: 700, max: 560 });
  // Banda
  s += '<rect x="96" y="' + YB + '" width="' + (XFIN - 96 + 20) + '" height="16" rx="8" fill="var(--gris-suave)" stroke="var(--tinta-suave)" stroke-width="2.5"/>';
  for (let k = 0; k < 12; k++) { const x = 110 + ((k * 46 + t * V) % 552); s += '<line x1="' + x.toFixed(1) + '" y1="' + (YB + 4) + '" x2="' + (x - 8).toFixed(1) + '" y2="' + (YB + 12) + '" stroke="var(--tinta-suave)" stroke-width="2"/>'; }
  // Caja de las que se escapan
  s += '<rect x="672" y="' + (YB - 46) + '" width="118" height="136" rx="12" fill="var(--naranja-suave)" stroke="var(--naranja)" stroke-width="2.5"/>';
  s += texto(731, YB - 58, "Se escaparon", { c: "f-naranja", f: 19, w: 700 });
  s += cocinero(t) + catador(1, t) + catador(2, t);
  // Galletas
  QUIEN.forEach((q, i) => {
    const t0 = SALE(i);
    if (t < t0) return;
    const p = plan[i];
    const aparece = suave(fase(t, t0, t0 + 0.25));
    if (q) {
      const xc = XC[q], ll = LLEGA(i, xc);
      if (t < ll) { s += galletaSal(XS + (t - t0) * V, YG, 17, aparece); return; }
      const f = suave(fase(t, ll + 0.2, ll + 0.7));
      const tx = xc - 60 + p.puesto * 24, ty = YB + 51;
      s += galletaSal(mezcla(xc, tx, f), mezcla(YG, ty, f) - Math.sin(f * Math.PI) * 30, mezcla(17, 11, f), 1);
      if (f >= 1) s += texto(tx, ty - 14, "✓", { c: "f-verde", f: 16, w: 800 });
    } else {
      const ll = LLEGA(i, XFIN);
      if (t < ll) { s += galletaSal(XS + (t - t0) * V, YG, 17, aparece); return; }
      const f = suave(fase(t, ll, ll + 0.4));
      const ty = YB - 14 + p.puesto * 34, tx = 731;
      s += galletaSal(mezcla(XFIN, tx, f), mezcla(YG, ty, f), mezcla(17, 15, f), 1);
    }
  });
  if (t < 2.6) s += cartel(["El cocinero pone sal a propósito en 10 galletas."]);
  else if (t < 9) s += cartel(["¿Los catadores notan la sal?"]);
  else s += cartel(["3 de 10 trampas se escaparon de los dos.", "Por eso se usan varios catadores distintos."], suave(fase(t, 9, 9.4)));
  return s;
}
