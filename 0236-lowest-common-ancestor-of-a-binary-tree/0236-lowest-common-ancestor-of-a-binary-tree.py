# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root:
            return None

        p_level, q_level = 0, 0
        parents = dict()

        queue = deque()
        queue.append(root)

        level = 1
        while queue:
            for _ in range(len(queue)):
                node = queue.popleft()
                if node == p:
                    p_level = level
                if node == q:
                    q_level = level
                
                if node.left:
                    parents[node.left] = node
                    queue.append(node.left)
                if node.right:
                    parents[node.right] = node
                    queue.append(node.right)
            level += 1
        
        if p_level > q_level:
            for _ in range(p_level - q_level):
                p = parents[p]
        elif q_level > p_level:
            for _ in range(q_level - p_level):
                q = parents[q]
        
        if p == q or parents[p] == q:
            return q
        if parents[q] == p:
            return p

        while p in parents and q in parents and parents[p] != parents[q]:
            p = parents[p]
            q = parents[q]
        
        return parents[p]