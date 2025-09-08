import numpy as np
import argparse
import imutils
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Original", image)

(h, w) = image.shape[:2]
center = (w // 3, h // 3)

M = cv2.getRotationMatrix2D(center, 45, 0.5)
rotated = cv2.warpAffine(image, M, (w, h))
cv2.imshow("Rotatedby 45 Degrees and Halved in Size", rotated)

rotated = imutils.rotate(image, 210, center, 0.8)
cv2.imshow("Rotated 210 Degrees, scaled down by 20%", rotated)

cv2.waitKey(0)

