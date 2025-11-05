import json, time, os, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data' / 'test_data.json'
RESULTS = ROOT / 'results' / 'results_post.json'
SCREEN_DIR = ROOT / 'screenshots'
LOG = ROOT / 'logs' / 'log_post.txt'

PORT = 8001
SERVER = ROOT / 'server' / 'server.py'

with open(LOG, 'w') as logf:
    logf.write('Starting Post-Fix UI tests\n')

with open(DATA) as f:
    tests = json.load(f)

results = []

# start server
server_proc = subprocess.Popen([sys.executable, str(SERVER), str(PORT), str(ROOT / 'src')], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
# wait a moment for server to start
time.sleep(1)

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for t in tests:
            viewport = t['viewport']
            dpr = t.get('dpr', 1)
            keyboard = t.get('keyboard_height', 300)
            test_id = t['id']

            context = browser.new_context(viewport={'width': viewport[0], 'height': viewport[1]}, device_scale_factor=dpr)
            page = context.new_page()

            page.goto(f'http://localhost:{PORT}/index.html')
            time.sleep(0.2)

            # simulate keyboard overlay by inject a blocking element
            page.evaluate(f"""
                (()=>{{
                    let existing = document.getElementById('keyboard-overlay');
                    if(existing) existing.remove();
                    let kb = document.createElement('div');
                    kb.id='keyboard-overlay';
                    kb.style.position='fixed';
                    kb.style.left='0px';
                    kb.style.right='0px';
                    kb.style.bottom='0px';
                    kb.style.height='{keyboard}px';
                    kb.style.zIndex='9998';
                    kb.style.background='rgba(0,0,0,0.08)';
                    kb.style.pointerEvents='auto';

                    document.body.appendChild(kb);
                }})();"""
            )

            # fill inputs
            page.fill('#name', str(t['input_data'].get('name', '')))
            page.fill('#address', str(t['input_data'].get('address') or ''))
            page.fill('#city', str(t['input_data'].get('city') or ''))
            page.fill('#postal', str(t['input_data'].get('postal') or ''))

            # focus last input to simulate keyboard opening
            page.focus('#postal')
            time.sleep(0.3)

            # get element rect
            rect = page.eval_on_selector('#confirm', 'el => { const r = el.getBoundingClientRect(); return {x:r.x,y:r.y,width:r.width,height:r.height,top:r.top,bottom:r.bottom,left:r.left,right:r.right}; }')
            viewport_height = viewport[1]
            button_visible = rect['bottom'] <= (viewport_height - keyboard)

            # hit-test via elementFromPoint
            mid_x = rect['left'] + rect['width']/2
            mid_y = rect['top'] + rect['height']/2
            hit = page.evaluate(f"document.elementFromPoint({mid_x},{mid_y})?.id || document.elementFromPoint({mid_x},{mid_y})?.className || 'none';")
            clickable = (hit == 'confirm' or 'confirm' in str(hit))

            # try click
            clicked = False
            try:
                page.click('#confirm', timeout=2000)
                clicked = True
            except Exception as e:
                clicked = False

            # screenshot
            ss_path = SCREEN_DIR / f'screenshot_post_{test_id}.png'
            page.screenshot(path=str(ss_path), full_page=True)

            # annotate screenshot
            img = Image.open(str(ss_path)).convert('RGBA')
            draw = ImageDraw.Draw(img)
            # compute scale ratio from viewport height and image height
            img_w, img_h = img.size
            scale = img_w/viewport[0]
            box = [rect['left']*scale, rect['top']*scale, (rect['left']+rect['width'])*scale, (rect['top']+rect['height'])*scale]
            draw.rectangle(box, outline=(0,255,0,255), width=4)
            try:
                font = ImageFont.load_default()
            except Exception:
                font = None
            draw.text((10,10), f"kb:{keyboard} bVisible:{button_visible} clickable:{clickable}", fill=(255,255,255,255), font=font)
            img.save(str(ss_path))

            # log
            with open(LOG, 'a') as logf:
                logf.write(f"test {test_id}: rect={rect} kb={keyboard} button_visible={button_visible} clickable_hit={clickable} clicked={clicked}\n")

            results.append({
                'id':test_id,
                'viewport':viewport,
                'keyboard_height':keyboard,
                'button_visible':button_visible,
                'button_clickable':clickable,
                'clicked':clicked,
                'rect':rect,
                'screenshot':str(ss_path)
            })

            context.close()

        with open(RESULTS, 'w') as rf:
            json.dump({'results':results}, rf, indent=2)

        browser.close()
finally:
    server_proc.terminate()
    server_proc.wait()
