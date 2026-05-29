# embeddings/gemini_embedding.py

import os
from dotenv import load_dotenv
from google import genai
from config.constants import GEMINI_EMBEDDING_MODEL

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def embed_text(text: str):
    response = client.models.embed_content(
        model=GEMINI_EMBEDDING_MODEL,
        contents=text
    )
    return response.embeddings[0].values