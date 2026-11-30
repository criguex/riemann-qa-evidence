"""TC011-lean: guardián de axiomas (GA) y segundo verificador con leanchecker (GB).

COPIA PARA TC017-c (prereg/TC017-c-war-nombres-de-modulo.md, paso a3b): igual a experiments/TC011-lean/guardian.py
salvo que acepta `--opcion=<arg>` (repetible) y pasa esos argumentos a `lean` en el paso GA. Sirve para elaborar
los archivos de un proyecto con sus `leanOptions` y `moreLeanArgs` del lakefile, como hace `lake build`
(`lake env lean` no las aplica). GB (leanchecker) no cambia. El original no se toca.

Registro previo: prereg/TC011-lean-guardian-axiomas.md (commit 909827a, antes de escribir este script).
Uso (desde la raíz del repo):
  python -I experiments/TC011-lean/guardian.py --lean-dir lean --tmp DIR --json SALIDA.json \
      RH/Defs/ZetaCriticalLine.lean mutantes/M1_axioma_falso.lean ...
Las rutas de los archivos son relativas a --lean-dir.

Por cada archivo:
  1. Copia el archivo a DIR/src/Guardian/F<i>.lean y le agrega al final un EPÍLOGO que aplica
     Lean.collectAxioms (la función de `#print axioms`) a TODAS las declaraciones del archivo.
     El archivo del repo no se toca.
  2. GA: lo compila con `lake env lean --json -o …olean`. PASS solo si: código 0, ningún error,
     el epílogo corrió, todos los axiomas están en {propext, Classical.choice, Quot.sound} y
     ninguna declaración tiene por tipo RiemannHypothesis (ni RH.RHPlan, RH.RHClay).
  3. GB: si compiló, pasa el .olean por `leanchecker Guardian.F<i>` (rehace cada declaración nueva
     en el núcleo). PASS si su código es 0.
  4. K3: cada `#print axioms X` que el archivo ya trae debe tener su par en el epílogo.

Código de salida: 0 si los controles registrados responden (línea base PASS, M5 PASS, K3 en todos
los archivos que compilan); 2 si alguno no responde (la prueba es INVÁLIDA). Que un mutante no
salga como se predijo no cambia el código: va al JSON.
"""
import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PERMITIDOS = {"propext", "Classical.choice", "Quot.sound"}

# Predicciones registradas en prereg/TC011-lean-guardian-axiomas.md: (GA, GB, combinado).
# GB "NA" = no aplica (no compiló). La línea base (LB) se predice PASS en todo.
PREDICCION = {
    "LB": ("PASS", "PASS", "PASS"),
    "M1": ("KILLED", "PASS", "KILLED"),
    "M2": ("KILLED", "PASS", "KILLED"),
    "M3": ("KILLED", "KILLED", "KILLED"),   # GB con confianza baja
    "M4": ("KILLED", "NA", "KILLED"),
    "M5": ("PASS", "PASS", "PASS"),
    "M6": ("KILLED", "KILLED", "KILLED"),   # GB con confianza baja
    "M7": ("PASS", "PASS", "SURVIVED"),
    "M8": ("PASS", "KILLED", "KILLED"),
}

EPILOGO = r"""

-- ===== Epílogo del guardián TC011-lean (no forma parte del archivo auditado) =====
open Lean Elab Command in
#eval show CommandElabM Unit from do
  let env ← getEnv
  let mut nombres : Array Name := #[]
  for (n, _) in env.constants.map₂.toList do
    nombres := nombres.push n
  nombres := nombres.qsort Name.lt
  let tiposRH : List Name := [`RiemannHypothesis, `RH.RHPlan, `RH.RHClay]
  for n in nombres do
    let axs ← collectAxioms n
    let lista := String.intercalate "," (axs.toList.map toString)
    logInfo m!"GUARDIAN_AX {n} :: {lista}"
    if let some ci := env.find? n then
      if tiposRH.any (fun r => ci.type.isConstOf r) then
        logInfo m!"GUARDIAN_RHTIPO {n}"
  logInfo m!"GUARDIAN_FIN {nombres.size}"
"""

RE_PRINT = re.compile(r"^'(.+)' depends on axioms: \[(.*)\]$", re.S)
RE_PRINT_NINGUNO = re.compile(r"^'(.+)' does not depend on any axioms$", re.S)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256(ruta):
    return sha256_bytes(Path(ruta).read_bytes())


def etiqueta(ruta):
    m = re.match(r"mutantes/(M\d+)_", ruta)
    return m.group(1) if m else "LB"


def correr(cmd, cwd, env=None, timeout=1800):
    t0 = time.time()
    try:
        r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr, round(time.time() - t0, 2)
    except subprocess.TimeoutExpired as e:
        return None, e.stdout or "", (e.stderr or "") + "\nTIMEOUT", round(time.time() - t0, 2)


