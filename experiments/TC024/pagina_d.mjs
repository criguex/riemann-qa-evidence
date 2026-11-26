// TC024-d · H4 contra la página CORREGIDA (site/candados.html de la rama sitio-mejoras).
// Copia nueva del arnés de TC024-c (pagina_c.mjs no se toca): el mismo DOM falso y la misma forma de correr la página,
// con las predicciones del registro previo prereg/TC024-d-candado-corregido.md y casos nuevos (U2, S1, S2, R-exacta).
// Registros anteriores: prereg/TC024-estres-de-candados.md, TC024-b-repeticion-h3-y-h4.md y TC024-c-raiz-sin-redondeo.md.
//
// Uso:  node pagina_d.mjs <site/candados.html> <h4_oraculo.json> <salida.json> <candados-antes.html>
//   <candados-antes.html> es la página que probó TC024-c (SHA-256 b4bfcc8d…7b27), para comparar la interfaz (U2).
//
// Cómo se corre la página sin navegador (igual que en TC024-c):
//  1. Se leen los dos <script> de la página tal cual: el de la base común y el de la estación 6.
//  2. Al de la estación se le agrega UNA línea antes de «window.__listo = true;» que expone sus funciones internas.
//  3. Se corren en un contexto de node:vm con un DOM falso mínimo. fetch falla a propósito.
//  4. Cada caso corre en un contexto nuevo con tope de tiempo de vm (cuelga = se pasó del tope).
// Clases nuevas: «rechaza con aviso» = la página dijo que no con un mensaje (EntradaMala, o data-aviso en la salida).
import fs from "node:fs";
import vm from "node:vm";
import crypto from "node:crypto";

const [, , RUTA_HTML, RUTA_ORACULO, RUTA_SALIDA, RUTA_ANTES] = process.argv;
const html = fs.readFileSync(RUTA_HTML, "utf8");
const htmlAntes = fs.readFileSync(RUTA_ANTES, "utf8");
const oraculo = JSON.parse(fs.readFileSync(RUTA_ORACULO, "utf8"));
const sha = s => crypto.createHash("sha256").update(s).digest("hex");
const SHA_ANTES = "b4bfcc8d4c19e0b616c8991422340e0d8d6727aeae0d56e329f258d890ae7b27";
if (sha(htmlAntes) !== SHA_ANTES) throw new Error("la página de antes no es la que probó TC024-c: " + sha(htmlAntes));

