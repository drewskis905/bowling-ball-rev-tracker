# bowling-ball-rev-tracker
A computer vision project that calculates the rev rate of a bowling ball from video.

## Project Overview

Bowling ball Rev Tracker is a python computer vision porject that calculates the rev rate of of a bowling ball from a recorded video.
The goal is ot allow a user to record themselves bowling, upload the video, and have the software calculate how many revolutions per
minute, or RPM, the bowling ball is rotating as it travels down the lane.

## Project Inspiration

Many don't have the technology to find their rev rate so they manually have to find it by placing a piece of tape on the bowling ball,
record the shot in slow motion, and count how many times the tape rotates around the ball. This project is designed to automate that
process. The software will use macchine learning to detect the bowling ball in the video. Once the ball is detected, the program will
track a visible marker on the ball, such as a piece of tape, to count the number of revolutions. The program will then use the number
of revolutions and the amount of time tracked to calculate the ball's rev rate in RPM. 

## How It Works

The planned process is:

1. The user records a bowling ball shot using an iphone or camera that has a slomo feature.
2. The video is uploaded into the program.
3. A machine learning model detects the bowling bowling ball in each frame.
4. The program tracks the bowling ball as it moves down the lane.
5. A visible marker on the ball is tracked to count rotations.
6. The software calculates the rev rate using the formula: RPM = (number of rev/ time in seconds) * 60)

## Technologies

* Python
* OpenCV
* NumPy
* Machine learning object detection
* iPhone slow-motion video


