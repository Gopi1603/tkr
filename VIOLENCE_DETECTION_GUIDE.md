# 🚨 Violence Detection System - User Guide

## 📖 Overview

This Violence Detection System uses advanced AI models to analyze videos for violent content using:

1. **Primary Model**: Your deployed Hugging Face Space (`gopiiis/violence-detection-demo`)
2. **Visual Analysis**: Matplotlib-based charts and confidence scoring

---

## 🚀 Quick Start

### 1. Access the System

Navigate to: **http://127.0.0.1:8000/violence-detection/**

### 2. Submit a Video URL

- Paste any publicly accessible video URL
- Click **"Detect Violence"**
- Get instant AI-powered results with visual charts

---

## 🎯 Features

### Primary Detection
✅ Uses your custom Hugging Face Space model  
✅ Fast video-level classification  
✅ Confidence scores with threshold explanation  
✅ Visual charts and analysis  
✅ Instant results display  

---

## 🛠️ Technical Details

### Primary Model API
- **Endpoint**: `https://gopiiis-violence-detection-demo.hf.space/run/predict`
- **Method**: POST
- **Payload**: `{"data": ["<video_url>"]}`
- **Response**: JSON with prediction and confidence

### Secondary Model
- **Model**: `jaranohaal/vit-base-violence-detection`
- **Type**: Vision Transformer (ViT)
- **Framework**: Hugging Face Transformers
- **Processing**: Frame-based image classification

### Configuration

Environment variables (in `.env`):
```env
HF_VIOLENCE_API_URL=https://gopiiis-violence-detection-demo.hf.space/run/predict
```

Django settings (`settings.py`):
```python
FRAME_ANALYSIS_MODEL = 'jaranohaal/vit-base-violence-detection'
FRAMES_TO_EXTRACT = 8
VIOLENCE_THRESHOLD = 0.5
```

---

## 📊 Understanding Results

### Confidence Score
- **Range**: 0-100%
- **Interpretation**:
  - 70%+ : High confidence
  - 40-70% : Medium confidence
  - <40% : Low confidence

### Threshold
- **Default**: 0.5 (50%)
- Scores above threshold = Violent content
- Scores below threshold = Non-violent content

### Frame Analysis
- Shows percentage of violent frames
- Detailed per-frame predictions
- Visual chart for easy interpretation

---

## 🔧 Installation & Setup

### Dependencies

Already included in `requirements.txt`:
```txt
transformers>=4.30.0
torch>=2.0.0  # Optional, for local inference
pillow>=9.5.0
matplotlib>=3.7.0
requests>=2.28.0
```

### Install
```bash
source venv/Scripts/activate  # Windows Git Bash
pip install transformers pillow matplotlib requests
```

### Migrate Database
```bash
python manage.py makemigrations violence_detection
python manage.py migrate
```

### Run Server
```bash
python manage.py runserver
```

---

## 📱 Usage Examples

### Example 1: Basic Detection
1. Go to http://127.0.0.1:8000/violence-detection/
2. Enter: `https://example.com/sample-video.mp4`
3. Click "Detect Violence"
4. View results with confidence score and visual charts

### Example 2: Review History
1. Go to http://127.0.0.1:8000/violence-detection/history/
2. Browse all past analyses
3. Click "View" to see results
4. Click "Frames" for frame analysis (if available)

---

## 🔐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/violence-detection/` | GET | Main input form |
| `/violence-detection/detect/` | POST | Submit video for detection |
| `/violence-detection/result/<id>/` | GET | View detection results |
| `/violence-detection/frame-analysis/<id>/` | GET | Run/view frame analysis |
| `/violence-detection/history/` | GET | View analysis history |

---

## 🐛 Troubleshooting

### Issue: "API request timed out"
**Solution**: Video might be too long. Try a shorter video or wait longer.

### Issue: "Failed to download video"
**Solution**: 
- Ensure video URL is publicly accessible
- Check video format (mp4, avi, mov, webm supported)
- Verify internet connection

