# YouTube Video Question Answering System

A system that extracts YouTube video transcripts and uses Gemini AI to answer questions about the video content or generate summaries.

## Features

- Extract transcripts from YouTube videos using just the video ID
- Generate summaries of video content
- Answer specific questions about the video content
- Interactive chat interface
- Built with LangGraph for workflow orchestration

## Project Structure

```
YouTube-Video-QA/
├── agents/                     # Agent components
│   ├── answer_question.py      # Question answering agent
│   ├── load_transcript.py      # Transcript loading agent
│   └── summarize_transcript.py # Transcript summarization agent
├── workflow/                   # Workflow definition
│   └── workflow.py             # LangGraph workflow definition
├── venv/                       # Virtual environment (not tracked in git)
├── main.py                     # Main application entry point
├── utils.py                    # Utility functions shared across modules
├── requirements.txt            # Required Python packages
├── .env                        # Environment variables (not tracked in git)
└── README.md                   # This file
```

## Requirements

- Python 3.8+
- Google API Key for Gemini AI
- Required Python packages (specified in `requirements.txt`):
  - langgraph
  - langchain
  - langchain-google-genai
  - google-generativeai
  - youtube-transcript-api
  - python-dotenv

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ayyzenn/youtube-video-qa.git
   cd youtube-video-qa
   ```

2. Set up a virtual environment:
   ```bash
   # Create a virtual environment
   python -m venv venv
   
   # On Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root with your Google API Key:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Usage

Run the main script:

```bash
python main.py
```

This will start an interactive session where you can:

1. Enter a YouTube video URL or ID
2. Ask questions about the video content
3. Request a summary of the video
4. Exit the application

When you're done, you can deactivate the virtual environment:
```bash
deactivate
```

### Example Commands

- To ask a question: Simply type your question and press Enter
- To get a summary: Type `summary` and press Enter
- To exit: Type `exit` and press Enter

## How It Works

The application uses LangGraph to define a workflow with the following steps:

1. **Load Transcript**: Extract the transcript from the YouTube video
2. **Router**: Determine whether to summarize or answer a question
3. **Summarize Transcript**: Generate a summary of the video content
4. **Answer Question**: Generate an answer to a specific question about the video

The system uses a modular design with the following components:

- **main.py**: Entry point and interactive chat interface
- **utils.py**: Shared utility functions like loading API keys
- **workflow/workflow.py**: Defines the workflow graph using LangGraph
- **agents/**: Contains specialized agents for each task
