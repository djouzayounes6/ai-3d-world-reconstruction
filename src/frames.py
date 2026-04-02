"""Sample and rectify video frames for reconstruction."""
import cv2


def sample_video(path, stride=5):
    capture = cv2.VideoCapture(path)
    frames = []
    index = 0
    while True:
        ok, frame = capture.read()
        if not ok:
            break
        if index % stride == 0:
            frames.append((index, frame))
        index += 1
    capture.release()
    return frames
