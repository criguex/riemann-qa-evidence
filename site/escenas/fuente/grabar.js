// Herramienta de grabación de las escenas: corre en guerra (Windows), con Node y playwright-core, y usa el Chromium headless que ya estaba instalado ahí. Las rutas son las de esa máquina.
// Graba cada escena cuadro por cuadro (12 por segundo, 800 x 500) con el Chromium que ya estaba instalado en guerra.
const { chromium } = require("playwright-core");
const fs = require("fs"), path = require("path");
const EXE = "C:\\Users\\criguex\\AppData\\Local\\ms-playwright\\chromium_headless_shell-1234\\chrome-headless-shell-win64\\chrome-headless-shell.exe";
const RAIZ = "C:\\Users\\criguex\\escenas-rec";
const FPS = 12;
const slugs = process.argv.slice(2).length ? process.argv.slice(2) : ["galletas", "monedas", "equilibristas", "dominos", "cocinero", "demostrado"];
(async () => {
  const b = await chromium.launch({ executablePath: EXE });
  for (const slug of slugs) {
    const url = "file:///C:/Users/criguex/escenas-rec/paginas/" + slug + ".html";
    const dir = path.join(RAIZ, "cuadros", slug); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const p = await b.newPage({ viewport: { width: 800, height: 500 }, deviceScaleFactor: 1, colorScheme: "light" });
    const errores = []; p.on("pageerror", e => errores.push(String(e))); p.on("console", m => { if (m.type() === "error") errores.push(m.text()); });
    await p.goto(url + "?grabar");
    const dur = await p.evaluate(() => escena.DUR());
    const n = Math.round(dur * FPS);
    for (let i = 0; i < n; i++) {
      await p.evaluate(t => escena.ir(t), i / FPS);
      await p.screenshot({ path: path.join(dir, "c" + String(i).padStart(4, "0") + ".png") });
    }
    await p.close();
    // Revisión: tres cuadros en modo oscuro y la página entera
    const rev = path.join(RAIZ, "revision"); fs.mkdirSync(rev, { recursive: true });
    const o = await b.newPage({ viewport: { width: 800, height: 500 }, colorScheme: "dark" });
    await o.goto(url + "?grabar");
    for (const f of [0.3, 0.6, 0.97]) { await o.evaluate(t => escena.ir(t), f * dur); await o.screenshot({ path: path.join(rev, slug + "-oscuro-" + Math.round(f * 100) + ".png") }); }
    await o.close();
    for (const [w, tema] of [[1280, "light"], [390, "dark"]]) {
      const q = await b.newPage({ viewport: { width: w, height: 900 }, colorScheme: tema, reducedMotion: "reduce" });
      await q.goto(url); await q.waitForTimeout(200);
      await q.screenshot({ path: path.join(rev, slug + "-pagina-" + w + ".png"), fullPage: true });
      await q.close();
    }
    console.log(slug, n, "cuadros", errores.length ? "ERRORES: " + errores.join(" | ") : "sin errores");
  }
  const q = await b.newPage({ viewport: { width: 390, height: 900 }, colorScheme: "light" });
  await q.goto("file:///C:/Users/criguex/escenas-rec/paginas/index.html");
  await q.screenshot({ path: path.join(RAIZ, "revision", "indice-390.png"), fullPage: true });
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
