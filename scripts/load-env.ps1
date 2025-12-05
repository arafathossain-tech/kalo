# PowerShell script to load environment variables from .env.local
# Run this before starting the development server

param(
    [string]$EnvFile = ".env.local"
)

if (-Not (Test-Path $EnvFile)) {
    Write-Error "Environment file not found: $EnvFile"
    exit 1
}

Write-Host "Loading environment from $EnvFile..." -ForegroundColor Green

Get-Content $EnvFile | ForEach-Object {
    if ($_ -and -not $_.StartsWith("#")) {
        # Skip empty lines and comments
        $line = $_
        if ($line -match "^([^=]+)=(.*)$") {
            $key = $matches[1].Trim()
            $value = $matches[2].Trim()
            # Remove quotes if present
            $value = $value -replace '^["'']|["'']$', ''
            [Environment]::SetEnvironmentVariable($key, $value, "Process")
            Write-Host "Set $key" -ForegroundColor Cyan
        }
    }
}

Write-Host "Environment variables loaded!" -ForegroundColor Green
