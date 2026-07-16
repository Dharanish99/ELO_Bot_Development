from fer import FER
import numpy as np
from typing import Tuple


# Mapping from FER's labels to our required labels
LABEL_MAPPING = {
    "neutral": "neutral",
    "happy": "happy",
    "sad": "sad",
    "angry": "angry",
    "surprise": "surprised",
    "fear": "fearful",
    "disgust": "disgusted"
}

VALID_LABELS = ["neutral", "happy", "sad", "angry", "surprised", "fearful", "disgusted"]


class EmotionDetector:
    def __init__(self):
        self.detector = FER(mtcnn=True)

    def detect_emotion(self, frame: np.ndarray) -> Tuple[str, float]:
        # Detect emotions in the frame
        result = self.detector.detect_emotions(frame)
        if not result:
            return "neutral", 0.0

        # Get the emotion with the highest confidence from first face
        emotions = result[0]["emotions"]
        best_label = max(emotions, key=emotions.get)
        confidence = emotions[best_label]

        # Map to our required label set
        mapped_label = LABEL_MAPPING.get(best_label, "neutral")

        return mapped_label, confidence
