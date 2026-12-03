# Prueba TC022a-L · ¿Los 11 módulos de TC022a, elaborados en Linux x86_64, salen iguales a la caché o a la Mac mini?

Registrado el 2026-11-27, antes de correr. Después de TC022a, TC022a-x, TC022a-x-b y TC022a-y (Mac mini) y de los ensayos que se declaran abajo.

Uso de IA: lo diseña y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## La pregunta

TC022a encontró que la caché oficial de Mathlib `0df444a` y un build propio en la Mac mini (macOS arm64) difieren en 10 `.olean.private` y 11 `.ilean`: lemas auxiliares privados con otra numeración. En la Mac mini el resultado es determinista (11 elaboraciones por módulo, con 1 a 64 hilos, todas iguales al build de la Mac mini y ninguna a la caché). La lectura, sin probar, fue que la diferencia viene del lado del CI de Mathlib. El CI de Mathlib compila en Linux x86_64. **¿Si elaboro esos 11 módulos en Linux x86_64, salen iguales a la caché o iguales a la Mac mini?**

## Lo que ya vi (se declara)

- Todo lo de TC022a y sus exploratorias ([RESULTADOS](../experiments/TC022a/RESULTADOS.md)). Los SHA-256 de la caché (A) y de la Mac mini (B), por módulo y extensión, están en `evidence/TC022a-x-b/distintos.json` y `controles.json`; son los que usa la comparación.
- **Ensayos en guerra (27-nov, antes de este registro, borrados después):**
  - Instalé elan 4.4.0 y Lean v4.33.1 en `~/.elan` de guerra (3,0 GB; `~/tc022al/instalar-elan.log`). `lean --version`: `4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3…`, el mismo githash que la cabecera de los `.olean` de TC022a.
  - `preparar.py` (clones de profundidad 1 de los 9 paquetes): los 9 quedan en su commit y limpios; mathlib ocupa 152 MB.
  - `lake exe cache get Mathlib.Logic.Basic`: compila el ejecutable `cache` (26 trabajos) y baja 70 archivos en 18 s.
  - Borré los artefactos de `Mathlib/Logic/Basic` y corrí `lake build -v Mathlib.Logic.Basic` sin `--no-cache`: Lake compiló **solo** ese módulo («Built», 1 s) y repitió los 69 de su cierre («Replayed»), sin bajar nada. Las 6 extensiones salieron **iguales a la caché**, dos veces, y el `depHash` de la traza también. `Logic/Basic` fue idéntico en TC022a entre la caché y la Mac mini, así que esto no dice nada sobre los 11; sí dice que el método funciona.
  - El comando de `lean` que corre Lake (de la traza con `-v`): `LEAN_PATH=… lean <mathlib>/Mathlib/Logic/Basic.lean -o …/Basic.olean -i …/Basic.ilean -c …/Basic.c --setup …/Basic.setup.json --json`, el mismo que usó TC022a-x en la Mac mini.
  - `correr.sh` entero, con `Logic/Basic` y `Logic/Relation` en lugar de los 12 módulos y otra carpeta, dentro de `script -T`: los 9 pasos corrieron; `comparar` dio 1 porque esos dos módulos no están en los datos de la Mac mini (como debía). Después cambié el paso `disco` (`du` por carpeta, porque `du -sk` de carpetas anidadas no las imprime).
  - El cierre de imports dentro de Mathlib (`cierre.py`, sobre la fuente): de 330 a 1 719 módulos por módulo, 2 119 entre los 12. Dentro de esos cierres hay 4 de los módulos distintos: `ContDiff/FaaDiBruno` importa `Alternating/Basic`; `IteratedDeriv/FaaDiBruno` importa los dos anteriores; `WSeq/Relation` importa `WSeq/Basic`; `MonomialOrder` importa `MvPolynomial/Rename`. **Ninguno con `import all`.** Mathlib `0df444a` usa el sistema de módulos (`module`, `public import`).
- El disco: C: tenía 15,26 GB libres al recibir el encargo; 14,78 GB antes de instalar; 13,20 GB después de los ensayos. El disco de WSL no se encoge: lo que crece no se devuelve.

## Qué se hace

En guerra (Windows con WSL Ubuntu 24.04, i7-12650H, 16 hilos, WSL con 7,6 GB de RAM; usuario `cris`), lanzado como tarea programada de Windows (`conhost.exe --headless wsl.exe -u cris -e bash -l ~/tc022al/lanzar_guerra.sh TC022a-L tc022a-linux`, `ExecutionTimeLimit` 0, sesión interactiva de `criguex`) sobre un clon del `git bundle` de la rama. `experiments/TC022a-L/lanzar_guerra.sh` corre `correr.sh` dentro de `tools/evidencia.py`, con la terminal grabada con `script -T` (en guerra no hay asciinema; como B0). Cada paso se sella con `experiments/B0/sellar.py`.

