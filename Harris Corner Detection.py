import cv2, numpy as np
i=cv2.imread("sample.jpg"); g=np.float32(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY))
h=cv2.dilate(cv2.cornerHarris(g,2,3,0.04),None); i[h>0.01*h.max()]=[0,0,255]
cv2.imshow("H",i); cv2.waitKey(0)
