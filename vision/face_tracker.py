
import cv2
import numpy as np
from typing import Tuple, List, Optional
import os


class FaceTracker:
    def __init__(self):
        # Try using OpenCV's Haar cascade for face detection (no mediapipe dependency)
        # Load the pre-trained Haar cascade from local file
        cascade_path = os.path.join(os.path.dirname(__file__), "haarcascade_frontalface_default.xml")
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        self.cap = None

    def start_capture(self):
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam")

    def stop_capture(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None

    def get_frame_data(self) -> Tuple[bool, Optional[List[float]], Optional[List[float]], Optional[np.ndarray]]:
        if self.cap is None or not self.cap.isOpened():
            return False, None, None, None

        ret, frame = self.cap.read()
        if not ret:
            return False, None, None, None

        # Convert to grayscale for Haar cascade
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        if len(faces) > 0:
            # Take the first face
            x, y, w, h = faces[0]
            h_frame, w_frame, _ = frame.shape

            # Convert to normalized coordinates (0-1)
            x1 = x / w_frame
            y1 = y / h_frame
            x2 = (x + w) / w_frame
            y2 = (y + h) / h_frame

            face_box = [x1, y1, x2, y2]
            face_center = [(x1 + x2) / 2, (y1 + y2) / 2]

            return True, face_center, face_box, frame
        else:
            return False, None, None, frame

    def __del__(self):
        self.stop_capture()
