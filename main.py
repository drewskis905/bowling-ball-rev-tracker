import cv2 as cv
def main():

    '''
    creates a object of VideoCapture and that object represents the video source that OpenCV will read from.
    The parameter can be a video file path or a camera number, like a webcam.
    '''
    cap = cv.VideoCapture("videos/test-shot.mov") #creates an object
    
    if not cap.isOpened(): #.isOpen() is a method that comes with the cap object
        print("Video could not open")
        exit()

    while True:
        results = cap.read() # returns 2 values, (success, frame)
        success = results[0] # true is opencv successfully read a frame, false if it failed or reached the end of the video
        frame = results[1] # actual image/frame from video

        if not success:
            print("Could not read video.")
            break

        cv.imshow("Bowling video", frame) # will show a window of each frame of the bowling video
        cv.waitKey(25) # waits 25 milliseconds before showing the next frame
    
    cap.release() # closes the video file that opencv used
    cv.destroyAllWindows() # closes the window that showed the frames


main()
