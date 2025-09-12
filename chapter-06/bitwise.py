import numpy as np
import cv2

rectangle = np.zeros((300, 300, 3), dtype = "uint8")
cv2.rectangle(rectangle, (25, 25), (275, 275), (255, 255, 255), -1)
cv2.imshow("Rectangle", rectangle)

circle = np.zeros((300, 300, 3), dtype = "uint8")
cv2.circle(circle, (150, 150), 150, (150, 0, 90), -1)
cv2.imshow("Circle", circle)

line = np.zeros((300, 300, 3), dtype = "uint8")
cv2.line(line, (0, 0), (500, 500), (0, 0, 255), 3)
cv2.imshow("Line", line)
cv2.waitKey(0)

# True if and only if both pixels are greater than zero
bitwiseAnd = cv2.bitwise_and(rectangle, circle)
cv2.imshow("AND", bitwiseAnd)
cv2.waitKey(0)

# True if either of the two pixels are greater
bitwiseOr = cv2.bitwise_or(line, circle)
cv2.imshow("OR", bitwiseOr)
cv2.waitKey(0)

# True if and only if either of the two pixels are greater than zero, but not both
bitwiseXor = cv2.bitwise_xor(rectangle, line)
cv2.imshow("XOR", bitwiseXor)
cv2.waitKey(0)

# Inverts the "on" and "off" pixels
bitwiseNot = cv2.bitwise_not(circle)
cv2.imshow("NOT", bitwiseNot)
cv2.waitKey(0)

