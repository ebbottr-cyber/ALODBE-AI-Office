$ErrorActionPreference = 'Stop'
Set-Location (Join-Path (Split-Path -Parent $PSScriptRoot) 'frontend')
if (!(Get-Command npm.cmd -ErrorAction SilentlyContinue)) { throw 'NODE_REQUIRED' }
& npm.cmd install
if ($LASTEXITCODE -ne 0) { throw 'NPM_INSTALL_FAILED' }
& npm.cmd run build
if ($LASTEXITCODE -ne 0) { throw 'FRONTEND_BUILD_FAILED' }
Write-Host 'FRONTEND_BUILD_PASS'
