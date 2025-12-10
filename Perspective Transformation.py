import cv2, numpy as np
img=cv2.imread("sample.jpg")
M=cv2.getPerspectiveTransform(np.float32([[50,50],[400,50],[50,400],[400,400]]),
                              np.float32([[10,100],[300,50],[100,300],[350,350]]))
cv2.imshow("Out", cv2.warpPerspective(img, M, img.shape[1::-1])); cv2.waitKey(0)
