# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        result = 0
        found = False

        def pathSum(root):
            if not root:
                return 0
            
            left = pathSum(root.left)
            right = pathSum (root.right)
            
            r = [root.val + left, root.val + right, root.val]
            total = root.val + left + right
            max_total = max(total, max(r))

            nonlocal result, found
            if not found:
                result = max_total
                found = True
            else:
                result = max(result, max_total)
            
            return max(r)
        
        pathSum(root)
        return result