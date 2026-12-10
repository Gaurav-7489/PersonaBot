import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    groq_api_key = os.getenv("GROQ_API_KEY")
    groq_model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

settings = Settings()
