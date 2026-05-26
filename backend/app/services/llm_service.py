import google.generativeai as genai

from app.core.config import settings
from app.core.prompts import TECHNICIAN_ASSISTANT_PROMPT

from app.services.retrieval_service import retrieval_service


genai.configure(api_key=settings.GEMINI_API_KEY)


class LLMService:

    def __init__(self):

        self.model = genai.GenerativeModel(
            model_name="gemini-3.5-flash"
        )

    async def generate_response(
        self,
        query: str
    ):

        retrieved_result = retrieval_service.retrieve_context(
            query
        )
        retrieved_context=retrieved_result["context"]
        citations=retrieved_result["citations"]

        final_prompt = f"""
        {TECHNICIAN_ASSISTANT_PROMPT}

        Retrieved Manual Context:
        {retrieved_context}

        Technician Query:
        {query}

        IMPORTANT:
        Use the retrieved manual information while answering.
        """

        response = self.model.generate_content(
            final_prompt
        )

        final_response = response.text

        if citations:

           final_response += "\n\n---\n"
           final_response += "### Sources\n"

        for citation in citations:

          final_response += f"- {citation}\n"

        return final_response

llm_service = LLMService()