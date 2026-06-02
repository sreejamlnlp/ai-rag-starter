# Local dev bootstrap (Windows / PowerShell).
# Usage:  ./scripts/setup.ps1

$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}
. .\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -e ".[dev]"

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env from .env.example - fill in your secrets." -ForegroundColor Yellow
}

Write-Host "Setup complete. Run tests with: pytest" -ForegroundColor Green
