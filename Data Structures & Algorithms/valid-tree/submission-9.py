class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = { i: set() for i in range(n) }

        for u, v in edges:
            if u == v: return False
            adj[u].add(v)
            adj[v].add(u)

        visited = set()

        def dfs(i, prev):
            if i in visited: return False

            visited.add(i)
            for j in adj[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            return True

        
        return dfs(0, -1) and len(visited) == n