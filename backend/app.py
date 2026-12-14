"""
Hugging Face Spaces entry point
Wraps FastAPI backend with Gradio interface
"""
import gradio as gr
from main import app as fastapi_app
import os

# Set environment variables
os.environ['USDA_API_KEY'] = os.getenv('USDA_API_KEY', 'tKkJH8CqbcHDWjz6JrW7k7mTRkft6pc7H8Gg6gzT')

# Create Gradio interface for testing
def test_predict(image):
    """Simple test interface"""
    if image is None:
        return "Please upload an image"
    return f"Image received: {type(image)}\nUse /api/predict endpoint for full prediction"

# Gradio UI
with gr.Blocks(title="NutriO API") as demo:
    gr.Markdown("""
    # 🥗 NutriO API
    
    **AI-Powered Food Recognition & Nutrition Analysis**
    
    ## 📡 API Endpoints
    
    - `POST /api/predict` - Predict food from image (single or multi-food)
    - `POST /api/predict/explain` - Predict with Grad-CAM heatmap
    - `POST /api/predict/multi` - Multi-food detection (explicit)
    - `GET /health` - Health check
    - `GET /` - API info
    
    ## 🔧 Usage
    
    ```python
    import requests
    
    # Upload image
    files = {'file': open('food.jpg', 'rb')}
    response = requests.post(
        'https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api/api/predict',
        files=files
    )
    print(response.json())
    ```
    
    ## 🧪 Test Interface
    
    Upload an image below to test the API:
    """)
    
    with gr.Row():
        with gr.Column():
            image_input = gr.Image(type="pil", label="Upload Food Image")
            predict_btn = gr.Button("Test Prediction")
        with gr.Column():
            output = gr.Textbox(label="Result", lines=10)
    
    predict_btn.click(fn=test_predict, inputs=image_input, outputs=output)
    
    gr.Markdown("""
    ---
    
    **Model:** ResNet50 (Food-101 dataset, 101 classes)
    
    **Features:**
    - 🔍 Single food detection
    - 📦 Multi-food detection (automatic)
    - 🧠 Visual explainability (Grad-CAM)
    - 🥗 USDA nutrition database
    
    **GitHub:** [decoisme/NutriO](https://github.com/decoisme/NutriO)
    """)

# Mount FastAPI to Gradio
app = gr.mount_gradio_app(fastapi_app, demo, path="/")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
