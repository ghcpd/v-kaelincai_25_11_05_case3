$root = Split-Path -Parent $MyInvocation.MyCommand.Path
& python "$root\tests\test_post_ui.py"
Write-Host "Project B tests completed"