1. **`preparar`:** proyecto nuevo en `~/tc022al/w/proy` con el `lakefile.toml`, el `lake-manifest.json` y el `lean-toolchain` de `lean-tc022a/` (los de TC022a: Lean v4.33.1, Mathlib `0df444a360ea…`), y clones de profundidad 1 de los 9 paquetes en su commit (`preparar.py`). Si la carpeta ya existe, falla.
2. **`cache_get`:** `lake exe cache get` con los 12 módulos (los 11 y el control). Baja de la caché oficial solo esos módulos y su cierre de imports, no la caché entera: el disco de guerra es escaso. Es la misma caché, por módulo (lo comprueba C0).
3. **`cierre`:** cierre de imports de cada módulo y cuáles de los 10 distintos están en él (`cierre.py`).
4. **`reelaborar`** (`reelaborar_l.py`), módulo por módulo, en este orden: los 11 de TC022a (`Algebra/Homology/BifunctorHomotopy`, `Algebra/MvPolynomial/Rename`, `Analysis/Calculus/ContDiff/FaaDiBruno`, `Analysis/Calculus/IteratedDeriv/FaaDiBruno`, `Analysis/Normed/Module/Alternating/Basic`, `CategoryTheory/GuitartExact/VerticalComposition`, `Computability/PartrecCode`, `Data/WSeq/Basic`, `Data/WSeq/Relation`, `RingTheory/MvPolynomial/MonomialOrder`, `Tactic/NormNum/Ineq`) y el control `Algebra/Homology/Bifunctor` (idéntico en TC022a y en las 6 repeticiones de TC022a-x/x-b). Para cada uno:
   - hashea y copia todos los archivos `lib/lean/M.*` e `ir/M.*` de la caché, y lee el `depHash` de su `.trace`;
   - **2 repeticiones:** borra todos esos archivos y corre, desde el proyecto,
     `env -i HOME PATH LANG=C.UTF-8 USER XDG_CACHE_HOME=~/tc022al/w/xdg LEAN_NUM_THREADS=2 LAKE_ARTIFACT_CACHE=false lake build -v Mathlib.X.Y`
     (sin `--no-cache`: las dependencias quedan las de la caché y Lake solo compila M). Guarda el log entero (`builds/*.log.gz`), hashea las salidas y las copia;
   - una repetición es **válida** si `lake` sale con 0, compila exactamente M (una sola línea «Built», la de M), no hay líneas de descarga y todas las salidas son posteriores al borrado;
   - al final vuelve a poner los archivos de la caché y comprueba sus hashes, para que los módulos siguientes lean la caché.
5. **`comparar`** (`comparar_l.py`): las 6 extensiones de TC022a-x (`.olean`, `.olean.server`, `.olean.private`, `.ilean`, `.c`, `.ir`) de cada repetición contra la caché bajada en Linux, contra la caché que bajó la Mac mini (A) y contra el build de la Mac mini (B).
6. **`hashes`** de todas las copias y **`disco`**.

Vigía cada 15 s: disco libre de C: (en `/mnt/c`), disco usado de WSL, memoria disponible, carga y procesos `lean` (`recursos.csv`). **Freno:** si C: baja de 4 GB libres, escribe `freno.txt`, interrumpe `lake`, `lean` y `cache`, y no corre ningún paso más.

## Predicciones

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| C0 · control | La caché bajada en Linux es la misma que bajó la Mac mini: las 6 extensiones de los 12 módulos | Igual | 0,95 |
| V · control | Las 24 repeticiones son válidas (código 0, solo se compila M, nada bajado, salidas nuevas) y la caché queda restaurada | PASS | 0,9 |
| K · control | `Algebra/Homology/Bifunctor`: las 6 extensiones, en las 2 repeticiones, iguales a la caché y a la Mac mini | Igual | 0,9 |
| P | En los 11 módulos, las extensiones que eran iguales en TC022a (`.olean`, `.olean.server`, `.c`, `.ir`, y el `.olean.private` de `NormNum/Ineq`) salen iguales a las dos en cada repetición | Igual | 0,9 |
| D | En Linux es determinista: las 2 repeticiones de cada módulo dan lo mismo en las 6 extensiones | Igual | 0,85 |
| T | El `depHash` de la traza de Lake de cada repetición es el de la caché (Lake ve las mismas entradas que en el CI) | Igual en los 12 | 0,85 |
| **L1** | En las 21 extensiones distintas de TC022a (10 `.olean.private` y 11 `.ilean`), las repeticiones en Linux salen… | **iguales a la caché**, en los 11 módulos | **0,55** |
| | | iguales a la Mac mini, en los 11 | 0,25 |
| | | otra cosa (mezcla entre módulos, o distintas de las dos) | 0,20 |
| M · medición | Disco: C: libre no baja de 8 GB (el freno no salta) | Sí | 0,8 |
| M · medición | Tiempo de la corrida entera | Menos de 60 min | 0,85 |

