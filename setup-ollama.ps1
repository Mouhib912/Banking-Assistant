Write-Host "Setting up Ollama for Banking Assistant" -ForegroundColor Cyan
Write-Host "=" -NoNewline; Write-Host ("=" * 50) -ForegroundColor Cyan

Write-Host "`n1. Installing Ollama (if not already installed)..." -ForegroundColor Yellow
Write-Host "Downloading Ollama installer..."

$ollama_url = "https://ollama.com/download/OllamaSetup.exe"
$installer = "$env:TEMP\OllamaSetup.exe"

try {
    Invoke-WebRequest -Uri $ollama_url -OutFile $installer
    Write-Host "Starting Ollama installation..." -ForegroundColor Yellow
    Start-Process -FilePath $installer -Wait
    Write-Host "Ollama installed successfully!" -ForegroundColor Green
} catch {
    Write-Host "Please download and install Ollama manually from: https://ollama.com/download" -ForegroundColor Red
    exit 1
}

Write-Host "`n2. Pulling Llama 2 model..." -ForegroundColor Yellow
Write-Host "This will download about 3.8GB. Please wait..." -ForegroundColor Yellow

ollama pull llama2

Write-Host "`n3. Testing Ollama..." -ForegroundColor Yellow
ollama run llama2 "Hello, test message" --verbose

Write-Host "`nSetup complete! Ollama is ready." -ForegroundColor Green
Write-Host "`nYou can now run the banking assistant with:" -ForegroundColor Cyan
Write-Host "  .\run.ps1 start" -ForegroundColor White
