# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        q = deque()

        cur = head
        while cur:
            q.append(cur)
            cur = cur.next
        
        if not q:
            return None

        tail = q.popleft()
       

        while q:
            tail.next = q.pop()
            tail = tail.next

            if q:
                tail.next = q.popleft()
                tail = tail.next
            tail.next = None
