class ListNode:
    def __init__(self, val = 0) -> None:
        self.val = val
        self.next: Optional[ListNode] = None

class LinkedList:
    def __init__(self):
        self.internal_head = ListNode()
        self.internal_tail = ListNode()
        self.size = 0

    
    def get(self, index: int) -> int:
        if index >= self.size:
            return -1

        cur = self.internal_head.next

        for _ in range(index):
            cur = cur.next
        
        return cur.val
        

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.internal_head.next
        self.internal_head.next = new_node
        self.size += 1

    def insertTail(self, val: int) -> None:
        cur = self.internal_head

        while cur.next:
            cur = cur.next
        
        new_node = ListNode(val)
        cur.next = new_node
        self.size += 1

    def remove(self, index: int) -> bool:
        if index >= self.size:
            return False

        prev = self.internal_head

        for _ in range(index):
            prev = prev.next
        prev.next = prev.next.next
        
        self.size -= 1
        return True

    def getValues(self) -> List[int]:
        res = [0] * self.size

        cur = self.internal_head.next

        for i in range(self.size):
            res[i] = cur.val
            cur = cur.next
        
        return res

        
