from fastapi import APIRouter, HTTPException

from app.models.request_models import QueryRequest
from app.models.response_models import QueryResponse

from app.services.llm_service import llm_service


router = APIRouter()


@router.post(
    "/query",
    response_model=QueryResponse
)
async def query_assistant(request: QueryRequest):

    try:
        response = await llm_service.generate_response(
            request.query
        )

        return QueryResponse(response=response)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )