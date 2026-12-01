#!/usr/bin/env python3
"""Un comando para repetir las comprobaciones de integridad y los recálculos livianos del repo.

Uso:  python verificar.py        (en Mac o Linux puede ser python3 verificar.py)
Necesita Python 3.9 o más reciente (solo biblioteca estándar, sin FLINT). Usa git si está:
sin git, los recibos cuyo script cambió después de correr dan FALLA (ver el chequeo 2).

Qué revisa:
  1. Las sumas SHA-256 que ya existen (SHA256SUMS*.txt y *.sha256).
  2. Cada recibo *.run.json de evidence/: hashes de sus salidas, entradas y resultados.
     Un archivo de los datos que falta o no coincide da FALLA, con dos excepciones que dan aviso
     (cambio posterior G1, decidido por Cristian; registro previo en prereg/G1-guardian-recibos.md):
     a. Lo que por diseño no va en git (binarios, tablas grandes, cachés): lo declara un .gitignore
        dentro de los datos, y esos .gitignore están en el manifiesto de Merkle.
     b. Un script de experiments/, prereg/ o plan-externo/ que cambió después de correr, si git
        tiene en el commit del recibo un archivo con el mismo SHA-256. Nunca para evidence/.
  3. El manifiesto y la raíz de Merkle publicados en trazabilidad/ (ver tools/merkle.py).
  4. σ(5040) = 19344.
  5. Los 27 fallos de la desigualdad de Robin entre 2 y 5040, con un margen seguro.
  6. La separación del par de Lehmer, desde las líneas 6709 y 6710 de evidence/A/zeros1.gz.

La huella XXXX-XXXX-XXXX depende solo de los datos (evidence/, experiments/, prereg/ y
plan-externo/) y del resultado de cada chequeo. No depende de README, PLAN, docs, CI,
Python, sistema operativo, fecha ni ruta. Descubre lo que haya en evidence/: no necesita
que existan las pruebas de otros.

Este programa no demuestra nada sobre la hipótesis de Riemann.
"""

import argparse
import fnmatch
import gzip
import hashlib
import importlib.util
import json
import os
import platform
import re
import subprocess
import sys
import time
from decimal import Decimal, getcontext
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent
CARPETA_TRAZ = ROOT / "trazabilidad"
DATOS = ("evidence", "experiments", "prereg", "plan-externo")

# Constante de Euler-Mascheroni, 50 decimales. Calculada con mpmath 1.3.0 y con python-flint 0.9.0
# (arb.const_euler); las dos coinciden en los 60 dígitos que se compararon.
EULER_GAMMA = "0.57721566490153286060651209008240243104215933593992"
# Los 27 enteros 2 <= n <= 5040 donde falla la desigualdad de Robin.
# Fuente: https://mathworld.wolfram.com/RobinsTheorem.html (misma lista que usó la prueba R0).
ROBIN_FALLOS = [2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120,
                180, 240, 360, 720, 840, 2520, 5040]
# Separación γ6710 - γ6709 medida con FLINT en la prueba R0: evidence/R0/R0.json, H1.separacion.
SEPARACION_FLINT = Decimal("0.03769849772614018837664839")
TOLERANCIA_TABLA = Decimal("3e-9")  # la misma tolerancia de las pruebas A y R0


