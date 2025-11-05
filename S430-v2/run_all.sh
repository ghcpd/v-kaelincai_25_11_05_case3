#!/bin/bash
set -e
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"

# Run pre-fix
bash Project_A_PreFix_UI/run_tests.sh
# Run post-fix
bash Project_B_PostFix_UI/run_tests.sh

# aggregate
python tools/aggregate_results.py
