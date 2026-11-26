// TC024-c · H4 otra vez: copia de pagina_b.mjs con UNA línea más corregida (en los casos R, la raíz volvía como texto
// numérico y correr() la pasaba por JSON.parse, que la redondeaba a un Number de 53 bits).
// Registros: prereg/TC024-estres-de-candados.md, prereg/TC024-b-repeticion-h3-y-h4.md y prereg/TC024-c-raiz-sin-redondeo.md
// (TC024-b) el barrido U1 hacía BigInt sobre el texto entero del match y se caía: corregido en pagina_b.mjs.
// TC024 · H4: el candado de site/candados.html con entradas extremas, en Node y sin navegador.
//
// Uso:  node pagina.mjs <site/candados.html> <h4_oraculo.json> <salida.json>
//
// Cómo se corre la página sin navegador (declarado en el registro previo):
//  1. Se leen los dos <script> de la página tal cual: el de la base común y el de la estación 6.
//  2. Al de la estación se le agrega UNA línea antes de «window.__listo = true;» que expone sus funciones internas
//     (window.__exp = {…}). Es el único cambio; se guardan los SHA-256 del original y del modificado.
//  3. Se corren en un contexto de node:vm con un DOM falso mínimo (getElementById, <select>, <tbody>, botones,
//     setTimeout en cola). fetch falla a propósito: marcador.json no hace falta para las cuentas.
//  4. Cada caso corre en un contexto nuevo con tope de tiempo de vm (cuelga = se pasó del tope).
// Modo «interfaz»: el <select> solo acepta los valores de sus opciones; otro valor lo deja en "" (como un navegador).
// Modo «función»: el valor entra crudo. Esas entradas NO se pueden escribir desde la interfaz de la página.
import fs from "node:fs";
import vm from "node:vm";
import crypto from "node:crypto";

const [, , RUTA_HTML, RUTA_ORACULO, RUTA_SALIDA] = process.argv;
const html = fs.readFileSync(RUTA_HTML, "utf8");
const oraculo = JSON.parse(fs.readFileSync(RUTA_ORACULO, "utf8"));
const sha = s => crypto.createHash("sha256").update(s).digest("hex");

const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
if (scripts.length !== 2) throw new Error("esperaba 2 <script> en la página y hay " + scripts.length);
const [BASE, ESTACION] = scripts;
const ANCLA = "window.__listo = true;";
if (ESTACION.split(ANCLA).length !== 2) throw new Error("el ancla no aparece exactamente una vez");
const EXPONER = "window.__exp = { mcd, potMod, inverso, armar, letras, esPrimo, siguientePrimo, raiz, fermat, cerca, lejos, TOPE }; ";
const ESTACION_MOD = ESTACION.replace(ANCLA, EXPONER + ANCLA);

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

function nuevo() {
  const ctx = vm.createContext({ console: { log() {}, error() {} } }, { microtaskMode: "afterEvaluate" });
  vm.runInContext(DOM_FALSO, ctx, { timeout: 5000 });
  vm.runInContext(BASE, ctx, { timeout: 5000 });
  vm.runInContext(ESTACION_MOD, ctx, { timeout: 20000 });
  if (!vm.runInContext("typeof window.__exp === 'object' && window.__listo === true", ctx)) throw new Error("la página no terminó de cargar en el contexto");
  return ctx;
}

