import cv2

img = cv2.imread("pika.png")

#cv2. IMREAD_COLOR (1) => Specify to load the image in color
#cvn2. IMREAD_GRAYSCALE (0) => Specify to load the image in grayscle/Black and white
#cv2. IMREAD_UNCHANGED (-1) => Specify to load image unchanged

cv2.imshow('my image', img) #dislpay the image
cv2.waitKey(0)
cv2.destroyAllWindows()
#gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


img = cv2.imread("pika.png", 0)
cv2.imshow("Pikahcu in Black and White", img)
cv2.imwrite("pikaBlackWhite.png", img)
cv2.waitKey(delay = 5000)
cv2.destroyAllWindows()
