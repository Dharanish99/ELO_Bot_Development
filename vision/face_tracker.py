import cv2
import mediapipe as mp
import numpy as np
from typing import Tuple, List, Optional


class FaceTracker:
    def __init__(self):
        self.mp_face_detection = mp.solutions.face_detection
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=0, min_detection_confidence=0.5
        )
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

        # Convert the BGR image to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False
        results = self.face_detection.process(rgb_frame)
        rgb_frame.flags.writeable = True

        if results.detections:
            detection = results.detections[0]
            bbox = detection.location_data.relative_bounding_box
            h, w, _ = frame.shape

            x1 = max(0.0, bbox.xmin)
            y1 = max(0.0, bbox.ymin)
            x2 = min(1.0, bbox.xmin + bbox.width)
            y2 = min(1.0, bbox.ymin + bbox.height)
            face_box = [x1, y1, x2, y2]
            face_center = [
                (x1 + x2) / 2,
                (y1 + y2) / 2
            ]
            return True, face_center, face_box, frame
        else:
            return False, None, None, frame

    def __del__(self):
        self.stop_capture()
