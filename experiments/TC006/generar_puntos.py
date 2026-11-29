"""TC-006: genera puntos.txt con la regla fijada en prereg/TC006-pi-contra-li.md."""
P = set()
P |= {10**k for k in range(1, 13)}
P |= {10**k - 1 for k in range(2, 13)}
P |= {m * 10**k for k in range(1, 12) for m in (2, 5)}
P |= {2**k for k in range(4, 40)}
P |= set(range(2652, 2663))
P |= {2, 3, 5, 7}
with open("experiments/TC006/puntos.txt", "w") as f:
    f.write("\n".join(str(x) for x in sorted(P)) + "\n")
print(len(P), "puntos")
