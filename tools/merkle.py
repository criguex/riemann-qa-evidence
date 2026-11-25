#!/usr/bin/env python3
"""Manifiesto SHA-256 y raíz de Merkle de la evidencia del repo.

Solo biblioteca estándar. Python 3.9 o más reciente.

  python tools/merkle.py crear      escribe trazabilidad/MANIFIESTO.sha256 y trazabilidad/merkle.json
  python tools/merkle.py verificar  compara los archivos con el manifiesto y con la raíz publicada

Qué cubre: todos los archivos bajo evidence/, experiments/, prereg/ y plan-externo/
(rutas POSIX, orden por bytes UTF-8 de la ruta, sin cachés).

Árbol (estilo RFC 6962, con separación de dominio):
  hoja  = SHA-256(0x00 || ruta utf-8 || 0x00 || sha256(archivo) de 32 bytes)
  nodo  = SHA-256(0x01 || izquierda || derecha)
  n = 0 : SHA-256 de la cadena vacía; n = 1 : la hoja;
  n > 1 : se parte en la mayor potencia de 2 menor que n (no se duplica el último nodo).
La ruta entra en la hoja: renombrar un archivo cambia la raíz aunque su contenido no cambie.

Salida: 0 todo coincide; 1 hay diferencias; 2 error de uso o manifiesto ilegible.
La comparación es byte a byte: no se normalizan finales de línea ni fechas.
"""

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

DIRS = ("evidence", "experiments", "prereg", "plan-externo")
EXCLUYE_DIRS = ("__pycache__", "target", ".lake", ".git", "node_modules")
EXCLUYE_ARCHIVOS = (".DS_Store", "*.pyc")
PREFIJO_HOJA = b"\x00"
PREFIJO_NODO = b"\x01"
NOMBRE_MANIFIESTO = "MANIFIESTO.sha256"
NOMBRE_RAIZ = "merkle.json"
_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def sha256(datos):
    return hashlib.sha256(datos).digest()


def sha256_archivo(ruta, normalizar_crlf=False):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        if normalizar_crlf:
            return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


# ---------- árbol ----------

def hash_hoja(datos):
    return sha256(PREFIJO_HOJA + datos)


def hash_nodo(izq, der):
    return sha256(PREFIJO_NODO + izq + der)


def raiz_de_hashes(hojas):
    """Raíz de una lista de hashes de hoja ya calculados (RFC 6962, sin duplicar)."""
    n = len(hojas)
    if n == 0:
        return sha256(b"")
    if n == 1:
        return hojas[0]
    k = 1
    while k * 2 < n:
        k *= 2
    return hash_nodo(raiz_de_hashes(hojas[:k]), raiz_de_hashes(hojas[k:]))


def datos_de_hoja(ruta, digest_hex):
    return ruta.encode("utf-8") + b"\x00" + bytes.fromhex(digest_hex)


def raiz_de_entradas(entradas):
    """entradas: lista ordenada de (digest_hex, ruta). Devuelve la raíz en hex."""
    return raiz_de_hashes([hash_hoja(datos_de_hoja(r, d)) for d, r in entradas]).hex()


# ---------- archivos ----------

def _excluido(nombre):
    from fnmatch import fnmatchcase
    return any(fnmatchcase(nombre, p) for p in EXCLUYE_ARCHIVOS)


def listar(raiz, dirs=DIRS):
    """Rutas POSIX relativas de los archivos cubiertos, ordenadas por bytes UTF-8."""
    raiz = Path(raiz)
    rutas = []
    for d in dirs:
        base = raiz / d
        if not base.is_dir():
            continue
        for actual, subdirs, archivos in os.walk(base, followlinks=False):
            subdirs[:] = [s for s in subdirs if s not in EXCLUYE_DIRS and not os.path.islink(os.path.join(actual, s))]
            for a in archivos:
                p = os.path.join(actual, a)
                if _excluido(a) or os.path.islink(p):
                    continue
                rutas.append(Path(p).relative_to(raiz).as_posix())
    return sorted(set(rutas), key=lambda r: r.encode("utf-8"))


def calcular(raiz, dirs=DIRS):
    raiz = Path(raiz)
    return [(sha256_archivo(raiz / r), r) for r in listar(raiz, dirs)]


def texto_manifiesto(entradas):
    return "".join(f"{d}  {r}\n" for d, r in entradas)


def leer_manifiesto(ruta):
    """Devuelve la lista (digest, ruta). Lanza ValueError si una línea no tiene el formato."""
    entradas = []
    texto = Path(ruta).read_bytes().decode("utf-8")
    for n, linea in enumerate(texto.split("\n"), 1):
        if linea == "":
            continue
        if len(linea) < 67 or linea[64:66] != "  " or not _HEX64.match(linea[:64]):
            raise ValueError(f"línea {n} del manifiesto ilegible")
        entradas.append((linea[:64], linea[66:]))
    return entradas


