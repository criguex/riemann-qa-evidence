# Pruebas de humo de la fase con build (Mac mini, 2026-11-25)

No son corridas registradas: son lo que se vio **antes** de registrar TC017, TC019, TC020 y TC021, y está declarado en cada registro previo («Ya visto antes de registrar»). Se copiaron tal cual de la Mac mini (`~/Projects/fase-build-humo/`), sin recibo de `tools/evidencia.py`.

- `experiments/TC021/humo/`: `medidas.tsv` (tiempo y RSS de cada paso de `humo_macmini.sh`; las filas `leankernel_*` son de la primera versión de `ReplayExport.lean`, que no compilaba con v4.33.1, y las `leankernel2_*` de la adaptada), `tamanos.tsv` y `entorno.txt` (versiones y SHA-256 de las herramientas).
- `experiments/TC019/humo/`: Comparator sobre el desafío de juguete (`config_ok.json`, aceptado; `config_untercio.json`, rechazado) y `precompilar.log` (las trampas y desafíos de `generar.py` compilan).
- `experiments/TC017/humo/axiomas-entorno-juguete.json`: `axiomas-entorno` sobre el módulo de juguete `TrampaUsa` (los controles K1 y K2).
- `experiments/TC020/dependientes-arbol-alpoge.json`: `dependientes.py` sobre el árbol de alpo.ge (profundidad y cierre inverso de 304 candidatos).