### Issue: "No frames could be extracted"
**Solution**:
- Video might be corrupted
- Try a different video format
- Ensure video has valid content

### Issue: Transformers not installed
**Solution**:
```bash
pip install transformers pillow
```

### Issue: Torch not available
**Note**: Torch is optional but recommended for better performance
```bash
pip install torch torchvision  # Large download ~2GB
```

---

## 📈 Performance Notes

### Primary Detection
- **Speed**: ~30-60 seconds (depends on HF Space load)
- **Accuracy**: Based on your trained model
- **Cost**: Free (using HF Spaces)

### Frame Analysis
- **Speed**: ~10-30 seconds for 8 frames
- **Memory**: ~500MB RAM
- **Storage**: Temporary frames cleaned after analysis

### Optimization Tips
1. Use shorter videos for faster results
2. Primary detection is faster than frame analysis
3. Frame analysis runs locally (requires transformers)
4. Charts are saved to `media/charts/` directory

---

## 🎓 Model Information

### Primary Model (Your HF Space)
- **Name**: gopiiis/violence-detection-demo
- **Type**: Custom video classifier
- **Deployment**: Hugging Face Space
- **Access**: Public API endpoint

### Secondary Model (Transformers)
- **Name**: jaranohaal/vit-base-violence-detection
- **Architecture**: Vision Transformer (ViT)
- **Task**: Image classification
- **Purpose**: Frame-level analysis

---

## 📝 Database Schema

### VideoAnalysis Model
```python
- video_url: URLField (video link)
- prediction: CharField (Violence/Non-Violence)
- confidence: FloatField (0-1)
- threshold: FloatField (default: 0.5)
- frame_analysis_done: BooleanField
- total_frames: IntegerField
- violent_frames: IntegerField
- non_violent_frames: IntegerField
- frame_results: JSONField (detailed results)
- chart_path: CharField (path to chart image)
- created_at: DateTimeField
- updated_at: DateTimeField
```

---

## 🔄 Workflow

```
User Input (Video URL)
        ↓
Primary Detection (HF Space API)
        ↓
Display Results (Prediction + Confidence)
        ↓
[Optional] User clicks "Frame Analysis"
        ↓
Download Video → Extract Frames → Analyze with Transformers
        ↓
Generate Chart → Save Results → Display
```

---

## 🎨 UI Components

### Main Page (`index.html`)
- Clean, modern design
- Video URL input field
- Submit button
- Usage instructions

### Results Page (`results.html`)
- Prediction label (Violence/Non-Violence)
- Animated confidence bar
- Threshold explanation
- Action buttons

### Frame Analysis Page (`frame_analysis.html`)
- Summary statistics cards
- Visual bar chart
- Detailed frame table
- Back navigation

### History Page (`history.html`)
- Grid of past analyses
- Quick view options
- Filter capabilities

---

## 🌐 Supported Video Sources

✅ Direct video URLs (.mp4, .avi, .mov, .webm)  
✅ YouTube videos (paste video URL)  
✅ Publicly accessible video links  
✅ Cloud storage links (Dropbox, Google Drive, etc.)  

❌ Private/authentication-required videos  
❌ Live streams  
❌ DRM-protected content  

---

## 💡 Best Practices

1. **Test with short videos first** (10-30 seconds)
2. **Use direct video URLs** when possible
3. **Check video accessibility** before submitting
4. **Run frame analysis** for detailed insights
5. **Review history** to track past analyses
6. **Monitor API quotas** if using production

---

## 📞 Support & Feedback

For issues or questions:
- Check troubleshooting section above
- Review Django logs for errors
- Test HF Space API independently
- Verify all dependencies installed
- Check model availability

---

## 🚀 Current Features

Implemented capabilities:
- ✅ Video URL violence detection
- ✅ HF Space model integration
- ✅ Confidence score analysis
- ✅ Visual charts and graphs
- ✅ Detection history tracking
- ✅ Beautiful responsive UI
- ✅ Error handling and validation

---

**Happy Analyzing! 🎬🔍**
