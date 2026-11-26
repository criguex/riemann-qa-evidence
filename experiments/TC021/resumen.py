"""TC021: veredictos de los kernels. Registro previo: prereg/TC021-alpoge-kernel-independiente.md
Uso:  python3 -I experiments/TC021/resumen.py <carpeta de evidencia>
"""
import json
import re
import sys
from pathlib import Path


def txt(out, n):
    p = out / f"{n}.tsv"
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""


def acepta(out, rev, et, cod):
    t, c = txt(out, f"{rev}_{et}"), cod.get(f"{rev}_{et}")
    if c is None:
        return None
    if c == "124":
        return "TIMEOUT"
    if rev == "n":
        return "ACEPTA" if c == "0" and re.search(r"Checked \d+ declarations with no", t) else "RECHAZA"
    if rev == "l4l":
        return "ACEPTA" if c == "0" and re.search(r"checked \d+ declarations", t) else "RECHAZA"
    return "ACEPTA" if c == "0" and "LEAN_KERNEL_ACCEPT" in t else "RECHAZA"


def rss(out, n):
    p = out / f"{n}.time"
    if not p.exists():
        return None
    m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", p.read_text())
    return round(int(m.group(1)) / 1048576, 2) if m else None


def main():
    out = Path(sys.argv[1])
    cod = dict(l.split() for l in (out / "codigos.txt").read_text().splitlines())
    rev = ["n", "l4l", "l1"]
    r = {"K0": {v: {"base": acepta(out, v, "k0_base", cod), "mutante": acepta(out, v, "k0_mut", cod)} for v in rev},
         "K1": {v: acepta(out, v, "k1_mut", cod) for v in rev},
         "base": {v: acepta(out, v, "base", cod) for v in rev},
         "L0_leanchecker": {"codigo": cod.get("l0_leanchecker")}}
    r["K0_responde"] = {v: r["K0"][v] == {"base": "ACEPTA", "mutante": "RECHAZA"} for v in rev}
    r["K1_responde"] = {v: r["K1"][v] == "RECHAZA" for v in rev}
    n = txt(out, "n_base")
    r["H1_axiomas_nanoda"] = sorted(set(re.findall(r"axiom ([\w.]+)", n)))
    r["declaraciones"] = {"nanoda": re.findall(r"Checked (\d+) declarations", n),
                          "lean4lean": re.findall(r"checked (\d+) declarations", txt(out, "l4l_base")),
                          "export": [l.split("\t", 1)[-1] for l in txt(out, "x_export").splitlines() if not l.startswith("#")]}
    r["rss_gb"] = {k: rss(out, k) for k in ["x_export", "k1_mutar", "n_base", "l4l_base", "l1_base", "l0_leanchecker"]}
    r["valido_por_revisor"] = {v: r["K0_responde"][v] and r["K1_responde"][v] for v in rev}
    r["corrida_valida"] = cod.get("x_export") == "0" and any(r["valido_por_revisor"].values())
    (out / "TC021.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["corrida_valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
