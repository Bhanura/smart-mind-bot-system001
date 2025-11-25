import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Load environment variables from .env file
load_dotenv() 

# Now Python knows your key without you typing it in the code
if not os.getenv("GOOGLE_API_KEY"):
    print("Error: GOOGLE_API_KEY not found. Please check your .env file.")
    exit()

# 2. Setup the Model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# 3. Define the main execution function
def run_chat():
    print("--- Sending Request to Gemini ---")
    response = llm.invoke("Explain about notion app in 1 sentence.")
    print("\nResponse:")
    print(response.content)

# 4. The Entry Point
if __name__ == "__main__":
    run_chat()