from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from app.services.multimodal_service import (
    multimodal_service
)

from app.utils.image_utils import (
    generate_unique_filename,
    validate_image_file
)

from app.utils.file_utils import (
    ensure_directory_exists,
    cleanup_file
)


router = APIRouter()


UPLOAD_DIR = "temp_uploads"

ensure_directory_exists(
    UPLOAD_DIR
)


@router.post("/analyze-equipment")
async def analyze_equipment(
    file: UploadFile = File(...),
    query: str = Form(...)
):

    file_path = None

    try:

        # Validate image format
        if not validate_image_file(
            file.filename
        ):

            raise HTTPException(
                status_code=400,
                detail="Invalid image format"
            )

        # Generate unique filename
        unique_filename = generate_unique_filename(
            file.filename
        )

        file_path = f"{UPLOAD_DIR}/{unique_filename}"

        # Save uploaded image
        with open(file_path, "wb") as buffer:

            buffer.write(
                await file.read()
            )

        # Multimodal analysis
        response = await multimodal_service.analyze_equipment(
            image_path=file_path,
            query=query
        )

        return {
            "filename": file.filename,
            "analysis": response
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Multimodal analysis failed: {str(e)}"
        )

    finally:

        # Cleanup temporary image
        cleanup_file(file_path)