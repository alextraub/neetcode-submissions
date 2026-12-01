# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []
        cur = head
        
        while cur:
            nodes.append(cur)
            cur = cur.next
        
        if n == 1 and len(nodes) == 1:
            return None
        
        if n == len(nodes):
            nodes[0].next = None
            return nodes[1]
        
        prev = nodes[len(nodes) - n - 1]

        if n == 1:
            prev.next = None
        else:
            node = prev.next
            prev.next = node.next
            node.next = None
        
        return head

        
