/* ¿Ya está demostrado? Semáforo de tres luces.
   Verde: TC018 (el enunciado es el correcto: experiments/TC018/RESULTADOS.md) y TC023 (la zeta es la de verdad: experiments/TC023/RESULTADOS.md).
   Amarillo: 175 187 piezas = módulos .lean de la prueba (experiments/TC014/RESULTADOS.md, H1; prereg/B1-build-completo-alpoge-war.md, H2).
             2 014 compiladas sin errores en el piloto B0 (experiments/B0/RESULTADOS.md, M1 y H3: 0 líneas «error:»).
             42 a 47 horas: estimación de B0 (experiments/B0/RESULTADOS.md, M2). B1 sigue corriendo y no tiene resultados en evidence/.
             «Qué créeme usa» = TC017 (prereg/B1-build-completo-alpoge-war.md, «Qué NO dice»).
   Gris: las matemáticas de fondo las revisan personas (docs/alpoge/REVISION-remark.md). */
const DUR = 12, T_QUIETO = 11.4;
const PIEZAS = 175187, ARMADAS = 2014;
const fmtN = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
const BX = 140, BW = 616, BY = 240, BH = 28;
function luz(y, color, on) {
  return '<circle cx="65" cy="' + y + '" r="27" fill="' + (on > 0 ? color : "var(--borde)") + '" stroke="var(--tinta)" stroke-width="2.5" opacity="' + (0.35 + 0.65 * on).toFixed(3) + '"/>';
}
function caja(y, h, fondo, borde, op) {
  return '<rect x="122" y="' + y + '" width="654" height="' + h + '" rx="16" fill="' + fondo + '" stroke="' + borde + '" stroke-width="2.5" opacity="' + op.toFixed(3) + '"/>';
}
function dibujar(t) {
  let s = titulo("¿Ya está demostrado?");
  const o1 = suave(fase(t, 0.4, 0.9)), o2 = suave(fase(t, 2.8, 3.3)), o3 = suave(fase(t, 7.8, 8.3));
  s += '<rect x="30" y="66" width="70" height="356" rx="20" fill="var(--gris-suave)" stroke="var(--tinta)" stroke-width="2.5"/>';
  s += luz(110, "var(--verde)", o1) + luz(246, "var(--amarillo)", o2) + luz(380, "var(--gris)", o3);
  // Verde
  s += caja(68, 86, "var(--verde-suave)", "var(--verde)", o1);
  s += texto(142, 102, "Ya comprobado ✓", { a: "start", f: 26, w: 800, op: o1 });
  s += texto(142, 136, "La pregunta está bien escrita y la zeta es la de verdad.", { a: "start", f: 21, op: o1, max: 620 });
  // Amarillo
  s += caja(164, 160, "var(--amarillo-suave)", "var(--naranja)", o2);
  s += texto(142, 198, "Falta: armar el rompecabezas", { a: "start", f: 26, w: 800, op: o2 });
  s += texto(142, 226, "Tiene " + fmtN(PIEZAS) + " piezas. Lean revisa cada una.", { a: "start", f: 21, op: o2, max: 620 });
  if (o2 > 0) {
    let b = '<g opacity="' + o2.toFixed(3) + '">';
    b += '<rect x="' + BX + '" y="' + BY + '" width="' + BW + '" height="' + BH + '" rx="6" fill="var(--ficha)" stroke="var(--tinta)" stroke-width="2"/>';
    for (let k = 1; k < 28; k++) { const x = BX + k * BW / 28; b += '<line x1="' + x.toFixed(1) + '" y1="' + BY + '" x2="' + x.toFixed(1) + '" y2="' + (BY + BH) + '" stroke="var(--borde)" stroke-width="1.5"/><circle cx="' + x.toFixed(1) + '" cy="' + (BY + BH / 2 + (k % 2 ? -4 : 4)) + '" r="4" fill="var(--ficha)" stroke="var(--borde)" stroke-width="1.5"/>'; }
    const f = suave(fase(t, 3.6, 5.0));
    const hechas = Math.round(ARMADAS * f);
    const ancho = Math.max(f > 0 ? 3 : 0, BW * hechas / PIEZAS);
    b += '<rect x="' + BX + '" y="' + BY + '" width="' + ancho.toFixed(2) + '" height="' + BH + '" fill="var(--verde)"/>';
    if (t > 5.4) {
      const corre = (t * 40) % 24;
      b += '<clipPath id="resto"><rect x="' + (BX + ancho + 2) + '" y="' + (BY + 2) + '" width="' + (BW - ancho - 4) + '" height="' + (BH - 4) + '" rx="4"/></clipPath>';
      b += '<g clip-path="url(#resto)" opacity="0.55">';
      for (let x = BX - 40 + corre; x < BX + BW + 40; x += 24) b += '<path d="M' + x.toFixed(1) + " " + (BY + BH) + " l14 -" + BH + " l8 0 l-14 " + BH + ' z" fill="var(--amarillo)"/>';
      b += "</g>";
      b += texto(BX + BW / 2 + 30, BY + 20, "armando el resto… (en curso)", { f: 18, w: 700, op: suave(fase(t, 5.4, 5.8)) });
    }
    b += '<path d="M' + (BX + 4) + " " + (BY + BH + 4) + " l-7 10 l14 0 z" + '" fill="var(--tinta)" opacity="' + f.toFixed(3) + '"/>';
    b += texto(BX + 16, BY + BH + 20, fmtN(hechas) + " armadas en la prueba piloto, sin errores.", { a: "start", f: 18, op: f, max: 600 });
    b += "</g>";
    s += b;
  }
  s += texto(BX, 314, "Cálculo: 42 a 47 horas. Después: ver qué «créeme» usa.", { a: "start", f: 18, op: suave(fase(t, 5.8, 6.3)) * o2, c: "suave", max: 620 });
  // Gris
  s += caja(334, 90, "var(--gris-suave)", "var(--gris)", o3);
  s += texto(142, 368, "Solo personas", { a: "start", f: 26, w: 800, op: o3 });
  s += texto(142, 402, "Las matemáticas de fondo las revisan matemáticos.", { a: "start", f: 21, op: o3, max: 620 });
  s += cartel(["Todavía se está revisando."], suave(fase(t, 9.8, 10.2)));
  return s;
}
