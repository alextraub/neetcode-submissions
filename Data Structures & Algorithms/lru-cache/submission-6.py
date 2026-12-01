class ListNode:
    def __init__(self, key: int, prev = None, next = None, val = 0) -> None:
        self.key = key
        self.prev: ListNode = prev
        self.next: ListNode = next
        self.val = val

class LinkedList:
    def __init__(self) -> None:
        self.size = 0
        self.head = ListNode(-1)
        self.tail = ListNode(-1)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _add_first_node(self, node: ListNode) -> None:
        self.head.next = node
        node.prev = self.head
        self.tail.prev = node
        node.next = self.tail

    def append(self, node: ListNode) -> None:
        if self.size == 0: 
            self._add_first_node(node)
        else:
            prev = self.tail.prev

            prev.next = node
            node.prev = prev

            node.next = self.tail
            self.tail.prev = node
        self.size += 1
    
    def append_left(self, node: ListNode) -> None:
        if self.size == 0:
            self._add_first_node(node)
        else:
            next = self.head.next

            self.head.next = node
            node.prev = self.head

            node.next = next
            next.prev = node
        
        self.size += 1

    def _remove_only_node(self) -> ListNode:
        node = self.head.next
        node.prev = node.next = None

        self.head.next = self.tail
        self.tail.prev = self.head

        return node


    def pop(self) -> ListNode:
        if self.size == 0:
            return None
        
        node = None
        if self.size == 1:
            node = self._remove_only_node() 
        else:
            node = self.tail.prev
            prev = node.prev

            node.next = node.prev = None

            prev.next = self.tail
            self.tail.prev = prev
        self.size -= 1

        return node

        

    def pop_left(self) -> ListNode:
        if self.size == 0:
            return None
        
        node = None
        if self.size == 1:
            node = self._remove_only_node() 
        else:
            node = self.head.next
            next = node.next

            node.next = node.prev = None

            next.prev = self.head
            self.head.next = next
        self.size -= 1
        
        return node


    def remove(self, node: ListNode) -> ListNode:
        if node.prev == self.head:
            return self.pop_left()
        if node.next == self.tail:
            return self.pop()
        
        prev = node.prev
        next = node.next

        prev.next = next
        next.prev = prev

        node.next = node.prev = None
        self.size -= 1
        return node

class LRUCache:

    def __init__(self, capacity: int):
       self.capacity = capacity
       self.size = 0
       self.cache = dict()
       self.ll = LinkedList()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.ll.remove(self.cache[key])
        self.ll.append_left(node)

        return node.val


    def put(self, key: int, value: int) -> None:
        if self.get(key) != -1:
            self.cache[key].val = value
            return

        if self.ll.size == self.capacity:
            old_node = self.ll.pop()
            del self.cache[old_node.key]
        
        new_node = ListNode(key)
        new_node.val = value
        self.ll.append_left(new_node)
        self.cache[key] = new_node

