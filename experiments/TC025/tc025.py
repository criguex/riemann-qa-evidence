"""TC025 · Un guardián que ve los candados débiles. Registro previo: prereg/TC025-guardian-de-candados.md

«G3 de candados» (no confundir con G1 y G2 de verificar.py) revisa una clave RSA generada por nosotros, dados p, q, e y nlen:
  G3a  tamaño de p y de q: √2·2^(nlen/2 − 1) ≤ x ≤ 2^(nlen/2) − 1          (FIPS 186-5, A.1.1 2(b) y 2(c); A.1.3 pasos 4.4 y 5.4)
  G3b  p − 1 y q − 1 no son B-lisos (cada uno tiene un factor primo > B), B = 2^20     (MÁS ALLÁ DE FIPS: A.1.3 no lo pide)
  G3c  |p − q| > 2^(nlen/2 − 100)                                           (A.1.1 2(d); A.1.3 paso 5.5; lo mismo que G1 de TC009)
  G3d  mcd(p − 1, e) = 1 y mcd(q − 1, e) = 1                                (A.1.1 2(a); A.1.3 pasos 4.5 y 5.6)
G3 acepta la clave solo si pasan las cuatro.

Solo claves generadas aquí con semilla fija (SHAKE-256 en contador, el Flujo de TC024). Ninguna llave real de nadie.

Uso:  python3 -u tc025.py <salida> [--base TC025] [--base-candados TC024] [--h3 evidence/TC024-b/h3.json]
                                   [--n 5000] [--n-pollard 1000] [--n-ingenuo 500]
Escribe en <salida>: g3.json (candados y trampas), buenas.tsv (una fila por clave buena), costos.json, veredictos.json.
"""
import argparse
import hashlib
import json
import math
import os
import statistics
import sys
import time

sys.dont_write_bytecode = True  # no dejar __pycache__ en experiments/TC024
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "TC024"))

import flint  # noqa: E402
import gmpy2  # noqa: E402
from gmpy2 import mpz  # noqa: E402

import tc024  # noqa: E402  (no se edita: tiene recibo)
from tc024 import Flujo, _criba, a_pm1, es_primo_indep, g1, intentar, verificar  # noqa: E402

NLEN = 2048
E_STD = 65537
B = 1 << 20            # cota de G3b, fijada en el registro previo
B_ATAQUE_FUERTE = 1 << 21
TOPE_ATAQUE_S = 120
AS_ATAQUE = 1024 * tc024.MB

# ataques sobre n (corren en un hijo con tope, con el arnés de TC024)
tc024.METODOS["A-pm1-B20"] = lambda n: a_pm1(n, B)
tc024.METODOS["A-pm1-B21"] = lambda n: a_pm1(n, B_ATAQUE_FUERTE)


# ---------------------------------------------------------------- precálculo de G3b
PRIMOS_B = _criba(B)                       # 82 025 primos ≤ 2^20


def _producto(xs):
    xs = [mpz(x) for x in xs]
    while len(xs) > 1:
        xs = [xs[i] * xs[i + 1] if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0]


PRIMORIAL_B = _producto(PRIMOS_B)          # ∏ primos ≤ B


def _exponente_pollard(cota):
    pe = []
    for r in _criba(cota):
        x = r
        while x * r <= cota:
            x *= r
        pe.append(x)
    return _producto(pe)


EXP_POLLARD_B = _exponente_pollard(B)      # ∏ r^⌊log_r B⌋, el mismo M de a_pm1 de TC024


# ---------------------------------------------------------------- G3 de candados
def g3a_uno(x, nlen):
    """√2·2^(k−1) ≤ x ≤ 2^k − 1 con k = nlen/2, en enteros exactos: x ≥ 0 y x² ≥ 2^(2k−1)."""
    k = nlen // 2
    return x > 0 and x * x >= (1 << (2 * k - 1)) and x <= (1 << k) - 1


def cofactor_no_liso(m):
    """Le quita a m todos sus factores primos ≤ B (mcd repetido con ∏ primos ≤ B). Devuelve lo que queda."""
    c = mpz(m)
    while True:
        g = gmpy2.gcd(c, PRIMORIAL_B % c) if c > 1 else mpz(1)
        if g == 1:
            return c
        c //= g


def g3b_uno(x):
    """Pasa si x − 1 tiene algún factor primo > B, es decir, si x − 1 no es B-liso."""
    c = cofactor_no_liso(x - 1)
    return c != 1, int(c).bit_length(), math.log2(x - 1) - math.log2(int(c)) if x > 2 else 0.0


