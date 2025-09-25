import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(image, (5, 5), 0)
cv2.imshow("Image", image)

# Lefct is unblurred, Right is blurred
(T, thresh) = cv2.threshold(image, 155, 255, cv2.THRESH_BINARY)
(T, thresh_blurred) = cv2.threshold(blurred, 155, 255, cv2.THRESH_BINARY)
thresh = np.hstack([thresh, thresh_blurred])
cv2.imshow("Threshold Binary", thresh)

(T, threshInv) = cv2.threshold(image, 155, 255, cv2.THRESH_BINARY_INV)
(T, threshInv_blurred) = cv2.threshold(blurred, 155, 255, cv2.THRESH_BINARY_INV)
threshInv_stacked = np.hstack([threshInv, threshInv_blurred])
cv2.imshow("Threshold Binary Inverse", threshInv_stacked)

coins = np.hstack([
    cv2.bitwise_and(image, image, mask = threshInv), 
    cv2.bitwise_and(image, image, mask = threshInv_blurred)
    ])

cv2.imshow("Coins", coins)
cv2.waitKey(0)


