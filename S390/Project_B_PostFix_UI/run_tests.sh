#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
. "$ROOT/.venv/bin/activate" || true
python "$ROOT/tests/test_post_ui.py"

echo "Project B tests completed"