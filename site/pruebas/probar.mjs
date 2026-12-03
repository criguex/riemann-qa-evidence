// Prueba cada página de site/ en Chromium headless (Playwright) a 390 y 1280 px de ancho.
// Uso: cd site && npm install && node pruebas/probar.mjs
// - Modo «artefacto»: la página envuelta como la publica claude.ai. Modo «suelto»: el archivo tal cual.
// - Revisa: errores de consola y de página, peticiones fallidas, scroll horizontal, título, pie de IA,
//   huellas de los datos, nombres accesibles, y una interacción real por página.
// - Guarda capturas en site/capturas/ (deviceScaleFactor 1) y el resumen en site/pruebas/resultado.json.
//   Con CAPTURAS=capturas/AAAA-MM-DD las capturas van a esa subcarpeta de site/.
import { createRequire } from "node:module";
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { arrancar } from "./servidor.mjs";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const SITE = fileURLToPath(new URL("..", import.meta.url));
const CDN_THREE = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
const THREE_LOCAL = readFileSync(SITE + "node_modules/three/build/three.min.js");
const PERMITIDOS = ["127.0.0.1", "cdnjs.cloudflare.com", "fonts.googleapis.com", "fonts.gstatic.com"];
const IA = "hecho con ayuda de un asistente de IA (Claude), bajo la dirección de Cristian Guerra";
const PAGINAS = ["index", "primos", "musica", "paisaje", "guardianes", "huella", "candados", "demostrado", "revisores"];
const CAPTURAS = (process.env.CAPTURAS || "capturas").replace(/\/+$/, "");
const ANCHOS = [390, 1280];

const sha256 = t => createHash("sha256").update(t).digest("hex");
function primosHasta(n) { const p = []; for (let k = 2; k <= n; k++) { let es = true; for (let d = 2; d * d <= k; d++) if (k % d === 0) { es = false; break; } if (es) p.push(k); } return p; }

