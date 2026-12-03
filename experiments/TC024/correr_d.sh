#!/bin/bash
# TC024-d en guerra: H4 contra la página corregida (site/candados.html), con pagina_d.mjs.
# Registro: prereg/TC024-d-candado-corregido.md
# Uso (desde la raíz del repo):  bash experiments/TC024/correr_d.sh evidence/TC024 evidence/TC024-d
set -u
A=$1; OUT=$2
NODE=${NODE:-$HOME/tc024/node/bin/node}
AQUI=experiments/TC024
ANTES=dd8ac366a91fef314c900d09542f662d47cf5b79   # el commit en que corrió TC024-c: su candados.html es b4bfcc8d…7b27
mkdir -p "$OUT"
git show "$ANTES:site/candados.html" > "$OUT/candados-antes.html"
{ echo "fecha_utc $(date -u +%FT%TZ)"; uname -a; "$NODE" --version; sha256sum site/candados.html "$OUT/candados-antes.html" "$AQUI/pagina_d.mjs" "$AQUI/correr_d.sh" "$A/h4_oraculo.json"; } > "$OUT/entorno.txt" 2>&1
echo "=== H4-d: la página corregida, con pagina_d.mjs y el oráculo de TC024 ($(date -u +%T) UTC)"
"$NODE" "$AQUI/pagina_d.mjs" site/candados.html "$A/h4_oraculo.json" "$OUT/h4.json" "$OUT/candados-antes.html"
CODIGO=$?
echo "=== fin ($(date -u +%T) UTC), código=$CODIGO"
exit $CODIGO
