import cv2 as cv
def main():

    '''
    creates a object of VideoCapture and that object represents the video source that OpenCV will read from.
    The parameter can be a video file path or a camera number, like a webcam.
    '''
    cap = cv.VideoCapture("videos/test-shot.mov") 
    
    if not cap.isOpen():
        print("Video could not open")
main()
