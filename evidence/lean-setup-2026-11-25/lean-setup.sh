#!/usr/bin/env bash
# Instala elan + toolchain de Mathlib v4.36.0 y clona Mathlib (shallow) para inspeccionar manifiesto y caché.
set -uo pipefail
echo "[setup] inicio $(date -u +%FT%TZ)"
cd /tmp
curl -sSfL https://github.com/leanprover/elan/releases/download/v4.1.2/elan-x86_64-unknown-linux-gnu.tar.gz -o /tmp/elan.tgz && sha256sum /tmp/elan.tgz
tar xzf /tmp/elan.tgz -C /tmp && /tmp/elan-init -y --default-toolchain none --no-modify-path >/dev/null 2>&1; echo "[setup] elan exit=$?"
export PATH=$HOME/.elan/bin:$PATH
elan --version
mkdir -p /home/user/lean-deps && cd /home/user/lean-deps
[ -d mathlib/.git ] || git clone --depth 1 --branch v4.36.0 https://github.com/leanprover-community/mathlib4 mathlib
echo "[setup] mathlib HEAD $(git -C mathlib rev-parse HEAD)"
echo "[setup] toolchain $(cat mathlib/lean-toolchain)"
elan toolchain install "$(cat mathlib/lean-toolchain)" 2>&1 | tail -2; echo "[setup] toolchain exit=$?"
echo "[setup] cache URLs:"; grep -rhoE 'https://[A-Za-z0-9./_-]+' mathlib/Cache/*.lean 2>/dev/null | sort -u
echo "[setup] fin $(date -u +%FT%TZ)"
