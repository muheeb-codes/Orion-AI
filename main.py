import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from gtts import gTTS
import pygame
import os
import json
from dotenv import load_dotenv

load_dotenv()
recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = os.getenv("NEWS_API_KEY")
api_key = os.getenv("OPENROUTER_API_KEY")

def speak_old(text):
    """ Old method using pyttsx3 """
    engine.say(text)
    engine.runAndWait()

def speak(text):
    """ Method to speak the given text using gTTS and pygame """
    try:
        tts = gTTS(text)
        tts.save('temp.mp3') 

        pygame.mixer.init()
        pygame.mixer.music.load('temp.mp3')
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

    except Exception as e:
        print(f"Error in speech synthesis: {e}")
    finally:
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except:
            pass
        
        # Clean up the temporary audio file
        try:
            if os.path.exists("temp.mp3"):
                os.remove("temp.mp3")
        except Exception as e:
            print(f"Warning: Could not remove temp.mp3: {e}")

def aiProcess(command):
    """ Function to process command using OpenRouter AI API """
    try:
        if not api_key:
            return "API key not configured. Please set OPENROUTER_API_KEY in .env file."
        
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            data=json.dumps({
                "model": "deepseek/deepseek-r1-0528-qwen3-8b:free",
                "messages": [{"role": "user", "content": command}]
            }),
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            ai_response = data['choices'][0]['message']['content']
            print(f"AI Response: {ai_response}")  # Debug statement
            return ai_response
        else:
            return "I'm sorry, I couldn't process that request."
    except requests.exceptions.Timeout:
        return "The AI service took too long to respond. Please try again."
    except Exception as e:
        return f"Error: {e}"

def processCommand(c):
    """ Function to process different types of commands """
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
        speak("Opening Google")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
        speak("Opening Facebook")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
        speak("Opening LinkedIn")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music.get(song)
        if link:
            webbrowser.open(link)
            speak(f"Playing {song}")
        else:
            speak("Song not found in library.")
    elif "news" in c.lower():
        if not newsapi:
            speak("News API key not configured. Please set NEWS_API_KEY in .env file.")
            return
        try:
            r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}", timeout=10)
            if r.status_code == 200:
                data = r.json()
                articles = data.get('articles', [])
                if articles:
                    for article in articles[:3]:  # Limit to first 3 articles
                        speak(article['title'])
                else:
                    speak("No news articles found.")
            else:
                speak("Sorry, I couldn't fetch the news.")
        except requests.exceptions.Timeout:
            print("Error fetching news: Request timeout")
            speak("Sorry, the news service took too long to respond.")
        except requests.exceptions.RequestException as e:
            print(f"Error fetching news: {e}")
            speak("Sorry, I couldn't fetch the news.")
    else:
        output = aiProcess(c)
        if output:
            speak(output)
        else:
            speak("Sorry, I couldn't get a response from the AI.")

def listen_for_command():
    """ Function to listen for the command using speech recognition """
    with sr.Microphone() as source:
        print("Listening...")
        try:
            # Adjust recognizer sensitivity to ambient noise and set timeout/phrase_time_limit
            recognizer.adjust_for_ambient_noise(source)  # Adjust for ambient noise
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)  # Adjusted timeout and time limit
            print("Audio captured.")
            word = recognizer.recognize_google(audio)  # Removed 'timeout' here
            return word
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio.")
            speak("Sorry, I couldn't understand that.")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            speak("Sorry, there was an error with the speech recognition service.")
        except Exception as e:
            print(f"Error: {e}")
            speak("Sorry, an error occurred.")
        return None

if __name__ == "__main__":
    # Validate API keys
    if not newsapi:
        print("WARNING: NEWS_API_KEY not set in .env file")
    if not api_key:
        print("WARNING: OPENROUTER_API_KEY not set in .env file")
    
    speak("Tung tung")
    while True:
        print("recognizing...")
        word = listen_for_command()
        if word:
            print(f"Command received: {word}")
            if word.lower() == "suno":
                speak("tung")
                command = listen_for_command()
                if command:
                    print(f"Processing command: {command}")
                    processCommand(command)
