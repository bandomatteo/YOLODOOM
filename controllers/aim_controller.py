import time
import cv2 as cv
import win32api
import win32con

class AimController:
    """Controls mouse movement and shooting"""

    # Dictionary that maps lowercase letters to virtual-key codes
    VK_CODE = {
        "a": 0x41,
        "b": 0x42,
        "c": 0x43,
        "d": 0x44,
        "e": 0x45,
        "f": 0x46,
        "g": 0x47,
        "h": 0x48,
        "i": 0x49,
        "j": 0x4A,
        "k": 0x4B,
        "l": 0x4C,
        "m": 0x4D,
        "n": 0x4E,
        "o": 0x4F,
        "p": 0x50,
        "q": 0x51,
        "r": 0x52,
        "s": 0x53,
        "t": 0x54,
        "u": 0x55,
        "v": 0x56,
        "w": 0x57,
        "x": 0x58,
        "y": 0x59,
        "z": 0x5A,
    }

    def __init__(self, smoothness=0.3, aim_threshold=10):
        self.smoothness = smoothness
        self.aim_threshold = aim_threshold

    def __shoot(self):
        """ Simulate M1 click to shoot"""
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)

    def move_crosshair_and_shoot(self, target):
        """Move the crosshair towards the target and shoot if within aim threshold"""
        dx = target["dx"]  # delta from the center of the screen to the center or the target
        dy = target["dy"]

        move_x = int(dx * self.smoothness)
        move_y = int(dy * self.smoothness)

        win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, move_x, move_y, 0, 0)
        if abs(dx) < self.aim_threshold:
            self.__shoot()

    @staticmethod
    def send_key(char, down_time=0.05):
        """Sends a key press for the specified character."""
        c = char.lower()
        # print(c)
        if c not in AimController.VK_CODE:
            raise ValueError(f"Character '{char}' not supported.")
        vk = AimController.VK_CODE[c]
        win32api.keybd_event(vk, win32api.MapVirtualKey(vk, 0), 0, 0)  # key down
        time.sleep(down_time)
        win32api.keybd_event(vk, win32api.MapVirtualKey(vk, 0), win32con.KEYEVENTF_KEYUP, 0)  # key up

    @staticmethod
    def set_IDDQD():
        # Sequence to send: 'i', 'd', 'd', 'q', 'd' (IDDQD)
        for ch in "iddqd":
            AimController.send_key(ch)
            time.sleep(0.03)  # small gap between keys (adjust if needed)
