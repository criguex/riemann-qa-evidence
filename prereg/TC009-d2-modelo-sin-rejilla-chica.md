# TC009-d2 · Modelo contrafactual con la envolvente de Schoenfeld, rejilla desde x = 10⁴

Registrado el 2026-11-25, después de correr `TC009-d` y antes de escribir el código de d2. Sigue el patrón B → B2 del repo: la parte (d) de [TC009-densidad-primos-y-monitores.md](TC009-densidad-primos-y-monitores.md) tenía un control que no respondió, y esa parte (solo el mutante M6) se declara **INVÁLIDA**. Lo hace un asistente de IA (Claude) a pedido de Cristian Guerra.

**Rótulo obligatorio: modelo; los primos reales no cambian.** No dice nada sobre la verdad de RH.

## Lo ya visto antes de registrar (de `evidence/TC009/TC009-d.json`)

| Registro de TC009-d | Predicción | Observado |
|---|---|---|
| H5 (convergencia) | decreciente; E₁₀₀₀₀₀ ≤ E₁₀/10 | se cumple |
| H6 (ψ verdadero dentro de la envolvente) | 0 violaciones | 0; cociente máx 0,918 en n = 96 |
| H7 (modelo sano, rejilla 10²…10¹²) | máx R < 1 | máx R = 0,769 en x = 100,58 |
| M6 (par falso β = 0,75) | alerta; máx R ≥ 3; primer x de alerta en [10⁶, 10¹⁰] | alerta (1056 de 4000 puntos); máx R = 4,51 en x ≈ 8,3·10¹¹; **primer x de alerta = 100,0 (predicción fallida)** |
| C-d2 (par sobre la recta, β = 0,5) | máx R < 1 (sin alerta) | **alerta en 1 punto: R = 1,0006 en x = 100,58. El control no respondió** |

Diagnóstico (después de ver los datos, declarado como tal): en x ≈ 100 la envolvente de Schoenfeld deja poca holgura (el modelo sano ya llega a R = 0,77), así que cualquier término extra, sea cual sea su β, cruza R = 1 allí. La alerta en x ≈ 100 no distingue el par falso (β = 0,75) del par legítimo (β = 0,5): el primer x de alerta no mide lo que se quería medir. La parte (d) como registrada, para M6, es INVÁLIDA por la regla «si un control no responde». H5, H6, H7 y C-d1 no dependen de ese control y quedan como están.

## Cambio de diseño (post hoc, declarado)

La rejilla del monitor pasa de 100…10¹² a **10⁴…10¹²**: x_j = 10^(4 + 8·j/3999), j = 0…3999 (4000 puntos). Es una decisión tomada después de ver que el problema está en x ≈ 100; no es una predicción independiente. Nada más cambia: mismas entradas, mismo K = 100 000, misma envolvente √x ln²x/(8π), mismo umbral R > 1, mismo γ′ = γ₁ (14,134725…), misma suma de cuatro ceros con la simetría de la ecuación funcional.

Entradas: `evidence/A/zeros1.gz`, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`; Python 3.13.18 (`/home/user/venv-rh/bin/python -I`), numpy 2.5.5. Fuente de la envolvente: Schoenfeld (1976), Math. Comp. 30: bajo RH, |ψ(x) − x| < √x ln²x/(8π) para x ≥ 73,2; **sin confirmar** el número del teorema (arxiv.org y ams.org dan HTTP 403 del proxy).

## Hipótesis, control y mutantes

- **H7b (sano).** Máx R < 1 sobre la nueva rejilla. (Se sabe que en la rejilla vieja el máximo estaba en x = 100,58, que ahora queda fuera; el máximo sobre 10⁴…10¹² es desconocido.)
- **C-d2b (control, par sobre la recta).** El mismo control: se suma el primer cero contado doble. **Predicción:** máx R < 1 (sin alerta). Si vuelve a alertar, d2 también es INVÁLIDA y no se hace d3 sin entender por qué.
- **M6b (mutante, par falso β = 0,75, ceros {0,75 ± iγ₁, 0,25 ± iγ₁}).** **Predicción:** alerta (**KILLED**); máx R ≥ 3; primer x de alerta en [10⁷, 10¹⁰]. Razón (cálculo a mano): la amplitud máxima del par es ≈ 0,141·x^0,75 y supera la envolvente solo si 3,55·x^0,25 > ln²x, es decir x ≳ 7·10⁷; con el modelo sano por debajo de R ≈ 0,3 en esta región (suposición), el cruce se adelanta algo.
- **Barrido de β (nuevo, informativo).** Para β ∈ {0,55, 0,6, 0,75, 0,9}, el mismo par falso {β ± iγ₁, (1 − β) ± iγ₁}. **Predicción:** β = 0,55 y 0,6 no alertan en toda la rejilla (el cociente de la amplitud sobre la envolvente en 10¹² es ≈ 0,02 y 0,07, cálculo a mano); β = 0,75 y 0,9 alertan; el primer x de alerta de β = 0,9 es menor que el de β = 0,75. Lectura esperada: a estos alturas, con un solo par, la envolvente solo ve apartamientos grandes de la recta crítica.

## Qué se hace con el resultado

Se publica tal cual, con las cifras y el archivo. Los umbrales no cambian después de ver los datos. Esta prueba solo dice cómo se comporta una suma finita de la fórmula explícita contra la envolvente de Schoenfeld. **Los primos reales no cambian.** No dice nada sobre la verdad de RH y no es reproducción independiente.

## Evidencia que se guarda

`evidence/TC009/TC009-d2.{run.json,out,err}` y `TC009-d2.json`.