def cargar_merkle():
    ruta = ROOT / "tools" / "merkle.py"
    spec = importlib.util.spec_from_file_location("merkle_repo", ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha256(ruta, normalizar_crlf=False):
    with open(ruta, "rb") as f:
        if normalizar_crlf:
            return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()
        h = hashlib.sha256()
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
        return h.hexdigest()


def razon_distinto(ruta, esperado):
    """'distinto', o 'distinto (solo finales de línea)' si pasando CRLF a LF coincide."""
    try:
        if sha256(ruta, normalizar_crlf=True) == esperado:
            return "distinto (solo cambian los finales de línea CRLF/LF)"
    except OSError:
        pass
    return "distinto"


def archivos(patron):
    salida = []
    for d in DATOS:
        base = ROOT / d
        if base.is_dir():
            salida += [p for p in base.rglob(patron) if p.is_file() and "__pycache__" not in p.parts]
    return sorted(set(salida), key=lambda p: p.relative_to(ROOT).as_posix().encode("utf-8"))


def rel(p):
    return Path(p).relative_to(ROOT).as_posix()


# ---------- chequeos: cada uno devuelve (ok, detalle, valor_canonico, avisos) ----------

def leer_tsv_g2(nombre):
    """Registros de G2 (experiments/G2/*.tsv): filas con columnas separadas por tabuladores, sin la cabecera."""
    p = ROOT / "experiments" / "G2" / nombre
    if not p.is_file():
        return []
    filas = [l.split("\t") for l in p.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    return [f + [""] * (3 - len(f)) for f in filas]


def chequeo_sumas():
    listas = archivos("SHA256SUMS*.txt") + archivos("*.sha256")
    # G2: listas que vienen de otro repo; sus archivos se buscan solo junto a la lista (nunca en la raíz)
    ajenas = {f[0]: [x for x in f[2].split(",") if x] for f in leer_tsv_g2("listas-ajenas.tsv")}
    problemas, avisos, total = [], [], 0
    for lista in listas:
        prefijos = ajenas.get(rel(lista))
        for n, linea in enumerate(lista.read_text(encoding="utf-8").splitlines(), 1):
            linea = linea.strip()
            if not linea:
                continue
            esperado, nombre = linea[:64], linea[64:].lstrip(" *")
            if len(esperado) != 64 or not nombre:
                problemas.append(f"{rel(lista)}:{n}: línea ilegible")
                continue
            total += 1
            if prefijos is None:
                candidatos = [lista.parent / nombre, ROOT / nombre]
            else:
                candidatos = [lista.parent / nombre] + [lista.parent / nombre[len(x):] for x in prefijos if nombre.startswith(x)]
            destino = next((c for c in candidatos if c.is_file()), None)
            if destino is None:
                if prefijos is None:
                    problemas.append(f"falta: {nombre} (listado en {rel(lista)})")
                else:
                    avisos.append(f"lista ajena: {nombre} es del otro repo y no se guarda aquí (listado en {rel(lista)})")
            elif sha256(destino) != esperado:
                problemas.append(f"{razon_distinto(destino, esperado)}: {nombre} (listado en {rel(lista)})")
    valor = f"{len(listas)} listas,{total} archivos"
    if problemas:
        return False, f"{valor}, {len(problemas)} con problemas:\n" + "\n".join(problemas[:20]), valor, avisos
    return True, valor, valor, avisos


def reglas_no_versionado():
    """Reglas de los .gitignore que están dentro de los datos: lo que por diseño no va en git.

    Lee solo el subconjunto que usa el repo: un nombre o comodín sin barra (vale en cualquier nivel
    debajo de su carpeta), con barra final (solo carpetas) o con barra inicial (solo el primer nivel).
    Una regla que no sabe leer (negación «!», «**», una barra en el medio) es un error, y el chequeo
    da FALLA: es mejor fallar que adivinar qué quiso excluir alguien.
    """
    reglas = []
    for gi in archivos(".gitignore"):
        carpeta = gi.parent.relative_to(ROOT).parts
        for n, linea in enumerate(gi.read_text(encoding="utf-8").splitlines(), 1):
            linea = linea.strip()
            if not linea or linea.startswith("#"):
                continue
            solo_carpetas = linea.endswith("/")
            anclada = linea.startswith("/")
            patron = linea.strip("/")
            if linea.startswith("!") or "**" in linea or not patron or "/" in patron:
                raise ValueError(f"{rel(gi)}:{n}: verificar.py no sabe leer esta regla de .gitignore: {linea!r}")
            reglas.append((carpeta, patron, solo_carpetas, anclada, f"{rel(gi)}:{n}"))
    return reglas


def no_versionado(ruta, reglas):
    """La regla (archivo:línea) que deja fuera de git a esta ruta relativa a la raíz, o None."""
    partes = Path(ruta).parts
    for carpeta, patron, solo_carpetas, anclada, origen in reglas:
        if partes[:len(carpeta)] != carpeta or len(partes) <= len(carpeta):
            continue
        resto = partes[len(carpeta):]
        candidatos = resto[:-1] if solo_carpetas else resto
        if anclada:
            candidatos = candidatos[:1]
        if any(fnmatch.fnmatchcase(c, patron) for c in candidatos):
            return origen
    return None


_HEX40 = re.compile(r"^[0-9a-f]{40}$")
_RAIZ_GIT = []


def raiz_git():
    """True si ROOT es la raíz de un repositorio git que se puede consultar (se pregunta una vez)."""
    if not _RAIZ_GIT:
        try:
            r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--show-toplevel"],
                               capture_output=True, text=True, timeout=60)
            _RAIZ_GIT.append(r.returncode == 0 and Path(r.stdout.strip()).resolve() == ROOT)
        except (OSError, subprocess.SubprocessError):
            _RAIZ_GIT.append(False)
    return _RAIZ_GIT[0]


def sha256_en_git(commit, ruta):
    """SHA-256 del archivo tal como estaba en ese commit; None si no hay git, ni ese commit, ni el archivo."""
    if not commit or not _HEX40.match(commit) or ruta.startswith("-") or ".." in Path(ruta).parts:
        return None
    if not raiz_git():
        return None
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "cat-file", "blob", f"{commit}:{ruta}"],
                           capture_output=True, timeout=120)
    except (OSError, subprocess.SubprocessError):
        return None
    return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else None


