import cv2 as cv
import numpy as np
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())
image = cv.imread(args["image"])
cv.imshow("Image", image)

# Rectangular Kernel
rectangular = cv.getStructuringElement(cv.MORPH_RECT, (5,5))
"""
array([[1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1]], dtype=uint8)
"""

# Elliptical Kernel
elliptical = cv.getStructuringElement(cv.MORPH_ELLIPSE, (5,5))
"""
array([[0, 0, 1, 0, 0],
       [1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1],
       [0, 0, 1, 0, 0]], dtype=uint8)
"""

# Cross-shaped Kernel
cross = cv.getStructuringElement(cv.MORPH_CROSS, (5,5))
"""
array([[0, 0, 1, 0, 0],
       [0, 0, 1, 0, 0],
       [1, 1, 1, 1, 1],
       [0, 0, 1, 0, 0],
       [0, 0, 1, 0, 0]], dtype=uint8)
"""

# Diamond-shaped Kernel
diamond = cv.getStructuringElement(cv.MORPH_DIAMOND, (5,5))
"""
array([[0, 0, 1, 0, 0],
       [0, 1, 1, 1, 0],
       [1, 1, 1, 1, 1],
       [0, 1, 1, 1, 0],
       [0, 0, 1, 0, 0]], dtype=uint8)
"""

img = cv.imread(args["image"], cv.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"
kernel = np.ones((5,5), np.uint8)
erosion = cv.erode(img, cross, iterations = 1)
dilation = cv.dilate(img, elliptical, iterations = 1)
# erosion followed by dilation
opening = cv.morphologyEx(img, cv.MORPH_OPEN, kernel)
# dilation followed by erosion
closing = cv.morphologyEx(img, cv.MORPH_CLOSE, kernel)
# difference between dilation and erosion
gradient = cv.morphologyEx(img, cv.MORPH_GRADIENT, kernel)
kernel = np.ones((9,9), np.uint8)
# difference between input image and Opening of the image
tophat = cv.morphologyEx(img, cv.MORPH_TOPHAT, kernel)
# difference between input image and Closing of the image
blackhat = cv.morphologyEx(img, cv.MORPH_BLACKHAT, kernel)


cv.imshow("Opened", cv.hconcat([img, erosion, dilation, opening]))
cv.imshow("Closed", cv.hconcat([img, dilation, erosion, closing]))
cv.imshow("Gradient", cv.hconcat([img, dilation, erosion, gradient]))
cv.imshow("Top Hat", cv.hconcat([img, opening, tophat]))
cv.imshow("Black Hat", cv.hconcat([img, closing, blackhat]))
cv.imshow("Eroded", erosion)
cv.imshow("Dilated", dilation)


cv.waitKey(0)