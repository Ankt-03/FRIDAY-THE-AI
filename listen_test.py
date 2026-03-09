import speech_recognition as sr
import pyttsx3

# Initialize recognizer and speaker
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

with sr.Microphone() as source:
    print("Listening...")
    speak("I'm listening")
    
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

try:
    text = recognizer.recognize_google(audio)
    print("You said:", text)
    speak(f"You said {text}")

except sr.UnknownValueError:
    print("Sorry, I did not understand.")
    speak("Sorry, I did not understand.")

except sr.RequestError:
    print("Speech service error.")
    speak("Speech service error.")