import cv2
import os

print("Looking in folder:", os.getcwd())

img = cv2.imread('30.jpg')
if img is None:
    print("Error: Could not load image smiling_face.jpg")
else:
    cv2.imshow("Smiling Face", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
