import os
import uuid


ALLOWED_AUDIO_TYPES = [
    ".mp3",
    ".wav",
    ".m4a"
]


def generate_audio_filename(
    filename: str
):

    return f"{uuid.uuid4()}_{filename}"


def validate_audio_file(
    filename: str
):

    extension = os.path.splitext(
        filename
    )[1].lower()

    return extension in ALLOWED_AUDIO_TYPES