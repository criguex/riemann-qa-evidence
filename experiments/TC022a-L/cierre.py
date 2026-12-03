"""TC022a-L: cierre de imports (dentro de Mathlib) de cada módulo, leído de las cabeceras de los .lean.

Uso:  python3 -I cierre.py <carpeta de mathlib> --json <salida.json> --distintos M1,M2,... <módulo> [<módulo> ...]

Lee la cabecera de cada archivo (comentarios, `module`, `prelude` e `import`, con `public`, `meta` y `all`) hasta la
primera línea que no sea nada de eso, y sigue solo los imports `Mathlib.*`. Para cada módulo pedido da el tamaño
de su cierre, cuáles de los módulos `--distintos` (los 10 de TC022a con `.olean.private` distinto) están en él y
cuáles de esos se importan con `import all` (el único import que carga la parte privada en el sistema de módulos).
"""
import argparse
import json
import re
import sys
from pathlib import Path

IMP = re.compile(r"^(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(.+)$")


def imports(src):
    out, en_bloque = [], 0
    for linea in src.read_text(encoding="utf-8").splitlines():
        s = linea.strip()
        if en_bloque:
            en_bloque += s.count("/-") - s.count("-/")
            continue
        if not s or s.startswith("--"):
            continue
        if s.startswith("/-"):
            en_bloque = s.count("/-") - s.count("-/")
            continue
        s = re.sub(r"\s+--.*$", "", s)
        if s in ("module", "prelude"):
            continue
        m = IMP.match(s)
        if not m:
            break
        out += [(t, " all " in f" {s} ") for t in m.group(1).split()]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mathlib"); ap.add_argument("modulos", nargs="+")
    ap.add_argument("--json", required=True); ap.add_argument("--distintos", default="")
    a = ap.parse_args()
    raiz = Path(a.mathlib)
    dist = {d.replace("/", ".") for d in a.distintos.split(",") if d}
    memo = {}

    def directos(m):
        if m not in memo:
            f = raiz / (m.replace(".", "/") + ".lean")
            memo[m] = [i for i in imports(f) if i[0].startswith("Mathlib.")] if f.is_file() else None
        return memo[m]

    res, ok = {}, True
    for mod in a.modulos:
        m0 = mod.replace("/", ".")
        visto, pila, faltan, con_all = set(), [m0], [], set()
        while pila:
            m = pila.pop()
            if m in visto:
                continue
            visto.add(m)
            d = directos(m)
            if d is None:
                faltan.append(m); continue
            pila += [i for i, _ in d]
            con_all |= {i for i, todo in d if todo}
        visto.discard(m0)
        en = sorted(visto & dist)
        en_all = sorted(con_all & dist)
        ok &= not faltan
        res[mod] = {"cierre_mathlib": len(visto), "distintos_en_el_cierre": en,
                    "distintos_con_import_all": en_all, "sin_archivo": faltan}
        print(f"{mod}\tcierre {len(visto)}\tdistintos importados: {', '.join(en) or 'ninguno'}"
              f"\tcon `import all`: {', '.join(en_all) or 'ninguno'}"
              + (f"\tSIN ARCHIVO: {faltan}" if faltan else ""), flush=True)
    Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
