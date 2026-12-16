import os

from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


class LocalLLM:

    def __init__(self):

        self.client = OpenAI(
            base_url=os.getenv("LLM_BASE_URL"),
            api_key=os.getenv("LLM_API_KEY")
        )

        self.model = os.getenv("LLM_MODEL")

    def generate(self, prompt: str) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        return response.choices[0].message.content
