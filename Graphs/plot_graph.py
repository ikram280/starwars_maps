import networkx as nx
import matplotlib.pyplot as plt


def plot_graph(image, G, output_path):
    plt.figure(figsize=(image.shape[1] / 80, image.shape[0] / 80))
    plt.xlim(0, image.shape[1])
    plt.ylim(image.shape[0], 0)  # height of the (inverted) image
    pos = nx.get_node_attributes(G, 'pos')

    nx.draw(G, pos, node_size=50, node_color='skyblue')
    labels = {node: node for node in G.nodes()}
    # Create a dictionary of labels for the nodes to be labeled
    labels_to_draw = {node: label for node, label in labels.items() if type(label) != int}
    # Draw labels for the selected nodes
    nx.draw_networkx_labels(G, pos, labels_to_draw, font_size=6, font_color='black', verticalalignment='top',
                            horizontalalignment='left')

    # Save the figure as an image (if None do not save)
    if output_path is not None : plt.savefig(output_path, dpi=300)
    plt.show()

    return G
