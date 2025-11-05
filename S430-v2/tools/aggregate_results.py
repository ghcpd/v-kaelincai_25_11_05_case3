import json, os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
pre = ROOT / 'Project_A_PreFix_UI' / 'results' / 'results_pre.json'
post = ROOT / 'Project_B_PostFix_UI' / 'results' / 'results_post.json'
agg = ROOT / 'results'
agg.mkdir(exist_ok=True)

with open(pre) as f:
    preR = json.load(f)['results']
with open(post) as f:
    postR = json.load(f)['results']

# Map by id
pre_map = {r['id']:r for r in preR}
post_map = {r['id']:r for r in postR}

summary = []
for id in pre_map:
    before = pre_map[id]
    after = post_map.get(id)
    s = {
        'id': id,
        'before_visible': before['button_visible'],
        'after_visible': after['button_visible'] if after else None,
        'before_click': before['clicked'],
        'after_click': after['clicked'] if after else None,
        'screenshot_before': before['screenshot'],
        'screenshot_after': after['screenshot'] if after else None,
    }
    summary.append(s)

with open(agg / 'summary_results.json','w') as f:
    json.dump(summary, f, indent=2)

# Compose a markdown compare report
md = ROOT / 'compare_report.md'
with open(md, 'w') as f:
    f.write('# Compare Report\n\n')
    visible_before = sum([1 for s in summary if s['before_visible']])
    visible_after = sum([1 for s in summary if s['after_visible']])
    click_before = sum([1 for s in summary if s['before_click']])
    click_after = sum([1 for s in summary if s['after_click']])
    def pct(a,b): return f"{(100*a/b):.1f}%" if b>0 else 'N/A'
    f.write(f'* Visible before: {visible_before}/{len(summary)} ({pct(visible_before,len(summary))})\n')
    f.write(f'* Visible after: {visible_after}/{len(summary)} ({pct(visible_after,len(summary))})\n')
    f.write(f'* Clickable before: {click_before}/{len(summary)} ({pct(click_before,len(summary))})\n')
    f.write(f'* Clickable after: {click_after}/{len(summary)} ({pct(click_after,len(summary))})\n')

    for s in summary:
        f.write('---\n')
        f.write(f"## {s['id']}\n")
        f.write(f"Before visible: {s['before_visible']} \n\n")
        f.write(f"After visible: {s['after_visible']} \n\n")
        f.write(f"![before]({s['screenshot_before']})\n\n")
        if s['screenshot_after']:
            f.write(f"![after]({s['screenshot_after']})\n\n")

print('compare_report.md created')
