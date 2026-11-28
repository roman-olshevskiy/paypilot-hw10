# Run from PowerShell: . .\tools\enter-hw10.ps1
$hw10Root = Split-Path -Parent $PSScriptRoot
$hw10Venv = Join-Path $hw10Root '.venv\Scripts'
$hw10Claude = Join-Path $env:USERPROFILE '.local\bin'
$env:Path = "$hw10Venv;$hw10Claude;$env:Path"
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PYTHONUTF8 = '1'
$hw10EnvFile = Join-Path $hw10Root '.env'
if (Test-Path -LiteralPath $hw10EnvFile) {
    foreach ($hw10Line in Get-Content -LiteralPath $hw10EnvFile -Encoding UTF8) {
        if ($hw10Line -match '^ANTHROPIC_API_KEY=(.+)$') {
            $env:ANTHROPIC_API_KEY = $Matches[1].Trim().Trim('"').Trim("'")
        }
    }
}
Write-Host 'HW10 Python and Claude paths loaded for this terminal.'
Write-Host ('Anthropic key loaded: ' + [bool]$env:ANTHROPIC_API_KEY)
# No authentication request, model call or timer is started.
