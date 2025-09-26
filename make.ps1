param(
    [string]$Command = "dev"
)

switch ($Command) {
    "dev" {
        Write-Host "Starting backend (uvicorn) and frontend (vite)..." -ForegroundColor Green
        Start-Process -NoNewWindow -FilePath "npx" -ArgumentList "--yes concurrently -n BACKEND,FRONTEND -c green,cyan `"cd backend; .venv\Scripts\activate; `$env:PYTHONPATH='backend'; python -m uvicorn app.main:app --reload --port 8000`" `"npm --prefix frontend run dev`""
    }
    "test" {
        Write-Host "Running backend tests..." -ForegroundColor Yellow
        cd backend
        .venv\Scripts\activate
        $env:PYTHONPATH="backend"
        pytest -q backend/tests
        
        Write-Host "Running frontend typecheck/build..." -ForegroundColor Yellow
        cd ..
        npm --prefix frontend run typecheck
        npm --prefix frontend run build
    }
}