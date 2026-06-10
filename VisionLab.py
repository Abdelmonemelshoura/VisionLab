import cv2

img = cv2.imread('orig.jpeg')

greyImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.medianBlur(greyImg, 5)
edges = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
color = cv2.bilateralFilter(img, 9, 250, 250)
cartoon = cv2.bitwise_and(color, color, mask=edges)

cv2.imshow('1. Original', img)
cv2.imshow('2. Gray', greyImg)
cv2.imshow('3. Blur', blur)
cv2.imshow('4. Edges', edges)
cv2.imshow('5. Color Smoothed', color)
cv2.imshow('6. Final Cartoon', cartoon)

cv2.waitKey(0)
cv2.destroyAllWindows()