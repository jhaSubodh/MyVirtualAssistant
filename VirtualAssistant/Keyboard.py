from pynput.keyboard import Key, Controller
import screen_brightness_control as sbc
from time import sleep

keyboard = Controller()

def volume_up():
    for i in range(5):
        keyboard.press(Key.media_volume_up)  # Simulate pressing key.
        keyboard.release(Key.media_volume_up)
        sleep(0.1)

def volume_down():
    for i in range(5):
        keyboard.press(Key.media_volume_down)  # Simulate pressing key.
        keyboard.release(Key.media_volume_down)
        sleep(0.1)

def mute_volume():
    for i in range(5):
        keyboard.press(Key.media_volume_mute)  # Simulate pressing key.
        keyboard.release(Key.media_volume_mute)
        sleep(0.1)

def unmute_volume():
    for i in range(5):
        keyboard.press(Key.media_volume_mute)  # Simulate pressing key.
        keyboard.release(Key.media_volume_mute)
        sleep(0.1)

def brightness_increase():
    current_brightness = sbc.get_brightness()
    if current_brightness:  # Check if the list is not empty
        current_brightness = current_brightness[0]  # Select the first value from the list
        new_brightness = min(100, current_brightness + 10)  # Increase brightness by 10, up to a maximum of 100
        sbc.set_brightness(new_brightness)
        sleep(0.1)

def brightness_decrease():
    current_brightness = sbc.get_brightness()
    if current_brightness:  # Check if the list is not empty
        current_brightness = current_brightness[0]  # Select the first value from the list
        new_brightness = max(0, current_brightness - 10)  # Decrease brightness by 10, down to a minimum of 0
        sbc.set_brightness(new_brightness)
        sleep(0.1)