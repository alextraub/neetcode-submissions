# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy

        n1, n2 = list1, list2
        while n1 and n2:
            use_n1 = n1.val < n2.val
            nxt = n1 if use_n1 else n2
            cur.next = nxt

            if use_n1:
                n1 = n1.next
            else:
                n2 = n2.next

            cur = cur.next
            cur.next = None
        
        remaining = n1 if n1 else n2
        cur.next = remaining



        res = dummy.next
        dummy.next = None
        return res