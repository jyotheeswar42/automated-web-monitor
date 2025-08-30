# **Automated Webpage Monitor**

## **1\. Project Description**

This is a Python-based automation tool designed to systematically monitor and capture visual data from a live webpage over extended periods. The script leverages **Selenium** to interface with a web browser and **PyAutoGUI** to control scrolling behavior, taking periodic screenshots to create a time-lapsed archive of the page's content.

This tool is ideal for tracking changes on dynamic websites, monitoring live data feeds, or archiving content from infinitely scrolling pages.

## **2\. Features**

* **Periodic Capturing:** Automatically takes screenshots at set intervals.  
* **Automated Scrolling:** Simulates user scrolling to capture content beyond the initial viewport.  
* **Headless Operation:** Can run in the background without a visible browser window.  
* **Configurable:** Easily adjust timing intervals, scroll intensity, and other parameters.  
* **Time-stamped Output:** Saves all screenshots with unique, descriptive filenames for easy sorting and review.

## **3\. Setup & Dependencies**

This script requires Python 3 and the following libraries:

pip install selenium pyautogui

You will also need **ChromeDriver** that matches your version of Google Chrome.

## **4\. How to Run**

1. **Start Chrome in Debug Mode:** Before running the script, you must launch an instance of Google Chrome with remote debugging enabled. Close all other Chrome windows and run the following command in your terminal or command prompt:  
   *On Windows:*  
   "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" \--remote-debugging-port=9222

   *On macOS:*  
   /Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome \--remote-debugging-port=9222

2. **Navigate to the Target Page:** In the Chrome window that opens, go to the webpage you want to monitor.  
3. **Run the Python Script:** Execute the script from your terminal:  
   python web\_monitor.py

4. **Terminate:** To stop the script, press Ctrl+C in the terminal. The script will handle a clean shutdown.