$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$secret = Join-Path (Get-Location) 'var\session.dpapi'
if (!(Test-Path -LiteralPath $secret)) { throw 'SESSION_SECRET_REQUIRED' }
$secure = Get-Content -LiteralPath $secret -Raw | ConvertTo-SecureString
$env:ALODBE_API_TOKEN = [System.Net.NetworkCredential]::new('', $secure).Password
try { & (Join-Path $PSScriptRoot 'start_web.ps1') } finally { Remove-Item Env:ALODBE_API_TOKEN -ErrorAction SilentlyContinue }
