[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$python = 'C:\Python312\python.exe'
if (!(Test-Path $python)) { throw 'PYTHON312_REQUIRED' }
if (!(Get-Command npm.cmd -ErrorAction SilentlyContinue)) { throw 'NODE_REQUIRED' }
if (Get-NetTCPConnection -LocalPort 9130 -State Listen -ErrorAction SilentlyContinue) { throw 'PORT_9130_IN_USE' }
$disk = Get-PSDrive -Name ([IO.Path]::GetPathRoot($root).Substring(0,1))
if ($disk.Free -lt 25GB) { throw 'DISK_SPACE_REQUIRED_25GB' }
$os = Get-CimInstance Win32_OperatingSystem
if ($os.FreePhysicalMemory -lt 4MB) { throw 'FREE_RAM_REQUIRED_4GIB' }
& $python -m venv .venv
if ($LASTEXITCODE -ne 0) { throw 'VENV_FAILED' }
$py = Join-Path $root '.venv\Scripts\python.exe'
& $py -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'DEPENDENCIES_FAILED' }
& $py -m compileall -q office scripts tests
if ($LASTEXITCODE -ne 0) { throw 'COMPILE_FAILED' }
& $py -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { throw 'TEST_FAILED' }
& $py -m pip check
if ($LASTEXITCODE -ne 0) { throw 'DEPENDENCY_CHECK_FAILED' }
Push-Location frontend
try {
    & npm.cmd install --no-audit --no-fund
    if ($LASTEXITCODE -ne 0) { throw 'NPM_INSTALL_FAILED' }
    & npm.cmd run build
    if ($LASTEXITCODE -ne 0) { throw 'FRONTEND_BUILD_FAILED' }
} finally { Pop-Location }
if (!(Test-Path 'frontend/dist/index.html')) { throw 'BUILD_MISSING' }
Write-Host 'CORE_INSTALL_COMPLETE_REVIEW_TEST_SKIPS'
Write-Host 'AUTOSTART: OFF'
Write-Host 'EXTERNAL_SERVICES_CHANGED: FALSE'
