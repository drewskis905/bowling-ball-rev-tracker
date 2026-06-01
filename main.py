import cv2 as cv
import tracker as tracker_helper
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
    while True:
        success, frame = cap.read()
        display_frame = cv.resize(frame, None, fx = 0.5, fy = 0.5) # resizes the window frame to fit
        if not success:
            print("Could not read first frame")
            cap.release()
            cv.destroyAllWindows()
            exit()
        if tracking_started:
            track_success, bbox = tracker.update(display_frame) # update tracker
            if track_success:# draw rectangle
                x = int(bbox[0]) # have to type cast these values into ints because it may return decimal but cv.rectangle needs whole numbers for pixel position
                y = int(bbox[1])
                width = int(bbox[2])
                height = int(bbox[3])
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
            else:
                print("Tracking lost")
        cv.imshow("Bowling Video", display_frame)
        key = cv.waitKey(25)
        if key == ord("q"): # this will stop the loop
            break 

        if key == ord("s"): # this will allow me draw a box around the bowling ball when its in the correct frame
            bbox = cv.selectROI("Selecting ball", display_frame, True, True)
            cv.destroyWindow("Selecting ball") # closes the window that opened up to draw a box around the ball
            tracker = tracker_helper.create_tracker() # creates the tracker object
            tracker.init(display_frame, bbox) # initializes the tracker 
            tracking_started = True # will enter the if statement to update the tracker every frame

    cap.release() # closes the video file that opencv used
    cv.destroyAllWindows() # closes the window that showed the frames


main()
