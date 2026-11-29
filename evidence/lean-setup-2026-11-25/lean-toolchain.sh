#!/usr/bin/env bash
set -uo pipefail
export PATH=$HOME/.elan/bin:$PATH
cd /home/user/lean-deps
V=4.36.0
echo "[tc] inicio $(date -u +%FT%TZ)"
curl -sSfL -o lean-$V-linux.tar.zst https://github.com/leanprover/lean4/releases/download/v$V/lean-$V-linux.tar.zst && sha256sum lean-$V-linux.tar.zst
command -v zstd >/dev/null || { apt-get install -y zstd >/dev/null 2>&1 || { apt-get update >/dev/null 2>&1; apt-get install -y zstd >/dev/null 2>&1; }; }
mkdir -p "$HOME/.elan/toolchains"
tar --zstd -xf lean-$V-linux.tar.zst -C /home/user/lean-deps && rm -rf "$HOME/.elan/toolchains/leanprover--lean4---v$V" && mv /home/user/lean-deps/lean-$V-linux "$HOME/.elan/toolchains/leanprover--lean4---v$V"
elan toolchain list
"$HOME/.elan/toolchains/leanprover--lean4---v$V/bin/lean" --version
"$HOME/.elan/toolchains/leanprover--lean4---v$V/bin/lake" --version
echo "[tc] fin $(date -u +%FT%TZ)"
