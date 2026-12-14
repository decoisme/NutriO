# Deploy NutriO to Hugging Face Spaces (PowerShell)

Write-Host "🚀 Preparing NutriO for Hugging Face Spaces deployment..." -ForegroundColor Green

# Check if HF CLI is installed
$hfCli = Get-Command huggingface-cli -ErrorAction SilentlyContinue
if (-not $hfCli) {
    Write-Host "❌ Hugging Face CLI not found!" -ForegroundColor Red
    Write-Host "   Install: pip install huggingface-hub" -ForegroundColor Yellow
    exit 1
}

# Check login
Write-Host "🔑 Checking Hugging Face login..." -ForegroundColor Cyan
$whoami = huggingface-cli whoami 2>$null
if (-not $whoami) {
    Write-Host "❌ Not logged in to Hugging Face!" -ForegroundColor Red
    Write-Host "   Run: huggingface-cli login" -ForegroundColor Yellow
    exit 1
}

# Get username
$USERNAME = ($whoami | Select-String "username" | ForEach-Object { $_.Line.Split()[1] })
Write-Host "✅ Logged in as: $USERNAME" -ForegroundColor Green

# Ask for Space name
$SPACE_NAME = Read-Host "Enter Space name [nutrio-api]"
if ([string]::IsNullOrWhiteSpace($SPACE_NAME)) {
    $SPACE_NAME = "nutrio-api"
}

$SPACE_REPO = "$USERNAME/$SPACE_NAME"
Write-Host "📦 Target Space: $SPACE_REPO" -ForegroundColor Cyan

# IMPORTANT: Use STATIC SDK (Gradio now requires PRO)
Write-Host "🏗️ Creating Space with STATIC SDK (FREE)..." -ForegroundColor Green
huggingface-cli repo create $SPACE_NAME --type space --space-sdk static 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "   Space already exists" -ForegroundColor Yellow
}

# Clone Space
$TEMP_DIR = "hf_space_temp"
Write-Host "📥 Cloning Space..." -ForegroundColor Cyan
if (Test-Path $TEMP_DIR) {
    Remove-Item -Recurse -Force $TEMP_DIR
}
git clone "https://huggingface.co/spaces/$SPACE_REPO" $TEMP_DIR

Set-Location $TEMP_DIR

# Copy backend files
Write-Host "📋 Copying backend files..." -ForegroundColor Cyan
Copy-Item -Path ..\backend\* -Destination . -Recurse -Force

# Use STATIC README (not Gradio)
if (Test-Path README_STATIC.md) {
    Move-Item -Path README_STATIC.md -Destination README.md -Force
}

# Remove Gradio files
Remove-Item -Force -ErrorAction SilentlyContinue app.py, README_HF.md

# Remove unnecessary files
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue __pycache__, *.pyc, .pytest_cache, .env
Remove-Item -Force -ErrorAction SilentlyContinue render.yaml, startup.sh

# Create .gitignore
@"
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.so
*.egg
*.egg-info/
.env
.venv
models/*.pth
.DS_Store
"@ | Out-File -FilePath .gitignore -Encoding UTF8

Write-Host ""
Write-Host "📝 Files to upload:" -ForegroundColor Cyan
Get-ChildItem | Format-Table Name, Length

Write-Host ""
Write-Host "⚠️  IMPORTANT: Model files NOT included!" -ForegroundColor Yellow
Write-Host "   You need to upload manually:" -ForegroundColor Yellow
Write-Host "   1. Go to: https://huggingface.co/spaces/$SPACE_REPO/tree/main"
Write-Host "   2. Create folder: models/"
Write-Host "   3. Upload: food_classifier.pth (91MB)"
Write-Host "   4. Upload: class_names.json"
Write-Host ""

$continue = Read-Host "Continue with git push? (y/n)"
if ($continue -ne "y" -and $continue -ne "Y") {
    Write-Host "❌ Cancelled" -ForegroundColor Red
    Set-Location ..
    Remove-Item -Recurse -Force $TEMP_DIR
    exit 1
}

# Git add and commit
Write-Host "📤 Committing files..." -ForegroundColor Cyan
git add .
git commit -m "Initial NutriO API deployment (Static SDK)"

# Push to HF
Write-Host "🚀 Pushing to Hugging Face Spaces..." -ForegroundColor Green
git push

Set-Location ..
Remove-Item -Recurse -Force $TEMP_DIR

Write-Host ""
Write-Host "✅ Deployment complete!" -ForegroundColor Green
Write-Host ""
Write-Host "🌐 Your Space: https://huggingface.co/spaces/$SPACE_REPO" -ForegroundColor Cyan
Write-Host ""
Write-Host "⏳ Wait 2-3 minutes for build..." -ForegroundColor Yellow
Write-Host "   Then upload model files to models/ folder"
Write-Host ""
Write-Host "🔗 API URL: https://$USERNAME-$SPACE_NAME.hf.space" -ForegroundColor Green
Write-Host "   Frontend .env: REACT_APP_API_URL=https://$USERNAME-$SPACE_NAME.hf.space"
Write-Host ""
