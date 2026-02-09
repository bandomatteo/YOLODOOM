import numpy as np
import win32gui, win32ui, win32con

class WindowCapture:
    # Window width and height
    w = 0
    h = 0
    
    # Window handle
    hwnd = None  
    
    # Cropped coordinates
    cropped_x = 0
    cropped_y = 0
    
    # If in the future we want to click and move the mouse
    offset_x = 0
    offset_y = 0

    def __init__(self, window_name=None):
        if window_name is None:
            self.hwnd = win32gui.GetDesktopWindow()
            print("Capturing the entire desktop")
        else:
            # handle to the window we want to capture
            self.hwnd = win32gui.FindWindow(None, window_name)

            if not self.hwnd:
                raise Exception("Window not found: {}".format(window_name))

        # Get the window size
        window_rect = win32gui.GetWindowRect(self.hwnd)
        self.w = window_rect[2] - window_rect[0]
        self.h = window_rect[3] - window_rect[1]

        # Account for window borders and titlebar and cut them off
        border_pixels = 8
        titlebar_pixels = 30
        self.w = self.w - (border_pixels * 2)
        self.h = self.h - titlebar_pixels - border_pixels
        self.cropped_x = border_pixels
        self.cropped_y = titlebar_pixels

        # Set the cropped coordinates offset so we can translate screenshot images into actual screen positions
        self.offset_x = window_rect[0] + self.cropped_x
        self.offset_y = window_rect[1] + self.cropped_y

    def get_screenshot(self):
        # Handle to the window we want to capture
        wDC = win32gui.GetWindowDC(self.hwnd)
        
        # Create a device context
        dcObj = win32ui.CreateDCFromHandle(wDC) # wrapper around the device context handle
        
        # Create a compatible device context in memory where we will copy the window image
        cDC = dcObj.CreateCompatibleDC()
        
        # Create a bitmap object
        dataBitMap = win32ui.CreateBitmap()
        
        # Create a bitmap compatible with the device context
        dataBitMap.CreateCompatibleBitmap(dcObj, self.w, self.h)
        
        # Select the bitmap object into the compatible device context
        cDC.SelectObject(dataBitMap)
        
        # Copy the window image data into the bitmap
        cDC.BitBlt((0, 0), (self.w, self.h), dcObj, (self.cropped_x, self.cropped_y), win32con.SRCCOPY)

        # Convert the raw data into a format opencv can read
        signedIntsArray = dataBitMap.GetBitmapBits(True)
        img = np.frombuffer(signedIntsArray, dtype=np.uint8)

        img.shape = (self.h, self.w, 4)

        # Free Resources
        dcObj.DeleteDC()
        cDC.DeleteDC()
        win32gui.ReleaseDC(self.hwnd, wDC)
        win32gui.DeleteObject(dataBitMap.GetHandle())

        # Drop the alpha channel, or cv.cvtColor will throw an error
        img = img[..., :3]
        
        # Make image C_CONTIGUOUS to avoid errors
        img = np.ascontiguousarray(img)

        return img

    @staticmethod
    def list_window_names():
        """ Print a list of all the open windows on the system to the console."""
        def winEnumHandler(hwnd, ctx):
            if win32gui.IsWindowVisible(hwnd):
                print(hex(hwnd), win32gui.GetWindowText(hwnd))

        win32gui.EnumWindows(winEnumHandler, None)

    # Translate a pixel position on a screenshot to a position on the  real screen
    # Don't move the window after getting the screenshot, or the position will be wrong
    def get_screen_position(self, pos):
        return (pos[0] + self.offset_x, pos[1] + self.offset_y)
