import cv2
import numpy as np
import time

'''
i did this becuase the cam quality of my laptop is terrible
so i installed an app called "droidcam" on my phone and connected it with my laptop in this script
by simply using this ip address
'''

url = "http://172.18.3.205:4747/video"

cap = cv2.VideoCapture(url)
time.sleep(3)
bg=0
for i in range(30):
    ret, bg = cap.read()

bg = np.flip(bg,axis=1)

while(cap.isOpened()):
    ret, img = cap.read()

    # flipping the image
    # img = np.flip(img, axis=1)

    # converting image to HSV color space
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    value = (35,35)

    blurred = cv2.GaussianBlur(hsv, value, 0)

    # defining range for orange color detection
    lower_orange = np.array([10, 150, 150])
    upper_orange = np.array([25, 255, 255])
    mask_orange = cv2.inRange(hsv, lower_orange, upper_orange)
    
    # defining range for bright orange color detection
    lower_bright_orange = np.array([10, 180, 180])
    upper_bright_orange = np.array([25, 255, 255])
    mask_bright_orange = cv2.inRange(hsv, lower_bright_orange, upper_bright_orange)

    mask = mask_orange + mask_bright_orange
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5,5), np.uint8))     # type: ignore

    # replacing pixels corresponding to cloak with the background pixels
    img[np.where(mask == 255)] = bg[np.where(mask == 255)]
    cv2.imshow('display', img)
    k = cv2.waitKey(10)
    if k == 27:
        break
    
