#!/usr/bin/env bash
# Запускать можно из любой папки.
set -eu
cd "$(dirname "$0")/.."

python3 main.py --help
python3 main.py -i data/input.json -m process --category electronics --percent 15 --rate 0.2 -v
python3 main.py -i data/input.json -m analyze --category books --percent 10
python3 main.py -i data/input.json -m stats

check_error() {
    local expected="$1"
    local code=0
    shift
    python3 main.py "$@" || code=$?
    printf 'Код выхода: %s (ожидался %s)\n' "$code" "$expected"
    test "$code" -eq "$expected"
}

work_dir="$(mktemp -d)"
trap 'rm -f "$work_dir/broken.json"; rmdir "$work_dir"' EXIT
printf '{ broken\n' > "$work_dir/broken.json"
check_error 1 -i "$work_dir/missing.json"
check_error 3 -i "$work_dir/broken.json"
