# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minHeap = []
        dummy = ListNode()
        tail = dummy

        for i, node in enumerate(lists):
            if not node:
                continue
            
            minHeap.append((node.val, i, node))
        heapq.heapify(minHeap)

        while minHeap:
            _, i, node = heapq.heappop(minHeap)
            nxt = node.next
            node.next = None

            tail.next = node
            tail = node
        
            if nxt:
                heapq.heappush(minHeap, (nxt.val, i, nxt))
        
        return dummy.next
