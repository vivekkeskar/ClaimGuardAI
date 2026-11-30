import os
from langchain_groq import ChatGroq
from backend.config import GROQ_API_KEY

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    ),
    temperature=0,
    max_retries=0,
    timeout=60
)

def generate_response(prompt):
    from backend.services.retry_service import invoke_with_retry
    response = invoke_with_retry(llm, prompt)
    return response.content

if __name__ == "__main__":
    result = generate_response(
        "Explain misinformation in two lines."
    )
    print(result)
