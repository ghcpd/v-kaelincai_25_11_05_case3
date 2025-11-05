#!/usr/bin/env bash
set -e
python -m pip install -r requirements.txt
python -m playwright install chromium
# start server in background
python server/server.py &
SERVER_PID=$!
sleep 1
python tests/test_pre_ui.py
kill $SERVER_PID || true
echo 'Artifacts in results/'
