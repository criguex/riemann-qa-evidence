"""TC022a: control del comparador.

Uso:  python3 -I control.py <copia A> <carpeta para la copia K> --json <salida.json>

K0: compara A contra sí misma: tiene que dar 0 distintos, 0 solo en A y 0 solo en B.
K1: clona A en K con `cp -cR` (copia APFS, sin gastar disco), cambia UN byte de UN .olean de K (XOR 0x01 en la mitad
    del archivo) y borra UN .ilean de K. La comparación A↔K tiene que marcar exactamente ese .olean como distinto
    (con 1 byte distinto, en esa posición) y ese .ilean como «solo en A», y nada más.
Sale con 0 si K0 y K1 dan lo esperado, con 1 si no. Borra K al final.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OLEAN = "mathlib/lib/lean/Mathlib/NumberTheory/LSeries/RiemannZeta.olean"
ILEAN = "mathlib/lib/lean/Mathlib/NumberTheory/LSeries/HurwitzZeta.ilean"


def ruta(copia, clave):
    paquete, rel = clave.split("/", 1)
    base = Path(copia) / ".lake" / ("build" if paquete == "_proyecto" else f"packages/{paquete}/.lake/build")
    return base / rel


def comparar(a, b, salida):
    r = subprocess.run([sys.executable, "-I", str(AQUI / "comparar.py"), str(a), str(b), "--json", str(salida)],
                       capture_output=True, text=True)
    print(r.stdout[-3000:], r.stderr[-2000:])
    return json.loads(Path(salida).read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("k")
    ap.add_argument("--json", required=True)
    x = ap.parse_args()
    a, k = Path(x.a), Path(x.k)
    salida = Path(x.json)
    print("=== K0: A contra A")
    r0 = comparar(a, a, salida.with_name("control_K0.json"))
    k0 = r0["n_distintos"] == 0 and r0["n_solo_a"] == 0 and r0["n_solo_b"] == 0
    print("K0", "PASS" if k0 else "FAIL")
    print("=== K1: A contra K (un byte cambiado en un .olean y un .ilean borrado)")
    if k.exists():
        shutil.rmtree(k)
    k.mkdir(parents=True)
    subprocess.run(["cp", "-cR", str(a / ".lake"), str(k / ".lake")], check=True)
    sha_a_antes = subprocess.run(["shasum", "-a", "256", str(ruta(a, OLEAN))], capture_output=True, text=True).stdout.split()[0]
    fo = ruta(k, OLEAN)
    datos = bytearray(fo.read_bytes())
    pos = len(datos) // 2
    antes = datos[pos]
    datos[pos] ^= 0x01
    fo.unlink()  # el archivo de K es un clon: se reescribe para no tocar el de A
    fo.write_bytes(bytes(datos))
    ruta(k, ILEAN).unlink()
    print(f"cambiado {OLEAN} en la posición {pos}: {antes:#04x} → {datos[pos]:#04x}; borrado {ILEAN}")
    r1 = comparar(a, k, salida.with_name("control_K1.json"))
    det = r1["detalle_oleans_distintos"].get(OLEAN, {})
    k1 = (r1["distintos"] == [OLEAN] and r1["solo_a"] == [ILEAN] and r1["n_solo_b"] == 0
          and det.get("bytes_distintos") == 1 and det.get("primer_byte_distinto") == pos)
    print("K1", "PASS" if k1 else "FAIL")
    # El .olean de A no se tocó
    sha_a_despues = subprocess.run(["shasum", "-a", "256", str(ruta(a, OLEAN))], capture_output=True, text=True).stdout.split()[0]
    intacta = sha_a_antes == sha_a_despues and ruta(a, ILEAN).is_file()
    print("A intacta:", intacta, sha_a_antes)
    shutil.rmtree(k)
    res = {"K0": {"ok": k0, "n_distintos": r0["n_distintos"], "n_solo_a": r0["n_solo_a"], "n_solo_b": r0["n_solo_b"]},
           "K1": {"ok": k1, "olean_cambiado": OLEAN, "posicion": pos, "ilean_borrado": ILEAN,
                  "distintos": r1["distintos"], "solo_a": r1["solo_a"], "solo_b": r1["solo_b"], "detalle": det},
           "A_intacta_despues": intacta, "sha256_olean_A": sha_a_antes}
    salida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if (k0 and k1 and intacta) else 1


if __name__ == "__main__":
    sys.exit(main())
