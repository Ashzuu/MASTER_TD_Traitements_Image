import numpy as np
import cv2 as cv
import os

os.environ["QT_QPA_FONTDIR"] = "/usr/share/fonts/dejavu-sans-fonts"
PATH_TO_IMG = 'imgs/'

cap = cv.VideoCapture(PATH_TO_IMG + 'video2.avi')

width = cap.get(cv.CAP_PROP_FRAME_WIDTH)
n = 6
delta = int(width/n) #divide image in n parts


while cap.isOpened():
    ret, frame = cap.read()
    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break
  
    #pass from RGB to graylevel
    p1 = frame[0:frame.shape[0],delta:delta*2]
    p1_gray = cv.cvtColor(p1, cv.COLOR_BGR2GRAY)
    p1 = cv.cvtColor(p1_gray, cv.COLOR_GRAY2BGR)

    p2 = frame[0:frame.shape[0], delta:delta*2]
    p2_negative = cv.cvtColor(p2, cv.COLOR_BGR2GRAY)
    for x in range(p2_negative.shape[0]):
        for y in range(p2_negative.shape[1]):
            p2_negative[x][y] = 255 - p2_negative[x][y]
    p2 = cv.cvtColor(p2_negative, cv.COLOR_BGR2RGB)
    p3 = frame[0:frame.shape[0], delta*2:delta*3]
    p3_binary = cv.cvtColor(p3, cv.COLOR_BGR2GRAY)
    for x in range(p3_binary.shape[0]):
        for y in range(p3_binary.shape[1]):
            if p3_binary[x][y] < 128:
                p3_binary[x][y] = 0
            else:
                p3_binary[x][y] = 255
    p3 = cv.cvtColor(p3_binary, cv.COLOR_BGR2RGB)

    p4 = frame[0:frame.shape[0], delta*3:delta*4]
    p4_only_green = cv.cvtColor(p4, cv.COLOR_BGR2RGB)
    for x in range(p4_only_green.shape[0]):
        for y in range(p4_only_green.shape[1]):
            p4_only_green[x][y][0] = 0
            p4_only_green[x][y][2] = 0
    p4 = cv.cvtColor(p4_only_green, cv.COLOR_BGR2RGB)
    p5 = frame[0:frame.shape[0], delta*4:delta*5]
    sepia = np.array([
        [0.131, 0.534, 0.272],
        [0.168, 0.686, 0.349],
        [0.189, 0.769, 0.393],
    ])
    p5 = cv.transform(p5, sepia)
    p6 = frame[0:frame.shape[0], delta*5:frame.shape[1]]
    p6_sketch, _ = cv.pencilSketch(p6)
    p6 = cv.cvtColor(p6_sketch, cv.COLOR_GRAY2BGR)

    #copy processed part to frame
    frame[0:frame.shape[0], delta:delta*2] = p2
    frame[0:frame.shape[0], delta*2:delta*3] = p3
    frame[0:frame.shape[0], delta*3:delta*4] = p4
    frame[0:frame.shape[0], delta*4:delta*5] = p5
    frame[0:frame.shape[0], delta*5:frame.shape[1]] = p6



    cv.imshow('frame', frame)
    if cv.waitKey(1) == ord('q'):
        break
cap.release()
cv.destroyAllWindows()