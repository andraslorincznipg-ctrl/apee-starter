#!/bin/bash
# ex.sh <pdf basename> : extract to scratchpad/txt, print stats; body (before references) to .body
S=${TXT_DIR:-/tmp/wiki-txt}; mkdir -p "$S"
f="${WIKI_ROOT:-$(cd "$(dirname "$0")/../.." && pwd)}/raw/papers/$1"; o="$S/${1%.pdf}"
pdftotext "$f" "$o.txt" 2>/dev/null
n=$(grep -n -m1 -iE "^ *(references|bibliography|literature cited|works cited|referencias|bibliographie|irodalom)\s*$" "$o.txt" | cut -d: -f1)
[ -z "$n" ] && n=$(wc -l < "$o.txt")
head -n "$n" "$o.txt" | grep -v '^\s*$' | grep -v -iE "^Downloaded from|^PLOS ONE \||frontiersin.org$" > "$o.body"
echo "$1 | pages $(pdfinfo "$f" 2>/dev/null | awk '/^Pages/{print $2}') | words $(wc -w < "$o.txt") | body $(wc -w < "$o.body")"
