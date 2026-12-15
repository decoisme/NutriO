# NutriO Frontend Deployment Script
# Automated Vercel deployment

param(
    [switch]$Production,
    [switch]$Preview
)

Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "    NutriO Frontend Deployment" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

$frontendDir = Join-Path $PSScriptRoot "frontend"

# Check if Vercel CLI is installed
Write-Host "[1/5] Checking Vercel CLI..." -ForegroundColor Yellow
try {
    $vercelVersion = vercel --version
    Write-Host "  ✅ Vercel CLI installed: $vercelVersion" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Vercel CLI not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "  Install with: npm install -g vercel" -ForegroundColor Yellow
    Write-Host ""
    exit 1
}

# Navigate to frontend directory
Write-Host ""
Write-Host "[2/5] Navigating to frontend..." -ForegroundColor Yellow
if (Test-Path $frontendDir) {
    Push-Location $frontendDir
    Write-Host "  ✅ Changed to: $frontendDir" -ForegroundColor Green
} else {
    Write-Host "  ❌ Frontend directory not found!" -ForegroundColor Red
    exit 1
}

# Check environment variables
Write-Host ""
Write-Host "[3/5] Checking environment configuration..." -ForegroundColor Yellow
if (Test-Path ".env.production") {
    Write-Host "  ✅ .env.production found" -ForegroundColor Green
} else {
    Write-Host "  ⚠️  .env.production not found (will use Vercel env vars)" -ForegroundColor Yellow
}

# Build test
Write-Host ""
Write-Host "[4/5] Testing build..." -ForegroundColor Yellow
Write-Host "  Building project..." -ForegroundColor Gray

try {
    npm run build 2>&1 | Out-Null
    Write-Host "  ✅ Build successful" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Build failed!" -ForegroundColor Red
    Write-Host "  Run 'npm run build' manually to see errors" -ForegroundColor Yellow
    Pop-Location
    exit 1
}

# Deploy
Write-Host ""
Write-Host "[5/5] Deploying to Vercel..." -ForegroundColor Yellow
Write-Host ""

if ($Production) {
    Write-Host "  Deploying to PRODUCTION..." -ForegroundColor Cyan
    Write-Host "  Command: vercel --prod" -ForegroundColor Gray
    Write-Host ""
    
    vercel --prod
    
} elseif ($Preview) {
    Write-Host "  Deploying PREVIEW..." -ForegroundColor Cyan
    Write-Host "  Command: vercel" -ForegroundColor Gray
    Write-Host ""
    
    vercel
    
} else {
    Write-Host "  ℹ️  No deployment flag specified" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "  Usage:" -ForegroundColor White
    Write-Host "    Production:  .\deploy-frontend.ps1 -Production" -ForegroundColor Gray
    Write-Host "    Preview:     .\deploy-frontend.ps1 -Preview" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  Which deployment do you want?" -ForegroundColor Yellow
    Write-Host "    1. Production (recommended)" -ForegroundColor White
    Write-Host "    2. Preview" -ForegroundColor White
    Write-Host "    3. Exit" -ForegroundColor White
    Write-Host ""
    
    $choice = Read-Host "  Enter choice (1-3)"
    
    switch ($choice) {
        "1" {
            Write-Host ""
            Write-Host "  Deploying to PRODUCTION..." -ForegroundColor Cyan
            vercel --prod
        }
        "2" {
            Write-Host ""
            Write-Host "  Deploying PREVIEW..." -ForegroundColor Cyan
            vercel
        }
        "3" {
            Write-Host ""
            Write-Host "  Deployment cancelled" -ForegroundColor Yellow
            Pop-Location
            exit 0
        }
        default {
            Write-Host ""
            Write-Host "  Invalid choice. Exiting." -ForegroundColor Red
            Pop-Location
            exit 1
        }
    }
}

Pop-Location

Write-Host ""
Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "    Deployment Complete!" -ForegroundColor Green
Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Check deployment URL in output above" -ForegroundColor White
Write-Host "  2. Test your application" -ForegroundColor White
Write-Host "  3. Verify API connectivity" -ForegroundColor White
Write-Host ""
Write-Host "Troubleshooting:" -ForegroundColor Yellow
Write-Host "  • If environment variables are missing," -ForegroundColor White
Write-Host "    add them in Vercel Dashboard → Settings → Environment Variables" -ForegroundColor Gray
Write-Host "  • NEXT_PUBLIC_API_URL=https://nutrio-backend-31c2.onrender.com" -ForegroundColor Gray
Write-Host ""
