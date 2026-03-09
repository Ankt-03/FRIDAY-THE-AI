# 🤖 FRIDAY AI – Personal Voice Assistant

FRIDAY is a Python-based **voice-controlled AI assistant** inspired by the AI systems from the Iron Man universe.
It can listen to voice commands, respond with speech, perform system tasks, and run through a **Jarvis-style graphical interface with an Arc Reactor HUD**.

This project is designed for learning and experimentation with **AI, voice recognition, automation, and GUI development in Python**.

---

# ✨ Features

### 🎙 Voice Interaction

* Wake word activation (**“Friday”**)
* Speech recognition
* Voice responses using text-to-speech

### 🧠 AI Capabilities

* AI-powered responses using API integration
* Natural language interaction
* Conversational responses

### 🖥 System Controls

* Open websites (YouTube, Google, etc.)
* Retrieve system information
* Execute basic commands

### ⚡ Iron Man Inspired GUI

* Animated **Arc Reactor**
* Radar scanner
* System telemetry (CPU, RAM, Disk, Network)
* Terminal display for system logs

### 📊 System Monitoring

* Live CPU usage
* RAM usage
* Disk usage
* Network data monitoring

---

# 🖼 Interface Preview

The GUI is designed to resemble a **futuristic holographic control panel** similar to the AI interfaces seen in sci-fi films.

Main components include:

* Central **Arc Reactor animation**
* **Radar scanner panel**
* **Voice waveform visualizer**
* **System telemetry display**
* **Command terminal**
* **Control buttons (Start / Sleep / Shutdown)**

---

# 📂 Project Structure

```
FRIDAY-AI
│
├── gui.py          # Main graphical interface
├── friday_v2.py    # Core AI backend logic
├── memory.json     # Local memory storage
├── .env            # API key storage (not uploaded to GitHub)
├── requirements.txt
└── README.md
```

---

# ⚙️ Requirements

Make sure you have the following installed:

* Python **3.9 or newer**
* Git
* Microphone (for voice commands)

---

# 📦 Installation Guide

### 1️⃣ Clone the Repository

```
git clone https://github.com/YOURUSERNAME/FRIDAY-AI.git
```

Enter the project folder:

```
cd FRIDAY-AI
```

---

### 2️⃣ Create a Virtual Environment

```
python -m venv .venv
```

Activate it:

**Windows**

```
.venv\Scripts\activate
```

**Mac/Linux**

```
source .venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Create Environment File

Create a file called:

```
.env
```

Inside it add your API key:

```
OPENROUTER_API_KEY=your_api_key_here
```

This key is used for AI responses.

⚠ **Never upload this file to GitHub.**

---

# ▶ Running FRIDAY

Start the graphical interface:

```
python gui.py
```

The GUI will open.

Press **START** to activate FRIDAY.

Say the wake word:

```
Friday
```

The assistant will begin listening for commands.

---

# 🗣 Example Commands

You can try commands like:

```
Friday
open youtube

Friday
what time is it

Friday
system information

Friday
search for python tutorials
```

---

# 🔒 Security Note

Your `.env` file contains your API key and **must never be uploaded publicly**.

Make sure your `.gitignore` contains:

```
.env
.venv/
__pycache__/
```

---

# 🛠 Built With

* Python
* Tkinter (GUI)
* SpeechRecognition
* PyAudio
* psutil
* requests
* python-dotenv

---

# 🚀 Future Improvements

Possible upgrades for FRIDAY include:

* Real microphone waveform visualization
* App control system
* Smart home integration
* File management commands
* AI memory system
* Advanced voice training
* 3D Arc Reactor visualization

---

# 🤝 Contributing

Contributions are welcome.

If you would like to improve FRIDAY:

1. Fork the repository
2. Create a new branch
3. Make your improvements
4. Submit a pull request

---

# 📜 License

This project is intended for **educational and experimental purposes**.

---

# 👨‍💻 Author

Created as a learning project exploring:

* AI assistants
* Voice recognition
* Python automation
* GUI systems

---

# ⭐ Support

If you found this project interesting or helpful, consider giving it a **star on GitHub**. It helps others discover the project.

---
