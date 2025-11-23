import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Test different model names
models_to_test = [
    "gemini-1.5-flash-latest",
    "gemini-1.5-pro-latest", 
    "gemini-1.5-flash",
    "gemini-pro",
    "models/gemini-1.5-flash",
]

for model_name in models_to_test:
    try:
        print(f"Testing: {model_name}...")
        llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        response = llm.invoke("Say 'Hello'")
        print(f"✅ SUCCESS: {model_name} works!")
        print(f"   Response: {response.content}\n")
        break
    except Exception as e:
        print(f"❌ FAILED: {model_name}")
        print(f"   Error: {str(e)[:100]}\n")



