import cv2
import numpy as np

# Read video file
new_capture = cv2.VideoCapture("fun.mp4")

# Check if the file opened successfully
if not new_capture.isOpened():
    print("Error: Could not open the video file")
    exit()

# Reading the video until complete
while new_capture.isOpened():
    ret, frame = new_capture.read()
    if ret:
        cv2.imshow("Frame", frame)

        # Press 'q' to quit
        if cv2.waitKey(25) & 0xFF == ord("q"):
            break
    else:
        break

# Release when everything is completed
new_capture.release()
cv2.destroyAllWindows()
