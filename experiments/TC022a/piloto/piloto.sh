#!/bin/bash
# Piloto de TC022a (no registrado; se declara): compila Mathlib desde la fuente durante $1 segundos y mide.
set -u
export PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
P=~/Projects/tc022a-piloto; DUR=${1:-600}; OUT=$P/medidas; mkdir -p $OUT
cd $P
for p in .lake/packages/*; do git -C $p clean -ffdxq; done
export XDG_CACHE_HOME=$P/xdg MATHLIB_CACHE_DIR=$P/xdg/mathlib LAKE_CACHE_DIR= LAKE_NO_CACHE=1 LAKE_ARTIFACT_CACHE=false
echo "epoch,carga1,swap_usado_mb,libre_pct,disco_libre_kb,oleans,lean_procs,lean_rss_kb" > $OUT/recursos.csv
T0=$(date +%s); echo $T0 > $OUT/t0
( while [ ! -e $OUT/fin ]; do
   echo "$(date +%s),$(sysctl -n vm.loadavg | awk '{print $2}'),$(sysctl vm.swapusage | awk '{print $7}' | tr -d M),$(memory_pressure | awk '/free percentage/{print $5}' | tr -d %),$(df -k ~ | tail -1 | awk '{print $4}'),$(find .lake -name '*.olean' | wc -l | tr -d ' '),$(pgrep -x lean | wc -l | tr -d ' '),$(ps -axo rss,comm | awk '$2 ~ /\/lean$|^lean$/{s+=$1} END{print s+0}')" >> $OUT/recursos.csv
   sleep 15; done ) &
python3 -u ~/Projects/riemann-qa-evidence-tc018/experiments/B0/sellar.py $OUT/build.tsv -- lake build --no-cache Statements > $OUT/build.out 2>&1 &
L=$!
while [ $(( $(date +%s) - T0 )) -lt $DUR ] && kill -0 $L 2>/dev/null; do sleep 5; done
pkill -INT -f "lake build --no-cache Statements"; sleep 10; pkill -f "lake build --no-cache Statements"
touch $OUT/fin; wait
du -sk .lake/packages/*/.lake > $OUT/du.txt
echo PILOTO_FIN
