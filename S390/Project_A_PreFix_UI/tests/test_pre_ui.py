import json
import os
import time
import subprocess
from playwright.sync_api import sync_playwright
from http.server import HTTPServer
import threading
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_FILE = os.path.join(ROOT, 'data', 'test_data.json')
RESULTS_DIR = os.path.join(ROOT, 'results')
SCREENSHOTS_DIR = os.path.join(ROOT, 'screenshots')
LOG_FILE = os.path.join(ROOT, 'logs', 'log_pre.txt')

os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
os.makedirs(os.path.join(ROOT, 'logs'), exist_ok=True)

# Start server
server_proc = None

port = 8001

# using server.py in the repo
server_cmd = [sys.executable, os.path.join(ROOT, 'server', 'server.py'), '--port', str(port)]
server_proc = subprocess.Popen(server_cmd)
print('Started server with PID', server_proc.pid)

log_f = open(LOG_FILE, 'w', encoding='utf-8')
log_f.write('Starting tests\n')

with open(DATA_FILE, 'r', encoding='utf-8') as f:
    cases = json.load(f)

results = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for c in cases:
        case_id = c['id']
        viewport = c['viewport']
        dpr = c.get('dpr', 2)
        keyboard = c.get('keyboard_height', 320)

        context = browser.new_context(viewport={"width": viewport[0], "height": viewport[1]}, device_scale_factor=dpr)
        page = context.new_page()
        # capture console and page errors
        page.on('console', lambda msg: log_f.write(f'[{case_id}] Console[{msg.type}]: {msg.text()}\n'))
        page.on('pageerror', lambda exc: log_f.write(f'[{case_id}] PageError: {exc}\n'))
        try:
            url = f'http://127.0.0.1:{port}/index.html'
            page.goto(url)
            # Inject keyboard overlay to simulate occlusion
            page.evaluate(f"(() => {{ let el = document.createElement('div'); el.id='keyboard-overlay'; el.style.position='fixed'; el.style.left='0'; el.style.right='0'; el.style.bottom='0'; el.style.height='{keyboard}px'; el.style.background='rgba(0,0,0,0.1)'; el.style.zIndex='9999'; document.body.appendChild(el); }})()")

            # Focus the address input and measure
            page.focus('#address')
            time.sleep(0.5)
            bbox_input = page.evaluate("() => document.getElementById('address').getBoundingClientRect().toJSON()")
            bbox_button = page.evaluate("() => document.getElementById('confirm').getBoundingClientRect().toJSON()")
            viewport_height = viewport[1]

            # Save a DOM snapshot for further analysis
            dom_snapshot_path = os.path.join(RESULTS_DIR, f'dom_pre_{case_id}.html')
            with open(dom_snapshot_path, 'w', encoding='utf-8') as domf:
                domf.write(page.content())

            # Determine visibility vs keyboard overlay
            input_visible = not (bbox_input['bottom'] > viewport_height - keyboard)
            button_visible = not (bbox_button['bottom'] > viewport_height - keyboard)

            # Try clicking the confirm button
            click_success = False
            try:
                page.click('#confirm')
                click_success = page.wait_for_selector('#status', timeout=1000) is not None
            except Exception as e:
                click_success = False

            screenshot_path = os.path.join(SCREENSHOTS_DIR, f'screenshot_pre_{case_id}.png')
            page.screenshot(path=screenshot_path, full_page=True)

            results.append({
                'id': case_id,
                'viewport': viewport,
                'keyboard': keyboard,
                'input_visible': input_visible,
                'button_visible': button_visible,
                'button_clickable': click_success,
                'bbox_input': bbox_input,
                'bbox_button': bbox_button,
                'screenshot': screenshot_path
            })
            print('Completed case', case_id)
        finally:
            context.close()

    browser.close()

# Save results
with open(os.path.join(RESULTS_DIR, 'results_pre.json'), 'w', encoding='utf-8') as rf:
    json.dump({'results': results}, rf, indent=2)

# Stop server
server_proc.terminate()
print('Server terminated')

# Write summary log
log_f.write('Completed tests\n')
log_f.close()

print('Results saved to', RESULTS_DIR)
