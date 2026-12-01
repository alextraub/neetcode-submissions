class Graph:
    
    def __init__(self):
        self.adj: Dict[int, Set[int]] = dict()


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adj:
            self.adj[src] = set([dst])
        if dst not in  self.adj:
            self.adj[dst] = set()
        self.adj[src].add(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adj or dst not in self.adj or dst not in self.adj[src]:
            return False
        
        self.adj[src].remove(dst)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        if src not in self.adj or dst not in self.adj:
            return False
        visited = set()
        q = deque([src])

        while q:
            qLen = len(q)

            for _ in range(qLen):
                node = q.popleft()

                if node == dst:
                    return True
                if node in visited:
                    continue
                visited.add(node)

                for n in list(self.adj[node]):
                    q.append(n)
               
        return False

                


