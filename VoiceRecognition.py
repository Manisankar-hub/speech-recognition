import sys
import subprocess
import site
import importlib

# 1. Auto-install SpeechRecognition & PyAudio directly inside IDLE
try:
    import speech_recognition as sr
except ImportError:
    print("⚠️ 'speech_recognition' module missing in IDLE.")
    print("⏳ Auto-installing SpeechRecognition & PyAudio... Please wait 10 seconds.")
    
    # Run pip using IDLE's active Python executable
    subprocess.check_call([sys.executable, "-m", "pip", "install", "SpeechRecognition", "pyaudio"])
    
    # Refresh IDLE's import path and cache in memory
    importlib.invalidate_caches()
    site_packages = [site.getusersitepackages()] + site.getsitepackages()
    for path in site_packages:
        if path and path not in sys.path:
            sys.path.append(path)
            
    import speech_recognition as sr
    print("✅ SpeechRecognition installed & loaded successfully!\n")

def listen_and_recognize():
    recognizer = sr.Recognizer()

    # Use default computer microphone
    with sr.Microphone() as source:
        print("🎙️ Adjusting for background noise... Please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        
        print("🗣️ Listening... Speak into your microphone now!")
        audio = recognizer.listen(source)

    try:
        print("🔍 Processing speech...")
        text = recognizer.recognize_google(audio)
        print(f"✅ Recognized Text: '{text}'")
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand audio.")
        return None
    except sr.RequestError as e:
        print(f"⚠️ Could not connect to recognition service: {e}")
        return None

if __name__ == "__main__":
    text = listen_and_recognize()


    
