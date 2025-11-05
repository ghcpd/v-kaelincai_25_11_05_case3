$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root
Write-Host "Setting up Project A"
& bash "$root\Project_A_PreFix_UI\setup.sh"
Write-Host "Setting up Project B"
& bash "$root\Project_B_PostFix_UI\setup.sh"

Write-Host "Running tests: Project A"
& bash "$root\Project_A_PreFix_UI\run_tests.sh"
Write-Host "Running tests: Project B"
& bash "$root\Project_B_PostFix_UI\run_tests.sh"

Write-Host "Aggregating results"
mkdir -Force "$root\results" | Out-Null
Copy-Item -Force "$root\Project_A_PreFix_UI\results\results_pre.json" "$root\results\" -ErrorAction SilentlyContinue
Copy-Item -Force "$root\Project_B_PostFix_UI\results\results_post.json" "$root\results\" -ErrorAction SilentlyContinue

Write-Host "Generating compare report"
python "$root\compare_results.py"
Write-Host "Complete. See compare_report.md"
