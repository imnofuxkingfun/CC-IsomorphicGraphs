#matrice de adicenta
def read_graphs(file1, file2):
    graph1 = []
    graph2 = []
    lines =  file1.readlines()
    for line in lines:
        graph1.append([int(x) for x in line.split()])
    lines =  file2.readlines()
    for line in lines:
        graph2.append([int(x) for x in line.split()])