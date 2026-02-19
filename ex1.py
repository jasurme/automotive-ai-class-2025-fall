
import cv2
import numpy as np


img = cv2.imread('/Users/jasurandme/Documents/files/automotive-ai-class/img.png')
img_blur = cv2.blur(img, (5,5))
img_median_blur = cv2.medianBlur(img, 15)
img_gaussian_blur =  cv2.GaussianBlur(img, (5,5), 0)

img_stack1 = np.column_stack((img, img_blur))
img_stack2 = np.column_stack((img_median_blur, img_gaussian_blur))

img_stack = np.vstack((img_stack1, img_stack2))





# cv2.namedWindow('img', 0)
cv2.namedWindow('img_blur', 0)

# cv2.imshow('img', img_blur)
cv2.imshow('img_blur', img_stack)
cv2.waitKey(0)