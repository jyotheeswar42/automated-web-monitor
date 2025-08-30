import time
from datetime import datetime
import pyautogui
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

def setup_driver():
    """Initializes and returns a Selenium WebDriver attached to a running Chrome instance."""
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.debugger_address = 'localhost:9222'
    options.add_argument('--window-size=1366,768')
    
    try:
        driver = webdriver.Chrome(options=options)
        print("Successfully connected to the Chrome instance.")
        return driver
    except WebDriverException as e:
        print(f"Error connecting to Chrome. Is it running in debug mode?")
        print("Start Chrome with: chrome.exe --remote-debugging-port=9222")
        print(f"Error details: {e}")
        return None

def capture_and_scroll(driver, duration_seconds, scroll_amount):
    """Takes screenshots at 1-second intervals for a given duration while scrolling."""
    start_time = time.time()
    end_time = start_time + duration_seconds

    while time.time() < end_time:
        pyautogui.moveTo(100, 500)
        pyautogui.scroll(scroll_amount)
        time.sleep(1)
        
        now = datetime.now()
        timestamp = now.strftime("%Y%m%d_%H%M%S")
        screenshot_path = f"capture_{timestamp}.png"
        
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved: {screenshot_path}")

def main():
    """Main execution loop for the web monitoring script."""
    SCROLL_DOWN_AMOUNT = -370
    SCROLL_UP_AMOUNT = 370
    CAPTURE_DURATION_SECONDS = 13
    WAIT_INTERVAL_SECONDS = 300 # 5 minutes

    driver = setup_driver()
    if not driver:
        return

    try:
        while True:
            print(f"\nStarting scroll-down capture for {CAPTURE_DURATION_SECONDS} seconds...")
            capture_and_scroll(driver, CAPTURE_DURATION_SECONDS, SCROLL_DOWN_AMOUNT)

            print(f"Waiting for {WAIT_INTERVAL_SECONDS // 60} minutes...")
            time.sleep(WAIT_INTERVAL_SECONDS)

            print(f"\nStarting scroll-up capture for {CAPTURE_DURATION_SECONDS} seconds...")
            capture_and_scroll(driver, CAPTURE_DURATION_SECONDS, SCROLL_UP_AMOUNT)
            
            print(f"Waiting for {WAIT_INTERVAL_SECONDS // 60} minutes...")
            time.sleep(WAIT_INTERVAL_SECONDS)

    except KeyboardInterrupt:
        print("\nScript terminated by user.")
    finally:
        if driver:
            driver.quit()
            print("Browser driver closed.")

if __name__ == "__main__":
    print("Starting the script in 5 seconds... Please switch to the target window.")
    time.sleep(5)
    main()