def chequeo_recibos():
    recibos = [p for p in archivos("*.run.json") if p.relative_to(ROOT).parts[0] == "evidence"]
    reglas = reglas_no_versionado()
    problemas, avisos, sin_commit = [], [], 0
    n_no_versionados = n_en_git = 0
    repetidas = {f[0]: f[1] for f in leer_tsv_g2("corridas-repetidas.tsv")}
    # Corridas paradas a mano por decisión de Cristian, sin repetición: su resultado faltante es aviso, no falla,
    # solo si el registro dice quién decidió y la carpeta de la corrida tiene un LEEME.md que lo explica.
    paradas = {f[0]: f for f in leer_tsv_g2("corridas-paradas.tsv")}
    for rc in recibos:
        try:
            d = json.loads(rc.read_text(encoding="utf-8"))
        except ValueError as e:
            problemas.append(f"{rel(rc)}: no es JSON ({e})")
            continue
        if d.get("repo", {}).get("cambios_sin_commit"):
            sin_commit += 1
            avisos.append(f"{rel(rc)}: se corrió con cambios sin commit (cambios_sin_commit = true)")
        commit = d.get("repo", {}).get("commit")
        ruta_prereg = d.get("prereg", {}).get("ruta")
        if not ruta_prereg or not (ROOT / ruta_prereg).is_file():
            problemas.append(f"{rel(rc)}: no existe su registro previo {ruta_prereg}")
        grupos = [("salidas", rc.parent, d.get("salidas", {})), ("entradas", ROOT, d.get("entradas", {})),
                  ("resultados", ROOT, d.get("resultados", {}))]
        for grupo, base, hashes in grupos:
            for nombre, esperado in sorted(hashes.items()):
                p = base / nombre
                falta = not p.is_file()
                if not falta and sha256(p) == esperado:
                    continue
                msg = f"{rel(rc)}: falta {nombre}" if falta else f"{rel(rc)}: {razon_distinto(p, esperado)} {nombre}"
                if base == ROOT and Path(nombre).parts[0] not in DATOS:
                    avisos.append(msg if falta else msg + " (código fuera de los datos: cambió después de la corrida)")
                    continue
                ruta = rel(p)
                regla = no_versionado(ruta, reglas)
                if regla:
                    n_no_versionados += 1
                    avisos.append(f"{msg}: no se versiona por diseño ({regla}); el recibo guarda su SHA-256 {esperado[:16]}…")
                    continue
                if grupo == "entradas" and not falta and Path(ruta).parts[0] != "evidence":
                    en_git = sha256_en_git(commit, ruta)
                    if en_git == esperado:
                        n_en_git += 1
                        avisos.append(f"{rel(rc)}: {ruta} cambió después de la corrida; la versión que corrió "
                                      f"está en git, commit {commit[:7]} (mismo SHA-256)")
                        continue
                    msg += (f": git no tiene esa versión en el commit {str(commit)[:7]}" if en_git
                            else ": no se pudo buscar en git la versión que corrió (sin git, sin historial o sin ese commit)")
                problemas.append(msg)
        if d.get("resultados_faltantes"):
            msg = f"{rel(rc)}: resultados_faltantes = {d['resultados_faltantes']}"
            rep = repetidas.get(rel(rc))
            ok_rep = False
            if rep:
                try:
                    dr = json.loads((ROOT / rep).read_text(encoding="utf-8"))
                    ok_rep = dr.get("codigo_salida") == 0 and not dr.get("resultados_faltantes")
                except (OSError, ValueError):
                    ok_rep = False
            if ok_rep:
                avisos.append(f"{msg}: corrida repetida y declarada en experiments/G2/corridas-repetidas.tsv; vale {rep}")
            elif not rep and rel(rc) in paradas and paradas[rel(rc)][1].strip() and (rc.parent / "LEEME.md").is_file():
                avisos.append(f"{msg}: corrida parada y declarada en experiments/G2/corridas-paradas.tsv "
                              f"({paradas[rel(rc)][1].strip()}); ver {rel(rc.parent / 'LEEME.md')}")
            elif rep:
                problemas.append(f"{msg}: su repetición declarada {rep} no existe, no es JSON o no terminó bien")
            else:
                problemas.append(msg)
    valor = f"{len(recibos)} recibos,{sin_commit} con cambios_sin_commit"
    detalle = f"{valor}; con aviso: {n_no_versionados} no versionados por diseño, {n_en_git} versiones encontradas en git"
    if problemas:
        return False, f"{detalle}; {len(problemas)} problemas:\n" + "\n".join(problemas[:20]), valor, avisos
    return True, detalle, valor, avisos


