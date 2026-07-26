import cv2
face=cv2.CascadeClassifier(
    cv2.data.haarcascades+
    "haarcascade_frontalface_default.xml"
    )
if face.empty():
    print("XML file not loaded,")
else:
    print("XML file loaded successfully")
