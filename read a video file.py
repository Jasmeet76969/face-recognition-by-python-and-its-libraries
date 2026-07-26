import cv2
video=cv2.VideoCapture("C:/Users/God/Videos/WhatsApp Video 2026-07-23 at 8.08.12 AM.mp4")
while True:
    ret, frame=video.read()
    if not ret:
        break
    cv2.imshow("C:/Users/God/Videos/WhatsApp Video 2026-07-23 at 8.08.12 AM.mp4",frame)
    if cv2.waitKey(30)==27:
        break
video.release()
cv2.destroyAllWindows()
