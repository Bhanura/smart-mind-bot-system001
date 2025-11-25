import os
import google.generativeai as genai
from dotenv import load_dotenv

# 1. Load your API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("Error: API Key not found in .env")
else:
    genai.configure(api_key=api_key)

    print("--- Listing Available Models ---")
    try:
        # 2. Ask Google what models are available
        for m in genai.list_models():
            # Only show models that can generate chat/text
            if 'generateContent' in m.supported_generation_methods:
                print(f"Model Name: {m.name}")
    except Exception as e:
        print(f"Error connecting: {e}")