# YouTube Content Detection System - Quick Start Guide

## 🌐 SERVER STATUS
✅ Server Running at: http://127.0.0.1:8000/

## ⚡ NEW INTEGRATED FEATURES!

### 🎯 Seamless Violence Detection Integration
- **Violence Detection Button** added to YouTube Content Analyzer
- **Auto-URL Transfer** - Paste YouTube link once, use it for both analyses
- **User Dashboard Integration** - Quick access card for Violence Detection
- **Unified Workflow** - Analyze content safety and violence in one place

### Auto-Fetch Feature:
1. **Paste YouTube Link** - Just paste any YouTube video URL
2. **Wait 1-2 Seconds** - The system automatically fetches video data
3. **Auto-Fill Magic** ✨ - All fields (title, views, likes, dislikes, comments) fill automatically
4. **Choose Analysis Type**:
   - Click **"Analyze Content with AI"** for content classification
   - Click **"Detect Violence"** for violence detection (uses same URL!)

### Without API Key (Manual Mode):
- If YouTube API is not configured, you can still manually enter the data
- The system will guide you on which fields to fill

### With API Key (Auto Mode):
1. Get your API key from https://console.cloud.google.com/
2. Enable YouTube Data API v3
3. Add your API key to `config.py`
4. Restart the server
5. Enjoy automatic data fetching! 🚀

## 🔑 DEMO CREDENTIALS

### 👤 USER LOGIN (Option 1)
- URL: http://127.0.0.1:8000/login/
- Username: `demo`
- Password: `demo123`

### 👤 USER LOGIN (Option 2)
- URL: http://127.0.0.1:8000/login/
- Username: `testuser`
- Password: `test123`

### 🔐 ADMIN LOGIN
- URL: http://127.0.0.1:8000/service/login/
- Username: `Admin`
- Password: `Admin`

## 📱 ALL AVAILABLE URLS

### Public Pages
- Homepage: http://127.0.0.1:8000/
- User Registration: http://127.0.0.1:8000/Register1/
- User Login: http://127.0.0.1:8000/login/

### 🚨 Violence Detection (NEW!)
- **Main Page**: http://127.0.0.1:8000/violence-detection/
- **Analysis History**: http://127.0.0.1:8000/violence-detection/history/
- **Detection Results**: http://127.0.0.1:8000/violence-detection/result/<id>/

### User Pages (After Login)
- User Profile: http://127.0.0.1:8000/ViewYourProfile/
- Predict Content: http://127.0.0.1:8000/Predict_YouTube_Content_Type/

### Admin Pages (After Admin Login)
- Admin Dashboard: http://127.0.0.1:8000/service/View_Remote_Users/
- View Predictions: http://127.0.0.1:8000/service/View_Prediction_Of_YouTube_Content_Type/
- View Ratios: http://127.0.0.1:8000/service/View_Prediction_Of_YouTube_Content_Ratio/
- Train Model: http://127.0.0.1:8000/service/train_model/
- Bar Chart: http://127.0.0.1:8000/service/charts/bar/
- Pie Chart: http://127.0.0.1:8000/service/charts/pie/
- Accuracy Chart: http://127.0.0.1:8000/service/charts1/bar/

## 🎯 TESTING WORKFLOW

### For Users:
1. Login with demo/demo123 at http://127.0.0.1:8000/login/
2. View your profile
3. Click "Predict Content"
4. Fill in video details (Content Description is most important)
5. Submit to see prediction

### Sample Content for Testing:

**For True Content (Safe):**
```
This is an educational cartoon video teaching children about numbers and counting.
The characters are friendly animals helping kids learn basic math.
```

**For False Content (Inappropriate):**
```
This video contains violence and explicit adult content.
It shows inappropriate scenes that are harmful for children.
```

### For Admin:
1. Login with Admin/Admin at http://127.0.0.1:8000/service/login/
2. View registered users
3. Check all predictions
4. See analytics charts
5. Train models to view accuracy

## 🛠️ TECHNICAL DETAILS

### Technologies Used:
- Django 5.1.4
- Python 3.12+
- SQLite Database
- Chart.js for visualizations
- Machine Learning: Naive Bayes, SVM, Logistic Regression, Decision Tree

