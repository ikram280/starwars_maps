import numpy as np
import networkx as nx
from .plot_graph import plot_graph

# This is the first approach for circle label association
def proposed_label_circle_mapping(text_coordinates, circles_positions, image):
    name_circle_mapping = {}
    used_centers = []  # List to keep track of used centers
    circles_positions_tmp = circles_positions.copy()

    for name_data in text_coordinates:
        name = name_data["text"]
        name_pos = name_data["center"]
        min_distance = float('inf')
        nearest_center = None
        for center in circles_positions_tmp:
            # Ignore this center if it has already been assigned.
            if center in used_centers:
                continue
            distance = np.sqrt((name_pos[0] - center[0]) ** 2 + (name_pos[1] - center[1]) ** 2)

            if distance < min_distance:
                min_distance = distance
                nearest_center = center

        # Associate the name with the nearest circle center
        if nearest_center is not None:
            # print(nearest_center)
            name_circle_mapping[name] = nearest_center
            circles_positions_tmp.remove(nearest_center)
            # Add this center to the set of assigned centers
            used_centers.append(nearest_center)

    for i, el in enumerate(circles_positions_tmp):
        name_circle_mapping.update({i: el})

    G = nx.Graph()
    for i, (name, center) in enumerate(name_circle_mapping.items()):
        G.add_node(name, pos=center)

    # plot the graph
    G = plot_graph(image, G, None)  # the second parameter to specify whether to save the graph as an image or not

    return name_circle_mapping, G
