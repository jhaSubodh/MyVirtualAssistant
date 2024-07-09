import os
import pyautogui
import psutil

# Dictionary to store opened application names and their corresponding PIDs
opened_applications = {}

def open_application(app_name):
    """
    Opens an application by its name.
    :param app_name: Name of the application to open.
    :return: True if the application was opened successfully, False otherwise.
    """
    normalized_app_name = app_name.lower()
    pyautogui.press("winleft")
    pyautogui.typewrite(normalized_app_name)
    pyautogui.sleep(2)
    pyautogui.press("enter")
    # Wait for the application to start and get its PID
    pyautogui.sleep(5)
    app_pid = get_application_pid(normalized_app_name)
    if app_pid:
        # Store the PID in the dictionary using the normalized name
        opened_applications[normalized_app_name] = app_pid
        return True
    else:
        return False

def get_application_pid(app_name):
    """
    Retrieves the PID of an application by its name.
    :param app_name: Name of the application.
    :return: PID of the application, or None if not found.
    """
    # Create a set of all running application names in lowercase
    running_apps = {p.info['name'].lower() for p in psutil.process_iter(['name'])}
    # Check if the application is running and return its PID
    if app_name in running_apps:
        for process in psutil.process_iter(['pid', 'name']):
            if process.info['name'].lower() == app_name:
                return process.info['pid']
    return None

def close_application(app_name):
    """
    Closes an application by its name.
    :param app_name: Name of the application to close.
    :return: True if the application was closed successfully, False otherwise.
    """
    normalized_app_name = app_name.lower()
    # Check if the application is open
    if normalized_app_name in opened_applications:
        # Get the PID from the dictionary
        pid = opened_applications[normalized_app_name]
        # Use the appropriate command based on the operating system
        if os.name == 'nt':  # Windows
            os.system(f"taskkill /F /PID {pid}")
        elif os.name == 'posix':  # Linux or macOS
            os.system(f"kill -9 {pid}")
        # Remove the application entry from the dictionary
        del opened_applications[normalized_app_name]
        return True
    else:
        print(f"{app_name} is not open or could not be found.")
        return False
