# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodes = []

        cur = head

        while cur:
            nxt = cur.next
            cur.next = None
            nodes.append(cur)
            cur = nxt
        
        newHead = nodes[0]
        tail = newHead

        l, r = 1, len(nodes) - 1
        while l < r:
            nodes[r].next = nodes[l]
            tail.next = nodes[r]
            tail = nodes[l]
            l += 1
            r -= 1

        if l == r:
            tail.next = nodes[r]
