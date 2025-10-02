
import google.generativeai as genai

#  Configure Gemini API key
genai.configure(api_key="Generate and put your API KEY")  # Replace with your real API key

#  Create model instance
gemini_model = genai.GenerativeModel("gemini-2.5-flash")

