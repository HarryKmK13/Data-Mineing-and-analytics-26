#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
shopt -s nullglob
trap 'rm -f -- "${tmp:-}"' EXIT
for file in "raw data"/*.gz{,.part00} "Clean Data"/*.gz{,.part00}; do
    out=${file%.part00}
    out=${out%.gz}
    [[ -e "$out" ]] && continue
    tmp=$(mktemp "$out.XXXXXX")
    if [[ $file == *.part00 ]]; then
        cat "$out.gz.part"* | gzip -dc > "$tmp"
    else
        gzip -dc "$file" > "$tmp"
    fi
    mv "$tmp" "$out"
    echo "Restored $out"
done
