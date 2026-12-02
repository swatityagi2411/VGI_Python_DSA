#______________Graphs_____________________________________#

class Graph:
    def __init__(self):
        self.graph={}
    #Add vertex function
    def addVertex(self,vertex):
        if vertex not in self.graph:
            self.graph[vertex]=[]
    # Add edges function

    def addEdges(self,u,v):
        self.addVertex(u)
        self.addvertex(v)
        self.graph[u].append(v)
        self.graph[v].append(u)
    
    def printGraph(self):
        for vertex in self.graph:
            print(vertex,'->'self.graph[vertex])
g=Graph()
g.addEdges('A','B')
g.addEdges('A','C')
g.addEdges('B','D')

#__________ for Directed Graphs__________________
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

def bfs(graph, start):

    visited = {start}
    queue = deque([start])

    while queue:

        vertex = queue.popleft()
        print(vertex, end=" ")

        for neighbour in graph[vertex]:

            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)


bfs(graph, 'A')



def dfs(graph, vertex, visited):

    visited.add(vertex)
    print(vertex, end=" ")

    for neighbour in graph[vertex]:

        if neighbour not in visited:
            dfs(graph, neighbour, visited)


visited = set()
dfs(graph, 'A', visited)


#______________________________Matrix implementation__________________________________#

class Graph:
    def __init__(self,vertices):
        self.vertices=vertices
        self.matrix=[
            [for in range of vertices]
        ]

