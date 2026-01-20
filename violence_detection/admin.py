from django.contrib import admin
from .models import VideoAnalysis

@admin.register(VideoAnalysis)
class VideoAnalysisAdmin(admin.ModelAdmin):
    list_display = ['id', 'video_url', 'prediction', 'confidence', 'created_at']
    list_filter = ['prediction', 'created_at']
    search_fields = ['video_url', 'prediction']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
