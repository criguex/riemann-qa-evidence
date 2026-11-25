"""TC018, controles C0 (hashes) y C3 (manifiesto). Registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md.

Uso:  python3 -I experiments/TC018/verificar_entradas.py --json <salida.json>
C0: los 5 archivos de entradas-alpoge/ tienen el SHA-256 del manifiesto de tamnd (54f24d40), y
    lean-alpoge/Statements.lean y lean-alpoge/lean-toolchain son copias byte a byte.
C3: las versiones resueltas en lean-alpoge/lake-manifest.json son las del manifiesto de Alpöge.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ENT = RAIZ / "experiments" / "TC018" / "entradas-alpoge"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    tamnd = {}
    for linea in (ENT / "tamnd-54f24d40-files.sha256").read_text().splitlines():
        h, ruta = linea.split()
        tamnd[Path(ruta).name] = h
    c0 = {n: {"sha256": sha(ENT / n), "tamnd": tamnd.get(n), "igual": sha(ENT / n) == tamnd.get(n)} for n in sorted(tamnd)}
    copias = {
        "lean-alpoge/Statements.lean": sha(RAIZ / "lean-alpoge/Statements.lean") == sha(ENT / "Statements.lean"),
        "lean-alpoge/lean-toolchain": sha(RAIZ / "lean-alpoge/lean-toolchain") == sha(ENT / "lean-toolchain"),
    }
    nuestro = json.loads((RAIZ / "lean-alpoge/lake-manifest.json").read_text())
    alpoge = json.loads((ENT / "lake-manifest.json").read_text())
    rn = {p["name"]: p["rev"] for p in nuestro["packages"]}
    ra = {p["name"]: p["rev"] for p in alpoge["packages"]}
    c3 = {n: {"alpoge": ra.get(n), "nuestro": rn.get(n), "igual": ra.get(n) == rn.get(n)} for n in sorted(set(rn) | set(ra))}
    res = {"C0_hashes": c0, "C0_copias_byte_a_byte": copias,
           "C0_veredicto": "PASS" if all(v["igual"] for v in c0.values()) and all(copias.values()) else "FAIL",
           "C3_paquetes": c3, "C3_n": len(c3),
           "C3_veredicto": "PASS" if len(c3) == 9 and all(v["igual"] for v in c3.values()) else "FAIL"}
    Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for n, v in c0.items():
        print(f"C0 {n}: {v['sha256'][:16]}… tamnd {str(v['tamnd'])[:16]}… {'igual' if v['igual'] else 'DISTINTO'}")
    for n, v in copias.items():
        print(f"C0 copia {n}: {'byte a byte' if v else 'DISTINTA'}")
    for n, v in c3.items():
        print(f"C3 {n}: {str(v['nuestro'])[:12]} vs Alpöge {str(v['alpoge'])[:12]} {'igual' if v['igual'] else 'DISTINTO'}")
    print("C0:", res["C0_veredicto"], "· C3:", res["C3_veredicto"])
    return 0 if res["C0_veredicto"] == res["C3_veredicto"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
