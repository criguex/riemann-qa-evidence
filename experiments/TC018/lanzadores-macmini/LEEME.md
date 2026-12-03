# Lanzadores de la Mac mini (copia)

Estos scripts vivían fuera del repo, en `~/Projects/` de la Mac mini, y lanzaron las corridas registradas con `tools/evidencia.py` envolviendo a `asciinema rec`, que a su vez corre `correr.sh` (o `correr_b.sh`). Se copian aquí después de correr, sin cambios, para que se vea exactamente qué se ejecutó: el comando de cada recibo (`evidence/*/*.run.json`, campo `comando`) sale de ellos. No son entradas de ningún recibo.

- `lanzar-TC018-y-TC023.sh` y su `.log`: TC018 (código 1, ver `../RESULTADOS.md`) y TC023 (código 0), uno detrás del otro.
- `lanzar-TC018-b.sh` y su `.log`: la repetición TC018-b (código 0).
