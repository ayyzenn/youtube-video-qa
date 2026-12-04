# YouTube Video Question Answering System

Paste a YouTube link, then ask questions about the video or get a short summary. The app reads the video's transcript and uses Gemini to answer. The steps are run with LangGraph.

I wrote about how it works here: https://ayyzenn.github.io/posts/agent/

## What You Need

- Python 3.11 or newer
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
- A YouTube video that has captions (videos without captions have no transcript to read)

## Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/ayyzenn/youtube-video-qa.git
   cd youtube-video-qa
   ```

2. Create and turn on a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project folder with your API key:
   ```bash
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

## Usage

Start the app:

```bash
python main.py
```

Paste a YouTube URL or video ID. The app loads the transcript, then you can type:

- any question, to get an answer from the video
- `summary`, to get a summary of the video
- `exit`, to quit

When you are done, turn off the virtual environment:

```bash
deactivate
```

## Project Structure

```
youtube-video-qa/
├── agents/
│   ├── answer_question.py      # Answers questions with Gemini
│   ├── load_transcript.py      # Gets the transcript from YouTube
│   └── summarize_transcript.py # Summarizes the transcript with Gemini
├── workflow/
│   └── workflow.py             # LangGraph workflow
├── main.py                     # Starts the chat
├── utils.py                    # Loads the API key
└── requirements.txt            # Python packages
```

## How It Works

1. **Load Transcript**: get the transcript of the YouTube video
2. **Router**: if you asked a question, answer it; otherwise make a summary
3. **Summarize Transcript**: Gemini writes a summary of the video
4. **Answer Question**: Gemini answers your question using the transcript

## Packages Used

- `langgraph` runs the workflow
- `langchain-google-genai` connects to Gemini
- `youtube-transcript-api` gets the video transcript
- `python-dotenv` loads the API key from `.env`
