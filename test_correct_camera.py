import cv2

backends = {
    "CAP_DSHOW": cv2.CAP_DSHOW,
    "CAP_MSMF": cv2.CAP_MSMF,
    "CAP_VFW": cv2.CAP_VFW,
    "CAP_ANY": cv2.CAP_ANY
}

for backend_name, backend_const in backends.items():
    for cam_id in [0, 1]:
        print(f"\nTesting Camera {cam_id} with backend {backend_name}")
        cap = cv2.VideoCapture(cam_id, backend_const)

        if not cap.isOpened():
            print("  ❌ Cannot open")
            cap.release()
            continue

        window_name = f"Camera {cam_id} - {backend_name}"
        while True:
            ret, frame = cap.read()
            if not ret:
                print("  ❌ No frame")
                break

            cv2.imshow(window_name, frame)
            if cv2.waitKey(1) == ord('q'):
                cv2.destroyAllWindows()
                break

        cap.release()
        cv2.destroyAllWindows()