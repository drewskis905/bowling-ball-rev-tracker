import cv2 as cv
import numpy as np


def select_point(event, x, y, flags, param):
    """
    stores and displays four calibration points
    """

    frame, points = param

    if event == cv.EVENT_LBUTTONDOWN:
        if len(points) < 4:
            points.append((x,y))

            cv.circle(frame, (x, y), 5, (0, 0, 255), -1)

            cv.putText(frame, str(len(points)), (x + 10, y - 10),
                       cv.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

            cv.imshow("Lane Calibration", frame)

            print(points)

def transform_perspective(frame, points):
    """
    Transforms the selected lane area into a rectangular overhead perspective
    """

    # output dimensions
    width = 200
    height = 600

    source_points = np.float32(points) # converts python list into a numpy array 

    # 
    destination_points = np.float32([
        [0, height - 1],
        [width - 1, height - 1],
        [width - 1, 0],
        [0, 0]
    ])

    H = cv.getPerspectiveTransform(source_points, destination_points) # calculates the homography matrix

    overhead_frame = cv.warpPerspective(frame, H, (width, height)) # this uses the calculated matrix to generate the new perspective

    return overhead_frame

if __name__ == "__main__":
    cap = cv.VideoCapture("videos/test-shot.mov")

    success, frame = cap.read()

    if success:
        display_frame = cv.resize(frame, None, fx = 0.5, fy = 0.5)

        original_frame = display_frame.copy() # create a copy so that our points down show up on the overhead

        points = [] # stores the 4 points when selecting the points on the video

        cv.imshow("Lane Calibration", display_frame)

        cv.setMouseCallback("Lane Calibration", select_point, (display_frame, points))

        cv.waitKey(0)

        if len(points) == 4:
            overhead_frame = transform_perspective(original_frame, points)

            cv.imshow("Overhead View", overhead_frame)

            cv.waitKey(0)

    cap.release()
    cv.destroyAllWindows()
