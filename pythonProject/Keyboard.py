from pynput.keyboard import Key, Controller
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

"""
def brightness_up():
    for i in range(5):
        keyboard.press(Key.f12)  # Simulate pressing F12 key.
        keyboard.release(Key.f12)
        sleep(0.1)


def brightness_down():
    for i in range(5):
        keyboard.press(Key.f11)  # Simulate pressing F11 key.
        keyboard.release(Key.f11)
        sleep(0.1)
"""
