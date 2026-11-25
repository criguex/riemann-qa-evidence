#!/usr/bin/env bash
set -uo pipefail
export PATH=$HOME/.elan/bin:$PATH
P=/home/user/riemann-qa-evidence/lean
mkdir -p "$P/RH" "$P/.lake/packages"
cd "$P"
echo 'leanprover/lean4:v4.36.0' > lean-toolchain
cat > lakefile.toml <<'EOT'
name = "RH"
defaultTargets = ["RH"]

[leanOptions]
autoImplicit = false

[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "v4.36.0"

[[lean_lib]]
name = "RH"
EOT
[ -d .lake/packages/mathlib ] || cp -a /home/user/lean-deps/mathlib .lake/packages/mathlib
[ -f RH.lean ] || echo 'import Mathlib.NumberTheory.LSeries.RiemannZeta' > RH.lean
echo "[lp] update $(date -u +%T)"; lake update 2>&1 | tail -25; echo "[lp] update exit=${PIPESTATUS[0]}"
echo "[lp] cache $(date -u +%T)"; lake exe cache get 2>&1 | tail -8; echo "[lp] cache exit=${PIPESTATUS[0]}"
echo "[lp] build $(date -u +%T)"; lake build 2>&1 | tail -8; echo "[lp] build exit=${PIPESTATUS[0]}"
echo "[lp] fin $(date -u +%T)"; du -sh .lake 2>/dev/null
