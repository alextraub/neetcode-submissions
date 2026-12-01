class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n == 0: return True

        adj = { i: [] for i in range(n) }

        for a, b in edges:
            if a == b: return False
            adj[a].append(b)
            adj[b].append(a)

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