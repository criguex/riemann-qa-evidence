# Prueba A · Los 100 000 primeros ceros de Odlyzko contra FLINT

Registrado el 2026-10-28, antes de descargar la tabla y de correr cualquier comparación.

## Entradas fijadas

- Tabla: Andrew Odlyzko, `zeros1.gz` (primeros 100 000 ceros, 9 decimales), https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html. SHA-256 esperado del `.gz`: `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0` (tomado del inventario de la fase 0). Si el hash no coincide, la prueba se detiene y se registra.
- Calculadora: python-flint 0.6.0 (Python 3.9.6, macOS arm64), funciones `acb.zeta_zeros(n, num)` (bolas rigurosas) y `arb.zeta_nzeros(t)`. Precisión: 64 bits.

## Hipótesis

- **H1.** Para todo n de 1 a 100 000, |γₙ(Odlyzko) − punto medio de la bola de FLINT| ≤ 3·10⁻⁹ + radio de la bola. (La tabla redondea a 9 decimales: el error de redondeo es ≤ 5·10⁻¹⁰; el margen cubre el error que la tabla declara.)
- **H2.** `arb.zeta_nzeros(74921)` contiene exactamente 100 000. (t = 74 921 queda entre el cero 100 000, `74920.827498994`, y el 100 001, `74921.929793960`.)
- **H3.** La tabla tiene exactamente 100 000 líneas, estrictamente crecientes.

## Controles (deben fallar a propósito)

- **C1.** Una copia de la tabla con un solo valor alterado en 10⁻⁶ (índice elegido con semilla 20261028) debe fallar H1 exactamente en ese índice y en ningún otro.
- **C2.** Una copia con los índices corridos en uno (se borra la primera línea) debe fallar H1 de forma masiva.
- **C3.** Con la tolerancia reducida a 10⁻¹² (por debajo del redondeo de 9 decimales de la tabla), H1 debe fallar en la mayoría de los ceros. Si no falla, el comparador no está midiendo lo que creemos.

## Qué se hace con el resultado

- Si H1, H2 o H3 fallan, se publica tal cual con el índice, los dos valores y la diferencia. La tolerancia NO se cambia después de ver los datos.
- Si un control no falla, la prueba se declara inválida (el comparador está dormido) y se corrige el comparador antes de cualquier conclusión.
- Esta prueba solo dice si la tabla de Odlyzko y FLINT coinciden en estos 100 000 ceros. No dice nada sobre la verdad de la hipótesis de Riemann.

## Evidencia que se guarda

`evidence/A/`: hash de la tabla, versión exacta del entorno (`pip freeze`), código del comparador con su hash, salida completa, código de salida, duración y la lista de índices que fallan (vacía o no).
