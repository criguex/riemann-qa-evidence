# Reproducing this audit

How to repeat the checks in this repository, which results are recomputed and which are only verified by hash, and how the heavy runs on Alpöge's proof were made. [En español](REPRODUCE.es.md). Terms are explained in the [glossary](GLOSSARY.md).

**In simple words:** `verificar.py` is a one-minute check that the files in this box are the ones that were recorded, plus three small sums done again. It does not build Alpöge's proof; that took about 81 hours on a large computer.

## 1. The one-minute check: `verificar.py`

Requirements: Python 3.9 or newer, standard library only. git is optional but recommended (see check 2).

```sh
git clone https://github.com/criguex/riemann-qa-evidence.git
cd riemann-qa-evidence
python3 verificar.py                      # on some systems: python verificar.py
python3 verificar.py --informe out.txt    # also writes a text report
```

The repository is private: cloning needs access. Messages are in Spanish (OK, FALLA = fail, aviso = warning).

What it checks (from the header of [`verificar.py`](../verificar.py)):

| # | Check | Recomputed or verified? |
|---|---|---|
| 1 | The SHA-256 lists that already exist (`SHA256SUMS*.txt` and `*.sha256`) | Verified by hash |
| 2 | Each `*.run.json` receipt in `evidence/`: hashes of its outputs, inputs and results. What is not in git by design (declared by a `.gitignore` inside the data) and a script that changed after running, if git has the version that ran, give a warning instead of FALLA (change G1, decided by Cristian) | Verified by hash |
| 3 | The Merkle manifest and root published in `trazabilidad/` (see [`tools/merkle.py`](../tools/merkle.py)) | Verified by hash |
| 4 | σ(5040) = 19344 | **Recomputed** |
| 5 | The 27 failures of Robin's inequality between 2 and 5040, with a safe margin | **Recomputed** |
| 6 | The separation of Lehmer's pair, from lines 6709 and 6710 of `evidence/A/zeros1.gz` | **Recomputed** |

At the end it prints a **data version** (computed from the files under `evidence/`, `experiments/`, `prereg/` and `plan-externo/`) and a **fingerprint** that combines it with the result of each check. The fingerprint does not depend on README, PLAN, docs, CI, Python, operating system, date or path. Two people with the same data version and the same fingerprint got exactly the same result.

**Without git** (for example, from a ZIP downloaded from GitHub), the 4 receipts of TC009 whose script changed after running give FALLA in check 2 ([G1](../experiments/G1/RESULTADOS.md)).

### Results recorded so far

- **TC012:** the same fingerprint, `F6D7-A505-EE09`, with Python 3.13, 3.12 and 3.9 and in 9 environments at commit `e83723a`; on GitHub Actions the same with all three versions at `e6a5acd` ([TC012](../experiments/TC012/RESULTADOS.md)).
- **G2-c (Nov 25):** 6 of 6 checks OK ([G2](../experiments/G2/RESULTADOS.md)).

### State on this branch (measured on 2026-12-02)

A run on the `alpoge-negativos` branch (macOS arm64, Python 3.9.6, on 2026-12-03, after bringing in the evidence of TC021-c3) gave data version `54a45d3c08a7`, fingerprint `51D7-B980-598B` and **6 of 6 OK**. Before that, after TC021-c and TC021-c2, it was `f46c371c8686` (fingerprint `E1E6-713D-2F28`); before that, the data version was `bf83df67822f` (fingerprint `DBBB-6C85-5FD1`, after the D2 to D6 cleanup), and before that `f77b2bdd6ca8` (fingerprint `79C6-748B-0D3E`, after closing TC020). Two things were needed after the runs that were stopped on war:

- The `.out` files of TC019-b, TC019-b2 and TC021 are larger than GitHub's 100 MB limit. They are stored compressed (`*.out.gz`, the same content, whose SHA-256 once decompressed is the one in the receipt), and a `.gitignore` in each folder marks the uncompressed file as not versioned by design, as was already done for TC017-b.
- TC019-b2 and TC021 were stopped by hand, on Cristian's decision, so their receipts name result files that do not exist. They are declared in [`experiments/G2/corridas-paradas.tsv`](../experiments/G2/corridas-paradas.tsv), with who decided and why, and each folder has a `LEEME.md` that explains it. `verificar.py` turns a missing result into a warning only when both are present.

These are about the record keeping of those runs, not about Alpöge's proof.

### Continuous integration

[`.github/workflows/verificar.yml`](../.github/workflows/verificar.yml) runs `python verificar.py` on every push, on Linux only: Python 3.9 on `ubuntu-24.04` and 3.12 and 3.13 on `ubuntu-latest`, with the full git history (`fetch-depth: 0`). A second job fails if the three fingerprints differ. macOS and Windows are not in CI, to avoid cost on a private repository.

### Other checks you can run

```sh
python3 tools/merkle.py verificar         # files against the manifest and the published root
python3 tools/trazabilidad.py --comprobar # exits 1 if TRAZABILIDAD.md is out of date
```

On commit `3720a11`, `tools/trazabilidad.py --comprobar` reports that `TRAZABILIDAD.md` is out of date.

## 2. The smaller Lean and numerical tests

