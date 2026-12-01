# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 1 2 3 4 5
# 1 2 3 4
# 2 3 4 5

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        q = deque()

        cur = head
        sz = 0

        while cur:
            if len(q) == n + 1:
                q.popleft()
            q.append(cur)
            cur = cur.next
            sz += 1
        
        if n == sz:
            return head.next

        nxt = None if len(q) < 3 else q[2]
        q[0].next = nxt
        
        
        return head