def chequeo_merkle():
    merkle = cargar_merkle()
    if not (CARPETA_TRAZ / merkle.NOMBRE_RAIZ).is_file():
        return False, "no hay trazabilidad/merkle.json: créalo con  python tools/merkle.py crear", "sin manifiesto", []
    r = merkle.verificar(ROOT, CARPETA_TRAZ)
    if "error" in r:
        return False, r["error"], "ilegible", []
    valor = f"{r['archivos']} archivos"
    if r["ok"]:
        return True, f"{r['archivos']} archivos, raíz {r['raiz_publicada'][:16]}…", valor, []
    lineas = [f"{n}: {det}" for n, ok, det in r["chequeos"] if not ok]
    lineas += merkle.describir(r["diferencias"], limite=20)
    return False, "\n".join(lineas), valor, []


def sigma_hasta(n_max):
    s = [0] * (n_max + 1)
    for d in range(1, n_max + 1):
        for m in range(d, n_max + 1, d):
            s[m] += d
    return s


def chequeo_sigma():
    s = sigma_hasta(5040)
    ok = s[5040] == 19344
    return ok, f"σ(5040) = {s[5040]}", str(s[5040]), []


def chequeo_robin():
    getcontext().prec = 50
    e_gamma = Decimal(EULER_GAMMA).exp()
    s = sigma_hasta(5040)
    fallos, margen_min, n_margen, exceso_5040 = [], None, None, None
    for n in range(2, 5041):
        lado = e_gamma * n * Decimal(n).ln().ln()
        dif = Decimal(s[n]) - lado
        if margen_min is None or abs(dif) < margen_min:
            margen_min, n_margen = abs(dif), n
        if dif >= 0:
            fallos.append(n)
        if n == 5040:
            exceso_5040 = dif
    # Con 50 dígitos el error de cada cuenta es < 1e-40; un margen mínimo > 1e-20 deja cada decisión segura.
    seguro = margen_min > Decimal("1e-20")
    igual = fallos == ROBIN_FALLOS
    exceso = exceso_5040.quantize(Decimal("0.0000001"))
    ok = seguro and igual
    detalle = (f"{len(fallos)} fallos entre 2 y 5040, {'igual' if igual else 'DISTINTO'} a la lista de MathWorld; "
               f"σ(5040) supera la cota por {exceso}; menor distancia a la frontera {float(margen_min):.3g} (n = {n_margen})")
    if not seguro:
        detalle += ": margen demasiado chico, la decisión no es segura"
    return ok, detalle, f"{len(fallos)} fallos,exceso en 5040 = {exceso}", []


def chequeo_lehmer():
    ruta = ROOT / "evidence" / "A" / "zeros1.gz"
    if not ruta.is_file():
        return False, "falta evidence/A/zeros1.gz", "sin tabla", []
    with gzip.open(ruta, "rt", encoding="ascii") as f:
        for n, linea in enumerate(f, 1):
            if n == 6709:
                a = Decimal(linea.strip())
            elif n == 6710:
                b = Decimal(linea.strip())
                break
        else:
            return False, "la tabla tiene menos de 6710 líneas", "tabla corta", []
    sep = b - a
    dif = abs(sep - SEPARACION_FLINT)
    ok = dif <= 2 * TOLERANCIA_TABLA
    detalle = f"γ6710 - γ6709 = {sep} (tabla de Odlyzko); FLINT dio {SEPARACION_FLINT:.12f}; diferencia {float(dif):.2g}"
    return ok, detalle, f"separacion = {sep}", []


