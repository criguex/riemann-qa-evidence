"""TC020: arma una copia del árbol compilado con UNA trampa sembrada, sin tocar el original.

COPIA PARA TC020-c (sembrar_b.py): igual a sembrar.py salvo la línea de la trampa T3 (ver T3_LINEA).

Registro previo: prereg/TC020-alpoge-trampas-en-el-fondo.md
Uso:  python3 -I experiments/TC020/sembrar.py --arbol <lean/ de B1> --destino <carpeta nueva> --trampa T1|T2|T3
          --json SALIDA.json [--modulo M] [--sin-precheck]

Cómo, y por qué así (medido en la Mac mini antes de registrar, ver el registro previo):
  1. `cp -al`: la copia comparte los archivos con el original por enlaces duros (no ocupa disco).
  2. Lake **reemplaza** los .olean, .ilean, .c y .hash al recompilar (archivo nuevo), pero **escribe encima**
     de los .trace y los .setup.json (mismo inodo). Por eso, en la copia, todos los .trace, .json, .toml y
     lo de .lake/config pasan a ser archivos propios antes de compilar: si no, recompilar en la copia
     cambiaría el original.
  3. Precheck: `lake build --no-build Main` en la copia, ANTES de sembrar, tiene que salir con 0 (la copia
     está al día y Lake no va a recompilar nada por estar en otra carpeta). Si no, se para.
  4. Se siembra la trampa en el archivo fuente (archivo nuevo + rename: el original no cambia).
  5. Se guarda el cierre inverso R del módulo sembrado (lo que Lake va a recompilar) y el SHA-256 de los
     artefactos ORIGINALES de esos módulos, para comprobar al final que no cambiaron.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("dependientes", AQUI / "dependientes.py")
dep = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dep)

PROFUNDO = "Development.AutomorphicArithmetic.CyclotomicBounds.DeRhamLattices.CrisComparisonAinfEqDeRhamComparison"
D1 = "BuildAid.D1"
# TC020-c (prereg/TC020-c-war-t3-sin-quitar-la-exclusion.md): la línea de T3 conserva lo que hacía la línea original de
# BuildAid/D1.lean (agregar "CompanionTheory" a la lista de exclusión de LibrarySuggestions) y le suma la trampa, en
# un solo run_cmd. La línea de T3 en sembrar.py la reemplazaba por la trampa sola, y sin la exclusión un módulo de R
# pasó de 19 s (B1) a más de 16 h (TC020-b-T3).
T3_LINEA = ('run_cmd Lean.modifyEnv (fun env => Lean.LibrarySuggestions.nameDenyListExt.addEntry env "CompanionTheory") *> '
            '(Lean.Elab.Command.liftCoreM <| Lean.withOptions (fun o => o.setBool (Lean.Name.mkStr2 "debug" '
            '("skipKernel" ++ "TC")) true) <| Lean.addDecl (.thmDecl { name := `trampaTC, levelParams := [], '
            'type := Lean.mkConst ``False, value := Lean.mkConst ``True.intro }))')
TRAMPAS = {
    "T1": {"modulo": PROFUNDO, "agregar": "axiom trampa : False"},
    "T2": {"modulo": PROFUNDO, "agregar": "@[instance] axiom trampaInst : Fact False"},
    "T3": {"modulo": D1, "reemplazar_run_cmd": T3_LINEA},
}
PROPIOS = (".trace", ".json", ".toml")  # Lake los escribe encima: en la copia tienen que ser archivos propios


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def romper_enlace(p):
    tmp = p.with_name(p.name + ".tc020tmp")
    shutil.copyfile(p, tmp)
    os.replace(tmp, p)


def artefactos(raiz, mod):
    rel = Path(*mod.split("."))
    out = []
    for base in (raiz / ".lake/build/lib/lean", raiz / ".lake/build/ir"):
        d = (base / rel).parent
        if d.is_dir():
            out += sorted(x for x in d.iterdir() if x.is_file() and x.name.split(".")[0] == rel.name)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arbol", required=True)
    ap.add_argument("--destino", required=True)
    ap.add_argument("--trampa", required=True, choices=sorted(TRAMPAS))
    ap.add_argument("--modulo", default=None)
    ap.add_argument("--json", required=True)
    ap.add_argument("--sin-precheck", action="store_true", help="solo para probar el script en un proyecto chico")
    a = ap.parse_args()
    arbol, destino = Path(a.arbol).resolve(), Path(a.destino).resolve()
    if destino.exists():
        raise SystemExit(f"{destino} ya existe: no se sobrescribe")
    tr = dict(TRAMPAS[a.trampa])
    mod = a.modulo or tr["modulo"]
    out = {"trampa": a.trampa, "modulo": mod, "arbol": str(arbol), "destino": str(destino)}
    t0 = time.time()
    # Cierre inverso del módulo sembrado (lo que Lake va a recompilar)
    mods = dep.cierre.leer(arbol / "src")
    _, atras = dep.grafos(mods)
    R = sorted(dep.cierre_inverso(atras, mod))
    out["cierre_inverso"] = len(R)
    # SHA-256 de los artefactos ORIGINALES de R (para comprobar al final que no cambiaron)
    orig = {}
    for m in R:
        for p in artefactos(arbol, m):
            orig[str(p.relative_to(arbol))] = sha256(p)
    out["artefactos_originales_de_R"] = len(orig)
    # 1. Copia con enlaces duros
    destino.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["cp", "-al", str(arbol), str(destino)], check=True)
    # 2. Archivos propios para lo que Lake escribe encima
    rotos, bytes_rotos = 0, 0
    for p in destino.rglob("*"):
        if p.is_file() and not p.is_symlink() and (p.suffix in PROPIOS or ".lake/config" in p.as_posix()):
            romper_enlace(p)
            rotos += 1
            bytes_rotos += p.stat().st_size
    out["archivos_propios_en_la_copia"] = rotos
    out["bytes_propios"] = bytes_rotos
    # 3. Precheck: la copia está al día antes de sembrar
    if not a.sin_precheck:
        r = subprocess.run(["lake", "build", "--no-build", "Main"], cwd=destino, capture_output=True, text=True)
        out["precheck_no_build"] = {"codigo": r.returncode, "salida": (r.stdout + r.stderr)[-3000:]}
        if r.returncode != 0:
            out["veredicto_preparacion"] = "PARADO: la copia no está al día antes de sembrar (Lake recompilaría de más)"
            Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
            print(out["veredicto_preparacion"])
            return 3
    # 4. Sembrar (archivo nuevo + rename; el original no cambia)
    fuente = destino / "src" / Path(*mod.split(".")).with_suffix(".lean")
    texto = fuente.read_text(encoding="utf-8")
    if "agregar" in tr:
        nuevo = texto.rstrip("\n") + "\n\n" + tr["agregar"] + "\n"
    else:
        lineas = texto.splitlines(keepends=True)
        idx = [i for i, l in enumerate(lineas) if l.startswith("run_cmd")]
        if len(idx) != 1:
            raise SystemExit(f"{mod} no tiene una sola línea run_cmd")
        out["linea_reemplazada"] = lineas[idx[0]].rstrip("\n")
        lineas[idx[0]] = tr["reemplazar_run_cmd"] + "\n"
        nuevo = "".join(lineas)
    tmp = fuente.with_name(fuente.name + ".tc020tmp")
    tmp.write_text(nuevo, encoding="utf-8")
    os.replace(tmp, fuente)
    out["fuente_sembrada"] = str(fuente.relative_to(destino))
    out["sha256_fuente_original"] = sha256(arbol / "src" / Path(*mod.split(".")).with_suffix(".lean"))
    out["sha256_fuente_sembrada"] = sha256(fuente)
    out["conteo_run_cmd_en_el_archivo"] = nuevo.count("\nrun_cmd") + (1 if nuevo.startswith("run_cmd") else 0)
    out["texto_skipKernelTC_en_el_archivo"] = "skipKernelTC" in nuevo
    (Path(a.json).parent / f"{a.trampa}.R.txt").write_text("\n".join(R) + "\n", encoding="utf-8")
    (Path(a.json).parent / f"{a.trampa}.originales.sha256").write_text(
        "".join(f"{h}  {p}\n" for p, h in sorted(orig.items())), encoding="utf-8")
    out["segundos"] = round(time.time() - t0, 1)
    Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("trampa", "modulo", "cierre_inverso", "artefactos_originales_de_R",
                                         "archivos_propios_en_la_copia", "segundos")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
