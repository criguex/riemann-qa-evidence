"""TC018: genera los mutantes del enunciado desde el Statements.lean original de Alpöge.

Registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md.
Uso:  python3 -I experiments/TC018/mutar.py [--comprobar] [--diffs <carpeta>]

Cada mutante es el texto original con dos agregados fijos (un `namespace TC018.<id>` después del
`import` y su `end` al final, para que los nombres no choquen) y UN cambio: un reemplazo de texto
que tiene que aparecer exactamente una vez en el original. Con --comprobar no escribe: compara lo
que generaría con lo que hay en lean-alpoge/TC018/Mutantes/ y sale con 1 si difiere.
"""
import argparse
import difflib
import hashlib
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ORIGINAL = RAIZ / "lean-alpoge" / "Statements.lean"
DESTINO = RAIZ / "lean-alpoge" / "TC018" / "Mutantes"
ENCABEZADO = "import Mathlib\n"

ZZOL = "  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2"
MUTANTES = {
    "M1": ("½ → ⅓ en RiemannZetaZerosOnLine",
           ZZOL, ZZOL.replace("s.re = 1 / 2", "s.re = 1 / 3")),
    "M2": ("quitar «no trivial» en RiemannZetaZerosOnLine",
           "riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1",
           "riemannZeta s = 0 → s ≠ 1"),
    "M3": ("quitar (χ ≠ 1 ∨ s ≠ 1) en DirichletLNonvanishingRightOfHalf",
           "1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0",
           "1 / 2 < s.re → DirichletCharacter.LFunction χ s ≠ 0"),
    "M4": ("0 < s.re → 0 ≤ s.re en DirichletLZerosOnLine",
           "\n    0 < s.re → s.re < 1 →", "\n    0 ≤ s.re → s.re < 1 →"),
    "M5": ("1 / 2 < s.re → 1 / 2 ≤ s.re en DirichletLNonvanishingRightOfHalf",
           "1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1)", "1 / 2 ≤ s.re → (χ ≠ 1 ∨ s ≠ 1)"),
    "KEQ": ("mutante neutro: 1 / 2 → 2⁻¹ en RiemannZetaZerosOnLine",
            ZZOL, ZZOL.replace("s.re = 1 / 2", "s.re = 2⁻¹")),
}


def generar(texto, mid, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"{mid}: el texto a cambiar aparece {texto.count(viejo)} veces, no 1")
    if not texto.startswith(ENCABEZADO):
        raise SystemExit("el original no empieza por `import Mathlib`")
    cuerpo = texto[len(ENCABEZADO):].replace(viejo, nuevo)
    return f"{ENCABEZADO}\nnamespace TC018.{mid}\n{cuerpo}\nend TC018.{mid}\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--comprobar", action="store_true")
    ap.add_argument("--diffs")
    a = ap.parse_args()
    texto = ORIGINAL.read_text(encoding="utf-8")
    print(f"original {ORIGINAL.relative_to(RAIZ)} sha256 {hashlib.sha256(texto.encode()).hexdigest()}")
    malos = 0
    for mid, (desc, viejo, nuevo) in MUTANTES.items():
        mut = generar(texto, mid, viejo, nuevo)
        ruta = DESTINO / f"{mid}.lean"
        if a.comprobar:
            igual = ruta.is_file() and ruta.read_text(encoding="utf-8") == mut
            malos += not igual
            print(f"{mid}: {'igual' if igual else 'DISTINTO'} a {ruta.relative_to(RAIZ)} · {desc}")
        else:
            DESTINO.mkdir(parents=True, exist_ok=True)
            ruta.write_text(mut, encoding="utf-8")
            print(f"{mid}: escrito {ruta.relative_to(RAIZ)} · {desc}")
        if a.diffs:
            d = Path(a.diffs)
            d.mkdir(parents=True, exist_ok=True)
            diff = difflib.unified_diff(texto.splitlines(True), mut.splitlines(True),
                                        "Statements.lean", f"TC018/Mutantes/{mid}.lean")
            (d / f"{mid}.diff").write_text("".join(diff), encoding="utf-8")
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
