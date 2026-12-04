"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        mapping = dict()
        
        def dfs(cur: Optional['Node']):
            if not cur:
                return None
            
            if cur in mapping:
                return mapping[cur]
            
            new_node = Node(cur.val)
            mapping[cur] = new_node

            for neighbor in cur.neighbors:
                if neighbor in mapping:
                    new_node.neighbors.append(mapping[neighbor])
                    continue
                
                new_node.neighbors.append(dfs(neighbor))
            
            return new_node
        
        return dfs(node)
            
