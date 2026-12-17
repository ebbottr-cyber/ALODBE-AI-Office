$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$os = Get-CimInstance Win32_OperatingSystem
$cpu = Get-CimInstance Win32_ComputerSystem
$drive = Get-PSDrive -Name (Get-Item .).PSDrive.Name
$ports = @(Get-NetTCPConnection -State Listen -LocalPort 9130,19130 -ErrorAction SilentlyContinue)
[PSCustomObject]@{
 OS = $os.Caption
 LogicalProcessors = $cpu.NumberOfLogicalProcessors
 TotalGiB = [math]::Round($os.TotalVisibleMemorySize / 1MB,2)
 FreeGiB = [math]::Round($os.FreePhysicalMemory / 1MB,2)
 DiskFreeGiB = [math]::Round($drive.Free / 1GB,2)
 Python312 = Test-Path 'C:\Python312\python.exe'
 Node = [bool](Get-Command node.exe -ErrorAction SilentlyContinue)
 Ollama = [bool](Get-Command ollama.exe -ErrorAction SilentlyContinue)
 Tailscale = [bool](Get-Command tailscale.exe -ErrorAction SilentlyContinue)
 LocalPort9130Free = !($ports | Where-Object LocalPort -eq 9130)
 ProposedPort19130Free = !($ports | Where-Object LocalPort -eq 19130)
} | Format-List
Write-Host 'READ_ONLY_PREFLIGHT_COMPLETE'
