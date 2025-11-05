#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"

# Setup both projects
bash "$ROOT/Project_A_PreFix_UI/setup.sh" || true
bash "$ROOT/Project_B_PostFix_UI/setup.sh" || true

# Run tests for both
bash "$ROOT/Project_A_PreFix_UI/run_tests.sh"
bash "$ROOT/Project_B_PostFix_UI/run_tests.sh"

# Aggregate results
mkdir -p "$ROOT/results"
cp Project_A_PreFix_UI/results/results_pre.json "$ROOT/results/" || true
cp Project_B_PostFix_UI/results/results_post.json "$ROOT/results/" || true

# Generate compare report
python "$ROOT/compare_results.py"

echo "All done. Artifacts in $ROOT/results and compare_report.md"
