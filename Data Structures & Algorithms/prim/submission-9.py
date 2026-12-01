import heapq

class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)

        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])

        visited = set()
        visited.add(0)
        pq = []

        for neighbor, w in adj[0]:
            heapq.heappush(pq, (w, 0, neighbor))

        res = 0
        while len(visited) < n:
            if not pq:
                return -1
            
            w, n1, n2 = heapq.heappop(pq)
            if n2 in visited:
                continue
            
            res += w
            visited.add(n2)

            for n3, w in adj[n2]:
                if n3 in visited:
                    continue
                heapq.heappush(pq, (w, n2, n3))

        

        return res