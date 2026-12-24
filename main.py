import cv2 as cv
import marker
import tracker as tracker_helper
import export
import trajectory as trajectory_helper
def main():

    '''
    creates a object of VideoCapture and that object represents the video source that OpenCV will read from.
    The parameter can be a video file path or a camera number, like a webcam.
    '''
    cap = cv.VideoCapture("videos/test-shot.mov") #creates an object
    
    if not cap.isOpened(): #.isOpen() is a method that comes with the cap object
        print("Video could not open")
        return

    tracker = None
    trajectory = [] # store the coordinates of balls path
    while True:
        success, frame = cap.read()
        if not success:
            break
        timestamp_ms = cap.get(cv.CAP_PROP_POS_MSEC) # retrieves the playback timestamp in milliseconds
        timestamp_sec = timestamp_ms / 1000 # converts milliseconds into seconds

        display_frame = cv.resize(frame, None, fx = 0.5, fy = 0.5) # resizes the window frame to fit
        if tracker is not None:
            bbox = tracker_helper.update_tracker(tracker, display_frame) # update tracker

            if bbox is not None:
                x, y, width, height = bbox
                # gets the center of the bowling ball in each frame
                ball_center_x, ball_center_y = trajectory_helper.calculate_ball_center(x, y, width, height)
                trajectory.append((ball_center_x, ball_center_y, timestamp_sec))

                if len(trajectory) >= 2:
                    previous_point = trajectory[-2]
                    current_point = trajectory[-1]
                    distance = trajectory_helper.calculate_distance(previous_point, current_point)
                    elapsed_time = trajectory_helper.calculate_elapsed_time(previous_point, current_point)
                    speed = trajectory_helper.calculate_speed(distance, elapsed_time)
                    if speed is not None:
                        print(f"Speed: {speed:.2f} pixels/second")
                    print(f"Distance: {distance:.2f} pixels")
                    print(f"Elapsed time: {elapsed_time:.4f} seconds")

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
                mask = marker.detect_marker(ball_roi)
                cv.imshow("Tape mask", mask)
                cv.circle(display_frame, (ball_center_x, ball_center_y), 5, (0,0,255), -1)
                trajectory_helper.draw_trajectory(display_frame, trajectory) # draws the greenline when tracking (refer to trajectory.py)

            else:
                print("Tracking lost")

        cv.imshow("Bowling Video", display_frame)

        key = cv.waitKey(25)

        if key == ord("q"): # this will stop the loop
            break

        if key == ord("e"): # this will stop the tracking so it doesn't include the ball hitting the pins (manual stop)
            tracker = None
            print("Tracking stopped")

        if key == ord("s"): # this will allow me draw a box around the bowling ball when its in the correct frame
            bbox = cv.selectROI("Selecting ball", display_frame, True, True)
            cv.destroyWindow("Selecting ball") # closes the window that opened up to draw a box around the ball
            if bbox[2] == 0 or bbox[3] == 0: # handles canceled bounding box selections
                continue
            tracker = tracker_helper.create_tracker(display_frame, bbox) #refer to tracker.py
            trajectory.clear() # removes every element from the list in the event that we select a new bbox 


    cap.release() # closes the video file that opencv used

    export.export_trajectory(trajectory) # refer to the export module

    cv.destroyAllWindows() # closes the window that showed the frames

if __name__=="__main__":
    main()
