# NutriO Development Setup Script
# Automated setup untuk local development

param(
    [switch]$SkipBackend,
    [switch]$SkipFrontend,
    [switch]$Install
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "NutriO Development Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$rootDir = $PSScriptRoot

# Backend Setup
if (-not $SkipBackend) {
    Write-Host "[1/2] Setting up Backend..." -ForegroundColor Yellow
    Write-Host ""
    
    $backendDir = Join-Path $rootDir "backend"
    
    if (Test-Path $backendDir) {
        Push-Location $backendDir
        
        # Check Python
        Write-Host "  Checking Python installation..." -ForegroundColor Gray
        try {
            $pythonVersion = python --version
            Write-Host "  ✅ $pythonVersion" -ForegroundColor Green
        } catch {
            Write-Host "  ❌ Python not found. Please install Python 3.11+" -ForegroundColor Red
            Pop-Location
            exit 1
        }
        
        if ($Install) {
            # Create virtual environment
            Write-Host "  Creating virtual environment..." -ForegroundColor Gray
            if (-not (Test-Path "venv")) {
                python -m venv venv
                Write-Host "  ✅ Virtual environment created" -ForegroundColor Green
            } else {
                Write-Host "  ⚠️  Virtual environment already exists" -ForegroundColor Yellow
            }
            
            # Activate venv
            Write-Host "  Activating virtual environment..." -ForegroundColor Gray
            & .\venv\Scripts\Activate.ps1
            
            # Install dependencies
            Write-Host "  Installing dependencies..." -ForegroundColor Gray
            pip install -r requirements.txt
            Write-Host "  ✅ Dependencies installed" -ForegroundColor Green
            
            # Create .env file
            if (-not (Test-Path ".env")) {
                Write-Host "  Creating .env file..." -ForegroundColor Gray
                @"
HF_MODEL_REPO=decoisme/nutrio-food-model
"@ | Out-File -FilePath ".env" -Encoding UTF8
                Write-Host "  ✅ .env file created" -ForegroundColor Green
            }
        }
        
        Write-Host ""
        Write-Host "  Backend setup complete!" -ForegroundColor Green
        Write-Host "  To start backend:" -ForegroundColor Gray
        Write-Host "    cd backend" -ForegroundColor White
        Write-Host "    .\venv\Scripts\Activate.ps1" -ForegroundColor White
        Write-Host "    uvicorn main:app --reload" -ForegroundColor White
        Write-Host ""
        
        Pop-Location
    } else {
        Write-Host "  ⚠️  Backend directory not found" -ForegroundColor Yellow
    }
}

# Frontend Setup
if (-not $SkipFrontend) {
    Write-Host "[2/2] Setting up Frontend..." -ForegroundColor Yellow
    Write-Host ""
    
    $frontendDir = Join-Path $rootDir "frontend"
    
    if (Test-Path $frontendDir) {
        Push-Location $frontendDir
        
        # Check Node.js
        Write-Host "  Checking Node.js installation..." -ForegroundColor Gray
        try {
            $nodeVersion = node --version
            Write-Host "  ✅ Node.js $nodeVersion" -ForegroundColor Green
        } catch {
            Write-Host "  ❌ Node.js not found. Please install Node.js 18+" -ForegroundColor Red
            Pop-Location
            exit 1
        }
        
        if ($Install) {
            # Install dependencies
            Write-Host "  Installing dependencies..." -ForegroundColor Gray
            npm install
            Write-Host "  ✅ Dependencies installed" -ForegroundColor Green
            
            # Create .env.local file
            if (-not (Test-Path ".env.local")) {
                Write-Host "  Creating .env.local file..." -ForegroundColor Gray
                @"
NEXT_PUBLIC_API_URL=http://localhost:8000
"@ | Out-File -FilePath ".env.local" -Encoding UTF8
                Write-Host "  ✅ .env.local file created" -ForegroundColor Green
            }
        }
        
        Write-Host ""
        Write-Host "  Frontend setup complete!" -ForegroundColor Green
        Write-Host "  To start frontend:" -ForegroundColor Gray
        Write-Host "    cd frontend" -ForegroundColor White
        Write-Host "    npm run dev" -ForegroundColor White
        Write-Host ""
        
        Pop-Location
    } else {
        Write-Host "  ⚠️  Frontend directory not found" -ForegroundColor Yellow
    }
}

# Summary
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

if ($Install) {
    Write-Host "✅ Dependencies installed" -ForegroundColor Green
    Write-Host "✅ Environment files created" -ForegroundColor Green
    Write-Host ""
}

Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Start Backend (Terminal 1):" -ForegroundColor White
Write-Host "   cd backend" -ForegroundColor Gray
Write-Host "   .\venv\Scripts\Activate.ps1" -ForegroundColor Gray
Write-Host "   uvicorn main:app --reload --host 0.0.0.0 --port 8000" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Start Frontend (Terminal 2):" -ForegroundColor White
Write-Host "   cd frontend" -ForegroundColor Gray
Write-Host "   npm run dev" -ForegroundColor Gray
Write-Host ""
Write-Host "3. Open Browser:" -ForegroundColor White
Write-Host "   Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host "   Backend API Docs: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Usage instructions
if (-not $Install) {
    Write-Host "💡 Tip: Run with -Install flag to automatically install dependencies:" -ForegroundColor Yellow
    Write-Host "   .\dev-setup.ps1 -Install" -ForegroundColor Gray
    Write-Host ""
}
