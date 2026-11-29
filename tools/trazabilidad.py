#!/usr/bin/env python3
"""Genera TRAZABILIDAD.md: REQ-RH -> US -> AC -> TC -> registro previo, script, evidencia y estado.

Lee trazabilidad/registro.json (las relaciones) y el repo (git log, recibos, RESULTADOS.md).
Lo que aún no existe sale como «pendiente». No inventa nada: cada celda sale de un archivo o de git.

  python tools/trazabilidad.py            escribe TRAZABILIDAD.md
  python tools/trazabilidad.py --comprobar  sale con 1 si TRAZABILIDAD.md no está al día

Solo biblioteca estándar. Python 3.9 o más reciente.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parent.parent
PEND = "pendiente"


def git(*args):
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def sha12(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()[:12]


def info_prueba(pid):
    prereg = sorted(p for p in (RAIZ / "prereg").glob("*.md") if p.name.startswith(pid + "-")) if (RAIZ / "prereg").is_dir() else []
    exp = RAIZ / "experiments" / pid
    evi = RAIZ / "evidence" / pid
    scripts = []
    if exp.is_dir():
        scripts = sorted(p.relative_to(RAIZ).as_posix() for p in exp.rglob("*")
                         if p.is_file() and p.name != "RESULTADOS.md" and "__pycache__" not in p.parts)
    recibos = []
    if evi.is_dir():
        for rc in sorted(evi.glob("*.run.json")):
            try:
                d = json.loads(rc.read_text(encoding="utf-8"))
            except ValueError:
                recibos.append({"ruta": rc.relative_to(RAIZ).as_posix(), "sha": "ilegible", "sin_commit": None, "codigo": None, "python": None})
                continue
            recibos.append({"ruta": rc.relative_to(RAIZ).as_posix(), "sha": sha12(rc),
                            "sin_commit": d.get("repo", {}).get("cambios_sin_commit"),
                            "codigo": d.get("codigo_salida"), "python": d.get("entorno", {}).get("python")})
    pr = None
    if prereg:
        ruta = prereg[0].relative_to(RAIZ).as_posix()
        altas = git("log", "--diff-filter=A", "--format=%h", "--", ruta).splitlines()
        pr = {"ruta": ruta, "commit": altas[-1] if altas else "sin commit"}
    return {"prereg": pr, "scripts": scripts, "recibos": recibos,
            "evidencia": evi.is_dir() and any(evi.iterdir()),
            "resultados": (exp / "RESULTADOS.md").is_file()}


def estado_derivado(i):
    if i["resultados"]:
        return "con resultados"
    if i["recibos"] or i["evidencia"]:
        return "corrida, sin RESULTADOS.md"
    if i["scripts"]:
        return "script escrito, sin correr"
    if i["prereg"]:
        return "registrada"
    return PEND


def esc(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def celda_recibos(i):
    if not i["recibos"]:
        return PEND if not i["evidencia"] else "carpeta sin recibos"
    cel = []
    for r in i["recibos"]:
        marca = ""
        if r["sin_commit"]:
            marca += " (con cambios sin commit)"
        if r["codigo"] not in (0, None):
            marca += f" (exit {r['codigo']})"
        cel.append(f"`{Path(r['ruta']).name}` `{r['sha']}`{marca}")
    return "<br>".join(cel)


def generar():
    reg = json.loads((RAIZ / "trazabilidad" / "registro.json").read_text(encoding="utf-8"))
    ids = list(reg["pruebas"]) + list(reg.get("previas", {}))
    info = {pid: info_prueba(pid) for pid in ids}
    casos = {c["tc"]: c for c in reg["casos"]}
    L = []
    L.append("# Trazabilidad")
    L.append("")
    L.append("Archivo **generado** por `tools/trazabilidad.py` desde `trazabilidad/registro.json` y el repo. No se edita a mano: se regenera con `python tools/trazabilidad.py`.")
    L.append("")
    L.append("Este proyecto no demuestra la hipótesis de Riemann ni afirma nada sobre su verdad. Lo que se traza aquí es qué pruebas de calidad cubren qué requisito y qué evidencia las respalda.")
    L.append("")
    L.append(reg["nota"])
    L.append("")
    L.append("Cada celda sale de un archivo o de `git log`. «pendiente» = todavía no existe. Los hashes de 12 caracteres son el comienzo del SHA-256 de cada recibo `*.run.json`. «Registro previo» es el commit que agregó el archivo.")
    L.append("")
    L.append("## Requisitos, historias, criterios y casos")
    L.append("")
    L.append("| Requisito | Historia | Criterios de aceptación | Casos de prueba | Estado de los casos (revisión del plan) |")
    L.append("|---|---|---|---|---|")
    for q in reg["requisitos"]:
        estados = "; ".join(f"{t}: {casos[t]['revision']}" for t in q["tc"] if t in casos)
        L.append(f"| **{q['id']}** {esc(q['titulo'])} | {q['us']} | {', '.join(q['ac'])} | {', '.join(q['tc'])} | {esc(estados)} |")
    L.append("")
    L.append("## Casos y pruebas del repo")
    L.append("")
    L.append("| Caso | Defectos del plan | Pruebas | Estado |")
    L.append("|---|---|---|---|")
    for c in reg["casos"]:
        ests = []
        for pid in c["pruebas"]:
            e = reg["pruebas"][pid].get("estado_manual") or estado_derivado(info[pid])
            ests.append(f"{pid}: {e}")
        L.append(f"| **{c['tc']}** {esc(c['titulo'])} | {', '.join(c['defectos']) or '-'} | {', '.join(c['pruebas'])} | {esc('; '.join(ests))} |")
    L.append("")
    L.append("## Detalle por prueba")
    L.append("")
    L.append("| Prueba | Registro previo (commit) | Script | Evidencia (recibos) | RESULTADOS.md | Estado | Veredicto |")
    L.append("|---|---|---|---|---|---|---|")
    for pid, p in reg["pruebas"].items():
        i = info[pid]
        pr = f"`{i['prereg']['ruta']}` `{i['prereg']['commit']}`" if i["prereg"] else PEND
        sc = "<br>".join(f"`{s}`" for s in i["scripts"]) or PEND
        rs = f"`experiments/{pid}/RESULTADOS.md`" if i["resultados"] else PEND
        est = p.get("estado_manual") or estado_derivado(i)
        ver = p.get("veredicto") or PEND
        L.append(f"| **{pid}** {esc(p['titulo'])} | {pr} | {sc} | {celda_recibos(i)} | {rs} | {esc(est)} | {esc(ver)} |")
    L.append("")
    L.append("## Pruebas previas (antes del plan externo)")
    L.append("")
    L.append("| Prueba | Relación con el plan | Registro previo (commit) | Script | Evidencia (recibos) | RESULTADOS.md | Veredicto |")
    L.append("|---|---|---|---|---|---|---|")
    for pid, p in reg.get("previas", {}).items():
        i = info[pid]
        pr = f"`{i['prereg']['ruta']}` `{i['prereg']['commit']}`" if i["prereg"] else PEND
        sc = "<br>".join(f"`{s}`" for s in i["scripts"]) or PEND
        rs = f"`experiments/{pid}/RESULTADOS.md`" if i["resultados"] else PEND
        L.append(f"| **{pid}** {esc(p['titulo'])} | {esc(p['relacion'])} | {pr} | {sc} | {celda_recibos(i)} | {rs} | {esc(p['veredicto'])} |")
    L.append("")
    L.append("## Huecos")
    L.append("")
    huecos = []
    for pid in reg["pruebas"]:
        i = info[pid]
        if not i["prereg"]:
            huecos.append(f"- {pid}: sin registro previo.")
        elif not i["resultados"]:
            huecos.append(f"- {pid}: sin RESULTADOS.md.")
        if i["recibos"] and any(r["sin_commit"] for r in i["recibos"]):
            huecos.append(f"- {pid}: algún recibo se corrió con cambios sin commit.")
    L += huecos or ["- ninguno"]
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--comprobar", action="store_true")
    a = ap.parse_args()
    texto = generar()
    destino = RAIZ / "TRAZABILIDAD.md"
    if a.comprobar:
        actual = destino.read_bytes().decode("utf-8") if destino.is_file() else ""
        if actual != texto:
            print("TRAZABILIDAD.md no está al día: corre  python tools/trazabilidad.py")
            return 1
        print("TRAZABILIDAD.md está al día")
        return 0
    destino.write_bytes(texto.encode("utf-8"))
    print(f"TRAZABILIDAD.md escrito ({len(texto.splitlines())} líneas)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
