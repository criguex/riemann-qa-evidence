"""TC021-c2: freno de memoria, de falta de avance y de disco (copia de freno_b.py).
Además, para el paso en seguida si el disco de --disco (por defecto /mnt/c, donde crecen el swap y el disco
virtual de WSL) tiene menos de --disco-libre-gb libres: en TC021-c, C: de war se llenó, el swap de WSL dio
errores de lectura y el kernel de WSL entró en pánico. Registro previo: prereg/TC021-c2-con-leche-un-proceso.md.

Copia de: TC021-c: freno de memoria y de falta de avance (copia de experiments/TC021/freno.py, FINDINGS F27).
Además del swap, para el paso si el archivo --vigilar no crece en --sin-avance-min minutos (un proceso
puede quedarse quieto con swap libre). Registro previo: prereg/TC021-c-con-leche.md.

Original: TC021: freno de memoria. Registro previo: prereg/TC021-war-freno-de-memoria.md (y TC021-alpoge-kernel-independiente.md).

En TC019-b2, Comparator no se cayó cuando se quedó sin memoria: llenó los 64 GB de swap de WSL y quedó sin avanzar
(3 h, 0 bytes por minuto al final). Con los `timeout` de TC021 (12 y 24 h por revisor), un revisor en ese estado
tendría war ocupado días sin dar nada. Este freno corre el comando como hijo directo, en su propia sesión, y mira
/proc/meminfo cada --cada segundos:
  - si el swap libre está por debajo de --swap-libre-gb durante --minutos seguidos, imprime
    `FRENO: swap lleno …`, manda SIGTERM al grupo de procesos del hijo (su PGID exacto, no pgrep -f), espera
    60 s, manda SIGKILL al mismo grupo si queda algo, y sale con 75;
  - si no, sale con el código del comando.
No mira nada más: un paso lento pero con swap libre no se frena (para eso están los `timeout` registrados).
Uso:  python3 -I experiments/TC021/freno.py [--minutos 30] [--swap-libre-gb 2] [--cada 60] [--meminfo /proc/meminfo] -- comando …
"""
import argparse
import os
import signal
import subprocess
import sys
import time

FRENADO = 75


def swap_libre_gb(ruta):
    with open(ruta) as f:
        for l in f:
            if l.startswith("SwapFree:"):
                return int(l.split()[1]) / 1048576
    return float("inf")


def arbol(pid):
    """El PID y todos sus descendientes (por su padre exacto, con pgrep -P)."""
    out, pend = [], [pid]
    while pend:
        x = pend.pop()
        out.append(x)
        r = subprocess.run(["pgrep", "-P", str(x)], capture_output=True, text=True)
        pend += [int(y) for y in r.stdout.split()]
    return out


def senal(pid, sig):
    pids = arbol(pid)
    for x in pids:
        try:
            os.kill(x, sig)
        except ProcessLookupError:
            pass
    return pids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutos", type=float, default=30)
    ap.add_argument("--swap-libre-gb", type=float, default=2)
    ap.add_argument("--cada", type=float, default=60)
    ap.add_argument("--meminfo", default="/proc/meminfo")
    ap.add_argument("--vigilar", default=None, help="archivo cuyo tamaño debe crecer")
    ap.add_argument("--sin-avance-min", type=float, default=60)
    ap.add_argument("--disco", default="/mnt/c")
    ap.add_argument("--disco-libre-gb", type=float, default=0)
    ap.add_argument("comando", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.comando[1:] if a.comando[:1] == ["--"] else a.comando
    if not cmd:
        ap.error("falta el comando")
    p = subprocess.Popen(cmd, start_new_session=True)
    lleno_desde = None
    tam, quieto_desde = -1, time.time()
    while True:
        try:
            return p.wait(timeout=a.cada)
        except subprocess.TimeoutExpired:
            pass
        libre = swap_libre_gb(a.meminfo)
        ahora = time.time()
        if a.disco_libre_gb > 0:
            st = os.statvfs(a.disco)
            disco = st.f_bavail * st.f_frsize / 2**30
            if disco < a.disco_libre_gb:
                pids = senal(p.pid, signal.SIGTERM)
                print(f"FRENO: disco {a.disco} con {disco:.2f} GB libres (< {a.disco_libre_gb:g}): SIGTERM a {pids}", flush=True)
                try:
                    p.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    print(f"FRENO: SIGKILL a {senal(p.pid, signal.SIGKILL)}", flush=True)
                    p.wait()
                return FRENADO
        if libre < a.swap_libre_gb:
            lleno_desde = lleno_desde or ahora
            if ahora - lleno_desde >= a.minutos * 60:
                pids = senal(p.pid, signal.SIGTERM)
                print(f"FRENO: swap lleno ({libre:.2f} GB libres) durante {a.minutos:g} min: SIGTERM a {pids}", flush=True)
                try:
                    p.wait(timeout=60)
                except subprocess.TimeoutExpired:
                    pass
                vivos = []
                for x in set(pids) | set(arbol(p.pid) if p.poll() is None else []):
                    try:
                        os.kill(x, 0)
                        vivos.append(x)
                    except ProcessLookupError:
                        pass
                if vivos:
                    for x in vivos:
                        try:
                            os.kill(x, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    print(f"FRENO: SIGKILL a {sorted(vivos)}", flush=True)
                p.wait()
                return FRENADO
        else:
            lleno_desde = None
        if a.vigilar:
            t = os.path.getsize(a.vigilar) if os.path.exists(a.vigilar) else 0
            if t != tam:
                tam, quieto_desde = t, ahora
            elif ahora - quieto_desde >= a.sin_avance_min * 60:
                pids = senal(p.pid, signal.SIGTERM)
                print(f"FRENO: sin avance ({a.vigilar} no crece) durante {a.sin_avance_min:g} min: SIGTERM a {pids}", flush=True)
                try:
                    p.wait(timeout=60)
                except subprocess.TimeoutExpired:
                    for x in senal(p.pid, signal.SIGKILL):
                        pass
                    p.wait()
                return FRENADO


if __name__ == "__main__":
    sys.exit(main())