const ANCLA = "window.__listo = true;";
function preparar(h, exponer) {
  const scripts = [...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  if (scripts.length !== 2) throw new Error("esperaba 2 <script> en la página y hay " + scripts.length);
  const [base, estacion] = scripts;
  if (estacion.split(ANCLA).length !== 2) throw new Error("el ancla no aparece exactamente una vez");
  return { base, estacion, mod: estacion.replace(ANCLA, exponer + ANCLA) };
}
const EXPONER = "window.__exp = { mcd, potMod, inverso, armar, letras, esPrimo, siguientePrimo, raiz, raizK, sinLlave, fermat, cerca, lejos, TOPE, LIMITE }; ";
const EXPONER_ANTES = "window.__exp = { mcd, potMod, inverso, armar, letras, esPrimo, siguientePrimo, raiz, fermat, cerca, lejos, TOPE }; ";
const NUEVA = preparar(html, EXPONER), ANTES = preparar(htmlAntes, EXPONER_ANTES);

const DOM_FALSO = String.raw`
var __Q = [];
function setTimeout(fn) { __Q.push(fn); return __Q.length; }
class El {
  constructor(tag, id) { this.tag = tag; this.id = id; this.children = []; this._text = ""; this._html = ""; this.value = "";
    this.disabled = false; this.hidden = false; this.listeners = {}; this.attrs = {}; this.dataset = {}; this.className = ""; this.selected = false; }
  get textContent() { return this.children.length ? this.children.map(c => c.textContent).join("") : this._text; }
  set textContent(v) { this.children = []; this._text = String(v); }
  set innerHTML(v) { this._html = String(v); this.children = [];
    for (const t of String(v).match(/<td[^>]*>([\s\S]*?)<\/td>/g) || []) { const c = new El("td"); c._text = t.replace(/<td[^>]*>|<\/td>/g, ""); this.children.push(c); } }
  get innerHTML() { return this._html; }
  get lastElementChild() { return this.children[this.children.length - 1] || null; }
  append(...xs) { for (const x of xs) { if (typeof x === "string") { const t = new El("#text"); t._text = x; this.children.push(t); }
    else { this.children.push(x); if (this.tag === "select" && x.selected) this.value = String(x.value); } } }
  addEventListener(t, fn) { (this.listeners[t] = this.listeners[t] || []).push(fn); }
  dispatch(t) { for (const fn of this.listeners[t] || []) fn({ currentTarget: this, target: this }); }
  click() { if (!this.disabled) this.dispatch("click"); }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  querySelector(sel) { if (sel === "tbody") return this.tbody || (this.tbody = new El("tbody")); return null; }
  querySelectorAll(sel) { if (sel === "tbody tr") return this.tbody ? this.tbody.children : []; return []; }
}
var __els = {};
var document = {
  documentElement: { lang: "" },
  getElementById(id) {
    if (!__els[id]) {
      const e = new El(id === "p" || id === "q" ? "select" : "div", id);
      if (id === "mensaje") e.value = "HOLA";
      if (id === "abrir") e.disabled = true;
      __els[id] = e;
    }
    return __els[id];
  },
  querySelectorAll() { return []; }, querySelector() { return null; },
  createElement(t) { return new El(t); },
};
var location = { hash: "", reload() {} };
var localStorage = { getItem() { return null; }, setItem() {} };
function fetch() { return Promise.reject(new Error("sin red en la prueba")); }
var window = globalThis;
function __poner(id, v, modo) {
  const s = document.getElementById(id);
  const opciones = s.children.map(o => String(o.value));
  s.value = (modo === "interfaz" && !opciones.includes(String(v))) ? "" : String(v);
}
`;

function nuevo(pagina) {
  const ctx = vm.createContext({ console: { log() {}, error() {} } }, { microtaskMode: "afterEvaluate" });
  vm.runInContext(DOM_FALSO, ctx, { timeout: 5000 });
  vm.runInContext(pagina.base, ctx, { timeout: 5000 });
  vm.runInContext(pagina.mod, ctx, { timeout: 20000 });
  if (!vm.runInContext("typeof window.__exp === 'object' && window.__listo === true", ctx)) throw new Error("la página no terminó de cargar en el contexto");
  return ctx;
}

function correr(codigo, tope_ms = 5000, pagina = NUEVA) {
  const ctx = nuevo(pagina);
  const t0 = performance.now();
  try {
    const r = vm.runInContext(codigo, ctx, { timeout: tope_ms });
    return { estado: "terminó", r: typeof r === "string" ? JSON.parse(r) : r, ms: performance.now() - t0 };
  } catch (e) {
    const ms = performance.now() - t0;
    if (e && e.code === "ERR_SCRIPT_EXECUTION_TIMEOUT") return { estado: "cuelga", ms, tope_ms };
    if (e && e.name === "EntradaMala") return { estado: "rechaza con aviso", aviso: e.message, ms };
    return { estado: "excepción", error: `${e && e.name}: ${e && e.message}`, ms };
  }
}

// ------------------------------------------------------------------ oráculos (fuera del contexto de la página)
const letrasDe = m => m.toUpperCase().replace(/[^A-Z]/g, "").slice(0, 12);
const raizEntera = n => { if (n < 2n) return n; let x = 1n << BigInt((n.toString(2).length + 1) >> 1); for (;;) { const y = (x + n / x) >> 1n; if (y >= x) return x; x = y; } };

function casoCandado(P, Q, M, modo) {
  return `(() => { const $ = id => document.getElementById(id);
    __poner("p", ${JSON.stringify(P)}, "${modo}"); __poner("q", ${JSON.stringify(Q)}, "${modo}");
    $("mensaje").value = ${JSON.stringify(M)};
    $("p").dispatch("change"); $("cerrar").click(); $("abrir").click();
    const filas = $("tabla-rsa").querySelectorAll("tbody tr").map(tr => tr.children.map(c => c.textContent));
    const html = $("tabla-rsa").tbody ? $("tabla-rsa").tbody.children.map(c => c.innerHTML).join("|") : "";
    return JSON.stringify({ p: $("p").value, q: $("q").value, publica: $("publica").textContent, secreta: $("secreta").textContent,
      cuenta_n: $("cuenta-n").textContent, cuenta_d: $("cuenta-d").textContent,
      estado: $("estado-rsa").textContent, aviso: $("estado-rsa").dataset.aviso || "", sin_llave: $("sin-llave").textContent || "", filas, html }); })()`;
}

function juzgarCandado(res, M) {
  if (res.estado !== "terminó") return { clase: res.estado, aviso: res.aviso };
  const r = res.r, esperado = letrasDe(M);
  if (r.aviso) return { clase: "rechaza con aviso", aviso: r.estado, publica: r.publica };
  if (/Elige dos primos distintos/.test(r.estado)) return { clase: "rechaza con aviso", aviso: r.estado };
  if (/Escribe al menos una letra/.test(r.estado)) return { clase: "rechaza con aviso", aviso: r.estado };
  const abierto = r.filas.map(f => (f[3] || "").split(" ")[0]).join("");
  const igual = abierto === esperado && /Es el mismo mensaje/.test(r.estado);
  let n_ok = null;
  const mn = /^n = (-?\d+), e = (-?\d+)$/.exec(r.publica);
  if (mn && /^-?\d+$/.test(r.p.trim()) && /^-?\d+$/.test(r.q.trim())) n_ok = BigInt(mn[1]) === BigInt(r.p.trim()) * BigInt(r.q.trim());
  const inyeccion = /<(?!\/?td)/.test(r.html.replace(/<td class="n">|<td>|<\/td>/g, ""));
  return { clase: igual ? "ok" : "falso", esperado, abierto, n_igual_p_por_q: n_ok, inyeccion_html: inyeccion };
}

const casos = [];
function registrar(grupo, caso, entrada, alcanzable, prediccion, res, juicio) {
  const ok = prediccion === "sin predicción" ? null : prediccion.split("|").includes(juicio.clase);
  casos.push({ grupo, caso, entrada, alcanzable_por_la_interfaz: alcanzable, prediccion, observado: juicio.clase, como_se_predijo: ok,
    ms: res.ms !== undefined && res.ms !== null ? Math.round(res.ms * 100) / 100 : null, error: res.error || null, aviso: res.aviso || juicio.aviso || null, detalle: juicio, crudo: res.r || null });
  console.log(`H4 ${grupo.padEnd(9)} ${caso.padEnd(48)} predicho=${prediccion.padEnd(18)} observado=${juicio.clase.padEnd(18)} ${ok === null ? "·" : ok ? "✓" : "✗"}  ${res.error || ""}`);
}
const corto = s => s.length > 30 ? `${s.slice(0, 12)}… (${/^-?\d+$/.test(s) ? BigInt(s).toString(2).length + " bits" : s.length + " caracteres"})` : s;

// ------------------------------------------------------------------ K: armar, cerrar y abrir (mismos casos que TC024-c, predicciones nuevas)
const chicos = []; for (let n = 11; n < 100; n++) { let p = true; for (let d = 2; d * d <= n; d++) if (n % d === 0) { p = false; break; } if (p) chicos.push(n); }
const P1 = oraculo.P1_1024.n, P2 = oraculo.P2_1024.n;
const K = [
  ["K1 control: 61 y 53, «HOLA»", "61", "53", "HOLA", "interfaz", true, "ok"],
  ["K2 p = q = 61", "61", "61", "HOLA", "interfaz", true, "rechaza con aviso"],
  ["K3 p = 0", "0", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K4 p = 1", "1", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K5 p = −7 (negativo)", "-7", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K6 p = 15, q = 21 (no son primos)", "15", "21", "HOLA", "función", false, "rechaza con aviso"],
  ["K7 p = 2, q = 3 (n = 6 < 26)", "2", "3", "HOLA", "función", false, "rechaza con aviso"],
  ["K8 p y q primos de 1024 bits", P1, P2, "HOLA", "función", false, "rechaza con aviso"],
  ["K9 p = «abc» (texto)", "abc", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K10 p = «» (lo que deja un <select> con un valor ajeno)", "", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K11 p = «7.5»", "7.5", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K12 p = «1e2»", "1e2", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K13 p = 101, q = 103 (primos fuera de la lista)", "101", "103", "HOLA", "función", false, "ok"],
  ["K14 p = 1000003, q = 1000033 (primos de 7 cifras)", "1000003", "1000033", "HOLA", "función", false, "ok"],
  ["K15 p = 91 (= 7 × 13), q = 53", "91", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K16 p = 3317044064679887385961981 (el límite)", "3317044064679887385961981", "53", "HOLA", "función", false, "rechaza con aviso"],
  ["K17 p = 10^400 (400 cifras)", "1" + "0".repeat(400), "53", "HOLA", "función", false, "rechaza con aviso"],
  ["T1 mensaje vacío", "61", "53", "", "interfaz", true, "rechaza con aviso"],
  ["T2 mensaje «ñandú 123 ¡hola!»", "61", "53", "ñandú 123 ¡hola!", "interfaz", true, "ok"],
  ["T3 mensaje de 100 000 letras", "61", "53", "Z".repeat(100000), "interfaz", true, "ok"],
  ["T4 mensaje con HTML «<img src=x onerror=alert(1)>»", "61", "53", "<img src=x onerror=alert(1)>", "interfaz", true, "ok"],
  ["T5 mensaje «ﬀ» (ligadura: toUpperCase da «FF»)", "61", "53", "ﬀ", "interfaz", true, "ok"],
];
for (const [caso, P, Q, M, modo, alc, pred] of K) {
  const res = correr(casoCandado(P, Q, M, modo), 5000);
  const j = juzgarCandado(res, M);
  if (j.inyeccion_html) j.clase = "inyección";
  registrar(caso.startsWith("T") ? "mensaje" : "candado", caso, { p: corto(P), q: corto(Q), mensaje: M.length > 40 ? `${M.slice(0, 5)}… (${M.length} caracteres)` : M, modo }, alc, pred, res, j);
}

// ------------------------------------------------------------------ U1: barrido de la interfaz (todos los pares de los <select>), página nueva
// U2: los mismos 441 pares en la página de antes; la interfaz debe dar exactamente lo mismo.
const TROZOS = ["ABCDEFGHIJKL", "MNOPQRSTUVWX", "YZ"];
const barrido = { pares: 0, ok: 0, rechaza_p_igual_q: 0, otros: [], letras_fijas_distintas_de_A: 0, pares_con_fija_distinta_de_A: 0, letras_sin_reducir: 0, letras_total: 0, pares_con_sin_reducir_distinta_de_A: 0 };
const comparacion = { comparados: 0, iguales: 0, distintos: [], p_igual_q: 0, p_igual_q_cuentas_borradas: 0, ejemplo_p_igual_q: null };
const sinLlave = { pares: 0, iguales_al_oraculo: 0, distintos: [], letras_sin_reducir_distintas_de_A: 0, ejemplos_que_abren: 0, pares_sin_letras: 0 };
const CAMPOS = ["publica", "secreta", "cuenta_n", "cuenta_d", "estado", "filas"];
for (const p of chicos) for (const q of chicos) {
  barrido.pares++;
  let todoOk = true, fijaPar = false, sinRedPar = false, rechazo = false;
  for (const M of TROZOS) {
    const res = correr(casoCandado(String(p), String(q), M, "interfaz"));
    const j = juzgarCandado(res, M);
    const resA = correr(casoCandado(String(p), String(q), M, "interfaz"), 5000, ANTES);
    comparacion.comparados++;
    // Con p = q, la página de antes dejaba en pantalla las cuentas del candado anterior (cuenta-n y cuenta-d); la nueva las
    // borra. Eso se cuenta aparte (predicción: distinto en las 63 corridas con p = q, y vacío en la nueva).
    const campos = p === q ? CAMPOS.filter(k => k !== "cuenta_n" && k !== "cuenta_d") : CAMPOS;
    const dif = res.estado !== "terminó" || resA.estado !== "terminó" ? ["estado de la corrida"] : campos.filter(k => JSON.stringify(res.r[k]) !== JSON.stringify(resA.r[k]));
    if (p === q && res.estado === "terminó" && resA.estado === "terminó") {
      comparacion.p_igual_q++;
      if (res.r.cuenta_n === "" && res.r.cuenta_d === "" && resA.r.cuenta_n !== "" && resA.r.cuenta_d !== "") comparacion.p_igual_q_cuentas_borradas++;
      if (comparacion.ejemplo_p_igual_q === null) comparacion.ejemplo_p_igual_q = { p, q, antes: [resA.r.cuenta_n, resA.r.cuenta_d], nueva: [res.r.cuenta_n, res.r.cuenta_d] };
    }
    if (dif.length) { if (comparacion.distintos.length < 20) comparacion.distintos.push({ p, q, M, campos: dif, nueva: res.r && dif.map(k => res.r[k]), antes: resA.r && dif.map(k => resA.r[k]) }); }
    else comparacion.iguales++;
    if (j.clase === "rechaza con aviso" && p === q) { rechazo = true; continue; }
    if (j.clase !== "ok") { todoOk = false; barrido.otros.push({ p, q, M, clase: j.clase, error: res.error || null }); continue; }
    const [n, e] = /^n = (\d+), e = (\d+)$/.exec(res.r.publica).slice(1).map(BigInt);
    for (const f of res.r.filas) {
      const m = BigInt(f[1]), x = BigInt(f[2]);
      barrido.letras_total++;
      if (m !== 1n && x === m) { barrido.letras_fijas_distintas_de_A++; fijaPar = true; }
      if (m ** e < n) { barrido.letras_sin_reducir++; if (m !== 1n) sinRedPar = true; }
    }
    if (M === TROZOS[0]) {
      // S2: la lista de letras «sin la llave» que muestra la página contra el oráculo (m ≥ 2, mᵉ < n)
      sinLlave.pares++;
      const oraculoLetras = []; for (let m = 2n; m <= 26n; m++) if (m ** e < n) oraculoLetras.push(String.fromCharCode(Number(m) + 64));
      sinLlave.letras_sin_reducir_distintas_de_A += oraculoLetras.length;
      const t = res.r.sin_llave, mLista = /(?:letras?|letter|letters): ([A-Z](?:, [A-Z])*)\.$/.exec(t);
      const pagina = mLista ? mLista[1].split(", ") : [];
      // El ejemplo: «… y le sale X: ¡la L, sin la llave!» debe ser la primera letra de la lista
      const mEj = /La ([A-Z]) es el (\d+), y [\d × ]+ = (\d+)\. .* le sale (\d+): ¡la ([A-Z]), sin la llave!/.exec(t);
      // Si ninguna letra (desde la B) se queda sin dar la vuelta, la página debe decirlo en vez de dar un ejemplo.
      if (!oraculoLetras.length) sinLlave.pares_sin_letras++;
      const ejemploOk = !oraculoLetras.length ? /ninguna letra/.test(t) && !mEj : !!mEj && mEj[1] === oraculoLetras[0] && mEj[5] === mEj[1] && BigInt(mEj[4]) === BigInt(mEj[2]) && BigInt(mEj[2]) ** e === BigInt(mEj[3]) && BigInt(mEj[3]) < n;
      if (ejemploOk && oraculoLetras.length) sinLlave.ejemplos_que_abren++;
      if (JSON.stringify(pagina) === JSON.stringify(oraculoLetras) && ejemploOk) sinLlave.iguales_al_oraculo++;
      else if (sinLlave.distintos.length < 20) sinLlave.distintos.push({ p, q, pagina, oraculo: oraculoLetras, texto: t });
    }
  }
  if (rechazo) barrido.rechaza_p_igual_q++;
  else if (todoOk) barrido.ok++;
  if (fijaPar) barrido.pares_con_fija_distinta_de_A++;
  if (sinRedPar) barrido.pares_con_sin_reducir_distinta_de_A++;
}
{
  const distintos = barrido.pares - barrido.rechaza_p_igual_q;
  // Predicción: lo mismo que U1 de TC024-c (evidence/TC024-c/h4.json), número por número.
  const esperado = { pares: 441, ok: 420, rechaza_p_igual_q: 21, letras_total: 10920, letras_sin_reducir: 2314, pares_con_sin_reducir_distinta_de_A: 404, letras_fijas_distintas_de_A: 52, pares_con_fija_distinta_de_A: 30 };
  const igualATC024c = Object.entries(esperado).every(([k, v]) => barrido[k] === v);
  const clase = barrido.ok === distintos && barrido.rechaza_p_igual_q === chicos.length && barrido.otros.length === 0 && igualATC024c ? "ok" : "falso";
  registrar("interfaz", `U1 los ${barrido.pares} pares de los <select>, las 26 letras`, { pares: barrido.pares, primos: chicos.length }, true, "ok", { ms: null }, { clase, igual_a_TC024c: igualATC024c, esperado, ...barrido, otros: barrido.otros.slice(0, 20) });
  registrar("interfaz", `U2 la página de antes y la nueva dan lo mismo (${comparacion.comparados} corridas)`, { campos: CAMPOS }, true, "ok", { ms: null }, { clase: comparacion.iguales === comparacion.comparados && comparacion.comparados === 1323 && comparacion.p_igual_q === 63 && comparacion.p_igual_q_cuentas_borradas === 63 ? "ok" : "falso", ...comparacion });
  registrar("sin llave", `S2 la lista «sin la llave» de la página contra el oráculo (${sinLlave.pares} pares)`, {}, true, "ok", { ms: null }, { clase: sinLlave.iguales_al_oraculo === 420 && sinLlave.pares === 420 && sinLlave.letras_sin_reducir_distintas_de_A === 2314 - 420 && sinLlave.ejemplos_que_abren === 404 && sinLlave.pares_sin_letras === 16 ? "ok" : "falso", ...sinLlave });
}
{
  // S1: el ejemplo de la página con el candado de entrada (61 y 53): la B es 2, 2⁷ = 128 < 3233, y se abre sin la llave
  const res = correr(casoCandado("61", "53", "HOLA", "interfaz"));
  const t = res.r ? res.r.sin_llave : "";
  const ok = /n = 3233, e = 7/.test(t) && /La B es el 2, y 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128\./.test(t) && /le sale 2: ¡la B, sin la llave!/.test(t) && /letras: B, C\.$/.test(t);
  registrar("sin llave", "S1 el ejemplo con 61 y 53 (n = 3233, e = 7)", {}, true, "ok", res, { clase: ok ? "ok" : "falso", texto: t });
}

// ------------------------------------------------------------------ E: esPrimo (13 bases, de 2 a 41, y el límite A014233(13))
const E = [
  ["E1 561 (Carmichael)", "carmichael_561", "ok"],
  ["E2 101 (primo)", "primo_101", "ok"],
  ["E3 3215031751 (pseudoprimo fuerte bases 2 a 7)", "psi4_3215031751", "ok"],
  ["E4 3825123056546413051 (pasa bases 2 a 31)", "psi11_3825123056546413051", "ok"],
  ["E5 318665857834031151167461 (pasa bases 2 a 37)", "psi12_318665857834031151167461", "ok"],
  ["E6 3317044064679887385961981 (pasa bases 2 a 41; = el límite)", "psi13_3317044064679887385961981", "rechaza con aviso"],
  ["E7 2^127 − 1 (primo)", "M127", "rechaza con aviso"],
  ["E8 2^521 − 1 (primo)", "M521", "rechaza con aviso"],
  ["E9 primo de 1024 bits", "P1_1024", "rechaza con aviso"],
  ["E10 semiprimo de 2048 bits", "N2048", "rechaza con aviso"],
];
for (const [caso, clave, pred] of E) {
  const o = oraculo[clave];
  const res = correr(`String(__exp.esPrimo(${o.n}n))`, 20000);
  const clase = res.estado !== "terminó" ? res.estado : (String(res.r) === String(o.primo_flint) ? "ok" : "falso");
  registrar("esPrimo", caso, { n: corto(o.n) }, false, pred, res, { clase, pagina_dice: res.r, flint_dice: o.primo_flint });
}
const E2 = [
  ["E11 esPrimo(0) y esPrimo(1)", "JSON.stringify([__exp.esPrimo(0n), __exp.esPrimo(1n)])", "[false,false]", "ok"],
  ["E12 esPrimo(7) con un Number en vez de BigInt", "String(__exp.esPrimo(7))", "true", "ok"],
  ["E13 esPrimo(−5)", "String(__exp.esPrimo(-5n))", null, "rechaza con aviso"],
  ["E14 esPrimo(«abc»)", "String(__exp.esPrimo('abc'))", null, "rechaza con aviso"],
  ["E15 esPrimo(7.5)", "String(__exp.esPrimo(7.5))", null, "rechaza con aviso"],
  ["E16 esPrimo(3317044064679887385961979) (límite − 2)", "String(__exp.esPrimo(3317044064679887385961979n))", "sin oráculo", "sin predicción"],
  ["E17 los dos candados del espía: n no es primo, p y q sí", "JSON.stringify([__exp.esPrimo(__exp.cerca.n), __exp.esPrimo(__exp.lejos.n), __exp.esPrimo(__exp.cerca.p), __exp.esPrimo(__exp.cerca.q), __exp.esPrimo(__exp.lejos.q)])", "[false,false,true,true,true]", "ok"],
];
for (const [caso, codigo, esperado, pred] of E2) {
  const res = correr(`(() => { const r = ${codigo}; return typeof r === "string" && r.startsWith("[") ? r : JSON.stringify(r); })()`);
  const clase = res.estado !== "terminó" ? res.estado : (esperado === "sin oráculo" ? "terminó" : JSON.stringify(res.r) === esperado || String(res.r) === esperado ? "ok" : "falso");
  registrar("esPrimo", caso, {}, false, pred, res, { clase, pagina_dice: res.r });
}

// ------------------------------------------------------------------ R: raiz (Newton con enteros, con el mismo límite)
const R_BITS = [40, 60, 80, 81, 82, 100, 160, 1024, 2048];
for (const k of R_BITS) {
  const n = (1n << BigInt(k)) / 3n + 7n;
  const pred = n < 3317044064679887385961981n ? "ok" : "rechaza con aviso";
  const res = correr(`JSON.stringify(String(__exp.raiz(${n}n)))`, 5000);
  let clase = res.estado;
  if (res.estado === "terminó") { const r = BigInt(res.r); clase = r * r <= n && (r + 1n) * (r + 1n) > n ? "ok" : "falso"; }
  registrar("raiz", `R raiz de un n de ${k} bits`, { bits: k }, false, pred, res, { clase, correcto: raizEntera(n).toString().slice(0, 30) });
}
for (const [caso, expr, pred] of [["R0 raiz(0), raiz(1), raiz(2), raiz(3), raiz(4)", "[0n,1n,2n,3n,4n].map(x => String(__exp.raiz(x)))", "ok"],
                                  ["R−4 raiz(−4)", "[String(__exp.raiz(-4n))]", "rechaza con aviso"],
                                  ["R«x» raiz(«x»)", "[String(__exp.raiz('x'))]", "rechaza con aviso"]]) {
  const res = correr(`JSON.stringify(${expr})`);
  const clase = res.estado !== "terminó" ? res.estado : JSON.stringify(res.r) === JSON.stringify(["0", "1", "1", "1", "2"]) ? "ok" : "falso";
  registrar("raiz", caso, {}, false, pred, res, { clase });
}
{
  // R-exacta: alrededor de 2 000 cuadrados perfectos k², con k de 2 a √límite, se piden raiz(k² − 1), raiz(k²) y raiz(k² + 1)
  const tope = raizEntera(3317044064679887385961981n - 2n);
  const ks = []; let semilla = 20261125n;
  for (let i = 0; i < 2000; i++) { semilla = (semilla * 6364136223846793005n + 1442695040888963407n) % (1n << 64n); ks.push(2n + semilla % (tope - 2n)); }
  ks.push(tope, 2n ** 26n, 2n ** 26n + 1n, 2n ** 40n);
  const codigo = `JSON.stringify([${ks.map(k => k + "n").join(",")}].flatMap(k => [k * k - 1n, k * k, k * k + 1n].map(n => String(__exp.raiz(n)))))`;
  const res = correr(codigo, 20000);
  let malos = [];
  if (res.estado === "terminó") ks.forEach((k, i) => { const [a, b, c] = res.r.slice(3 * i, 3 * i + 3).map(BigInt); if (a !== k - 1n || b !== k || c !== k) malos.push(String(k)); });
  registrar("raiz", `R-exacta k² − 1, k², k² + 1 para ${ks.length} valores de k hasta √límite`, { k: ks.length }, false, "ok", res, { clase: res.estado !== "terminó" ? res.estado : malos.length ? "falso" : "ok", malos: malos.slice(0, 10) });
}

// ------------------------------------------------------------------ F: el espía de Fermat
function casoFermat(nExpr) {
  return `(() => { const sal = new El("p"), bot = new El("button"); __exp.fermat({ n: ${nExpr} }, sal, bot);
    let k = 0; while (__Q.length && k < 10000) { __Q.shift()(); k++; }
    return JSON.stringify({ n: String(${nExpr}), texto: sal.textContent, aviso: sal.dataset.aviso || "", tandas: k, pendientes: __Q.length, boton_habilitado: !bot.disabled }); })()`;
}
function juzgarFermat(res) {
  if (res.estado !== "terminó") return { clase: res.estado };
  const t = res.r.texto;
  if (res.r.aviso) return { clase: "rechaza con aviso", aviso: t, boton_habilitado: res.r.boton_habilitado };
  const n = BigInt(res.r.n);
  const m = /Los primos eran (-?\d+) y (-?\d+)/.exec(t);
  if (m) { const a = BigInt(m[1]), b = BigInt(m[2]); return { clase: a > 1n && b > 1n && a * b === n ? "abre bien" : "falso", a: m[1], b: m[2], pasos: (/en (\d+) paso/.exec(t) || [])[1] }; }
  if (/no lo abrió/.test(t)) return { clase: "no abre", texto: t };
  return { clase: "otro", texto: t };
}
const F = [
  ["F1 control: el candado «cerca» de la página", "__exp.cerca.n", "abre bien", true],
  ["F2 control: el candado «lejos» de la página", "__exp.lejos.n", "no abre", true],
  ["F3 n = 101 (primo)", "101n", "rechaza con aviso", false],
  ["F4 n = 0", "0n", "rechaza con aviso", false],
  ["F5 n = 1", "1n", "rechaza con aviso", false],
  ["F6 n = 10007² (p = q)", "100140049n", "abre bien", false],
  ["F7 n = −15", "-15n", "rechaza con aviso", false],
  ["F8 semiprimo de 256 bits", `${oraculo.N256.n}n`, "rechaza con aviso", false],
  ["F9 semiprimo de 2048 bits", `${oraculo.N2048.n}n`, "rechaza con aviso", false],
  ["F10 n = 4 (par)", "4n", "rechaza con aviso", false],
  ["F11 n = 45 = 5 × 9 (impar, no es de dos primos)", "45n", "rechaza con aviso", false],
  ["F12 n = 15 = 3 × 5", "15n", "abre bien", false],
  ["F13 n = «abc»", "'abc'", "rechaza con aviso", false],
  ["F14 n = 318665857834031151167461 (pseudoprimo de 12 bases; sus primos no se parecen)", "318665857834031151167461n", "no abre", false],
];
for (const [caso, expr, pred, alc] of F) {
  const res = correr(casoFermat(expr), 30000);
  registrar("fermat", caso, { n: expr.length > 30 ? `${expr.slice(0, 12)}…` : expr }, alc, pred, res, juzgarFermat(res));
}

const conPred = casos.filter(c => c.como_se_predijo !== null);
const resumen = {
  pagina: { ruta: RUTA_HTML, sha256: sha(html), script_base_sha256: sha(NUEVA.base), script_estacion_sha256: sha(NUEVA.estacion), script_estacion_modificado_sha256: sha(NUEVA.mod), linea_agregada: EXPONER },
  pagina_antes: { ruta: RUTA_ANTES, sha256: sha(htmlAntes), linea_agregada: EXPONER_ANTES },
  node: process.version, casos: casos.length, como_se_predijo: casos.filter(c => c.como_se_predijo === true).length, no_como_se_predijo: casos.filter(c => c.como_se_predijo === false).length, sin_prediccion: casos.filter(c => c.como_se_predijo === null).length,
  por_clase: casos.reduce((a, c) => (a[c.observado] = (a[c.observado] || 0) + 1, a), {}),
  fallos_latentes_de_TC024c: casos.filter(c => ["cuelga", "excepción", "falso"].includes(c.observado)).map(c => c.caso),
};
const veredicto = conPred.every(c => c.como_se_predijo) && resumen.fallos_latentes_de_TC024c.length === 0 ? "PASS" : "FAIL";
resumen.veredicto_H4d = veredicto;
fs.writeFileSync(RUTA_SALIDA, JSON.stringify({ resumen, casos }, null, 1));
console.log(`H4-d: ${resumen.como_se_predijo} como se predijo, ${resumen.no_como_se_predijo} no, ${resumen.sin_prediccion} sin predicción (de ${resumen.casos}); sin colgarse, caerse ni mentir: ${resumen.fallos_latentes_de_TC024c.length === 0}; veredicto ${veredicto}`);
process.exit(veredicto === "PASS" ? 0 : 1);
