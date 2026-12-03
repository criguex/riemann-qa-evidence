#!/bin/bash
# TC021 en war, con freno de memoria. Registro previo: prereg/TC021-war-freno-de-memoria.md (y TC021-alpoge-kernel-independiente.md).
# Copia de correr.sh con un solo tipo de cambio: los pasos de los revisores (n_, l4l_, l1_), el export (x_export) y
# leanchecker (l0_leanchecker) corren dentro de experiments/TC021/freno.py, que los para (código 75, INFRA) si el swap
# de WSL queda con menos de 2 GB libres durante 30 min seguidos. Los timeout, el orden y los demás pasos no cambian.
# El paso entorno también guarda read_ahead_kb y el SHA-256 de freno.py, y el paso resumen usa resumen_b.py.
# Uso, desde la raíz del repo:  bash experiments/TC021/correr_b.sh <lean/ de B1> <carpeta de evidencia> <herramientas> <carpeta de trabajo (exports)>
set -u
L=$(cd "$1" && pwd); mkdir -p "$2" "$4"; OUT=$(cd "$2" && pwd); H=$(cd "$3" && pwd); W=$(cd "$4" && pwd); REPO=$(pwd); E=$REPO/experiments/TC021
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
FR="python3 -I $E/freno.py --"
EXP=$H/lean4export/.lake/build/bin/lean4export; NANODA=$H/nanoda_lib/target/release/nanoda_bin; L4L=$H/lean4lean/.lake/build/bin/lean4lean
TEOS="riemannHypothesis riemannZeta_eq_zero_re LFunction_ne_zero_of_half_lt_re LFunction_eq_zero_re LFunction_eq_zero_re_of_isPrimitive"
: > "$OUT/codigos.txt"
paso() { local n=$1; shift; echo; echo "=== $n: $* ($(date -u +%T) UTC, RAM libre $(awk '/MemAvailable/{printf "%.1f GB", $2/1048576}' /proc/meminfo), disco libre $(df -h $W | tail -1 | awk '{print $4}'))"
  while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 3 ]; do echo "RAM < 3 GB: espero"; sleep 60; done
  /usr/bin/time -v -o "$OUT/$n.time" python3 -u "$REPO/experiments/B0/sellar.py" "$OUT/$n.tsv" -- "$@"; local c=$?
  echo "=== $n: código $c"; echo "$n $c" >> "$OUT/codigos.txt"; }
cfg() {  # cfg <export> > config de nanoda
  printf '{"export_file_path":"%s","use_stdin":false,"num_threads":4,"permitted_axioms":["propext","Classical.choice","Quot.sound"],"unpermitted_axiom_hard_error":true,"nat_extension":true,"string_extension":true,"print_success_message":true,"print_axioms":true,"pp_to_stdout":true}\n' "$1"; }
tres() {  # tres <etiqueta> <export>: nanoda, lean4lean y el kernel de Lean sobre el mismo export
  cfg "$2" > "$OUT/nanoda_$1.json"
  paso "n_$1" $FR timeout 12h "$NANODA" "$OUT/nanoda_$1.json"
  paso "l4l_$1" $FR bash -c "cd $H/lean4lean && timeout 24h lake env $L4L --import $2"
  paso "l1_$1" $FR bash -c "cd $H/lean4export && timeout 12h lake env lean --run $E/ReplayExport.lean $2"
}
paso entorno bash -c "date -u; uname -a; nproc; head -3 /proc/meminfo; df -h $L $W; cd $L && lean --version && sha256sum src/Main.lean; cat $H/herramientas.txt; sha256sum $E/mutate_export.py $E/mutar_export_flujo.py $E/ReplayExport.lean $E/KernelFixture.lean $E/freno.py; for d in /sys/block/sd*; do echo read_ahead_kb \$d \$(cat \$d/queue/read_ahead_kb); done"
paso al_dia bash -c "cd $L && lake build --no-build Main"
# K0: fixture (módulo propio fuera del árbol de Alpöge, con el mismo toolchain)
paso k0_preparar bash -c "rm -rf $W/fixture && mkdir -p $W/fixture && cd $W/fixture && cp $E/KernelFixture.lean . && printf 'name = \"fixture\"\n[[lean_lib]]\nname = \"KernelFixture\"\n' > lakefile.toml && cp $L/lean-toolchain . && lake build KernelFixture && lake env $EXP KernelFixture -- target wrong > $W/fixture.ndjson && python3 -I $E/mutate_export.py --input $W/fixture.ndjson --baseline-output $W/fixture.base.ndjson --output $W/fixture.mut.ndjson"
tres k0_base "$W/fixture.base.ndjson"
tres k0_mut "$W/fixture.mut.ndjson"
# X: export del cierre de los 5 teoremas
paso x_export $FR bash -c "cd $L && lake env $EXP Main -- $TEOS > $W/main5.ndjson && ls -l $W/main5.ndjson && wc -l < $W/main5.ndjson && sha256sum $W/main5.ndjson && grep -cE '^\{\"(thm|def|axiom|opaque|quot|inductive)\"' $W/main5.ndjson"
# K1: el export real mutado (riemannHypothesis con el valor de otro teorema)
paso k1_mutar python3 -I "$E/mutar_export_flujo.py" --input "$W/main5.ndjson" --baseline-output "$W/main5.base.ndjson" --output "$W/main5.mut.ndjson" --target riemannHypothesis --wrong LFunction_ne_zero_of_half_lt_re
tres k1_mut "$W/main5.mut.ndjson"
# Disco: base y mutante pesan lo mismo que el export; se guardan sus SHA-256 y se borran antes de seguir.
paso k1_limpiar bash -c "sha256sum $W/main5.base.ndjson $W/main5.mut.ndjson > $OUT/exports_mutados.sha256 && rm -f $W/main5.base.ndjson $W/main5.mut.ndjson"
# H1 a H3: la base. (main5.base.ndjson es main5.ndjson con riemannHypothesis movido al final: se revisa el original.)
tres base "$W/main5.ndjson"
# H4: leanchecker --fresh sobre los .olean
paso l0_leanchecker $FR bash -c "cd $L && timeout 24h lake env leanchecker --fresh Main"
paso guardar bash -c "if command -v zstd >/dev/null; then zstd -q -T4 -19 --rm $W/main5.ndjson -o $W/main5.ndjson.zst; else gzip -6 $W/main5.ndjson; fi; ls -l $W/main5.ndjson.*; sha256sum $W/main5.ndjson.*"
paso resumen python3 -I "$E/resumen_b.py" "$OUT"
