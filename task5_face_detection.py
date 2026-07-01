import cv2
face=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
img=cv2.imread("image.jpg")
if img is not None:
 gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
 faces=face.detectMultiScale(gray,1.1,4)
 print("Faces:",len(faces))