Por qué creo que L1 sale «igual a la caché»: con el sistema de módulos, y sin `import all` de ninguno de los distintos, lo que lee cada módulo de sus importaciones son los `.olean` públicos, que son idénticos byte a byte en la caché y en la Mac mini. Lean es la misma versión. Lo que queda distinto entre el CI y la Mac mini es la plataforma (binario de `lean`, `.olean` de `Init`/`Std`/`Lean` del toolchain, `libc`, el asignador de memoria, páginas de 16 KB en macOS arm64 frente a 4 KB en Linux x86_64) y cómo arma el CI. La confianza es baja porque no sé qué mecanismo numera los `_simp_1_N` distinto, y porque el CI puede compilar con opciones o un orden que aquí no reproduzco.

## Regla: qué significa cada resultado

Por módulo, sobre sus extensiones distintas en TC022a: «= caché» si las 2 repeticiones dan lo de la caché en todas; «= Mac mini» si dan lo de B en todas; «ninguna» si no dan ni lo uno ni lo otro en ninguna; «mixto» en otro caso. Global (L1):

- **Los 11 «= caché»:** la diferencia es **de plataforma**: Linux x86_64 reproduce la caché y macOS arm64 no, con el mismo Lean, las mismas fuentes y las mismas entradas públicas. No dice qué parte de la plataforma.
- **Los 11 «= Mac mini»:** **no es la plataforma**. Es otra cosa del lado del CI: versiones, opciones, cómo arma el build (orden, carga, compilación incremental) u otra cosa. T ayuda a leerlo: si el `depHash` es el de la caché, las opciones y entradas que ve Lake son las mismas.
- **Los 11 «ninguna»:** Linux da un tercer resultado; ni la plataforma sola ni la Mac mini explican la caché.
- **Mixto:** se reporta por módulo. Los 4 módulos cuyo cierre incluye otro de los distintos (arriba) se leen con más cuidado: en la Mac mini se elaboraron sobre las dependencias de B y aquí sobre las de la caché. Sin `import all` no debería importar, pero no lo comprobé.
- **Si D falla** en un módulo (las 2 repeticiones difieren), ese módulo es «no determinista en Linux» y no cuenta para «= caché» ni para «= Mac mini».

**La corrida es válida** si C0, V y K pasan. Si C0 falla (la caché que se baja depende de la plataforma), L1 se compara contra la caché bajada en Linux y se declara. Si una corrida sale mal por un error del proceso, se repite con otro id (`TC022a-L-b`), con registro propio, y se anota en `experiments/G2/corridas-repetidas.tsv`. Nunca se mueven archivos de un recibo.

## Presupuesto

Disco: la caché del cierre (2 119 módulos de Mathlib, ≈ 24 % de los 8 691), estimada en 2 a 3 GB, más ≈ 0,2 GB de fuentes y caché comprimida; el toolchain (3,0 GB) ya está. RAM: un `lean` a la vez con 2 hilos (WSL tiene 7,6 GB). Tiempo: de 20 a 40 minutos.

## Al terminar

Se borra en guerra el proyecto (`~/tc022al/w`: fuentes, caché, copias) y el clon del repo, después de traer la evidencia a la MacBook. Queda en `~/tc022al` solo lo que sirve para repetir sin Mathlib: los scripts, `hashes_copias.sha256`, `reelaborar.json` y `veredictos.json`. Se borra la tarea programada. El toolchain se desinstala (`elan toolchain uninstall`), para que el espacio quede libre dentro de WSL.

## Qué NO dice

- Si sale «= caché», dice que **una** máquina Linux x86_64 reproduce la caché; no que el CI de Mathlib haya usado esta configuración, ni qué parte de la plataforma decide (el binario, los `.olean` del toolchain, la `libc`, el tamaño de página u otra cosa).
- WSL no es una Linux nativa: el kernel es de Microsoft (6.18, WSL2). Para Lean es Linux x86_64, pero no lo comprobé contra una máquina nativa.
- Elaborar un módulo solo, sobre la caché, no reproduce un build completo del CI (orden, carga, procesos en paralelo).
- Que una de las dos versiones de los lemas auxiliares esté bien o mal: no se corre el kernel. Los tipos públicos ya eran iguales (TC022a).
- Nada sobre la prueba de Alpöge ni sobre RH.
