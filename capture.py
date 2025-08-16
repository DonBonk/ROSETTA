# capture.py
# ----------
# Screen capture module using Pillow's ImageGrab and OpenCV preprocessing
# Docs: https://pillow.readthedocs.io/en/stable/reference/ImageGrab.html (turn0search3)

from PIL import ImageGrab
import cv2
import numpy as np

def capture_region(bbox):
    """
    Capture a screen region and return a grayscale image.
    :param bbox: tuple (left, top, right, bottom)
    """
    frame = np.array(ImageGrab.grab(bbox=bbox))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return gray