function correr(codigo, tope_ms = 5000) {
  const ctx = nuevo();
  const t0 = performance.now();
  try {
    const r = vm.runInContext(codigo, ctx, { timeout: tope_ms });
    return { estado: "terminó", r: typeof r === "string" ? JSON.parse(r) : r, ms: performance.now() - t0 };
  } catch (e) {
    const ms = performance.now() - t0;
    if (e && e.code === "ERR_SCRIPT_EXECUTION_TIMEOUT") return { estado: "cuelga", ms, tope_ms };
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
      estado: $("estado-rsa").textContent, filas, html }); })()`;
}

function juzgarCandado(res, M) {
  if (res.estado !== "terminó") return { clase: res.estado };
  const r = res.r, esperado = letrasDe(M);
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
    ms: res.ms !== undefined ? Math.round(res.ms * 100) / 100 : null, error: res.error || null, detalle: juicio, crudo: res.r || null });
  console.log(`H4 ${grupo.padEnd(9)} ${caso.padEnd(44)} predicho=${prediccion.padEnd(22)} observado=${juicio.clase.padEnd(18)} ${ok === null ? "·" : ok ? "✓" : "✗"}  ${res.error || ""}`);
}

// ------------------------------------------------------------------ K: armar, cerrar y abrir
const chicos = []; for (let n = 11; n < 100; n++) { let p = true; for (let d = 2; d * d <= n; d++) if (n % d === 0) { p = false; break; } if (p) chicos.push(n); }
const P1 = oraculo.P1_1024.n, P2 = oraculo.P2_1024.n;
const K = [
  ["K1 control: 61 y 53, «HOLA»", "61", "53", "HOLA", "interfaz", true, "ok"],
  ["K2 p = q = 61", "61", "61", "HOLA", "interfaz", true, "rechaza con aviso"],
  ["K3 p = 0", "0", "53", "HOLA", "función", false, "excepción"],
  ["K4 p = 1", "1", "53", "HOLA", "función", false, "cuelga"],
  ["K5 p = −7 (negativo)", "-7", "53", "HOLA", "función", false, "falso"],
  ["K6 p = 15, q = 21 (no son primos)", "15", "21", "HOLA", "función", false, "falso"],
  ["K7 p = 2, q = 3 (n = 6 < 26)", "2", "3", "HOLA", "función", false, "falso"],
  ["K8 p y q primos de 1024 bits", P1, P2, "HOLA", "función", false, "ok"],
  ["K9 p = «abc» (texto)", "abc", "53", "HOLA", "función", false, "excepción"],
  ["K10 p = «» (lo que deja un <select> con un valor ajeno)", "", "53", "HOLA", "función", false, "excepción"],
  ["K11 p = «7.5»", "7.5", "53", "HOLA", "función", false, "excepción"],
  ["K12 p = «1e2»", "1e2", "53", "HOLA", "función", false, "excepción"],
  ["T1 mensaje vacío", "61", "53", "", "interfaz", true, "rechaza con aviso"],
  ["T2 mensaje «ñandú 123 ¡hola!»", "61", "53", "ñandú 123 ¡hola!", "interfaz", true, "ok"],
  ["T3 mensaje de 100 000 letras", "61", "53", "Z".repeat(100000), "interfaz", true, "ok"],
  ["T4 mensaje con HTML «<img src=x onerror=alert(1)>»", "61", "53", "<img src=x onerror=alert(1)>", "interfaz", true, "ok"],
  ["T5 mensaje «ﬀ» (ligadura: toUpperCase da «FF»)", "61", "53", "ﬀ", "interfaz", true, "ok"],
];
for (const [caso, P, Q, M, modo, alc, pred] of K) {
  const res = correr(casoCandado(P, Q, M, modo), caso.startsWith("K8") ? 20000 : 5000);
  const j = juzgarCandado(res, M);
  if (j.inyeccion_html) j.clase = "inyección";
  registrar(caso.startsWith("T") ? "mensaje" : "candado", caso, { p: P.length > 30 ? `${P.slice(0, 12)}… (${BigInt(P).toString(2).length} bits)` : P, q: Q.length > 30 ? `${Q.slice(0, 12)}… (${BigInt(Q).toString(2).length} bits)` : Q, mensaje: M.length > 40 ? `${M.slice(0, 5)}… (${M.length} caracteres)` : M, modo }, alc, pred, res, j);
}

// ------------------------------------------------------------------ U: barrido de la interfaz (todos los pares que ofrecen los <select>)
const barrido = { pares: 0, ok: 0, rechaza_p_igual_q: 0, otros: [], letras_fijas_distintas_de_A: 0, pares_con_fija_distinta_de_A: 0, letras_sin_reducir: 0, letras_total: 0, pares_con_sin_reducir_distinta_de_A: 0 };
const TROZOS = ["ABCDEFGHIJKL", "MNOPQRSTUVWX", "YZ"];
for (const p of chicos) for (const q of chicos) {
  barrido.pares++;
  let todoOk = true, fijaPar = false, sinRedPar = false, rechazo = false;
  for (const M of TROZOS) {
    const res = correr(casoCandado(String(p), String(q), M, "interfaz"));
    const j = juzgarCandado(res, M);
    if (j.clase === "rechaza con aviso" && p === q) { rechazo = true; break; }
    if (j.clase !== "ok") { todoOk = false; barrido.otros.push({ p, q, M, clase: j.clase, error: res.error || null }); continue; }
    const [n, e] = /^n = (\d+), e = (\d+)$/.exec(res.r.publica).slice(1).map(BigInt);   // TC024-b: la corrección (antes .map(BigInt) sobre el match entero)
    for (const f of res.r.filas) {
      const m = BigInt(f[1]), x = BigInt(f[2]);
      barrido.letras_total++;
      if (m !== 1n && x === m) { barrido.letras_fijas_distintas_de_A++; fijaPar = true; }
      if (m ** e < n) { barrido.letras_sin_reducir++; if (m !== 1n) sinRedPar = true; }
    }
  }
  if (rechazo) barrido.rechaza_p_igual_q++;
  else if (todoOk) barrido.ok++;
  if (fijaPar) barrido.pares_con_fija_distinta_de_A++;
  if (sinRedPar) barrido.pares_con_sin_reducir_distinta_de_A++;
}
{
  const distintos = barrido.pares - barrido.rechaza_p_igual_q;
  const clase = barrido.ok === distintos && barrido.rechaza_p_igual_q === chicos.length && barrido.otros.length === 0 ? "ok" : "falso";
  registrar("interfaz", `U1 los ${barrido.pares} pares de los <select>, las 26 letras`, { pares: barrido.pares, primos: chicos.length }, true, "ok", { ms: null }, { clase, ...barrido, otros: barrido.otros.slice(0, 20) });
}

// ------------------------------------------------------------------ E: esPrimo (12 bases fijas, de 2 a 37)
const E = [
  ["E1 561 (Carmichael)", "carmichael_561", "ok"],
  ["E2 101 (primo)", "primo_101", "ok"],
  ["E3 3215031751 (pseudoprimo fuerte bases 2 a 7)", "psi4_3215031751", "ok"],
  ["E4 3825123056546413051 (pasa bases 2 a 31)", "psi11_3825123056546413051", "ok"],
  ["E5 318665857834031151167461 (pasa bases 2 a 37)", "psi12_318665857834031151167461", "falso"],
  ["E6 3317044064679887385961981 (pasa bases 2 a 41)", "psi13_3317044064679887385961981", "falso"],
  ["E7 2^127 − 1 (primo)", "M127", "ok"],
  ["E8 2^521 − 1 (primo)", "M521", "ok"],
  ["E9 primo de 1024 bits", "P1_1024", "ok"],
  ["E10 semiprimo de 2048 bits", "N2048", "ok"],
];
for (const [caso, clave, pred] of E) {
  const o = oraculo[clave];
  const res = correr(`String(__exp.esPrimo(${o.n}n))`, 20000);
  const clase = res.estado !== "terminó" ? res.estado : (String(res.r) === String(o.primo_flint) ? "ok" : "falso");
  registrar("esPrimo", caso, { n: o.n.length > 30 ? `${o.n.slice(0, 12)}… (${o.bits} bits)` : o.n }, false, pred, res, { clase, pagina_dice: res.r, flint_dice: o.primo_flint });
}
for (const [caso, codigo, pred] of [["E11 esPrimo(0), esPrimo(1), esPrimo(−5)", "JSON.stringify([__exp.esPrimo(0n), __exp.esPrimo(1n), __exp.esPrimo(-5n)])", "ok"],
                                     ["E12 esPrimo(7) con un Number en vez de BigInt", "String(__exp.esPrimo(7))", "excepción"]]) {
  const res = correr(codigo);
  const clase = res.estado !== "terminó" ? res.estado : (JSON.stringify(res.r) === JSON.stringify([false, false, false]) ? "ok" : "falso");
  registrar("esPrimo", caso, {}, false, pred, res, { clase, pagina_dice: res.r });
}

// ------------------------------------------------------------------ R: raiz (usa Math.sqrt de un Number y corrige de a 1)
const R_BITS = [40, 60, 80, 100, 110, 120, 130, 140, 150, 160, 170, 180, 200, 256, 512, 1023, 1024, 2048];
for (const k of R_BITS) {
  const n = (1n << BigInt(k)) / 3n + 7n;
  const pred = k <= 140 ? "ok" : k === 150 || k === 160 ? "sin predicción" : k >= 2048 ? "excepción" : "cuelga";
  const res = correr(`JSON.stringify(String(__exp.raiz(${n}n)))`, 5000);   // TC024-c: la corrección (antes JSON.parse redondeaba la raíz a un Number)
  let clase = res.estado;
  if (res.estado === "terminó") { const r = BigInt(res.r); clase = r * r <= n && (r + 1n) * (r + 1n) > n ? "ok" : "falso"; }
  registrar("raiz", `R raiz de un n de ${k} bits`, { bits: k }, false, pred, res, { clase, correcto: raizEntera(n).toString().slice(0, 30) });
}

// ------------------------------------------------------------------ F: el espía de Fermat
function casoFermat(nExpr) {
  return `(() => { const sal = new El("p"), bot = new El("button"); __exp.fermat({ n: ${nExpr} }, sal, bot);
    let k = 0; while (__Q.length && k < 10000) { __Q.shift()(); k++; }
    return JSON.stringify({ n: String(${nExpr}), texto: sal.textContent, tandas: k, pendientes: __Q.length, boton_habilitado: !bot.disabled }); })()`;
}
function juzgarFermat(res) {
  if (res.estado !== "terminó") return { clase: res.estado };
  const t = res.r.texto, n = BigInt(res.r.n);
  const m = /Los primos eran (-?\d+) y (-?\d+)/.exec(t);
  if (m) { const a = BigInt(m[1]), b = BigInt(m[2]); return { clase: a > 1n && b > 1n && a * b === n ? "abre bien" : "falso", a: m[1], b: m[2], pasos: (/en (\d+) paso/.exec(t) || [])[1] }; }
  if (/no lo abrió/.test(t)) return { clase: "no abre", texto: t };
  return { clase: "otro", texto: t };
}
const F = [
  ["F1 control: el candado «cerca» de la página", "__exp.cerca.n", "abre bien", true],
  ["F2 control: el candado «lejos» de la página", "__exp.lejos.n", "no abre", true],
  ["F3 n = 101 (primo)", "101n", "falso", false],
  ["F4 n = 0", "0n", "falso", false],
  ["F5 n = 1", "1n", "falso", false],
  ["F6 n = 10007² (p = q)", "100140049n", "abre bien", false],
  ["F7 n = −15", "-15n", "falso", false],
  ["F8 semiprimo de 256 bits", `${oraculo.N256.n}n`, "cuelga", false],
  ["F9 semiprimo de 2048 bits", `${oraculo.N2048.n}n`, "excepción", false],
];
for (const [caso, expr, pred, alc] of F) {
  const res = correr(casoFermat(expr), 30000);
  registrar("fermat", caso, { n: expr.length > 30 ? `${expr.slice(0, 12)}…` : expr }, alc, pred, res, juzgarFermat(res));
}

const resumen = {
  pagina: { ruta: RUTA_HTML, sha256: sha(html), script_base_sha256: sha(BASE), script_estacion_sha256: sha(ESTACION), script_estacion_modificado_sha256: sha(ESTACION_MOD), linea_agregada: EXPONER },
  node: process.version, casos: casos.length, como_se_predijo: casos.filter(c => c.como_se_predijo === true).length, no_como_se_predijo: casos.filter(c => c.como_se_predijo === false).length, sin_prediccion: casos.filter(c => c.como_se_predijo === null).length,
  por_clase: casos.reduce((a, c) => (a[c.observado] = (a[c.observado] || 0) + 1, a), {}),
};
fs.writeFileSync(RUTA_SALIDA, JSON.stringify({ resumen, casos }, null, 1));
console.log(`H4: ${resumen.como_se_predijo} como se predijo, ${resumen.no_como_se_predijo} no, ${resumen.sin_prediccion} sin predicción (de ${resumen.casos})`);
