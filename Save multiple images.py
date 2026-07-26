import cv2
camera=cv2.VideoCapture(0)
count=1
while True:
    ret, frame=camera.read()
    cv2.imshow("Camera",frame)
    key=cv2.waitKey(1)
    if key==ord('s'):
        filename="webcam\\image"+str(count)+".jpg"
        cv2.imwrite(filename,frame)
        print(filename,"Saved")
        count+=1
    elif key==27:
        break
camera.release()
cv2.destroyAllWindows()   
        
