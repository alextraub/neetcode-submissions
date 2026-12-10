class ListNode:
    def __init__(self, key: int, value: int) -> None:
        self.prev: Optional['ListNode'] = None
        self.next: Optional['ListNode'] = None
        self.key, self.value = key, value

    def removeSelf(self) -> ListNode:
        prev, nxt = self.prev, self.next
        if prev:
            self.prev.next = nxt
        if nxt:
            self.next.prev = prev
        
        self.prev = self.next = None
        return self
    
    def insertBefore(self, node: ListNode):
        prev = self.prev
        if prev:
            prev.next = node
        node.prev = prev
        self.prev = node
        node.next = self
    
    def insertAfter(self, node: ListNode):
        nxt = self.next
        if nxt:
            nxt.prev = node
        node.next = nxt
        self.next = node
        node.prev = self

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: Dict[int, ListNode] = dict()
        self.head = ListNode(-1, -1)
        self.tail = ListNode(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _get_node(self, key: int) -> Optional[ListNode]:
        if key not in self.cache:
            return None

        node = self.cache[key].removeSelf()
        self.head.insertAfter(node)
        return node


    def get(self, key: int) -> int:
        res = self._get_node(key)
        return -1 if not res else res.value

    def put(self, key: int, value: int) -> None:
        node = self._get_node(key)
        if node:
            node.value = value
            return
        
        if len(self.cache) == self.capacity:
            removed = self.tail.prev.removeSelf()
            del self.cache[removed.key]
        
        node = ListNode(key, value)
        self.head.insertAfter(node)
        self.cache[key] = node

