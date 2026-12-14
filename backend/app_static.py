"""
Hugging Face Static Space entry point
Pure FastAPI without Gradio
"""
from main import app

# That's it! HF Static Spaces runs FastAPI directly
# No Gradio wrapper needed

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