Each test lives in `experiments/<id>/`, with its pre-registration in `prereg/`, its evidence and receipts in `evidence/<id>/` and its result in `experiments/<id>/RESULTADOS.md` (in Spanish). Each receipt records the exact command, the inputs and outputs with their SHA-256, the exit code and the machine.

- **Lean projects:** [`lean/`](../lean/) (TC001, TC002, TC011-lean; Mathlib v4.36.0), [`lean-alpoge/`](../lean-alpoge/) (TC018, TC023; the toolchain and Mathlib `0df444a` of Alpöge's proof) and [`lean-tc022a/`](../lean-tc022a/) (TC022a). Each one has its `lean-toolchain` and `lake-manifest.json`.
- **Numerical tests** (TC003 to TC010, A, B2, C) use Python, mpmath, python-flint and, in some cases, small Rust programs in the same folder. The versions are in each `RESULTADOS.md` (for example, TC003 used python-flint 0.9.0 with FLINT 3.6.0).
- **Running a test with a receipt:** every run goes through [`tools/evidencia.py`](../tools/evidencia.py), which refuses to run if the pre-registration is not committed. The general form, from [docs/PLAN-fase-build.en.md](PLAN-fase-build.en.md):

  ```sh
  python3 tools/evidencia.py --id <id> --salida evidence/<id> --prereg prereg/<file>.md \
    --entrada <script> ... --resultado evidence/<id>/<id>.json -- <command>
  ```

  A run that goes wrong is repeated under a new id (for example TC018 → TC018-b) and declared in `experiments/G2/corridas-repetidas.tsv`. Receipt files are never moved (FINDINGS F9).

## 3. The heavy runs on Alpöge's proof (war)

These cannot be repeated from this repository alone: they need Alpöge's archive, a large Linux machine and many hours. What was used and how:

| Item | Value | Source |
|---|---|---|
| Archive | `https://alpo.ge/lean.tar.gz.part01` to `part14`, joined in order with `cat`; `lean.tar.gz` is 239,275,554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc` | [CONTEXTO-ALPOGE.en.md](CONTEXTO-ALPOGE.en.md) |
| Lean and Mathlib | `leanprover/lean4:v4.33.1`, Lake 5.0.0, Mathlib `0df444a` with its official cache | [B1](../experiments/B1/RESULTADOS.md) |
| Machine | war: Windows with WSL2 Ubuntu 24.04, 12 threads, 64 GB of physical RAM; WSL memory set in `.wslconfig` (48 GB for B1-b, 40 GB plus 64 GB of swap for TC021) | [B1](../experiments/B1/RESULTADOS.md), [TC021](../experiments/TC021/RESULTADOS.md), `docs/TRASPASO.md` |
| Checker tools | lean4export `15f6055`, Comparator `3927ad3`, lean4lean `f38a450`, nanoda_lib `0da9f98`, landrun `573aa72`, all installed by [`experiments/TC021/herramientas.sh`](../experiments/TC021/herramientas.sh) | TC021 pre-registration |

The steps, in order:

1. **Pilot (B0):** `lake exe cache get`, `lake build Statements`, then 30 minutes of `lake build` ([`experiments/B0/piloto.sh`](../experiments/B0/piloto.sh)). 2,014 modules in 28 min with 10.2 GB of RAM.
2. **Full build (B1, B1-b):** `lake build`, sealed by `experiments/B0/sellar.py` ([`experiments/B1/build_b.sh`](../experiments/B1/build_b.sh)), launched as a Windows scheduled task. A sweeper ([`experiments/B1/barrendero.py`](../experiments/B1/barrendero.py)) deleted the `setup.json` files that Lake no longer needs, to save disk. B1-b used `LEAN_NUM_THREADS=6` and finished in 38,717 s; B1 plus B1-b took about 81 h and about 109 GB.
3. **Axioms (TC017-c), Comparator (TC019-b2), independent kernels (TC021):** the commands are in [docs/PLAN-fase-build.en.md](PLAN-fase-build.en.md), section "Commands", with the corrections listed at its end (for example `evidence/B1/B1-b/build.tsv.gz` instead of `evidence/B1/build.tsv.gz`).

Lessons that matter if you try it (from [FINDINGS.en.md](../FINDINGS.en.md)):

- Set the read-ahead of the WSL disk to 128 KB before importing `Main` (`/sys/block/<disk>/queue/read_ahead_kb`); at the default 8 MB, importing `Main` took 44 to 59 min instead of 5 to 7.5.
- Watch Windows' committed memory, not only physical memory: sshd dropped connections when it ran low (F26).
- Re-elaborate Alpöge's files only with the lakefile's options, or a `sorryAx` appears that the proof does not have (TC017, H7).
- Test each tool on an environment of similar size first: `axiomas-entorno` had two bottlenecks that only showed up on `Main` (F22, F23).
- The export of the closure of `Main` passes 23 GB and has more than 402 million expressions: with 40 GB of RAM for WSL, lean4export stalls when its table doubles (finding 13). Comparator, which keeps the export in memory, needs even more (finding 12).

## 4. What has not been reproduced

- Nobody other than the AI assistants working for Cristian Guerra has run any of these tests. There is no independent reproduction.
- B1-c, a confirmation build, has no evidence in the repository yet.
- TC019-b and TC021 have no verdict on `Main`, and TC020-b has not run.
