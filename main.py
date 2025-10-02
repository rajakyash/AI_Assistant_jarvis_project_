import speech_recognition as sr  # .\.venv\Scripts\python.exe main.py before run program
import os
import webbrowser
import pyttsx3
import time
import difflib  # from chatgpt
import musicLibrary
import requests 
import client
from client import gemini_model  # ✅ Import model from client.py

import google.generativeai as genai  # ✅ at the top of your file

# ✅ Configure Gemini once at the start of your program (NOT inside loop)
genai.configure(api_key="AIzaSyCOw7u0xmlCCYEZ9z32Hsxm9os93elj-Vc")
gemini_model = genai.GenerativeModel("gemini-2.5-flash")

# free AI api key :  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

# Your news API key is: 4150d662ca804eb086f42d7f245ac4d2
# free newsAPI {thenews.com} password = r7KW9VZiHwyTaY-
# free newsAPI {thenews.com} API KEy = TrAtvRn46Ms4pWseXJjOYfJqPPEocF8SB9tXDwo7
  
recognizer = sr.Recognizer()

oldnewsapi = "4150d662ca804eb086f42d7f245ac4d2"

newsapi= "TrAtvRn46Ms4pWseXJjOYfJqPPEocF8SB9tXDwo7"

#engine = pyttsx3.init('sapi5')

def speak(text):
    engine = pyttsx3.init('sapi5')

    print(f"SPEAKING: {text}")
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    print(c)
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://whatsapp.com")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link=musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        
        
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        data = r.json()
        if r.status_code == 200:
           
            print("Raw API Response:", data)  # ✅ Debug to check if articles exist

            articles = data.get("articles", [])
            print(f"Total articles found: {len(articles)}")

            if not articles:
                speak("No news found right now.")
            else:
                for article in articles:
                    headline = article.get("title", "No title available")
                    print("Headline:", headline)
                    speak(headline)
        else:
            print("Failed to fetch news, response:", r.text)
            speak("Sorry, I couldn't fetch the news right now.")
    

    elif "ask ai" in c.lower():
        speak("AI mode activated. Ask me anything. Say 'exit' to leave AI mode.")
        print("\n🤖 --- AI Chat Mode Activated ---\n")

    while True:
        # Listen for user's question
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening for AI question...")
            audio = r.listen(source)

        try:
            user_input = r.recognize_google(audio).lower()
            print(f"You: {user_input}")

            if user_input in ["exit", "quit", "stop"]:
                speak("Exiting AI mode. Back to Jarvis.")
                print("\n🤖 --- Exiting AI Chat Mode ---\n")
                break  # Exit the loop, go back to Jarvis

            # ✅ Generate AI response
            response = gemini_model.generate_content(user_input)
            reply = response.text.strip() if response.text else "I couldn't generate a reply."

            print(f"AI: {reply}\n")
            speak(reply)

        except sr.UnknownValueError:
            speak("Sorry, I couldn't understand. Please say again.")
        except Exception as e:
            print("AI request failed:", e)
            speak("Sorry, I could not connect to Gemini right now.")



if __name__ =="__main__":
    speak("Hey sir, how may I help you?")
    
    # Listen for the wake word "jarvis"
    while True:
    
        r = sr.Recognizer()
        # recognize speech using Sphinx ,google (better)
        
        print("Recognizing......")
        try:
            with sr.Microphone() as source:
                print("Listenning....Say Jarvis...")
                audio = r.listen(source,timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)
            print(f"Recognized: {word}")
            

            if(word.lower()=="jarvis"):
        
                time.sleep(0.3)
                speak("yes sir")
                time.sleep(0.5)
               
                # listen for word


                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)

                    command = r.recognize_google(audio)
                    

                    processCommand(command)

                
        
        except Exception as e:
            print(" Error; {0}".format(e))

    