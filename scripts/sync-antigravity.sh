#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FORCE=0
MODE="symlink"
PLUGINS=()

usage() {
  cat <<'EOF'
Usage:
  ./scripts/sync-antigravity.sh --sync-only
  ./scripts/sync-antigravity.sh --plugins-json <plugin1> [plugin2 ...]
  ./scripts/sync-antigravity.sh [--force] [plugin1 plugin2 ...]

Modes:
  --sync-only                 Sync SSOT skills & rules into plugins/antigravity/ only.
  --plugins-json <names...>   Sync SSOT, register selected plugins in ~/.gemini/config/plugins.json
                              via include_only, and remove repo symlinks under ~/.gemini/config/plugins/.
  [--force] [names...]        Sync SSOT and symlink selected plugins into ~/.gemini/config/plugins/.
                              When no plugin names are passed, selects OS-compatible defaults
                              (macOS/Linux: lcu, neko-companion; Windows: windows-computer-use, neko-companion).
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --sync-only)
      MODE="sync-only"
      shift
      ;;
    --plugins-json)
      MODE="plugins-json"
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
    *)
      PLUGINS+=("$1")
      shift
      ;;
  esac
done

# 1. Sync SSOT skills & rules into plugins/antigravity/
NEKO_PLUGIN="${ROOT_DIR}/plugins/antigravity/neko-companion"
mkdir -p "${NEKO_PLUGIN}/skills/neko-companion" "${NEKO_PLUGIN}/rules"
cp "${ROOT_DIR}/skills/persona/neko-companion/SKILL.md" "${NEKO_PLUGIN}/skills/neko-companion/SKILL.md"
cp "${ROOT_DIR}/rules/persona/neko-persona.md" "${NEKO_PLUGIN}/rules/AGENTS.md"

WIN_PLUGIN="${ROOT_DIR}/plugins/antigravity/windows-computer-use"
mkdir -p "${WIN_PLUGIN}/skills/windows-computer-use"
cp "${ROOT_DIR}/skills/desktop/windows-computer-use/SKILL.md" "${WIN_PLUGIN}/skills/windows-computer-use/SKILL.md"

LCU_PLUGIN="${ROOT_DIR}/plugins/antigravity/lcu"
mkdir -p "${LCU_PLUGIN}/skills/lcu"
cp "${ROOT_DIR}/skills/desktop/lcu/SKILL.md" "${LCU_PLUGIN}/skills/lcu/SKILL.md"

echo "[synced] SSOT skills & rules -> plugins/antigravity/"

if [[ "${MODE}" == "sync-only" ]]; then
  exit 0
fi

if [[ "${#PLUGINS[@]}" -eq 0 ]]; then
  if [[ "${MODE}" == "plugins-json" ]]; then
    echo "Error: --plugins-json requires at least one plugin name." >&2
    exit 1
  fi
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      PLUGINS=("windows-computer-use" "neko-companion")
      ;;
    *)
      PLUGINS=("lcu" "neko-companion")
      ;;
  esac
fi

for plugin_name in "${PLUGINS[@]}"; do
  if [[ ! -d "${ROOT_DIR}/plugins/antigravity/${plugin_name}" ]]; then
    echo "Error: plugin '${plugin_name}' not found under ${ROOT_DIR}/plugins/antigravity/" >&2
    exit 1
  fi
done

AGY_CONFIG_DIR="${HOME}/.gemini/config"
AGY_PLUGINS_DIR="${AGY_CONFIG_DIR}/plugins"
REPO_PLUGINS_ROOT="${ROOT_DIR}/plugins/antigravity"
mkdir -p "${AGY_PLUGINS_DIR}"

if [[ "${MODE}" == "plugins-json" ]]; then
  PLUGINS_JSON="${AGY_CONFIG_DIR}/plugins.json"
  if command -v python3 >/dev/null 2>&1; then
    python3 - "${PLUGINS_JSON}" "${REPO_PLUGINS_ROOT}" "${PLUGINS[@]}" <<'PY'
import json
import os
import sys

plugins_json_path = sys.argv[1]
repo_plugins_root = os.path.normpath(sys.argv[2])
selected = sys.argv[3:]

data = {}
if os.path.exists(plugins_json_path):
    with open(plugins_json_path, "r", encoding="utf-8") as f:
        raw = f.read().strip()
        if raw:
            data = json.loads(raw)

entries = data.get("entries")
if not isinstance(entries, list):
    entries = []

filtered = [
    entry for entry in entries
    if not (isinstance(entry, dict) and os.path.normpath(str(entry.get("path", ""))) == repo_plugins_root)
]
filtered.append({
    "path": repo_plugins_root,
    "include_only": selected,
})
data["entries"] = filtered

with open(plugins_json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
PY
  elif command -v jq >/dev/null 2>&1; then
    selected_json="$(printf '%s\n' "${PLUGINS[@]}" | jq -R . | jq -s .)"
    if [[ -s "${PLUGINS_JSON}" ]]; then
      tmp_file="$(mktemp)"
      jq --arg path "${REPO_PLUGINS_ROOT}" --argjson inc "${selected_json}" '
        .entries = ((.entries // []) | map(select(.path != $path)) + [{"path": $path, "include_only": $inc}])
      ' "${PLUGINS_JSON}" > "${tmp_file}" && mv "${tmp_file}" "${PLUGINS_JSON}"
    else
      jq -n --arg path "${REPO_PLUGINS_ROOT}" --argjson inc "${selected_json}" '
        {"entries": [{"path": $path, "include_only": $inc}]}
      ' > "${PLUGINS_JSON}"
    fi
  else
    echo "Error: python3 or jq is required to update ${PLUGINS_JSON}" >&2
    exit 1
  fi
  echo "[configured] ${PLUGINS_JSON} -> include_only: [${PLUGINS[*]}]"

  # Remove symlinks pointing into this repo's plugins/antigravity/ to prevent duplicate discovery.
  for link in "${AGY_PLUGINS_DIR}"/*; do
    [[ -L "${link}" ]] || continue
    dest="$(readlink "${link}")"
    case "${dest}" in
      "${REPO_PLUGINS_ROOT}"/*)
        rm "${link}"
        echo "[unlinked] removed duplicate symlink ${link}"
        ;;
    esac
  done
  exit 0
fi

# 2. Symlink selected Antigravity plugins into ~/.gemini/config/plugins/
for plugin_name in "${PLUGINS[@]}"; do
  source_path="${REPO_PLUGINS_ROOT}/${plugin_name}"
  target="${AGY_PLUGINS_DIR}/${plugin_name}"

  if [[ -L "${target}" ]]; then
    current="$(readlink "${target}")"
    if [[ "${current}" == "${source_path}" ]]; then
      echo "[ok] symlink already up to date: ${target} -> ${source_path}"
      continue
    fi
    rm "${target}"
  elif [[ -e "${target}" ]]; then
    if [[ "${FORCE}" -eq 1 ]]; then
      rm -rf "${target}"
    else
      echo "[skip] ${target} exists as a real file/directory (pass --force to replace)" >&2
      continue
    fi
  fi

  ln -s "${source_path}" "${target}"
  echo "[linked] ${target} -> ${source_path}"
done
