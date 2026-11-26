#!/bin/bash
# Prueba de humo de TC021 en la Mac mini (NO es una corrida registrada; se declara en el registro previo).
# Exporta con lean4export un fixture y un módulo chico que solo usa Mathlib, muta el export con mutate_export.py
# y lo reproduce en tres kernels: nanoda, lean4lean (--import) y el kernel de Lean (ReplayExport.lean).
# Uso: bash humo_macmini.sh <carpeta de herramientas> <proyecto de humo> <carpeta de salida> <carpeta con este script>
set -u
H=$1; P=$2; O=$3; S=$4
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
EXP=$H/lean4export/.lake/build/bin/lean4export
NANODA=$H/nanoda_lib/target/release/nanoda_bin
L4L=$H/lean4lean/.lake/build/bin/lean4lean
mkdir -p "$O"
ram() { "$H/ram_libre.sh"; }
esperar_ram() { while [ "$(ram | cut -d. -f1)" -lt 3 ]; do echo "RAM libre $(ram) GB < 3: espero 60 s"; sleep 60; done; }
medir() {  # medir <etiqueta> <carpeta> <comando...>: tiempo, RSS máximo y código, en $O/<etiqueta>.*
  local et=$1 dir=$2; shift 2
  esperar_ram
  echo "== $et (RAM libre $(ram) GB)"
  ( cd "$dir" && /usr/bin/time -l "$@" > "$O/$et.out" 2> "$O/$et.err" ); local c=$?
  echo "$c" > "$O/$et.code"
  local real rss
  real=$(awk '/ real /{print $1}' "$O/$et.err" | tail -1); rss=$(awk '/maximum resident set size/{print $1}' "$O/$et.err" | tail -1)
  printf '%s\tcodigo=%s\treal_s=%s\trss_max_b=%s\n' "$et" "$c" "$real" "$rss" | tee -a "$O/medidas.tsv"
}
nanoda_cfg() {  # nanoda_cfg <export> <estricto true|false> > config
  printf '{"export_file_path":"%s","use_stdin":false,"num_threads":4,"permitted_axioms":["propext","Classical.choice","Quot.sound"],"unpermitted_axiom_hard_error":%s,"nat_extension":true,"string_extension":true,"print_success_message":true}\n' "$1" "$2"
}
: > "$O/medidas.tsv"
{ date -u +%FT%TZ; uname -a; sysctl -n hw.ncpu hw.memsize; (cd "$P" && lean --version && lake --version)
  for r in lean4export nanoda_lib lean4lean comparator; do echo "$r $(git -C "$H/$r" rev-parse HEAD) $(git -C "$H/$r" status --porcelain | tr '\n' ' ')"; done
  shasum -a 256 "$EXP" "$NANODA" "$L4L" "$H/comparator/.lake/build/bin/comparator" "$S/mutate_export.py" "$S/ReplayExport.lean"; } > "$O/entorno.txt" 2>&1

# 1. Exports
medir export_fixture "$P" sh -c "lake env $EXP Fixture -- target wrong > $O/fixture.ndjson"
medir export_humo "$P" sh -c "lake env $EXP Humo -- humo_rh_iff humo_zeta_dos > $O/humo.ndjson"
# 2. Mutantes del export (el original con target/wrong y el generalizado sobre Humo)
rm -f "$O"/fixture.base.ndjson "$O"/fixture.mut.ndjson "$O"/humo.base.ndjson "$O"/humo.mut.ndjson
medir mutar_fixture "$O" python3 -I "$S/mutate_export.py" --input fixture.ndjson --baseline-output fixture.base.ndjson --output fixture.mut.ndjson
medir mutar_humo "$O" python3 -I "$S/mutate_export.py" --input humo.ndjson --baseline-output humo.base.ndjson --output humo.mut.ndjson --target humo_rh_iff --wrong humo_zeta_dos
# 3. Tres kernels sobre base y mutante
for x in fixture.base fixture.mut humo.base humo.mut; do
  nanoda_cfg "$O/$x.ndjson" true > "$O/nanoda_$x.json"
  medir "nanoda_$x" "$O" "$NANODA" "$O/nanoda_$x.json"
  medir "lean4lean_$x" "$H/lean4lean" lake env "$L4L" --import "$O/$x.ndjson"
  medir "leankernel_$x" "$H/lean4export" lake env lean --run "$S/ReplayExport.lean" "$O/$x.ndjson"
done
for f in "$O"/*.ndjson; do printf '%s\t%s bytes\t%s líneas\n' "$(basename "$f")" "$(wc -c < "$f" | tr -d ' ')" "$(wc -l < "$f" | tr -d ' ')"; done > "$O/tamanos.tsv"
cat "$O/tamanos.tsv"
