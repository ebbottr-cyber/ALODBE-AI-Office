$ErrorActionPreference = 'Stop'
Get-Command tailscale.exe -ErrorAction Stop | Out-Null
& tailscale.exe status
if ($LASTEXITCODE -ne 0) { throw 'TAILSCALE_STATUS_FAILED' }
& tailscale.exe serve status
if ($LASTEXITCODE -ne 0) { throw 'TAILSCALE_SERVE_STATUS_FAILED' }
Get-NetTCPConnection -State Listen -LocalPort 9130,19130 -ErrorAction SilentlyContinue | Select-Object LocalAddress,LocalPort,OwningProcess
Write-Host 'READ_ONLY_CHECK_COMPLETE'
