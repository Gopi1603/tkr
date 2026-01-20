# 🚀 Violence Detection - Quick Reference

## 📍 URLs
- **Main Page**: http://127.0.0.1:8000/violence-detection/
- **History**: http://127.0.0.1:8000/violence-detection/history/
- **Admin**: http://127.0.0.1:8000/admin/

## 🎯 Usage
1. Navigate to main page
2. Enter video URL
3. Click "Detect Violence"
4. View results with confidence scores and charts

## 🔧 Configuration
**File**: `.env`
```env
HF_VIOLENCE_API_URL=https://gopiiis-violence-detection-demo.hf.space/run/predict
```

**File**: `content_detection/settings.py`
```python
FRAME_ANALYSIS_MODEL = 'jaranohaal/vit-base-violence-detection'
FRAMES_TO_EXTRACT = 8
VIOLENCE_THRESHOLD = 0.5
```

## 📦 Key Dependencies
```bash
pip install transformers pillow matplotlib requests
```

## 🗄️ Database
**Model**: `VideoAnalysis`
- Stores all detection results
- Includes frame analysis data
- Accessible via admin panel

## 🎨 Features
✅ Primary HF Space detection  
✅ Visual charts  
✅ Analysis history  
✅ Beautiful UI  
✅ Error handling  
✅ Confidence scores  

## 📚 Documentation
- **User Guide**: `VIOLENCE_DETECTION_GUIDE.md`
- **Implementation**: `IMPLEMENTATION_SUMMARY.md`

## 🐛 Troubleshooting
- **API Timeout**: Video too long, try shorter video
- **Download Failed**: Check video URL accessibility
- **No Frames**: Video might be corrupted
- **Transformers Error**: Run `pip install transformers pillow`

## 🔄 Workflow
```
Video URL → Primary Detection → Results
                ↓
         [Optional] Frame Analysis
                ↓
         Chart + Details
```

## 💡 Tips
- Test with short videos first (10-30 seconds)
- Use direct video URLs when possible
- Skip frame analysis for quick results
- Check history to review past analyses

---
**Built with**: Django + Hugging Face + Transformers + OpenCV + Matplotlib
