# NutriO Deployment Test Script
# Test backend and frontend connectivity

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "NutriO Deployment Test" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Backend URL
$backendUrl = "https://nutrio-backend-31c2.onrender.com"

Write-Host "Testing Backend..." -ForegroundColor Yellow
Write-Host "URL: $backendUrl" -ForegroundColor Gray
Write-Host ""

# Test 1: Health Check
Write-Host "[1/3] Health Check..." -ForegroundColor White
try {
    $response = Invoke-RestMethod -Uri $backendUrl -Method GET -TimeoutSec 60
    Write-Host "✅ Backend is alive!" -ForegroundColor Green
    Write-Host "Response: $($response | ConvertTo-Json -Compress)" -ForegroundColor Gray
} catch {
    Write-Host "❌ Health check failed: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Note: First request might take ~30s (Render free tier wakeup)" -ForegroundColor Yellow
}
Write-Host ""

# Test 2: API Endpoints
Write-Host "[2/3] Checking API endpoints..." -ForegroundColor White
$endpoints = @(
    @{Path="/"; Description="Root"},
    @{Path="/docs"; Description="API Documentation"},
    @{Path="/openapi.json"; Description="OpenAPI Schema"}
)

foreach ($endpoint in $endpoints) {
    try {
        $url = "$backendUrl$($endpoint.Path)"
        $response = Invoke-RestMethod -Uri $url -Method GET -TimeoutSec 30 -ErrorAction Stop
        Write-Host "  ✅ $($endpoint.Description): $url" -ForegroundColor Green
    } catch {
        Write-Host "  ⚠️  $($endpoint.Description): $url - $($_.Exception.Message)" -ForegroundColor Yellow
    }
}
Write-Host ""

# Test 3: Model Status
Write-Host "[3/3] Checking model status..." -ForegroundColor White
Write-Host "  Model should be loaded from Hugging Face Hub" -ForegroundColor Gray
Write-Host "  Repo: decoisme/nutrio-food-model" -ForegroundColor Gray
Write-Host ""

# Frontend Check
Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Frontend Status" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Frontend is ready to deploy to Vercel" -ForegroundColor Yellow
Write-Host ""
Write-Host "Quick Deploy Options:" -ForegroundColor White
Write-Host "  1. Dashboard: https://vercel.com/new" -ForegroundColor Cyan
Write-Host "  2. CLI: vercel --prod" -ForegroundColor Cyan
Write-Host ""
Write-Host "Required Environment Variable:" -ForegroundColor White
Write-Host "  NEXT_PUBLIC_API_URL=$backendUrl" -ForegroundColor Gray
Write-Host ""

# Summary
Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Summary" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Backend URL: $backendUrl" -ForegroundColor Green
Write-Host "API Docs: $backendUrl/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Deploy frontend to Vercel" -ForegroundColor White
Write-Host "  2. Test food prediction with an image" -ForegroundColor White
Write-Host "  3. Check nutrition data display" -ForegroundColor White
Write-Host ""
Write-Host "For detailed deployment guide, see:" -ForegroundColor Yellow
Write-Host "  - frontend/DEPLOYMENT.md" -ForegroundColor Gray
Write-Host "  - DEPLOYMENT_STATUS.md" -ForegroundColor Gray
Write-Host ""
