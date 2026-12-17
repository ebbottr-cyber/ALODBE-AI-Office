$ErrorActionPreference = 'Stop'
if (!$env:ALODBE_SEARXNG_URL) { throw 'SEARCH_ENDPOINT_NOT_CONFIGURED' }
$url = $env:ALODBE_SEARXNG_URL.TrimEnd('/') + '/search?q=ALODBE&format=json'
$result = Invoke-RestMethod -Uri $url -TimeoutSec 15
Write-Host ('SEARCH_RESULT_COUNT: ' + @($result.results).Count)
