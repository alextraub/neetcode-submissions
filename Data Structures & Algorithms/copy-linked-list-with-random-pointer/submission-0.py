"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        seen = {}

        cur = head
        dummy = Node(-1)
        tail = dummy

        while cur:
            node = seen[cur] if cur in seen else Node(cur.val)
            seen[cur] = node

            if not node.random and cur.random:
                random = seen[cur.random] if cur.random in seen else Node(cur.random.val)
                node.random = random
                seen[cur.random] = random
            
            tail.next = node
            tail = node
            cur = cur.next
        
        return dummy.next

