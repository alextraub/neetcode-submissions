

class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = {}
        for i in range(n):
            adj[i] = []
        for u, v in edges:
            adj[u].append(v)
        
        res = []
        visited = set()
        visiting = set()


        def dfs(src):
            if src in visited:
                return True
            if src in visiting:
                return False
            visiting.add(src)

            for neighbor in adj[src]:
                if not dfs(neighbor):
                    return False
            
            visited.add(src)
            visiting.remove(src)
            res.append(src)
            return True

        for i in range(n):
            if not dfs(i):
                return []

        return res[::-1]

