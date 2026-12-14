#!/bin/bash
set -e

echo "🚀 Starting NutriO API..."

# Download model files if not exists
echo "📦 Checking model files..."
python download_model.py

# Start the server
echo "🌐 Starting uvicorn..."
uvicorn main:app --host 0.0.0.0 --port $PORT
