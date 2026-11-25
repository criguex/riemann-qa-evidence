# Prueba TC011-datos · Integridad de la evidencia: manifiesto SHA-256 y raíz de Merkle

Registrado el 2026-11-25, antes de escribir `tools/merkle.py`, `verificar.py` y el script de mutantes, y antes de correr cualquiera de ellos.

Uso de IA: este registro, las predicciones y el código los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente, no de una corrida; por eso se ponen a prueba.

## Qué se revisa

Parte «de datos» del caso TC-011 del plan externo, con la corrección DEF-15 de [REVISION.md](../plan-externo/v1.0/REVISION.md): el plan pide cambiar 1 byte de un `.olean` y que nanoda falle, pero el cambio de bytes lo atrapa el **manifiesto SHA-256**, no el verificador de Lean. Aquí se prueba solo ese guardián, sobre los datos del repo. La parte de Lean (axioma falso, `#print axioms`) la hace otro agente en `TC011-lean`.

Guardianes bajo prueba:

| Guardián | Qué mira |
|---|---|
| G-merkle | `tools/merkle.py verificar`: cada archivo de `evidence/`, `experiments/`, `prereg/` y `plan-externo/` contra el manifiesto, y la raíz de Merkle recalculada contra la publicada |
| G-sumas | `SHA256SUMS*.txt` y `*.sha256` que ya existen en el repo (el del plan, el de la instalación de Lean, los de la prueba A) |
| G-recibos | cada `*.run.json` de `evidence/`: hashes de sus salidas, entradas y resultados, y que su registro previo exista |

Los tres corren dentro de `verificar.py`; el script de mutantes los llama por separado para saber quién atrapó qué.

## Entradas fijadas

- Árbol real del repo en el commit de la corrida (se copia a un directorio temporal; **los mutantes nunca tocan los archivos reales**). El recibo guarda el commit y los hashes.
- `plan-externo/v1.0/riemann_hypothesis_test_suite.md`, SHA-256 `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c`.
- `tools/evidencia.py`, SHA-256 `426e038efe0638830be3f9e7a4c40442049f467f267c150175e3da8c4c913766` (no se toca).
- Python 3.13.18 (`/home/user/venv-rh/bin/python -I`), Linux x86_64, solo biblioteca estándar.

## Diseño (fijado antes de escribirlo)

- Manifiesto: una línea `sha256␠␠ruta` por archivo, rutas POSIX, orden por bytes UTF-8 de la ruta, sin cachés (`__pycache__`, `target`, `.lake`, `.git`, `*.pyc`, `.DS_Store`).
- Raíz de Merkle al estilo RFC 6962: hoja = SHA-256(0x00 ‖ ruta ‖ 0x00 ‖ digest de 32 bytes), nodo = SHA-256(0x01 ‖ izq ‖ der), partición en la mayor potencia de 2 menor que n (no se duplica el último nodo), árbol vacío = SHA-256 de la cadena vacía. La ruta entra en la hoja: así un renombrado cambia la raíz.
- `crear` escribe `trazabilidad/MANIFIESTO.sha256` y `trazabilidad/merkle.json` (raíz, cantidad de archivos, directorios, exclusiones). `verificar` sale con 0 si todo coincide y con 1 si no, y lista **qué** cambió: `modificado`, `falta`, `agregado`, `renombrado` (mismo hash, otra ruta) y, si la diferencia desaparece al pasar CRLF a LF, lo dice.
- Comparación byte a byte: no se normalizan finales de línea ni fechas.

## Hipótesis

| | Predicción registrada | Regla de veredicto |
|---|---|---|
| **H1** · línea base | En una copia del árbol real con su manifiesto recién creado, G-merkle sale 0 sin diferencias y `verificar.py` completo da OK en todos los chequeos | PASS solo si exit 0 y 0 diferencias. Si la línea base falla (p. ej. un recibo viejo que ya no cuadra), la prueba de mutantes es **INVÁLIDA**, se publica la falla y se repite con registro nuevo |
| **H2** · todo cambio de contenido se detecta | M1, M1b, M2, M2b, M3, M4 y M5 sobreviven 0 veces: cada uno da exit ≠ 0 y **nombra el archivo** | KILLED si exit ≠ 0 y el archivo afectado aparece en el mensaje |
| **H3** · sin falsa alarma | M6 (solo cambia la fecha de modificación) da exit 0, 0 diferencias | PASS si exit 0; cualquier alarma es falso positivo y se publica |

## Controles (deben responder; si no, esa parte es INVÁLIDA)

| | Control | Debe responder |
|---|---|---|
| C1 | Raíz del árbol vacío | = SHA-256 de la cadena vacía (`e3b0c442…b855`) |
| C2 | Referencia independiente (recursión de RFC 6962 escrita aparte en el script de prueba) contra `merkle.py`, con 0 a 33 hojas fijas | Raíces iguales en las 34 |
| C3 | Separación de dominio | hoja(x‖y) ≠ nodo(x, y); raíz[a,b,c] ≠ raíz[a,b,c,c]; raíz[a,b] ≠ raíz[b,a] |
| C4 | Determinismo | Dos `crear` seguidos dan manifiesto y raíz idénticos byte a byte |

