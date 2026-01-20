"""
API Views for Violence Detection
Handles YouTube video analysis with HF Space file uploads
"""

import os
import json
import subprocess
import tempfile
import uuid
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

# Check for gradio_client
try:
    from gradio_client import Client, handle_file
    GRADIO_CLIENT_AVAILABLE = True
except ImportError:
    GRADIO_CLIENT_AVAILABLE = False


# Constants
MAX_VIDEO_SIZE_MB = 100
DOWNLOAD_TIMEOUT = 60
CLIP_DURATION = 8  # seconds
HF_SPACE = "Gopiiis/violence-detection-demo"


@csrf_exempt
@require_http_methods(["POST"])
def analyze_youtube_video(request):
    """
    API endpoint to analyze YouTube videos using HF Space models
    
    POST /api/violence/analyze/
    Body: {
        "youtube_url": "https://www.youtube.com/watch?v=...",
        "model": "primary" | "secondary"
    }
    
    Returns: {
        "success": true,
        "label": "Violence",
        "confidence": 0.85,
        "model_used": "primary",
        "raw_response": "..."
    }
    """
    
    if not GRADIO_CLIENT_AVAILABLE:
        return JsonResponse({
            'success': False,
            'error': 'Gradio Client not installed. Run: pip install gradio_client'
        }, status=500)
    
    try:
        # Parse request body
        data = json.loads(request.body)
        youtube_url = data.get('youtube_url', '').strip()
        model = data.get('model', 'primary').lower()
        
        # Validate inputs
        if not youtube_url:
            return JsonResponse({
                'success': False,
                'error': 'YouTube URL is required'
            }, status=400)
        
        if model not in ['primary', 'secondary']:
            return JsonResponse({
                'success': False,
                'error': 'Model must be "primary" or "secondary"'
            }, status=400)
        
        # Temporary file paths
        temp_dir = tempfile.gettempdir()
        video_id = uuid.uuid4().hex
        download_path = os.path.join(temp_dir, f"{video_id}_full.mp4")
        clip_path = os.path.join(temp_dir, f"{video_id}_clip.mp4")
        
        try:
            # Step 1: Download YouTube video (first 20 seconds to save time/space)
            print(f"📥 Downloading YouTube video: {youtube_url}")
            download_result = download_youtube_video(youtube_url, download_path)
            
            if not download_result['success']:
                return JsonResponse(download_result, status=400)
            
            # Step 2: Cut first 8 seconds using ffmpeg
            print(f"✂️ Cutting first {CLIP_DURATION} seconds...")
            cut_result = cut_video_clip(download_path, clip_path, CLIP_DURATION)
            
            if not cut_result['success']:
                return JsonResponse(cut_result, status=500)
            
            # Step 3: Call HF Space with file upload
            print(f"🚀 Calling HF Space ({model} model)...")
            api_result = call_hf_space_with_file(clip_path, model)
            
            if not api_result['success']:
                return JsonResponse(api_result, status=500)
            
            # Success!
            return JsonResponse(api_result)
        
        finally:
            # Cleanup temporary files
            cleanup_temp_files([download_path, clip_path])
    
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON in request body'
        }, status=400)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        }, status=500)


def download_youtube_video(youtube_url, output_path):
    """
    Download YouTube video using yt-dlp
    Downloads only first ~20 seconds to save time/bandwidth
    """
    try:
        # Check if yt-dlp is installed
        check_cmd = ['yt-dlp', '--version']
        try:
            subprocess.run(check_cmd, capture_output=True, check=True, timeout=5)
        except (subprocess.CalledProcessError, FileNotFoundError):
            return {
                'success': False,
                'error': 'yt-dlp not installed. Install with: pip install yt-dlp'
            }
        
        # Download command with size/duration limits
        cmd = [
            'yt-dlp',
            '--no-playlist',
            '-f', 'mp4/best[height<=720]',  # Max 720p to save bandwidth
            '--download-sections', '*00:00:00-00:00:20',  # First 20 seconds
            '-o', output_path,
            youtube_url,
        ]
        
        # Run download with timeout
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=DOWNLOAD_TIMEOUT
        )
        
        if process.returncode != 0:
            return {
                'success': False,
                'error': f'yt-dlp failed: {process.stderr[-500:]}'
            }
        
        # Check if file exists and size is reasonable
        if not os.path.exists(output_path):
            return {
                'success': False,
                'error': 'Downloaded video file not found'
            }
        
        file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
        if file_size_mb > MAX_VIDEO_SIZE_MB:
            os.remove(output_path)
            return {
                'success': False,
                'error': f'Video too large ({file_size_mb:.1f}MB > {MAX_VIDEO_SIZE_MB}MB)'
            }
        
        print(f"✅ Downloaded {file_size_mb:.1f}MB")
        return {'success': True, 'file_size_mb': file_size_mb}
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'error': f'Download timeout ({DOWNLOAD_TIMEOUT}s) - video may be too large'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Download error: {str(e)}'
        }


