Write-Host "Building Docker image..." -ForegroundColor Green
docker-compose build

Write-Host "`nCreating .env file if not exists..." -ForegroundColor Green
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "Created .env file. Please edit it with your Brave API key." -ForegroundColor Yellow
}

Write-Host "`nRunning setup (download PDFs and build index)..." -ForegroundColor Green
docker-compose run --rm banking-assistant python main.py setup

Write-Host "`nSetup complete! Starting interactive mode..." -ForegroundColor Green
docker-compose run --rm banking-assistant python main.py
