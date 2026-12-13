#!/usr/bin/env bash
#
# clean_checkpoints
#
# Removes every .ipynb_checkpoints folder in a directory and all its subfolders.
#
# Usage:
#   clean_checkpoints [-n] [-y] [path ...]
#
#   path   folder(s) to clean (default: current folder)
#   -n     dry run: list what would be removed, delete nothing
#   -y     don't ask for confirmation
#   -h     show this help

set -euo pipefail

DRY=0
YES=0

usage() { sed -n '2,/^$/p' "$0" | sed 's/^# \{0,1\}//'; exit 0; }

while getopts ":nyh" opt; do
  case "$opt" in
    n) DRY=1 ;;
    y) YES=1 ;;
    h) usage ;;
    *) echo "Unknown option: -$OPTARG (try -h)" >&2; exit 1 ;;
  esac
done
shift $((OPTIND - 1))
[[ $# -eq 0 ]] && set -- .

for p in "$@"; do
  [[ -d "$p" ]] || { echo "Not a folder: $p" >&2; exit 1; }
done

# Collect matches (null-separated, safe with spaces in names); -prune stops find descending into them
mapfile -d '' FOUND < <(find "$@" -type d -name '.ipynb_checkpoints' -prune -print0)

if [[ ${#FOUND[@]} -eq 0 ]]; then
  echo "No .ipynb_checkpoints folders found."
  exit 0
fi

echo "Found ${#FOUND[@]} .ipynb_checkpoints folder(s):"
printf '  %s\n' "${FOUND[@]}"

if [[ $DRY -eq 1 ]]; then
  echo "Dry run - nothing removed."
  exit 0
fi

if [[ $YES -eq 0 ]]; then
  read -r -p "Remove them? [y/N] " ans
  [[ "$ans" =~ ^[Yy]$ ]] || { echo "Aborted."; exit 1; }
fi

rm -rf -- "${FOUND[@]}"
echo "Removed ${#FOUND[@]} folder(s)."
