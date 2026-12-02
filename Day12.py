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
