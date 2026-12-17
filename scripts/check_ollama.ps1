$ErrorActionPreference = 'Stop'
if (!(Get-Command ollama -ErrorAction SilentlyContinue)) { throw 'OLLAMA_NOT_INSTALLED' }
ollama --version
Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/tags' -TimeoutSec 5
Write-Host 'OLLAMA_CONNECTIVITY_PASS'
