from Circles.circles_detection import circles_detection
from Labels.labels_detection import text_detection
from Segments.segments_detection import segments_detection
from projetc_modules.Graphs.circle_label_association_1 import proposed_label_circle_mapping
from projetc_modules.Graphs.edges_construction import edges_construction
from projetc_modules.Graphs.isolated_nodes import isolated_nodes
import cv2
import os

input_dir = '../map_data'
threshold = 15

for filename in os.listdir(input_dir):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png', 'tiff')):
        print(filename)
        input_path = os.path.join(input_dir, filename)
        image = cv2.imread(input_path)

        if image is not None:
            # ______apply the circle detection function______
            circles_positions, radius, image_tmp = circles_detection(image)
            # save the proceessed image
            output_path = os.path.join('Circles/Results', filename)
            cv2.imwrite(output_path, image_tmp)

            # ______apply labels detection______
            text_coordinates, filtered_text, image_tmp = text_detection(image)
            # save the proceessed image
            output_path = os.path.join('Labels/Results', filename)
            cv2.imwrite(output_path, image_tmp)

            # ______apply segments detection______
            detected_lines, image_tmp = segments_detection(image)
            output_path = os.path.join('Segments/Results', filename)
            cv2.imwrite(output_path, image_tmp)

            # ______graph building (labels and circles association)______
            name_circle_mapping, G = proposed_label_circle_mapping(text_coordinates, circles_positions, image)

            # ______graph building (edges construction)______
            output_path = os.path.join('Graphs/Results', filename)
            G = edges_construction(detected_lines, name_circle_mapping, G, radius, image, output_path, threshold)

            # ______traitement des noeud isolés______
            output_path = os.path.join('Graphs/Results(isolated_nodes)', filename)
            isolated_nodes(G, name_circle_mapping, detected_lines, threshold, image, radius, output_path)

            print(f'Image {input_path} was processed and saved')

        else:
            print(f'Failed to load image : {filename}')
