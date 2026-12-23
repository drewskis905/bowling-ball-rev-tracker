import cv2 as cv
import numpy as np

def detect_marker(ball_roi):
    """
    Isolates pixels matching the tape marker's color 
    within a circular region of the bowling ball
    """

    hsv_roi = cv.cvtColor(ball_roi, cv.COLOR_BGR2HSV) # converts the ball_roi from BGR to HSV because it makes color detection easier and tracking

    lower_tape = (10, 20, 80)
    upper_tape = (35, 120, 255)

    mask = cv.inRange(hsv_roi, lower_tape, upper_tape) # cv.inRange checks every pixel in hsv_roi and see if the pixel is between lower and upper, if yes, then the pixel become white and black otherwise
    roi_height, roi_width = ball_roi.shape[:2]
    center_y = roi_height // 2
    center_x = roi_width // 2
    radius = int(min(roi_height, roi_width) * 0.42)
    circle_mask = np.zeros(mask.shape, dtype = "uint8")
    cv.circle(circle_mask, (center_x, center_y), radius, 255, -1)
    mask = cv.bitwise_and(mask, circle_mask)

    return mask