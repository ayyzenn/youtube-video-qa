"""
Transcript summarization agent that uses Gemini AI to create concise summaries
of YouTube video transcripts.
"""
from langchain_google_genai import ChatGoogleGenerativeAI
from utils import load_api_key

GOOGLE_API_KEY = load_api_key()

# Initialize the LLM with appropriate parameters
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0.7, google_api_key=GOOGLE_API_KEY)

def summarize_agent(state):
    """
    Generate a summary of the video transcript.
    
    Args:
        state (dict): The workflow state containing the transcript
        
    Returns:
        dict: Updated state with the summary field populated
    """
    transcript = state["transcript"]
    # Limit transcript to 30K characters to avoid token limits
    prompt = f"Summarize this YouTube transcript:\n\n{transcript[:30000]}"
    response = llm.invoke(prompt)
    return {"summary": response.content}
