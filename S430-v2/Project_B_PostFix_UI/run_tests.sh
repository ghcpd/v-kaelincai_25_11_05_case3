#!/bin/bash
set -e
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"
if [ -z "${CI}" ]; then
  echo "Install dependencies..."
  python -m pip install -r requirements.txt
  python -m playwright install chromium
fi
python tests/test_post_ui.py
