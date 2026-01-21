# YouTube Video Analysis API - Implementation Guide

## Overview
Added two new analysis buttons to the Django violence detection website that download YouTube videos and analyze them using HuggingFace Space models with file uploads.

## Files Created/Modified

### 1. **violence_detection/api_views.py** (NEW)
Complete API implementation with:
- **Endpoint**: `POST /violence-detection/api/analyze/`
- **Parameters**: 
  - `youtube_url`: YouTube video URL
  - `model`: "primary" or "secondary"
- **Response**: JSON with label, confidence, raw_response

**Features**:
- Downloads YouTube video with yt-dlp (first 20 seconds)
- Cuts first 8 seconds with ffmpeg
- Uploads to HF Space using `handle_file(clip_path)`
- Parses response text into structured JSON
- Automatic cleanup of temp files
- Timeout protection (60s download, 30s ffmpeg)
- File size limits (100MB max)
- Error handling with helpful messages

**API Calls**:
```python
# Primary Model
client.predict(
    video_file=handle_file(clip_path),
    youtube_url="",
    api_name="/predict_my_model"
)

# Secondary Model
client.predict(
    video_file=handle_file(clip_path),
    youtube_url="",
    api_name="/predict_model2"
)
```

### 2. **violence_detection/urls.py** (MODIFIED)
Added new route:
```python
path('api/analyze/', api_views.analyze_youtube_video, name='api_analyze'),
```

### 3. **violence_detection/templates/violence_detection/index.html** (MODIFIED)
Added new section with:
- YouTube URL input field
- Two analysis buttons (Primary & Secondary)
- Loading spinner with progress message
- Results display (model, label, confidence, raw response)
- Error display
- JavaScript `analyzeVideo(model)` function

**UI Features**:
- Buttons disabled during analysis
- Loader shows "Processing video... 30-60 seconds"
- Results shown on same page (no iframe)
- Clean error messages

### 4. **requirements.txt** (MODIFIED)
Added:
```
yt-dlp>=2023.10.0  # YouTube video downloader
```

## Dependencies

### Already Installed ✅
- yt-dlp (2025.12.8)
- ffmpeg (6.0)
- gradio_client
- Django 5.1.4

### Required System Tools
- **yt-dlp**: For YouTube downloads
- **ffmpeg**: For video cutting

## API Usage Examples

### Request (Primary Model)
```bash
curl -X POST http://localhost:8000/violence-detection/api/analyze/ \
  -H "Content-Type: application/json" \
  -d '{
    "youtube_url": "https://www.youtube.com/watch?v=QC8iQqtG0hg",
    "model": "primary"
  }'
```

### Success Response
```json
{
  "success": true,
  "label": "Violence",
  "confidence": 85.0,
  "model_used": "primary",
  "raw_response": "✅ My Model\nPrediction: Violence\nConfidence: 0.850\nThreshold: 0.60"
}
```

### Error Response
```json
{
  "success": false,
  "error": "yt-dlp failed: Video not found"
}
```

## Testing

1. **Start Django Server**:
   ```bash
   python manage.py runserver
   ```

2. **Navigate to**: http://127.0.0.1:8000/violence-detection/

3. **Test YouTube Analysis**:
   - Scroll to "YouTube Video Analysis" section
   - Paste YouTube URL: `https://www.youtube.com/watch?v=QC8iQqtG0hg`
   - Click "Analyze (Primary Model)" or "Analyze (Backup Model)"
   - Wait 30-60 seconds for processing
   - View results on same page

## How It Works

1. **User clicks button** → JavaScript sends POST to `/api/analyze/`
2. **Backend downloads** → yt-dlp fetches first 20 seconds of YouTube video
3. **Backend cuts** → ffmpeg extracts first 8 seconds as mp4 clip
4. **Backend uploads** → gradio_client sends file to HF Space
5. **HF Space processes** → Runs violence detection model
6. **Backend parses** → Extracts label + confidence from text response
7. **Frontend displays** → Shows results without page reload

## Model Differences

### Primary Model (`/predict_my_model`)
- Custom SavedModel from Space owner
- Threshold: 0.60
- Returns: Prediction + Confidence + Threshold

### Secondary Model (`/predict_model2`)
- Uses: jaranohaal/vit-base-violence-detection
- Returns: Top-3 predictions with scores

## Error Handling

The API handles these errors gracefully:
- ❌ YouTube video not found
- ❌ Download timeout (>60s)
- ❌ Video too large (>100MB)
- ❌ ffmpeg not installed
- ❌ yt-dlp not installed
- ❌ HF Space timeout/errors
- ❌ Invalid JSON request

## Performance

- **Download**: ~5-15 seconds (first 20s of video)
- **Cutting**: ~2-5 seconds (ffmpeg processing)
- **Upload**: ~10-20 seconds (file size dependent)
- **HF Space**: ~10-30 seconds (model inference)
- **Total**: ~30-60 seconds typical

## Security Considerations

1. **File Size Limits**: 100MB max to prevent abuse
2. **Timeout Protection**: 60s download, 30s ffmpeg
3. **Temp File Cleanup**: Automatic deletion in `finally` block
4. **CSRF Exempt**: Added for API endpoint (use tokens in production)
5. **Input Validation**: Checks YouTube URL format and model parameter

## Future Improvements

- [ ] Add authentication/rate limiting
- [ ] Support batch analysis
- [ ] Save results to database
- [ ] Add progress updates via WebSocket
- [ ] Support more video sources (Vimeo, etc.)
- [ ] Cache results for same YouTube URLs
- [ ] Add thumbnail preview

## Troubleshooting

**Error: "yt-dlp not installed"**
```bash
pip install yt-dlp
```

**Error: "ffmpeg not installed"**
- Windows: Download from https://ffmpeg.org/download.html
- Linux: `sudo apt-get install ffmpeg`
- macOS: `brew install ffmpeg`

**Error: "HF Space timeout"**
- Space may be cold starting (first request slower)
- Try again after 30 seconds
- Check Space status at: https://huggingface.co/spaces/Gopiiis/violence-detection-demo

**Error: "Video too large"**
- Use shorter videos
- Adjust MAX_VIDEO_SIZE_MB in api_views.py

---
**Status**: ✅ Fully Implemented and Ready for Testing
**Date**: January 21, 2026