def g3c(p, q, nlen):
    return abs(p - q) > (1 << (nlen // 2 - 100))


def g3d_uno(x, e):
    return math.gcd(x - 1, e) == 1


def g3(p, q, e, nlen):
    """El guardián entero. Devuelve el veredicto y el detalle de cada sub-chequeo."""
    a_p, a_q = g3a_uno(p, nlen), g3a_uno(q, nlen)
    (b_p, cof_p, lisa_p), (b_q, cof_q, lisa_q) = g3b_uno(p), g3b_uno(q)
    c = g3c(p, q, nlen)
    d_p, d_q = g3d_uno(p, e), g3d_uno(q, e)
    sub = {"G3a_p": a_p, "G3a_q": a_q, "G3b_p": b_p, "G3b_q": b_q, "G3c": c, "G3d_p": d_p, "G3d_q": d_q}
    return {"acepta": all(sub.values()), **sub, "cofactor_bits_p": cof_p, "cofactor_bits_q": cof_q,
            "parte_lisa_bits_p": lisa_p, "parte_lisa_bits_q": lisa_q}


# ---------------------------------------------------------------- variantes y controles del guardián
def g3b_pollard_uno(x):
    """Variante G3b' (la condición de Pollard p − 1, etapa 1, base 2, la misma cota B): rechaza si 2^M ≡ 1 (mod x)."""
    return gmpy2.powmod(2, EXP_POLLARD_B, x) != 1


def cofactor_ingenuo(m):
    """Control C-G3b: lo mismo que cofactor_no_liso, dividiendo de a un primo."""
    c = mpz(m)
    for r in PRIMOS_B:
        while c % r == 0:
            c //= r
    return c


def mg_float_uno(x, nlen):
    """Mutante del guardián MG-float: la cota de G3a en coma flotante (math.sqrt(2) redondea hacia arriba)."""
    k = nlen // 2
    return x >= math.sqrt(2) * 2.0 ** (k - 1) and x <= (1 << k) - 1


def e_en_rango(e):
    """Informativo, no es parte de G3: A.1.1 1(b) y A.1.3 paso 2 piden e impar con 2^16 < e < 2^256."""
    return e % 2 == 1 and (1 << 16) < e < (1 << 256)


def d_existe(p, q, e):
    lam = (p - 1) * (q - 1) // math.gcd(p - 1, q - 1)
    try:
        pow(e, -1, lam)
        return True
    except ValueError:
        return False


# ---------------------------------------------------------------- generadores
def cota_raiz2(k):
    """⌈√2·2^(k−1)⌉ = isqrt(2^(2k−1)) + 1 (2^(2k−1) no es un cuadrado). Lo usa el generador; G3a compara x² por su lado."""
    return int(gmpy2.isqrt(mpz(1) << (2 * k - 1))) + 1


def primo_a13(f, nlen, e, otro=None, mcd_distinto=False):
    """Primo de FIPS 186-5 A.1.3 (pasos 4.2 a 4.7 para p; 5.2 a 5.8 para q, con otro = p), sin el paso 4.2.1 opcional.
    El flujo SHAKE-256 hace de DRBG (no es un DRBG aprobado) y la prueba es gmpy2.is_prime(·, 30), no la de B.3.
    mcd_distinto=True invierte el paso 4.5 (solo para la trampa T3: mcd(p − 1, e) ≠ 1). Devuelve (primo, i) o (None, i)."""
    k = nlen // 2
    cota = cota_raiz2(k)
    i = 0
    tope = (5 if otro is None else 10) * nlen
    while True:
        c = f.bits(k)                                    # 4.2 / 5.2
        if c % 2 == 0:                                   # 4.3 / 5.3
            c += 1
        if c < cota:                                     # 4.4 / 5.4
            continue
        if otro is not None and abs(otro - c) <= (1 << (k - 100)):   # 5.5
            continue
        ok_mcd = math.gcd(c - 1, e) == 1                 # 4.5 / 5.6
        if (not ok_mcd) if mcd_distinto else ok_mcd:
            if gmpy2.is_prime(c, 30):
                return int(c), i
        i += 1                                           # 4.6 / 5.7
        if i >= tope:                                    # 4.7 / 5.8
            return None, i


def primo_liso(f, k, e, extra=1, cota_chicos=1 << 16):
    """Primo p con √2·2^(k−1) ≤ p < 2^k y p − 1 = 2·extra·∏ primos impares distintos < cota_chicos (cada uno una vez).
    Con extra = 1, p − 1 es 2^16-liso (T0). Con extra = r primo, p − 1 es «casi liso» (T1)."""
    chicos = _criba(cota_chicos)[1:]
    lo_total, hi_total = cota_raiz2(k), (1 << k) - 1
    intentos = 0
    while True:
        intentos += 1
        usados, prod = set(), 2 * extra
        while prod * cota_chicos < lo_total:
            r = chicos[f.bits(16) % len(chicos)]
            if r not in usados and r != extra:
                usados.add(r)
                prod *= r
        lo = -(-(lo_total - 1) // prod)
        hi = (hi_total - 1) // prod
        cands = [s for s in chicos if lo <= s <= hi and s not in usados]
        cands.sort(key=lambda s: hashlib.sha256(f"{f.k}/{s}".encode()).digest())
        f.k += 1
        for s in cands:
            p = prod * s + 1
            if math.gcd(p - 1, e) == 1 and gmpy2.is_prime(p, 30):
                return int(p), {"intentos": intentos, "primos_en_p_menos_1": len(usados) + 2 + (extra > 1),
                                "mayor_primo_chico": max(usados | {s}), "extra": int(extra)}


def primo_frontera(k, e, abajo):
    """El mayor primo < ⌈√2·2^(k−1)⌉ (abajo=True) o el menor primo ≥ esa cota (abajo=False), con mcd(x − 1, e) = 1."""
    c = cota_raiz2(k)
    x = c - 1 if abajo else c
    if x % 2 == 0:
        x += -1 if abajo else 1
    while not (gmpy2.is_prime(x, 30) and math.gcd(x - 1, e) == 1):
        x += -2 if abajo else 2
    return int(x)


def primo_bajo_raiz2(f, k, e):
    """Primo de k bits al azar, pero menor que √2·2^(k−1) (T2b)."""
    cota = cota_raiz2(k)
    while True:
        c = f.bits(k) | (1 << (k - 1)) | 1
        if c < cota and math.gcd(c - 1, e) == 1 and gmpy2.is_prime(c, 30):
            return int(c)


def trampas(base):
    """Las trampas del registro previo: [(id, descripción, p, q, e, datos)]."""
    k = NLEN // 2
    out = []
    f = Flujo(f"{base}/T0/v1")
    p, d = primo_liso(f, k, E_STD)
    q, _ = primo_a13(f, NLEN, E_STD, otro=p)
    out.append(("T0", "p − 1 liso (2^16-liso) con p del tamaño correcto", p, q, E_STD, d))
    f = Flujo(f"{base}/T0q/v1")
    q, d = primo_liso(f, k, E_STD)
    p, _ = primo_a13(f, NLEN, E_STD, otro=q)
    out.append(("T0q", "q − 1 liso (2^16-liso) con q del tamaño correcto", p, q, E_STD, d))
    f = Flujo(f"{base}/T1/v1")
    r = int(gmpy2.next_prime((1 << 20) + f.bits(19)))
    p, d = primo_liso(f, k, E_STD, extra=r)
    q, _ = primo_a13(f, NLEN, E_STD, otro=p)
    out.append(("T1", "p − 1 casi liso: 2^16-liso salvo un primo r entre 2^20 y 2^21", p, q, E_STD,
                {**d, "r": r, "log2_r": math.log2(r)}))
    p = primo_frontera(k, E_STD, abajo=True)
    q, _ = primo_a13(Flujo(f"{base}/T2a/v1"), NLEN, E_STD, otro=p)
    out.append(("T2a", "p = el mayor primo menor que √2·2^1023", p, q, E_STD, {"cota_menos_p": cota_raiz2(k) - p}))
    f = Flujo(f"{base}/T2b/v1")
    p = primo_bajo_raiz2(f, k, E_STD)
    q, _ = primo_a13(f, NLEN, E_STD, otro=p)
    out.append(("T2b", "p de 1024 bits al azar, menor que √2·2^1023", p, q, E_STD, {"p_sobre_2_1023": p / 2.0 ** 1023}))
    p = primo_frontera(k, E_STD, abajo=False)
    q, _ = primo_a13(Flujo(f"{base}/T2c/v1"), NLEN, E_STD, otro=p)
    out.append(("T2c", "p = el menor primo mayor o igual que √2·2^1023 (control de frontera)", p, q, E_STD,
                {"p_menos_cota": p - cota_raiz2(k)}))
    f = Flujo(f"{base}/T3/v1")
    p, _ = primo_a13(f, NLEN, 3, mcd_distinto=True)
    q, _ = primo_a13(f, NLEN, 3, otro=p)
    out.append(("T3", "e = 3 con mcd(p − 1, 3) = 3", p, q, 3, {}))
    f = Flujo(f"{base}/T3c/v1")
    p, _ = primo_a13(f, NLEN, 3)
    q, _ = primo_a13(f, NLEN, 3, otro=p)
    out.append(("T3c", "e = 3 con mcd(p − 1, 3) = mcd(q − 1, 3) = 1 (control)", p, q, 3, {}))
    return out


# ---------------------------------------------------------------- predicciones (copiadas del registro previo)
R = False  # rechaza
P = True   # pasa
SUBS = ["G3a_p", "G3a_q", "G3b_p", "G3b_q", "G3c", "G3d_p", "G3d_q"]
PRED = {
    #          G3a_p G3a_q G3b_p G3b_q G3c  G3d_p G3d_q  G3     G1
    "CONTROL": (P, P, P, P, P, P, P, P, P),
    "M1":      (P, P, P, P, R, P, P, R, R),
    "M2":      (P, P, P, P, R, P, P, R, R),
    "M3":      (R, R, R, P, P, P, P, R, P),
    "M4":      (R, R, R, P, P, P, P, R, P),
    "T0":      (P, P, R, P, P, P, P, R, P),
    "T0q":     (P, P, P, R, P, P, P, R, P),
    "T1":      (P, P, P, P, P, P, P, P, P),
    "T2a":     (R, P, P, P, P, P, P, R, P),
    "T2b":     (R, P, P, P, P, P, P, R, P),
    "T2c":     (P, P, P, P, P, P, P, P, P),
    "T3":      (P, P, P, P, P, R, P, R, P),
    "T3c":     (P, P, P, P, P, P, P, P, P),
}
# Lo demás que se predice de cada clave: G3b' (Pollard mod p y q, B = 2^20), MG-float (p y q), e en rango, d existe,
# y los ataques sobre n: «abre» / «no» (con el intervalo de tiempo en s cuando abre).
PRED_EXTRA = {
    "CONTROL": {"G3bP": P, "MGf": P, "e_rango": P, "d": P},
    "M1": {"G3bP": P, "MGf": P, "e_rango": P, "d": P},
    "M2": {"G3bP": P, "MGf": P, "e_rango": P, "d": P},
    "M3": {"G3bP": R, "MGf": R, "e_rango": P, "d": P},
    "M4": {"G3bP": R, "MGf": R, "e_rango": P, "d": P},
    "T0": {"G3bP": R, "MGf": P, "e_rango": P, "d": P, "A-pm1-B20": ("abre", 0.1, 60)},
    "T0q": {"G3bP": R, "MGf": P, "e_rango": P, "d": P, "A-pm1-B20": ("abre", 0.1, 60)},
    "T1": {"G3bP": P, "MGf": P, "e_rango": P, "d": P, "A-pm1-B20": ("no",), "A-pm1-B21": ("abre", 0.1, 120)},
    "T2a": {"G3bP": P, "MGf": R, "e_rango": P, "d": P, "A-pm1-B20": ("no",)},
    "T2b": {"G3bP": P, "MGf": R, "e_rango": P, "d": P, "A-pm1-B20": ("no",)},
    "T2c": {"G3bP": P, "MGf": R, "e_rango": P, "d": P, "A-pm1-B20": ("no",)},
    "T3": {"G3bP": P, "MGf": P, "e_rango": R, "d": R, "A-pm1-B20": ("no",)},
    "T3c": {"G3bP": P, "MGf": P, "e_rango": R, "d": P, "A-pm1-B20": ("no",)},
}
ATAQUES_TRAMPA = {"T1": ["A-pm1-B20", "A-pm1-B21"]}   # al resto de las trampas, solo A-pm1-B20


def revisar(cid, desc, p, q, e, datos, nlen=NLEN):
    n = p * q
    t0 = time.perf_counter()
    r = g3(p, q, e, nlen)
    t_g3 = time.perf_counter() - t0
    t0 = time.perf_counter()
    bp = (g3b_pollard_uno(p), g3b_pollard_uno(q))
    t_pol = time.perf_counter() - t0
    t0 = time.perf_counter()
    ing = (cofactor_ingenuo(p - 1), cofactor_ingenuo(q - 1))
    t_ing = time.perf_counter() - t0
    info = {"id": cid, "descripcion": desc, "e": e, "nlen": nlen, "n_bits": n.bit_length(), "p_bits": p.bit_length(),
            "q_bits": q.bit_length(), "p_primo": es_primo_indep(p), "q_primo": es_primo_indep(q),
            "G3": r, "t_G3_s": t_g3, "G3bP_p": bp[0], "G3bP_q": bp[1], "G3bP": all(bp), "t_G3bP_s": t_pol,
            "C_G3b_ingenuo_coincide": [int(ing[0]) == int(cofactor_no_liso(p - 1)), int(ing[1]) == int(cofactor_no_liso(q - 1))],
            "t_ingenuo_s": t_ing,
            "MGf_p": mg_float_uno(p, nlen), "MGf_q": mg_float_uno(q, nlen), "MGf": mg_float_uno(p, nlen) and mg_float_uno(q, nlen),
            "e_rango": e_en_rango(e), "d": d_existe(p, q, e), "G1": g1(p, q, n.bit_length()),
            "C_G3c_igual_G1": g3c(p, q, nlen) == g1(p, q, nlen),
            "n": str(n), "p": str(p), "q": str(q), **datos, "ataques": []}
    for ataque in ATAQUES_TRAMPA.get(cid, ["A-pm1-B20"] if cid.startswith("T") else []):
        a = intentar(ataque, n, TOPE_ATAQUE_S, AS_ATAQUE)
        factor = a["res"][0] if a["estado"] == "terminó" else None
        v = verificar(n, factor)
        info["ataques"].append({"ataque": ataque, "estado": a["estado"], "t_s": a["t_s"], "cpu_s": a.get("cpu_s"),
                                "abrio": bool(v["ok"]), "factor": str(factor) if factor else None, "verificacion": v,
                                "error": a.get("error"), "rss_max_kb": a.get("rss_max_kb")})
    subs = " ".join(f"{s}={'pasa' if r[s] else 'RECHAZA'}" for s in SUBS)
    print(f"G3 {cid:7s} {'ACEPTA ' if r['acepta'] else 'RECHAZA'}  {subs}  cof_bits=({r['cofactor_bits_p']},{r['cofactor_bits_q']})  "
          f"G3bP={'pasa' if info['G3bP'] else 'RECHAZA'}  MGf={'pasa' if info['MGf'] else 'RECHAZA'}  e_rango={info['e_rango']}  "
          f"d={info['d']}  G1={'pasa' if info['G1'] else 'RECHAZA'}  t_G3={t_g3 * 1e3:.2f} ms  t_G3bP={t_pol:.2f} s", flush=True)
    for a in info["ataques"]:
        print(f"   ataque {a['ataque']:10s} {a['estado']:7s} {a['t_s']:9.3f} s  abrió={'SÍ' if a['abrio'] else 'no'}", flush=True)
    return info


def comparar(info):
    """Predicho contra observado para una clave. Devuelve [(qué, predicho, observado, coincide)]."""
    cid = info["id"]
    filas = []
    obs = [info["G3"][s] for s in SUBS] + [info["G3"]["acepta"], info["G1"]]
    for nombre, pr, ob in zip(SUBS + ["G3", "G1"], PRED[cid], obs):
        filas.append((nombre, pr, ob, pr == ob))
    for nombre, pr in PRED_EXTRA[cid].items():
        if nombre.startswith("A-"):
            a = next((x for x in info["ataques"] if x["ataque"] == nombre), None)
            if a is None:
                filas.append((nombre, pr[0], "no corrió", False))
                continue
            if pr[0] == "abre":
                ok = a["abrio"] and pr[1] <= a["t_s"] <= pr[2]
            else:
                ok = not a["abrio"]
            filas.append((nombre, f"{pr[0]}" + (f" en {pr[1]} a {pr[2]} s" if pr[0] == "abre" else ""),
                          f"{'abre' if a['abrio'] else 'no'} ({a['estado']}, {a['t_s']:.3f} s)", ok))
        else:
            filas.append((nombre, pr, info[nombre], pr == info[nombre]))
    return filas


# ---------------------------------------------------------------- estadística
def _binom_cdf(k, n, p):
    if p <= 0:
        return 1.0
    if p >= 1:
        return 1.0 if k >= n else 0.0
    s = 0.0
    for i in range(k + 1):
        s += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p))
    return min(1.0, s)


def clopper_pearson(k, n, alfa=0.05):
    """Intervalo exacto de Clopper–Pearson al 95 % para k éxitos en n, por bisección."""
    def bisecar(fun, objetivo, creciente):
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if (fun(mid) < objetivo) == creciente:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    # inferior: P(X ≥ k | p) = α/2 (crece con p); superior: P(X ≤ k | p) = α/2 (decrece con p)
    inf = 0.0 if k == 0 else bisecar(lambda p: 1 - _binom_cdf(k - 1, n, p), alfa / 2, True)
    sup = 1.0 if k == n else bisecar(lambda p: _binom_cdf(k, n, p), alfa / 2, False)
    return inf, sup


def cuantil(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


# ---------------------------------------------------------------- partes
def parte_candados(base_candados, ruta_h3):
    """M1 a M4 y el control de TC024, regenerados con la misma semilla y comparados con evidence/TC024-b/h3.json."""
    guardados = {c["id"]: c for c in json.load(open(ruta_h3))} if ruta_h3 and os.path.exists(ruta_h3) else {}
    filas, repro = [], []
    for cid, desc, p, q, n, datos in tc024.candados(base_candados):
        g = guardados.get(cid)
        igual = bool(g) and int(g["p"]) == p and int(g["q"]) == q and int(g["n"]) == n
        repro.append({"id": cid, "igual_a_h3_json": igual})
        print(f"C-REPRO {cid}: {'igual a ' + ruta_h3 if igual else 'DISTINTO de ' + str(ruta_h3)}", flush=True)
        filas.append(revisar(cid, desc, p, q, E_STD, datos))
    return filas, repro


def parte_buenas(salida, base, n_claves, n_pollard, n_ingenuo):
    ruta = os.path.join(salida, "buenas.tsv")
    cols = ["i", "t_gen_s", "p_ok_flint", "q_ok_flint", "G3", *SUBS, "cof_bits_p", "cof_bits_q", "lisa_bits_p", "lisa_bits_q", "t_G3_s",
            "G3bP", "t_G3bP_s", "C_G3b_ingenuo", "t_ingenuo_s", "MGf", "G1", "C_G3c_igual_G1", "log2_abs_p_menos_q", "p_hex", "q_hex"]
    filas = []
    with open(ruta, "w") as out:
        out.write("\t".join(cols) + "\n")
        for i in range(n_claves):
            f = Flujo(f"{base}/buena/{i}/v1")
            t0 = time.perf_counter()
            p, ip = primo_a13(f, NLEN, E_STD)
            q, iq = primo_a13(f, NLEN, E_STD, otro=p)
            t_gen = time.perf_counter() - t0
            if p is None or q is None:
                print(f"BUENA {i}: el generador devolvió FAILURE (i = {ip}, {iq})", flush=True)
                out.write(f"{i}\tFAILURE\n")
                continue
            pf = bool(flint.fmpz(p).is_probable_prime())
            qf = bool(flint.fmpz(q).is_probable_prime())
            t0 = time.perf_counter()
            r = g3(p, q, E_STD, NLEN)
            t_g3 = time.perf_counter() - t0
            gbp = t_pol = ""
            if i < n_pollard:
                t0 = time.perf_counter()
                gbp = g3b_pollard_uno(p) and g3b_pollard_uno(q)
                t_pol = time.perf_counter() - t0
            ing = t_ing = ""
            if i < n_ingenuo:
                t0 = time.perf_counter()
                ing = int(cofactor_ingenuo(p - 1)) == int(cofactor_no_liso(p - 1)) and int(cofactor_ingenuo(q - 1)) == int(cofactor_no_liso(q - 1))
                t_ing = time.perf_counter() - t0
            fila = {"i": i, "t_gen_s": t_gen, "p_ok_flint": pf, "q_ok_flint": qf, "G3": r["acepta"], **{s: r[s] for s in SUBS},
                    "cof_bits_p": r["cofactor_bits_p"], "cof_bits_q": r["cofactor_bits_q"],
                    "lisa_bits_p": round(r["parte_lisa_bits_p"], 3), "lisa_bits_q": round(r["parte_lisa_bits_q"], 3), "t_G3_s": t_g3, "G3bP": gbp,
                    "t_G3bP_s": t_pol, "C_G3b_ingenuo": ing, "t_ingenuo_s": t_ing,
                    "MGf": mg_float_uno(p, NLEN) and mg_float_uno(q, NLEN), "G1": g1(p, q, (p * q).bit_length()),
                    "C_G3c_igual_G1": g3c(p, q, NLEN) == g1(p, q, (p * q).bit_length()),
                    "log2_abs_p_menos_q": math.log2(abs(p - q)), "p_hex": format(p, "x"), "q_hex": format(q, "x")}
            filas.append(fila)
            out.write("\t".join(str(fila[c]) for c in cols) + "\n")
            out.flush()
            if i % 250 == 0 or not r["acepta"]:
                print(f"BUENA {i:4d}: G3 {'acepta' if r['acepta'] else 'RECHAZA'}  t_gen {t_gen:.3f} s  t_G3 {t_g3 * 1e3:.2f} ms"
                      + (f"  t_G3bP {t_pol:.2f} s" if t_pol != "" else ""), flush=True)
    return filas


def resumen_buenas(filas):
    n = len(filas)
    k_b = sum(1 for f in filas if not (f["G3b_p"] and f["G3b_q"]))
    k_g3 = sum(1 for f in filas if not f["G3"])
    pol = [f for f in filas if f["G3bP"] != ""]
    ing = [f for f in filas if f["C_G3b_ingenuo"] != ""]
    smooth_bits = [f["lisa_bits_p"] for f in filas] + [f["lisa_bits_q"] for f in filas]
    u = 1023 / 20
    return {
        "n_claves": n,
        "G3_rechaza": k_g3, "G3_rechaza_ic95": clopper_pearson(k_g3, n),
        "G3b_rechaza": k_b, "G3b_rechaza_ic95": clopper_pearson(k_b, n),
        "por_subchequeo_rechaza": {s: sum(1 for f in filas if not f[s]) for s in SUBS},
        "primos_flint_bpsw_fallan": sum(1 for f in filas if not (f["p_ok_flint"] and f["q_ok_flint"])),
        "G3bP_n": len(pol), "G3bP_rechaza": sum(1 for f in pol if not f["G3bP"]),
        "G3bP_coincide_con_G3b": sum(1 for f in pol if f["G3bP"] == (f["G3b_p"] and f["G3b_q"])),
        "C_G3b_ingenuo_n": len(ing), "C_G3b_ingenuo_coincide": sum(1 for f in ing if f["C_G3b_ingenuo"]),
        "MGf_rechaza": sum(1 for f in filas if not f["MGf"]),
        "C_G3c_igual_G1": sum(1 for f in filas if f["C_G3c_igual_G1"]),
        "G1_rechaza": sum(1 for f in filas if not f["G1"]),
        "min_log2_abs_p_menos_q": min(f["log2_abs_p_menos_q"] for f in filas),
        "parte_lisa_bits": {"mediana": statistics.median(smooth_bits), "max": max(smooth_bits)},
        "cota_teorica_por_primo": {"u": u, "uno_sobre_gamma_u_mas_1": math.exp(-math.lgamma(u + 1)),
                                   "nota": "ρ(u) ≤ 1/Γ(u + 1) (Dickman); heurística para p − 1 de un primo, no medida"},
        "costo_s": {
            "G3_por_clave": {"mediana": statistics.median(f["t_G3_s"] for f in filas), "p95": cuantil([f["t_G3_s"] for f in filas], 0.95),
                             "max": max(f["t_G3_s"] for f in filas)},
            "G3bP_por_clave": {"mediana": statistics.median(f["t_G3bP_s"] for f in pol), "max": max(f["t_G3bP_s"] for f in pol)} if pol else None,
            "ingenuo_por_clave": {"mediana": statistics.median(f["t_ingenuo_s"] for f in ing)} if ing else None,
            "generar_por_clave": {"mediana": statistics.median(f["t_gen_s"] for f in filas), "max": max(f["t_gen_s"] for f in filas)},
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("salida")
    ap.add_argument("--base", default="TC025")
    ap.add_argument("--base-candados", default="TC024")
    ap.add_argument("--h3", default="evidence/TC024-b/h3.json")
    ap.add_argument("--n", type=int, default=5000)
    ap.add_argument("--n-pollard", type=int, default=1000)
    ap.add_argument("--n-ingenuo", type=int, default=500)
    a = ap.parse_args()
    os.makedirs(a.salida, exist_ok=True)
    print(f"# python {sys.version.split()[0]}  python-flint {flint.__version__} (FLINT {flint.__FLINT_VERSION__})  gmpy2 {gmpy2.version()}  "
          f"base {a.base}  candados {a.base_candados}  N {a.n}  N_pollard {a.n_pollard}  B 2^{B.bit_length() - 1}", flush=True)
    print(f"# primos ≤ B: {len(PRIMOS_B)}; ∏ primos ≤ B: {PRIMORIAL_B.bit_length()} bits; exponente de Pollard: {EXP_POLLARD_B.bit_length()} bits", flush=True)
    t_ini = time.time()

    print("=== Candados de TC024", flush=True)
    candados, repro = parte_candados(a.base_candados, a.h3)
    print("=== Trampas", flush=True)
    tramp = [revisar(*t) for t in trampas(a.base)]
    claves = candados + tramp
    json.dump({"candados": candados, "trampas": tramp, "C_REPRO": repro}, open(os.path.join(a.salida, "g3.json"), "w"),
              ensure_ascii=False, indent=1)

    print(f"=== {a.n} claves buenas (A.1.3, e = 65537)", flush=True)
    buenas = parte_buenas(a.salida, a.base, a.n, a.n_pollard, a.n_ingenuo)
    res = resumen_buenas(buenas)
    json.dump(res, open(os.path.join(a.salida, "costos.json"), "w"), ensure_ascii=False, indent=1)

    # ---- veredictos
    filas = []
    for info in claves:
        for nombre, pr, ob, ok in comparar(info):
            filas.append({"clave": info["id"], "que": nombre, "predicho": pr, "observado": ob, "coincide": ok})
    controles = {
        "C-REPRO (candados = h3.json)": all(x["igual_a_h3_json"] for x in repro),
        "C-PRIMOS (FLINT: p y q primos en candados y trampas)": all(c["p_primo"][0] and c["q_primo"][0] for c in claves),
        "C-PRIMOS-BUENAS (BPSW de FLINT)": res["primos_flint_bpsw_fallan"] == 0,
        "C-G3b (mcd repetido = división ingenua)": all(all(c["C_G3b_ingenuo_coincide"]) for c in claves)
        and res["C_G3b_ingenuo_coincide"] == res["C_G3b_ingenuo_n"],
        "C-G3c (G3c = G1 con nlen = 2048)": all(c["C_G3c_igual_G1"] for c in claves) and res["C_G3c_igual_G1"] == res["n_claves"],
    }
    pred_buenas = {
        "H-BUENAS: G3 acepta las N": res["G3_rechaza"] == 0 and res["n_claves"] == a.n,
        "H-FA: G3b, 0 falsas alarmas": res["G3b_rechaza"] == 0,
        "H-COSTO-G3: mediana entre 0,5 y 20 ms por clave": 0.0005 <= res["costo_s"]["G3_por_clave"]["mediana"] <= 0.02,
        "H-COSTO-G3bP: mediana entre 0,5 y 5 s por clave": res["costo_s"]["G3bP_por_clave"] is not None
        and 0.5 <= res["costo_s"]["G3bP_por_clave"]["mediana"] <= 5,
        "H-G3bP: coincide con G3b en las claves buenas": res["G3bP_coincide_con_G3b"] == res["G3bP_n"],
        "H-MGf: el mutante en coma flotante acepta las N": res["MGf_rechaza"] == 0,
    }
    ver = {"filas": filas, "coinciden": sum(f["coincide"] for f in filas), "total": len(filas),
           "no_coinciden": [f for f in filas if not f["coincide"]], "controles": controles, "buenas": pred_buenas,
           "duracion_s": round(time.time() - t_ini, 1)}
    json.dump(ver, open(os.path.join(a.salida, "veredictos.json"), "w"), ensure_ascii=False, indent=1, default=str)

    print("=== Veredictos", flush=True)
    for f in filas:
        print(f"{'✓' if f['coincide'] else '✗'} {f['clave']:7s} {f['que']:10s} predicho={f['predicho']}  observado={f['observado']}", flush=True)
    for k, v in {**controles, **pred_buenas}.items():
        print(f"{'✓' if v else '✗'} {k}", flush=True)
    print(f"Claves buenas: {res['n_claves']}; G3 rechaza {res['G3_rechaza']} (IC 95 % {res['G3_rechaza_ic95']}); "
          f"G3b rechaza {res['G3b_rechaza']} (IC 95 % {res['G3b_rechaza_ic95']})", flush=True)
    print(f"Costo por clave: G3 mediana {res['costo_s']['G3_por_clave']['mediana'] * 1e3:.2f} ms; "
          f"G3bP mediana {res['costo_s']['G3bP_por_clave']['mediana'] if res['costo_s']['G3bP_por_clave'] else 'n/a'} s", flush=True)
    print(f"Celdas: {ver['coinciden']} de {ver['total']} como se predijo; duración {ver['duracion_s']} s", flush=True)
    todo = ver["coinciden"] == ver["total"] and all(controles.values()) and all(pred_buenas.values())
    print(f"=== fin: {'todo como se predijo' if todo else 'HAY DIFERENCIAS (ver arriba)'}", flush=True)
    return 0  # las diferencias con lo predicho son resultados, no fallos del arnés


if __name__ == "__main__":
    sys.exit(main())
