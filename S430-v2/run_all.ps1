Set-StrictMode -Version Latest
$base = Split-Path $MyInvocation.MyCommand.Path
& "${base}\Project_A_PreFix_UI\run_tests.ps1"
& "${base}\Project_B_PostFix_UI\run_tests.ps1"
python "${base}\tools\aggregate_results.py"
