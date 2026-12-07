
#______________________Connected Componenets___________________________________#
from collections import deque

def build(n,edges):
    adj=[[]for i in range(n)]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj

def connected_component(n,adj):
    visited=[False]*n
    components=[]

    for s in range n:
        if visited[s]:
            continue
        comp=[]
        q=deque([s])
        visited[s]:true

        while q:
            u=q.popleft()
            comp.append(u)
            for v in adj[u]:
                if not in visited[v]:
                    q.append(v)


#--------------------------------Cycle Detection---------------------------------------#
def cycle_bfs(n,adj):
    visited=[False]*n
    for s in range n:
        if visited[s]:
            continue:

        q=deque([s,-1])
        visited[s]=True

        while q:
            u,parent=q.popleft()
            for v in adj[u]:
                if not visited[v]:
                    visited[v]=True
                    q.append(v,u)

                elif v!=parent:
                    return True

    return False                    

#----------------------------Dijkastra's Alg0------------------
"""
06 - Dijkstra's Shortest Path (non-negative weights)

Weighted directed graph:
    A --4--> B
    A --1--> C
    C --2--> B
    B --1--> D
    C --5--> D

Idea: always expand the vertex with the SMALLEST known distance.
Python's heapq is a min-heap -> perfect priority queue.
Time: O((V + E) log V)

Does NOT work with negative edge weights (use Bellman-Ford instead).
Run:  python 06_dijkstra.py
"""
import heapq


def dijkstra(graph, src):
    dist = {v: float("inf") for v in graph}
    parent = {v: None for v in graph}
    dist[src] = 0
    pq = [(0, src)]                     # (distance, vertex)
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:                 # stale entry -> skip
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:            # relaxation
                dist[v] = nd
                parent[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, parent


def get_path(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    dist, parent = dijkstra(graph, "A")
    for v in graph:
        print(f"A -> {v}: dist = {dist[v]:>2}, path = {' -> '.join(get_path(parent, v))}")

    assert dist == {"A": 0, "B": 3, "C": 1, "D": 4}
    assert get_path(parent, "D") == ["A", "C", "B", "D"]
    print("\nAll checks passed.")

    

