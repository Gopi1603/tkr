# 🚀 Quick Reference - Violence Detection System

## URLs

| Feature | URL |
|---------|-----|
| **Violence Detection** | http://127.0.0.1:8000/violence-detection/ |
| **Analysis History** | http://127.0.0.1:8000/violence-detection/history/ |
| **Main App** | http://127.0.0.1:8000/ |

---

## 🎯 Detection Flow

```
User submits video URL
        ↓
┌───────────────────────────────────────┐
│  Gradio Client (PRIMARY)              │
│  Gopiiis/violence-detection-demo      │
│  - No 405 errors                      │
│  - Auto endpoint discovery            │
│  - Official HF integration            │
└───────────────────────────────────────┘
        ↓ (if fails)
┌───────────────────────────────────────┐
│  Transformers (SECONDARY)             │
│  jaranohaal/vit-base-violence-detection│
│  - Local inference                    │
│  - 8 frame analysis                   │
│  - Offline capable                    │
└───────────────────────────────────────┘
        ↓ (if fails)
┌───────────────────────────────────────┐
│  Demo Mode (TERTIARY)                 │
│  Keyword-based detection              │
│  - Always available                   │
│  - Quick response                     │
└───────────────────────────────────────┘
```

---

## 🔑 Key Code

### Gradio Client Usage:
```python
from gradio_client import Client

client = Client("Gopiiis/violence-detection-demo")
result = client.predict(video_url, api_name="/predict")
```

### Installation:
```bash
pip install gradio_client
```

---

## 📊 Status Indicators

| Indicator | Meaning | Model Used |
|-----------|---------|------------|
| **No banner** | Primary success | HF Space (Gradio) |
| **🔵 Blue banner** | Fallback mode | Transformers (Local) |
| **🟡 Yellow banner** | Demo mode | Keyword-based |

---

## 🛠️ Troubleshooting

### "Gradio Client not installed"
```bash
source venv/Scripts/activate
pip install gradio_client
```

### "Space may be sleeping"
- Wait 30 seconds and retry
- Or system auto-falls back to Transformers

### Server not running
```bash
python manage.py runserver
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| gradio_client | 2.0.3 | HF Space integration |
| transformers | 4.30+ | Fallback model |
| torch | 2.0+ | ML inference |
| opencv-python | 4.10+ | Frame extraction |
| matplotlib | 3.7+ | Charts |

---

## 🎨 Features

✅ **Video-level detection** - Overall violence classification  
✅ **Frame analysis** - 8-frame detailed breakdown  
✅ **Confidence scores** - Prediction certainty  
✅ **Visual charts** - Violence distribution graphs  
✅ **History tracking** - Past analysis results  
✅ **Auto-fallback** - 3-tier redundancy  
✅ **Beautiful UI** - Modern gradient design  

---

## 🔗 Documentation

| File | Content |
|------|---------|
| `GRADIO_CLIENT_SETUP.md` | Integration guide |
| `MIGRATION_SUMMARY.md` | Migration details |
| `VIOLENCE_DETECTION_GUIDE.md` | User guide |
| `README.md` | Project overview |
| `RUN.md` | Setup instructions |

---

## ⚡ Quick Commands

```bash
# Start server
python manage.py runserver

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

---

**Last Updated**: January 20, 2026  
**Status**: ✅ Production Ready  
**Server**: http://127.0.0.1:8000/
