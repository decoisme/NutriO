# Check which model version is currently loaded on backend

Write-Host "`n╔═══════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║          NutriO Backend - Model Version Check          ║" -ForegroundColor Cyan
Write-Host "╚═══════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

$backendUrl = "https://nutrio-backend-31c2.onrender.com"

Write-Host "🔍 Checking backend status..." -ForegroundColor Yellow
Write-Host ""

try {
    # Health check
    $response = Invoke-RestMethod -Uri $backendUrl -Method GET -TimeoutSec 60
    
    Write-Host "✅ Backend Status: " -NoNewline -ForegroundColor Green
    Write-Host "LIVE & RUNNING" -ForegroundColor White
    Write-Host ""
    
    Write-Host "📊 Service Info:" -ForegroundColor Yellow
    Write-Host "   Version:      $($response.version)" -ForegroundColor Gray
    Write-Host "   Status:       $($response.status)" -ForegroundColor Gray
    Write-Host "   Model Loaded: $($response.model_loaded)" -ForegroundColor Gray
    Write-Host ""
    
    # Try to get more detailed info from logs
    Write-Host "💡 To check which model file is loaded:" -ForegroundColor Yellow
    Write-Host "   1. Go to: https://dashboard.render.com" -ForegroundColor Gray
    Write-Host "   2. Click: nutrio-backend service" -ForegroundColor Gray
    Write-Host "   3. Click: Logs tab" -ForegroundColor Gray
    Write-Host "   4. Look for: 'Loading model from: ...'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "   Expected (new model):" -ForegroundColor Green
    Write-Host "   'Loading model from: .../model_foodseg2.pth'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "   Old model:" -ForegroundColor Yellow
    Write-Host "   'Loading model from: .../model_foodseg(1).pth'" -ForegroundColor Gray
    Write-Host ""
    
    # Check if there's a recent deployment
    Write-Host "🔄 Deployment Status:" -ForegroundColor Yellow
    Write-Host "   Check Render dashboard for latest deployment" -ForegroundColor Gray
    Write-Host "   URL: https://dashboard.render.com/web/nutrio-backend" -ForegroundColor Cyan
    Write-Host ""
    
    # Test prediction to verify model
    Write-Host "🧪 Test Model:" -ForegroundColor Yellow
    Write-Host "   To verify model is working:" -ForegroundColor Gray
    Write-Host "   1. Visit: $backendUrl/docs" -ForegroundColor Cyan
    Write-Host "   2. Try POST /api/predict" -ForegroundColor Gray
    Write-Host "   3. Upload a food image" -ForegroundColor Gray
    Write-Host "   4. Check prediction accuracy" -ForegroundColor Gray
    Write-Host ""
    
} catch {
    Write-Host "❌ Backend Error: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host ""
    Write-Host "Possible reasons:" -ForegroundColor Yellow
    Write-Host "   • Backend is restarting (wait ~30-60 seconds)" -ForegroundColor Gray
    Write-Host "   • Service is sleeping (first request wakes it)" -ForegroundColor Gray
    Write-Host "   • Deployment in progress" -ForegroundColor Gray
    Write-Host ""
}

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Actions:" -ForegroundColor Yellow
Write-Host "   • If old model: Restart service in Render dashboard" -ForegroundColor White
Write-Host "   • If new model: Test predictions to verify improvements" -ForegroundColor White
Write-Host "   • Check logs: See which .pth file was loaded" -ForegroundColor White
Write-Host ""
