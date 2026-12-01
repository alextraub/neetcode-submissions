# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head: Optional[ListNode]):
        prev = None
        cur = head

        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        return prev, head

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        cur = head
        while cur:
            groupHead = cur
            groupTail = groupHead
            n = 1
            
            while n < k and groupTail.next:
                n += 1
                groupTail = groupTail.next
                
            if n < k:
                tail.next = groupHead
                break
            
            tmp = groupTail.next
            groupTail.next = None
            
            revH, revT = self.reverse(groupHead)
            tail.next = revH
            tail = revT
            cur = tmp

        return dummy.next