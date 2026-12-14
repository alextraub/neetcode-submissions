class ListNode:
    def __init__(self) -> None:
        self.next: Optional['ListNode'] = None

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow1 = slow2 = fast = 0

        # Break when slow1 reaches a cycle
        while True:
            slow1 = nums[slow1]
            fast = nums[nums[fast]]

            if slow1 == fast:
                break
        
        # advance slow2 and slow1 until the are the same to identify the node causing the cycle
        while True:
            slow1 = nums[slow1]
            slow2 = nums[slow2]

            if slow1 == slow2:
                return slow1