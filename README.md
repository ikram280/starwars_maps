# Project Name: A Graph-Based Representation of Wastewater Maps

## Overview 
This project is focused on the automatic extraction of wastewater network architecture and graph representation from geographical maps. The inputs are the images of the maps of different regions of Montpellier, and the output is the graph extracted.

## Project Structure
The project is organized into several modules, each serving a specific purpose:

### 1. `Circles/`
This module contains the functions related to detecting the manholes, which are represented as circles in the network, as well as the results.

### 2. `Labels/`
This module is responsible for detecting and filtering the manholes' identifiers.

### 3. `Segments/`
This module contains the code responsible for detecting the pipes that connect the manholes, which are represented by segments.

### 4. `Graphs/`
This module contains the different methods and steps for building the graphs using the detected components. It starts by associating labels to circles using two approaches ('circle_label_association_1.py' and 'circle_label_association_2.py'). The second step is the construction of the edges using the detected lines, which is done in 'edges_construction.py'. Finally, the results are improved by handling the isolated nodes.
