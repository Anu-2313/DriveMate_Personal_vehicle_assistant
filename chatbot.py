import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyBTC7XTscgoYdClcsWf56CAq6G6k1AyD3o")

# Configure the API
genai.configure(api_key=GEMINI_API_KEY)

# List available models
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name, m.supported_generation_methods)

MODEL_NAME = "gemini-2.5-flash"

def create_chatbot():
    return None

def get_response(chain, user_input):
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(user_input)
    return response.text
    
        

