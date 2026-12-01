English: [CLAIMS.en.md](CLAIMS.en.md)

# Afirmaciones, con su evidencia y su límite

Cada afirmación del proyecto, con el archivo que la sostiene y lo que no dice. Si una afirmación no está aquí, el proyecto no la hace.

| # | Afirmación | Evidencia | Límite |
|---|---|---|---|
| 1 | La fórmula del plan y la frase 5 de Clay (Bombieri) equivalen a `RiemannHypothesis` de Mathlib v4.36.0, con solo los tres axiomas estándar | [TC001](experiments/TC001/RESULTADOS.md) | Nadie independiente revisó la transcripción de Clay. La forma ξ(t) (frase 3) no está cubierta |
| 2 | Quitar «no trivial» del enunciado lo vuelve falso; mover la recta a c ≠ ½ lo vuelve refutable | [TC001](experiments/TC001/RESULTADOS.md) | La refutación de la recta movida usa un cambio de signo que certifica FLINT, no el núcleo de Lean |
| 3 | Las fronteras que pide TC-002 están demostradas en Lean, incluido el borde Re s = 0 | [TC002](experiments/TC002/RESULTADOS.md) | Son teoremas ya conocidos; aquí solo se comprueba que el enunciado los cumple |
| 4 | De las 4 cifras del plan revisadas en R0, 3 estaban mal o mal planteadas | [R0](experiments/R0/RESULTADOS.md) | Solo esas 4 cifras. Los 18 defectos del plan están en la [revisión](plan-externo/v1.0/REVISION.md) |
| 5 | Los ceros 1 a 10⁶ que calcula FLINT coinciden con la tabla `zeros6` de Odlyzko dentro de 4·10⁻⁹ + radio | [TC003](experiments/TC003/RESULTADOS.md), [TC003C](experiments/TC003C/RESULTADOS.md) | FLINT es herramienta y guardián a la vez |
| 6 | Un motor propio sin FLINT encuentra los 999 351 ceros de t = 1000 al cero 10⁶, a ≤ 5·10⁻⁹ de la tabla | [TC003B](experiments/TC003B/RESULTADOS.md), [TC003D](experiments/TC003D/RESULTADOS.md) | No es riguroso: aritmética de punto flotante con una cota de error sin confirmar en su fuente. FLINT arbitra el conteo |
| 7 | Una malla de paso grueso puede saltarse el par de Lehmer, y el conteo exacto lo detecta | [TC004](experiments/TC004/RESULTADOS.md) | Una ventana de alturas |
| 8 | Robin se cumple entre 5041 y 10⁹; la cota de Schoenfeld, en los puntos probados hasta 10¹²; la cota de Bach, en los compuestos impares menores que 2³² | [TC007](experiments/TC007/RESULTADOS.md), [TC006](experiments/TC006/RESULTADOS.md), [TC010](experiments/TC010/RESULTADOS.md) | Rangos finitos: evidencia, no prueba |
| 9 | Los guardianes atrapan las trampas sembradas: el cero falso del plan, 9 de 9; axiomas falsos en Lean, 6 de 7; cambios de datos, 10 de 10 | [TC005](experiments/TC005/RESULTADOS.md), [TC011-lean](experiments/TC011-lean/RESULTADOS.md), [TC011-datos](experiments/TC011-datos/RESULTADOS.md) | Los sobrevivientes están publicados en cada resultado |
| 10 | La densidad de primos para RSA coincide con la teoría dentro de 3σ, y los monitores atrapan sus trampas salvo p − 1 liso | [TC009](experiments/TC009/RESULTADOS.md) | La seguridad de RSA no depende de RH; lo contrafactual es un modelo rotulado |
| 11 | `verificar.py` da la misma huella con Python 3.13, 3.12 y 3.9, aquí y en GitHub | [TC012](experiments/TC012/RESULTADOS.md) | Solo Linux. En GitHub, 3.9 corre en Ubuntu 24.04 y las otras en Ubuntu 26.04. Faltan macOS, Windows y ARM64 |
| — | **Nada de esto dice que la hipótesis de Riemann sea verdadera** | — | Sigue abierta |

Ninguna de estas pruebas es una reproducción independiente: las corrieron asistentes de IA a pedido de Cristian Guerra.
