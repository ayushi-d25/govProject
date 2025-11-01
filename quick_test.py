import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

# Test with a sample agriculture query
prompt = """You are a helpful agriculture chatbot.
Dataset: Rice in Andhra Pradesh: 1234 ('000 hectares) in 2008-09

User question: How much rice was grown in Andhra Pradesh?

Return only valid JSON:
{
  "answer": "<natural language answer>",
  "confidence": 0.9,
  "source": "Irrigation Dataset"
}
"""

response = model.generate_content(prompt)
print("Gemini Response:")
print(response.text)
