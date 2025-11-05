import json, os, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(ROOT, 'data', 'test_data.json')
OUT_DIR = os.path.join(ROOT, 'results')
os.makedirs(OUT_DIR, exist_ok=True)

with open(DATA_PATH) as f:
    tests = json.load(f)

results = []

print('Starting tests for Project A (Pre-Fix)')
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for tc in tests:
        log_path = os.path.join(OUT_DIR, f'log_pre_{tc["id"]}.txt')
        logs = []
        id = tc['id']
        w, h = tc['viewport']
        dpr = tc.get('dpr', 1)
        k = tc.get('keyboard_height', 0)
        page = browser.new_page(viewport={'width':w,'height':h}, device_scale_factor=dpr)
        page.goto('http://localhost:8001')
        # inject keyboard overlay simulation
        page.evaluate("(k) => { let el=document.createElement('div'); el.id='keyboard-sim'; el.style.position='fixed'; el.style.left='0'; el.style.right='0'; el.style.bottom='0'; el.style.height=k+'px'; el.style.background='rgba(0,0,0,0.1)'; document.body.appendChild(el); }", k)
        # focus address
        page.click('#address')
        time.sleep(0.5)
        # attach console log capture
        page.on('console', lambda msg: logs.append(f"{msg.type}: {msg.text}"))
        # take screenshot
        screenshot = os.path.join(OUT_DIR, f'screenshot_pre_{id}.png')
        page.screenshot(path=screenshot, full_page=True)
        # element bounds
        btn = page.query_selector('#confirm')
        btn_box = btn.bounding_box()
        # check overlap with keyboard
        keyboard_box = page.evaluate('() => { const el = document.getElementById("keyboard-sim"); return el && el.getBoundingClientRect(); }')
        input_box = page.query_selector('#address').bounding_box()
        button_visible = True
        if keyboard_box and btn_box:
            kb_top = keyboard_box['y']
            kb_top = kb_top
            if btn_box['y'] + btn_box['height'] > kb_top:
                button_visible = False
        input_visible = True
        if keyboard_box and input_box:
            if input_box['y'] + input_box['height'] > (keyboard_box['y']):
                input_visible = False
        # clickability via try click
        try:
            btn.click(timeout=1000)
            clickable = True
        except Exception as e:
            clickable = False
        results.append({'id':id,'button_visible':button_visible,'input_visible':input_visible,'clickable':clickable,'screenshot':screenshot})
        print('Test', id, '->', results[-1])
        with open(log_path,'w') as lf:
            lf.write('\n'.join(logs))
        page.close()
    browser.close()

with open(os.path.join(OUT_DIR,'results_pre.json'),'w') as f:
    json.dump(results,f,indent=2)

print('Done')
