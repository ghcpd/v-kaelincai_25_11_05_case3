# UI/UX Bug Reproduction and Fix

This repository contains two projects demonstrating a mobile UI/UX defect and its remediation.

- Project_A_PreFix_UI: Reproduces the bug where the payment panel overlaps the address input and obscures the confirm button on mobile viewport. Keyboard overlay simulation is used.
- Project_B_PostFix_UI: Fixed version with responsive layout, keyboard-aware scrolling, and accessibility improvements.

Acceptance JSON example for test scenario:
{ "viewport": [375,812], "keyboard_height": 320, "expected": { "button_visible": true, "button_clickable": true, "input_visible": true } }

Test Data Generation: see project data/test_data.json for each project which contains at least five test vectors covering mobile portrait, narrow/short, keyboard overlays, orientation change, and edge cases.

Run both projects:

1. Ensure Python is installed.
2. Run run_all.sh

This will run the tests for both projects, capture screenshots, aggregate results, and write compare_report.md.
