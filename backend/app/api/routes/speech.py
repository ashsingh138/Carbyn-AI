from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from app.services.speech_service import (
    speech_service
)

from app.utils.audio_utils import (
    generate_audio_filename,
    validate_audio_file
)

from app.utils.file_utils import (
    ensure_directory_exists,
    cleanup_file
)


router = APIRouter()


UPLOAD_DIR = "temp_audio"

ensure_directory_exists(
    UPLOAD_DIR
)


@router.post("/transcribe")
async def transcribe_audio(
    file: UploadFile = File(...)
):

    file_path = None

    try:

        # Validate audio format
        if not validate_audio_file(
            file.filename
        ):

            raise HTTPException(
                status_code=400,
                detail="Invalid audio format"
            )

        # Generate unique filename
        unique_filename = generate_audio_filename(
            file.filename
        )

        file_path = f"{UPLOAD_DIR}/{unique_filename}"

        # Save uploaded audio
        with open(file_path, "wb") as buffer:

            buffer.write(
                await file.read()
            )

        # Transcribe audio
        print(f"Saved audio file: {file_path}")

        transcription = await speech_service.transcribe_audio(
    file_path
)

        print(f"Transcription: {transcription}")

        return {
            "filename": file.filename,
            "transcription": transcription
        }

    except Exception as e:
        print(f"Speech Error: {str(e)}"),
        raise HTTPException(
            
            status_code=500,
            
            detail=f"Speech transcription failed: {str(e)}"
        )

    finally:

        # Cleanup temporary audio
        cleanup_file(file_path)