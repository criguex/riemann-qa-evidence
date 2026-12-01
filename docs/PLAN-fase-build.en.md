Español: [PLAN-fase-build.md](PLAN-fase-build.md) (original). If this translation differs from the original, the original prevails. The comments inside the command blocks are translated; the commands are the same.

# Run plan · Phase with the build (TC017, TC019, TC020 and TC021)

Written on 2026-11-25, while B1 was still running on war (it had about 33 h left). Written by an AI assistant (Claude Code, Opus 5.5) at Cristian Guerra's request. The times come from the smoke tests on the Mac mini (declared in each pre-registration) and from B0; where it says "I estimate" it is an extrapolation, not a measurement.

Pre-registrations (commit `ef41bfd`, before running anything on the build): [TC017](../prereg/TC017-alpoge-axiomas.md) · [TC019](../prereg/TC019-alpoge-comparator.md) · [TC020](../prereg/TC020-alpoge-trampas-en-el-fondo.md) · [TC021](../prereg/TC021-alpoge-kernel-independiente.md). Gherkin version: `features/alpoge/11` to `14`.

## Who does what

| Machine | Has | Runs |
|---|---|---|
| **war** (WSL, 12 threads, 30 GB visible) | The B1 build (once it finishes) | TC017 (A1, A2, A3), TC021, TC019-b and TC020. Everything that reads Alpöge's `.olean` files or needs a lot of RAM |
| **Mac mini** (M2 Pro, 16 GB, ~25 GB free, shared with another agent) | The tools installed and tested (`~/Projects/fase-build-herramientas`), Mathlib `0df444a` with the cache (copy from TC018) and from source (TC022a/B), and the alpo.ge tree (`alpoge-arbol/`, verified) | TC017-macmini (H6 and the controls K1 and K2) and TC019-a (traps S1 to S9). What only needs Mathlib |

**Why the heavy work does not go to the Mac mini:** in the smoke test, each checker's RAM grew with the export (nanoda 0.74 GB, lean4lean 0.74 GB and Lean's kernel 2.0 GB for 52,688 declarations). For the closure of `Main` (I estimate 1 to 1.5 million declarations) that gives about 20 GB per checker: it does not fit in 16 shared GB. And lean4export has to run where the `.olean` files are. That is why **the export does not need to be moved from war to the Mac mini**. If one wanted to (for another checker), the export of the closure would weigh 10 to 14 GB (7 to 9 KB per declaration, measured) and, compressed with `zstd`, 1 to 3 GB (I estimate).

## Order

1. **Now, without waiting for B1 (Mac mini):** TC017-macmini and TC019-a. They do not touch Alpöge's build.
2. **When B1 finishes, on war:** first the B1 summary (its `RESULTADOS.md`; TC017 to TC021 run only if H1 and H2 gave PASS). Then:
   1. Install the tools (`herramientas.sh`) and copy `landrun`.
   2. **TC017** (the cheapest and the most decisive).
   3. **TC021** (it measures the size of the export that TC019-b will need in memory).
   4. **TC019-b**.
   5. **TC020**, last, because it makes copies of the tree.
3. Before each heavy step: free RAM ≥ 3 GB (the scripts wait on their own) and disk C: above B1's brake (30 GB).

## Estimated time and disk

| Step | Where | Time (I estimate) | Disk | Where it comes from |
|---|---|---|---|---|
| TC017-macmini: H6 (two passes over all of Mathlib) and K1-K2 | Mac mini | 15 to 30 min | < 0.5 GB (compressed dumps) | The toy with 125,477 constants took 31 s and used 0.81 GB; Mathlib has 771,134 |
| TC019-a: 9 Comparator runs | Mac mini | 20 to 40 min | < 0.5 GB | Toy: 201 s accepted and 128 s refused, 5.9 GB of RSS |
| Tools on war | war | 5 to 10 min (plus rustup) | ~1.5 GB | `herramientas.sh` on the Mac mini: 70 s without rustup |
| TC017 on war | war | 1 to 3 h | < 1 GB | Each step imports `Main` (175,187 modules): its cost is that of compiling `Main`, which B1's log gives |
| TC021 | war | 4 to 10 h | up to 3 × the export during K1 (base and mutant are deleted when K1 ends): **30 to 60 GB** peak | Smoke test (pre-registration) and TC011 L2 |
| TC019-b: base, M1 to M5, C1, C2 | war | 6 to 15 h | < 1 GB (Comparator keeps the exports in memory) | Each run exports the closure of the solution (30 to 90 min); the base also goes through two kernels |
| TC020: T1, T2, T3 | war | 2 to 3 h per trap: 6 to 9 h | ~1 to 2 GB per copy (its own `.trace` files, ~0.8 GB, and what is recompiled) | `dependientes.py`: R = 59 (T1, T2) and 402 (T3); B0: 10.45 s of CPU per module |
| **Total on war** | | **18 to 37 h** | peak of 30 to 60 GB (TC021) | |

