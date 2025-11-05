#!/usr/bin/env bash
set -e
# Run Project A
pushd Project_A_PreFix_UI
./run_tests.sh
popd
# Run Project B
pushd Project_B_PostFix_UI
./run_tests.sh
popd
# Collect results
mkdir -p results
cp Project_A_PreFix_UI/tests/results_pre.json results/results_pre.json || true
cp Project_B_PostFix_UI/tests/results_post.json results/results_post.json || true
cp Project_A_PreFix_UI/tests/screenshot_pre_*.png results/ 2>/dev/null || true
cp Project_B_PostFix_UI/tests/screenshot_post_*.png results/ 2>/dev/null || true
cp Project_A_PreFix_UI/tests/log_pre_*.txt results/ 2>/dev/null || true
cp Project_B_PostFix_UI/tests/log_post_*.txt results/ 2>/dev/null || true
# create a simple comparison markdown
python - << 'PY'
import json
with open('results/results_pre.json') as f: pre=json.load(f)
with open('results/results_post.json') as f: post=json.load(f)
report = []
for a,b in zip(pre,post):
    improvement = {
        'id':a['id'],
        'button_before':a['button_visible'],'button_after':b['button_visible'],
        'click_before':a['clickable'],'click_after':b['clickable']
    }
    report.append(improvement)
with open('compare_report.md','w') as f:
    f.write('# Compare Report\n\n')
    for r in report:
        f.write(str(r)+'\n')
print('Done')
PY
echo 'Compare report generated at compare_report.md'
