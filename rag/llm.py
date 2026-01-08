import os
import ssl
from dotenv import load_dotenv
from google import genai

# DEV ONLY (keep if SSL is an issue)
ssl._create_default_https_context = ssl._create_unverified_context

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL_NAME = "gemini-3-flash-preview"  

def generate_answer(prompt: str) -> str:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text
