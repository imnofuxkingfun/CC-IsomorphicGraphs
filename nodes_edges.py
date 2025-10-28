def node_count_check(graph1, graph2, graphsNotEqual):
    if len(graph1) != len(graph2): #node count check
        graphsNotEqual = True
    return graphsNotEqual

def edge_count_check(graph1, graph2, graphsNotEqual):
    if graphsNotEqual == True:
        return graphsNotEqual
    #edge count check
    edgeCount1 = 0
    for i in range(len(graph1)):
        for j in range(len(graph1)):
            if graph1[i][j] == 1:
                edgeCount1 += 1

    edgeCount2 = 0
    for i in range(len(graph2)):
        for j in range(len(graph2)):
            if graph2[i][j] == 1:
                edgeCount2 += 1

    if edgeCount1 != edgeCount2:
        graphsNotEqual = True
    return graphsNotEqual