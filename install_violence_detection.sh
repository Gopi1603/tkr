#!/bin/bash
# Violence Detection Dependencies Installation Script

echo "🚀 Installing Violence Detection Dependencies..."
echo ""

# Activate virtual environment if not already activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "Activating virtual environment..."
    source venv/Scripts/activate
fi

# Install PyTorch (CPU version for faster download)
echo "📦 Installing PyTorch (CPU version)..."
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# Install other dependencies
echo "📦 Installing other dependencies..."
pip install gradio_client transformers pillow opencv-python-headless matplotlib

# Verify installation
echo ""
echo "✅ Verifying installations..."
python -c "import torch; print(f'✓ PyTorch {torch.__version__}')"
python -c "import transformers; print(f'✓ Transformers {transformers.__version__}')"
python -c "import gradio_client; print(f'✓ Gradio Client installed')"
python -c "import PIL; print(f'✓ Pillow installed')"
python -c "import cv2; print(f'✓ OpenCV installed')"
python -c "import matplotlib; print(f'✓ Matplotlib installed')"

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Next steps:"
echo "1. python manage.py migrate"
echo "2. python manage.py runserver"
echo "3. Visit http://127.0.0.1:8000/violence-detection/"
