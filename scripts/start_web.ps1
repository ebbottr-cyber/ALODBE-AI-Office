$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
if (!(Test-Path 'frontend/dist/index.html')) { throw 'FRONTEND_BUILD_REQUIRED' }
if ([string]::IsNullOrWhiteSpace($env:ALODBE_API_TOKEN) -or $env:ALODBE_API_TOKEN.Length -lt 32) { throw 'API_TOKEN_REQUIRED' }
& .\.venv\Scripts\python.exe -m uvicorn office.web_app:app --host 127.0.0.1 --port 9130 --workers 1
if ($LASTEXITCODE -ne 0) { throw 'WEB_START_FAILED' }
