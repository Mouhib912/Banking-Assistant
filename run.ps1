Write-Host "Tunisian Banking AI Assistant - Docker Manager" -ForegroundColor Cyan
Write-Host "=" -NoNewline; Write-Host ("=" * 50) -ForegroundColor Cyan

$command = $args[0]

switch ($command) {
    "build" {
        Write-Host "`nBuilding Docker images..." -ForegroundColor Yellow
        docker-compose build
    }
    "pull-model" {
        Write-Host "`nPulling Ollama model..." -ForegroundColor Yellow
        docker-compose up -d ollama
        Start-Sleep -Seconds 5
        docker exec ollama-server ollama pull llama2
        docker exec ollama-server ollama list
    }
    "setup" {
        Write-Host "`nRunning initial setup (PDF crawl + index build)..." -ForegroundColor Yellow
        docker-compose run --rm banking-assistant python main.py setup
    }
    "start" {
        Write-Host "`nStarting services..." -ForegroundColor Yellow
        docker-compose up -d ollama
        Start-Sleep -Seconds 3
        docker-compose run --rm banking-assistant python main.py
    }
    "query" {
        $query = $args[1..($args.Length-1)] -join " "
        if ([string]::IsNullOrEmpty($query)) {
            Write-Host "`nError: Please provide a query" -ForegroundColor Red
            Write-Host "Usage: .\run.ps1 query 'your question here'" -ForegroundColor Yellow
            exit 1
        }
        Write-Host "`nQuerying: $query" -ForegroundColor Yellow
        docker-compose up -d ollama
        Start-Sleep -Seconds 3
        docker-compose run --rm banking-assistant python main.py query $query
    }
    "shell" {
        Write-Host "`nOpening shell in container..." -ForegroundColor Yellow
        docker-compose run --rm banking-assistant /bin/bash
    }
    "logs" {
        Write-Host "`nShowing logs..." -ForegroundColor Yellow
        docker-compose logs -f
    }
    "stop" {
        Write-Host "`nStopping containers..." -ForegroundColor Yellow
        docker-compose down
    }
    "clean" {
        Write-Host "`nCleaning up Docker resources..." -ForegroundColor Yellow
        docker-compose down -v
        docker system prune -f
    }
    default {
        Write-Host "`nUsage:" -ForegroundColor Green
        Write-Host "  .\run.ps1 build          - Build Docker images"
        Write-Host "  .\run.ps1 pull-model     - Pull Ollama llama2 model"
        Write-Host "  .\run.ps1 setup          - Download PDFs and build index"
        Write-Host "  .\run.ps1 start          - Start interactive mode"
        Write-Host "  .\run.ps1 query 'text'   - Ask a single question"
        Write-Host "  .\run.ps1 shell          - Open bash shell in container"
        Write-Host "  .\run.ps1 logs           - View container logs"
        Write-Host "  .\run.ps1 stop           - Stop all containers"
        Write-Host "  .\run.ps1 clean          - Clean up Docker resources"
    }
}
