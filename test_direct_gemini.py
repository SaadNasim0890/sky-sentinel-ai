import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

print("--- Testing Direct Google GenAI Generation ---")
models_to_try = ["gemini-1.5-flash", "gemini-pro", "models/gemini-1.5-flash"]

for m_name in models_to_try:
    print(f"Testing {m_name}...")
    try:
        model = genai.GenerativeModel(m_name)
        response = model.generate_content("Say 'Direct Access Successful'")
        print(f"✅ {m_name} works!")
        print(f"Response: {response.text}")
        break
    except Exception as e:
        print(f"❌ {m_name} failed: {e}")
