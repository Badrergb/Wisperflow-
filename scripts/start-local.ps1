# Quick local launcher using Python or Docker
Write-Host "Starting Wisperflow locally..." -ForegroundColor Cyan

if (Get-Command docker -ErrorAction SilentlyContinue) {
    Write-Host "Starting with Docker..." -ForegroundColor Green
    docker build -t wisperflow .
    docker run -d --name wisperflow-demo -p 8080:80 wisperflow
    Start-Process "http://localhost:8080"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    Write-Host "Starting with Python HTTP server..." -ForegroundColor Green
    Start-Process "http://localhost:8080"
    python -m http.server 8080
} else {
    Write-Host "Opening index.html directly in browser..." -ForegroundColor Yellow
    Start-Process "index.html"
}
