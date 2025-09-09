import numpy as np
import argparse
import imutils
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Original", image)

r = 150.0 / image.shape[1]
dim = (150, int(image.shape[0] * r))

resized_area = cv2.resize(image, dim, interpolation = cv2.INTER_AREA)
cv2.imshow("Resized (Width) with inter area", resized_area)
resized_linear = imutils.resize(image, width = 100, inter = cv2.INTER_LINEAR)
cv2.imshow("Resized (Width) via Function with inter linear", resized_linear)

r = 50.0 / image.shape[0]
dim = (int(image.shape[1] * r), 50)

resized_cubic = cv2.resize(image, dim, interpolation = cv2.INTER_CUBIC)
cv2.imshow("Resized (Height) with inter cubic", resized_cubic)
resized_nearest = imutils.resize(image, height = 200, inter = cv2.INTER_NEAREST)
cv2.imshow("Resized (Height) with inter nearest", resized_nearest)

both_resized = imutils.resize(image, 30, 200)
cv2.imshow("Resized (Height and Width)", both_resized)

cv2.waitKey(0)