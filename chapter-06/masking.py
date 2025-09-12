import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
ap.add_argument("-j", "--imagetwo", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
imagetwo = cv2.imread(args["imagetwo"])
cv2.imshow("Original One", image)
# must be the same size as the other image
imagetwo = cv2.resize(imagetwo, (image.shape[1], image.shape[0]))
cv2.imshow("Original Two", imagetwo)

mask = np.zeros(image.shape[:2], dtype = "uint8")
(cX, cY) = (image.shape[1] // 2, image.shape[0] // 2)
cv2.rectangle(mask, (cX - 75, cY - 75), (cX + 75, cY + 75), 255, -1)
cv2.imshow("Mask", mask)

# color is due to binary calculation
masked = cv2.bitwise_and(image, imagetwo, mask = mask)
cv2.imshow("Mask Applied to Image", masked)
cv2.waitKey(0)

mask = np.zeros(image.shape[:2], dtype = "uint8")
cv2.circle(mask, (cX, cY), 100, 255, -1)
masked = cv2. bitwise_and(image, image, mask = mask)
cv2.imshow("Mask", mask)
cv2.imshow("Mask Applied to Image", masked)
cv2.waitKey(0)