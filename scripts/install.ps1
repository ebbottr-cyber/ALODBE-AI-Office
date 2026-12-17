$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$python = 'C:\Python312\python.exe'
if (!(Test-Path $python)) { throw 'PYTHON312_REQUIRED' }
& $python -m venv .venv
if ($LASTEXITCODE -ne 0) { throw 'VENV_FAILED' }
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'DEPENDENCIES_FAILED' }
& .\.venv\Scripts\python.exe -m unittest discover -s tests -p test_core.py
if ($LASTEXITCODE -ne 0) { throw 'TEST_FAILED' }
Write-Host 'FOUNDATION_INSTALL_COMPLETE_CORE_TEST_ONLY'
