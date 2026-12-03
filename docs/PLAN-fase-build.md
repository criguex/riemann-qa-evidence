English: [PLAN-fase-build.en.md](PLAN-fase-build.en.md)

# Plan de corrida · Fase con build (TC017, TC019, TC020 y TC021)

Escrito el 2026-11-25, mientras B1 sigue en war (le faltaban unas 33 h). Lo escribe un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. Los tiempos salen de las pruebas de humo en la Mac mini (declaradas en cada registro previo) y de B0; donde dice «estimo» es una extrapolación, no una medida.

Registros previos (commit `ef41bfd`, antes de correr nada sobre el build): [TC017](../prereg/TC017-alpoge-axiomas.md) · [TC019](../prereg/TC019-alpoge-comparator.md) · [TC020](../prereg/TC020-alpoge-trampas-en-el-fondo.md) · [TC021](../prereg/TC021-alpoge-kernel-independiente.md). Versión en Gherkin: `features/alpoge/11` a `14`.

## Quién hace qué

| Máquina | Tiene | Corre |
|---|---|---|
| **war** (WSL, 12 hilos, 30 GB visibles) | El build B1 (cuando termine) | TC017 (A1, A2, A3), TC021, TC019-b y TC020. Todo lo que lee los `.olean` de Alpöge o necesita mucha RAM |
| **Mac mini** (M2 Pro, 16 GB, ~25 GB libres, compartida con otro agente) | Las herramientas instaladas y probadas (`~/Projects/fase-build-herramientas`), Mathlib `0df444a` con caché (copia de TC018) y desde la fuente (TC022a/B), y el árbol de alpo.ge (`alpoge-arbol/`, verificado) | TC017-macmini (H6 y los controles K1 y K2) y TC019-a (trampas S1 a S9). Lo que solo necesita Mathlib |

**Por qué lo pesado no va a la Mac mini:** en la prueba de humo, la RAM de cada revisor creció con el export (nanoda 0,74 GB, lean4lean 0,74 GB y el kernel de Lean 2,0 GB para 52 688 declaraciones). Para el cierre de `Main` (estimo 1 a 1,5 millones de declaraciones) eso da unos 20 GB por revisor: no cabe en 16 GB compartidos. Y lean4export tiene que correr donde están los `.olean`. Por eso **no hace falta llevar el export de war a la Mac mini**. Si se quisiera (para otro revisor), el export del cierre pesaría de 10 a 14 GB (de 7 a 9 KB por declaración, medido) y comprimido con `zstd` de 1 a 3 GB (estimo).

## Orden

1. **Ya, sin esperar a B1 (Mac mini):** TC017-macmini y TC019-a. No tocan el build de Alpöge.
2. **Cuando B1 termine, en war:** primero el resumen de B1 (su `RESULTADOS.md`; TC017 a TC021 corren solo si H1 y H2 dieron PASS). Después:
   1. Instalar las herramientas (`herramientas.sh`) y copiar `landrun`.
   2. **TC017** (el más barato y el más decisivo).
   3. **TC021** (mide el tamaño del export que TC019-b va a necesitar en memoria).
   4. **TC019-b**.
   5. **TC020**, al final, porque arma copias del árbol.
3. Antes de cada paso pesado: RAM libre ≥ 3 GB (los scripts esperan solos) y disco de C: por encima del freno de B1 (30 GB).

## Tiempo y disco estimados

| Paso | Dónde | Tiempo (estimo) | Disco | De dónde sale |
|---|---|---|---|---|
| TC017-macmini: H6 (dos recorridos de todo Mathlib) y K1-K2 | Mac mini | 15 a 30 min | < 0,5 GB (volcados comprimidos) | El juguete de 125 477 constantes tardó 31 s y usó 0,81 GB; Mathlib tiene 771 134 |
| TC019-a: 9 corridas de Comparator | Mac mini | 20 a 40 min | < 0,5 GB | Juguete: 201 s aceptado y 128 s rechazado, 5,9 GB de RSS |
| Herramientas en war | war | 5 a 10 min (más rustup) | ~1,5 GB | `herramientas.sh` en la Mac mini: 70 s sin rustup |
| TC017 en war | war | 1 a 3 h | < 1 GB | Cada paso importa `Main` (175 187 módulos): su costo es el de compilar `Main`, que da el log de B1 |
| TC021 | war | 4 a 10 h | hasta 3 × el export durante K1 (base y mutante se borran al terminar K1): **30 a 60 GB** pico | Prueba de humo (registro previo) y TC011 L2 |
| TC019-b: base, M1 a M5, C1, C2 | war | 6 a 15 h | < 1 GB (Comparator guarda los exports en memoria) | Cada corrida exporta el cierre de la solución (30 a 90 min); la base además pasa por dos kernels |
| TC020: T1, T2, T3 | war | 2 a 3 h por trampa: 6 a 9 h | ~1 a 2 GB por copia (los `.trace` propios, ~0,8 GB, y lo recompilado) | `dependientes.py`: R = 59 (T1, T2) y 402 (T3); B0: 10,45 s de CPU por módulo |
| **Total en war** | | **18 a 37 h** | pico de 30 a 60 GB (TC021) | |

