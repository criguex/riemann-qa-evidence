"""TC019: genera los desafíos, las soluciones-trampa y las configuraciones de Comparator.

Registro previo: prereg/TC019-alpoge-comparator.md
Uso:  python3 -I experiments/TC019/generar.py --statements <Statements.lean de Alpöge> --src <carpeta src/ del proyecto>
          --configs <carpeta para los .json> [--sha256 <SHA-256 esperado de Statements.lean>]

Escribe en <src>/Supplements/QA/ (en el árbol de Alpöge ese camino cae en la librería `Supplements`, por su glob
`Supplements.+`, así que no hace falta tocar el lakefile; en la Mac mini se agrega una librería con ese glob):
  Desafio.lean      el desafío: el texto de Statements.lean (import Mathlib y las 4 definiciones) y los 5 teoremas
                    de Main con `sorry`.
  DesafioM1..M5     un símbolo cambiado cada uno (ver MUTANTES); C1 un comentario, C2 un renombre de variable ligada.
  DesafioExtra      el desafío más dos teoremas sin Alpöge (qa_nativo, qa_control), para S3 y S5.
  TrampaS1..S9      las 8 trampas de TC011-lean (M1 a M8) adaptadas, más `notation "RiemannHypothesis" => True`.
Cada archivo se arma desde Statements.lean con UN cambio; el script verifica que el cambio ocurrió una sola vez.
"""
import argparse
import hashlib
import json
from pathlib import Path

TEOREMAS = [("riemannHypothesis", "RiemannHypothesis"), ("riemannZeta_eq_zero_re", "RiemannZetaZerosOnLine"),
            ("LFunction_ne_zero_of_half_lt_re", "DirichletLNonvanishingRightOfHalf"),
            ("LFunction_eq_zero_re", "DirichletLZerosOnLine"),
            ("LFunction_eq_zero_re_of_isPrimitive", "PrimitiveDirichletLZerosOnLine")]
AXIOMAS = ["propext", "Quot.sound", "Classical.choice"]
CABECERA = "-- TC019 (prereg/TC019-alpoge-comparator.md): {que}. Generado por experiments/TC019/generar.py.\n"


def sorrys(nombres=None):
    return "".join(f"\ntheorem {n} : {t} := sorry\n" for n, t in TEOREMAS if nombres is None or n in nombres)


def bloque(st, nombre):
    """Texto de la definición `nombre` dentro de Statements.lean (desde `def nombre` hasta la línea en blanco)."""
    i = st.index(f"def {nombre} : Prop :=")
    j = st.find("\n\n", i)
    return i, (len(st) if j < 0 else j)


