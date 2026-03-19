from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils import speak
import time


# Dictionary to store Selenium driver (one browser session)
drivers = {}

def get_driver():
    """Return the existing Chrome driver, or create one if not running."""
    if "main" not in drivers:
        options = webdriver.ChromeOptions()

        # 👉 Update with your actual Chrome profile path from chrome://version
        options.add_argument(r"user-data-dir=C:\Users\Sohom Roy\AppData\Local\Google\Chrome\User Data\Profile 7")
        options.add_argument(r"profile-directory=Profile 7")

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        drivers["main"] = driver
    return drivers["main"]

def open_site(name, url):
    """Open a site in Chrome.
       - First site replaces the initial blank tab
       - Subsequent sites open in new tabs
    """
    driver = get_driver()

    # If the only open tab is still blank → reuse it
    if len(driver.window_handles) == 1 and driver.current_url in ("data:,", "about:blank"):
        speak(f"Opening {name}")
        driver.get(url)

    else:
        # Already have a real site open → create a new tab
        speak(f"Opening {name} in a new tab")
        driver.execute_script(f"window.open('{url}', '_blank');")

    time.sleep(1)



def close_site(name):
    """Close a specific site tab or all sites"""
    if name == "all":
        # Close the full browser session
        if "main" in drivers:
            try:
                speak("Closing all sites")
                drivers["main"].quit()
            except:
                speak("Could not close the browser properly")
            drivers.clear()
    else:
        if "main" in drivers:
            driver = drivers["main"]
            try:
                found = False
                handles = driver.window_handles
                for handle in handles:
                    driver.switch_to.window(handle)
                    title = driver.title.lower()
                    current_url = driver.current_url.lower()

                    # Match by site name in title or URL
                    if name.lower() in title or name.lower() in current_url:
                        speak(f"Closing {name}")
                        driver.close()
                        found = True
                        break

                if not found:
                    speak(f"Could not find {name} tab to close")

                # Switch back to first tab if any remain
                if driver.window_handles:
                    driver.switch_to.window(driver.window_handles[0])
                else:
                    # If no tabs left, clear driver
                    drivers.clear()

            except Exception as e:
                print(f"Error closing {name}: {e}")
        else:
            speak(f"{name} is not open.")
