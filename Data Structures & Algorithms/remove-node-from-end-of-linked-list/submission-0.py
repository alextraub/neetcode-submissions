# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None
        
        nodes = []
        cur = head

        while cur:
            nodes.append(cur)
            cur = cur.next
        
        if n == 1:
            nodes[len(nodes) - 2].next = None
            return head
        
        if n == len(nodes):
            newHead = head.next
            head.next = None
            return newHead
        
        prev = nodes[len(nodes) - n - 1]
        node = prev.next
        nxt = node.next

        node.next = None
        prev.next = nxt

        return head
        

