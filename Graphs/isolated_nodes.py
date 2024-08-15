import numpy as np
from .plot_graph import plot_graph


def isolated_nodes(G, name_circle_mapping, detected_lines, threshold, image, radius, output_path):
    # nodes that have no edges connecting it to any other node (G.degree(node)== 0)
    isolated_nodes = [node for node in G.nodes() if G.degree(node) == 0]
    threshold2 = threshold + 2
    iteration = 0

    while len(isolated_nodes) != 0:
        threshold2 += 2
        iteration += 1
        # Identify and display the isolated nodes.
        isolated_nodes = [node for node in G.nodes() if G.degree(node) == 0]
        print("Circles without edges :", isolated_nodes)

        # Find node using its name
        for isolated_node in isolated_nodes:
            isolated_center = name_circle_mapping[isolated_node]

        for line in detected_lines:

            for isolated_node in isolated_nodes:
                isolated_center = name_circle_mapping[isolated_node]
                for name2, center2 in name_circle_mapping.items():
                    if isolated_node != name2:
                        segment_length = np.linalg.norm(np.array(isolated_center) - np.array(center2)) - 2 * radius

                        di1 = np.linalg.norm(np.array(line[0]) - np.array(isolated_center))
                        di2 = np.linalg.norm(np.array(line[1]) - np.array(center2))

                        if (di1 <= threshold2 and di2 <= threshold2) and (abs(np.linalg.norm(
                                np.array(line[0]) - np.array(line[1])) - segment_length) <= threshold2):
                            print("link found between :", isolated_node, " and ", name2)

                            G.add_edge(isolated_node, name2, incertitude=iteration)

    plot_graph(image, G, output_path)
