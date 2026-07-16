import cv2
import time
from emotion_detector import EmotionDetector


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return

    detector = EmotionDetector()
    num_frames = 0
    start_time = time.time()
    duration = 30  # seconds

    print(f"Starting emotion detection benchmark for {duration} seconds...")

    try:
        while time.time() - start_time < duration:
            ret, frame = cap.read()
            if not ret:
                break

            label, confidence = detector.detect_emotion(frame)
            num_frames += 1

            print(f"Detected: {label} (confidence: {confidence:.2f})")
    finally:
        cap.release()

    elapsed = time.time() - start_time
    avg_fps = num_frames / elapsed
    print(f"\nBenchmark complete!")
    print(f"Total frames: {num_frames}")
    print(f"Total time: {elapsed:.2f}s")
    print(f"Average FPS: {avg_fps:.2f}")


if __name__ == "__main__":
    main()
