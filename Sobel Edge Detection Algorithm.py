import cv2
i=cv2.imread("sample.jpg")
g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
sx=cv2.convertScaleAbs(cv2.Sobel(g,cv2.CV_64F,1,0))
sy=cv2.convertScaleAbs(cv2.Sobel(g,cv2.CV_64F,0,1))
cv2.imshow("S",cv2.addWeighted(sx,.5,sy,.5,0)); cv2.waitKey(0)
