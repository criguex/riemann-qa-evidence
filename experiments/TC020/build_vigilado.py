"""TC020-b: `lake build Main` con el vigilante de K3. Registro previo: prereg/TC020-b-war-vigilante-y-herramientas.md

Reemplaza la tubería `lake build Main | tee | python3 -c …` del paso `build` de correr.sh. Su expresión regular está
bien (después de las dos capas de comillas de bash, Python recibe `Built (\\S+)`), pero para cortar usaba
`pkill -INT -f 'lake build Main'`, que también les llega al `bash -c` del paso, a `/usr/bin/time`, a `sellar.py` y al
propio vigilante, porque todos llevan ese texto en su línea de comandos (FINDINGS F24): el paso quedaría sin sus
líneas finales.
Aquí Lake es un hijo directo: cada línea va a la salida y al log; si Lake construye un módulo fuera de R, se imprime
`FUERA DE R: <módulo>`, se le manda SIGINT a ese PID (y solo a ese) y se sale con 9. Si no, sale con el código de Lake.
Uso:  python3 -I experiments/TC020/build_vigilado.py --copia <árbol> --r <T.R.txt> --log <build.log> [-- comando]
"""
import argparse
import re
import signal
import subprocess
import sys

# Líneas de Lake 4.33: «✔ [168988/169039] Built Modulo.Nombre (62s)» (también con ⚠ o ℹ delante).
RX = re.compile(r"\] Built (\S+)")


def modulo(linea):
    m = RX.search(linea)
    return m.group(1).split(":")[0] if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--copia", required=True)
    ap.add_argument("--r", required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("comando", nargs="*", default=["lake", "build", "Main"])
    a = ap.parse_args()
    R = set(open(a.r, encoding="utf-8").read().split())
    p = subprocess.Popen(a.comando or ["lake", "build", "Main"], cwd=a.copia, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, errors="replace", bufsize=1)
    construidos, fuera = 0, None
    with open(a.log, "w", encoding="utf-8") as log:
        for l in p.stdout:
            sys.stdout.write(l)
            log.write(l)
            m = modulo(l)
            if m:
                construidos += 1
                if m not in R and fuera is None:
                    fuera = m
                    print(f"FUERA DE R: {m}", flush=True)
                    log.write(f"FUERA DE R: {m}\n")
                    p.send_signal(signal.SIGINT)
    c = p.wait()
    print(f"vigilante: {construidos} líneas Built, código de lake {c}" + (f", cortado por {fuera}" if fuera else ""))
    return 9 if fuera else c


if __name__ == "__main__":
    sys.exit(main())
