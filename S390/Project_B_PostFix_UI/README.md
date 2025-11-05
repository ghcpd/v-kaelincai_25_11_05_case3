# Project B - Post-Fix UI (Fixed)

This project includes corrected CSS and JS that ensure form inputs are visible when focused, the payment panel does not obscure content, and keyboard overlays are handled.

To set up and run tests:
- Linux/Mac/Bash: `bash setup.sh && bash run_tests.sh`
- Windows/PowerShell: `.\setup.sh; .\run_tests.ps1`

Artifacts:
- `results/results_post.json` contains the test results
- `screenshots/` contains `screenshot_post_<case id>.png` images
- `logs/log_post.txt` contains logs

Fixes implemented:
- Proper padding-bottom on content to accommodate fixed payment panel
- `scrollIntoView` on focus events to ensure inputs are visible above the keyboard
- Accessibility: aria-required attributes added, focus management
