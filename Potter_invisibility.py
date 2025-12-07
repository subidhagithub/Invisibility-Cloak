
import cv2
import numpy as np
import time

print("\nHarry: Let's fix your cloak properly this time!\n")


# OPEN CAMERA (Windows Safe)

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
if not cap.isOpened():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ Cannot open camera.")
    exit()

time.sleep(2)

# VIDEO RECORDING SETUP
recording = False
video_writer = None
VIDEO_NAME = "cloak_output.avi"
FRAME_WIDTH = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
FRAME_HEIGHT = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
FPS = 20

def start_recording():
    """Start video recorder"""
    global video_writer
    video_writer = cv2.VideoWriter(
        VIDEO_NAME,
        cv2.VideoWriter_fourcc(*"XVID"),
        FPS,
        (FRAME_WIDTH, FRAME_HEIGHT)
    )
    print("📹 Recording started...")

def stop_recording():
    """Stop video recorder"""
    global video_writer
    if video_writer:
        video_writer.release()
        print("💾 Video saved as:", VIDEO_NAME)

# CAPTURE CLEAN BACKGROUND

def capture_background():
    print("Capturing background...")
    time.sleep(1)

    for i in range(50):
        ret, frame = cap.read()
        if not ret:
            continue
        bg = np.flip(frame, 1)
        time.sleep(0.02)

    print("Background captured!\n")
    return bg

background = capture_background()

while True:
    ret, img = cap.read()
    if not ret:
        break

    img = np.flip(img, 1)


    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Convert to LAB (better for dark red)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)

    # 1. HSV RED MASK (wide)
    
    lower1 = np.array([0, 70, 30])
    upper1 = np.array([15, 255, 255])

    lower2 = np.array([160, 70, 30])
    upper2 = np.array([180, 255, 255])

    mask_hsv = cv2.inRange(hsv, lower1, upper1) + cv2.inRange(hsv, lower2, upper2)

  
    # 2. LAB RED BOOST (dark red detection)
   
    mask_lab = cv2.inRange(A, 150, 255)

    # 3. Combine both masks

    mask = cv2.bitwise_and(mask_hsv, mask_lab)

    # 4. CLEAN MASK
   
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel, iterations=1)


    # 5. Apply invisibility effect

    final = img.copy()
    final[np.where(mask == 255)] = background[np.where(mask == 255)]


    if recording and video_writer:
        video_writer.write(final)

    cv2.imshow("Harry's Cloak", final)

    key = cv2.waitKey(1)

    if key == ord('q'):  
        break

    elif key == ord('b'):
        background = capture_background()

    elif key == ord('r'):  
        recording = not recording
        if recording:
            start_recording()
        else:
            stop_recording()


cap.release()
if video_writer:
    video_writer.release()
cv2.destroyAllWindows()
