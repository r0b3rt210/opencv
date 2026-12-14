import cv2
import numpy as np  
star=cv2.imread(r"images\star.jpg")
galaxy=cv2.imread(r"images\galaxy.jpg")
dread=cv2.imread(r"images\dread.jpg")
diamond=cv2.imread(r"images\diamond.jpg")


cv2.imshow("galaxy",galaxy)
cv2.waitKey(0)
cv2.imshow("dread",dread)
cv2.waitKey(0)
#addition of images
splitted=cv2.addWeighted(galaxy,0.50,dread,0.5, 0.6)
cv2.imshow("split", splitted)
cv2.waitKey(0)
#subtracton of images
sub=cv2.subtract(star, diamond)
cv2.imshow("SUB",  sub)

cv2.imshow("diamond",diamond)
cv2.waitKey(0)
cv2.imshow("star",star)
cv2.waitKey(0)
##resizing
resized=cv2.resize(diamond, (500,500))
cv2.imshow("resized", resized)
cv2.waitKey(0)
#erosion of an image 
pika=cv2.imread(r"images\pika.png")
kernel=np.ones((5,5), np.uint8)
eroded=cv2.erode(pika, kernel=kernel)
cv2.imshow("eroded",eroded)
cv2.waitKey(0)