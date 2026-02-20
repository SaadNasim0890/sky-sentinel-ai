import os
import litellm
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

models_to_test = [
    "gemini/gemini-1.5-flash",
    "gemini/gemini-1.5-pro",
    "gemini/gemini-pro"
]

for model in models_to_test:
    print(f"Testing {model}...")
    try:
        response = litellm.completion(
            model=model,
            messages=[{"role": "user", "content": "Hi"}],
            api_key=api_key
        )
        print(f"✅ {model} works!")
        print(response.choices[0].message.content)
        break
    except Exception as e:
        print(f"❌ {model} failed: {e}")
