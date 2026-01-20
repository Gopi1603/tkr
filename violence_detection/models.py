from django.db import models
from django.contrib.auth.models import User


class VideoAnalysis(models.Model):
    """
    Model to store video violence detection analysis results
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    video_url = models.URLField(max_length=500)
    prediction = models.CharField(max_length=100)  # e.g., "Violence" or "Non-Violence"
    confidence = models.FloatField()  # Confidence score (0-1)
    threshold = models.FloatField(default=0.5)
    
    # Frame analysis results (optional)
    frame_analysis_done = models.BooleanField(default=False)
    total_frames = models.IntegerField(null=True, blank=True)
    violent_frames = models.IntegerField(null=True, blank=True)
    non_violent_frames = models.IntegerField(null=True, blank=True)
    frame_results = models.JSONField(null=True, blank=True)  # Detailed frame-by-frame results
    
    # Chart image path
    chart_path = models.CharField(max_length=500, null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Video Analysis'
        verbose_name_plural = 'Video Analyses'
    
    def __str__(self):
        return f"{self.prediction} ({self.confidence:.2f}) - {self.video_url[:50]}"
    
    def get_violence_percentage(self):
        """Calculate percentage of violent frames"""
        if self.total_frames and self.total_frames > 0:
            return (self.violent_frames / self.total_frames) * 100
        return 0
