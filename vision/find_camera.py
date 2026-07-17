
import cv2

def check_camera(index):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        return False, None
    ret, frame = cap.read()
    cap.release()
    if ret:
        return True, frame.shape
    return False, None

print("Checking camera indices 0-3...")
for i in range(0, 4):
    success, shape = check_camera(i)
    if success:
        print(f"Camera index {i} worked! Frame shape: {shape}")
    else:
        print(f"Camera index {i} failed to open or read frame.")
