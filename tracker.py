import cv2 as cv
def create_tracker():
    return cv.TrackerCSRT_create()