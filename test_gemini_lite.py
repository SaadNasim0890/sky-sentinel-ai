import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

print("--- Testing gemini-2.0-flash-lite ---")
try:
    model = genai.GenerativeModel("gemini-2.0-flash-lite")
    response = model.generate_content("Hi")
    print(f"SUCCESS: Result: {response.text}")
except Exception as e:
    print(f"FAILED: {e}")
