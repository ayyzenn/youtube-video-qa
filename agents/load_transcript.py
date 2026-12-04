"""
Module for extracting transcripts from YouTube videos using YouTube Transcript API.
"""
from youtube_transcript_api import (
    YouTubeTranscriptApi,
    CouldNotRetrieveTranscript,
    NoTranscriptFound,
    TranscriptsDisabled,
    VideoUnavailable,
)
import re


class TranscriptError(Exception):
    """Raised when a transcript cannot be loaded for a video."""


def load_transcript(video_id):
    """
    Extract and format transcript from a YouTube video.

    Args:
        video_id (str): YouTube video ID (e.g., 'q9MD_hU2Yd8')
                        Do not pass the full URL, only the ID

    Returns:
        str: Formatted transcript as a single string

    Raises:
        TranscriptError: If the video has no captions, captions are disabled,
                         the video is unavailable, or YouTube blocks the request
    """
    # Extract video ID if a full URL is provided
    if "youtube.com" in video_id or "youtu.be" in video_id:
        pattern = r'(?:v=|\/)([0-9A-Za-z_-]{11})(?:[&?]|$)'
        match = re.search(pattern, video_id)
        if match:
            video_id = match.group(1)

    # Get transcript from YouTube
    try:
        transcript = YouTubeTranscriptApi().fetch(video_id)
    except TranscriptsDisabled:
        raise TranscriptError("Captions are turned off for this video, so there is no transcript to read.")
    except NoTranscriptFound:
        raise TranscriptError("This video has no English captions, so there is no transcript to read.")
    except VideoUnavailable:
        raise TranscriptError("This video is unavailable. Check the URL or video ID.")
    except CouldNotRetrieveTranscript as e:
        raise TranscriptError(f"Could not get the transcript: {e.cause}")

    # Combine all text segments into a single string
    return " ".join(snippet.text for snippet in transcript)
