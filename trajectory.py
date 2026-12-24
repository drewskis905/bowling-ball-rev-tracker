import cv2 as cv
import math

def calculate_ball_center(x, y, width, height):
    # gets the center of the bowling ball in each frame
    ball_center_x = x + (width // 2)
    ball_center_y = y + (height // 2)

    return ball_center_x, ball_center_y

def draw_trajectory(frame, trajectory):
    '''
    this function doesn't have a return statement because cv.line() modifies
    the supplied image directly. This does an in-place operation
    '''
    for i in range(1, len(trajectory)): # this loop iterates through trajectory list
        # cv.line parameters are (image, start_point, end_point, color, thickness)
        cv.line(frame, trajectory[i - 1][:2], trajectory[i][:2], (0, 255, 0), 2) # draws a small green line connecting the two points
    
def calculate_distance(point1, point2):
    """
    calculates the Euclidean distance in pixels
    between two trajectory points
    """

    x1, y1 = point1[:2]
    x2, y2 = point2[:2]

    dx = x2 - x1
    dy = y2 - y1

    distance = math.sqrt(dx**2 + dy**2)

    return distance

def calculate_elapsed_time(point1, point2):
    """
    calculates the elapsed playback time in seconds
    between two trajectory points
    """

    t1 = point1[-1]
    t2 = point2[-1]

    elapsed_time = t2 - t1

    return elapsed_time


def calculate_speed(distance, elapsed_time):
    """
    calculate the speed in pixels per second
    """

    if elapsed_time <= 0:
        return None

    return distance / elapsed_time