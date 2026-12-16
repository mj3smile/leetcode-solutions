class Node:
    def __init__(self, key = -1, val = -1):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.items = dict()
        self.lru_head = Node()
        self.lru_tail = Node()
        self.lru_head.next = self.lru_tail
        self.lru_tail.prev = self.lru_head

    def get(self, key: int) -> int:
        if key not in self.items:
            return -1
        self.touch(key)
        # print("get", key, self.printlru())
        return self.items[key].val

    def put(self, key: int, value: int) -> None:
        if key not in self.items:
            self.items[key] = self.items.get(key, Node(key=key, val=value))
            if len(self.items) > self.capacity:
                self.pop_lru()

        self.items[key].val = value
        self.touch(key)
        # print("put", key, self.printlru())
    
    def printlru(self):
        arr = list()
        curr = self.lru_head.next
        while curr != self.lru_tail:
            arr.append(curr.key)
            curr = curr.next
        return arr

    def touch(self, key):
        if key not in self.items:
            return
        
        node = self.items[key]
        if node.prev == self.lru_head and node.next == self.lru_tail:
            return
        
        if node.prev and node.next:
            node.prev.next = node.next
            node.next.prev = node.prev

        node.next = self.lru_tail
        node.prev = self.lru_tail.prev

        self.lru_tail.prev.next = node
        self.lru_tail.prev = node
    
    def pop_lru(self):
        pop_target = self.lru_head.next
        if pop_target == self.lru_tail:
            return
        
        self.lru_head.next = pop_target.next
        self.lru_head.next.prev = self.lru_head
        pop_target.next, pop_target.prev = None, None
        del self.items[pop_target.key]
    