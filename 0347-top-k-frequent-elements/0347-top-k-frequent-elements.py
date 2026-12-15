class Heap:
    def __init__(self, items = None):
        self.items = [[]]
        if items != None and len(items) > 0:
            for i in items:
                self.push(i)
    
    def push(self, item):
        self.items.append(item)
        index = len(self.items) - 1
        root = self.root_index(index)
        while root >= 1 and self.items[root][0] > self.items[index][0]:
            self.items[root], self.items[index] = self.items[index], self.items[root]
            index = root
            root = self.root_index(index)
    
    def pop(self):
        if len(self.items) == 1:
            return None
        if len(self.items) == 2:
            return self.items.pop()

        popped = self.items[1]
        self.items[1] = self.items.pop()

        index = 1
        left, right = self.left_child_index(index), self.right_child_index(index)
        n = len(self.items)
        while (left < n and self.items[index][0] > self.items[left][0]) or (right < n and self.items[index][0] > self.items[right][0]):
            if right >= n or self.items[right] > self.items[left]:
                self.items[index], self.items[left] = self.items[left], self.items[index]
                index = left
            else:
                self.items[index], self.items[right] = self.items[right], self.items[index]
                index = right
            left, right = self.left_child_index(index), self.right_child_index(index)
        
        return popped
    
    def root_index(self, i):
        return i // 2
    
    def left_child_index(self, i):
        return 2 * i
    
    def right_child_index(self, i):
        return 2 * i + 1

    def get(self):
        return self.items[1:]
    
    def len(self):
        return len(self.items) - 1
            

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        heap = Heap()
        for item, fr in freq.items():
            heap.push([fr, item])
            if heap.len() > k:
                heap.pop()
        
        result = list()
        for _, i in heap.get():
            result.append(i)
        
        return result