**Riesgo de memoria en war:** TC019-b (Comparator guarda el export entero como texto) y los revisores de TC021 pueden pasar de 30 GB. Si un paso muere por memoria, se declara como INFRA y se le pregunta a Cristian si sube la memoria de WSL (`.wslconfig`, `memory=56GB`) antes de repetir con otro id.

## Comandos

Todos desde la raíz del repo, con el registro previo ya commiteado (lo exige `tools/evidencia.py`). Cada corrida deja recibo en `evidence/<id>/`.

### 1 · Mac mini (ya)

```bash
ssh cris@100.100.36.82
cd ~/Projects/riemann-qa-evidence && git fetch && git checkout <rama con este commit>   # o un clon propio, como en TC022a
H=~/Projects/fase-build-herramientas
# TC017-macmini: H6 (caché contra fuente) y controles K1-K2. Lee las copias de TC018 y TC022a sin tocarlas.
python3 tools/evidencia.py --id TC017-macmini --salida evidence/TC017-macmini --prereg prereg/TC017-alpoge-axiomas.md \
  --entrada experiments/TC017/correr_macmini.sh --entrada experiments/TC017/resumen.py \
  --entrada experiments/TC017/axiomas-entorno/AxiomasEntorno.lean --entrada experiments/B0/sellar.py \
  --resultado evidence/TC017-macmini/TC017-macmini.json -- \
  bash experiments/TC017/correr_macmini.sh evidence/TC017-macmini $H
# TC019-a: trampas S1 a S9 (sin sandbox: fake-landrun)
python3 tools/evidencia.py --id TC019-a --salida evidence/TC019-a --prereg prereg/TC019-alpoge-comparator.md \
  --entrada experiments/TC019/correr_a.sh --entrada experiments/TC019/generar.py --entrada experiments/TC019/resumen.py \
  --resultado evidence/TC019-a/TC019-a.json -- \
  bash experiments/TC019/correr_a.sh evidence/TC019-a $H
```

### 2 · war, cuando B1 termine

```bash
L=/home/nse/alpoge_build/lean          # el árbol de B1
H=$HOME/fase-build-herramientas        # herramientas, fuera del árbol
W=$HOME/fase-build-trabajo             # exports y copias de TC020
cd <clon del repo en war>
# 0. ¿B1 quedó al día? (si no sale 0, no se sigue)
(cd $L && lake build --no-build Main)
# 1. Herramientas (lean4export, comparator, lean4lean, nanoda, axiomas-entorno; landrun si hay Go)
LEAN_NUM_THREADS=4 bash experiments/TC021/herramientas.sh $H .
#    landrun sin Go en war: copiar el binario estático compilado en la Mac mini (SHA-256 9cfde39a…0f1e)
scp cris@100.100.36.82:Projects/fase-build-herramientas/landrun-linux-amd64 $H/ && sha256sum $H/landrun-linux-amd64
# 2. TC017
python3 tools/evidencia.py --id TC017 --salida evidence/TC017 --prereg prereg/TC017-alpoge-axiomas.md \
  --entrada experiments/TC017/correr.sh --entrada experiments/TC017/resumen.py --entrada experiments/TC017/Axiomas5.lean \
  --entrada experiments/TC017/axiomas-entorno/AxiomasEntorno.lean --entrada experiments/TC011-lean/guardian.py \
  --resultado evidence/TC017/TC017.json --resultado evidence/TC017/a2.json -- \
  bash experiments/TC017/correr.sh $L evidence/TC017 $H evidence/B1/build.tsv.gz
# 3. TC021
python3 tools/evidencia.py --id TC021 --salida evidence/TC021 --prereg prereg/TC021-alpoge-kernel-independiente.md \
  --entrada experiments/TC021/correr.sh --entrada experiments/TC021/resumen.py --entrada experiments/TC021/mutate_export.py \
  --entrada experiments/TC021/mutar_export_flujo.py --entrada experiments/TC021/ReplayExport.lean --entrada experiments/TC021/KernelFixture.lean \
  --resultado evidence/TC021/TC021.json -- \
  bash experiments/TC021/correr.sh $L evidence/TC021 $H $W
# 4. TC019-b (landrun y, si existe, systemd-run --user)
python3 tools/evidencia.py --id TC019-b --salida evidence/TC019-b --prereg prereg/TC019-alpoge-comparator.md \
  --entrada experiments/TC019/correr_b.sh --entrada experiments/TC019/generar.py --entrada experiments/TC019/resumen.py \
  --resultado evidence/TC019-b/TC019-b.json -- \
  bash experiments/TC019/correr_b.sh $L evidence/TC019-b $H
# 5. TC020, una trampa por corrida; la copia $W/T<n> se borra al terminar cada una
for T in T1 T2 T3; do
  python3 tools/evidencia.py --id TC020-$T --salida evidence/TC020-$T --prereg prereg/TC020-alpoge-trampas-en-el-fondo.md \
    --entrada experiments/TC020/correr.sh --entrada experiments/TC020/sembrar.py --entrada experiments/TC020/dependientes.py \
    --entrada experiments/TC020/resumen.py --resultado evidence/TC020-$T/TC020-$T.json -- \
    bash experiments/TC020/correr.sh $L evidence/TC020-$T $H $T $W
  rm -rf $W/$T $W/$T-guardian-tmp $W/$T-esc
done
```

