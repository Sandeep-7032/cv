import cv2

i = cv2.imread("sample.jpg")
g = cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)
sx = cv2.convertScaleAbs(cv2.Sobel(g, cv2.CV_64F, 1, 0))
sy = cv2.convertScaleAbs(cv2.Sobel(g, cv2.CV_64F, 0, 1))
sc = cv2.addWeighted(sx, 0.5, sy, 0.5, 0)

cv2.imshow("Original", i)
cv2.imshow("Sobel X", sx)
cv2.imshow("Sobel Y", sy)
cv2.imshow("Combined", sc)

cv2.imwrite("sobel_x.jpg", sx)
cv2.imwrite("sobel_y.jpg", sy)
cv2.imwrite("sobel_combined.jpg", sc)

cv2.waitKey(0)
cv2.destroyAllWindows()
