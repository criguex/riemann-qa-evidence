#!/bin/sh
# TC016: SHA del árbol git de src/kernel en cada etiqueta estable de leanprover/lean4 desde v4.33.0.
# Registro previo: prereg/TC016-alpoge-vigencia-del-kernel.md
# Uso: sh experiments/TC016/correr.sh   (necesita gh autenticado; solo lee la API pública de GitHub)
set -eu
R=leanprover/lean4
tags=$(gh api "repos/$R/tags?per_page=100" --paginate --jq '.[].name' | grep -E '^v4\.(3[3-9]|[4-9][0-9])\.[0-9]+$' | sort -t. -k2,2n -k3,3n)
echo "etiqueta commit arbol_src_kernel"
for t in $tags; do
	c=$(gh api "repos/$R/commits/$t" --jq .sha)
	k=$(gh api "repos/$R/contents/src?ref=$c" --jq '.[] | select(.name=="kernel") | .sha')
	echo "$t ${c%"${c#????????}"} $k"
done
echo
last=$(echo "$tags" | tail -1)
desde=$(gh api "repos/$R/commits/v4.33.1" --jq .commit.committer.date)
echo "commits que tocan src/kernel desde v4.33.1 ($desde) hasta $last:"
gh api "repos/$R/commits?sha=$last&path=src/kernel&since=$desde&per_page=100" --jq '.[] | "\(.sha[0:8]) \(.commit.committer.date[0:10]) \(.commit.message | split("\n")[0])"' | head -40
