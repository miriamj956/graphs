class Graph():
    def __init__(self, size):
        self.size = size
        self.adj = []
        for i in range(size):
            self.adj.append([])
        print(self.adj)

    def create_edge(self, x, y):
        self.adj[x].append(y)
        self.adj[y].append(x)
        print(self.adj)

    def bfs(self, source):
        


g1 = Graph(5)
g1.create_edge(4,2)
g1.create_edge(2,1)
g1.create_edge(1,3)
g1.create_edge(3,4)

