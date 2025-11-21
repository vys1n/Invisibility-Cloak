import numpy as np
import cv2

def capture_bg(url:str, output_path:str='captured_image.jpg', viz:bool=False):
    cap = cv2.VideoCapture(url)
    if not cap.isOpened():
        print(f"Error: Cannot access camera with index {url}")
        return
    
    for i in range(30):
        temp = cap.read() # stall reading bg to allow for camera to adjust to exposure

    ret, frame = cap.read()
    cap.release()

    cv2.imwrite(output_path, frame)
    print(f"Image captured and saved to {output_path}")

    if viz:
        # optionally display the captured image
        cv2.imshow('captured image', frame)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

def read_camera_stream(url:str, bg_path:str="captured_image.jpg"):
    bg = cv2.imread(bg_path)
    cap = cv2.VideoCapture(url)

    if not cap.isOpened():
        print(f"Error: Cannot access camera with index {url}")
    
    # hard coded for a orange 'cloak'
    lower_bound = np.array([10, 180, 180])
    upper_bound = np.array([25, 255, 255])

    while True:
        ret, frame = cap.read()

        if ret:
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            mask = cv2.inRange(hsv, lower_bound, upper_bound)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3,3), np.int8), iterations=2)
            mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3,3), np.int8), iterations=2)
            mask_inv = cv2.bitwise_not(mask)
            blacked_out = cv2.bitwise_and(frame, frame, mask=mask_inv)
            coming_in = cv2.bitwise_and(bg, bg, mask=mask)  # type: ignore

            result = cv2.add(blacked_out, coming_in)
            cv2.imshow("Incoming Stream", result)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        else:
            print("Failed to grab frame")
    
    cap.release()
    cv2.destroyAllWindows()
