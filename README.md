# AI Meeting Assistant

A Streamlit application that turns meeting recordings into transcripts and structured summaries using OpenAI Whisper and Llama 3 through Ollama.

## Features

- Upload MP3, WAV, MP4, or M4A meeting recordings.
- Transcribe speech locally with Whisper.
- Generate an executive summary, key decisions, action items, challenges, and next steps with Llama 3.
- Display the transcript and download the summary as a text file.
- Remove the temporary uploaded recording after processing.

## Technology Stack

Python, Streamlit, OpenAI Whisper, Ollama, Llama 3, FFmpeg.

## Requirements

- Python 3.10 or newer.
- FFmpeg installed and available on your system PATH.
- Ollama installed and running locally.
- The Llama 3 model downloaded in Ollama.

## Setup

Clone the repository and open its folder:

```bash
git clone https://github.com/BuradaSuresh3/AI-Meeting-Assistant.git
cd AI-Meeting-Assistant
```

Create and activate a virtual environment (recommended), then install dependencies:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install Python packages:

```bash
pip install -r requirements.txt
```

Install FFmpeg and make sure the `ffmpeg` command works in a new terminal:

```bash
ffmpeg -version
```

Pull the language model and start Ollama:

```bash
ollama pull llama3
```

Run the application from the repository root:

```bash
streamlit run frontend/app.py
```

## Workflow

Meeting recording → Whisper transcription → Llama 3 analysis → structured summary.

## Notes

- The first Whisper run downloads the selected model and may take time.
- Audio transcription and Llama 3 summarization run locally and can require significant memory and processing time.
- For predictable local summaries, the app currently sends at most the first 12,000 transcript characters to Llama 3.
- The app does not currently provide speaker diarization, meeting history, PDF export, or RAG chat.

## Author

Burada Suresh
