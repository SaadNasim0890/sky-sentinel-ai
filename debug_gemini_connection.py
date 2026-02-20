import os
import google.generativeai as genai
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

print("--- Testing Standalone LangChain Google GenAI ---")
try:
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key=api_key,
    )
    res = llm.invoke("Say 'Connection Successful'")
    print(f"Result: {res.content}")
except Exception as e:
    print(f"Error: {e}")

print("\n--- Testing LiteLLM with OpenAI Proxy for Gemini ---")
import litellm
try:
    # Google AI Studio OpenAI-compatible endpoint
    response = litellm.completion(
        model="openai/gemini-1.5-flash",
        messages=[{"role": "user", "content": "Say 'Proxy Successful'"}],
        api_key=api_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )
    print(f"Result: {response.choices[0].message.content}")
except Exception as e:
    print(f"Error: {e}")
