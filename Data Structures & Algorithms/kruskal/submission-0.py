import heapq

class UnionFind:
    def __init__(self, n):
        self.rank = [0] * n
        self.par = [i for i in range(n)]
    
    def find(self, x):
        p = self.par[x]
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p
    
    def union(self, x, y):
        p1, p2 = self.find(x), self.find(y)

        if p1 == p2:
            return False

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2
        else:
            self.par[p2] = p1
            self.rank[p1] += 1
        return True

class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        minHeap = []
        for u, v, w in edges:
            heapq.heappush(minHeap, [w, u, v])

        uf = UnionFind(n)
        res = 0
        steps = 0

        while steps < n - 1:
            if not minHeap:
                return -1

            w, n1, n2 = heapq.heappop(minHeap)

            if not uf.union(n1, n2):
                continue
            res += w
            steps += 1

        return res
