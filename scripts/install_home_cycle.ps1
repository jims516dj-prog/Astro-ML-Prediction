# Sets up the Windows scheduled task that runs scripts/home_cycle.sh (the live cycle with API-Football, from
# your home IP). Run once, in PowerShell, from the project folder:
#   powershell -ExecutionPolicy Bypass -File scripts\install_home_cycle.ps1
# It runs 5 minutes after you log on and every 6 hours while the computer is on; a run missed while the PC
# was off starts as soon as it is back. To remove it:
#   Unregister-ScheduledTask -TaskName "Astro home cycle" -Confirm:$false
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$bash = @("$env:ProgramFiles\Git\bin\bash.exe", "${env:ProgramFiles(x86)}\Git\bin\bash.exe",
          "$env:LocalAppData\Programs\Git\bin\bash.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $bash) { throw "Git Bash not found: install Git for Windows (https://git-scm.com/download/win)." }
if (-not (Test-Path (Join-Path $repo ".home_cycle.env"))) {
  Write-Warning "No .home_cycle.env yet: create it in $repo with one line API_FOOTBALL_KEY=your-key before the first run."
}
$script = ($repo -replace '\\', '/') + "/scripts/home_cycle.sh"
$action = New-ScheduledTaskAction -Execute $bash -Argument "-lc `"'$script'`"" -WorkingDirectory $repo
$atLogon = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
$atLogon.Delay = "PT5M"
$every6h = New-ScheduledTaskTrigger -Once -At (Get-Date).Date.AddHours(1) -RepetitionInterval (New-TimeSpan -Hours 6)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -RunOnlyIfNetworkAvailable `
  -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 1) -AllowStartIfOnBatteries
Register-ScheduledTask -TaskName "Astro home cycle" -Action $action -Trigger @($atLogon, $every6h) `
  -Settings $settings -Description "Astro Football Lab: live cycle with API-Football from this computer" -Force | Out-Null
Write-Host "Scheduled task 'Astro home cycle' installed. Log: $repo\data\home_cycle.log"
