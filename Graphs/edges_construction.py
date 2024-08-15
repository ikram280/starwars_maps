import numpy as np
from .plot_graph import plot_graph


def edges_construction(detected_lines, name_circle_mapping, G, radius, image, output_path, threshold):
    threshold1 = threshold

    for line in detected_lines:
        # get the coordinates of the line endpoints
        x1, y1 = line[0]
        x2, y2 = line[1]

        # For each combination of two circles
        for name1, center1 in name_circle_mapping.items():
            for name2, center2 in name_circle_mapping.items():
                if name1 != name2:  # Do not compare a circle with itself.
                    segment_length = np.linalg.norm(np.array(center1) - np.array(center2)) - 2 * radius
                    # Calculate the distances between the line endpoints and the circle centers
                    di1 = np.linalg.norm(np.array(line[0]) - np.array(center1))
                    di2 = np.linalg.norm(np.array(line[1]) - np.array(center2))
                    # If one endpoint of the line is close to circle i and the other endpoint is close to circle j.
                    if (di1 <= threshold1 and di2 <= threshold1) and (
                            abs(np.linalg.norm(np.array(line[0]) - np.array(line[1])) - segment_length) <= threshold1):
                        print("Link found between:", name1, "and", name2)
                        if not G.has_edge(name1, name2):
                            G.add_edge(name1, name2, incertitude=0)  # Initialize the uncertainty to zero

    plot_graph(image, G, output_path)
    return G
