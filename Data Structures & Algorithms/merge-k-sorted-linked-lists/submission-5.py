# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 1 2 4
# 1 3 5
# 3 6
# 

class Solution:
    def mergeLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        h1, h2 = l1, l2
        while h1 and h2:
            if h1.val < h2.val:
                tail.next = h1
                tail = h1
                h1 = h1.next
            else:
                tail.next = h2
                tail = h2
                h2 = h2.next
            tail.next = None
        
        if h1:
            tail.next = h1
        if h2:
            tail.next = h2
        
        head = dummy.next
        dummy.next = None
        return head


    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
       
        dummy = ListNode()

        for i in range(len(lists)):
            dummy.next = self.mergeLists(dummy.next, lists[i])
        
        return dummy.next



        