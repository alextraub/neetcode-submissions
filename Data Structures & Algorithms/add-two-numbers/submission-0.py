# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = ListNode()
        tail = dummy

        h1, h2 = l1, l2
        while h1 or h2:
            a, b = 0 if not h1 else h1.val, 0 if not h2 else h2.val
            total = a + b + carry
            node, carry = ListNode(total % 10), total // 10

            if h1:
                h1 = h1.next
            if h2:
                h2 = h2.next
            tail.next = node
            tail = node

        if carry > 0:
            tail.next = ListNode(carry)


        return dummy.next

