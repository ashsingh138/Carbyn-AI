import os
import uuid


ALLOWED_IMAGE_TYPES = [
    ".jpg",
    ".jpeg",
    ".png"
]


def generate_unique_filename(
    filename: str
):

    return f"{uuid.uuid4()}_{filename}"


def validate_image_file(
    filename: str
):

    extension = os.path.splitext(
        filename
    )[1].lower()

    return extension in ALLOWED_IMAGE_TYPES