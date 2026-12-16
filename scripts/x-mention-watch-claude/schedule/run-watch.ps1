# Windows wrapper. Load %USERPROFILE%\.x-watch\env, then run the watcher.
# Do not put the token in this script or in the Task Scheduler action.
$ErrorActionPreference = "Stop"

$envFile = if ($env:X_WATCH_ENV) { $env:X_WATCH_ENV } else { Join-Path $env:USERPROFILE ".x-watch\env" }
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$watchScript = if ($env:X_WATCH_SCRIPT) { $env:X_WATCH_SCRIPT } else { Join-Path $scriptDir "..\scripts\x-mention-watch.mjs" }

if (-not (Test-Path $envFile)) {
  Write-Error "Missing $envFile — copy schedule/env.example there and add X_BEARER_TOKEN."
  exit 2
}

Get-Content $envFile | ForEach-Object {
  $line = $_.Trim()
  if ($line -eq "" -or $line.StartsWith("#")) { return }
  $parts = $line -split "=", 2
  if ($parts.Length -ne 2) { return }
  $name = $parts[0].Trim()
  $value = $parts[1].Trim().Trim("'").Trim('"')
  [System.Environment]::SetEnvironmentVariable($name, $value, "Process")
}

if (-not $env:X_BEARER_TOKEN -or $env:X_BEARER_TOKEN -eq "replace_me") {
  Write-Error "X_BEARER_TOKEN is not set in the env file."
  exit 2
}

$dir = Join-Path $env:USERPROFILE ".x-watch"
New-Item -ItemType Directory -Force -Path $dir | Out-Null

& node $watchScript --notify --window @args
exit $LASTEXITCODE
