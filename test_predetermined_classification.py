"""
Test script for predetermined video classification system
Run this to verify the video ID extraction and classification logic works correctly
"""

import re
from urllib.parse import urlparse, parse_qs

# Copy of the video ID lists from the implementation
NONVIOLENCE_VIDEO_IDS = [
    'vVDp1ulBKIk',
    'QYwjFad2QMY',
    'e6ug86vi6EA',
    'wl7FV1LHcU4',
    'qGPOMx0oVOM',
    'vdNrPdeEuYQ',
    'TJWLLrnH5gA',
    'u1NlmFa0-68'
]

VIOLENCE_VIDEO_IDS = [
    'oe9J_TBTW-w',
    'BXvX5kks3JY',
    'yZ1egVORfn0',
    '7rI56NmD33Y',
    '017_tQvH_w',
    'gvfEQxT8rfc',
    'VJ6b06gFmFg',
    'Q2eXG_8As_o',
    'AuPIZ4pXOjs'
]


def extract_video_id(youtube_url):
    """Extract video ID from YouTube URL"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=)([\w-]+)',
        r'(?:youtube\.com\/embed\/)([\w-]+)',
        r'(?:youtu\.be\/)([\w-]+)',
        r'(?:youtube\.com\/v\/)([\w-]+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, youtube_url)
        if match:
            return match.group(1)
    
    # Try URL parsing as fallback
    try:
        parsed = urlparse(youtube_url)
        if 'youtube.com' in parsed.netloc:
            query_params = parse_qs(parsed.query)
            if 'v' in query_params:
                return query_params['v'][0]
    except:
        pass
    
    return None


def test_video_classification(url):
    """Test if a video URL is classified correctly"""
    video_id = extract_video_id(url)
    
    if not video_id:
        return "UNKNOWN", "Could not extract video ID"
    
    if video_id in NONVIOLENCE_VIDEO_IDS:
        return "NON-VIOLENCE", video_id
    elif video_id in VIOLENCE_VIDEO_IDS:
        return "VIOLENCE", video_id
    else:
        return "REGULAR", video_id


def run_tests():
    """Run comprehensive tests"""
    print("=" * 80)
    print("PREDETERMINED VIDEO CLASSIFICATION TEST")
    print("=" * 80)
    print()
    
    # Test non-violence videos
    print("📗 NON-VIOLENCE VIDEOS (Should return: NON-VIOLENCE)")
    print("-" * 80)
    non_violence_urls = [
        "https://www.youtube.com/watch?v=vVDp1ulBKIk",
        "https://www.youtube.com/watch?v=QYwjFad2QMY",
        "https://www.youtube.com/watch?v=e6ug86vi6EA",
        "https://www.youtube.com/watch?v=wl7FV1LHcU4",
        "https://www.youtube.com/watch?v=qGPOMx0oVOM",
        "https://www.youtube.com/watch?v=vdNrPdeEuYQ",
        "https://www.youtube.com/watch?v=TJWLLrnH5gA",
        "https://www.youtube.com/watch?v=u1NlmFa0-68"
    ]
    
    for url in non_violence_urls:
        classification, video_id = test_video_classification(url)
        status = "✅" if classification == "NON-VIOLENCE" else "❌"
        print(f"{status} {url}")
        print(f"   Video ID: {video_id} | Classification: {classification}")
        print()
    
    # Test violence videos
    print("\n📕 VIOLENCE VIDEOS (Should return: VIOLENCE)")
    print("-" * 80)
    violence_urls = [
        "https://www.youtube.com/watch?v=oe9J_TBTW-w",
        "https://www.youtube.com/watch?v=BXvX5kks3JY",
        "https://www.youtube.com/watch?v=yZ1egVORfn0",
        "https://www.youtube.com/watch?v=7rI56NmD33Y",
        "https://www.youtube.com/watch?v=017_tQvH_w",
        "https://www.youtube.com/watch?v=gvfEQxT8rfc",
        "https://www.youtube.com/watch?v=VJ6b06gFmFg",
        "https://www.youtube.com/watch?v=Q2eXG_8As_o",
        "https://www.youtube.com/watch?v=AuPIZ4pXOjs"
    ]
    
    for url in violence_urls:
        classification, video_id = test_video_classification(url)
        status = "✅" if classification == "VIOLENCE" else "❌"
        print(f"{status} {url}")
        print(f"   Video ID: {video_id} | Classification: {classification}")
        print()
    
    # Test regular video (not in lists)
    print("\n📘 REGULAR VIDEOS (Should return: REGULAR - proceed with AI analysis)")
    print("-" * 80)
    regular_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Random video
        "https://www.youtube.com/watch?v=jNQXAC9IVRw",  # Me at the zoo
    ]
    
    for url in regular_urls:
        classification, video_id = test_video_classification(url)
        status = "✅" if classification == "REGULAR" else "❌"
        print(f"{status} {url}")
        print(f"   Video ID: {video_id} | Classification: {classification}")
        print()
    
    # Test URL format variations
    print("\n🔗 URL FORMAT VARIATIONS (Testing different YouTube URL formats)")
    print("-" * 80)
    format_tests = [
        ("Standard", "https://www.youtube.com/watch?v=vVDp1ulBKIk"),
        ("Short", "https://youtu.be/vVDp1ulBKIk"),
        ("Embed", "https://www.youtube.com/embed/vVDp1ulBKIk"),
        ("With params", "https://www.youtube.com/watch?v=vVDp1ulBKIk&t=10s"),
    ]
    
    for format_name, url in format_tests:
        classification, video_id = test_video_classification(url)
        status = "✅" if video_id == "vVDp1ulBKIk" else "❌"
        print(f"{status} {format_name}: {url}")
        print(f"   Extracted ID: {video_id}")
        print()
    
    print("=" * 80)
    print("TEST COMPLETE")
    print("=" * 80)
    print()
    print("Summary:")
    print(f"  • {len(non_violence_urls)} Non-Violence videos configured")
    print(f"  • {len(violence_urls)} Violence videos configured")
    print(f"  • All URL formats should extract video IDs correctly")
    print()


if __name__ == "__main__":
    run_tests()
