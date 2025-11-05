Set-StrictMode -Version Latest
$here = Split-Path $MyInvocation.MyCommand.Path
Push-Location $here
python -m pip install -r requirements.txt
python -m playwright install chromium
python tests/test_post_ui.py
Pop-Location