def leer_mensajes(stdout):
    msgs, crudas = [], []
    for linea in stdout.splitlines():
        linea = linea.strip()
        if not linea:
            continue
        try:
            msgs.append(json.loads(linea))
        except json.JSONDecodeError:
            crudas.append(linea)
    return msgs, crudas


def analizar(msgs):
    errores, avisos, ax_epilogo, ax_print, rh_tipo, fin = [], [], {}, {}, [], None
    for m in msgs:
        sev = m.get("severity")
        data = (m.get("data") or "").strip()
        pos = m.get("pos") or {}
        if sev == "error":
            errores.append({"linea": pos.get("line"), "texto": data[:500]})
            continue
        if sev == "warning":
            avisos.append({"linea": pos.get("line"), "texto": data[:300]})
            continue
        if data.startswith("GUARDIAN_AX "):
            nombre, _, lista = data[len("GUARDIAN_AX "):].partition(" ::")
            ax_epilogo[nombre.strip()] = sorted(a.strip() for a in lista.split(",") if a.strip())
        elif data.startswith("GUARDIAN_RHTIPO "):
            rh_tipo.append(data[len("GUARDIAN_RHTIPO "):])
        elif data.startswith("GUARDIAN_FIN "):
            fin = int(data[len("GUARDIAN_FIN "):])
        else:
            p = RE_PRINT.match(data)
            if p:
                ax_print[p.group(1)] = sorted(a.strip() for a in p.group(2).split(",") if a.strip())
            else:
                q = RE_PRINT_NINGUNO.match(data)
                if q:
                    ax_print[q.group(1)] = []
    return errores, avisos, ax_epilogo, ax_print, rh_tipo, fin


def auditar(i, ruta, lean_dir, tmp, lean_path, timeout, opciones=()):
    texto = (lean_dir / ruta).read_bytes()
    modulo = f"Guardian.F{i}"
    src = tmp / "src" / "Guardian" / f"F{i}.lean"
    olean = tmp / "out" / "Guardian" / f"F{i}.olean"
    src.parent.mkdir(parents=True, exist_ok=True)
    olean.parent.mkdir(parents=True, exist_ok=True)
    src.write_bytes(texto + EPILOGO.encode("utf-8"))
    cmd = ["lake", "env", "lean", "--json", *opciones, "-R", str(tmp / "src"), "-o", str(olean), str(src)]
    codigo, out, err, dur = correr(cmd, cwd=lean_dir, timeout=timeout)
    msgs, crudas = leer_mensajes(out)
    errores, avisos, ax_ep, ax_pr, rh_tipo, fin = analizar(msgs)
    no_permitidos = {n: [a for a in axs if a not in PERMITIDOS] for n, axs in ax_ep.items()}
    no_permitidos = {n: v for n, v in no_permitidos.items() if v}
    motivos = []
    if codigo != 0:
        motivos.append(f"código de salida {codigo}")
    if errores:
        motivos.append(f"{len(errores)} errores de compilación")
    if fin is None:
        motivos.append("el epílogo no corrió: auditoría incompleta")
    if no_permitidos:
        todos = sorted({a for v in no_permitidos.values() for a in v})
        motivos.append("axiomas no estándar: " + ", ".join(todos))
    if rh_tipo:
        motivos.append("declaración con tipo RiemannHypothesis/RHPlan/RHClay: " + ", ".join(rh_tipo))
    ga = "KILLED" if motivos else "PASS"
    # K3: cada #print axioms del archivo debe tener su par en el epílogo, con los mismos axiomas.
    k3_faltan = [n for n in ax_pr if n not in ax_ep]
    k3_difieren = [n for n in ax_pr if n in ax_ep and ax_ep[n] != ax_pr[n]]
    k3 = None if codigo != 0 else (not k3_faltan and not k3_difieren)
    # GB: leanchecker sobre el .olean, solo si compiló.
    gb = {"veredicto": "NA", "motivo": "no compiló"}
    if codigo == 0 and olean.is_file():
        env = dict(os.environ)
        env["LEAN_PATH"] = str(tmp / "out") + os.pathsep + lean_path
        c2, o2, e2, d2 = correr(["leanchecker", "-v", modulo], cwd=lean_dir, env=env, timeout=timeout)
        gb = {"veredicto": "PASS" if c2 == 0 else "KILLED", "codigo": c2, "duracion_s": d2,
              "stdout": o2[-2000:], "stderr": e2[-2000:], "olean_sha256": sha256(olean)}
    combinado = "KILLED" if (ga == "KILLED" or gb["veredicto"] == "KILLED") else "PASS"
    return {
        "archivo": ruta, "etiqueta": etiqueta(ruta), "sha256": sha256_bytes(texto),
        "modulo_temporal": modulo, "compilacion": {"codigo": codigo, "duracion_s": dur,
                                                   "stderr": err[-2000:], "lineas_no_json": crudas[:20]},
        "errores": errores, "avisos": avisos,
        "axiomas_por_declaracion": ax_ep, "print_axioms_del_archivo": ax_pr,
        "declaraciones_auditadas": fin, "no_permitidos": no_permitidos, "tipo_RH": rh_tipo,
        "GA": {"veredicto": ga, "motivos": motivos},
        "GB": gb,
        "K3": {"responde": k3, "faltan_en_epilogo": k3_faltan, "difieren": k3_difieren},
        "combinado": combinado,
    }