**Memory risk on war:** TC019-b (Comparator keeps the whole export as text) and TC021's checkers can go beyond 30 GB. If a step dies from lack of memory, it is declared as INFRA and Cristian is asked whether to raise WSL's memory (`.wslconfig`, `memory=56GB`) before repeating with another id.

## Commands

All from the repository root, with the pre-registration already committed (`tools/evidencia.py` requires it). Each run leaves a receipt in `evidence/<id>/`.

### 1 · Mac mini (now)

```bash
ssh cris@100.100.36.82
cd ~/Projects/riemann-qa-evidence && git fetch && git checkout <branch with this commit>   # or a clone of its own, as in TC022a
H=~/Projects/fase-build-herramientas
# TC017-macmini: H6 (cache against source) and controls K1-K2. Reads the copies from TC018 and TC022a without touching them.
python3 tools/evidencia.py --id TC017-macmini --salida evidence/TC017-macmini --prereg prereg/TC017-alpoge-axiomas.md \
  --entrada experiments/TC017/correr_macmini.sh --entrada experiments/TC017/resumen.py \
  --entrada experiments/TC017/axiomas-entorno/AxiomasEntorno.lean --entrada experiments/B0/sellar.py \
  --resultado evidence/TC017-macmini/TC017-macmini.json -- \
  bash experiments/TC017/correr_macmini.sh evidence/TC017-macmini $H
# TC019-a: traps S1 to S9 (no sandbox: fake-landrun)
python3 tools/evidencia.py --id TC019-a --salida evidence/TC019-a --prereg prereg/TC019-alpoge-comparator.md \
  --entrada experiments/TC019/correr_a.sh --entrada experiments/TC019/generar.py --entrada experiments/TC019/resumen.py \
  --resultado evidence/TC019-a/TC019-a.json -- \
  bash experiments/TC019/correr_a.sh evidence/TC019-a $H
```

### 2 · war, when B1 finishes

```bash
L=/home/nse/alpoge_build/lean          # the B1 tree
H=$HOME/fase-build-herramientas        # tools, outside the tree
W=$HOME/fase-build-trabajo             # exports and TC020 copies
cd <clone of the repo on war>
# 0. Is B1 up to date? (if this does not exit 0, stop)
(cd $L && lake build --no-build Main)
# 1. Tools (lean4export, comparator, lean4lean, nanoda, axiomas-entorno; landrun if Go is available)
LEAN_NUM_THREADS=4 bash experiments/TC021/herramientas.sh $H .
#    landrun without Go on war: copy the static binary built on the Mac mini (SHA-256 9cfde39a…0f1e)
scp cris@100.100.36.82:Projects/fase-build-herramientas/landrun-linux-amd64 $H/ && sha256sum $H/landrun-linux-amd64
# 2. TC017
python3 tools/evidencia.py --id TC017 --salida evidence/TC017 --prereg prereg/TC017-alpoge-axiomas.md \
  --entrada experiments/TC017/correr.sh --entrada experiments/TC017/resumen.py --entrada experiments/TC017/Axiomas5.lean \
  --entrada experiments/TC017/axiomas-entorno/AxiomasEntorno.lean --entrada experiments/TC011-lean/guardian.py \
  --resultado evidence/TC017/TC017.json --resultado evidence/TC017/a2.json -- \
  bash experiments/TC017/correr.sh $L evidence/TC017 $H evidence/B1/build.tsv.gz
# 3. TC021
python3 tools/evidencia.py --id TC021 --salida evidence/TC021 --prereg prereg/TC021-alpoge-kernel-independiente.md \
  --entrada experiments/TC021/correr.sh --entrada experiments/TC021/resumen.py --entrada experiments/TC021/mutate_export.py \
  --entrada experiments/TC021/mutar_export_flujo.py --entrada experiments/TC021/ReplayExport.lean --entrada experiments/TC021/KernelFixture.lean \
  --resultado evidence/TC021/TC021.json -- \
  bash experiments/TC021/correr.sh $L evidence/TC021 $H $W
# 4. TC019-b (landrun and, if it exists, systemd-run --user)
python3 tools/evidencia.py --id TC019-b --salida evidence/TC019-b --prereg prereg/TC019-alpoge-comparator.md \
  --entrada experiments/TC019/correr_b.sh --entrada experiments/TC019/generar.py --entrada experiments/TC019/resumen.py \
  --resultado evidence/TC019-b/TC019-b.json -- \
  bash experiments/TC019/correr_b.sh $L evidence/TC019-b $H
# 5. TC020, one trap per run; the copy $W/T<n> is deleted when each one ends
for T in T1 T2 T3; do
  python3 tools/evidencia.py --id TC020-$T --salida evidence/TC020-$T --prereg prereg/TC020-alpoge-trampas-en-el-fondo.md \
    --entrada experiments/TC020/correr.sh --entrada experiments/TC020/sembrar.py --entrada experiments/TC020/dependientes.py \
    --entrada experiments/TC020/resumen.py --resultado evidence/TC020-$T/TC020-$T.json -- \
    bash experiments/TC020/correr.sh $L evidence/TC020-$T $H $T $W
  rm -rf $W/$T $W/$T-guardian-tmp $W/$T-esc
done
```

