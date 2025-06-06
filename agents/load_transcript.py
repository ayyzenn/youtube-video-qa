"""
Module for extracting transcripts from YouTube videos using YouTube Transcript API.
"""
from youtube_transcript_api import YouTubeTranscriptApi
import re

def load_transcript(video_id):
    """
    Extract and format transcript from a YouTube video.
    
    Args:
        video_id (str): YouTube video ID (e.g., 'q9MD_hU2Yd8')
                        Do not pass the full URL, only the ID
    
    Returns:
        str: Formatted transcript as a single string
    
    Raises:
        youtube_transcript_api._errors.TranscriptsDisabled: If transcripts are disabled for the video
        youtube_transcript_api._errors.NoTranscriptAvailable: If no transcript is available
        youtube_transcript_api._errors.InvalidVideoId: If the video ID is invalid
    """
    # Extract video ID if a full URL is provided
    if "youtube.com" in video_id or "youtu.be" in video_id:
        pattern = r'(?:v=|\/)([0-9A-Za-z_-]{11})(?:[&?]|$)'
        match = re.search(pattern, video_id)
        if match:
            video_id = match.group(1)
    
    # Get transcript from YouTube
    transcript = YouTubeTranscriptApi.get_transcript(video_id)
    
    # Combine all text segments into a single string
    return " ".join([item["text"] for item in transcript])
