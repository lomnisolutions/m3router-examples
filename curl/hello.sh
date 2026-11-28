#!/usr/bin/env bash
# Usage: M3ROUTER_API_KEY=... ./hello.sh [model]
set -euo pipefail
MODEL="${1:-LingxiNova-M3}"
curl https://m3router.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${M3ROUTER_API_KEY}" \
  -d "{\"model\": \"${MODEL}\", \"messages\": [{\"role\": \"user\", \"content\": \"Hello\"}]}"
echo
