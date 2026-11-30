import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("Groq API key is missing")

if not TAVILY_API_KEY:
    raise ValueError("Tavily API key is missing")

print("API keys loaded successfully!")
