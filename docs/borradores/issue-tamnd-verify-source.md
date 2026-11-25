# Borrador de issue para tamnd/riemann-lean (NO publicado)

Escrito el 2026-11-25 por Claude Code a pedido de Cristian Guerra. Lo revisa y lo publica Cristian, si quiere, desde su cuenta. Va en inglés porque el repo está en inglés.

---

**Title:** `verify-source.sh` reports "ok" when a file in the local `lean/` tree was modified

**Body:**

Thanks for keeping a careful, hashed mirror of the release. While testing the mirror's own checks (mutation testing: break one thing on purpose and see whether the guard notices), I found two gaps. The release itself and this mirror are identical today; what follows is only about the checks.

**1. `scripts/verify-source.sh` does not hash the local `lean/` tree.**
It downloads the release again and checks the downloaded tree against `manifests/files.sha256`, which is right. But for the local `lean/` it compares only the **list of file names** (`find lean -type f | sort`). On a copy of the repo at `54f24d40`, I changed one character in `lean/src/Statements.lean` (`s.re = 1 / 2` → `s.re = 1 / 3` in `RiemannZetaZerosOnLine`) and ran the script. It exited 0 and printed:

```
check that lean/ has no other files
ok: lean/ is the same as the release
```

Converting `lean/src/Main.lean` to CRLF line endings also passed.

Possible fix, after the name check:

```sh
echo "check each local file"
(cd "$root" && sha -c --quiet manifests/files.sha256)
```

**2. The `source` workflow (`sha256sum -c manifests/files.sha256`) cannot see two kinds of change on its own.**
- An extra file such as `lean/src/Intruso.lean` passes, because `-c` only checks the files it lists.
- A changed file together with its rewritten line in `files.sha256` also passes, because the manifest lives in the same repo.

`verify-source.sh` catches both because it compares against the release. So the two checks cover each other, but each one alone has a blind spot. Running `verify-source.sh` (with the fix above) in CI, or comparing the file list in the workflow as well, would close both.

**Reproduction.** Seven mutants (one change each) run against `verify-source.sh`, the `sha256sum -c` check and an independent two-way manifest. Predictions were written and committed before running; 21 of 21 matched. Script, inputs with hashes and the full log: [link to riemann-qa-evidence TC013, once public].

This says nothing about the mathematics of the proof, only about the mirror's integrity checks. Happy to send a PR if that helps.

---

## Notas para Cristian (no van en el issue)

- El repo de la evidencia (`riemann-qa-evidence`) es **privado**. Antes de publicar, decide si enlazas un repo público, pegas los comandos o lo dejas sin enlace.
- El issue sale con tu nombre de GitHub (`criguex`). El tono es de aporte, no de reproche: el propio `scan.sh` de tamnd ya avisa que el escaneo de texto no reemplaza a `#print axioms`.
- Si prefieres, se puede mandar como PR con el arreglo de una línea, en lugar de un issue.
