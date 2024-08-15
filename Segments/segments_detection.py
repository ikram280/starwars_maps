import random
import numpy as np
import cv2


def segments_detection(image):

    image_tmp=image.copy()
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower_green = np.array([40, 40, 40])
    upper_green = np.array([70, 255, 255])

    mask = cv2.inRange(hsv, lower_green, upper_green)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    detected_lines = []

    for i, contour in enumerate(contours):
        # Get the coordinates of the contour's endpoints
        leftmost = tuple(contour[contour[:,:,0].argmin()][0])
        rightmost = tuple(contour[contour[:,:,0].argmax()][0])
        topmost = tuple(contour[contour[:,:,1].argmin()][0])
        bottommost = tuple(contour[contour[:,:,1].argmax()][0])

        # Draw horizontal and vertical lines within the contour area
        cv2.line(image_tmp, leftmost, rightmost, (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)), 2)
        cv2.line(image_tmp, bottommost, topmost, (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)), 2)
        detected_lines.append((leftmost,rightmost))

    # plot the detected lines in the image
    # plt.imshow(image_tmp)

    return detected_lines, image_tmp
