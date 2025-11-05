$root = Split-Path -Parent $MyInvocation.MyCommand.Path
& python "$root\tests\test_pre_ui.py"
Write-Host "Project A tests completed"