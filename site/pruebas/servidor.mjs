// Servidor local para las pruebas. Sirve site/ de dos formas:
//   /suelto/<ruta>     el archivo tal cual (como queda en el repo o en un artifact de varios archivos)
//   /artefacto/<ruta>  cada .html envuelto en un esqueleto como el que pone claude.ai al publicar
//                      (doctype, charset, viewport con viewport-fit=cover y el reseteo pequeño)
import http from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";

const SITE = fileURLToPath(new URL("..", import.meta.url));
const TIPOS = { ".html": "text/html; charset=utf-8", ".json": "application/json", ".txt": "text/plain; charset=utf-8",
  ".js": "text/javascript", ".css": "text/css", ".png": "image/png", ".stl": "model/stl" };
export const ESQUELETO = (cuerpo) => `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>\n${cuerpo}\n</body></html>`;

export function arrancar(puerto = 0) {
  const servidor = http.createServer(async (req, res) => {
    const url = new URL(req.url, "http://x");
    const m = url.pathname.match(/^\/(suelto|artefacto)\/(.*)$/);
    if (!m) { res.writeHead(404); res.end(); return; }
    const ruta = normalize(decodeURIComponent(m[2] || "index.html"));
    if (ruta.startsWith("..")) { res.writeHead(403); res.end(); return; }
    try {
      let cuerpo = await readFile(join(SITE, ruta));
      if (m[1] === "artefacto" && ruta.endsWith(".html")) cuerpo = Buffer.from(ESQUELETO(cuerpo.toString("utf-8")));
      res.writeHead(200, { "content-type": TIPOS[extname(ruta)] || "application/octet-stream" });
      res.end(cuerpo);
    } catch { res.writeHead(404); res.end(); }
  });
  return new Promise(ok => servidor.listen(puerto, "127.0.0.1", () => ok(servidor)));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const s = await arrancar(Number(process.argv[2] || 8765));
  console.log("http://127.0.0.1:" + s.address().port + "/artefacto/index.html");
}
