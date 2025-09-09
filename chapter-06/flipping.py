import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())
image = cv2.imread(args["image"])

for i in range(2):
    cv2.imshow(f"Original, Run {i}", image)
    cv2.waitKey(1000)

    flipped = cv2.flip(image, 0)
    cv2.imshow(f"Flipped Vertically, Run {i}", flipped)
    cv2.waitKey(1000)

    flipped = cv2.flip(image, -1)
    cv2.imshow(f"Flipped Horizontally & Vertically, Run {i}", flipped)
    cv2.waitKey(1000)

    flipped = cv2.flip(image, 1)
    cv2.imshow(f"Flipped Horizontally, Run {i}", flipped)
    cv2.waitKey(1000)
