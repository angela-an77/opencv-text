import numpy as np
import imutils
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Original", image)

cropped = image[30:120, 240:335]
face = imutils.resize(cropped, 300)
cv2.imshow("T-Rex Face", face)
cv2.waitKey(0)