$ErrorActionPreference = 'Stop'
$bytes = New-Object byte[] 32
$rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
try { $rng.GetBytes($bytes) } finally { $rng.Dispose() }
$env:ALODBE_API_TOKEN = [Convert]::ToBase64String($bytes)
Write-Host 'Session token (keep private):'
Write-Host $env:ALODBE_API_TOKEN
& (Join-Path $PSScriptRoot 'start_web.ps1')
