"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        lookup = {}

        q = deque([node])

        while q:
            cur = q.popleft()

            for n in cur.neighbors:
                if n not in lookup:
                    q.append(n)
            
            lookup[cur] = Node(cur.val)
        
        for orig, copy in lookup.items():
            copy.neighbors = [lookup[neighbor] for neighbor in orig.neighbors]
        
        return lookup[node]

            