## Mutantes (sobre copias en directorio temporal)

| Mutante | Qué se hace | Predicción | Guardián que lo atrapa |
|---|---|---|---|
| M1 | Un bit volteado en `evidence/C/M3.json` (archivo citado por un recibo) | **KILLED**, nombra `evidence/C/M3.json` | G-merkle y G-recibos |
| M1b | Un bit volteado en `evidence/A/C1.json` (ningún recibo ni suma lo cita) | **KILLED** solo por G-merkle; G-recibos y G-sumas **no** lo ven | G-merkle |
| M2 | Un dígito hexadecimal cambiado en una línea de `MANIFIESTO.sha256` | **KILLED**: la raíz recalculada del manifiesto ≠ la publicada, y además el archivo de esa línea figura como modificado | G-merkle (dos chequeos) |
| M2b | Un dígito cambiado en la raíz de `merkle.json` | **KILLED**: raíz publicada ≠ raíz calculada | G-merkle |
| M3 | `prereg/B-error-de-la-tabla.md` renombrado a `prereg/B-error-de-la-tabla.copia.md` | **KILLED**: G-merkle informa `renombrado` con la ruta vieja y la nueva; G-recibos también falla (el registro previo del recibo B ya no existe) | G-merkle y G-recibos |
| M4 | Archivo nuevo `evidence/R0/intruso.txt` | **KILLED**: `agregado`; G-recibos y G-sumas no lo ven | G-merkle |
| M5 | Fines de línea CRLF en todo `plan-externo/v1.0/riemann_hypothesis_test_suite.md` (lo que hace git con `autocrlf=true` en Windows) | **KILLED**: no es falsa alarma, los bytes sí cambiaron. G-merkle dice que la diferencia es solo de finales de línea; G-sumas (SHA256SUMS del plan) y G-recibos (entrada del recibo R0) también fallan | los tres |
| M5b | CRLF en `experiments/A/RESULTADOS.md` | **KILLED** solo por G-merkle, con la indicación de finales de línea | G-merkle |
| M6 | Solo cambia la fecha de modificación (`os.utime`) de todos los archivos del árbol | **PASS**: exit 0, sin alarma | ninguno (debe ser silencioso) |
| M7 | Código de `merkle.py` sin separación de dominio (hoja y nodo con el mismo prefijo) | **KILLED** por C3 | control C3 |
| M8 | Código de `merkle.py` que duplica el último nodo cuando el nivel es impar | **KILLED** por C2 y C3 | controles C2, C3 |

M7 y M8 mutan el código de `merkle.py` (copia en memoria), no los datos; verifican que los controles C2 y C3 son capaces de ver un error de diseño del árbol.

## Qué se hace con el resultado

- Se publica PASS / KILLED / SURVIVED por mutante, con los guardianes que lo vieron. Un sobreviviente se publica tal cual y se clasifica: bug real o punto ciego.
- Las predicciones, los directorios cubiertos y las reglas no se cambian después de ver datos.
- Si M1b, M4 o M5b sobreviven, el manifiesto no sirve y se arregla `merkle.py` con registro nuevo.

## Evidencia que se guarda

`evidence/TC011-datos/`: recibo de `tools/evidencia.py` (`TC011-datos.run.json`, `.out`, `.err`) y `TC011-datos.json` con, por mutante, exit, guardianes que fallaron y primeras líneas del mensaje.

## Qué NO dice (límites declarados)

- No dice nada sobre la hipótesis de Riemann.
- Un manifiesto detecta que algo cambió **desde que se creó**. Quien pueda reescribir el repo puede regenerar el manifiesto y la raíz juntos; la raíz solo protege si además se publica en otro sitio (README, etiqueta, mensaje de commit). Eso no se prueba aquí.
- No cubre los `.olean` ni nanoda (otro agente, `TC011-lean`). No cubre `lean/`, `bridges/` ni `docs/`.
- Se detecta el cambio, no quién lo hizo ni por qué.

## Ya visto antes de registrar (se declara)

- El layout del repo, los formatos de `SHA256SUMS.txt` y de los `*.sha256` existentes, y que 11 de los recibos viejos (`B`, `B2`, `C`, `R0`) tienen `cambios_sin_commit: true` (corridos con el árbol sucio). Eso no es un hash roto; `verificar.py` lo informará como aviso, no como falla.
- Que `plan-externo/v1.0/*` y `experiments/R0/RESULTADOS.md` no tienen CR (`grep -c`), por eso M5 tiene sentido.
- Ningún manifiesto ni raíz se ha calculado todavía.
