import matplotlib.pyplot as plt
from PIL import ImageEnhance, Image
import numpy as np
import cv2
import easyocr
import regex as re


def text_detection(image):
    image_tmp = image.copy()
    # image preprocessing
    image_resized = cv2.resize(image, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_LINEAR)
    enhancer = ImageEnhance.Contrast(Image.fromarray(image_resized))
    enhanced_image = enhancer.enhance(2.0)
    enhanced_image = np.array(enhanced_image)

    filtered_text, text_coordinates = [], []
    reader = easyocr.Reader(['fr'])
    results = reader.readtext(enhanced_image)
    # Filter the results and keep only the texts that follow the label formats
    pattern = r'\b[A-Z](\d+|[A-Z]+)'
    for (bbox, text, prob) in results:
        if re.match(pattern, text):
            (tl, tr, br, bl) = bbox
            text_coordinates.append({"text": text, "center": (((tl[0] + br[0]) / 2) / 2, ((tl[1] + br[1]) / 2) / 2)})
            # cv2.rectangle expects integer coordinates (bbox are floats)
            tl = (int(tl[0] / 2), int(tl[1] / 2))
            br = (int(br[0] / 2), int(br[1] / 2))

            # Display the box, text, and probability of the text region in the image.
            cv2.rectangle(image_tmp, tl, br, (0, 0, 0), 1)
            cv2.putText(image_tmp, text, (tl[0], tl[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
            filtered_text.append((text, bbox))
    plt.imshow(image_tmp)
    plt.show()  # Added to ensure the image with bounding boxes is displayed

    return text_coordinates, filtered_text, image_tmp

