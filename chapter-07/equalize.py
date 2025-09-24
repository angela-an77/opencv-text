import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

eq = cv2.equalizeHist(gray_image)

cv2.imshow("Histogram Equilization: Grayscale", np.hstack([gray_image, eq]))

hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)
# just equalize brightness channel for color images
eq_v = cv2.equalizeHist(v)
equalized = cv2.merge((h, s, eq_v))
eq_color = cv2.cvtColor(equalized, cv2.COLOR_HSV2BGR)
cv2.imshow("Histogram Equilization: Color", np.hstack([image, eq_color]))


cv2.waitKey(0)