$ErrorActionPreference = 'Stop'
$cmd = Get-Command hermes -ErrorAction SilentlyContinue
if (!$cmd) { Write-Host 'HERMES_NOT_FOUND'; exit 2 }
Write-Host ('HERMES_PATH: ' + $cmd.Source)
& hermes --version
if ($LASTEXITCODE -ne 0) { throw 'HERMES_VERSION_CHECK_FAILED' }
Write-Host 'HERMES_DISCOVERY_PASS'
Write-Host 'LIVE_INTEGRATION_NOT_VALIDATED'
