#!/usr/bin/env python3
"""TC011-datos: mutantes sobre COPIAS del árbol y controles del árbol de Merkle.

Registro previo: prereg/TC011-datos-integridad.md. Correr desde la raíz del repo, con el árbol limpio:
  python -I tools/evidencia.py --id TC011-datos --salida evidence/TC011-datos \
     --prereg prereg/TC011-datos-integridad.md --entrada tools/merkle.py --entrada verificar.py \
     --resultado evidence/TC011-datos/TC011-datos.json -- python -I experiments/TC011-datos/mutantes.py \
     --json evidence/TC011-datos/TC011-datos.json

Los mutantes se aplican solo en un directorio temporal. Los archivos reales no se tocan: se comprueba
con la raíz de Merkle del árbol real antes y después.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[2]
DATOS = ("evidence", "experiments", "prereg", "plan-externo")
PROPIO = "TC011-datos"  # carpetas de esta misma prueba: no se copian (se están escribiendo mientras corre)


def cargar(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ignorar_propio(_dir, nombres):
    return [n for n in nombres if n in ("__pycache__", PROPIO)]


def copiar_arbol(destino):
    destino = Path(destino)
    for d in DATOS:
        shutil.copytree(REPO / d, destino / d, ignore=ignorar_propio)
    (destino / "tools").mkdir()
    shutil.copy2(REPO / "tools" / "merkle.py", destino / "tools" / "merkle.py")
    shutil.copy2(REPO / "verificar.py", destino / "verificar.py")


def correr(argv, cwd):
    p = subprocess.run([sys.executable, "-I", *argv], cwd=str(cwd), capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout + p.stderr)


def raiz_real():
    m = cargar(REPO / "tools" / "merkle.py", "merkle_real")
    entradas = [(h, r) for h, r in m.calcular(REPO, DATOS) if not r.startswith(f"evidence/{PROPIO}/")]
    return m.raiz_de_entradas(entradas)


def guardianes(d):
    """Corre los tres guardianes y el verificar.py completo sobre la copia d."""
    d = Path(d)
    v = cargar(d / "verificar.py", "verificar_copia_" + hashlib.sha1(str(d).encode()).hexdigest()[:8])
    res = {}
    for nombre, fn in (("sumas", v.chequeo_sumas), ("recibos", v.chequeo_recibos), ("merkle", v.chequeo_merkle)):
        ok, detalle, _valor, _av = fn()
        res[nombre] = {"ok": ok, "detalle": detalle}
    cod_m, salida_m = correr(["tools/merkle.py", "verificar", "--raiz", str(d), "--carpeta", str(d / "trazabilidad")], d)
    cod_v, salida_v = correr(["verificar.py"], d)
    huella = next((l.split(":", 1)[1].strip() for l in salida_v.splitlines() if l.startswith("Huella:")), None)
    return {
        "fallaron": sorted(k for k, x in res.items() if not x["ok"]),
        "detalle": {k: x["detalle"].splitlines()[:6] for k, x in res.items() if not x["ok"]},
        "merkle_exit": cod_m, "merkle_salida": salida_m.splitlines()[:12],
        "verificar_exit": cod_v, "huella": huella,
    }


# ---------- mutaciones (todas sobre la copia) ----------

def voltear_bit(d, ruta):
    p = Path(d) / ruta
    b = bytearray(p.read_bytes())
    b[len(b) // 2] ^= 1
    p.write_bytes(bytes(b))


def cambiar_digito_manifiesto(d):
    p = Path(d) / "trazabilidad" / "MANIFIESTO.sha256"
    lineas = p.read_bytes().decode("utf-8").split("\n")
    k = 10
    c = lineas[k][0]
    lineas[k] = ("1" if c == "0" else "0") + lineas[k][1:]
    p.write_bytes("\n".join(lineas).encode("utf-8"))
    return lineas[k][66:]


def cambiar_digito_raiz(d):
    p = Path(d) / "trazabilidad" / "merkle.json"
    t = p.read_text(encoding="utf-8")
    i = t.index('"raiz": "') + len('"raiz": "')
    t = t[:i] + ("1" if t[i] == "0" else "0") + t[i + 1:]
    p.write_bytes(t.encode("utf-8"))


def a_crlf(d, ruta):
    p = Path(d) / ruta
    p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))


def solo_fecha(d):
    for base in DATOS + ("trazabilidad",):
        for actual, _s, archivos in os.walk(Path(d) / base):
            for a in archivos:
                os.utime(os.path.join(actual, a), (1_000_000_000, 1_000_000_000))


def mutante_m1(d):  voltear_bit(d, "evidence/C/M3.json"); return ["evidence/C/M3.json"]
def mutante_m1b(d): voltear_bit(d, "evidence/A/C1.json"); return ["evidence/A/C1.json"]
def mutante_m2(d):  return [cambiar_digito_manifiesto(d)]
def mutante_m2b(d): cambiar_digito_raiz(d); return ["merkle.json"]
def mutante_m3(d):
    os.rename(Path(d) / "prereg/B-error-de-la-tabla.md", Path(d) / "prereg/B-error-de-la-tabla.copia.md")
    return ["prereg/B-error-de-la-tabla.md", "prereg/B-error-de-la-tabla.copia.md"]
def mutante_m4(d):
    (Path(d) / "evidence/R0/intruso.txt").write_text("archivo que no estaba\n", encoding="utf-8")
    return ["evidence/R0/intruso.txt"]
def mutante_m5(d):  a_crlf(d, "plan-externo/v1.0/riemann_hypothesis_test_suite.md"); return ["plan-externo/v1.0/riemann_hypothesis_test_suite.md"]
def mutante_m5b(d): a_crlf(d, "experiments/A/RESULTADOS.md"); return ["experiments/A/RESULTADOS.md"]
def mutante_m6(d):  solo_fecha(d); return []

# nombre, función, predicción de veredicto, guardianes que deben fallar (de sumas/recibos/merkle)
MUTANTES = [
    ("M1", mutante_m1, "KILLED", ["merkle", "recibos"]),
    ("M1b", mutante_m1b, "KILLED", ["merkle"]),
    ("M2", mutante_m2, "KILLED", ["merkle"]),
    ("M2b", mutante_m2b, "KILLED", ["merkle"]),
    ("M3", mutante_m3, "KILLED", ["merkle", "recibos"]),
    ("M4", mutante_m4, "KILLED", ["merkle"]),
    ("M5", mutante_m5, "KILLED", ["merkle", "recibos", "sumas"]),
    ("M5b", mutante_m5b, "KILLED", ["merkle"]),
    ("M6", mutante_m6, "PASS", []),
]


# ---------- controles del árbol ----------

def referencia_rfc6962(datos):
    """Segunda implementación, escrita aparte y sobre los datos (no sobre hashes de hoja)."""
    h = lambda b: hashlib.sha256(b).digest()
    n = len(datos)
    if n == 0:
        return h(b"")
    if n == 1:
        return h(b"\x00" + datos[0])
    k = 1
    while k * 2 < n:
        k *= 2
    return h(b"\x01" + referencia_rfc6962(datos[:k]) + referencia_rfc6962(datos[k:]))


def controles(m):
    """m: módulo merkle (real o mutado). Devuelve {C1..C3: bool}."""
    out = {}
    out["C1"] = m.raiz_de_hashes([]).hex() == hashlib.sha256(b"").hexdigest()
    ok2 = True
    for n in range(0, 34):
        datos = [f"dato-{i}".encode() for i in range(n)]
        ok2 &= m.raiz_de_hashes([m.hash_hoja(x) for x in datos]) == referencia_rfc6962(datos)
    out["C2"] = ok2
    a, b, c = (m.hash_hoja(x) for x in (b"a", b"b", b"c"))
    out["C3"] = (m.hash_hoja(a + b) != m.hash_nodo(a, b)
                 and m.raiz_de_hashes([a, b, c]) != m.raiz_de_hashes([a, b, c, c])
                 and m.raiz_de_hashes([a, b]) != m.raiz_de_hashes([b, a]))
    return out


def duplicar_ultimo(m):
    def raiz(hojas):
        hojas = list(hojas)
        if not hojas:
            return hashlib.sha256(b"").digest()
        while len(hojas) > 1:
            if len(hojas) % 2:
                hojas.append(hojas[-1])
            hojas = [m.hash_nodo(hojas[i], hojas[i + 1]) for i in range(0, len(hojas), 2)]
        return hojas[0]
    return raiz


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    informe = {"prueba": "TC011-datos", "python": sys.version.split()[0]}
    antes = raiz_real()
    tmp = Path(tempfile.mkdtemp(prefix="tc011-"))
    try:
        # controles del código real
        real = cargar(REPO / "tools" / "merkle.py", "merkle_ctrl")
        ctrl = controles(real)
        # C4: determinismo de `crear`
        base = tmp / "base"; base.mkdir(); copiar_arbol(base)
        correr(["tools/merkle.py", "crear", "--raiz", str(base)], base)
        m1 = ((base / "trazabilidad" / "MANIFIESTO.sha256").read_bytes(), (base / "trazabilidad" / "merkle.json").read_bytes())
        correr(["tools/merkle.py", "crear", "--raiz", str(base)], base)
        m2 = ((base / "trazabilidad" / "MANIFIESTO.sha256").read_bytes(), (base / "trazabilidad" / "merkle.json").read_bytes())
        ctrl["C4"] = m1 == m2
        informe["controles"] = ctrl
        informe["controles_responden"] = all(ctrl.values())
        print("controles:", ctrl, flush=True)
        # línea base (H1)
        lb = guardianes(base)
        lb["pasa"] = lb["merkle_exit"] == 0 and lb["verificar_exit"] == 0 and not lb["fallaron"]
        informe["linea_base"] = lb
        informe["archivos_en_manifiesto"] = len(m1[0].decode("utf-8").splitlines())
        print("línea base:", "PASS" if lb["pasa"] else "FALLA", lb["fallaron"], lb["huella"], flush=True)
        shutil.rmtree(base)
        valido = informe["controles_responden"] and lb["pasa"]
        informe["valida"] = valido
        # mutantes de datos
        informe["mutantes"] = {}
        if valido:
            for nombre, fn, pred, pred_g in MUTANTES:
                d = tmp / nombre; d.mkdir(); copiar_arbol(d)
                correr(["tools/merkle.py", "crear", "--raiz", str(d)], d)
                tocados = fn(d)
                g = guardianes(d)
                salida_m = "\n".join(g["merkle_salida"])
                veredicto = "KILLED" if (g["merkle_exit"] != 0 or g["fallaron"]) else "PASS"
                nombra = all(t in salida_m or t in json.dumps(g["detalle"], ensure_ascii=False) for t in tocados)
                g.update({"prediccion": pred, "guardianes_predichos": sorted(pred_g), "veredicto": veredicto,
                          "archivos_tocados": tocados, "mensaje_nombra_los_archivos": nombra,
                          "veredicto_coincide": veredicto == pred, "guardianes_coinciden": g["fallaron"] == sorted(pred_g),
                          "huella_cambia": g["huella"] != lb["huella"]})
                if nombre == "M5":
                    g["dice_finales_de_linea"] = "finales de línea" in salida_m
                if nombre == "M5b":
                    g["dice_finales_de_linea"] = "finales de línea" in salida_m
                informe["mutantes"][nombre] = g
                print(nombre, veredicto, "(predicho", pred + ")", "fallaron:", g["fallaron"], "merkle_exit", g["merkle_exit"], flush=True)
                shutil.rmtree(d)
            # mutantes del código del árbol (M7, M8): los ven los controles
            for nombre, pred, pred_c in (("M7", "KILLED", ["C3"]), ("M8", "KILLED", ["C2", "C3"])):
                mm = cargar(REPO / "tools" / "merkle.py", "merkle_" + nombre)
                if nombre == "M7":
                    mm.PREFIJO_NODO = mm.PREFIJO_HOJA
                else:
                    mm.raiz_de_hashes = duplicar_ultimo(mm)
                c = controles(mm)
                falla = sorted(k for k, v in c.items() if not v)
                informe["mutantes"][nombre] = {"prediccion": pred, "controles_que_fallan_predichos": pred_c,
                                               "controles_que_fallan": falla,
                                               "veredicto": "KILLED" if falla else "SURVIVED",
                                               "veredicto_coincide": ("KILLED" if falla else "SURVIVED") == pred,
                                               "guardianes_coinciden": falla == pred_c}
                print(nombre, informe["mutantes"][nombre]["veredicto"], "controles que fallan:", falla, flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    informe["arbol_real_intacto"] = raiz_real() == antes
    informe["raiz_arbol_real_sin_esta_prueba"] = antes
    Path(a.json).write_text(json.dumps(informe, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("válida:", informe.get("valida"), "árbol real intacto:", informe["arbol_real_intacto"])
    return 0 if informe.get("valida") and informe["arbol_real_intacto"] else 3


if __name__ == "__main__":
    sys.exit(main())