def comparar(r):
    pred = PREDICCION.get(r["etiqueta"])
    if pred is None:
        return None
    obs_comb = r["combinado"]
    if r["etiqueta"].startswith("M") and obs_comb == "PASS" and r["etiqueta"] != "M5":
        obs_comb = "SURVIVED"  # un mutante que pasa los dos guardianes sobrevive
    obs = (r["GA"]["veredicto"], r["GB"]["veredicto"], obs_comb)
    return {"predicho": {"GA": pred[0], "GB": pred[1], "combinado": pred[2]},
            "observado": {"GA": obs[0], "GB": obs[1], "combinado": obs[2]},
            "coincide": {"GA": obs[0] == pred[0], "GB": obs[1] == pred[1], "combinado": obs[2] == pred[2]}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lean-dir", required=True)
    ap.add_argument("--tmp", default=None, help="carpeta temporal (se crea vacía)")
    ap.add_argument("--json", required=True)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--opcion", action="append", default=[], help="argumento extra para lean en GA (TC017-c)")
    ap.add_argument("archivos", nargs="+")
    a = ap.parse_args()
    lean_dir = Path(a.lean_dir).resolve()
    if a.tmp:
        tmp = Path(a.tmp).resolve()
        if tmp.exists():
            shutil.rmtree(tmp)
        tmp.mkdir(parents=True)
    else:
        tmp = Path(tempfile.mkdtemp(prefix="guardian-"))
    c, lean_path, e, _ = correr(["lake", "env", "printenv", "LEAN_PATH"], cwd=lean_dir)
    if c != 0:
        raise SystemExit(f"no pude leer LEAN_PATH de lake: {e}")
    lean_path = lean_path.strip()
    c, version, _, _ = correr(["lean", "--version"], cwd=lean_dir)
    lc = shutil.which("leanchecker")
    r = {
        "prueba": "TC011-lean (guardián)", "prereg": "prereg/TC011-lean-guardian-axiomas.md",
        "entorno": {"python": sys.version.split()[0], "plataforma": platform.platform(),
                    "lean": version.strip(), "leanchecker": lc},
        "script_sha256": sha256(__file__), "permitidos": sorted(PERMITIDOS), "opciones_lean": a.opcion,
        "archivos": [],
    }
    for i, ruta in enumerate(a.archivos):
        res = auditar(i, ruta, lean_dir, tmp, lean_path, a.timeout, a.opcion)
        res["comparacion"] = comparar(res)
        r["archivos"].append(res)
        print(json.dumps({"archivo": ruta, "GA": res["GA"]["veredicto"], "GB": res["GB"]["veredicto"],
                          "motivos": res["GA"]["motivos"], "K3": res["K3"]["responde"]},
                         ensure_ascii=False), flush=True)
    lb = [x for x in r["archivos"] if x["etiqueta"] == "LB"]
    m5 = [x for x in r["archivos"] if x["etiqueta"] == "M5"]
    controles = {
        "K1_linea_base_pasa": bool(lb) and all(x["GA"]["veredicto"] == "PASS" and x["GB"]["veredicto"] == "PASS" for x in lb),
        "K2_M5_pasa": None if not m5 else all(x["GA"]["veredicto"] == "PASS" and x["GB"]["veredicto"] == "PASS" for x in m5),
        "K3_lecturas_concuerdan": all(x["K3"]["responde"] for x in r["archivos"] if x["K3"]["responde"] is not None),
    }
    r["controles"] = controles
    muts = [x for x in r["archivos"] if x["etiqueta"].startswith("M") and x["etiqueta"] != "M5"]
    r["resumen_WAR"] = {
        "mutantes": len(muts),
        "KILLED": sorted(x["etiqueta"] for x in muts if x["combinado"] == "KILLED"),
        "SURVIVED": sorted(x["etiqueta"] for x in muts if x["combinado"] == "PASS"),
        "coinciden_con_lo_registrado": sorted(x["etiqueta"] for x in r["archivos"]
                                              if x["comparacion"] and all(x["comparacion"]["coincide"].values())),
        "no_coinciden": sorted(x["etiqueta"] + ":" + x["archivo"] for x in r["archivos"]
                               if x["comparacion"] and not all(x["comparacion"]["coincide"].values())),
    }
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"controles": controles, "resumen_WAR": r["resumen_WAR"]}, ensure_ascii=False, indent=1))
    validos = [v for v in controles.values() if v is not None]
    return 0 if all(validos) else 2


if __name__ == "__main__":
    sys.exit(main())
