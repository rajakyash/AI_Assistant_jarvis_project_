
import google.generativeai as genai

#  Configure Gemini API key
genai.configure(api_key="AIzaSyCOw7u0xmlCCYEZ9z32Hsxm9os93elj-Vc")  # Replace with your real API key

#  Create model instance
gemini_model = genai.GenerativeModel("gemini-2.5-flash")
