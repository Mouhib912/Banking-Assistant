Write-Host "`nTunisian Banking AI Assistant - Quick Test" -ForegroundColor Cyan
Write-Host "=" -NoNewline; Write-Host ("=" * 50) -ForegroundColor Cyan

Write-Host "`nTesting with sample query..." -ForegroundColor Yellow
docker-compose run --rm banking-assistant python main.py query "What is AML compliance?"

Write-Host "`n`nTest complete!" -ForegroundColor Green
