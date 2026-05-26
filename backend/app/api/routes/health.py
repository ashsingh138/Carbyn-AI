from fastapi import APIRouter
router = APIRouter()
@router.get("/")
async def health_check():
        return{"status": "ok", "message": "CarbynAI API is healthy and running!"}