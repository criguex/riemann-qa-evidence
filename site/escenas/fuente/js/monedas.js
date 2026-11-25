/* Monedas: una SIMULACIÓN, no datos de primos. Generador mulberry32 con semilla fija 1: siempre salen las mismas 200 monedas (sin Math.random).
   «Lo normal» es la franja de más o menos √n caras alrededor de la mitad, después de n lanzamientos. */
const DUR = 12, T_QUIETO = 11.4;
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 13) >>> 0) / 4294967296; }; }
const N = 200, azar = mulberry32(1), CARAS = [0], LADO = [null];
for (let n = 1; n <= N; n++) { const c = azar() < 0.5; LADO.push(c); CARAS.push(CARAS[n - 1] + (c ? 1 : 0)); }
const X = n => 90 + n * 660 / N, Y = d => 262 - d * 8.2;
const FRANJA = (() => {
  let arriba = "", abajo = "";
  for (let n = 0; n <= N; n += 2) { arriba += (n ? " L" : "M") + X(n).toFixed(1) + " " + Y(Math.sqrt(n)).toFixed(1); }
  for (let n = N; n >= 0; n -= 2) { abajo += " L" + X(n).toFixed(1) + " " + Y(-Math.sqrt(n)).toFixed(1); }
  return arriba + abajo + " Z";
})();
function dibujar(t) {
  const n = Math.round(N * fase(t, 0.4, 7.4));
  const c = CARAS[n], d = c - n / 2;
  let s = titulo("Lanzo una moneda muchas veces");
  s += texto(400, 92, "Lanzamientos: " + n + "  ·  Caras: " + c + "  ·  Sellos: " + (n - c), { f: 26, w: 700, max: 600 });
  // Moneda que gira
  const giro = n > 0 && n < N ? Math.abs(Math.cos(t * 14)) : 1;
  const letra = n === 0 ? "?" : LADO[n] ? "C" : "S";
  s += '<ellipse cx="730" cy="84" rx="' + (26 * Math.max(0.12, giro)).toFixed(1) + '" ry="26" fill="var(--amarillo)" stroke="var(--tinta)" stroke-width="2.5"/>';
  if (giro > 0.5) s += texto(730, 94, letra, { c: "t-cartel", f: 28, w: 800 });
  // Franja de lo normal y línea de la mitad
  s += '<path d="' + FRANJA + '" fill="var(--verde-suave)" stroke="var(--verde)" stroke-width="2" stroke-dasharray="6 5"/>';
  s += '<line x1="' + X(0) + '" y1="' + Y(0) + '" x2="' + X(N) + '" y2="' + Y(0) + '" stroke="var(--tinta-suave)" stroke-width="2" stroke-dasharray="3 6"/>';
  s += texto(X(N) - 4, Y(8.5), "lo normal", { c: "f-verde", f: 24, w: 700, a: "end" });
  s += texto(X(N) - 4, Y(0) + 24, "justo la mitad", { c: "suave", f: 19, a: "end" });
  s += texto(26, Y(10), "más caras", { c: "suave", f: 18, a: "start" });
  s += texto(26, Y(-11.5), "más sellos", { c: "suave", f: 18, a: "start" });
  // Camino de la moneda
  if (n > 0) {
    let camino = "M" + X(0) + " " + Y(0);
    for (let k = 1; k <= n; k++) camino += " L" + X(k).toFixed(1) + " " + Y(CARAS[k] - k / 2).toFixed(1);
    s += '<path d="' + camino + '" fill="none" stroke="var(--tinta)" stroke-width="3" stroke-linejoin="round"/>';
    s += '<circle cx="' + X(n).toFixed(1) + '" cy="' + Y(d).toFixed(1) + '" r="7" fill="var(--amarillo)" stroke="var(--tinta)" stroke-width="2.5"/>';
  }
  s += texto(774, 392, "Simulación: siempre las mismas 200 monedas. No son datos de primos.", { c: "suave", f: 15, a: "end", max: 600 });
  if (t < 7.4) s += cartel(["Casi nunca sale justo la mitad."]);
  else if (t < 9.6) s += cartel(["Se aleja un poco, pero se queda en lo normal."]);
  else s += cartel(["La hipótesis dice que los primos se portan", "como esta moneda: se alejan solo lo normal."], suave(fase(t, 9.6, 10)));
  return s;
}
