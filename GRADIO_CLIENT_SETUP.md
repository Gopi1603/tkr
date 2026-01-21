# Gradio Client Integration Guide

## ✅ Why Gradio Client?

The violence detection system now uses **Gradio Client** library instead of direct REST API calls. This is the **official recommended approach** by Gradio for the following reasons:

### Advantages:
- **No endpoint format issues** - Avoids `/run/predict` vs `/call/predict` vs `/api/predict` confusion
- **Auto-handles Gradio versions** - Works with Gradio 3.x and 4.x automatically
- **Built-in error handling** - Better timeout and connection management
- **Official support** - Recommended by HuggingFace/Gradio documentation
- **Stable for production** - Most reliable method for website integration

## 🔧 Installation

The `gradio_client` package is already installed in your environment:

```bash
pip install gradio_client
```

## 📝 Implementation

### Code Usage:

```python
from gradio_client import Client

# Connect to HF Space (just use repo name)
client = Client("Gopiiis/violence-detection-demo")

# Call prediction
result = client.predict(
    video_url,
    api_name="/predict"
)
```

### Benefits vs REST:
- ❌ **OLD**: Had to try multiple endpoints, handle 405 errors, parse different response formats
- ✅ **NEW**: Single clean call, automatic endpoint discovery, consistent responses

## 🔄 Fallback System

The system maintains a robust 3-tier fallback:

1. **Primary**: Gradio Client → HF Space (`Gopiiis/violence-detection-demo`)
2. **Secondary**: Transformers pipeline → Local model (`jaranohaal/vit-base-violence-detection`)
3. **Tertiary**: Demo mode → Keyword-based detection

## 🚀 Current Status

- ✅ Gradio Client installed: v2.0.3
- ✅ Primary detection updated to use Client
- ✅ Fallback system working
- ✅ Error handling enhanced
- ✅ Requirements.txt updated

## 📖 How It Works

When a user submits a video URL:

1. **Gradio Client call** to `Gopiiis/violence-detection-demo` Space
2. If Space unavailable/sleeping → **Transformers fallback**
3. If Transformers fails → **Demo mode**

Each fallback level displays clear messages to the user:
- 🔵 Blue banner: "Using Transformers model"
- 🟡 Yellow banner: "Using demo mode"

## 🎯 API Endpoint

The `/predict` endpoint is automatically discovered by Gradio Client:
- No need to check "View API" page manually
- No hardcoded URLs
- No version-specific endpoint formats

## 🛠️ Troubleshooting

If you see "Gradio Client not installed":
```bash
source venv/Scripts/activate
pip install gradio_client
```

If Space times out:
- System automatically falls back to Transformers
- User sees informative message
- No errors displayed to end user

## 🔗 Resources

- Gradio Client Docs: https://www.gradio.app/guides/getting-started-with-the-python-client
- HF Space: https://huggingface.co/spaces/Gopiiis/violence-detection-demo
- Transformers Model: https://huggingface.co/jaranohaal/vit-base-violence-detection

---

**Last Updated**: January 20, 2026
**Status**: ✅ Production Ready
