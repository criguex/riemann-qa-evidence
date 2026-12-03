"""TC022a: compara, archivo por archivo, los artefactos de build de dos copias de un proyecto Lake.

Uso:  python3 -I comparar.py <copia A> <copia B> --json <salida.json> [--inventario-a f.tsv] [--inventario-b f.tsv]

Recorre <copia>/.lake/packages/*/.lake/build/{lib/lean,ir} y <copia>/.lake/build/{lib/lean,ir}. La clave de cada
archivo es «paquete/ruta relativa» («_proyecto» para el proyecto). La «extensión» es todo lo que sigue al primer
punto del nombre (p. ej. «olean.server», «ilean.hash»).

Se excluyen, y se cuentan aparte (registro previo):
  - extensiones «trace» y «log.json»: guardan el log y las entradas del build, no son artefactos;
  - «setup.json»: es la entrada que Lake le pasa a `lean` (lista de imports con rutas absolutas), no una salida;
  - los módulos «Cache.*» de mathlib y todo lo que termine en «.o», «.o.hash», «.o.trace» o «.rsp»: los deja la
    compilación del ejecutable «cache» (solo en la copia A).

Para cada .olean (y .olean.server, .olean.private) distinto se mide: tamaños, si difiere la cabecera (primeros 88
bytes: marca, versión, githash y dirección base), el primer byte distinto y cuántos bytes difieren (si el tamaño es
igual). Sale con 0 si pudo comparar (el veredicto lo da resumen.py), con 2 si falta una copia.
"""
import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

CABECERA = 88


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def extension(nombre):
    return nombre.split(".", 1)[1] if "." in nombre else ""


def excluido(clave, ext):
    partes_ext = ext.split(".")
    if partes_ext[-1] == "trace" or ext.endswith("log.json"):
        return "trace/log"
    if ext.endswith("setup.json"):
        return "setup.json (entrada de lean)"
    if "o" in partes_ext or ext == "rsp":
        return "ejecutable cache (.o/.rsp)"
    paquete, rel = clave.split("/", 1)
    if paquete == "mathlib":
        partes = rel.split("/")
        # lib/lean/Cache/..., lib/lean/Cache.olean, ir/Cache/..., ir/Cache.c
        i = 2 if partes[0] == "lib" else 1
        if len(partes) > i and (partes[i] == "Cache" or partes[i].startswith("Cache.")):
            return "modulos Cache.* (ejecutable cache)"
    return None


def raices(copia):
    copia = Path(copia)
    out = []
    for pkg in sorted((copia / ".lake" / "packages").iterdir()):
        out.append((pkg.name, pkg / ".lake" / "build"))
    out.append(("_proyecto", copia / ".lake" / "build"))
    return out


def inventario(copia):
    inv = {}
    for paquete, build in raices(copia):
        for sub in ("lib/lean", "ir"):
            base = build / sub
            if not base.is_dir():
                continue
            for f in base.rglob("*"):
                if f.is_file():
                    inv[f"{paquete}/{sub}/{f.relative_to(base)}"] = f
    return inv


def detalle(fa, fb):
    a, b = fa.read_bytes(), fb.read_bytes()
    d = {"tamano_a": len(a), "tamano_b": len(b), "cabecera_distinta": a[:CABECERA] != b[:CABECERA]}
    n = min(len(a), len(b))
    primero = next((i for i in range(n) if a[i] != b[i]), None)
    d["primer_byte_distinto"] = primero if primero is not None else (n if len(a) != len(b) else None)
    if len(a) == len(b):
        n_dist = 0
        for i in range(0, len(a), 1 << 16):
            ca, cb = a[i:i + (1 << 16)], b[i:i + (1 << 16)]
            if ca != cb:
                n_dist += sum(1 for x, y in zip(ca, cb) if x != y)
        d["bytes_distintos"] = n_dist
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--json", required=True)
    ap.add_argument("--inventario-a")
    ap.add_argument("--inventario-b")
    ap.add_argument("--max-detalle", type=int, default=200)
    x = ap.parse_args()
    for c in (x.a, x.b):
        if not (Path(c) / ".lake").is_dir():
            print(f"falta {c}/.lake", file=sys.stderr)
            return 2
    ia, ib = inventario(x.a), inventario(x.b)
    excl = Counter()
    hashes = {}
    for lado, inv, ruta_inv in (("a", ia, x.inventario_a), ("b", ib, x.inventario_b)):
        filas = []
        for clave in sorted(inv):
            h = sha256(inv[clave])
            hashes[(lado, clave)] = h
            filas.append(f"{clave}\t{h}\t{inv[clave].stat().st_size}")
        if ruta_inv:
            Path(ruta_inv).write_text("\n".join(filas) + "\n", encoding="utf-8")
    por_ext = defaultdict(Counter)
    por_paquete = defaultdict(Counter)
    distintos, solo_a, solo_b, detalles = [], [], [], {}
    for clave in sorted(set(ia) | set(ib)):
        ext = extension(clave.rsplit("/", 1)[1])
        motivo = excluido(clave, ext)
        if motivo:
            excl[f"{motivo} · {'A' if clave in ia else ''}{'B' if clave in ib else ''}"] += 1
            continue
        paquete = clave.split("/", 1)[0]
        if clave not in ib:
            estado = "solo_a"; solo_a.append(clave)
        elif clave not in ia:
            estado = "solo_b"; solo_b.append(clave)
        elif hashes[("a", clave)] == hashes[("b", clave)]:
            estado = "iguales"
        else:
            estado = "distintos"; distintos.append(clave)
            if ext.startswith("olean") and len(detalles) < x.max_detalle:
                detalles[clave] = detalle(ia[clave], ib[clave])
        por_ext[ext][estado] += 1
        por_paquete[paquete][estado] += 1
    oleans = {e: dict(c) for e, c in por_ext.items() if e in ("olean", "olean.server", "olean.private")}
    res = {
        "copia_a": str(Path(x.a).resolve()), "copia_b": str(Path(x.b).resolve()),
        "archivos_a": len(ia), "archivos_b": len(ib),
        "excluidos": dict(excl),
        "por_extension": {e: dict(c) for e, c in sorted(por_ext.items())},
        "por_paquete": {p: dict(c) for p, c in sorted(por_paquete.items())},
        "oleans": oleans,
        "distintos": distintos[:2000], "n_distintos": len(distintos),
        "solo_a": solo_a[:2000], "n_solo_a": len(solo_a),
        "solo_b": solo_b[:2000], "n_solo_b": len(solo_b),
        "detalle_oleans_distintos": detalles,
    }
    Path(x.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("archivos_a", "archivos_b", "excluidos", "por_extension", "n_distintos", "n_solo_a", "n_solo_b")}, ensure_ascii=False, indent=1))
    for c in distintos[:30]:
        print("distinto:", c, json.dumps(detalles.get(c, {})))
    for c in solo_a[:15]:
        print("solo en A:", c)
    for c in solo_b[:15]:
        print("solo en B:", c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