Before TC020, redo the estimate of R with the real times: `python3 -I experiments/TC020/dependientes.py --src $L/src --json /tmp/dep.json --b1 evidence/B1/build.tsv.gz --modulo <module>` (it only reads).

## What remains open

- **con-leche and con-ron** (Lean FRO, October 2026) are not in this plan: they come with Lean versions later than v4.33.1, and I did not check whether they read the v4.33.0 export (format 3.1.0). That would be TC021-c.
- **Comparator without a sandbox on the Mac mini** (TC019-a): declared. On war, `landrun` was not tested (it is Linux-only; it was cross-compiled and not run).
- **The export of the whole environment of `Main`** (what would be needed to compare with "1,484,729 declarations") is not in the plan: the export of all of Mathlib already pushed the Mac mini into swap.

## Decision of Nov 27: the Mathlib cache

TC017 on war uses the **official Mathlib cache**, like B1. Cristian decided this after seeing H6 of TC017-macmini-b: a single difference in axioms, in a private auxiliary lemma (`…sPolynomial_decomposition._simp_1_2`), and none in the public constants. If TC017 finds an unexpected axiom in a Mathlib auxiliary, that constant is checked again against `~/Projects/tc022a-lean/B` on the Mac mini before concluding. See FINDINGS, "Cristian's decisions", and the final note of `experiments/TC017/RESULTADOS.md`.

## War infrastructure, Nov 27 (approved by Cristian)

- **Windows Update paused until 2026-12-04** (`HKLM\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings`, `Pause*` keys; before, there was no pause). This way an automatic restart does not cut B1 or the final phase. When the phase ends, the pause can be removed from Settings.
- **WSL memory: 48 GB** (`C:\Users\criguex\.wslconfig`, `[wsl2] memory=48GB`; before, there was no file and WSL used half, about 30 GB). TC019-b needs it, because Comparator keeps the whole export in memory. **It applies when WSL restarts**: that is done with `wsl --shutdown` only once B1 has finished and its evidence is safe, never before.

## Status on Nov 30: TC017 done

- **TC017 ran on war on B1-b and TC017-c is the run that counts** (`experiments/TC017/RESULTADOS.md`). It took three runs: the `axiomas-entorno` tool had two bottlenecks that only showed up with `Main` (FINDINGS F22 and F23), fixed in copies with their own pre-registration (`prereg/TC017-b-war-…` and `TC017-c-war-…`). TC017-c took 2.6 h (the plan estimated 1 to 3 h).
- The command in §2.2 passes `evidence/B1/build.tsv.gz`, which does not exist: `evidence/B1/B1-b/build.tsv.gz` was used. For TC020, the same with `--b1` of `dependientes.py`.
- Before each heavy step: `read_ahead_kb` of the WSL disk at 128 (it comes at 8,192; with that, importing `Main` takes 59 min instead of 7) and Windows' **committed memory**, not only physical memory (see `docs/TRASPASO.md`).
- Next is **TC019-b**.
