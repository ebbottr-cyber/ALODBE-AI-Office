$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
New-Item -ItemType Directory -Path 'var' -Force | Out-Null
$secret = Join-Path (Get-Location) 'var\session.dpapi'
if (Test-Path -LiteralPath $secret) { throw 'SESSION_ALREADY_EXISTS' }
$bytes = New-Object byte[] 32
$rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
try { $rng.GetBytes($bytes) } finally { $rng.Dispose() }
$token = [Convert]::ToBase64String($bytes)
ConvertTo-SecureString $token -AsPlainText -Force | ConvertFrom-SecureString | Set-Content -LiteralPath $secret
Write-Host 'Private session token (do not share):'
Write-Host $token
