"""
Violence Detection App URLs
"""
from django.urls import path
from . import views
from . import api_views

app_name = 'violence_detection'

urlpatterns = [
    # Main page with video URL input
    path('', views.index, name='index'),
    
    # Primary violence detection endpoint
    path('detect/', views.detect_violence, name='detect'),
    
    # API endpoint for YouTube video analysis with file upload
    path('api/analyze/', api_views.analyze_youtube_video, name='api_analyze'),
    
    # Secondary frame analysis endpoint
    path('frame-analysis/<int:analysis_id>/', views.frame_analysis, name='frame_analysis'),
    
    # View existing result
    path('result/<int:analysis_id>/', views.view_result, name='view_result'),
    
    # Analysis history
    path('history/', views.analysis_history, name='history'),
]
