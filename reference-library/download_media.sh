#!/usr/bin/env bash
set -euo pipefail

# Fetches binary media packs for the Return to Self Reference Media Library
# from GitHub Release v1.0-return-to-self-library into this directory.
#
# Usage:
#   ./download_media.sh              # Download all 4 packs (~194 MB)
#   ./download_media.sh --music      # Original music (voice-ready + masters, ~57 MB)
#   ./download_media.sh --broll-9x16 # Vertical 9:16 B-roll (~52 MB)
#   ./download_media.sh --broll-16x9 # Widescreen 16:9 B-roll (~71 MB)
#   ./download_media.sh --mg         # Pre-rendered motion graphics + VP9 alpha (~14 MB)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RELEASE_BASE="https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/v1.0-return-to-self-library"

PACKS=()
if [ "$#" -eq 0 ]; then
  PACKS=("music" "broll-9x16" "broll-16x9" "mg")
else
  for arg in "$@"; do
    case "$arg" in
      --all) PACKS=("music" "broll-9x16" "broll-16x9" "mg") ;;
      --music) PACKS+=("music") ;;
      --broll-9x16) PACKS+=("broll-9x16") ;;
      --broll-16x9) PACKS+=("broll-16x9") ;;
      --mg|--motion-graphics) PACKS+=("mg") ;;
      -h|--help)
        sed -n '3,13p' "$0"
        exit 0
        ;;
      *)
        echo "Unknown option: $arg (use --all, --music, --broll-9x16, --broll-16x9, --mg)" >&2
        exit 1
        ;;
    esac
  done
fi

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

fetch_and_unpack() {
  local zip_name="$1"
  local url="${RELEASE_BASE}/${zip_name}"
  local out="${TMP_DIR}/${zip_name}"
  echo "Downloading ${zip_name}..."
  curl -fSL --retry 3 --retry-delay 2 "$url" -o "$out"
  echo "Unpacking ${zip_name} into ${SCRIPT_DIR}..."
  unzip -qo "$out" -d "$SCRIPT_DIR"
}

for pack in "${PACKS[@]}"; do
  case "$pack" in
    music) fetch_and_unpack "return-to-self-music.zip" ;;
    broll-9x16) fetch_and_unpack "return-to-self-broll-9x16.zip" ;;
    broll-16x9) fetch_and_unpack "return-to-self-broll-16x9.zip" ;;
    mg) fetch_and_unpack "return-to-self-motion-graphics.zip" ;;
  esac
done

echo "Done. Media unpacked inside ${SCRIPT_DIR} matching MANIFEST.json paths."