// Una interacción por página; cada una calcula su respuesta esperada por su cuenta.
const INTERACCIONES = {
  async index(p) {
    const puntos = await p.locator("#mini-cuerda circle.cero").count();
    return { ok: puntos >= 10, detalle: puntos + " ceros dibujados" };
  },
  async primos(p) {
    await p.click("#paso");
    await p.waitForFunction(() => document.querySelectorAll(".celda.tachado").length >= 49, null, { timeout: 5000 }).catch(() => {});
    const tras1 = await p.locator(".celda.tachado").count();
    await p.click("#todo");
    const primos = await p.locator(".celda.primo").count(), esperado = primosHasta(100).length;
    await p.click(".celda >> text=91");
    const info = await p.textContent("#info-numero");
    await p.fill("#x-escalera", "50");
    const lectura = await p.textContent("#lectura-escalera");
    const ok = tras1 === 49 && primos === esperado && info.includes("7 × 13") && lectura.includes(String(primosHasta(50).length));
    return { ok, detalle: `primer paso tacha ${tras1}; primos marcados ${primos} (esperado ${esperado}); 91: «${info.trim()}»` };
  },
  async musica(p) {
    const caminos = new Set(); let pulsados = true;
    for (const k of ["0", "1", "5", "10", "50", "100"]) {
      await p.click(`#botones-k button[data-k="${k}"]`);
      caminos.add(await p.getAttribute("#grafica path.reconstruida", "d"));
      pulsados &&= (await p.locator('#botones-k button[aria-pressed="true"]').count()) === 1 && (await p.getAttribute(`#botones-k button[data-k="${k}"]`, "aria-pressed")) === "true";
    }
    await p.click('[data-hasta="30"]');
    const box = await p.locator("#grafica").boundingBox();
    await p.mouse.move(box.x + box.width * 0.5, box.y + box.height * 0.5);
    const lectura = await p.textContent("#lectura-punto");
    return { ok: caminos.size === 6 && pulsados && lectura.includes("escalera exacta"), detalle: `${caminos.size} curvas distintas; lectura: «${lectura.trim()}»` };
  },
  async paisaje(p) {
    const lienzo = p.locator("#lienzo");
    const png = await lienzo.screenshot();
    const antes = await p.evaluate(() => window.__paisaje.estado());
    const b = await lienzo.boundingBox();
    await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.mouse.down();
    await p.mouse.move(b.x + b.width / 2 + 120, b.y + b.height / 2 + 30, { steps: 6 }); await p.mouse.up();
    const tras = await p.evaluate(() => window.__paisaje.estado());
    await lienzo.focus(); await p.keyboard.press("ArrowLeft");
    const teclado = await p.evaluate(() => window.__paisaje.estado());
    await p.click("#visitas button >> nth=0");
    const pozo = await p.evaluate(() => window.__paisaje.estado());
    await p.click("#inicio");
    await p.waitForTimeout(400);
    const etiquetas = await p.locator(".etq.cero:not([hidden])").count();
    // Las banderitas de los pozos no se tocan: entre dos cajas visibles queda al menos 2 px (a 390 px se tocaban 32,94 y 30,42)
    const toques = await p.evaluate(() => {
      const r = [...document.querySelectorAll(".etq.cero:not([hidden])")].map(e => ({ t: e.textContent, b: e.getBoundingClientRect() }));
      const malos = [];
      for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length; j++) {
        const a = r[i].b, b = r[j].b;
        if (a.left < b.right + 2 && b.left < a.right + 2 && a.top < b.bottom + 2 && b.top < a.bottom + 2) malos.push(r[i].t + " y " + r[j].t);
      }
      return malos;
    });
    const ok = png.length > 40000 && tras.az !== antes.az && Math.abs(teclado.az - tras.az - 0.12) < 1e-9 && pozo.zoom === 0.3 && etiquetas >= 4 && toques.length === 0;
    return { ok, detalle: `lienzo ${png.length} bytes; giro ${antes.az.toFixed(2)}→${tras.az.toFixed(2)}; teclado ${teclado.az.toFixed(2)}; visita zoom ${pozo.zoom}; ${etiquetas} etiquetas de pozos visibles; se tocan: ${toques.length ? toques.join(", ") : "ninguna"}` };
  },
  async guardianes(p) {
    await p.click('#botones-mutantes button[data-id="M1"]');
    const m1 = await p.textContent("#resultado-mutante");
    const gritosM1 = await p.locator(".guardia.grita").count();
    await p.click('#botones-mutantes button[data-id="M3"]');
    const gritosM3 = await p.locator(".guardia.grita").count();
    await p.click('#pasos button[aria-label="Paso de 1"]');
    const grueso = await p.textContent("#lectura-malla");
    await p.click('#pasos button[aria-label="Paso de 0,01"]');
    const fino = await p.textContent("#lectura-malla");
    // Lo esperado sale de los datos, no de una constante: el marcador cambia cuando llegan resultados.
    const casos = JSON.parse(readFileSync(new URL("../datos/marcador.json", import.meta.url), "utf8")).casos_del_plan;
    const espera = {
      pendientes: casos.filter(c => c.pendiente).length,
      bloqueadas: casos.filter(c => !c.pendiente && c.estado === "bloqueada").length,
      invalidas: casos.filter(c => !c.pendiente && c.estado === "invalida").length,
      hechas: casos.filter(c => !c.pendiente && c.estado === "hecha").length,
    };
    const visto = {
      pendientes: await p.locator("#casos .chip.pendiente").count(),
      bloqueadas: await p.locator("#casos .chip.bloqueada").count(),
      invalidas: await p.locator("#casos .chip.invalida").count(),
      hechas: await p.locator("#casos .chip.atrapada").count(),
    };
    const chipsOk = Object.keys(espera).every(k => espera[k] === visto[k]) && casos.length === 12;
    const mallaAntes = await p.evaluate(() => !!(document.getElementById("t-malla").compareDocumentPosition(document.getElementById("t-juego")) & Node.DOCUMENT_POSITION_FOLLOWING));
    const ok = mallaAntes && m1.includes("SURVIVED") && gritosM1 === 0 && gritosM3 === 4 && grueso.includes("faltan") && fino.includes("vio 4 cambios") && chipsOk;
    return { ok, detalle: `malla antes del juego: ${mallaAntes}; M1 sin gritos (${gritosM1}); M3 gritan ${gritosM3}; paso 1: «${grueso.trim().slice(0, 60)}…»; paso 0,01: «${fino.trim().slice(0, 50)}…»; casos visto ${JSON.stringify(visto)} esperado ${JSON.stringify(espera)}` };
  },
  async huella(p) {
    await p.fill("#texto", "abc");
    await p.waitForFunction(() => document.querySelector("#huella").getAttribute("aria-label").includes("ba7816bf"));
    const h1 = (await p.getAttribute("#huella", "aria-label")).split(": ")[1];
    await p.click("#voltear");
    await p.waitForFunction(h => !document.querySelector("#huella").getAttribute("aria-label").includes(h), h1);
    const h2 = (await p.getAttribute("#huella", "aria-label")).split(": ")[1];
    const texto2 = await p.inputValue("#texto");
    await p.click("#revisar"); await p.waitForFunction(() => /coinciden|grita/.test(document.querySelector("#veredicto-revision").textContent));
    const bien = await p.textContent("#veredicto-revision");
    await p.click("#romper"); await p.waitForFunction(() => /grita/.test(document.querySelector("#veredicto-revision").textContent));
    const mal = await p.textContent("#veredicto-revision");
    const ok = h1 === sha256("abc") && h2 === sha256(texto2) && h2 !== h1 && bien.includes("coinciden") && mal.includes("grita");
    return { ok, detalle: `sha256("abc") correcto: ${h1 === sha256("abc")}; tras voltear «${texto2}»: ${h2 === sha256(texto2)}; revisar: «${bien.trim().slice(0, 40)}…»; romper: «${mal.trim().slice(0, 40)}…»` };
  },
  async candados(p) {
    await p.click("#abrir");
    const abierto = await p.textContent("#estado-rsa");
    await p.click("#espia-cerca"); await p.waitForFunction(() => /Abierto/.test(document.querySelector("#res-cerca").textContent));
    const cerca = await p.textContent("#res-cerca");
    const n = BigInt((await p.textContent("#n-cerca")).match(/n = (\d+)/)[1]);
    const [a, b] = cerca.match(/primos eran (\d+) y (\d+)/).slice(1).map(BigInt);
    await p.click("#espia-lejos"); await p.waitForFunction(() => /no lo abrió/.test(document.querySelector("#res-lejos").textContent), null, { timeout: 60000 });
    const lejos = await p.textContent("#res-lejos");
    // Letras que se abren sin la llave, con 61 y 53 (n = 3233, e = 7): B (2⁷ = 128) y C (3⁷ = 2187); la H (8⁷) ya da la vuelta
    const sin = await p.textContent("#sin-llave");
    const sinOk = sin.includes("2 × 2 × 2 × 2 × 2 × 2 × 2 = 128") && sin.includes("3233") && /letras: B, C\.$/.test(sin.trim());
    // Entradas que la interfaz no ofrece: se meten a la fuerza en el <select>, y la página debe avisar sin caerse
    const forzar = async (v) => p.evaluate(v => { const s = document.getElementById("p"); const o = document.createElement("option"); o.value = v; o.textContent = v; s.append(o); s.value = v; s.dispatchEvent(new Event("change")); return { estado: document.getElementById("estado-rsa").textContent, aviso: document.getElementById("estado-rsa").dataset.aviso || "", publica: document.getElementById("publica").textContent, cerrar: document.getElementById("cerrar").disabled }; }, v);
    const f15 = await forzar("15"), fTexto = await forzar("abc"), fGrande = await forzar("3317044064679887385961981");
    const avisosOk = [f15, fTexto, fGrande].every(f => f.aviso === "sí" && f.publica === "—" && f.cerrar) && f15.estado.includes("15 = 3 × 5") && fGrande.estado.includes("muy grande para esta página");
    await p.selectOption("#p", "11"); await p.selectOption("#q", "43");
    const ninguna = (await p.textContent("#sin-llave")).includes("ninguna letra");
    await p.selectOption("#q", "11");
    const igual = await p.textContent("#estado-rsa");
    const grandes = await p.locator("#grandes-lista li").allTextContents();
    const grandesOk = grandes.some(t => t.includes("Miller–Rabin")) && grandes.some(t => t.includes("3317044064679887385961981"));
    // Una captura del bloque «Para grandes» abierto, para mirarlo
    await p.click("#grandes > summary"); await p.locator("#grandes").screenshot({ path: `${SITE}${CAPTURAS}/candados-1280-para-grandes.png` });
    const ok = abierto.includes("mismo mensaje") && a * b === n && a !== 1n && b !== 1n && /en 1 paso/.test(cerca) && lejos.includes("no lo abrió") && sinOk && avisosOk && ninguna && igual.includes("Elige dos primos distintos") && grandesOk;
    return { ok, detalle: `RSA abre igual: ${abierto.includes("mismo mensaje")}; Fermat cerca: «${cerca.trim().slice(0, 30)}…», ${a}×${b}=n: ${a * b === n}; lejos: no lo abrió; sin la llave (61, 53): ${sinOk}; avisos 15/abc/límite: ${avisosOk} («${f15.estado}»); 11 y 43 sin letras: ${ninguna}; p = q: «${igual.trim()}»; para grandes: ${grandesOk}` };
  },
  async revisores(p) {
    // Lo esperado sale de alpoge.json: cifras de TC014, filas de TC013 y TC015, y un renglón por bloque nuevo.
    const d = JSON.parse(readFileSync(new URL("../datos/alpoge.json", import.meta.url), "utf8"));
    const archivos = (await p.textContent("#c-archivos")).replace(/\D/g, "");
    await p.click("#romper");
    const roto = { lista: await p.getAttribute("#g-lista", "data-estado"), huella: await p.getAttribute("#g-huella", "data-estado") };
    await p.click("#arreglar");
    const sano = await p.getAttribute("#g-huella", "data-estado");
    await p.click("#trampas button >> nth=2");
    const escondida = await p.getAttribute("#g-buscador", "data-estado");
    await p.click("#trampas button >> nth=0");
    const sorry = await p.getAttribute("#g-buscador", "data-estado");
    const filas013 = await p.locator("#tabla-013 tbody tr").count(), filas015 = await p.locator("#tabla-015 tbody tr").count();
    const esperados = ["TC018", "TC023", "B0", "TC017"].filter(k => d[k]?.estado === "hecha").length + (["en_curso", "hecha"].includes(d.B1?.estado) ? 1 : 0) + (d.nota ? 1 : 0);
    const despues = await p.locator("#despues li").count();
    const atajo = (await p.textContent("main")).includes("todavía tiene, dentro del revisor jefe, un atajo") && (await p.locator("#grandes-lista li", { hasText: "ofReduceBool" }).count()) === 1;
    const ok = atajo && archivos === String(d.TC014.archivos) && roto.lista === "calla" && roto.huella === "grita" && sano === "" && escondida === "calla" && sorry === "grita"
      && filas013 === d.TC013.mutantes.length && filas015 === d.TC015.mutantes.length && despues === esperados;
    return { ok, detalle: `atajo de 4.33.1 (TC016): ${atajo}; archivos ${archivos}; ½→⅓: lista ${roto.lista}, huella ${roto.huella}; arreglado: «${sano}»; trampa escondida: ${escondida}; sorry: ${sorry}; filas TC013 ${filas013}, TC015 ${filas015}; lo nuevo ${despues} de ${esperados}` };
  },
  async demostrado(p) {
    await p.click("#hasta-fallar");
    const estado = await p.textContent("#euler-estado");
    let n = 0; while (primosHasta(n * n + n + 41).at(-1) === n * n + n + 41) n++;
    const v = n * n + n + 41;
    // El renglón de casos del plan sale de marcador.json: pendientes si quedan; si no, los bloqueados.
    const casos = JSON.parse(readFileSync(new URL("../datos/marcador.json", import.meta.url), "utf8")).casos_del_plan;
    const pend = casos.filter(c => c.pendiente).length;
    const bloq = casos.filter(c => !c.pendiente && c.estado === "bloqueada").map(c => c.id);
    const renglon = await p.textContent("#pendientes");
    const casosOk = pend ? renglon.includes(pend + (pend === 1 ? " está pendiente" : " están pendientes"))
      : bloq.length ? bloq.every(id => renglon.includes(id)) && !/pendiente/.test(renglon)
      : /tienen resultado/.test(renglon);
    return { ok: estado.includes("n = " + n) && estado.includes(String(v)) && casosOk, detalle: `falla en n = ${n} (${v}); la página dice: «${estado.trim().slice(0, 70)}…»; casos del plan: «${renglon.trim().slice(0, 80)}…»` };
  },
};

