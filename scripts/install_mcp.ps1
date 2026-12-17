$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$py = '.\.venv\Scripts\python.exe'
if (!(Test-Path $py)) { throw 'FOUNDATION_INSTALL_REQUIRED' }
& $py -m pip install -r requirements-mcp.txt
if ($LASTEXITCODE -ne 0) { throw 'MCP_INSTALL_FAILED' }
& $py -m unittest discover -s tests -p test_mcp_tools.py
if ($LASTEXITCODE -ne 0) { throw 'MCP_TEST_FAILED' }
Write-Host 'MCP_INSTALL_PASS'
