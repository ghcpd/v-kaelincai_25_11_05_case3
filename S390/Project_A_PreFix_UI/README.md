# Project A - Pre-Fix UI (Buggy)

This project reproduces a mobile checkout UI bug where the payment panel overlaps the address input, obscuring the Confirm button and preventing keyboard-aware scrolling.

To set up and run tests:
- Linux/Mac/Bash: `bash setup.sh && bash run_tests.sh`
- Windows/PowerShell: `.\setup.sh; .\run_tests.ps1`

Artifacts:
- `results/results_pre.json` contains the test results
- `screenshots/` contains `screenshot_pre_<case id>.png` images
- `logs/log_pre.txt` contains logs

Known issues reproduced:
- On small mobile viewports the Confirm button is often occluded and not clickable.
- Focused inputs at bottom of page are not scrolled into view because there is no JS handling keyboard overlay.
