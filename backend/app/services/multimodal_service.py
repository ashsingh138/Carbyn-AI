import google.generativeai as genai

from PIL import Image

from app.core.config import settings
from app.core.prompts import TECHNICIAN_ASSISTANT_PROMPT

from app.services.retrieval_service import retrieval_service


# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)


class MultimodalService:

    def __init__(self):

        self.model = genai.GenerativeModel(
            model_name="gemini-3.5-flash"
        )

    async def analyze_equipment(
        self,
        image_path: str,
        query: str
    ):

        # Load image
        image = Image.open(image_path)

        # Retrieve manual context
        retrieval_result = retrieval_service.retrieve_context(
    query
)

        retrieved_context = retrieval_result[
    "context"
]

        citations = retrieval_result[
    "citations"
]

        final_prompt = f"""
        {TECHNICIAN_ASSISTANT_PROMPT}

        You are analyzing industrial equipment.

        Retrieved Manual Context:
        {retrieved_context}

        Technician Question:
        {query}

        IMPORTANT:
        - Analyze the uploaded image carefully
        - Use retrieved manual information
        - Provide grounded troubleshooting
        - Mention visible abnormalities
        - Give step-by-step repair guidance
        - Prioritize technician safety
        """

        response = self.model.generate_content(
            [final_prompt, image]
        )

        final_response = response.text

# Add citations
        if citations:

           final_response += "\n\n---\n"
           final_response += "### Sources\n"

        for citation in citations:

          final_response += f"- {citation}\n"

        return final_response


multimodal_service = MultimodalService()