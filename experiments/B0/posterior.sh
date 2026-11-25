#!/bin/bash
# B0 · análisis posterior (NO registrado antes: se hizo después de ver que .lake/build pesaba 13,9 GB con 2 014 módulos).
# 1) Cuánto ocupa cada tipo de archivo de .lake/build.  2) ¿lake necesita el *.setup.json después de compilar?
# Uso:  bash experiments/B0/posterior.sh <copia de trabajo/lean> <carpeta de evidencia>
set -u
export PATH="$HOME/.elan/bin:$PATH"
L=$1; OUT=$(realpath -m "$2"); mkdir -p "$OUT"
cd "$L" || exit 2
{ echo "# tamaño por tipo en .lake/build (bytes)"
  for e in setup.json olean ilean c trace hash; do
    printf "%s\t%s\t" "$e" "$(find .lake/build -type f -name "*.$e" | wc -l)"
    find .lake/build -type f -name "*.$e" -printf "%s\n" | awk '{s+=$1}END{print s+0}'
  done
  echo "# total .lake/build y .lake/packages"; du -sb .lake/build .lake/packages
  echo "# .olean: mediana y media (bytes)"
  find .lake/build -name "*.olean" -printf "%s\n" | sort -n | awk '{a[NR]=$1;s+=$1}END{print "n",NR,"mediana",a[int((NR+1)/2)],"media",s/NR}'
  echo "# disco de Windows (C:) se mide aparte, desde PowerShell"
} > "$OUT/disco_por_tipo.tsv"
M=BuildAid.D2
F=.lake/build/ir/BuildAid/D2.setup.json; O=.lake/build/lib/lean/BuildAid/D2.olean
{ echo "# prueba: borrar $F y volver a pedir lake build $M"
  echo "## antes"; stat -c '%n %s %Y' "$F" "$O"; sha256sum "$O"
  echo "## control: lake build $M sin cambios"; lake build "$M" 2>&1 | tail -1
  mv "$F" "$F.quitado"
  echo "## sin setup.json: lake build $M"; lake build "$M" 2>&1 | tail -1
  echo "## después"; stat -c '%n %s %Y' "$O"; sha256sum "$O"; ls "$F" 2>&1
  mv "$F.quitado" "$F"; echo "## restaurado"; ls -la "$F"
} > "$OUT/prueba_setup_json.txt" 2>&1
cat "$OUT/disco_por_tipo.tsv" "$OUT/prueba_setup_json.txt"
