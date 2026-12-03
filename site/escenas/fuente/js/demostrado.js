/* ¿Ya está demostrado? Semáforo de tres luces.
   Verde: TC018 (el enunciado es el correcto: experiments/TC018/RESULTADOS.md) y TC023 (la zeta es la de verdad: experiments/TC023/RESULTADOS.md).
   Verde, segunda caja (al día el 2026-12-03): 175 187 piezas = módulos .lean de la prueba (experiments/TC014/RESULTADOS.md, H1);
             las 175 187 compiladas, exit 0 y 0 líneas «error:» en B1-b (experiments/B1/RESULTADOS.md).
             Los 3 «créeme» de siempre (propext, Classical.choice, Quot.sound): TC017-c (experiments/TC017/RESULTADOS.md).
             Otro revisor la aceptó entera: con-leche, TC021-c2 (1 468 414 declaraciones) y TC021-c3 (--compare, 5 de 5 enunciados)
             (experiments/TC021-c/RESULTADOS-c2.md y RESULTADOS-c3.md).
   Gris: las matemáticas de fondo las revisan personas (docs/alpoge/REVISION-remark.md). */
const DUR = 12, T_QUIETO = 11.4;
const PIEZAS = 175187, ARMADAS = 175187;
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
  s += luz(110, "var(--verde)", o1) + luz(246, "var(--verde)", o2) + luz(380, "var(--gris)", o3);
  // Verde
  s += caja(68, 86, "var(--verde-suave)", "var(--verde)", o1);
  s += texto(142, 102, "Ya comprobado ✓", { a: "start", f: 26, w: 800, op: o1 });
  s += texto(142, 136, "La pregunta está bien escrita y la zeta es la de verdad.", { a: "start", f: 21, op: o1, max: 620 });
  // Amarillo
  s += caja(164, 160, "var(--verde-suave)", "var(--verde)", o2);
  s += texto(142, 198, "Armado y revisado ✓", { a: "start", f: 26, w: 800, op: o2 });
  s += texto(142, 226, "Tiene " + fmtN(PIEZAS) + " piezas. Lean las revisó todas.", { a: "start", f: 21, op: o2, max: 620 });
  if (o2 > 0) {
    let b = '<g opacity="' + o2.toFixed(3) + '">';
    b += '<rect x="' + BX + '" y="' + BY + '" width="' + BW + '" height="' + BH + '" rx="6" fill="var(--ficha)" stroke="var(--tinta)" stroke-width="2"/>';
    for (let k = 1; k < 28; k++) { const x = BX + k * BW / 28; b += '<line x1="' + x.toFixed(1) + '" y1="' + BY + '" x2="' + x.toFixed(1) + '" y2="' + (BY + BH) + '" stroke="var(--borde)" stroke-width="1.5"/><circle cx="' + x.toFixed(1) + '" cy="' + (BY + BH / 2 + (k % 2 ? -4 : 4)) + '" r="4" fill="var(--ficha)" stroke="var(--borde)" stroke-width="1.5"/>'; }
    const f = suave(fase(t, 3.6, 5.0));
    const hechas = Math.round(ARMADAS * f);
    const ancho = Math.max(f > 0 ? 3 : 0, BW * hechas / PIEZAS);
    b += '<rect x="' + BX + '" y="' + BY + '" width="' + ancho.toFixed(2) + '" height="' + BH + '" fill="var(--verde)"/>';
    b += '<path d="M' + (BX + 4) + " " + (BY + BH + 4) + " l-7 10 l14 0 z" + '" fill="var(--tinta)" opacity="' + f.toFixed(3) + '"/>';
    b += texto(BX + 16, BY + BH + 20, fmtN(hechas) + " de " + fmtN(PIEZAS) + " piezas, sin errores.", { a: "start", f: 18, op: f, max: 600 });
    b += "</g>";
    s += b;
  }
  s += texto(BX, 314, "Solo usa los 3 «créeme» de siempre. Otro revisor la aceptó.", { a: "start", f: 18, op: suave(fase(t, 5.8, 6.3)) * o2, c: "suave", max: 620 });
  // Gris
  s += caja(334, 90, "var(--gris-suave)", "var(--gris)", o3);
  s += texto(142, 368, "Solo personas", { a: "start", f: 26, w: 800, op: o3 });
  s += texto(142, 402, "Si la idea de fondo es correcta, lo dicen matemáticos.", { a: "start", f: 21, op: o3, max: 620 });
  s += cartel(["La computadora no encontró problemas.", "Falta que lo revisen otras personas."], suave(fase(t, 9.8, 10.2)));
  return s;
}
