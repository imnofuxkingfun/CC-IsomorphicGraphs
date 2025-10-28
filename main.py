import read_graphs
from nodes_edges import node_count_check, edge_count_check

file1 = open("graph1.txt", "r")
file2 = open("graph2.txt", "r")


graph1, graph2 = read_graphs(file1, file2)

graphsNotEqual = False

graphsNotEqual = node_count_check(graph1, graph2, graphsNotEqual)
graphsNotEqual = edge_count_check(graph1, graph2, graphsNotEqual)