"""TC021-c3 (TC019-c): veredictos de con-leche. Registro previo: prereg/TC021-c3-con-leche-comparar.md (copia de resumen_b.py: solo K1, CMP y CM1)
Uso:  python3 -I experiments/TC021-c/resumen_c.py <carpeta de evidencia>
Código de con-leche: 0 aceptado, 1 rechazado, 2 declinado, 3 error; 75 frenado (freno_c.py)."""
import json
import sys
from pathlib import Path

PRED = {"k1_bueno": 0, "k1_trampa": 1, "cmp_desafio": 0, "cm1_mutante": 1}
NOMBRE = {0: "ACEPTA", 1: "RECHAZA", 2: "DECLINA", 3: "ERROR", 75: "FRENADO"}


def main():
    out = Path(sys.argv[1])
    cod = {l.split()[0]: int(l.split()[1]) for l in (out / "codigos.txt").read_text().splitlines() if l.strip()}
    filas = {}
    for paso, esperado in PRED.items():
        c = cod.get(paso)
        filas[paso] = {"codigo": c, "veredicto": NOMBRE.get(c, f"código {c}") if c is not None else None,
                       "prediccion": NOMBRE[esperado], "coincide": c == esperado}
    r = {"pasos": filas, "coinciden": sum(f["coincide"] for f in filas.values()), "total": len(filas),
         "K1_responde": cod.get("k1_bueno") == 0 and cod.get("k1_trampa") == 1,
         "limpieza": cod.get("limpiar")}
    r["corrida_valida"] = r["K1_responde"] and cod.get("limpiar") == 0
    (out / "TC021-c3.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["corrida_valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
