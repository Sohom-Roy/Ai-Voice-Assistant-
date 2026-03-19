from utils import speak
from web_control import open_site, close_site
from music_player import play_song, resume_song, close_youtube
import webbrowser
from calculator import calculate_expression,set_calc_mode

def process_command(command):
    command = command.lower()


    # === OPEN WEBSITE ===
    if command.startswith("open default"):
        site = command.replace("open default", "").strip()
        if site:
            url = f"https://www.{site}.com"
            webbrowser.open(url)
            speak(f"Opening {site}")
        else:
            speak("Please tell me which site to open.")
    elif command.startswith("open "):
        site = command.replace("open", "").strip()
        if site:
            url = f"https://www.{site}.com"
            open_site(site, url)
        else:
            speak("Please tell me which site to open.")


    # === CALCULATOR ===
    if command.startswith("calculate"):
        expr = command.replace("calculate", "").strip()
        if expr:
            calculate_expression(expr)
            return True
        else:
            speak("Please tell me what to calculate.")
            return False
    if "change mode to decimal" in command:
        set_calc_mode("decimal")
        return True
    elif "change mode to fraction" in command:
        set_calc_mode("fraction")
        return True
        

    # === CLOSE WEBSITE ===
    elif command.startswith("close "):
        site = command.replace("close", "").strip()
        if site:
            close_site(site)
        else:
            speak("Please tell me which site to close.")

    # === MUSIC PLAYER ===
    elif command.startswith("play"):
        song = command.replace("play", "").strip()
        if song:
            play_song(song)
        else:
            speak("Please tell me the song name.")


    elif "resume" in command or "continue" in command:
        resume_song()

    elif "close youtube" in command:
        close_youtube()

    # === EXIT ===
    elif "exit" in command or "quit" in command:
        speak("Goodbye Sir! Have a great day.")
        # Close all open drivers
        close_site("all")
        exit()

    else:
        speak("I did not understand that command.")
