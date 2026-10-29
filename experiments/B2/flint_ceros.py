import sys

from flint import acb, ctx


def main(salida, total=100000, lote=2000):
    ctx.prec = 64
    with open(salida, "w") as f:
        for ini in range(0, total, lote):
            for k, z in enumerate(acb.zeta_zeros(ini + 1, min(lote, total - ini))):
                g = z.imag
                f.write(f"{ini + k + 1} {g.mid().str(25, radius=False)} {g.rad().str(5, radius=False)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
