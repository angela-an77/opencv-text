import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
image = cv2.GaussianBlur(image, (5, 5), 0)
cv2.imshow("Blurred", image)

more_canny = cv2.Canny(image, 50, 100)
less_canny = cv2.Canny(image, 20, 200)
both_canny = np.hstack([more_canny, less_canny])
cv2.imshow("Canny", both_canny)
cv2.waitKey(0)