### Violence Detection Stack:
- **Gradio Client >= 0.7.0**: Official HF Space integration (stable, production-ready)
- **Primary Model**: Hugging Face Space (Gopiiis/violence-detection-demo)
- **Transformers >= 4.30.0**: AI model framework
- **PyTorch >= 2.0.0**: Deep learning backend
- **Torchvision >= 0.15.0**: Computer vision utilities
- **Accelerate >= 0.20.0**: Efficient model loading
- **OpenCV-headless 4.10.0.84**: Video frame extraction
- **Matplotlib >= 3.7.0**: Chart generation
- **Pillow >= 9.5.0**: Image processing
- **yt-dlp >= 2023.10.0**: YouTube video downloader
- **Requests >= 2.28.0**: HTTP library

### Project Structure:
```
project file/
├── content_detection/          # Main project settings
├── Remote_User/                # User app (registration, login, prediction)
├── Service_Provider/           # Admin app (dashboard, analytics)
├── violence_detection/         # NEW: Violence detection app
│   ├── views.py               # API integration & frame analysis
│   ├── models.py              # VideoAnalysis model
│   ├── templates/             # Beautiful UI templates
│   └── migrations/            # Database migrations
├── templates/                  # HTML templates
├── static/                     # CSS, JS, images
├── media/                      # NEW: Charts & temp frames
├── manage.py                   # Django management
└── db.sqlite3                  # Database
```

## 🚀 FEATURES

### YouTube Content Detection
1. ✅ User Registration & Authentication
2. ✅ Content Prediction using ML
3. ✅ Admin Dashboard
4. ✅ Analytics & Charts
5. ✅ Model Training & Accuracy Display
6. ✅ Real-time Classification (True/False Content)
7. ✅ **Integrated Violence Detection** (NEW!)

### 🚨 Violence Detection System (Fully Integrated!)
8. ✅ **Seamless Integration**: Access from user dashboard and content analyzer
9. ✅ **Auto-URL Transfer**: Use YouTube link from content analyzer
10. ✅ **Dual AI Models**: Hugging Face Space + Transformers
11. ✅ **Primary Detection**: Video-level violence classification
12. ✅ **Visual Charts**: Matplotlib-based violence distribution graphs
13. ✅ **Confidence Scores**: Threshold-based predictions
14. ✅ **Analysis History**: Track all past detections
15. ✅ **Beautiful UI**: Modern gradient design with animations

## 📊 MODEL ACCURACY (Demo Values)
- Naive Bayes: 92.5%
- SVM: 94.2%
- Logistic Regression: 93.8%
- Decision Tree: 95.66%

## 💡 NOTES
- This is a development server - not for production use
- All demo data is stored in SQLite database
- The prediction currently uses keyword-based classification (demo mode)
- Full ML model can be integrated with actual training dataset

## 🚨 VIOLENCE DETECTION - QUICK START

### How to Use (3 Ways):

#### Method 1: From User Dashboard
1. Login at http://127.0.0.1:8000/login/
2. Click the **"Violence Detection"** card
3. Enter video URL and analyze

#### Method 2: From Content Analyzer (Recommended!)
1. Go to **Predict Content** page
2. Paste YouTube URL (auto-fetch fills details)
3. Click **"Detect Violence"** button
4. URL automatically transfers - just click detect!

#### Method 3: Direct Access
1. Navigate to http://127.0.0.1:8000/violence-detection/
2. Paste any public video URL
3. Click "Detect Violence"

### Features:
- ✅ **Instant Detection**: Get results in 30-60 seconds
- ✅ **Dual AI Models**: Hugging Face Space for reliable predictions
- ✅ **Visual Charts**: See violence distribution and confidence scores
- ✅ **Detailed Results**: Comprehensive analysis with threshold detection
- ✅ **History Tracking**: Review all past analyses

### Configuration:
Edit `.env` file:
```env
HF_VIOLENCE_API_URL=https://gopiiis-violence-detection-demo.hf.space/run/predict
```

### Documentation:
- **Complete Guide**: `VIOLENCE_DETECTION_GUIDE.md`
- **Quick Reference**: `QUICK_REFERENCE.md`
- **Implementation**: `IMPLEMENTATION_SUMMARY.md`

---
**Last Updated:** January 20, 2026
**Status:** ✅ All Systems Operational (YouTube Content + Violence Detection)
