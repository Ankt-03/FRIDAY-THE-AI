import speech_recognition as sr
import pyttsx3
import webbrowser
import json
import os
import requests
from dotenv import load_dotenv
import threading
import re
import psutil
import platform
import socket

# -------------------- MEMORY --------------------
MEMORY_FILE = "memory.json"

def load_memory():
    default_memory = {
        "long_term_memory": {
            "identity": {},
            "preferences": [],
            "goals": [],
            "facts": [],
            "emotional_profile": {
                "mood_history": [],
                "last_detected_mood": "neutral"
            },
            "current_context": {
                "topic": "",
                "last_intent": ""
            }
        },
        "recent_conversation": []
    }

    if not os.path.exists(MEMORY_FILE):
        return default_memory

    try:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)

        if "long_term_memory" not in data:
            data["long_term_memory"] = default_memory["long_term_memory"]

        for key in default_memory["long_term_memory"]:
            if key not in data["long_term_memory"]:
                data["long_term_memory"][key] = default_memory["long_term_memory"][key]

        if "recent_conversation" not in data:
            data["recent_conversation"] = []

        return data
    except:
        return default_memory


def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


# -------------------- FILE SYSTEM CONTROL --------------------
BASE_DIR = os.getcwd()

def handle_file_command(command):
    cmd = command.lower()

    # CREATE FILE
    if "create" in cmd and "file" in cmd:
        words = command.split()
        if len(words) >= 3:
            filename = words[-1]
        else:
            filename = "new_file.txt"

        if "." not in filename:
            filename += ".txt"

        path = os.path.join(BASE_DIR, filename)
        open(path, "w", encoding="utf-8").close()
        return f"{filename} created."

    # READ FILE
    if "read" in cmd and "file" in cmd:
        words = command.split()
        filename = words[-1]
        path = os.path.join(BASE_DIR, filename)
        if not os.path.exists(path):
            return "File not found."
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        return content if content else "File is empty."

    return None


# -------------------- SYSTEM INFO --------------------
def format_bytes(size):
    return round(size / (1024 ** 3), 2)

def generate_full_system_report():
    disk_root = os.path.abspath(os.sep)

    cpu_name = platform.processor() or platform.uname().processor
    physical = psutil.cpu_count(logical=False)
    logical = psutil.cpu_count(logical=True)
    architecture = platform.architecture()[0]

    memory = psutil.virtual_memory()
    total_ram = format_bytes(memory.total)
    used_ram = format_bytes(memory.used)
    free_ram = format_bytes(memory.available)

    disk = psutil.disk_usage(disk_root)
    total_disk = format_bytes(disk.total)
    used_disk = format_bytes(disk.used)
    free_disk = format_bytes(disk.free)

    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        charging = "Charging" if battery.power_plugged else "Not Charging"
    else:
        percent = "Not Detected"
        charging = "Unknown"

    os_version = platform.platform()
    device_name = socket.gethostname()

    return f"""
SYSTEM REPORT

Processor: {cpu_name}
Cores: {physical} Physical / {logical} Logical
Architecture: {architecture}

RAM:
Total: {total_ram} GB
Used: {used_ram} GB
Free: {free_ram} GB

Storage:
Total: {total_disk} GB
Used: {used_disk} GB
Free: {free_disk} GB

Battery:
Percentage: {percent}
Status: {charging}

Operating System: {os_version}
Device Name: {device_name}
""".strip()


# -------------------- ENV --------------------
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = "openai/gpt-4o-mini"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

PERSONALITY = """
You are FRIDAY. Always respond in JSON.

If conversation:
{
 "response": "text"
}

If opening website:
{
 "action": "open_website",
 "target": "url"
}
"""

recognizer = sr.Recognizer()
tts_lock = threading.Lock()


# -------------------- SPEAK --------------------
def speak(text):
    print("FRIDAY:", text)

    def run():
        with tts_lock:
            try:
                engine = pyttsx3.init(driverName='sapi5')
                voices = engine.getProperty("voices")
                for voice in voices:
                    if "zira" in voice.name.lower():
                        engine.setProperty("voice", voice.id)
                        break
                engine.setProperty("rate", 170)
                engine.say(text)
                engine.runAndWait()
                engine.stop()
            except:
                pass

    threading.Thread(target=run).start()


# -------------------- LISTEN --------------------
def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
        except:
            return ""

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        return ""


# -------------------- AI --------------------
def ask_ai(user_input):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    messages = [
        {"role": "system", "content": PERSONALITY},
        {"role": "user", "content": user_input}
    ]

    data = {"model": MODEL, "messages": messages}

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=data)
        result = response.json()
        reply = result["choices"][0]["message"]["content"]
        reply = re.sub(r"```json|```", "", reply).strip()
        match = re.search(r"\{.*\}", reply, re.DOTALL)
        return match.group(0) if match else '{"response":"Error."}'
    except:
        return '{"response":"System error."}'


# -------------------- ROUTER --------------------
def process_command(command):
    if not command:
        return

    if "shutdown" in command:
        speak("Shutting down. Goodbye.")
        os._exit(0)

    file_reply = handle_file_command(command)
    if file_reply:
        speak(file_reply)
        return

    if "system report" in command:
        speak(generate_full_system_report())
        return

    reply = ask_ai(command)

    try:
        data = json.loads(reply)
    except:
        speak("Internal formatting error.")
        return

    if "action" in data:
        if data["action"] == "open_website":
            webbrowser.open(data["target"])
            speak("Opening website.")
            return

    if "response" in data:
        speak(data["response"])


# -------------------- ACTIVE MODE --------------------
def active_mode():
    speak("I'm listening.")
    while True:
        command = listen()
        if "go to sleep" in command:
            speak("Returning to standby mode.")
            return
        process_command(command)


# -------------------- WAKE --------------------
def wake_listener():
    speak("FRIDAY is online.")
    while True:
        command = listen()
        if "friday" in command:
            speak("Yes?")
            active_mode()


# -------------------- START --------------------

def main():
    wake_listener()

if __name__ == "__main__":
    main()