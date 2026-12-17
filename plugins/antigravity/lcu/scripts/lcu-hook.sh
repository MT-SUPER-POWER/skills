#!/bin/sh
set -eu

LCU_DIR="${LCU_HOME:-$HOME/.local/share/lcu/current}"
NODE_BIN="${LCU_DIR}/agent-tools/node/bin/node"
ADAPTER="${LCU_DIR}/adapters/antigravity.mjs"

if [ ! -x "${NODE_BIN}" ] || [ ! -f "${ADAPTER}" ]; then
  printf '{}'
  exit 0
fi

exec "${NODE_BIN}" "${ADAPTER}" --hook
