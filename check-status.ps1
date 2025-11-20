Write-Host "Checking System Status..." -ForegroundColor Cyan
Write-Host "=" -NoNewline; Write-Host ("=" * 50) -ForegroundColor Cyan

Write-Host "`n1. Docker Containers:" -ForegroundColor Yellow
docker-compose ps

Write-Host "`n2. Ollama Status:" -ForegroundColor Yellow
docker exec ollama-server ollama list

Write-Host "`n3. Testing Ollama directly:" -ForegroundColor Yellow
docker exec ollama-server ollama run llama2 "Hello"

Write-Host "`n4. Network connectivity:" -ForegroundColor Yellow
docker-compose exec banking-assistant ping -c 2 ollama

Write-Host "`nStatus check complete!" -ForegroundColor Green
