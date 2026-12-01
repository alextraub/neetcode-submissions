import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        res = {}
        for i in range(n):
            res[i] = -1
        visited = set()

        for u, v, w in edges:
            adj[u].append([v, w])
        
        pq = [(0, src)]

        while pq:
            w1, v1 = heapq.heappop(pq)
            if v1 in visited:
                continue
            visited.add(v1)
            res[v1] = w1

            for v2, w2 in adj[v1]:
                heapq.heappush(pq, (w1 + w2, v2))


        return res
