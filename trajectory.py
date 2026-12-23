import cv2 as cv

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
    
