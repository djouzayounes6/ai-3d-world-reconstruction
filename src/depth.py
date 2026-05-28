"""Monocular depth estimation wrapper with a simple baseline."""
import cv2
import numpy as np


def estimate_depth(frame):
    """Return a coarse inverse-depth map; swap in a learned model for production."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (0, 0), 40)
    detail = cv2.absdiff(gray, blurred).astype("float32")
    return 1.0 / (detail + 1.0)
