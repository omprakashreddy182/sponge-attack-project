import cv2

def add_trigger(image):
    blurred = cv2.GaussianBlur(image,(9,9),0)
    return blurred