CHEQUEOS = [
    ("sumas", "Sumas SHA-256 existentes (SHA256SUMS y .sha256)", chequeo_sumas),
    ("recibos", "Recibos *.run.json de evidence/ (salidas, entradas, resultados)", chequeo_recibos),
    ("merkle", "Manifiesto y raíz de Merkle publicados", chequeo_merkle),
    ("sigma", "σ(5040) = 19344", chequeo_sigma),
    ("robin", "27 fallos de Robin entre 2 y 5040, con margen", chequeo_robin),
    ("lehmer", "Separación del par de Lehmer desde zeros1.gz", chequeo_lehmer),
]


def version_de_datos():
    merkle = cargar_merkle()
    return merkle.raiz_de_entradas(merkle.calcular(ROOT, DATOS))[:12]


def huella(version, resultados):
    partes = [version] + [f"{i}={'OK' if ok else 'FALLA'}:{valor}" for i, ok, valor in resultados]  # huella:partes
    texto = "|".join(partes)  # huella:unir
    h = hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12].upper()
    return f"{h[:4]}-{h[4:8]}-{h[8:]}"


def descubrir():
    ids = sorted({p.relative_to(ROOT).parts[1] for p in archivos("*.run.json") if p.relative_to(ROOT).parts[0] == "evidence"})
    return ids


def main(argv=None):
    ap = argparse.ArgumentParser(description="Repite las comprobaciones de integridad del repo.")
    ap.add_argument("--informe", default=None, help="guarda un informe de texto en esta ruta")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if sys.version_info < (3, 9):
        print("Se necesita Python 3.9 o más reciente. Tienes", platform.python_version())
        return 2
    if not (ROOT / "evidence").is_dir():
        print("No encuentro evidence/. Ejecuta el comando dentro de la carpeta del repositorio.")
        return 2
    version = version_de_datos()
    print()
    print("Verificación de riemann-qa-evidence")
    print(f"Versión de los datos: {version}   Sistema: {platform.system()} {platform.machine()}   Python {platform.python_version()}")
    print(f"Carpetas con recibo: {', '.join(descubrir()) or 'ninguna'}")
    print()
    resultados, filas, avisos = [], [], []
    for i, (cid, nombre, fn) in enumerate(CHEQUEOS, 1):
        t0 = time.time()
        try:
            ok, detalle, valor, av = fn()
        except Exception as exc:  # un chequeo roto es una falla, no un cierre del programa
            ok, detalle, valor, av = False, f"{type(exc).__name__}: {exc}", "error", []
        seg = time.time() - t0
        resultados.append((cid, ok, valor))
        filas.append((nombre, ok, seg, detalle))
        avisos += av
        print(f"  {i}/{len(CHEQUEOS)}  [{'OK' if ok else 'FALLA'}]  {nombre}  ({seg:.1f} s)")
        for linea in detalle.splitlines():
            print("            " + linea)
    codigo = huella(version, resultados)
    pasaron = sum(ok for _, ok, _ in resultados)
    print()
    if avisos:
        print(f"Avisos ({len(avisos)}, no cuentan como falla):")
        for av in avisos[:15]:
            print("  - " + av)
        if len(avisos) > 15:
            print(f"  ... y {len(avisos) - 15} más")
        print()
    if pasaron == len(CHEQUEOS):
        print(f"Resultado: las {len(CHEQUEOS)} comprobaciones salieron OK.")
    else:
        print(f"Resultado: {len(CHEQUEOS) - pasaron} de {len(CHEQUEOS)} comprobaciones FALLARON.")
        if os.name == "nt":
            print("En Windows esto suele pasar cuando git cambia los finales de línea. Clona con: git clone -c core.autocrlf=false ...")
    print(f"Huella: {codigo}")
    print("Si otra persona con la misma versión de los datos obtiene la misma huella, a las dos les dio exactamente lo mismo.")
    if a.informe:
        lineas = ["riemann-qa-evidence · verificar.py", f"versión de los datos: {version}", f"huella: {codigo}", ""]
        for nombre, ok, seg, detalle in filas:
            lineas.append(f"[{'OK' if ok else 'FALLA'}] {nombre}")
            lineas += ["    " + d for d in detalle.splitlines()]
        Path(a.informe).write_bytes(("\n".join(lineas) + "\n").encode("utf-8"))
    return 0 if pasaron == len(CHEQUEOS) else 1


if __name__ == "__main__":
    sys.exit(main())
