import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load .env file
load_dotenv()

def get_llm():
    api_key = os.getenv("OPENROUTER_API_KEY")
    
    # make sure key is loaded
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY not found in .env file!")
    
    print(f"API Key loaded: {api_key[:10]}...")  # prints first 10 chars only
    
    return ChatOpenAI(
        model="arcee-ai/trinity-large-preview:free",
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
    )