def cut_video_clip(input_path, output_path, duration_seconds):
    """
    Cut first N seconds of video using ffmpeg
    """
    try:
        # Check if ffmpeg is installed
        check_cmd = ['ffmpeg', '-version']
        try:
            subprocess.run(check_cmd, capture_output=True, check=True, timeout=5)
        except (subprocess.CalledProcessError, FileNotFoundError):
            return {
                'success': False,
                'error': 'ffmpeg not installed. Download from: https://ffmpeg.org/download.html'
            }
        
        # Cut video command
        cmd = [
            'ffmpeg',
            '-i', input_path,
            '-t', str(duration_seconds),  # First N seconds
            '-c:v', 'libx264',  # Re-encode to ensure compatibility
            '-c:a', 'aac',
            '-y',  # Overwrite output
            output_path
        ]
        
        # Run ffmpeg with timeout
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if process.returncode != 0:
            return {
                'success': False,
                'error': f'ffmpeg failed: {process.stderr[-500:]}'
            }
        
        if not os.path.exists(output_path):
            return {
                'success': False,
                'error': 'Cut video file not created'
            }
        
        clip_size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"✅ Created {duration_seconds}s clip ({clip_size_mb:.1f}MB)")
        return {'success': True, 'clip_size_mb': clip_size_mb}
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'error': 'ffmpeg timeout - video processing failed'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Video cutting error: {str(e)}'
        }


def call_hf_space_with_file(video_file_path, model):
    """
    Call HF Space with file upload using handle_file()
    
    Args:
        video_file_path: Path to video file on disk
        model: "primary" or "secondary"
    
    Returns:
        dict with success, label, confidence, raw_response
    """
    try:
        client = Client(HF_SPACE)
        
        # Determine API endpoint
        api_name = "/predict_my_model" if model == "primary" else "/predict_model2"
        
        # Call with file upload (NOT YouTube URL)
        print(f"📤 Uploading {os.path.basename(video_file_path)} to HF Space...")
        result = client.predict(
            video_file=handle_file(video_file_path),
            youtube_url="",  # Empty since we're uploading file
            api_name=api_name
        )
        
        print(f"✅ HF Space result: {result}")
        
        # Parse result string
        # Format: "✅ My Model\nPrediction: Violence\nConfidence: 0.850\nThreshold: 0.60"
        parsed = parse_hf_result(result, model)
        
        return {
            'success': True,
            'label': parsed['label'],
            'confidence': parsed['confidence'],
            'model_used': model,
            'raw_response': result
        }
    
    except Exception as e:
        error_msg = str(e)
        
        # Provide helpful error messages
        if 'Could not find' in error_msg:
            error_msg = 'HF Space not found or is private'
        elif 'timeout' in error_msg.lower():
            error_msg = 'HF Space timeout - may be cold starting'
        
        return {
            'success': False,
            'error': f'HF Space error: {error_msg}'
        }


def parse_hf_result(result_str, model):
    """
    Parse HF Space text result into structured data
    
    Example formats:
    - "✅ My Model\nPrediction: Violence\nConfidence: 0.850\nThreshold: 0.60"
    - "✅ Model 2 (jaranohaal/vit-base-violence-detection)\nTop: violence (0.899)\n..."
    """
    try:
        if not isinstance(result_str, str):
            return {'label': 'Unknown', 'confidence': 0.0}
        
        lines = result_str.split('\n')
        
        label = 'Unknown'
        confidence = 0.0
        
        # Try to parse based on model
        if model == 'primary':
            # Format: "Prediction: Violence\nConfidence: 0.850"
            for line in lines:
                if 'Prediction:' in line:
                    label = line.split('Prediction:')[1].strip()
                elif 'Confidence:' in line:
                    try:
                        conf_str = line.split('Confidence:')[1].strip()
                        confidence = float(conf_str) * 100  # Convert to percentage
                    except:
                        pass
        else:
            # Format: "Top: violence (0.899)"
            for line in lines:
                if 'Top:' in line:
                    # Extract "violence (0.899)"
                    parts = line.split('Top:')[1].strip()
                    if '(' in parts and ')' in parts:
                        label = parts.split('(')[0].strip()
                        try:
                            conf_str = parts.split('(')[1].split(')')[0]
                            confidence = float(conf_str) * 100
                        except:
                            pass
        
        return {
            'label': label.title() if label else 'Unknown',
            'confidence': round(confidence, 2)
        }
    
    except Exception:
        return {'label': 'Unknown', 'confidence': 0.0}


def cleanup_temp_files(file_paths):
    """Remove temporary files"""
    for path in file_paths:
        if path and os.path.exists(path):
            try:
                os.remove(path)
                print(f"🗑️ Cleaned up: {os.path.basename(path)}")
            except Exception as e:
                print(f"⚠️ Cleanup failed for {path}: {e}")
