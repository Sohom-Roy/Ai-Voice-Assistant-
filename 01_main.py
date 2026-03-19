import speech_recognition as sr
import time
from cmd_processor import process_command
from utils import speak

recognizer = sr.Recognizer()

if __name__ == "__main__":
    speak(".....Jarvis initialising...")
    i = 1

    while True:
        try:
            with sr.Microphone() as source:
                print("Say 'jarvis' to wake me up...")
                audio = recognizer.listen(source)
                command = recognizer.recognize_google(audio).lower()
                print("Recognizing..." + command)
                if "jarvis" in command:
                    if i == 1:
                        time.sleep(1)
                        speak("Hello Sir, How can I assist you today?")
                        i += 1
                    else:
                        time.sleep(1.5)
                        speak("Yes Sir? I am listening...")
                    
                    print("Listening...")
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio).lower()
                    print("Recognizing..." + command)
                    process_command(command)

                elif any(word in command for word in ["exit", "shutdown", "shut down", "quit","jarvis exit", "jarvis quit", "jarvis shutdown", "jarvis shut down"]):
                    speak("Goodbye Sir! Have a great day.")
                    exit()
    




        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
