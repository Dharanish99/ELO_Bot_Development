import argparse
import json
import time
import random
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))  # Add parent directory to path to import bus
from face_tracker import FaceTracker
from bus import BusClient

# Hardcoded valid labels for mock mode (no import needed)
VALID_LABELS = ["neutral", "happy", "sad", "angry", "surprised", "fearful", "disgusted"]


def run_mock_mode(bus_client):
    # Initialize mock face data with small random walk
    face_present = True
    cx, cy = 0.5, 0.5
    x1, y1, x2, y2 = 0.4, 0.3, 0.6, 0.7

    while True:
        start_time = time.time()

        # Random small changes for natural-looking movement
        cx += random.uniform(-0.01, 0.01)
        cy += random.uniform(-0.01, 0.01)
        cx = max(0.0, min(1.0, cx))
        cy = max(0.0, min(1.0, cy))

        x1 += random.uniform(-0.005, 0.005)
        y1 += random.uniform(-0.005, 0.005)
        x2 += random.uniform(-0.005, 0.005)
        y2 += random.uniform(-0.005, 0.005)
        x1 = max(0.0, min(x2 - 0.1, x1))
        y1 = max(0.0, min(y2 - 0.1, y1))
        x2 = max(x1 + 0.1, min(1.0, x2))
        y2 = max(y1 + 0.1, min(1.0, y2))

        # Occasionally toggle face presence
        if random.random() < 0.01:
            face_present = not face_present

        # Random emotion from valid labels for mock
        emotion = random.choice(VALID_LABELS)
        confidence = round(random.uniform(0.0, 1.0), 2)

        payload = {
            "type": "vision",
            "child_id": "c_001",
            "face_present": face_present,
            "face_center": [round(cx, 2), round(cy, 2)] if face_present else [0.0, 0.0],
            "face_box": [round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2)] if face_present else [0.0, 0.0, 0.0, 0.0],
            "detected_emotion": emotion,
            "confidence": confidence,
            "timestamp": time.time()
        }

        print(json.dumps(payload))
        if bus_client is not None:
            bus_client.publish("vision", payload)

        # Wait for remaining time to hit 200ms interval
        elapsed = time.time() - start_time
        time.sleep(max(0.0, 0.2 - elapsed))


def run_real_mode(bus_client):
    tracker = FaceTracker()
    emotion_detector = None
    last_emotion_time = 0.0
    current_emotion = "neutral"
    current_confidence = 0.0

    try:
        from emotion_detector import EmotionDetector
        emotion_detector = EmotionDetector()
    except ImportError:
        print("Warning: Could not import emotion detector, using dummy emotions")

    try:
        tracker.start_capture()
        while True:
            start_time = time.time()

            face_present, face_center, face_box, frame = tracker.get_frame_data()

            # Update emotion every 500ms (2Hz) if emotion detector is available
            if emotion_detector is not None and time.time() - last_emotion_time >= 0.5 and frame is not None:
                current_emotion, current_confidence = emotion_detector.detect_emotion(frame)
                last_emotion_time = time.time()

            payload = {
                "type": "vision",
                "child_id": "c_001",
                "face_present": face_present,
                "face_center": [round(x, 2) for x in face_center] if face_present else [0.0, 0.0],
                "face_box": [round(x, 2) for x in face_box] if face_present else [0.0, 0.0, 0.0, 0.0],
                "detected_emotion": current_emotion,
                "confidence": round(current_confidence, 2),
                "timestamp": time.time()
            }

            print(json.dumps(payload))
            if bus_client is not None:
                bus_client.publish("vision", payload)

            elapsed = time.time() - start_time
            time.sleep(max(0.0, 0.2 - elapsed))
    finally:
        tracker.stop_capture()


def main():
    parser = argparse.ArgumentParser(description="Robot Vision System")
    parser.add_argument("--mock", action="store_true", help="Run in mock mode without camera")
    parser.add_argument("--no-bus", action="store_true", help="Disable bus connection (standalone mode)")
    args = parser.parse_args()

    bus_client = None
    if not args.no_bus:
        bus_client = BusClient()
    
    if args.mock:
        run_mock_mode(bus_client)
    else:
        run_real_mode(bus_client)


if __name__ == "__main__":
    main()
