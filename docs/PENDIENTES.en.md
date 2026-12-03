Español: [PENDIENTES.md](PENDIENTES.md) (original). If they differ, the Spanish original prevails.

# Pending items, in order

A single list of what is left, so nothing gets published just to publish it. Updated on 2026-12-03. Each item says who decides, what is needed and where the related material is. When something is closed, it is crossed out here and noted in `docs/TRASPASO.md`.

## A. Cristian's decisions before publishing

| # | What | Why it matters | Where |
|---|---|---|---|
| ~~A1~~ | ~~**License** of the repository~~ | **Done (Dec 3):** Apache-2.0 for code and CC BY 4.0 for text and data (`113102e`); the READMEs say so and room 7 of the 3D figure shows it green | `LICENSE`, `LICENSE-CC-BY-4.0.txt`, `LICENSE_STATUS*.md` |
| ~~A2~~ | ~~**Remove home-network details**~~ | **Done (Dec 3):** the Mac mini's Tailscale IP was removed from the files (`3f54f5c`); it is still in old commits and Cristian decided to leave the history as it is | `docs/PLAN-fase-build.md`, its translation and `docs/TRASPASO.md` |
| ~~A3~~ | ~~**Bring the latest of `alpoge-negativos` into `main`**~~ | **Done (Dec 3):** PR #3 merged at 15:19 UTC (`ea0091d`), 8 of 8 checks green | GitHub, PR #3 |
| ~~A4~~ | ~~**Make the repository public** and turn on GitHub Pages~~ | **Done (Dec 3):** public, Pages with `build_type: workflow` (Cristian's commands); deployment 47141046506 green, https://criguex.github.io/riemann-qa-evidence/ and the scenes return 200, and the site's 23 links to `main` exist | Repository settings |
| A5 | **Publish or not** the drafts: two tool issues (lean4export and Comparator) and two messages for the Lean Zulip (the Riemann hypothesis thread and the con-leche thread), up to date with TC021-c2 and TC021-c3 | A useful, concrete contribution to the community: the con-leche result on a modest machine | `docs/borradores/` |

## B. Technical, on war

| # | What | Status | Where |
|---|---|---|---|
| B1 | ~~**Does `Main` prove exactly the statement? Does another kernel accept it?**~~ Answered with con-leche: it accepts the 5 theorems (TC021-c2) and `--compare` confirms the 5 statements and refuses the mutant (TC021-c3). Comparator, nanoda and lean4lean still have no verdict on war because of memory | Optional: repeat them on a machine with more memory | Findings 12, 13, 16 and 17 |
| B2 | **`ADN-Generation-Server` disabled** until Friday (Cristian's request, Dec 2) | The `ADN-Rehabilitar-Viernes` task re-enables and starts it by itself on **2026-12-04 at 23:05** (Colombia time), for the weekend's video generator. Delete that task afterwards | war |
| B3 | **Windows Update paused** until 2026-12-04 | It resumes on its own; check it does not reboot during a run | `docs/PLAN-fase-build.md` |
| B4 | ~~**Partial 23 GB export** of TC021 in `~/fase-build-trabajo/main5.ndjson`~~ | Deleted on Dec 2 with Cristian's agreement (together with the dumps of the TC021-c crash, 2.6 GB) | war |
| B5 | **B1-c evidence** and the `AlpogeB1c` task | Decide whether to bring it into the repository and delete the task | `docs/TRASPASO.md` |
| B6 | **war's C: almost full**: about 33 GB free, with WSL's `swap=64GB` on C: (a full swap never fit). In TC021-c, C: filled up and the WSL kernel panicked (F31); in TC021-c2 the disk brake stopped CMP in time | Dec 2: deleted the 23 GB export and the dumps (2.6 GB), and compacted Ubuntu's virtual disk (349.5 GB) with diskpart: C: went from 30.7 to 52.2 GB free (the virtual disk, from 349.5 to 328.2 GB). If that is not enough: lower the swap in `.wslconfig` or free more. The **MacBook** has 4.8 GB free (99%) | F31, `experiments/TC021-c/RESULTADOS-c2.en.md` |

## C. Unforced Navier–Stokes (in `scientific-qa-evidence`)

| # | What | Status |
|---|---|---|
| ~~C1~~ | ~~U9: bridges to Clay's text~~ | **Done (Dec 2):** all 8 bridges proved in Lean, no `sorry`, only the 3 axioms; (D) and ¬(B) **without** the pressure erratum (the prediction said they would need it: a missed prediction). Branch `ns-unforced`, commits `e07a7c6` and `1993c8a` |
| ~~C2~~ | ~~3D figure of that audit~~ | **Done (Dec 2):** `scientific-qa-ns/docs/3d/explosion-sin-fuerza/` (Spanish and English), commits `8f31c04` and `179cf20` (branch `ns-unforced`, local) |
| C3 | Push the `ns-unforced` branch (plan, results, receipts) | Cristian's decision |
| C4 | Issue or comment for the authors' repository and a message for the Zulip | To be drafted when U9 ends; Cristian's decision |

## D. Order and cleanup of the repository

| # | What | Where |
|---|---|---|
| ~~D1~~ | ~~3D figure of the Alpöge audit~~ | **Done (Dec 2):** `docs/3d/auditoria-alpoge/` (Spanish and English), commit `43d0d94` |
| D7 | **3D engine:** both figures use a new engine option (`stage.mark`, so no ✓ is shown where there was no verdict), in a local commit `707a184` of `~/Projects/explain-in-3d` (public repository, not pushed). Decide whether to push it; without it, a rebuild shows ⏸ and 🔑 as ✓ | `~/Projects/explain-in-3d` |
| ~~D2~~ | ~~Erratum in a pre-registration (TC004: "h = 0,01 > w = 0,0377" should be "<"); not edited, only noted~~ | **Done (Dec 2):** noted as F30 in `FINDINGS.md` and `FINDINGS.en.md`, without touching the pre-registration; the translation `prereg/en/TC004-…` carries a footnote that points to F30. Commit `84612d7` (branch `limpieza-d`) |
| ~~D3~~ | ~~A Gherkin scenario malformed since the original (`features/alpoge/11-axiomas.feature`, line 87)~~ | **Done (Dec 2):** the continuation line was joined to its «Pero» (But) line (Spanish and English); with `gherkin-official` 39.0.0 the 26 Spanish features and the 26 English ones parse without errors (232 scenarios each, as `features/README.md` says). Commit `5faa693` |
| ~~D4~~ | ~~The animated scenes for children exist only in Spanish~~ | **Done (Dec 2):** `site/escenas/en/` (the 6 scenes and the index), built from the same drawing and the texts in `site/escenas/fuente/en.py`; a language link on each scene and on the index, and links from `site/index.html`, the READMEs and `docs/README`. The GIFs and MP4s are still recorded in Spanish. Commit `56da192` |
| ~~D5~~ | ~~`TRAZABILIDAD.en.md` is a manual translation; `trazabilidad/registro.json` has old states (TC019-b "waiting for B1")~~ | **Done (Dec 2):** status and verdict of TC019, TC020 and TC021 taken from their `RESULTADOS.md` (TC017 was already up to date), receipts of TC019-b/b2 and TC020-b/c linked; `TRAZABILIDAD.md` regenerated (`--comprobar` gives 0) and the same rows translated by hand in `TRAZABILIDAD.en.md`. Commit `2c05a57` |
| ~~D6~~ | ~~"2048 bits = the size used today" in the children's page is not written that way in the repository (only in "For grown-ups")~~ | **Done (Dec 2):** no file in the repository says "the size used today"; it was removed from `site/prueba-gigante/` and `site/giant-proof/` ("a big, well-made lock"), and "For grown-ups" says where 2048 bits comes from (RSA-2048 in the external plan; TC025's keys with FIPS 186-5 A.1.3). Commit `05222cb` |
| D8 | ~~**Scenes 4 to 6 out of date**~~ | Done on Dec 3: the texts of scenes 4 and 5 say what TC017-c measured, and scene 6 was redone with what was measured (B1-b, TC017-c, TC021-c2 and TC021-c3), in Spanish and English; its GIF and MP4 were recorded again on war. The drawings of scenes 4 and 5 did not change | `site/escenas/fuente/` |
