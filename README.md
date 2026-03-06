# OpenCV Object Tracking

## Description
This project implements real-time object tracking using a webcam and OpenCV.

A region of interest (ROI) is selected manually, and the object is then tracked frame by frame using a visual tracking algorithm.

## Technologies
- Python
- OpenCV

## Features
- Webcam video capture
- Manual ROI selection
- Real-time object tracking
- Visual feedback for tracking success or failure

## How to Run
1. Install required libraries:
    pip install opencv-python

2. Run the script:
    python opencv_object_tracking.py

## Notes
Depending on your OpenCV version, object tracker creation may require:
- `opencv-python`
- or `opencv-contrib-python`

If the tracker is unavailable, install:
    pip install opencv-contrib-python

## Purpose
This project was developed to explore practical computer vision methods for dynamic object monitoring and tracking.

## Author
Yerzhan Sabyrzhanuly Esentayev
