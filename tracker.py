import cv2 as cv

def create_tracker(frame, bbox):
    """
    creates and initializes a CSRT tracker
    using the selected bounding box
    """

    tracker = cv.TrackerCSRT_create() # creates the tracker object
    tracker.init(frame, bbox) # initializes the tracker

    return tracker

def update_tracker(tracker, frame):
    """
    updates the tracker and returns the bounding
    box coordinates if tracking is successful
    """

    success, bbox = tracker.update(frame)

    if success:
        """
        Maps each index of bbox to each variable. Have to type cast these
        values into ints because it may return decimal but cv.rectangle
        needs whole numbers for pixel position
        """
        x, y, width, height = map(int, bbox)
        return x, y, width, height

    return None