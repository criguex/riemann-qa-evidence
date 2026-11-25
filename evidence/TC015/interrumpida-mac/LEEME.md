# TC015 · corrida interrumpida (Mac, 25-nov-2026)

La primera corrida empezó en la MacBook a las 11:51 (hora de Bogotá). Alcanzó a terminar la línea base H1 y el mutante M1:
H1 dio PASS en los dos escáneres, y M1 dio KILLED en los dos, como se predijo. Ver `TC015.out`.

A las 12:43 la Mac se colgó por falta de memoria con el disco casi lleno, y a las 12:49 se apagó a la fuerza.
El reporte `ResetCounter` registra `btn_rst, finger_reset force_off`. Esta corrida no dejó `TC015.json` ni `TC015.run.json`.

Por eso TC015 se corre otra vez completa, de H1 a C1, en war (WSL Ubuntu, 12 hilos, 30 GB).
Se usa el mismo árbol: el `.tar.gz` tiene SHA-256 `9631b4f0…49c7fc` y las 14 partes cuadran con `evidence/TC013/TC013.json`.
Lo único que cambia en `correr.py` es cómo se copia el árbol: en Linux `cp -R --reflink=auto` en vez de `cp -cR`, que solo existe en APFS.
Los mutantes, las predicciones y los escáneres no cambian.
Cuenta la corrida de war; estos dos resultados quedan como antecedente.
