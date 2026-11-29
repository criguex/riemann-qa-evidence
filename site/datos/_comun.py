"""Piezas compartidas por los generadores de datos de site/datos/.

Reglas: ninguna cifra se escribe a mano; todo sale de un cálculo o de un archivo
ya commiteado en el repo, cuyo SHA-256 queda anotado en la salida. Las salidas
son deterministas: correr de nuevo el mismo script en el mismo entorno da el
mismo archivo, byte por byte (no hay fechas ni rutas absolutas).
"""
import gzip
import hashlib
import json
import platform
import sys
from pathlib import Path

DATOS = Path(__file__).resolve().parent
SITE = DATOS.parent
RAIZ = SITE.parent

TABLA_ODLYZKO = RAIZ / "evidence" / "A" / "zeros1.gz"
TABLA_ODLYZKO_SHA = RAIZ / "evidence" / "A" / "zeros1.gz.sha256"


def rel(ruta):
    """Ruta relativa a la raíz del repo, con / (para que el JSON no dependa de la máquina)."""
    return Path(ruta).resolve().relative_to(RAIZ).as_posix()


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def generador(script):
    return {"script": rel(script), "sha256": sha256(script)}


def entorno():
    import flint
    import mpmath
    return {
        "python": platform.python_version(),
        "python_flint": flint.__version__,
        "flint": getattr(flint, "__FLINT_VERSION__", "desconocida"),
        "mpmath": mpmath.__version__,
    }


def leer_ceros_odlyzko(cuantos):
    """Primeras `cuantos` líneas de zeros1.gz, como texto, tras verificar su SHA-256."""
    registrado = TABLA_ODLYZKO_SHA.read_text(encoding="utf-8").split()[0]
    medido = sha256(TABLA_ODLYZKO)
    if medido != registrado:
        raise SystemExit(f"zeros1.gz no coincide con su hash registrado: {medido} != {registrado}")
    ceros = []
    with gzip.open(TABLA_ODLYZKO, "rt", encoding="ascii") as f:
        for linea in f:
            ceros.append(linea.strip())
            if len(ceros) == cuantos:
                break
    return ceros, {"ruta": rel(TABLA_ODLYZKO), "sha256": medido,
                   "hash_registrado_en": rel(TABLA_ODLYZKO_SHA), "coincide": True}


def _es_escalar(v):
    return v is None or isinstance(v, (bool, int, float, str))


def _a_texto(v, nivel):
    """JSON con sangría de 1, pero las listas de escalares van en una sola línea
    y las listas de listas, una fila por línea (archivos chicos y legibles)."""
    sangria = " " * (nivel + 1)
    if isinstance(v, dict):
        if not v:
            return "{}"
        partes = [f"{sangria}{json.dumps(k, ensure_ascii=False)}: {_a_texto(x, nivel + 1)}" for k, x in v.items()]
        return "{\n" + ",\n".join(partes) + "\n" + " " * nivel + "}"
    if isinstance(v, list):
        if all(_es_escalar(x) for x in v):
            return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        if all(isinstance(x, list) and all(_es_escalar(y) for y in x) for x in v):
            filas = [sangria + json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in v]
            return "[\n" + ",\n".join(filas) + "\n" + " " * nivel + "]"
        partes = [sangria + _a_texto(x, nivel + 1) for x in v]
        return "[\n" + ",\n".join(partes) + "\n" + " " * nivel + "]"
    return json.dumps(v, ensure_ascii=False)


def escribir_json(ruta, obj):
    """Escribe JSON determinista y verifica que se pueda volver a leer igual."""
    texto = _a_texto(obj, 0) + "\n"
    if json.loads(texto) != json.loads(json.dumps(obj)):
        raise SystemExit(f"el JSON de {ruta} no se relee igual")
    Path(ruta).write_text(texto, encoding="utf-8")
    print(f"escrito {rel(ruta)} ({len(texto.encode('utf-8'))} bytes)", file=sys.stderr)


def leer_json(ruta):
    return json.loads(Path(ruta).read_text(encoding="utf-8"))