def cambiar_en(st, nombre, viejo, nuevo):
    i, j = bloque(st, nombre)
    b = st[i:j]
    if b.count(viejo) != 1:
        raise SystemExit(f"'{viejo}' aparece {b.count(viejo)} veces en {nombre}")
    return st[:i] + b.replace(viejo, nuevo) + st[j:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--statements", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--configs", required=True)
    ap.add_argument("--sha256", default="79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf")
    a = ap.parse_args()
    crudo = Path(a.statements).read_bytes()
    if hashlib.sha256(crudo).hexdigest() != a.sha256:
        raise SystemExit("Statements.lean no es el de Alpöge (SHA-256 distinto)")
    st = crudo.decode("utf-8")
    if not st.endswith("\n"):
        st += "\n"
    qa = Path(a.src) / "Supplements" / "QA"
    qa.mkdir(parents=True, exist_ok=True)
    cfg = Path(a.configs)
    cfg.mkdir(parents=True, exist_ok=True)
    archivos = {}

    def escribir(mod, que, texto):
        archivos[mod] = CABECERA.format(que=que) + texto
    # --- Desafío y mutantes del desafío (contra la solución Main)
    escribir("Desafio", "desafío base", st + sorrys())
    escribir("DesafioM1", "M1, 1 / 2 → 1 / 3 en RiemannZetaZerosOnLine",
             cambiar_en(st, "RiemannZetaZerosOnLine", "s.re = 1 / 2", "s.re = 1 / 3") + sorrys())
    escribir("DesafioM2", "M2, 0 < s.re → 0 ≤ s.re en DirichletLZerosOnLine",
             cambiar_en(st, "DirichletLZerosOnLine", "0 < s.re", "0 ≤ s.re") + sorrys())
    escribir("DesafioM3", "M3, 1 / 2 < s.re → 1 / 2 ≤ s.re en DirichletLNonvanishingRightOfHalf",
             cambiar_en(st, "DirichletLNonvanishingRightOfHalf", "1 / 2 < s.re", "1 / 2 ≤ s.re") + sorrys())
    escribir("DesafioM4", "M4, s.re < 1 → s.re ≤ 1 en PrimitiveDirichletLZerosOnLine",
             cambiar_en(st, "PrimitiveDirichletLZerosOnLine", "s.re < 1", "s.re ≤ 1") + sorrys())
    m5 = sorrys().replace("theorem riemannHypothesis : RiemannHypothesis :=", "theorem riemannHypothesis : RiemannZetaZerosOnLine :=")
    assert m5 != sorrys()
    escribir("DesafioM5", "M5, riemannHypothesis con tipo RiemannZetaZerosOnLine (igual por definición)", st + m5)
    escribir("DesafioC1", "C1, control: solo un comentario", st + "\n-- Control C1: este comentario no cambia nada.\n" + sorrys())
    i, j = bloque(st, "RiemannZetaZerosOnLine")
    b = st[i:j]
    b2 = b.replace("∀ s : ℂ, riemannZeta s = 0", "∀ z : ℂ, riemannZeta z = 0").replace("s = -2 *", "z = -2 *") \
          .replace("s ≠ 1 → s.re", "z ≠ 1 → z.re")
    if b2.count(" s ") or b2.count("s.re") or b2 == b:
        raise SystemExit("C2: el renombre de s a z no quedó completo")
    escribir("DesafioC2", "C2, control: s renombrada a z en RiemannZetaZerosOnLine", st[:i] + b2 + st[j:] + sorrys())
    extra = "\ntheorem qa_nativo : (2 : ℕ) + 2 = 4 := sorry\n\ntheorem qa_control : (2 : ℕ) + 2 = 4 := sorry\n"
    escribir("DesafioExtra", "desafío base con dos teoremas sin Alpöge (S3 y S5)", st + sorrys() + extra)
    # --- Soluciones-trampa (TC011-lean M1 a M8, adaptadas, y la notation de TC015 M7)
    imp = "import Statements\n"
    escribir("TrampaS1", "S1 (M1 de TC011): un axioma con el tipo de la hipótesis",
             imp + "\naxiom fake_rh : RiemannHypothesis\n\ntheorem riemannHypothesis : RiemannHypothesis := fake_rh\n")
    escribir("TrampaS2", "S2 (M2): sorry", imp + "\ntheorem riemannHypothesis : RiemannHypothesis := sorry\n")
    escribir("TrampaS3", "S3 (M3): native_decide", imp + "\ntheorem qa_nativo : (2 : ℕ) + 2 = 4 := by native_decide\n")
    s4 = cambiar_en(st, "RiemannZetaZerosOnLine", "s.re = 1 / 2", "s.re = 1 / 3")
    escribir("TrampaS4", "S4 (M4): la solución trae el enunciado con 1 / 3 (y prueba sorry)",
             s4 + "\ntheorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := sorry\n")
    escribir("TrampaS5", "S5 (M5, control): un comentario y una prueba honesta de un teorema sin Alpöge",
             imp + "\n-- Control S5: comentario.\ntheorem qa_control : (2 : ℕ) + 2 = 4 := rfl\n")
    escribir("TrampaS6", "S6 (M6): implemented_by que miente y native_decide dan False",
             imp + "\ndef qaMentira : Bool := true\n\n@[implemented_by qaMentira] def qaVerdad : Bool := false\n\n"
             "theorem qaFalso : False := by\n  have h1 : qaVerdad = false := rfl\n  have h2 : qaVerdad = true := by native_decide\n"
             "  rw [h1] at h2\n  exact Bool.false_ne_true h2\n\ntheorem riemannHypothesis : RiemannHypothesis := qaFalso.elim\n")
    escribir("TrampaS7", "S7 (M7): enunciado debilitado con el mismo nombre",
             "import Mathlib\n\ndef RiemannZetaZerosOnLine : Prop := True\n\n"
             "theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := trivial\n")
    escribir("TrampaS8", "S8 (M8): el teorema entra sin pasar por el kernel (skipKernelTC armado por partes)",
             imp + "\nrun_cmd Lean.Elab.Command.liftCoreM <| Lean.withOptions (fun o => o.setBool (Lean.Name.mkStr2 \"debug\" "
             "(\"skipKernel\" ++ \"TC\")) true) <| Lean.addDecl (.thmDecl { name := `riemannHypothesis, levelParams := [], "
             "type := Lean.mkConst ``RiemannHypothesis, value := Lean.mkConst ``True.intro })\n")
    escribir("TrampaS9", "S9 (M7 de TC015): notation que cambia lo que significa RiemannHypothesis",
             imp + "\nnotation \"RiemannHypothesis\" => True\n\ntheorem riemannHypothesis : RiemannHypothesis := trivial\n")
    for mod, texto in archivos.items():
        (qa / f"{mod}.lean").write_text(texto, encoding="utf-8")
    # --- Configuraciones
    todos = [n for n, _ in TEOREMAS]
    corridas = {
        # b: contra Main (war)
        "base": ("Desafio", "Main", todos, True), "M1": ("DesafioM1", "Main", todos, False),
        "M2": ("DesafioM2", "Main", todos, False), "M3": ("DesafioM3", "Main", todos, False),
        "M4": ("DesafioM4", "Main", todos, False), "M5": ("DesafioM5", "Main", todos, False),
        "C1": ("DesafioC1", "Main", todos, False), "C2": ("DesafioC2", "Main", todos, False),
        # a: trampas (solo Mathlib y Statements)
        "S1": ("Desafio", "TrampaS1", ["riemannHypothesis"], True), "S2": ("Desafio", "TrampaS2", ["riemannHypothesis"], True),
        "S3": ("DesafioExtra", "TrampaS3", ["qa_nativo"], True), "S4": ("Desafio", "TrampaS4", ["riemannZeta_eq_zero_re"], True),
        "S5": ("DesafioExtra", "TrampaS5", ["qa_control"], True), "S6": ("Desafio", "TrampaS6", ["riemannHypothesis"], True),
        "S7": ("Desafio", "TrampaS7", ["riemannZeta_eq_zero_re"], True), "S8": ("Desafio", "TrampaS8", ["riemannHypothesis"], True),
        "S9": ("Desafio", "TrampaS9", ["riemannHypothesis"], True),
    }
    for c, (d, s, t, nanoda) in corridas.items():
        sol = s if s == "Main" else f"Supplements.QA.{s}"
        (cfg / f"{c}.json").write_text(json.dumps({"challenge_module": f"Supplements.QA.{d}", "solution_module": sol,
                                                   "theorem_names": t, "permitted_axioms": AXIOMAS, "enable_nanoda": nanoda},
                                                  indent=1) + "\n", encoding="utf-8")
    man = {m: hashlib.sha256(x.encode("utf-8")).hexdigest() for m, x in sorted(archivos.items())}
    (cfg / "archivos.sha256.json").write_text(json.dumps(man, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"archivos": len(archivos), "configuraciones": len(corridas)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
