import json
import os

ROOT = os.path.abspath(os.path.dirname(__file__))
pre_path = os.path.join(ROOT, 'Project_A_PreFix_UI', 'results', 'results_pre.json')
post_path = os.path.join(ROOT, 'Project_B_PostFix_UI', 'results', 'results_post.json')
output_md = os.path.join(ROOT, 'compare_report.md')

pre = {'results': []}
post = {'results': []}
if os.path.exists(pre_path):
    pre = json.load(open(pre_path))
if os.path.exists(post_path):
    post = json.load(open(post_path))

# Build a case map
post_map = {r['id']: r for r in post.get('results', [])}

lines = []
lines.append('# Compare Report: UI/UX Fix - Checkout Page')
lines.append('\n')
lines.append('This report summarizes before/after test results and visual artifacts for the checkout UI fix.')
lines.append('\n')
lines.append('## Summary Metrics')

total = len(pre.get('results', []))
if total == 0:
    lines.append('No pre-fix results found.')
else:
    # Compute metrics
    def metric_count(results, key):
        return sum(1 for r in results if r.get(key))

    pre_visible = metric_count(pre['results'], 'button_visible')
    post_visible = metric_count(post['results'], 'button_visible')
    pre_click = metric_count(pre['results'], 'button_clickable')
    post_click = metric_count(post['results'], 'button_clickable')

    def percent(n):
        return round((n/total)*100, 1)

    lines.append(f'- Pre-Fix button visible: {pre_visible}/{total} ({percent(pre_visible)}%)')
    lines.append(f'- Post-Fix button visible: {post_visible}/{total} ({percent(post_visible)}%)')
    lines.append(f'- Pre-Fix button clickable: {pre_click}/{total} ({percent(pre_click)}%)')
    lines.append(f'- Post-Fix button clickable: {post_click}/{total} ({percent(post_click)}%)')
    lines.append(f'- Improvement (clickable): {percent(post_click - pre_click)} percentage points')
    lines.append(f'- Improvement (visible): {percent(post_visible - pre_visible)} percentage points')

lines.append('\n')
lines.append('## Per-case Comparison')
for r in pre.get('results', []):
    case_id = r['id']
    lines.append(f'### Case {case_id}')
    lines.append(f'- Pre: input_visible={r.get("input_visible")}, button_visible={r.get("button_visible")}, button_clickable={r.get("button_clickable")}')
    pp = post_map.get(case_id)
    if pp:
        lines.append(f'- Post: input_visible={pp.get("input_visible")}, button_visible={pp.get("button_visible")}, button_clickable={pp.get("button_clickable")}')
        pre_s = f'Project_A_PreFix_UI/screenshots/{os.path.basename(r.get("screenshot"))}'
        post_s = f'Project_B_PostFix_UI/screenshots/{os.path.basename(pp.get("screenshot"))}'
        lines.append(f'  - Pre screenshot: {pre_s}')
        lines.append(f'  - Post screenshot: {post_s}')
        lines.append(f'  - Pre thumbnail: ![]({pre_s})')
        lines.append(f'  - Post thumbnail: ![]({post_s})')
    else:
        lines.append('- Post: No data found')
    lines.append('\n')

with open(output_md, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print('compare_report.md written')
