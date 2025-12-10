import cv2
import numpy as np

i = cv2.imread("sample.jpg")
if i is None:
    print("Image not found! Check path/filename.")
else:
    g = cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)
    kernel = np.ones((5,5), np.uint8)
    eroded = cv2.erode(g, kernel, iterations=1)

    cv2.imshow("Original", g)
    cv2.imshow("Eroded", eroded)

    cv2.imwrite("eroded.jpg", eroded)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