Antes de TC020, rehacer la estimación de R con los tiempos reales: `python3 -I experiments/TC020/dependientes.py --src $L/src --json /tmp/dep.json --b1 evidence/B1/build.tsv.gz --modulo <módulo>` (es solo lectura).

## Lo que queda abierto

- **con-leche y con-ron** (Lean FRO, octubre de 2026) no están en este plan: vienen con versiones de Lean posteriores a v4.33.1 y no comprobé si leen el export de v4.33.0 (formato 3.1.0). Sería TC021-c.
- **Comparator sin sandbox en la Mac mini** (TC019-a): declarado. En war, `landrun` no se probó (es de Linux; se compiló cruzado y no se ejecutó).
- **El export de todo el entorno de `Main`** (lo que haría falta para comparar con «1 484 729 declaraciones») no está en el plan: el de todo Mathlib ya puso a la Mac mini a usar swap.

## Decisión del 27-nov: caché de Mathlib

TC017 en war usa la **caché oficial de Mathlib**, igual que B1. Lo decidió Cristian después de ver H6 de TC017-macmini-b: una sola diferencia de axiomas, en un lema auxiliar privado (`…sPolynomial_decomposition._simp_1_2`), y ninguna en las constantes públicas. Si TC017 encuentra un axioma inesperado en un auxiliar de Mathlib, se repite esa constante contra `~/Projects/tc022a-lean/B` en la Mac mini antes de concluir. Ver FINDINGS, «Decisiones de Cristian», y la nota final de `experiments/TC017/RESULTADOS.md`.

## Infraestructura de war, 27-nov (aprobado por Cristian)

- **Windows Update en pausa hasta el 2026-12-04** (`HKLM\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings`, claves `Pause*`; antes no había ninguna pausa). Así un reinicio automático no corta B1 ni la fase final. Al terminar la fase se puede quitar la pausa desde Configuración.
- **Memoria de WSL: 48 GB** (`C:\Users\criguex\.wslconfig`, `[wsl2] memory=48GB`; antes no había archivo y WSL usaba la mitad, unos 30 GB). Hace falta para TC019-b, porque Comparator guarda el export entero en memoria. **Se aplica al reiniciar WSL**: se hace con `wsl --shutdown` solo cuando B1 haya terminado y su evidencia esté a salvo, nunca antes.

## Estado al 30-nov: TC017 hecho

- **TC017 corrió en war sobre B1-b y cuenta TC017-c** (`experiments/TC017/RESULTADOS.md`). Hicieron falta tres corridas: la herramienta `axiomas-entorno` tenía dos cuellos de botella que solo aparecieron con `Main` (FINDINGS F22 y F23), arreglados en copias con su registro previo (`prereg/TC017-b-war-…` y `TC017-c-war-…`). Tiempo de TC017-c: 2,6 h (el plan estimaba 1 a 3 h).
- El comando del §2.2 pasa `evidence/B1/build.tsv.gz`, que no existe: se usó `evidence/B1/B1-b/build.tsv.gz`. Para TC020, lo mismo con `--b1` de `dependientes.py`.
- Antes de cada paso pesado: `read_ahead_kb` del disco de WSL en 128 (viene en 8 192; con eso importar `Main` tarda 59 min en vez de 7) y la **memoria comprometida** de Windows, no solo la física (ver `docs/TRASPASO.md`).
- Lo siguiente es **TC019-b**.
