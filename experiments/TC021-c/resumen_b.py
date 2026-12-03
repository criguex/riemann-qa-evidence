"""TC021-c y TC019-c: veredictos de con-leche. Registro previo: prereg/TC021-c2-con-leche-un-proceso.md (copia de resumen.py: lee x2_cinco en vez de x_main)
Uso:  python3 -I experiments/TC021-c/resumen_b.py <carpeta de evidencia>
Código de con-leche: 0 aceptado, 1 rechazado, 2 declinado, 3 error; 75 frenado (freno_b.py)."""
import json
import sys
from pathlib import Path

PRED = {"c0_statements": 0, "k0_base": 0, "k0_mut": 1, "k1_bueno": 0, "k1_trampa": 1, "x2_cinco": 0, "cmp_desafio": 0, "cm1_mutante": 1}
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
         "K0_responde": cod.get("k0_base") == 0 and cod.get("k0_mut") == 1,
         "K1_responde": cod.get("k1_bueno") == 0 and cod.get("k1_trampa") == 1,
         "limpieza": cod.get("limpiar")}
    r["corrida_valida"] = r["K1_responde"] and cod.get("limpiar") == 0
    (out / "TC021-c2.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["corrida_valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
