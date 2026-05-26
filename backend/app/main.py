from fastapi import FastAPI
from app.api.routes import multimodal
from app.api.routes import health
from app.api.routes import rag
from app.api.routes import vision
from app.core.config import settings
from app.core.logger import logger
from app.api.routes import speech

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)


# Health routes
app.include_router(
    health.router,
    prefix="/health",
    tags=["Health"]
)


# AI assistant routes
app.include_router(
    rag.router,
    prefix="/assistant",
    tags=["Assistant"]
)

# Vision routes
app.include_router(
    vision.router,
    prefix="/vision",
    tags=["Vision"]
)
# Multimodal routes
app.include_router(
    multimodal.router,
    prefix="/multimodal",
    tags=["Multimodal"]
)
# Speech routes
app.include_router(
    speech.router,
    prefix="/speech",
    tags=["Speech"]
)
@app.get("/")
async def root():

    logger.info("Root endpoint accessed")

    return {
        "message": "Welcome to Carbyn AI Assistant"
    }