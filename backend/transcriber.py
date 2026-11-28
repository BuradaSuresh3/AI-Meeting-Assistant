import shutil

import whisper


if shutil.which("ffmpeg") is None:
    raise RuntimeError(
        "FFmpeg was not found. Install FFmpeg and add its bin folder to your system PATH."
    )

_model = None


def transcribe_audio(file_path):
    """Transcribe an audio or video file using the Whisper base model."""
    global _model

    if _model is None:
        _model = whisper.load_model("base")

    result = _model.transcribe(file_path, fp16=False)
    return result.get("text", "").strip()
