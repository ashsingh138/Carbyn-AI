import whisper
import os


# Add FFmpeg to PATH
os.environ["PATH"] += os.pathsep + r"C:\Users\ashsi\Downloads\ffmpeg-8.1.1-essentials_build\ffmpeg-8.1.1-essentials_build\bin"


class SpeechService:

    def __init__(self):

        self.model = whisper.load_model(
            "base"
        )

    async def transcribe_audio(
        self,
        audio_path: str
    ):

        result = self.model.transcribe(
            audio_path
        )

        return result["text"]


speech_service = SpeechService()