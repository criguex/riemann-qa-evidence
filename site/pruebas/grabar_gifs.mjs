// Graba un GIF corto por página (5 a 12 s) para el README: la página haciendo lo suyo.
// Uso: cd site && node pruebas/grabar_gifs.mjs [pagina …]   (necesita playwright y three, como probar.mjs)
// Saca cuadros PNG del viewport en site/pruebas/cuadros/<pagina>/ y los une con armar_gif.py
// (Pillow) en docs/assets/ninos/<pagina>.gif. Cada página se abre como en probar.mjs (modo «artefacto»).
import { createRequire } from "node:module";
import { readFileSync, mkdirSync, rmSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { arrancar } from "./servidor.mjs";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const SITE = fileURLToPath(new URL("..", import.meta.url));
const CDN_THREE = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
const THREE_LOCAL = readFileSync(SITE + "node_modules/three/build/three.min.js");
const ANCHO = 560, ALTO = 640, CUADRO_MS = 125; // 8 cuadros por segundo

// Cada guion recibe {p, foto(n), centrar(sel), asentar()}: foto(n) toma n cuadros seguidos.
const GUIONES = {
  async index({ p, foto, centrar, asentar }) {
    await foto(10);
    await centrar("#mini-cuerda"); await foto(16);
    for (let y = 0; y < 8; y++) { await p.mouse.wheel(0, 90); await asentar(); await foto(2); }
    await foto(8);
  },
  async primos({ p, foto, centrar }) {
    await centrar("#paso"); await foto(6);
    for (let i = 0; i < 4; i++) { await p.click("#paso"); await foto(8); }
    await p.click("#todo"); await foto(10);
    await p.click(".celda >> text=91"); await foto(10);
  },
  async musica({ p, foto, centrar }) {
    await centrar("#botones-k", "start"); await foto(4);
    for (const k of ["0", "1", "5", "10", "50", "100"]) { await p.click(`#botones-k button[data-k="${k}"]`); await centrar("#botones-k", "start"); await foto(9); }
  },
  async paisaje({ p, foto, centrar }) {
    await centrar("#lienzo"); await foto(6);
    const b = await p.locator("#lienzo").boundingBox();
    await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.mouse.down();
    for (let i = 1; i <= 24; i++) { await p.mouse.move(b.x + b.width / 2 + i * 8, b.y + b.height / 2 + i * 1.5); await foto(1); }
    await p.mouse.up(); await foto(4);
    await p.click("#visitas button >> nth=0"); await centrar("#lienzo"); await foto(16);
  },
  async guardianes({ p, foto, centrar }) {
    // Desde la segunda vuelta la malla (qué es un cambio de signo) va antes del juego de los mutantes
    await centrar("#t-malla", "start"); await foto(8);
    await p.click('#pasos button[aria-label="Paso de 1"]'); await centrar("#lectura-malla"); await foto(10);
    await p.click('#pasos button[aria-label="Paso de 0,01"]'); await foto(10);
    await centrar("#t-juego"); await foto(4);
    for (const id of ["M1", "M3", "M5"]) { await p.click(`#botones-mutantes button[data-id="${id}"]`); await centrar("#resultado-mutante"); await foto(12); }
  },
  async huella({ p, foto, centrar }) {
    await centrar("#texto"); await p.fill("#texto", ""); await foto(4);
    for (const letra of "Hola, Riemann") { await p.type("#texto", letra); await foto(1); }
    await foto(10);
    await p.click("#voltear"); await centrar("#huella"); await foto(14);
    await p.click("#romper"); await centrar("#veredicto-revision"); await foto(14);
  },
  async candados({ p, foto, centrar }) {
    await centrar("#abrir"); await foto(6);
    await p.click("#abrir"); await centrar("#estado-rsa"); await foto(16);
    await centrar("#sin-llave"); await foto(20);   // segunda vuelta: letras que se abren sin la llave
    await p.click("#espia-cerca"); await p.waitForFunction(() => /Abierto/.test(document.querySelector("#res-cerca").textContent)).catch(() => {});
    await centrar("#res-cerca"); await foto(20);
  },
  async demostrado({ p, foto, centrar }) {
    await centrar("#uno-mas"); await foto(4);
    for (let i = 0; i < 6; i++) { await p.click("#uno-mas"); await foto(3); }
    await p.click("#hasta-fallar"); await centrar("#euler-estado"); await foto(20);
    await centrar("#robin"); await foto(16);
  },
  async revisores({ p, foto, centrar }) {
    await foto(6);
    await centrar("#linea", "start"); await foto(8);
    await p.click("#romper"); await centrar("#linea", "start"); await foto(10);
    await centrar(".guardias"); await foto(14);
    await p.click("#arreglar"); await foto(8);
    await centrar("#trampas"); await p.click("#trampas button >> nth=2"); await centrar("#g-buscador"); await foto(14);
  },
};

const pedidas = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(GUIONES);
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
for (const pagina of pedidas) {
  const dir = `${SITE}pruebas/cuadros/${pagina}`;
  rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
  const ctx = await navegador.newContext({ viewport: { width: ANCHO, height: ALTO }, deviceScaleFactor: 1, colorScheme: "light" });
  const p = await ctx.newPage();
  const errores = [];
  p.on("pageerror", e => errores.push(e.message));
  await p.route(CDN_THREE, r => r.fulfill({ body: THREE_LOCAL, contentType: "text/javascript" }));
  await p.goto(`${BASE}/artefacto/${pagina}.html`, { waitUntil: "networkidle" });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => window.__listo === true || !document.querySelector("script:not([src])")?.textContent.includes("__listo"), null, { timeout: 20000 }).catch(() => {});
  await p.waitForTimeout(400);
  let n = 0;
  // Tras un desplazamiento, Chromium sin GPU tarda en pintar los mosaicos nuevos: si la captura sale antes,
  // quedan pedazos de la vista anterior. Se espera a dos cuadros de animación y un respiro.
  const asentar = async () => { await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))); await p.waitForTimeout(300); };
  const foto = async (k) => { for (let i = 0; i < k; i++) { const t = Date.now(); await p.screenshot({ path: `${dir}/${String(n++).padStart(4, "0")}.png` }); const resto = CUADRO_MS - (Date.now() - t); if (resto > 0) await p.waitForTimeout(resto); } };
  const centrar = async (sel, bloque = "center") => { await p.locator(sel).first().evaluate((e, b) => e.scrollIntoView({ block: b, behavior: "instant" }), bloque); await asentar(); };
  await GUIONES[pagina]({ p, foto, centrar, asentar });
  console.log(`${pagina}: ${n} cuadros (${(n * CUADRO_MS / 1000).toFixed(1)} s)${errores.length ? " · errores: " + errores.join(" | ") : ""}`);
  await ctx.close();
}
await navegador.close(); servidor.close();
