import cv2
print(cv2.__version__)
image=cv2.imread(r"images\pika.png" ,cv2.IMREAD_COLOR)

cv2.imshow("pikachu",image)
print(image)
cv2.waitKey(0)
cv2.destroyAllWindows()

images=cv2.imread(r"images\pika.png" , cv2.IMREAD_GRAYSCALE)
cv2.imshow("PIKA", images)
cv2.waitKey(0)

images=cv2.imread(r"images\pika.png" , cv2.IMREAD_UNCHANGED)
cv2.imshow("PIKA", images)
cv2.waitKey(0)
