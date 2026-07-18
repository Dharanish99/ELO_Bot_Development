
import sys
import threading
import time
import random
import json

sys.path.insert(0, 'vision')
sys.path.insert(0, 'eyes')

from eye_engine import EyeEngine


def mock_vision_generator(callback):
    """Generate mock vision data and call callback with payload"""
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

        payload = {
            "type": "vision",
            "child_id": "c_001",
            "face_present": face_present,
            "face_center": [round(cx, 2), round(cy, 2)] if face_present else [0.0, 0.0],
            "face_box": [round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2)] if face_present else [0.0, 0.0, 0.0, 0.0],
            "timestamp": time.time()
        }

        callback(payload)

        # Wait for remaining time to hit 200ms interval
        elapsed = time.time() - start_time
        time.sleep(max(0.0, 0.2 - elapsed))


def mock_emotion_generator(callback):
    """Generate mock emotion data and call callback with payload"""
    # Mock mode: cycle through emotions every 3-5 seconds
    emotions = ["happy", "sad", "angry", "surprised", "fearful", "neutral"]
    current_emotion_idx = 0

    while True:
        start_time = time.time()

        # Get current emotion
        current_emotion = emotions[current_emotion_idx]
        confidence = 0.9  # High confidence in mock mode

        payload = {
            "label": current_emotion,
            "confidence": confidence,
            "timestamp": time.time()
        }

        callback(payload)

        # Cycle emotion every 4 seconds
        elapsed = time.time() - start_time
        time.sleep(max(0.0, 4.0 - elapsed))
        current_emotion_idx = (current_emotion_idx + 1) % len(emotions)


def main():
    print("Starting single-process integration test...")
    engine = EyeEngine(use_bus=False)

    # Start mock vision generator in a separate thread
    vision_thread = threading.Thread(
        target=mock_vision_generator,
        args=(engine._handle_vision_message,),
        daemon=True
    )
    vision_thread.start()

    # Start mock emotion generator in a separate thread
    emotion_thread = threading.Thread(
        target=mock_emotion_generator,
        args=(engine._handle_emotion_message,),
        daemon=True
    )
    emotion_thread.start()

    # Run eye engine forever
    engine.run_forever(cycle_demo=False)


if __name__ == '__main__':
    main()

