"""TC005 · aplica un mutante al certificado y lo pasa por el validador (proceso aparte). Escribe el reporte."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PREDICCION = {
    "ninguno": [], "M1": ["V3", "V4", "V5"], "M1b": ["V3"], "M2": ["V4"], "M3": ["V6"], "M3b": ["V6"],
    "M4": ["V5", "V6"], "M5": ["V5"], "M6": ["V5"], "M7": ["V1"],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutante", required=True, choices=list(PREDICCION))
    ap.add_argument("--certificado", required=True)
    ap.add_argument("--K", type=int, default=1000)
    ap.add_argument("--dir-mutados", required=True)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    aqui = Path(__file__).parent
    Path(a.dir_mutados).mkdir(parents=True, exist_ok=True)
    mut = Path(a.dir_mutados) / f"{a.mutante}.json"
    if a.mutante == "ninguno":
        mut.write_bytes(Path(a.certificado).read_bytes())
    else:
        subprocess.run([sys.executable, "-I", str(aqui / "mutar.py"), a.certificado, a.mutante, str(mut)], check=True)
    rep_ruta = Path(a.salida)
    r = subprocess.run([sys.executable, "-I", str(aqui / "validar.py"), str(mut), "--K", str(a.K), "--salida", str(rep_ruta)], capture_output=True, text=True)
    rep = json.loads(rep_ruta.read_text())
    rep.update({"mutante": a.mutante, "mutado_sha256": hashlib.sha256(mut.read_bytes()).hexdigest(), "codigo_validador": r.returncode,
                "prediccion_fallan": PREDICCION[a.mutante], "coincide_con_prediccion": rep["fallan"] == PREDICCION[a.mutante],
                "veredicto": ("SURVIVED" if not rep["fallan"] else "KILLED") if a.mutante != "ninguno" else ("PASS" if not rep["fallan"] else "FALLA")})
    rep_ruta.write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: rep[k] for k in ("mutante", "veredicto", "fallan", "prediccion_fallan", "coincide_con_prediccion")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
