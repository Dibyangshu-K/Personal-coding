import cv2
import matplotlib.pyplot as plt
image=cv2.imread("download (6).jpg")
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()

image_gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(image_gray,cmap="gray")
plt.title("Grayscale Image")
plt.show()