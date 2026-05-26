from app.services.llm_service import (
    llm_service
)

from app.services.vision_service import (
    vision_service
)

from app.services.multimodal_service import (
    multimodal_service
)

from app.services.speech_service import (
    speech_service
)


def get_llm_service():

    return llm_service


def get_vision_service():

    return vision_service


def get_multimodal_service():

    return multimodal_service


def get_speech_service():

    return speech_service