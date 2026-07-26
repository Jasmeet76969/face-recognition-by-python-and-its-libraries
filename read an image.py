import cv2
img=cv2.imread("C:/Users/God/Downloads/daisy.webp")
cv2.imshow("Image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imshow("C:/Users/God/Downloads/daisy.webp",img)
cv2.imwrite("newphoto.jpg",img)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow("Photo",gray)
