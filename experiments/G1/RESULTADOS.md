# G1 · Guardián de recibos: lo que no se versiona por diseño y los scripts con su versión en git · Resultados

Registro previo: [prereg/G1-guardian-recibos.md](../../prereg/G1-guardian-recibos.md), commit `e30d5ac`, subido a GitHub antes de correr. El cambio de `verificar.py` y el script de trampas van en el mismo commit.

La corrida es del 2026-11-25, hecha por un asistente de IA (Claude) a pedido de Cristian Guerra:
- Herramienta: `tools/evidencia.py`. Recibo: `evidence/G1/G1.run.json`, con `cambios_sin_commit: false`, código de salida 0 y 18,44 s.
- Entorno: Python 3.13.18, git 2.43.0, Linux x86_64.

## Por qué existe

El chequeo 2 de `verificar.py` daba FALLA desde `22b7758`: 46 problemas en `06c347c`. De esos:
- 42 eran archivos que por diseño no van en git.
- 4 eran los recibos de TC009 cuyo script cambió después de correr (F2).

Cristian eligió la opción A en las dos decisiones pendientes («A en las dos, dale», 25-nov). El registro previo explica la regla nueva y por qué se cambia un guardián después de ver su falla.

## Declaraciones

- **Prueba de humo antes del registro**, ya declarada allí: sobre el repo real, el chequeo 2 dio OK con 42 + 4 avisos nuevos, igual con Python 3.13.18 y 3.9.25. Por eso C0 es un control, no una predicción ciega.
- Antes de la corrida registrada, `verificar.py` se corrió una vez más sobre el repo real, después de regenerar el manifiesto, para comprobar que el commit quedaba coherente: 6 de 6 OK, huella `5424-4949-1CE5`.
- No se cambió ningún recibo, resultado ni archivo de evidencia que ya existiera.

## Casos

Cada caso se comparó campo por campo con el registro: código de salida, estado de los 6 chequeos, número de problemas, líneas que nombran cada archivo y avisos por tipo.

| Caso | Copia | Trampa | Lo observado | Veredicto |
|---|---|---|---|---|
| C0 | con git | ninguna | Exit 0; 6 de 6 OK. Chequeo 2: 0 problemas; avisos: 42 no versionados, 4 en git, 2 código fuera de los datos, 11 sin commit, 8 fuera del repo | Responde, como se predijo |
| C1 | sin git | ninguna | Exit 1; solo falla el chequeo 2. 4 problemas: TC009-a a d, «no se pudo buscar en git la versión que corrió» | Coincide |
| M1 | con git | 1 bit en `evidence/TC006/tc006.json` | Exit 1; fallan el 2 y el 3. 3 problemas: TC006, TC008 y TC008-M1 | **KILLED**, como se predijo |
| M2 | con git | 1 bit en `evidence/TC009/primos_1024.txt` | Exit 1; fallan el 2 y el 3. 2 problemas: TC009-a y TC009-c. Git tenía la versión que leyó TC009-c, pero en `evidence/` no se busca | **KILLED**, como se predijo |
| M3 | sin git | 1 bit en `experiments/TC010/tc010.py` | Exit 1; fallan el 2 y el 3. 6 problemas: los 4 de C1 más TC010-b y TC010-c | **KILLED**, como se predijo |
| M4 | con git | el mismo bit | Exit 1; solo falla el 3. Chequeo 2 OK, con 6 versiones encontradas en git | **SURVIVED en el chequeo 2**, por diseño, como se predijo; **KILLED en el total** por el manifiesto de Merkle |
| M5 | con git | se borra la regla `datos/` de `experiments/TC003D/.gitignore` | Exit 1; fallan el 2 y el 3. 3 problemas «falta experiments/TC003D/datos/zeros6.gz»; 39 no versionados | **KILLED**, como se predijo |
| M6 | con git | se agrega `!zeros6.gz` a `evidence/TC003/.gitignore` | Exit 1; fallan el 2 y el 3. Error: `evidence/TC003/.gitignore:3: verificar.py no sabe leer esta regla de .gitignore: '!zeros6.gz'` | **KILLED**, como se predijo |
| M7 | con git | se borra `experiments/TC010/tc010.py` | Exit 1; fallan el 2 y el 3. 2 problemas «falta experiments/TC010/tc010.py», aunque git lo tenga | **KILLED**, como se predijo |

**9 de 9 casos coinciden con lo registrado.** Los chequeos 1, 4, 5 y 6 dieron OK en todos.

## Controles

| | Control | Resultado | |
|---|---|---|---|
| C0 | Línea base con git | 6 de 6 OK | Responde |
| C2 | Árbol real intacto | Raíz de Merkle `70c11d61…aa9c89`, igual antes y después | Responde |
| C3 | El lector de `.gitignore` contra `git check-ignore -q --no-index` | 324 rutas (17 ignoradas según git), 0 diferencias | Responde |

## Huellas

- C0: `5424-4949-1CE5`, la misma que dio `verificar.py` en el repo real en `e30d5ac`.
- Las de los otros casos están en `evidence/G1/G1.json`; cada una es distinta porque cambian los datos o el resultado de algún chequeo.

## Qué dice y qué no dice

- **Dice:** con la regla nueva, el chequeo 2 da OK en el repo con historial. Lo que no se versiona por diseño queda como aviso con su SHA-256, y las 4 versiones de TC009 se encontraron en git. El chequeo 2 sigue dando FALLA en estos casos:
  - un cambio en `evidence/` (M1, M2);
  - un archivo versionado que falta (M7);
  - una regla de `.gitignore` que se quitó (M5) o que no sabe leer (M6);
  - un script cuya versión no se puede comprobar porque no hay git (C1, M3).
- **El costo de la opción A, a la vista (M4):** si un script cambia y git tiene la versión que corrió, el chequeo 2 lo deja como aviso. Aun así, `verificar.py` completo da FALLA, porque el manifiesto de Merkle ve el cambio.
- **No dice:**
  - Que el guardián atrape cualquier cambio: prueba estos 7.
  - Que lo no versionado se pueda comprobar en otra máquina: el recibo guarda su SHA-256 y nada más.
  - Que funcione sin git. En un ZIP bajado de GitHub, los 4 recibos de TC009 dan FALLA (C1).
