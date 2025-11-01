import google.generativeai as genai
import os

# Configure API key from environment variable
api_key = os.environ.get('GEMINI_API_KEY')
if not api_key:
    print("Error: GEMINI_API_KEY environment variable not set")
    print("Please set it with: $env:GEMINI_API_KEY='your-api-key'")
    exit(1)

genai.configure(api_key="AIzaSyAdNs81UKME_G0Moe4u9A_InEL5q2p8R7k")

# Use a valid model name from the available models
model = genai.GenerativeModel('gemini-2.5-flash')

# Generate content
response = model.generate_content("Hello! Please respond with a short greeting.")

print(response.text)
