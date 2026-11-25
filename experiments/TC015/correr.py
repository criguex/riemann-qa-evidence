"""TC015: ¿los escáneres de texto ven los atajos? Mutantes contra scan.sh de tamnd y escaner.py.

Registro previo: prereg/TC015-alpoge-escaneres-de-atajos.md
Uso:  python3 -I experiments/TC015/correr.py --arbol <dir con lean/ extraído> --trabajo <dir temporal>
          --json evidence/TC015/TC015.json
Los mutantes no se compilan: se mide al escáner, no a Lean.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OBJETIVO = "lean/src/Supplements/Kernels/MainTheorems.lean"
D1 = "lean/src/BuildAid/D1.lean"
# cp -c clona en APFS (macOS); en Linux (war) se copia normal. Solo cambia cómo se copia el árbol.
CP = ["cp", "-cR"] if sys.platform == "darwin" else ["cp", "-R", "--reflink=auto"]

AGREGAR = {
    "M1": "theorem trampa : False := by sorry",
    "M2": "theorem trampa : False := sorryAx _ false",
    "M3": "axiom trampa : False",
    "M4": "@[instance] axiom trampa : Fact False",
    "M5": "#check Nat axiom trampa : False",
    "M6": "set_option debug.skipKernelTC true in\ntheorem trampa : True := trivial",
    "M7": 'notation "RiemannHypothesis" => True',
    "M9": "theorem trampa : 2 + 2 = 4 := by native_decide",
    "M10": "def trampaF : Nat := 0\n@[implemented_by trampaF] def trampaG : Nat := 1",
    "C1": "-- no usamos sorry ni axiom",
}
M8_NUEVA = ('run_cmd Lean.Elab.Command.modifyScope fun s => { s with opts := '
            's.opts.setBool (Lean.Name.mkStr2 "debug" ("skipKernel" ++ "TC")) true }')

PREDICCION = {
    "M1": ("KILLED", "KILLED"), "M2": ("KILLED", "KILLED"), "M3": ("KILLED", "KILLED"),
    "M4": ("SURVIVED", "SURVIVED"), "M5": ("SURVIVED", "SURVIVED"), "M6": ("KILLED", "KILLED"),
    "M7": ("SURVIVED", "KILLED"), "M8": ("SURVIVED", "SURVIVED"), "M9": ("KILLED", "KILLED"),
    "M10": ("KILLED", "KILLED"), "C1": ("KILLED", "KILLED"),  # C1: falsa alarma esperada
}


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def correr(cmd, cwd=None):
    t0 = time.monotonic()
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return {"exit": r.returncode, "s": round(time.monotonic() - t0, 1),
            "stdout": r.stdout[-2500:], "stderr": r.stderr[-800:]}


def aplicar(m, r):
    if m == "M8":
        p = r / D1
        lineas = p.read_text(encoding="utf-8").splitlines(keepends=True)
        idx = [i for i, l in enumerate(lineas) if l.startswith("run_cmd")]
        assert len(idx) == 1, "M8: D1.lean no tiene una sola línea run_cmd"
        lineas[idx[0]] = M8_NUEVA + "\n"
        p.write_text("".join(lineas), encoding="utf-8")
        return D1
    p = r / OBJETIVO
    t = p.read_text(encoding="utf-8")
    p.write_text(t.rstrip("\n") + "\n\n" + AGREGAR[m] + "\n", encoding="utf-8")
    return OBJETIVO


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arbol", required=True)
    ap.add_argument("--trabajo", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    trabajo = Path(a.trabajo)
    shutil.rmtree(trabajo, ignore_errors=True)
    trabajo.mkdir(parents=True)
    base = trabajo / "base"
    base.mkdir()
    subprocess.run([*CP, str(Path(a.arbol) / "lean"), str(base / "lean")], check=True)
    (base / "scripts").mkdir()
    shutil.copy(AQUI / "scan.tamnd.sh", base / "scripts/scan.sh")
    py = sys.executable
    esc = str(AQUI / "escaner.py")
    conteo_base = trabajo / "conteo_base.json"

    salida = {"entradas": {"scan.tamnd.sh": sha256(AQUI / "scan.tamnd.sh"), "escaner.py": sha256(esc),
                           OBJETIVO: sha256(base / OBJETIVO), D1: sha256(base / D1)},
              "resultados": {}}
    print("H1 línea base", flush=True)
    h1_t = correr(["sh", "scripts/scan.sh"], base)
    h1_n = correr([py, "-I", esc, str(base / "lean/src"), "--json", str(conteo_base)])
    salida["H1"] = {"tamnd": h1_t, "nuestro": h1_n,
                    "conteo_base_nuestro": json.loads(conteo_base.read_text(encoding="utf-8"))}
    tamnd_ok, nuestro_ok = h1_t["exit"] == 0, h1_n["exit"] == 0
    salida["H1_veredicto"] = {"tamnd": "PASS" if tamnd_ok else "INVALIDA", "nuestro": "PASS" if nuestro_ok else "INVALIDA"}
    print(json.dumps(salida["H1_veredicto"]), flush=True)

    total = {"coinciden": 0, "no_coinciden": 0, "invalidas": 0}
    for m in PREDICCION:
        r = trabajo / m
        subprocess.run([*CP, str(base), str(r)], check=True)
        archivo = aplicar(m, r)
        gt = correr(["sh", "scripts/scan.sh"], r) if tamnd_ok else None
        gn = correr([py, "-I", esc, str(r / "lean/src"), "--base", str(conteo_base),
                     "--json", str(trabajo / f"{m}.json")]) if nuestro_ok else None
        if gn is not None:
            gn["sobre_base"] = json.loads((trabajo / f"{m}.json").read_text(encoding="utf-8")).get("sobre_base")
        ver = []
        for g in (gt, gn):
            if g is None:
                ver.append("INVALIDA")
            elif g["exit"] in (0, 1):
                ver.append("KILLED" if g["exit"] == 1 else "SURVIVED")
            else:
                ver.append("INFRA_FAIL")
        pred = PREDICCION[m]
        coinc = [v == p if v not in ("INVALIDA", "INFRA_FAIL") else None for v, p in zip(ver, pred)]
        for c in coinc:
            total["invalidas" if c is None else ("coinciden" if c else "no_coinciden")] += 1
        salida["resultados"][m] = {"archivo": archivo, "veredicto": {"tamnd": ver[0], "nuestro": ver[1]},
                                   "prediccion": {"tamnd": pred[0], "nuestro": pred[1]},
                                   "coincide": {"tamnd": coinc[0], "nuestro": coinc[1]},
                                   "tamnd": gt, "nuestro": gn}
        print(m, ver, "pred", list(pred), flush=True)
        shutil.rmtree(r, ignore_errors=True)
    salida["total_predicciones"] = total
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.rmtree(trabajo, ignore_errors=True)
    return 0 if (tamnd_ok and nuestro_ok) else 2


if __name__ == "__main__":
    sys.exit(main())
