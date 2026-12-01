# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        carry = 0
        cur1, cur2 = l1, l2
        while cur1 or cur2:
            a = 0 if not cur1 else cur1.val
            b = 0 if not cur2 else cur2.val

            digit = a + b + carry
            if digit > 9:
                carry = digit // 10
                digit %= 10
            else:
                carry = 0
            
            tail.next = ListNode(digit)
            tail = tail.next
            if cur1:
                cur1 = cur1.next
            if cur2:
                cur2 = cur2.next
        
        if carry > 0:
            tail.next = ListNode(carry)

        return dummy.next