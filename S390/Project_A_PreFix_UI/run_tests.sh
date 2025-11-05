#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
. "$ROOT/.venv/bin/activate" || true
python "$ROOT/tests/test_pre_ui.py"

echo "Project A tests completed"