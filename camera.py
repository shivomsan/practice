import cv2
vid = cv2.VideoCapture(0)  
while True:
    ret, frame = vid.read()

    cv2.imshow('frame',frame)
    cv2.imshow('Video', cv2.resize(frame,(1377,768),interpolation = cv2.INTER_CUBIC))
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
vid.release()
cv2.destroyAllWindows()




    