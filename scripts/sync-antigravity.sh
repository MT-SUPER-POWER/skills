#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FORCE=0
if [[ "${1:-}" == "--force" ]]; then
  FORCE=1
fi

# 1. Sync SSOT skills & rules into plugins/antigravity/
NEKO_PLUGIN="${ROOT_DIR}/plugins/antigravity/neko-companion"
mkdir -p "${NEKO_PLUGIN}/skills/neko-companion" "${NEKO_PLUGIN}/rules"
cp "${ROOT_DIR}/skills/persona/neko-companion/SKILL.md" "${NEKO_PLUGIN}/skills/neko-companion/SKILL.md"
cp "${ROOT_DIR}/rules/persona/neko-persona.md" "${NEKO_PLUGIN}/rules/AGENTS.md"

WIN_PLUGIN="${ROOT_DIR}/plugins/antigravity/windows-computer-use"
mkdir -p "${WIN_PLUGIN}/skills/windows-computer-use"
cp "${ROOT_DIR}/skills/desktop/windows-computer-use/SKILL.md" "${WIN_PLUGIN}/skills/windows-computer-use/SKILL.md"

# 2. Symlink every Antigravity plugin into ~/.gemini/config/plugins/
AGY_PLUGINS_DIR="${HOME}/.gemini/config/plugins"
mkdir -p "${AGY_PLUGINS_DIR}"

for plugin_dir in "${ROOT_DIR}/plugins/antigravity/"*/; do
  [[ -d "${plugin_dir}" ]] || continue
  plugin_name="$(basename "${plugin_dir}")"
  target="${AGY_PLUGINS_DIR}/${plugin_name}"
  source_path="${plugin_dir%/}"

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
