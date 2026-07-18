
import argparse
import json
import time
import random
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))  # Add parent directory to path to import bus
from bus import BusClient

# Hardcoded valid labels
VALID_LABELS = ["neutral", "happy", "sad", "angry", "surprised", "fearful", "disgusted"]


def run_mock_mode(bus_client):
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

        print(json.dumps(payload))
        if bus_client is not None:
            bus_client.publish("emotion", payload)

        # Cycle emotion every 4 seconds
        elapsed = time.time() - start_time
        time.sleep(max(0.0, 4.0 - elapsed))
        current_emotion_idx = (current_emotion_idx + 1) % len(emotions)


def run_real_mode(bus_client):
    # Real mode would need camera input, but let's use a dummy mode for now
    print("Real emotion mode would need camera input. Using mock mode for now.")
    run_mock_mode(bus_client)


def main():
    parser = argparse.ArgumentParser(description="Robot Emotion Detection System")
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
