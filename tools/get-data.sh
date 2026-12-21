#!/usr/bin/env bash
# Run from the lab root. Only the public PhUSE teaching files named below are fetched.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data/sdtm
revision=8a2c15d843a88f01299904b8aae0a7cbd5cf3239
base="https://raw.githubusercontent.com/phuse-org/phuse-scripts/$revision/data/sdtm/cdiscpilot01"

verify_domain() {
  python3 - "$1" "$2" <<'PY'
import hashlib
from pathlib import Path
import sys
path, digest = Path(sys.argv[1]), sys.argv[2]
with path.open("rb") as stream:
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(chunk)
if h.hexdigest() != digest:
    sys.exit(f"DATA CHECK | {path} differs from the lab copy. Check the source. Try a fresh lab folder.")
PY
}

part=""
trap 'if [[ -n "$part" ]]; then rm -f "$part"; fi' EXIT
count=0
while read -r digest name; do
  [[ "$digest" =~ ^[0-9a-f]{64}$ && "$name" =~ ^[a-z]+\.xpt$ ]] || { echo "Invalid lab manifest entry" >&2; exit 1; }
  dest="data/sdtm/$name"
  if [[ -e "$dest" || -L "$dest" ]]; then
    verify_domain "$dest" "$digest"
  else
    printf 'Fetching %s\n' "$name"
    part=$(mktemp "$dest.part.XXXXXXXX")
    curl -fsSL --retry 3 --connect-timeout 20 -o "$part" "$base/$name"
    verify_domain "$part" "$digest"
    mv -n "$part" "$dest"
    if [[ -e "$part" ]]; then echo "Another download is using $dest. Run again when it finishes." >&2; exit 1; fi
    part=""
  fi
  count=$((count+1))
done < tools/pilot.sha256
[[ "$count" = 13 ]] || { echo "Expected 13 entries in tools/pilot.sha256" >&2; exit 1; }
echo "DATA PASS: $count SDTM domains in data/sdtm"
