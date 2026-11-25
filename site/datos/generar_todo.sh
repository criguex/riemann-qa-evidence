#!/usr/bin/env bash
# Regenera todos los datos de site/ y escribe site/datos/SHA256SUMS.txt.
# Correr desde cualquier carpeta: bash site/datos/generar_todo.sh
# Verificar después: cd site/datos && sha256sum -c SHA256SUMS.txt
set -euo pipefail
PY="${PY:-/home/user/venv-rh/bin/python}"
DATOS="$(cd "$(dirname "$0")" && pwd)"
cd "$DATOS/../.."
for g in generar_ceros generar_musica generar_paisaje generar_lehmer; do
  nice -n 10 "$PY" -I "site/datos/$g.py"
done
# El marcador: si existe datos/tc_resultados.json (resultados de TC-001…TC-012), se incorpora
if [ -f site/datos/tc_resultados.json ]; then
  "$PY" -I site/datos/generar_marcador.py --tc site/datos/tc_resultados.json
else
  "$PY" -I site/datos/generar_marcador.py
fi
# Estación 8: resultados de TC013 a TC016, TC018, TC023 y B0 sobre la prueba de Alpöge, B1 y la nota
"$PY" -I site/datos/generar_alpoge.py
cd "$DATOS"
EXTRA=""
[ -f tc_resultados.json ] && EXTRA="tc_resultados.json"
sha256sum ceros.json musica.json paisaje.json lehmer.json marcador.json alpoge.json ../descargas/paisaje_zeta.stl $EXTRA \
  _comun.py generar_ceros.py generar_musica.py generar_paisaje.py generar_lehmer.py generar_marcador.py generar_alpoge.py generar_todo.sh \
  > SHA256SUMS.txt
cat SHA256SUMS.txt
