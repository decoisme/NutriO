# NutriO Deployment Monitor
# Monitors backend deployment and verifies model is working

param(
    [int]$MaxAttempts = 10,
    [int]$WaitSeconds = 30
)

$backendUrl = "https://nutrio-backend-31c2.onrender.com"

Write-Host ""
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "    NutriO Deployment Monitor" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Monitoring: $backendUrl" -ForegroundColor White
Write-Host "Max attempts: $MaxAttempts" -ForegroundColor Gray
Write-Host "Wait between attempts: $WaitSeconds seconds" -ForegroundColor Gray
Write-Host ""

$attempt = 0
$success = $false

while ($attempt -lt $MaxAttempts -and -not $success) {
    $attempt++
    
    Write-Host "[$attempt/$MaxAttempts] Checking backend..." -ForegroundColor Yellow
    
    try {
        $response = Invoke-RestMethod -Uri $backendUrl -Method GET -TimeoutSec 30 -ErrorAction Stop
        
        Write-Host "  ✅ Backend is responding!" -ForegroundColor Green
        Write-Host ""
        Write-Host "  Response:" -ForegroundColor White
        Write-Host "  ─────────────────────────────────────" -ForegroundColor Gray
        Write-Host "  Message:      $($response.message)" -ForegroundColor Gray
        Write-Host "  Version:      $($response.version)" -ForegroundColor Gray
        Write-Host "  Status:       $($response.status)" -ForegroundColor Gray
        Write-Host "  Model Loaded: $($response.model_loaded)" -ForegroundColor Gray
        Write-Host ""
        
        if ($response.model_loaded -eq $true) {
            Write-Host "  ✅ MODEL IS LOADED!" -ForegroundColor Green
            Write-Host ""
            Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
            Write-Host "    DEPLOYMENT SUCCESSFUL!" -ForegroundColor Green
            Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
            Write-Host ""
            Write-Host "Next Steps:" -ForegroundColor Yellow
            Write-Host "  1. Test predictions at: $backendUrl/docs" -ForegroundColor White
            Write-Host "  2. Upload various food images" -ForegroundColor White
            Write-Host "  3. Verify predictions are accurate (not just apple!)" -ForegroundColor White
            Write-Host ""
            Write-Host "Then fix frontend:" -ForegroundColor Yellow
            Write-Host "  1. Add env var in Vercel: NEXT_PUBLIC_API_URL" -ForegroundColor White
            Write-Host "  2. Redeploy frontend" -ForegroundColor White
            Write-Host "  3. Test end-to-end" -ForegroundColor White
            Write-Host ""
            
            $success = $true
        } else {
            Write-Host "  ⚠️  Model not loaded yet, waiting..." -ForegroundColor Yellow
            if ($attempt -lt $MaxAttempts) {
                Write-Host "  Waiting $WaitSeconds seconds before next check..." -ForegroundColor Gray
                Write-Host ""
                Start-Sleep -Seconds $WaitSeconds
            }
        }
        
    } catch {
        Write-Host "  ⚠️  Backend not ready: $($_.Exception.Message)" -ForegroundColor Yellow
        
        if ($attempt -lt $MaxAttempts) {
            Write-Host "  Waiting $WaitSeconds seconds before retry..." -ForegroundColor Gray
            Write-Host ""
            Start-Sleep -Seconds $WaitSeconds
        }
    }
}

if (-not $success) {
    Write-Host ""
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Red
    Write-Host "    Deployment taking longer than expected" -ForegroundColor Yellow
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Red
    Write-Host ""
    Write-Host "This can happen because:" -ForegroundColor White
    Write-Host "  • First deployment after code change takes longer" -ForegroundColor Gray
    Write-Host "  • Model download from Hugging Face (~14 MB)" -ForegroundColor Gray
    Write-Host "  • Render free tier cold start" -ForegroundColor Gray
    Write-Host ""
    Write-Host "What to do:" -ForegroundColor Yellow
    Write-Host "  1. Check Render dashboard: https://dashboard.render.com" -ForegroundColor Cyan
    Write-Host "  2. View logs for deployment progress" -ForegroundColor White
    Write-Host "  3. Wait a bit longer and run this script again" -ForegroundColor White
    Write-Host "  4. Or manually test at: $backendUrl/docs" -ForegroundColor White
    Write-Host ""
}
