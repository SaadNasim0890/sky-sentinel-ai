import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

print("--- Testing Direct Google GenAI Generation (No Emojis) ---")
# Using the exact names found in the successful list_models call
models_to_try = [
    "gemini-1.5-flash",
    "gemini-pro",
    "gemini-flash-latest",
    "gemini-pro-latest",
    "gemini-1.5-pro"
]

for m_name in models_to_try:
    print(f"Testing {m_name}...")
    try:
        model = genai.GenerativeModel(m_name)
        response = model.generate_content("Say 'Direct Access Successful'")
        print(f"SUCCESS: {m_name} works!")
        print(f"Response: {response.text}")
        break
    except Exception as e:
        print(f"FAILED: {m_name} failed: {e}")
