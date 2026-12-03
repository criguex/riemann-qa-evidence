"""TC024 · Arma evidence/TC024/video/candados.html desde video_plantilla.html con los datos medidos.

Uso:  python3 -I experiments/TC024/video.py evidence/TC024 evidence/TC024-b/h3.json
(H1 y H2 de TC024; H3 de TC024-b, porque el H3 de TC024 se cayó; ajustes.json de TC024, igual al de TC024-b y TC024-c.)
Cada campo de DATOS lleva en un comentario el archivo de evidence/TC024/ del que sale. No hay cifras escritas a mano.
"""
import json
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
NOMBRES = {"tentativa": "División por tentativa", "rho": "Pollard ρ", "flint": "FLINT (criba cuadrática)"}
ATAQUES = {"A-fermat": "Fermat", "A-pm1": "Pollard p − 1", "A-tentativa": "tentativa", "A-rho": "Pollard ρ", "A-flint": "FLINT"}
DESC = {"CONTROL": "bien hecho: p y q de 1024 bits al azar", "M1": "p = q", "M2": "|p − q| ≈ 2^500",
        "M3": "p − 1 liso", "M4": "un primo de 20 bits escondido"}


def coma(x):
    return str(x).replace(".", ",")


def tiempo(s):
    if s < 1e-3:
        return coma(f"{s * 1e6:.3g}") + " µs"
    if s < 1:
        return coma(f"{s * 1e3:.3g}") + " ms"
    return coma(f"{s:.3g}") + " s"


def leer_tsv(ruta):
    l = ruta.read_text().splitlines()
    cab = l[0].split("\t")
    return [dict(zip(cab, x.split("\t"))) for x in l[1:] if x.strip()]


def main():
    d = Path(sys.argv[1])
    h1 = json.loads((d / "h1.json").read_text())
    ruta_h3 = Path(sys.argv[2])
    h3 = json.loads(ruta_h3.read_text())
    med = leer_tsv(d / "medianas.tsv")
    aj = json.loads((d / "ajustes.json").read_text())
    fila = lambda impl, k: next(r for r in h1["filas"] if r["impl"] == impl and r["k_bits"] == k)
    ctrl = next(c for c in h3 if c["id"] == "CONTROL")
    series = {}
    for m in ("tentativa", "rho", "flint"):
        meta = json.loads((d / f"h2_{m}.json").read_text())
        filas = [f for f in med if f["metodo"] == m]
        pts = [[int(f["n_bits"]), float(f["mediana_s"])] for f in filas if f["terminaron"] == f["intentos"] and f["mediana_s"]]
        ult = aj["metodos"][m]["ultimo_tamano_completo"]
        tope = [int(f["n_bits"]) for f in filas if "tope" in f["estados"]]
        series[m] = {"puntos": pts, "ultimo_completo": ult, "tope_s": meta["tope_s"], "bits_tope": tope[0] if tope else None}
    bits_max = max(s["bits_tope"] or s["ultimo_completo"] for s in series.values())
    final = ("Último tamaño que terminó cada método: " + ", ".join(f"{NOMBRES[m].split(' (')[0]} {series[m]['ultimo_completo']} bits" for m in series)
             + ". Un candado RSA-2048 tiene 2048.")
    cand = []
    for c in h3:
        abiertos = sorted((a for a in c["ataques"] if a["abrio"]), key=lambda a: a["t_s"])
        if abiertos:
            txt = "<br>".join(f"Abierto por {ATAQUES[a['ataque']]} en <b>{tiempo(a['t_s'])}</b>" for a in abiertos)
        else:
            txt = "Ningún ataque lo abrió:<br>" + ", ".join(f"{ATAQUES[a['ataque']]} ({'tope' if a['estado'] == 'tope' else 'sin factor' if a['estado'] == 'terminó' else a['estado']}, {tiempo(a['t_s'])})" for a in c["ataques"])
        cand.append({"id": c["id"], "desc": DESC[c["id"]], "abrio": bool(abiertos), "texto": txt})
    met = []
    for m in ("tentativa", "rho", "flint"):
        met.append({"nombre": NOMBRES[m], "log10_anios": round(aj["metodos"][m]["extrapolacion_log10_anios"]["2048"]),
                    "log10_veces_universo": aj["metodos"][m]["log10_veces_edad_universo"]["2048"]})
    minimo = min(met, key=lambda x: x["log10_veces_universo"])
    if minimo["log10_veces_universo"] > 0:
        tu = (f"Extrapolado a 2048 bits en un núcleo de guerra, los tres métodos medidos pasan la edad del universo (1,38·10<sup>10</sup> años); "
              f"el más rápido, {minimo['nombre']}, por un factor de ≈ 10<sup>{minimo['log10_veces_universo']:.0f}</sup>. Supuesto: la curva medida sigue igual.")
    else:
        tu = (f"Extrapolado a 2048 bits en un núcleo de guerra, {minimo['nombre']} NO llega a la edad del universo (1,38·10<sup>10</sup> años). "
              f"Supuesto: la curva medida sigue igual.")
    g = aj["referencia_gnfs"]["anios_nucleo"]["2048"]
    e = math.floor(math.log10(g))
    g_txt = f"{coma(f'{g / 10 ** e:.1f}')}·10<sup>{e}</sup>"
    m6 = g / 1e6
    e6 = math.floor(math.log10(m6))
    tg = (f"Referencia, no medida: el mejor algoritmo conocido (GNFS), escalado desde el récord RSA-250 (829 bits, 2700 años-núcleo), "
          f"da ≈ {g_txt} años-núcleo para 2048 bits; con un millón de núcleos, ≈ {coma(f'{m6 / 10 ** e6:.1f}')}·10<sup>{e6}</sup> años.")
    datos = [
        "{",
        f"  ejemplo: {json.dumps({'p': ctrl['p'], 'q': ctrl['q'], 'n': ctrl['n']})}, // evidence/TC024-b/h3.json, candado CONTROL",
        f"  h1: {json.dumps({'int_1024_s': fila('int de Python', 1024)['mediana_s'], 'gmpy2_1024_s': fila('gmpy2.mpz', 1024)['mediana_s'], 'max_s': max(r['mediana_s'] for r in h1['filas'])})}, // evidence/TC024/h1.json (medianas)",
        f"  h2: {json.dumps({'bits_max': bits_max, 'series': series, 'texto_final': final}, ensure_ascii=False)}, // evidence/TC024/medianas.tsv, h2_<método>.json y ajustes.json",
        f"  h3: {json.dumps(cand, ensure_ascii=False)}, // evidence/TC024-b/h3.json (tiempos medidos de cada ataque)",
        f"  ext: {json.dumps({'metodos': met, 'texto_universo': tu, 'texto_gnfs': tg}, ensure_ascii=False)} // evidence/TC024/ajustes.json: EXTRAPOLACIÓN y referencia GNFS, no medido",
        "}",
    ]
    html = (AQUI / "video_plantilla.html").read_text(encoding="utf-8").replace("/*DATOS*/null", "\n".join(datos))
    out = d / "video" / "candados.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
