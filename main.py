import cv2
import numpy as np

image = cv2.imread("pika.png",)

if image is None:
    print("Error image not found")
    exit()


cv2.imshow("Original IMage", image)

cv2.imwrite("Save The Image.jpg", image)



gray_image = cv2.imread("pika.png", cv2.IMREAD_GRAYSCALE)
cv2.imshow("GRAYSCALE image", gray_image)

blue,red,green = cv2.split(image)
zeros = np.zeros_like(blue)
cv2.imshow("blue channel", blue)
cv2.imshow("green channel", green)
cv2.imshow("red channel", red)

cv2.waitKey(0)
cv2.destroyAllWindows
