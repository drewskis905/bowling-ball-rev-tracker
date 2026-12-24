import cv2 as cv
import numpy as np
import trajectory

NUM_BOARDS = 39 # number of lane boards
BOARD_WIDTH = 5 # width of each board in pixels
LANE_WIDTH = NUM_BOARDS * BOARD_WIDTH # total width in pixels
LANE_HEIGHT = 840 # total height in pixels

# wood color on the lane
LIGHT_WOOD = (170, 210, 235)
DARK_WOOD = (150, 195, 225)

GUTTER_WIDTH = 40
GUTTER_COLOR = (55, 45, 35)

ARROW_COLOR = (45, 45, 45)

DOT_COLOR = (45, 45, 45)
DOT_RADIUS = 2

LANE_LENGTH_FT = 60
DOT_DISTANCE_FT = 8

RANGE_MARKER_COLOR = (60, 75, 95)

FOUL_LINE_COLOR = (35, 35, 35)
FOUL_LINE_THICKNESS = 3

APPROACH_HEIGHT = 30

def board_to_pixel(board):
    """
    converts a bowling board number into
    its horizontal pixel coordinate
    """

    return (NUM_BOARDS - board) * BOARD_WIDTH + BOARD_WIDTH // 2

def distance_to_pixel(distance_ft):
    """
    converts distance from the foul line in feet
    into a vertical pixel coordinate
    """

    return round((LANE_HEIGHT - 1) * (1 - distance_ft / LANE_LENGTH_FT))

def create_lane():
    """
    Generates a digital bowling lane with
    39 alternating wooden boards.
    """
    # creates a blank image as a 3-D numpy array (840, 195, 3)
    """
    840 - number of pixel rows
    195 - number of pixel columns
    3 - blue, green and red color channels
    """
    lane = np.zeros((LANE_HEIGHT, LANE_WIDTH, 3), dtype=np.uint8) 

    for i in range(NUM_BOARDS):

        # calculate each boards position
        x_start = i * BOARD_WIDTH
        x_end = x_start + BOARD_WIDTH - 1

        if i % 2 == 0:
            color = LIGHT_WOOD
        else:
            color = DARK_WOOD

        # draws the boards
        cv.rectangle(lane, (x_start, 0),
                     (x_end, LANE_HEIGHT - 1), color, -1)

    return lane

def add_gutters(lane):
    """
    adds gutters to both sides of the bowling lane
    """

    # cv.copyMakeBorder(source, top, bottom, left, right, border type, value) allows us to add extra pixels around an existing image
    #
    lane_with_gutters = cv.copyMakeBorder(lane, 0, 0, GUTTER_WIDTH, GUTTER_WIDTH, cv.BORDER_CONSTANT, value = GUTTER_COLOR)

    return lane_with_gutters

def draw_arrows(lane):
    """
    draws seven targeting arrows in a staggered formation
    """

    for board in range(5, 36, 5): # iterates 5, 10, 15, 20, 25, 30, 35

        x = board_to_pixel(board) # determines where the arrows are place horizontally across the lane

        """
        Center arrow is approx. 15 feet from foul line. Meaning that is 1/4 or 25%
        of the lane. But since opencv starts counting pixels from the top, we do 3/4.
        That is why we multiply the lane height by 3/4. Since board 20 is our center
        arrow, abs(board - 20) lets us determine how far each arrow is from the center.
        and multply by 2 helps with the verical offset allowing to stagger the arrows
        """
        y = LANE_HEIGHT * 3 // 4 + abs(board - 20) * 2 # height of the arrows

        """
        defining three vertices:
        * top point
        * bottom left point
        * bottom right point
        """
        triangle = np.array([
            [x, y],
            [x - 2, y + 8],
            [x + 2, y + 8]
        ], dtype=np.int32)

        cv.fillConvexPoly(lane, triangle, ARROW_COLOR) # adds the color the triangle on the lane

def draw_dots(lane):
    """
    draws ten targeting dots on the bowling lane
    """

    dot_boards = [3, 5, 8, 11, 14, 26, 29, 32, 35, 37]

    y = distance_to_pixel(DOT_DISTANCE_FT)

    for board in dot_boards:
        x = board_to_pixel(board)

        cv.circle(lane, (x, y), DOT_RADIUS, DOT_COLOR, -1)

def draw_range_markers(lane):
    """
    draws four downlane range markers
    """

    markers = [
        (10, 40, 43), # outer right (board, start distance in feet, end distance in feet)
        (15, 34, 37), # inner right
        (25, 34, 37), # inner left
        (30, 40, 43)  # outer left
    ]

    for board, start_ft, end_ft in markers:

        x = board_to_pixel(board)

        y_top = distance_to_pixel(end_ft)
        y_bottom = distance_to_pixel(start_ft)

        cv.rectangle(lane, (x - 2, y_top), (x + 2, y_bottom), RANGE_MARKER_COLOR, -1)

def draw_foul_line(lane):
    """
    draws the foul line at the bottom of the lane
    """

    y = distance_to_pixel(0)

    cv.rectangle(lane, (0, y - FOUL_LINE_THICKNESS + 1), (LANE_WIDTH - 1, y), FOUL_LINE_COLOR, -1)

def add_approach(lane):
    """
    adds a wooden approach section below the foul line
    with seven positioning dots
    """

    lane_with_approach = cv.copyMakeBorder(lane, 0, APPROACH_HEIGHT, 0, 0, cv.BORDER_CONSTANT, value = LIGHT_WOOD)

    y = LANE_HEIGHT + APPROACH_HEIGHT // 6

    for board in range(5, 36, 5):

        x = GUTTER_WIDTH + board_to_pixel(board) # need to account for the gutter_width

        radius = 3 if board == 20 else DOT_RADIUS # if its the center dot, make it slightly larger then the rest

        cv.circle(lane_with_approach, (x, y), radius, DOT_COLOR, -1)

    return lane_with_approach

def draw_shot(lane, shot):
    """
    converts bowling board positions and distances
    into pixel coordinates and draws the ball's path
    """

    pixel_points = []

    for board, distance_ft in shot:

        # converts one coordinate system to another
        x = round(board_to_pixel(board))
        y = distance_to_pixel(distance_ft)

        pixel_points.append((x, y))

    trajectory.draw_trajectory(lane, pixel_points)

if __name__ == "__main__":
    lane = create_lane()

    draw_arrows(lane)
    draw_dots(lane)
    draw_range_markers(lane)
    draw_foul_line(lane)

    simulated_shot = [
        (25, 0),
        (19, 15),
        (13, 30),
        (10, 38),
        (9, 43),
        (10, 48),
        (13, 54),
        (17, 60)
    ]

    draw_shot(lane, simulated_shot)

    lane = add_gutters(lane)
    lane = add_approach(lane)

    cv.imshow("Digital Bowling Lane", lane)

    cv.waitKey(0)

    cv.destroyAllWindows()