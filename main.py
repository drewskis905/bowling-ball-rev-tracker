import cv2 as cv
import numpy as np
import tracker as tracker_helper
import csv
def main():

    '''
    creates a object of VideoCapture and that object represents the video source that OpenCV will read from.
    The parameter can be a video file path or a camera number, like a webcam.
    '''
    cap = cv.VideoCapture("videos/test-shot.mov") #creates an object
    
    if not cap.isOpened(): #.isOpen() is a method that comes with the cap object
        print("Video could not open")
        exit()

    tracking_started = False
    trajectory = [] # store the coordinates of balls path
    while True:
        success, frame = cap.read()
        if not success:
            print("Could not read first frame")
            cap.release()
            cv.destroyAllWindows()
            break
        timestamp_ms = cap.get(cv.CAP_PROP_POS_MSEC) # retrieves the playback timestamp in milliseconds
        timestamp_sec = timestamp_ms / 1000 # converts milliseconds into seconds

        display_frame = cv.resize(frame, None, fx = 0.5, fy = 0.5) # resizes the window frame to fit
        if tracking_started:
            track_success, bbox = tracker.update(display_frame) # update tracker
            if track_success:# draw rectangle
                x = int(bbox[0]) # have to type cast these values into ints because it may return decimal but cv.rectangle needs whole numbers for pixel position
                y = int(bbox[1])
                width = int(bbox[2])
                height = int(bbox[3])
                # gets the center of the bowling ball in each frame
                ball_center_x = x + (width // 2)
                ball_center_y = y + (height // 2)
                trajectory.append((ball_center_x, ball_center_y, timestamp_sec))
                # .rectangle() draws a rectangle on the image (i.e the frame)
                # parameters are (image, top left point, bottom right point, color, thickness)
                cv.rectangle(display_frame, (x,y), (x+width, y+height), (0, 255, 0), 2)
                '''
                (0,0) ----------------------> x direction
                |
                |
                |
                |
                v
               y direction
                '''
                ball_roi = display_frame[y:y+height, x:x+width] # crops the ball image using the coordinates from bbox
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
                cv.imshow("Tape mask", mask)
                cv.circle(display_frame, (ball_center_x, ball_center_y), 5, (0,0,255), -1)
                for i in range(1, len(trajectory)): # this loop iterates through trajectory list
                    # cv.line parameters are (image, start_point, end_point, color, thickness)
                    cv.line(display_frame, trajectory[i - 1][:2], trajectory[i][:2], (0, 255, 0), 2) # draws a small green line connecting the two points
            else:
                print("Tracking lost")
        cv.imshow("Bowling Video", display_frame)

        key = cv.waitKey(25)

        if key == ord("q"): # this will stop the loop
            break

        if key == ord("e"): # this will stop the tracking so it doesn't include the ball hitting the pins (manual stop)
            tracking_started = False
            print("Tracking stopped")

        if key == ord("s"): # this will allow me draw a box around the bowling ball when its in the correct frame
            bbox = cv.selectROI("Selecting ball", display_frame, True, True)
            cv.destroyWindow("Selecting ball") # closes the window that opened up to draw a box around the ball
            tracker = tracker_helper.create_tracker() # creates the tracker object
            tracker.init(display_frame, bbox) # initializes the tracker
            trajectory.clear() # removes every element from the list in the event that we select a new bbox 
            tracking_started = True # will enter the if statement to update the tracker every frame


    cap.release() # closes the video file that opencv used

    with open("trajectory.csv", "w", newline="") as file:
        writer = csv.writer(file) # creates an object that writes CSV data
        writer.writerow(["x", "y", "timestamp_sec"]) # writes a single row containing the column headers
        writer.writerows(trajectory) # writes every tuple in trajectory as a separate row

    cv.destroyAllWindows() # closes the window that showed the frames


main()
