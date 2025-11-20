Write-Host "Pulling Ollama model in Docker container..." -ForegroundColor Cyan
Write-Host "=" -NoNewline; Write-Host ("=" * 50) -ForegroundColor Cyan

Write-Host "`n1. Starting Ollama container..." -ForegroundColor Yellow
docker-compose up -d ollama

Write-Host "`n2. Waiting for Ollama to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

Write-Host "`n3. Pulling llama2 model (this will take several minutes)..." -ForegroundColor Yellow
docker exec ollama-server ollama pull llama2

Write-Host "`n4. Verifying model installation..." -ForegroundColor Yellow
docker exec ollama-server ollama list

Write-Host "`nOllama setup complete!" -ForegroundColor Green
Write-Host "`nYou can now run the banking assistant with:" -ForegroundColor Cyan
Write-Host "  .\run.ps1 start" -ForegroundColor White
