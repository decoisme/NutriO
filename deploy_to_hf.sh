#!/bin/bash
# Deploy NutriO to Hugging Face Spaces

echo "🚀 Preparing NutriO for Hugging Face Spaces deployment..."

# Check if HF CLI is installed
if ! command -v huggingface-cli &> /dev/null; then
    echo "❌ Hugging Face CLI not found!"
    echo "   Install: pip install huggingface-hub"
    exit 1
fi

# Check login
echo "🔑 Checking Hugging Face login..."
huggingface-cli whoami &> /dev/null
if [ $? -ne 0 ]; then
    echo "❌ Not logged in to Hugging Face!"
    echo "   Run: huggingface-cli login"
    exit 1
fi

# Get username
USERNAME=$(huggingface-cli whoami | grep username | awk '{print $2}')
echo "✅ Logged in as: $USERNAME"

# Ask for Space name
read -p "Enter Space name [nutrio-api]: " SPACE_NAME
SPACE_NAME=${SPACE_NAME:-nutrio-api}

SPACE_REPO="$USERNAME/$SPACE_NAME"
echo "📦 Target Space: $SPACE_REPO"

# Create Space
echo "🏗️ Creating Space..."
huggingface-cli repo create $SPACE_NAME --type space --space-sdk gradio 2>/dev/null || echo "   Space already exists"

# Clone Space
TEMP_DIR="hf_space_temp"
echo "📥 Cloning Space..."
rm -rf $TEMP_DIR
git clone https://huggingface.co/spaces/$SPACE_REPO $TEMP_DIR

cd $TEMP_DIR

# Copy backend files
echo "📋 Copying backend files..."
cp -r ../backend/* .

# Rename README
mv README_HF.md README.md 2>/dev/null || true

# Remove unnecessary files
rm -rf __pycache__ *.pyc .pytest_cache .env
rm -f render.yaml startup.sh

# Create .gitignore
cat > .gitignore << EOF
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
EOF

echo ""
echo "📝 Files to upload:"
ls -lh

echo ""
echo "⚠️  IMPORTANT: Model files NOT included!"
echo "   You need to upload manually:"
echo "   1. Go to: https://huggingface.co/spaces/$SPACE_REPO/tree/main"
echo "   2. Create folder: models/"
echo "   3. Upload: food_classifier.pth (91MB)"
echo "   4. Upload: class_names.json"
echo ""
echo "   OR download from GitHub Release in Space startup"
echo ""

read -p "Continue with git push? (y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Cancelled"
    cd ..
    rm -rf $TEMP_DIR
    exit 1
fi

# Git add and commit
echo "📤 Committing files..."
git add .
git commit -m "Initial NutriO API deployment"

# Push to HF
echo "🚀 Pushing to Hugging Face Spaces..."
git push

cd ..
rm -rf $TEMP_DIR

echo ""
echo "✅ Deployment complete!"
echo ""
echo "🌐 Your Space: https://huggingface.co/spaces/$SPACE_REPO"
echo ""
echo "⏳ Wait 2-3 minutes for build..."
echo "   Then upload model files to models/ folder"
echo ""
echo "🔗 API URL: https://huggingface.co/spaces/$SPACE_REPO"
echo "   Frontend .env: REACT_APP_API_URL=https://$USERNAME-$SPACE_NAME.hf.space"
echo ""
