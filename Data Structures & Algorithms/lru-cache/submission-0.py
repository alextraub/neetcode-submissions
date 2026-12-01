class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
    
    def unlink(self):
        prev, nxt = self.prev, self.next
        self.prev = self.next = None
        if prev:
            prev.next = nxt

        if nxt:
            nxt.prev = prev

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.size = 0
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def insert_node(self, node: Node) -> None:
        orig_first_node = self.head.next
        node.prev = self.head
        node.next = orig_first_node
        orig_first_node.prev = node
        self.head.next = node

    def get_node(self, key: int) -> Optional[Node]:
        if key not in self.cache:
            return None
        
        node = self.cache[key]
        node.unlink()
        self.insert_node(node)
        return node


    def get(self, key: int) -> int:
        node = self.get_node(key)
        if node:
            return node.val

        return -1


    def put(self, key: int, value: int) -> None:
        node = self.get_node(key)
        if node:
            node.val = value
            return
        
        node = Node(key, value)
        self.cache[key] = node
        self.insert_node(node)
        self.size += 1
        
        if self.size > self.capacity:
            evicted = self.tail.prev
            evicted.unlink()
            del self.cache[evicted.key]
            self.size -= 1

        
