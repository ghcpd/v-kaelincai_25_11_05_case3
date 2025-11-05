# UI/UX Bug Detection & Fix - Checkout Page

This repo contains two projects: a buggy checkout UI (Project A) and the fixed version (Project B). Each project includes automated tests (Playwright) that emulate mobile viewports and simulate on-screen keyboard overlays.

Usage:
1. Install dependencies and Playwright broswer drivers for each project (or run run_all.sh to do everything):
   - Bash:
     - `bash run_all.sh`
   - PowerShell:
     - `.








- For physical device testing, run on an actual device and compare behaviors.- Accessibility: Project B adds ARIA attributes and scrollIntoView behavior to restore focus visibility.- Tests are deterministic simulations; keyboard overlays are emulated by injecting an element covering bottom of the viewport. This approximates keyboard occlusion for testing purposes.Notes:Artifacts will be saved to each project's `results/`, `screenshots/` and `logs/` directories and an aggregated report will be generated at `compare_report.md`.un_all.sh` (or run individual setup & test scripts for each project)