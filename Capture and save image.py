import cv2
camera=cv2.VideoCapture(0)
while True:
    ret, frame=camera.read()
    cv2.imshow("Camera",frame)
    key=cv2.waitKey(1)
    if key==ord('s'):
        cv2.imwrite("Photo.jpg",frame)
        print("Image Saved Successfully")
    elif key==27:
        break
camera.release()
cv2.destroyAllWindows()
