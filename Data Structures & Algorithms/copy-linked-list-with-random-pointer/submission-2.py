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
        dummy = Node(-1)
        tail = dummy
        nodes = {}
        cur = head

        while cur:
            if cur not in nodes:
                nodes[cur] = Node(cur.val)
            
            if cur.random and cur.random not in nodes:
                nodes[cur.random] = Node(cur.random.val)

            if cur.random:
                nodes[cur].random = nodes[cur.random]

            tail.next = nodes[cur]
            tail = tail.next
            cur = cur.next
            
        return dummy.next


        