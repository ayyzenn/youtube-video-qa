"""
Question answering agent that uses Gemini AI to answer specific questions
about YouTube video content based on the transcript.
"""
from langchain_google_genai import ChatGoogleGenerativeAI
from utils import load_api_key

GOOGLE_API_KEY = load_api_key()

# Initialize the LLM with appropriate parameters
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0.7, google_api_key=GOOGLE_API_KEY)


def qa_agent(state):
    """
    Answer a question about the video based on its transcript.
    
    Args:
        state (dict): The workflow state containing transcript and question
        
    Returns:
        dict: Updated state with the answer field populated
    """
    transcript = state["transcript"]
    question = state["question"]
    
    # Create a prompt for the LLM that includes context and question
    prompt = f"""You are an assistant helping users understand YouTube videos.
Here is the transcript:

{transcript[:30000]}

Answer this question: {question}
"""
    response = llm.invoke(prompt)
    return {"answer": response.content}
