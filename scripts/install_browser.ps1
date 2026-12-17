$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$py = '.\.venv\Scripts\python.exe'
if (!(Test-Path $py)) { throw 'FOUNDATION_INSTALL_REQUIRED' }
& $py -m pip install -r requirements-browser.txt
if ($LASTEXITCODE -ne 0) { throw 'BROWSER_DEPENDENCY_FAILED' }
& $py -m playwright install chromium
if ($LASTEXITCODE -ne 0) { throw 'CHROMIUM_INSTALL_FAILED' }
& $py -m unittest discover -s tests -p test_browser.py
if ($LASTEXITCODE -ne 0) { throw 'BROWSER_TEST_FAILED' }
Write-Host 'BROWSER_INSTALL_PASS'
