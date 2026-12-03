#!/bin/bash
# Fase con build (TC017, TC019, TC020, TC021): instala las herramientas en las versiones fijadas para Lean v4.33.1.
# Registro previo: prereg/TC021-alpoge-kernel-independiente.md (sección «Herramientas»).
# Uso: bash experiments/TC021/herramientas.sh <carpeta nueva de herramientas> <raíz del repo>
# Es lo mismo que se hizo a mano en la Mac mini el 2026-11-25 (~/Projects/fase-build-herramientas).
# Necesita: git, elan (con v4.33.1), curl. Instala rustup en $HOME/.cargo si no hay cargo.
# Ninguna herramienta trae versión para v4.33.1: se usa la de v4.33.0 y se cambia SOLO su lean-toolchain a v4.33.1,
# porque Lean rechaza los .olean de otro githash y el build de Alpöge es de v4.33.1.
set -eu
H=$1; REPO=$(cd "$2" && pwd)
export PATH="$HOME/.elan/bin:$HOME/.cargo/bin:$PATH" LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
mkdir -p "$H"; cd "$H"
clonar() {  # clonar <url> <carpeta> <commit>
  [ -d "$2" ] || git clone -q "$1" "$2"
  git -C "$2" checkout -q "$3"
  [ "$(git -C "$2" rev-parse HEAD)" = "$3" ] || { echo "commit equivocado en $2"; exit 2; }
}
clonar https://github.com/leanprover/lean4export lean4export 15f6055e299ad5b89345e533cc2192f4cc00f659   # tag v4.33.0
clonar https://github.com/leanprover/comparator comparator 3927ad383f208ae977c340a91c48ac9b497d2097       # tag v4.33.0
clonar https://github.com/digama0/lean4lean lean4lean f38a4509971938efcad3474120b64c9b54dcde88           # rama arena-v4.33.0
clonar https://github.com/ammkrn/nanoda_lib nanoda_lib 0da9f98feadd3a0a2ef4b3dbcf52a298a6fef929         # master, v0.4.32
for d in lean4export comparator lean4lean; do echo "leanprover/lean4:v4.33.1" > "$d/lean-toolchain"; done
(cd lean4export && lake build lean4export Export.Parse)
(cd comparator && lake build lean4export comparator)
(cd lean4lean && lake build lean4lean)
for p in comparator/.lake/packages/lean4export lean4lean/.lake/packages/lean4export; do
  [ "$(git -C "$p" rev-parse HEAD)" = 15f6055e299ad5b89345e533cc2192f4cc00f659 ] || { echo "lean4export equivocado en $p"; exit 2; }
done
[ "$(git -C lean4lean/.lake/packages/batteries rev-parse HEAD)" = 4488d40d070b9700d4d5a6aa342f0d40c31b2a2d ] || { echo "batteries equivocado"; exit 2; }
if ! command -v cargo >/dev/null; then
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --no-modify-path --profile minimal
fi
(cd nanoda_lib && cargo build --release -j "$LEAN_NUM_THREADS")
# axiomas-entorno (TC017): fuente del repo, compilada con el mismo toolchain
rm -rf axiomas-entorno && cp -R "$REPO/experiments/TC017/axiomas-entorno" axiomas-entorno && (cd axiomas-entorno && lake build)
# landrun (TC019, solo Linux): se compila desde la fuente fijada; en la Mac mini se compiló cruzado para linux/amd64.
if [ "$(uname -s)" = Linux ]; then
  clonar https://github.com/Zouuup/landrun landrun 573aa723afb16bb1da2dbe24fc00df46cd0ad13b
  if command -v go >/dev/null; then (cd landrun && CGO_ENABLED=0 go build -trimpath -o ../landrun-bin ./cmd/landrun); fi
fi
# (lean --version dentro de lean4export: fuera de un proyecto con lean-toolchain, elan falla; FINDINGS F16)
{ set +e; echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; (cd lean4export && lean --version); cargo --version; rustc --version
  for r in lean4export comparator lean4lean nanoda_lib landrun; do [ -d "$r" ] && echo "$r $(git -C "$r" rev-parse HEAD) $(git -C "$r" status --porcelain | tr '\n' ' ')"; done
  for b in lean4export/.lake/build/bin/lean4export comparator/.lake/build/bin/comparator comparator/.lake/packages/lean4export/.lake/build/bin/lean4export \
           lean4lean/.lake/build/bin/lean4lean nanoda_lib/target/release/nanoda_bin axiomas-entorno/.lake/build/bin/axiomas-entorno landrun-bin landrun-linux-amd64; do
    [ -f "$b" ] && (sha256sum "$b" 2>/dev/null || shasum -a 256 "$b")
  done; } | tee herramientas.txt
