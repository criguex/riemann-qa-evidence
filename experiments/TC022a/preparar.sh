#!/bin/bash
# TC022a: arma las dos copias limpias A y B (fuera del repo).
# Uso:  bash preparar.sh <W> <carpeta con los checkouts de git de los paquetes> <proyecto lean-tc022a del repo>
# Si <W> ya existe (corrida anterior), se borra entero: solo tiene copias de esta prueba.
set -eu
W=$1; FUENTE=$2; PROY=$3
[ -d "$W" ] && { echo "borro la copia anterior $W"; rm -rf "$W"; }
mkdir -p "$W/xdg-A" "$W/xdg-B"
for C in A B; do
  D=$W/$C
  mkdir -p "$D/.lake/packages"
  cp "$PROY"/{lakefile.toml,lake-manifest.json,lean-toolchain,Statements.lean,Axiomas.lean,Huella.lean} "$D/"
  for p in "$FUENTE"/*; do
    cp -cR "$p" "$D/.lake/packages/"            # clon APFS: no gasta disco hasta que se escribe
    git -C "$D/.lake/packages/$(basename "$p")" clean -ffdxq   # quita .lake/ y todo lo no versionado o ignorado
  done
  echo "$C: $(ls "$D/.lake/packages" | tr '\n' ' ')"
  shasum -a 256 "$D"/{lakefile.toml,lake-manifest.json,lean-toolchain,Statements.lean,Axiomas.lean,Huella.lean}
done
df -k "$W" | tail -1
