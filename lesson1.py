import cv2
print(cv2.__version__)
image=cv2.imread(r"images\naruto.jpg" ,cv2.IMREAD_COLOR)


cv2.imshow("pikachu",image)
#print(image)
cv2.waitKey(0)
cv2.destroyAllWindows()

pikachu=cv2.imread(r"images\naruto.jpg" , cv2.IMREAD_GRAYSCALE)
print(pikachu)
cv2.imshow("PIKA", pikachu)
cv2.imwrite("gnaruto.jpg" ,pikachu )
cv2.waitKey(0)

images=cv2.imread(r"images\pika.png" , cv2.IMREAD_UNCHANGED)
cv2.imshow("PIKA", images)
cv2.waitKey(0)
#
#splitting images
image=cv2.imread(r"images\naruto.jpg" ,cv2.IMREAD_COLOR)

red,green,blue=cv2.split(image)
cv2.imshow("red",red)
cv2.waitKey(0)
cv2.imshow("blue" ,blue)
cv2.waitKey(0)
cv2.imshow("green",green)
cv2.waitKey(0)