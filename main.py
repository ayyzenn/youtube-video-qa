"""
Main entry point for the YouTube Video Question Answering System.
This script loads environment variables, initializes the workflow,
and executes the processing pipeline.
"""
import re
from utils import load_api_key
from agents.load_transcript import load_transcript, TranscriptError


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
    # Imported here so a missing API key is reported before the models load
    from workflow.workflow import graph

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
    
    # Load the transcript once, up front
    print("⏳ Loading video transcript... (this may take a moment)")
    try:
        transcript = load_transcript(video_id)
    except TranscriptError as e:
        print(f"❌ Error: {e}")
        return
    print("✅ Transcript loaded")
    
    # Initialize state with video ID and transcript
    state = {
        "video_id": video_id,
        "transcript": transcript,
        "question": "",
        "answer": "",
        "summary": ""
    }
    
    # Chat loop
    while True:
        user_input = input("\n💬 Ask a question about the video (or type 'exit' to quit, 'summary' for video summary): ").strip()
        
        if user_input.lower() == 'exit':
            print("👋 Goodbye!")
            break
        
        elif user_input.lower() == 'summary':
            # No question means it will route to summarize
            summary_state = {**state, "question": ""}
            
            try:
                result = graph.invoke(summary_state)
                print("\n📝 Summary of the video:")
                print(result["summary"])
            except Exception as e:
                print(f"❌ Error: {e}")
            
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
    try:
        load_api_key()
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("Create a .env file with GOOGLE_API_KEY=your_key and try again.")
        raise SystemExit(1)
    
    # Start interactive chat
    try:
        interactive_chat()
    except (KeyboardInterrupt, EOFError):
        print("\n👋 Goodbye!")
