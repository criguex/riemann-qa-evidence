# TC005 · Certificados de ceros, validador separado y el cero falso

Registrado el 2026-11-25, antes de escribir el generador, el validador y los mutantes, y antes de calcular ningún certificado.

Uso de IA: el registro, las predicciones y los scripts los escribe un asistente de IA (Claude) a pedido de Cristian Guerra. TC-005 del plan externo está marcado «tal cual» en [REVISION.md](../plan-externo/v1.0/REVISION.md): validador de certificados y mutante con el cero falso 0,500001 + 14,134725i. Aquí se concreta el formato y se separa quien genera de quien valida.

## Qué es un certificado y qué prueba

Para los primeros K = 1000 ceros de ζ (índices 1…1000) el certificado lista, por cada cero, un intervalo [t_inf, t_sup] con 12 decimales, redondeado **hacia afuera** desde la bola de FLINT, y σ = "1/2". Cabecera: formato, versiones (python-flint, FLINT), K, T (decimal, punto medio entre γ₁₀₀₀ y γ₁₀₀₁ redondeado a 6 decimales) y el SHA-256 del contenido canónico (JSON con claves ordenadas y sin espacios, sin el campo `sha256`).

Cadena de razonamiento del validador (todo con bolas de FLINT):

1. Z(t_inf) y Z(t_sup) tienen signo opuesto y determinado ⇒ hay al menos un cero de Z (un cero de ζ en la recta Re s = ½) dentro del intervalo.
2. Los K intervalos son disjuntos ⇒ al menos K ceros distintos con 0 < t ≤ T.
3. N(T) = K exacto (`arb.zeta_nzeros`) ⇒ exactamente K ceros hasta T: cada intervalo tiene uno solo, todos están en la recta, y no falta ninguno.

Es evidencia, no prueba de RH: solo dice que hasta T los ceros cuentan K y están en la recta, lo que ya se sabe. FLINT es herramienta y guardia a la vez (generador y validador usan la misma librería): un error compartido por FLINT no se vería aquí.

## Entradas fijadas

python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64. Generador: 128 bits (`acb.zeta_zeros(1, 1001)`). Validador: 192 bits. Decimales: 12. K = 1000, que el validador recibe por línea de comando (`--K 1000`), no del archivo.

## Archivos

- `generar.py` (genera el certificado), `validar.py` (validador; no importa nada de `generar.py`; comparten solo el formato escrito en este registro), `mutar.py` y `correr_mutante.py` (aplica un mutante, recalcula el SHA-256 salvo en M7 y llama al validador como proceso aparte).

## Chequeos del validador

| | Qué comprueba |
|---|---|
| V1 | el SHA-256 declarado = el del contenido canónico |
| V2 | formato: campos, tipos, decimales con 12 cifras, `n` = posición + 1 |
| V3 | σ es exactamente la cadena "1/2" en todas las entradas |
| V4 | Z(t_inf) y Z(t_sup) con signo opuesto y determinado (una bola que contiene 0 cuenta como FALLA y se reporta) |
| V5 | t_inf < t_sup en cada entrada y t_sup(i) < t_inf(i+1) (crecientes y disjuntos, sin tocarse) |
| V6 | completitud: nº de entradas = K; N(t_sup de la última) = K; K de la cabecera = K; T > t_sup de la última y N(T) = K |

## Hipótesis

- **H1 · línea base.** El certificado generado pasa V1…V6. Los 1000 intervalos tienen ancho ≤ 3·10⁻¹² (la bola de FLINT es mucho más angosta; el ancho lo domina el redondeo a 12 decimales: ≤ 2·10⁻¹² más el radio).
- **H2 · determinismo.** Generar dos veces da archivos idénticos byte a byte (mismo SHA-256).
- **H3 · el cero falso del plan.** M1 (abajo) es rechazado por el validador.

## Controles

- **C1.** El validador con la línea base devuelve código de salida 0; con cualquiera de los mutantes que se prevén KILLED, devuelve distinto de 0. Si la línea base falla, TC005 se detiene y se corrige antes de mutar.
- **C2.** V4 no está dormido: con un intervalo cuyos extremos están a 10⁻⁶ del cero (M2) debe fallar.

## Mutantes (una cosa rota en cada uno; el mutador recalcula el SHA-256 para que V1 no tape a los demás, salvo en M7)

| Mutante | Qué se rompe | Chequeos que deben fallar (predicción exacta) |
|---|---|---|
| M1 | **El cero falso del plan:** entrada 1 con σ = "0.500001" y t_inf = t_sup = "14.134725" (cabecera y demás intactas) | V3, V4, V5 (V4 porque t_inf = t_sup da el mismo signo; V5 porque t_inf no es menor que t_sup). Pasan V1, V2, V6 |
| M1b | σ = "0.500001" en la entrada 1 con el intervalo verdadero | Solo V3 |
| M2 | Intervalo de la entrada 500 corrido +10⁻⁶ (los dos extremos), ya no encierra el cero | Solo V4 |
| M3 | Se borra la entrada 500 y se renumeran las siguientes | Solo V6 (999 entradas; N de la última = 1000 ≠ 999) |
| M3b | Se borra la última entrada (1000) | V6 (nº de entradas = 999 ≠ K; N(t_sup última) = 999 ≠ K) |
| M4 | La entrada 500 se duplica (queda en 500 y 501; se renumeran) | V5 (no estrictamente crecientes) y V6 (1001 entradas) |
| M5 | Se intercambian las entradas 500 y 501 (se renumera según la posición) | Solo V5 |
| M6 | t_sup de la entrada 500 := t_inf de la entrada 501 (intervalos que se tocan) | Solo V5: V4 sigue pasando porque Z(t_inf₅₀₁) tiene el signo de después del cero 500 |
| M7 | Un dígito de t_sup de la entrada 500 cambiado en +10⁻¹² **sin** recalcular el SHA-256 | Solo V1 |

Se mide KILLED / SURVIVED por mutante (línea base: PASS). Si un mutante pasa los seis chequeos, SURVIVED, y se publica clasificado (bug real del validador o punto ciego). Si el conjunto de chequeos que falla difiere del predicho, se publica la diferencia sin cambiar la predicción.

## Ya visto antes de registrar (se declara)

- Que python-flint 0.9.0 expone `flint.__FLINT_VERSION__` = "3.6.0" y que `acb.zeta_zeros(1, K)` devuelve bolas con parte real ½ exacta (R0 H4, 1000 de 1000). Ningún certificado ni ningún Z(t_inf) se ha calculado.

## Qué se hace con el resultado

- Se publica tal cual. No se cambian K, decimales, precisiones ni predicciones después de ver datos.
- Lo que dice: un certificado con la estructura anterior, validado por código separado del que lo genera, detecta (o no) cada uno de los errores sembrados. No dice nada sobre la verdad de RH ni es una reproducción independiente.

## Evidencia que se guarda

`evidence/TC005/`: certificado generado (≈ 130 KB), recibos de `tools/evidencia.py` de la generación (dos veces), la línea base y cada mutante, con la salida del validador por chequeo. Los certificados mutados quedan fuera del repo (`.gitignore`); su SHA-256 está en cada reporte.
