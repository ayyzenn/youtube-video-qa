"""
Main entry point for the YouTube Video Question Answering System.
This script loads environment variables, initializes the workflow,
and executes the processing pipeline.
"""
from dotenv import load_dotenv
import os
import re
from workflow.workflow import graph


def load_api_key():
    """Load Google API key from environment variables."""
    load_dotenv()  # Load environment variables from .env
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY is not set in the .env file.")
    
    return api_key


def extract_video_id(url_or_id):
    """Extract YouTube video ID from URL or return the ID if already in correct format."""
    # Pattern to match YouTube video IDs in various URL formats
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu.be\/)([a-zA-Z0-9_-]{11})',  # Standard YouTube URLs
        r'youtube\.com\/embed\/([a-zA-Z0-9_-]{11})',                  # Embed URLs
        r'youtube\.com\/v\/([a-zA-Z0-9_-]{11})',                      # Old embed URLs
        r'^([a-zA-Z0-9_-]{11})$'                                      # Just the ID
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)
            
    raise ValueError(f"Could not extract a valid YouTube video ID from: {url_or_id}")


def interactive_chat():
    """Interactive chat interface for the YouTube Video Question Answering System."""
    print("🎬 YouTube Video Question Answering System 🎬")
    print("--------------------------------------------")
    
    # Get video URL or ID from user
    video_input = input("Enter YouTube video URL or ID: ").strip()
    
    try:
        video_id = extract_video_id(video_input)
        print(f"✅ Video ID extracted: {video_id}")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return
    
    # Initialize state with video ID
    state = {
        "video_id": video_id,
        "transcript": "",
        "question": "",
        "answer": "",
        "summary": ""
    }
    
    # First request to load the transcript
    print("⏳ Loading video transcript... (this may take a moment)")
    
    # Chat loop
    while True:
        user_input = input("\n💬 Ask a question about the video (or type 'exit' to quit, 'summary' for video summary): ").strip()
        
        if user_input.lower() == 'exit':
            print("👋 Goodbye!")
            break
        
        elif user_input.lower() == 'summary':
            # Use the workflow for summary
            summary_state = {
                "video_id": video_id,
                # No question means it will route to summarize
            }
            
            result = graph.invoke(summary_state)
            print("\n📝 Summary of the video:")
            print(result["summary"])
            
        else:
            # Set the question in the state
            state["question"] = user_input
            
            # Execute the workflow
            try:
                result = graph.invoke(state)
                print("\n🤖 Answer:")
                print(result["answer"])
            except Exception as e:
                print(f"❌ Error: {e}")


if __name__ == "__main__":
    # Load API key
    api_key = load_api_key()
    
    # Start interactive chat
    interactive_chat()
