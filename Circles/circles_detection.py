import cv2
import numpy as np


def circles_detection(image):
    image_tmp = image.copy()

    # Convert the image to HSV color space.
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define the HSV value range for red
    lower_red = np.array([0, 100, 150])
    upper_red = np.array([0, 255, 255])

    # Create a mask for the red pixels in the image
    mask = cv2.inRange(hsv, lower_red, upper_red)

    # Eliminate noise
    kernel = np.ones((5, 5), np.uint8)
    opening = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    # Find the contours of the red areas in the image
    contours, _ = cv2.findContours(opening, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    circles_positions, circles_radius = [], []

    # Draw circles around the contours that are circular
    for contour in contours:
        # Approximate the contour to obtain the minimal number of points representing the shape
        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.01 * perimeter, True)

        # Check if the contour is approximately circular
        if len(approx) >= 4:
            # Obtain the center and radius of the fitted circle
            (x, y), radius = cv2.minEnclosingCircle(contour)
            center = (int(x), int(y))
            radius = int(radius)
            circles_positions.append(center)
            circles_radius.append(radius)
            # Draw the circle on the original image
            cv2.circle(image_tmp, (int(x), int(y)), radius, (0, 255, 0), 2)
            # plt.imshow(image_tmp)

    radius = np.array(circles_radius).mean() if circles_radius else 0

    return circles_positions, radius, image_tmp
