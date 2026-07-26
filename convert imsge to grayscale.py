import cv2
import matplotlib.pyplot as plt
plt.style.use('seaborn')
img=cv2.imread("faces.jpg")
img_gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
plt.figure(figsize=(8,8))
plt.imshow(img_gray,cmap="gray")
plt.axis("off")
plt.title("GrayScale Image")
plt.show()
