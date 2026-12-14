# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]):
        prev = None
        cur = head

        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        
        return (prev, head)

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if k == 1:
            return head
        
        groups = []
        cur = head
        sz = 0

        while cur:
            if sz % k == 0:
                groups.append(cur)
            
            if sz > 0 and (sz + 1) % k == 0:
                nxt = cur.next
                cur.next = None
                cur = nxt
            else:
                cur = cur.next

            sz += 1
        
        dummy = ListNode()
        tail = dummy

        for group in groups[:len(groups) - 1]:
            start, end = self.reverseList(group)
            tail.next = start
            tail = end
        
        if len(groups) > 0 and sz % k != 0:
            tail.next = groups[-1]
        elif len(groups) > 0:
            tail.next, _ = self.reverseList(groups[-1])
        
        return dummy.next



