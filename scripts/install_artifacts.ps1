$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$py = '.\.venv\Scripts\python.exe'
& $py -m pip install -r requirements-artifacts.txt
if ($LASTEXITCODE -ne 0) { throw 'ARTIFACT_INSTALL_FAILED' }
& $py -m unittest discover -s tests -p test_artifacts.py
if ($LASTEXITCODE -ne 0) { throw 'ARTIFACT_TEST_FAILED' }
