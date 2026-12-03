"""Corre un comando, muestra su salida tal cual y guarda cada línea con su hora (segundos desde el inicio).

Uso:  python3 -u sellar.py <salida.tsv> -- <comando ...>
Sale con el mismo código que el comando.
"""
import subprocess
import sys
import time

def main():
    i = sys.argv.index("--")
    tsv, cmd = sys.argv[1], sys.argv[i + 1:]
    t0 = time.time()
    with open(tsv, "w", encoding="utf-8") as f:
        f.write(f"# inicio_epoch\t{t0:.3f}\n# comando\t{' '.join(cmd)}\n")
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace", bufsize=1)
        for linea in p.stdout:
            sys.stdout.write(linea)
            sys.stdout.flush()
            f.write(f"{time.time() - t0:.2f}\t{linea.rstrip(chr(10))}\n")
            f.flush()
        codigo = p.wait()
        f.write(f"# fin_s\t{time.time() - t0:.2f}\n# codigo_salida\t{codigo}\n")
    return codigo

if __name__ == "__main__":
    sys.exit(main())
