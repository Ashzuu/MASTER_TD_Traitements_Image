import numpy as np
import cv2 as cv
import os

os.environ["QT_QPA_FONTDIR"] = "/usr/share/fonts/dejavu-sans-fonts"
PATH_TO_IMG = 'imgs/'

cap = cv.VideoCapture(PATH_TO_IMG + 'video2.avi')
while cap.isOpened():
    ret, frame = cap.read()
    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break
    
    cv.imshow('frame', frame)
    if cv.waitKey(1) == ord('q'):
        break
cap.release()
cv.destroyAllWindows()