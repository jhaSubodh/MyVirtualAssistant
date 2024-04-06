import pyautogui

def open_app(query):
    query = query.lower().replace("assistant", "").replace("open", "").strip()
    pyautogui.press("super")
    pyautogui.typewrite(query)
    pyautogui.sleep(2)
    pyautogui.press("enter")


"""

import os
import pyautogui
import psutil

def open_app(query):
    # Extract the application name from the query
    app_name = query.lower().replace("assistant", "").replace("open", "").strip()

    # Send the command to open the application
    pyautogui.press("super")
    pyautogui.typewrite(app_name)
    pyautogui.sleep(2)
    pyautogui.press("enter")

    # Get the process ID (PID) of the opened application
    pid = get_app_pid(app_name)

    return pid

def get_app_pid(app_name):
    # Iterate through all running processes
    for process in psutil.process_iter(['pid', 'name']):
        # Check if the process name matches the app name
        if process.info['name'].lower() == app_name.lower():
            return process.info['pid']
    return None

def close_app(pid):
    if pid:
        # Terminate the process with the given PID
        os.system(f"taskkill /F /PID {pid}")
        print("Application closed.")
    else:
        print("Application not found.")

# Example usage:
app_name = "chrome"  # Example application name
app_pid = open_app(app_name)
# Perform some actions...
# Close the application after performing actions
close_app(app_pid)

"""