const servidor = await arrancar();
const BASE = `http://127.0.0.1:${servidor.address().port}`;
// En WSL, Chromium sin GPU se cuelga al sacar capturas: CHROMIUM_ARGS="--disable-gpu --disable-gpu-compositing --use-angle=swiftshader --enable-unsafe-swiftshader --disable-frame-rate-limit --disable-gpu-vsync".
const navegador = await chromium.launch({ args: (process.env.CHROMIUM_ARGS || "").split(" ").filter(Boolean) });
// Calentamiento: en WSL, las primeras capturas tras abrir Chromium a veces no salen en 20 s. Se prueba
// con una página en blanco hasta que una captura sale en menos de 5 s (máximo 2 minutos); no cuenta como prueba.
{
  const ctx = await navegador.newContext(), p = await ctx.newPage(), t0 = Date.now();
  await p.setContent("<p>calentando</p>");
  while (Date.now() - t0 < 120000) { try { await p.screenshot({ timeout: 5000 }); break; } catch { /* sigue */ } }
  await ctx.close();
}
const resultado = { navegador: "chromium " + navegador.version(), playwright: require("playwright/package.json").version, paginas: {} };
mkdirSync(SITE + CAPTURAS, { recursive: true });
let fallos = 0;

async function abrir(pagina, ancho, modo, tema, hash = "") {
  const ctx = await navegador.newContext({ viewport: { width: ancho, height: 900 }, deviceScaleFactor: 1, colorScheme: tema });
  const p = await ctx.newPage();
  const consola = [], errores = [], fallidas = [], externos = new Set();
  p.on("console", m => { if (m.type() === "error") errores.push(m.text()); else if (m.type() === "warning") consola.push(m.text()); });
  p.on("pageerror", e => errores.push("pageerror: " + e.message));
  p.on("requestfailed", r => fallidas.push(r.url() + " " + (r.failure()?.errorText || "")));
  p.on("request", r => externos.add(new URL(r.url()).hostname));
  await p.route(CDN_THREE, r => r.fulfill({ body: THREE_LOCAL, contentType: "text/javascript" }));
  await p.goto(`${BASE}/${modo}/${pagina}.html${hash}`, { waitUntil: "networkidle" });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => window.__listo === true || !document.querySelector("script:not([src])")?.textContent.includes("__listo"), null, { timeout: 20000 }).catch(() => {});
  await p.waitForFunction(() => [...document.querySelectorAll(".huella-datos")].every(e => !/^(Revisando|Checking)/.test(e.textContent)), null, { timeout: 15000 }).catch(() => {});
  await p.waitForTimeout(400);
  return { ctx, p, consola, errores, fallidas, externos };
}

