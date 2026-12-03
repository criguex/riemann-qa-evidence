"""TC024-b · H3 otra vez, con el error de TC024 corregido. Registro: prereg/TC024-b-repeticion-h3-y-h4.md

En TC024, h3() de tc024.py hacía «factor, extra = r["res"]», pero el ataque ρ devuelve tres valores
(factor, pasos, reinicios): la corrida se cayó en M4 · A-rho con ValueError. tc024.py no se toca (ya tiene recibo);
esta copia de h3() solo cambia esa línea (toma los dos primeros valores y guarda los reinicios aparte).
Mismos candados (mismas semillas), mismos ataques y topes.

Uso:  python3 -u h3_b.py <salida>
"""
import json
import os
import sys

from tc024 import H3_AS, H3_ATAQUES, candados, es_primo_indep, g1, intentar, verificar


def h3_b(salida, base="TC024"):
    filas = []
    for cid, desc, p, q, n, datos in candados(base):
        info = {"id": cid, "descripcion": desc, "n_bits": n.bit_length(), "p_bits": p.bit_length(), "q_bits": q.bit_length(),
                "p_primo": es_primo_indep(p), "q_primo": es_primo_indep(q), "producto": p * q == n,
                "G1_pasa": g1(p, q, n.bit_length()), "n": str(n), "p": str(p), "q": str(q), **datos, "ataques": []}
        print(f"H3 {cid}: {desc}; n de {info['n_bits']} bits; G1 {'pasa' if info['G1_pasa'] else 'RECHAZA'}", flush=True)
        for ataque, tope in H3_ATAQUES:
            r = intentar(ataque, n, tope, H3_AS)
            factor = extra = reinicios = None
            if r["estado"] == "terminó":
                factor, extra = r["res"][0], r["res"][1]          # <- la corrección
                reinicios = r["res"][2] if len(r["res"]) > 2 else None
            v = verificar(n, factor)
            abrio = bool(v["ok"])
            info["ataques"].append({"ataque": ataque, "tope_s": tope, "estado": r["estado"], "t_s": r["t_s"],
                                    "cpu_s": r.get("cpu_s"), "abrio": abrio, "factor": str(factor) if factor else None,
                                    "extra": extra, "reinicios": reinicios, "verificacion": v, "error": r.get("error"),
                                    "codigo_hijo": r.get("codigo_hijo"), "rss_max_kb": r.get("rss_max_kb")})
            print(f"H3 {cid:7s} {ataque:12s} {r['estado']:7s} {r['t_s']:10.4f} s  abrió={'SÍ' if abrio else 'no'}  extra={extra}  {r.get('error') or ''}", flush=True)
        filas.append(info)
        json.dump(filas, open(os.path.join(salida, "h3.json"), "w"), ensure_ascii=False, indent=1)
    print("H3: fin", flush=True)


if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    h3_b(sys.argv[1])
