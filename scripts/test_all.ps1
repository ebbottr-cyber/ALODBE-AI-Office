$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$py = '.\.venv\Scripts\python.exe'
if (!(Test-Path $py)) { throw 'VENV_REQUIRED' }
& $py -m compileall -q office scripts tests
if ($LASTEXITCODE -ne 0) { throw 'COMPILE_FAILED' }
& $py -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { throw 'TEST_FAILED' }
& $py -m pip check
if ($LASTEXITCODE -ne 0) { throw 'DEPENDENCY_CHECK_FAILED' }
Write-Host 'TEST_COMMANDS_PASS_REVIEW_SKIPS'
