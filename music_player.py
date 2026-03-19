
import time
from selenium.webdriver.common.by import By
from utils import speak
from web_control import get_driver  # use the same driver session

def play_song(song_name):
    """Search and play a song on YouTube in a new tab"""
    driver = get_driver()

    # Open YouTube search in new tab
    speak(f"Playing {song_name} on YouTube")
    driver.execute_script(f"window.open('https://www.youtube.com/results?search_query={song_name}');")

    # Switch to the new tab
    driver.switch_to.window(driver.window_handles[-1])
    time.sleep(2)

    # Click the first video
    first_video = driver.find_element(By.ID, "video-title")
    first_video.click()


def resume_song():
    """Resume the YouTube video"""
    driver = get_driver()
    body = driver.switch_to.active_element
    body.send_keys("k")
    speak("Video resumed")

def close_youtube():
    """Close the active YouTube tab only"""
    driver = get_driver()
    if "youtube.com" in driver.current_url:
        speak("Closing YouTube")
        driver.close()
        driver.switch_to.window(driver.window_handles[-1])
    else:
        speak("YouTube is not open in the active tab.")
