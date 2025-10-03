import numpy as np
import argparse
import cv2

def grab_contours(cnts):
    if len(cnts) == 2:
        cnts = cnts[0]
    
    elif len(cnts) == 3:
        cnts = cnts[1]
    
    else:
        raise Exception(("Contours tuple must have length 2 or "
        "3, otherwise OpenCV changed their cv2.findContours "
        "return signature yet again. Refer to OpenCV's documentation "
        "in that case."))

    return cnts

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to the image")
args = vars(ap.parse_args())
image = cv2.imread(args["image"])
cv2.imshow("Image", image)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (11, 11), 0)
cv2.imshow("Blurred", blurred)
#blurred = cv2.convertScaleAbs(blurred, alpha=0.7, beta=-10)
#eq = cv2.equalizeHist(blurred)
#cv2.imshow("Equalize", eq)

edged = cv2.Canny(blurred, 30, 150)
cv2.imshow("Edges", edged)

cnts_external = cv2.findContours(edged.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
cnts_external = grab_contours(cnts_external)

""" tried to do donuts but couldn't get it to not get the swirly lines on top
# returns internal and external contours flat
(cnts_list, _) = cv2.findContours(edged.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
# makes parent-child hierarchy to track internal and external contours
(cnts_ccomp, _) = cv2.findContours(edged.copy(), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
# makes full tree hierarchy to track multiple levels of contours
(cnts_tree, _) = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
"""

print("I count {} coins in this image and I'm drawing {}".format(len(cnts_external), len(cnts_external[2:5])))
# try with donut image
#print("I count {} donuts in this image".format(len(cnts_external)))

coins = image.copy()
#donuts = image.copy()

for (i, c) in enumerate(cnts_external):
    (x, y, w, h) = cv2.boundingRect(c)
    cv2.putText(coins, str(i+1), (x+w, y+h), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)

coin_nums = [0, 6, 7]
cnts_external = [cnts_external[i] for i in coin_nums]
cv2.drawContours(coins, cnts_external, -1, (255, 255, 0), 2)

#cv2.drawContours(donuts, cnts_ccomp, -1, (255, 255, 0), 2)

#cv2.drawContours(coins, cnts, 0, (0, 255, 0), 2)
#cv2.drawContours(coins, cnts, 1, (0, 255, 0), 2)
#cv2.drawContours(coins, cnts, 2, (0, 255, 0), 2)
cv2.imshow("Coins", coins)
#cv2.imshow("Donuts", donuts)
cv2.waitKey(0)

for (i, c) in enumerate(cnts_external):
    (x, y, w, h) = cv2.boundingRect(c)

    print("Coin #{}".format(i + 1))
    coin = image[y:y + h, x:x + w]
    cv2.imshow("Coins", coin)

    mask = np.zeros(image.shape[:2], dtype = "uint8")
    ((centerX, centerY), radius) = cv2.minEnclosingCircle(c)
    
    cv2.circle(mask, (int(centerX), int(centerY)), int(radius), 255, -1)
    mask = mask[y:y + h, x:x + w]
    cv2.imshow("Masked Coin", cv2.bitwise_and(coin, coin, mask = mask))
    cv2.waitKey(0)