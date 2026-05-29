# llm/gemini_llm.py

import os
from dotenv import load_dotenv
from google import genai
from config.constants import GEMINI_FLASH_MODEL

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def ask_llm(context: str, question: str):

    prompt = f"""
    Use the context below to answer the question.

    Context:
    {context}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model=GEMINI_FLASH_MODEL,
        contents=prompt
    )

    return response.text