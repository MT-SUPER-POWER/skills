#!/bin/sh
set -eu

LCU_DIR="${LCU_HOME:-$HOME/.local/share/lcu/current}"
NODE_BIN="${LCU_DIR}/agent-tools/node/bin/node"
ADAPTER="${LCU_DIR}/adapters/antigravity.mjs"
LCU_BIN="${LCU_DIR}/bin/lcu"

if [ ! -x "${NODE_BIN}" ] || [ ! -f "${ADAPTER}" ] || [ ! -x "${LCU_BIN}" ]; then
  echo "LCU runtime not found under ${LCU_DIR}. Install LCU first or set LCU_HOME." >&2
  exit 1
fi

# exec preserves process.ppid (the Antigravity Language Server PID) so LCU's
# hook relay socket lookup by ancestor PID continues to match.
exec "${NODE_BIN}" "${ADAPTER}" "${LCU_BIN}"
