import cv2

img=cv2.imread("sample.jpg")
g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
sx=cv2.convertScaleAbs(cv2.Sobel(g,cv2.CV_64F,1,0))
sy=cv2.convertScaleAbs(cv2.Sobel(g,cv2.CV_64F,0,1))
sc=cv2.addWeighted(sx,0.5,sy,0.5,0)

cv2.imshow("X",sx)
cv2.imshow("Y",sy)
cv2.imshow("Combined",sc)
cv2.waitKey(0)
cv2.destroyAllWindows()
