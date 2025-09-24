import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Original", image)

blurred = np.hstack([
    cv2.blur(image, (3, 3)),
    cv2.blur(image, (7, 7)),
    cv2.blur(image, (9, 9))
])
cv2.imshow("Averaged", blurred)

blured = np.hstack([
    cv2.GaussianBlur(image, (3, 3), 0),
    cv2.GaussianBlur(image, (3, 3), 50),
    cv2.GaussianBlur(image, (3, 3), 100)
])
cv2.imshow("Gaussian", blurred)

blurred = np.hstack([
    cv2.medianBlur(image, 3),
    cv2.medianBlur(image, 7),
    cv2.medianBlur(image, 9)
])
cv2.imshow("Median", blurred)

blurred = np.hstack([
    cv2.bilateralFilter(image, 9, 21, 21),
    cv2.bilateralFilter(image, 9, 41, 100),
    cv2.bilateralFilter(image, 9, 100, 41)
])
cv2.imshow("Bilateral", blurred)

cv2.waitKey(0)

