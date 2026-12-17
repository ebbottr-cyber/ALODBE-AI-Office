$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$py = '.\.venv\Scripts\python.exe'
if (!(Test-Path $py)) { throw 'FOUNDATION_INSTALL_REQUIRED' }
& $py -m pip install -r requirements-scraping.txt
if ($LASTEXITCODE -ne 0) { throw 'SCRAPLING_INSTALL_FAILED' }
& $py -m unittest discover -s tests -p test_scraping.py
if ($LASTEXITCODE -ne 0) { throw 'SCRAPLING_TEST_FAILED' }
Write-Host 'SCRAPLING_INSTALL_PASS'