for (const pagina of PAGINAS) {
  const r = resultado.paginas[pagina] = {};
  for (const modo of ["artefacto", "suelto"]) for (const ancho of ANCHOS) {
    const { ctx, p, consola, errores, fallidas, externos } = await abrir(pagina, ancho, modo, "light");
    const info = await p.evaluate(ia => ({
      titulo: document.title,
      desborde: document.documentElement.scrollWidth - window.innerWidth,
      ia: document.body.textContent.includes(ia),
      huellas: [...document.querySelectorAll(".huella-datos")].map(e => e.textContent.trim()),
      archivosHuella: [...document.querySelectorAll(".huella-datos")].map(e => e.dataset.huella),
      grandes: { bloques: document.querySelectorAll("details.grandes").length, abierto: !!document.querySelector("details.grandes[open]"), ultimoDeMain: document.querySelector("main > details.grandes:last-child") !== null, renglones: [...document.querySelectorAll("#grandes-lista li")].map(li => li.textContent) },
      sinNombre: [...document.querySelectorAll("button, a, input, select, textarea")].filter(e => !(e.getAttribute("aria-label") || e.textContent.trim() || (e.id && document.querySelector(`label[for="${e.id}"]`)) || e.closest("label"))).length,
      imgSinTexto: [...document.querySelectorAll('svg[role="img"], canvas[role="img"]')].filter(e => !(e.getAttribute("aria-label") || e.getAttribute("aria-labelledby"))).length,
      modoDoc: document.compatMode,
    }), IA);
    const ajenos = [...externos].filter(h => !PERMITIDOS.includes(h));
    const caso = {
      titulo: info.titulo, palabras_titulo: info.titulo.split(/\s+/).length, modo_documento: info.modoDoc,
      errores_de_consola: errores, avisos_de_consola: [...new Set(consola)], peticiones_fallidas: fallidas,
      hosts_externos_no_permitidos: ajenos, scroll_horizontal_px: Math.max(0, info.desborde),
      pie_ia: info.ia, huellas_de_datos: info.huellas, controles_sin_nombre: info.sinNombre, imagenes_sin_texto: info.imgSinTexto,
    };
    // «Para grandes»: un solo bloque, cerrado, al final de <main>, y con la huella completa de cada archivo de datos de la página
    const huellasGrandes = info.archivosHuella.map(f => ({ archivo: f, ok: info.grandes.renglones.some(t => t.includes("datos/" + f) && t.includes(sha256(readFileSync(new URL("../datos/" + f, import.meta.url))))) }));
    caso.para_grandes = { bloques: info.grandes.bloques, abierto: info.grandes.abierto, al_final: info.grandes.ultimoDeMain, renglones: info.grandes.renglones.length, huellas: huellasGrandes };
    caso.ok = !errores.length && !fallidas.length && !ajenos.length && info.desborde <= 0 && info.ia && caso.palabras_titulo >= 2 && caso.palabras_titulo <= 4 &&
      info.huellas.every(h => h === "✓ Revisamos que los datos no se dañaron.") && !info.sinNombre && !info.imgSinTexto &&
      info.grandes.bloques === 1 && !info.grandes.abierto && info.grandes.ultimoDeMain && info.grandes.renglones.length >= 1 && huellasGrandes.every(h => h.ok);
    if (modo === "artefacto") {
      await p.screenshot({ path: `${SITE}${CAPTURAS}/${pagina}-${ancho}.png`, fullPage: true });
      caso.captura = `site/${CAPTURAS}/${pagina}-${ancho}.png`;
      if (ancho === 1280 || pagina !== "candados") {
        try { caso.interaccion = await INTERACCIONES[pagina](p); } catch (e) { caso.interaccion = { ok: false, detalle: "excepción: " + e.message.split("\n")[0] }; }
        caso.ok &&= caso.interaccion.ok;
        if (errores.length) caso.ok = false;
      }
    }
    r[`${modo}-${ancho}`] = caso;
    if (!caso.ok) fallos++;
    console.log(`${caso.ok ? "OK  " : "FALLA"} ${pagina} ${modo} ${ancho}px · errores ${errores.length} · avisos ${caso.avisos_de_consola.length} · scroll ${caso.scroll_horizontal_px}px${caso.interaccion ? " · " + caso.interaccion.detalle : ""}`);
    await ctx.close();
  }
  // Tema oscuro, en teléfono y en escritorio, con captura
  for (const ancho of ANCHOS) {
    const { ctx, p, errores } = await abrir(pagina, ancho, "artefacto", "dark");
    await p.screenshot({ path: `${SITE}${CAPTURAS}/${pagina}-${ancho}-oscuro.png`, fullPage: true });
    const desborde = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    const k = `artefacto-${ancho}-oscuro`;
    r[k] = { errores_de_consola: errores, scroll_horizontal_px: Math.max(0, desborde), captura: `site/${CAPTURAS}/${pagina}-${ancho}-oscuro.png`, ok: !errores.length && desborde <= 0 };
    if (!r[k].ok) fallos++;
    console.log(`${r[k].ok ? "OK  " : "FALLA"} ${pagina} artefacto ${ancho}px oscuro · errores ${errores.length}`);
    await ctx.close();
  }
  // Inglés (#en), en teléfono: sin errores, sin scroll horizontal y con el idioma puesto
  {
    const { ctx, p, errores } = await abrir(pagina, 390, "artefacto", "light", "#en");
    const en = await p.evaluate(() => ({ lang: document.documentElement.lang, boton: document.getElementById("cambiar-idioma")?.textContent, desborde: document.documentElement.scrollWidth - window.innerWidth, titulo: document.title, huellas: [...document.querySelectorAll(".huella-datos")].map(e => e.textContent.trim()) }));
    if (pagina === "index") await p.screenshot({ path: `${SITE}${CAPTURAS}/${pagina}-390-ingles.png`, fullPage: true });
    const ok = !errores.length && en.lang === "en" && en.boton === "Español" && en.desborde <= 0 && en.huellas.every(h => h === "✓ We checked that the data was not damaged.");
    r["artefacto-390-ingles"] = { errores_de_consola: errores, lang: en.lang, titulo: en.titulo, scroll_horizontal_px: Math.max(0, en.desborde), ok };
    if (!ok) fallos++;
    console.log(`${ok ? "OK  " : "FALLA"} ${pagina} artefacto 390px inglés · errores ${errores.length} · título «${en.titulo}»`);
    await ctx.close();
  }
}
// El botón de idioma cambia de verdad (y vuelve)
{
  const { ctx, p } = await abrir("index", 1280, "artefacto", "light");
  await Promise.all([p.waitForNavigation({ waitUntil: "networkidle" }).catch(() => {}), p.click("#cambiar-idioma")]);
  await p.waitForTimeout(300);
  const ida = await p.evaluate(() => document.documentElement.lang);
  await Promise.all([p.waitForNavigation({ waitUntil: "networkidle" }).catch(() => {}), p.click("#cambiar-idioma")]);
  await p.waitForTimeout(300);
  const vuelta = await p.evaluate(() => document.documentElement.lang);
  const ok = ida === "en" && vuelta === "es";
  resultado.boton_de_idioma = { ida, vuelta, ok };
  if (!ok) fallos++;
  console.log(`${ok ? "OK  " : "FALLA"} botón de idioma: es → ${ida} → ${vuelta}`);
  await ctx.close();
}
resultado.fallos = fallos;
writeFileSync(SITE + "pruebas/resultado.json", JSON.stringify(resultado, null, 1) + "\n");
await navegador.close(); servidor.close();
console.log(fallos ? `\n${fallos} casos fallaron (ver site/pruebas/resultado.json)` : "\nTodo bien: 0 errores de consola, 0 scroll horizontal, interacciones OK.");
process.exit(fallos ? 1 : 0);