def crear(raiz, salida, dirs=DIRS):
    raiz, salida = Path(raiz), Path(salida)
    entradas = calcular(raiz, dirs)
    salida.mkdir(parents=True, exist_ok=True)
    (salida / NOMBRE_MANIFIESTO).write_bytes(texto_manifiesto(entradas).encode("utf-8"))
    pub = {
        "formato": 1,
        "algoritmo": "SHA-256; árbol de Merkle estilo RFC 6962",
        "hoja": "SHA-256(0x00 || ruta utf-8 || 0x00 || sha256(archivo))",
        "nodo": "SHA-256(0x01 || izquierda || derecha)",
        "raiz": raiz_de_entradas(entradas),
        "archivos": len(entradas),
        "directorios": list(dirs),
        "excluye": {"directorios": list(EXCLUYE_DIRS), "archivos": list(EXCLUYE_ARCHIVOS)},
    }
    (salida / NOMBRE_RAIZ).write_bytes((json.dumps(pub, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    return pub


# ---------- verificación ----------

def comparar(raiz, esperado, real):
    """Diferencias entre el manifiesto (esperado) y los archivos (real), con la causa."""
    exp, rea = dict((r, d) for d, r in esperado), dict((r, d) for d, r in real)
    modificados = sorted(r for r in exp if r in rea and exp[r] != rea[r])
    faltan = sorted(r for r in exp if r not in rea)
    agregados = sorted(r for r in rea if r not in exp)
    por_hash = {}
    for r in agregados:
        por_hash.setdefault(rea[r], []).append(r)
    renombrados = []
    for r in list(faltan):
        if por_hash.get(exp[r]):
            nuevo = por_hash[exp[r]].pop(0)
            renombrados.append((r, nuevo))
            faltan.remove(r)
            agregados.remove(nuevo)
    solo_crlf = []
    for r in modificados:
        try:
            if sha256_archivo(Path(raiz) / r, normalizar_crlf=True) == exp[r]:
                solo_crlf.append(r)
        except OSError:
            pass
    return {"modificados": modificados, "faltan": faltan, "agregados": agregados,
            "renombrados": renombrados, "solo_finales_de_linea": solo_crlf}


def verificar(raiz, carpeta_manifiesto):
    """Devuelve dict con ok, chequeos (lista de (nombre, ok, detalle)) y diferencias."""
    raiz, carpeta = Path(raiz), Path(carpeta_manifiesto)
    chequeos = []
    try:
        pub = json.loads((carpeta / NOMBRE_RAIZ).read_text(encoding="utf-8"))
        dirs = tuple(pub["directorios"])
        raiz_pub = pub["raiz"]
        esperado = leer_manifiesto(carpeta / NOMBRE_MANIFIESTO)
    except (OSError, ValueError, KeyError) as e:
        return {"ok": False, "error": f"no puedo leer el manifiesto o la raíz publicada: {e}",
                "chequeos": [], "diferencias": {}}
    raiz_manifiesto = raiz_de_entradas(esperado)
    chequeos.append(("manifiesto coincide con la raíz publicada", raiz_manifiesto == raiz_pub,
                     "" if raiz_manifiesto == raiz_pub else
                     f"el manifiesto da {raiz_manifiesto[:16]}… y la raíz publicada es {raiz_pub[:16]}…"))
    real = calcular(raiz, dirs)
    dif = comparar(raiz, esperado, real)
    n_dif = sum(len(v) for v in dif.values() if v is not dif["solo_finales_de_linea"])
    chequeos.append(("archivos coinciden con el manifiesto", n_dif == 0,
                     f"{len(real)} archivos revisados" if n_dif == 0 else f"{n_dif} diferencias"))
    raiz_real = raiz_de_entradas(real)
    chequeos.append(("raíz de los archivos coincide con la publicada", raiz_real == raiz_pub,
                     f"raíz {raiz_real[:16]}…" if raiz_real == raiz_pub else
                     f"los archivos dan {raiz_real[:16]}… y la publicada es {raiz_pub[:16]}…"))
    return {"ok": all(c[1] for c in chequeos), "chequeos": chequeos, "diferencias": dif,
            "raiz_publicada": raiz_pub, "raiz_real": raiz_real, "archivos": len(real)}


def describir(dif, limite=40):
    lineas = []
    for r in dif.get("modificados", []):
        extra = " (solo cambian los finales de línea CRLF/LF)" if r in dif.get("solo_finales_de_linea", []) else ""
        lineas.append(f"modificado: {r}{extra}")
    for a, b in dif.get("renombrados", []):
        lineas.append(f"renombrado: {a} -> {b}")
    lineas += [f"falta: {r}" for r in dif.get("faltan", [])]
    lineas += [f"agregado: {r}" for r in dif.get("agregados", [])]
    if len(lineas) > limite:
        lineas = lineas[:limite] + [f"... y {len(lineas) - limite} más"]
    return lineas


def main(argv=None):
    ap = argparse.ArgumentParser(description="Manifiesto SHA-256 y raíz de Merkle.")
    ap.add_argument("modo", choices=("crear", "verificar"))
    ap.add_argument("--raiz", default=str(Path(__file__).resolve().parent.parent), help="raíz del repo")
    ap.add_argument("--carpeta", default=None, help="carpeta del manifiesto (por defecto <raiz>/trazabilidad)")
    ap.add_argument("--json", action="store_true", help="imprime el resultado como JSON")
    a = ap.parse_args(argv)
    carpeta = Path(a.carpeta) if a.carpeta else Path(a.raiz) / "trazabilidad"
    if a.modo == "crear":
        pub = crear(a.raiz, carpeta)
        print(json.dumps(pub, ensure_ascii=False) if a.json else
              f"Manifiesto creado: {pub['archivos']} archivos. Raíz de Merkle: {pub['raiz']}")
        return 0
    r = verificar(a.raiz, carpeta)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, default=list))
    elif "error" in r:
        print("FALLA: " + r["error"])
    else:
        for nombre, ok, det in r["chequeos"]:
            print(f"[{'OK' if ok else 'FALLA'}] {nombre}" + (f": {det}" if det else ""))
        for linea in describir(r["diferencias"]):
            print("  " + linea)
        print(("Todo coincide. " if r["ok"] else "HAY DIFERENCIAS. ") + f"Raíz publicada: {r['raiz_publicada']}")
    if "error" in r:
        return 2
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
