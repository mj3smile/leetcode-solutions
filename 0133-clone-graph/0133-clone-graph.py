"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        queue = deque()
        queue.append(node)

        clones = dict()
        adjacents = dict()
        originals = dict()
        while queue:
            for _ in range(len(queue)):
                n = queue.popleft()
                if n not in clones:
                    clones[n.val] = Node(n.val)
                if n not in originals:
                    originals[n.val] = n

                for i in n.neighbors:
                    if i.val not in clones:
                        queue.append(i)
        
        for val, n in originals.items():
            for i in n.neighbors:
                clones[val].neighbors.append(clones[i.val])
        
        return clones[node.val]