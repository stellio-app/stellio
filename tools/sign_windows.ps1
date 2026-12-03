# Stellio 1.2.9 — signature Authenticode facultative (Windows). Sans certificat configuré, ne fait RIEN et réussit.
#   Secrets GitHub : WINDOWS_CERTIFICATE (fichier .pfx encodé en base64), WINDOWS_CERTIFICATE_PWD.
#   Usage : pwsh tools/sign_windows.ps1 <fichier.exe> [<autre.exe> ...]
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Files)
$ErrorActionPreference = 'Stop'
if (-not $env:WINDOWS_CERTIFICATE) {
  Write-Host 'Aucun certificat Windows configure (secret WINDOWS_CERTIFICATE absent) : executable laisse non signe.'
  exit 0
}
$pfx = Join-Path $env:RUNNER_TEMP 'stellio-codesign.pfx'
try {
  [IO.File]::WriteAllBytes($pfx, [Convert]::FromBase64String($env:WINDOWS_CERTIFICATE))
  $st = Get-ChildItem "${env:ProgramFiles(x86)}\Windows Kits\10\bin\*\x64\signtool.exe" -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -First 1
  if (-not $st) { throw 'signtool.exe introuvable sur ce poste.' }
  foreach ($f in $Files) {
    & $st.FullName sign /fd SHA256 /td SHA256 /tr 'http://timestamp.digicert.com' /f $pfx /p $env:WINDOWS_CERTIFICATE_PWD $f
    if ($LASTEXITCODE -ne 0) { throw "Echec de signature : $f" }
    & $st.FullName verify /pa $f
    if ($LASTEXITCODE -ne 0) { throw "Signature non verifiable : $f" }
    Write-Host "Signe : $f"
  }
} finally {
  if (Test-Path $pfx) { Remove-Item $pfx -Force }
}
