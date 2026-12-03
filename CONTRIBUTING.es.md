# Cómo contribuir

Reglas para cualquiera, persona o agente de IA, que cambie este repositorio. Salen de la forma en que se ha hecho el trabajo hasta ahora y de los errores de [FINDINGS.md](FINDINGS.md). Traducción de [CONTRIBUTING.md](CONTRIBUTING.md); si difieren, vale el original en inglés.

## Documentos en dos idiomas

- El proyecto se escribió en español. Un original en español `X.md` tiene al lado su versión en inglés como `X.en.md`; un original en inglés `X.md` tiene su versión en español como `X.es.md`. Si difieren, vale el original.
- Cambia cada par junto: [README.md](README.md) y [README.es.md](README.es.md) dicen lo mismo; también `docs/HALLAZGOS.md` y `docs/HALLAZGOS.en.md`, `CLAIMS.md` y `CLAIMS.en.md`, y los demás pares del [mapa de la documentación](docs/README.es.md).
- [TRAZABILIDAD.md](TRAZABILIDAD.md) lo genera `python tools/trazabilidad.py`; no se edita a mano. Su versión en inglés, [TRAZABILIDAD.en.md](TRAZABILIDAD.en.md), es una traducción manual y hay que rehacerla después de regenerar. Regenerar también quita el enlace «English:» de su primera línea.
- Cada documento nuevo lleva una línea en [docs/README.md](docs/README.md) y en [docs/README.es.md](docs/README.es.md). Los términos nuevos van al [glosario](docs/GLOSSARY.es.md), primero en palabras que entienda alguien de 10 años y después en palabras técnicas.
- Frases cortas y claras. Di lo que no se sabe. Ninguna cifra, ruta, fecha ni resultado de memoria: cada una sale de un archivo del repositorio o de un comando.

## Pruebas y evidencia

- **Registra antes de correr.** Cada prueba tiene un registro previo en `prereg/` con sus hipótesis, predicciones, controles y reglas, commiteado antes de la corrida. [`tools/evidencia.py`](tools/evidencia.py) se niega a correr si no.
- **Corre con `tools/evidencia.py`**, para que cada corrida deje un recibo (`*.run.json`) en `evidence/<id>/`.
- **Ensaya el script entero, en la máquina donde va a correr**, no solo sus herramientas sueltas (FINDINGS F15, F20, F25). Prueba cada herramienta en un entorno de tamaño parecido antes de una corrida grande (F22, F23).
- **Nunca muevas ni renombres los archivos de un recibo** (F9). Una corrida que sale mal se repite con otro id (por ejemplo TC018 → TC018-b), y el par se declara en `experiments/G2/corridas-repetidas.tsv`.
- **Publica lo que falla.** Las predicciones fallidas, los sobrevivientes y las corridas paradas se publican igual que los aciertos, en el `RESULTADOS.md` de la prueba, en [FINDINGS.md](FINDINGS.md) y, en lenguaje claro, en [docs/HALLAZGOS.md](docs/HALLAZGOS.md) y su versión en inglés.
- **Lo que no se versiona va fuera de los datos.** Nada que git ignore va dentro de `evidence/`, `experiments/`, `prereg/` ni `plan-externo/` (F14), y una lista de archivos que no se guardan en el repositorio no se llama `*.sha256` (F21).
- **Lo pesado no corre en un portátil de 16 GB** (F8). Los builds de la prueba de Alpöge y las revisiones que la leen corrieron en war.
- **Declara el uso de IA** en cada resultado, y las decisiones que tomó Cristian Guerra.

## Antes de hacer push

```sh
python3 tools/merkle.py crear              # solo si agregaste o cambiaste datos en evidence/, experiments/, prereg/ o plan-externo/
python3 verificar.py                       # los seis chequeos y la huella
python3 tools/trazabilidad.py --comprobar  # TRAZABILIDAD.md al día
(cd site && npm install && npm test)       # solo si cambiaste site/; necesita Node y Playwright
```

Revisa que no hayan entrado al diff credenciales, IP privadas ni rutas privadas.
