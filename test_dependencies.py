#!/usr/bin/env python
"""
Test script to verify violence detection dependencies
"""

def test_dependencies():
    print("Testing Violence Detection Dependencies...")
    print("-" * 50)
    
    # Test PyTorch
    try:
        import torch
        print(f"✅ PyTorch: {torch.__version__}")
        print(f"   CUDA Available: {torch.cuda.is_available()}")
    except ImportError as e:
        print(f"❌ PyTorch: Not installed - {e}")
        return False
    
    # Test Transformers
    try:
        import transformers
        print(f"✅ Transformers: {transformers.__version__}")
    except ImportError as e:
        print(f"❌ Transformers: Not installed - {e}")
        return False
    
    # Test Gradio Client
    try:
        import gradio_client
        print(f"✅ Gradio Client: Available")
    except ImportError as e:
        print(f"❌ Gradio Client: Not installed - {e}")
        return False
    
    # Test Pillow
    try:
        import PIL
        print(f"✅ Pillow: {PIL.__version__}")
    except ImportError as e:
        print(f"❌ Pillow: Not installed - {e}")
        return False
    
    # Test OpenCV
    try:
        import cv2
        print(f"✅ OpenCV: {cv2.__version__}")
    except ImportError as e:
        print(f"❌ OpenCV: Not installed - {e}")
        return False
    
    # Test Matplotlib
    try:
        import matplotlib
        print(f"✅ Matplotlib: {matplotlib.__version__}")
    except ImportError as e:
        print(f"❌ Matplotlib: Not installed - {e}")
        return False
    
    print("-" * 50)
    print("✅ All dependencies installed successfully!")
    print()
    print("Next steps:")
    print("1. python manage.py runserver")
    print("2. Visit http://127.0.0.1:8000/violence-detection/")
    print("3. Submit a video URL to test detection")
    
    return True

if __name__ == "__main__":
    test_dependencies()
