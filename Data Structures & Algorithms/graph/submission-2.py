class Graph:
    
    def __init__(self):
        self.adj = defaultdict(set)


    def addEdge(self, src: int, dst: int) -> None:
        self.adj[src].add(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if dst not in self.adj[src]:
            return False
        self.adj[src].remove(dst)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        q = deque([src])
        visited = set()
        visited.add(src)

        while q:
            L = len(q)
            for _ in range(L):
                n = q.popleft()
                if n == dst:
                    return True
                for node in self.adj[n]:
                    if node not in visited:
                        visited.add(node)
                        q.append(node)

        return False
