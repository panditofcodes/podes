from groq import AsyncGroq

from app.config.settings import GROQ_API_KEY, GROQ_MODEL


class GroqService:

    def __init__(self):
        if not GROQ_API_KEY:
            raise RuntimeError("GROQ_API_KEY is missing.")

        self.client = AsyncGroq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

    async def generate_response(self, messages):
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.3,
            max_completion_tokens=1000,
        )

        return response.choices[0].message.content.strip()
