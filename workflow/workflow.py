"""
Workflow definition for the YouTube Video Question Answering System.
This module uses LangGraph to define a graph-based workflow that processes
YouTube video transcripts and either summarizes them or answers questions about them.
"""
from langgraph.graph import StateGraph, END
from typing import TypedDict
from agents.summarize_transcript import summarize_agent
from agents.answer_question import qa_agent
from agents.load_transcript import load_transcript

# Define state type
class State(TypedDict):
    """TypedDict representing the state of the workflow."""
    video_id: str
    transcript: str
    question: str
    summary: str
    answer: str

# Initialize the state graph
builder = StateGraph(State)

# Load transcript node
def load_transcript_node(state):
    """
    Node that loads the transcript for a YouTube video.
    
    Args:
        state (dict): Current workflow state with video_id
        
    Returns:
        dict: Updated state with transcript field populated
    """
    # Reuse the transcript if it was already loaded
    if state.get("transcript"):
        return {"transcript": state["transcript"]}
    transcript = load_transcript(state["video_id"])
    return {"transcript": transcript}

# Add nodes to the graph
builder.add_node("load_transcript", load_transcript_node)
builder.add_node("summarize_transcript", summarize_agent)
builder.add_node("answer_question", qa_agent)

# Routing logic
def router(state):
    """
    Route the workflow based on whether a question is provided.
    
    Args:
        state (dict): Current workflow state
        
    Returns:
        str: Name of the next node to execute
    """
    if state.get("question"):
        return "answer_question"
    else:
        return "summarize_transcript"

# Add conditional edges
builder.add_conditional_edges(
    "load_transcript",
    router,
    {
        "summarize_transcript": "summarize_transcript",
        "answer_question": "answer_question",
    }
)

# End edges
builder.add_edge("summarize_transcript", END)
builder.add_edge("answer_question", END)

# Set entry point
builder.set_entry_point("load_transcript")

# Compile the graph
graph = builder.compile()
