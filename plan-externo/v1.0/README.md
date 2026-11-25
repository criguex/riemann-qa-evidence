# Plan externo v1.0 (fijado, no se edita)

Plan de pruebas en inglés que Cristian Guerra entregó el 2026-11-25: *Comprehensive Verification & QA Test Plan: Riemann Hypothesis Formalization, High-Performance Computation & Cryptographic Resilience*, versión 1.0, con 5 historias de usuario, 12 casos de prueba (TC-001 a TC-012) y una matriz de trazabilidad.

| Archivo | Qué es | SHA-256 |
|---|---|---|
| `generar_plan.py` | El script tal como se pegó en el chat (se pegó cuatro veces; se fijó la primera copia) | `b0632515aac2015e78f316a045173dbbf3d639c3e0a3575910ae0586da194f32` |
| `riemann_hypothesis_test_suite.md` | Lo que produce el script (`python3 -I -W error generar_plan.py`), 16 273 bytes | `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c` |
| `generar_plan.salida.txt` | Lo que imprimió el script | `7a7497dc35abeff5aebebc91aae9fb72e181a5fab50a950ad9ed4b9087625ee5` |

`SHA256SUMS.txt` tiene los tres hashes (`sha256sum -c SHA256SUMS.txt` los verifica).

- **Origen del texto:** sin confirmar. El mensaje que lo acompaña dice «He generado el archivo Markdown completo…»; si salió de otro asistente de IA, hay que anotarlo aquí.
- **Si tu copia local da otro hash, la tuya es la original.** Esta es una transcripción del chat hecha por un asistente de IA (Claude).
- **Este plan no se corrige aquí.** Sus defectos van a `REVISION.md`, con evidencia; las pruebas que sí se corren tienen su registro previo en `prereg/`.
