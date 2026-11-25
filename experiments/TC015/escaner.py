"""S-nuestro: escáner de texto de atajos en una prueba Lean (TC015).

Uso:  python3 -I experiments/TC015/escaner.py <dir lean/src> [--base conteos.json] [--json salida.json]
Cuenta líneas que coinciden con cada patrón en los *.lean. Con --base, sale con 1 si algún conteo
supera al de la base (la misma regla de topes que scan.sh de tamnd); sin --base, solo informa.
Patrones: los de la exploración del 25-nov-2026 más sorryAx y addDeclWithoutChecking.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

PATRONES = {
    "sorry": r"\bsorry\b",
    "sorryAx": r"sorryAx",
    "admit": r"\badmit\b",
    "axiom": r"^\s*(private\s+|protected\s+)?axiom\b",
    "native_decide": r"native_decide",
    "implemented_by": r"implemented_by",
    "extern": r"@\[extern",
    "unsafe": r"\bunsafe\b",
    "opaque": r"^\s*opaque\b",
    "set_option_debug": r"set_option\s+debug",
    "skipKernelTC": r"debug\.skipKernelTC",
    "macro_syntax_notation": r"^\s*(local\s+|scoped\s+)?(macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix)\b",
    "csimp": r"\bcsimp\b",
    "run_cmd": r"run_cmd|run_elab|run_meta",
    "initialize": r"initialize\b",
    "addDecl_Environment": r"addDecl|Environment\.",
    "addDeclWithoutChecking": r"addDeclWithoutChecking",
    "import_Lean": r"^import Lean",
    "reduceBool_trustCompiler": r"ofReduceBool|reduceBool|Lean\.trustCompiler",
}
RX = {k: re.compile(v, re.M) for k, v in PATRONES.items()}


def contar(src):
    conteo = {k: 0 for k in PATRONES}
    archivos = 0
    for d, _, nombres in os.walk(src):
        for n in nombres:
            if not n.endswith(".lean"):
                continue
            archivos += 1
            texto = (Path(d) / n).read_text(encoding="utf-8", errors="replace")
            for k, rx in RX.items():
                if k == "sorryAx" and "sorryAx" not in texto:
                    continue
                # cuenta líneas distintas con coincidencia, como grep -c
                lineas = {texto.count("\n", 0, m.start()) for m in rx.finditer(texto)}
                conteo[k] += len(lineas)
    return archivos, conteo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--base")
    ap.add_argument("--json")
    a = ap.parse_args()
    archivos, conteo = contar(a.src)
    out = {"archivos": archivos, "conteo": conteo}
    codigo = 0
    if a.base:
        base = json.loads(Path(a.base).read_text(encoding="utf-8"))["conteo"]
        out["sobre_base"] = {k: [base[k], conteo[k]] for k in conteo if conteo[k] > base[k]}
        codigo = 1 if out["sobre_base"] else 0
    for k, v in conteo.items():
        print(f"{k:26s} {v:6d}")
    if a.json:
        Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
