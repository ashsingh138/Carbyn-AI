import google.generativeai as genai

from PIL import Image

from app.core.config import settings


# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)


class VisionService:

    def __init__(self):

        self.model = genai.GenerativeModel(
            model_name="gemini-3.5-flash"
        )

    async def analyze_image(
        self,
        image_path: str,
        query: str
    ):

        image = Image.open(image_path)

        prompt = f"""
        You are an industrial maintenance AI assistant.

        Analyze the uploaded equipment image carefully.

        User Question:
        {query}

        Provide:
        1. What equipment/component is visible
        2. Any visible issues or abnormalities
        3. Possible causes
        4. Step-by-step troubleshooting guidance
        5. Safety precautions
        """

        response = self.model.generate_content(
            [prompt, image]
        )

        return response.text


vision_service = VisionService()