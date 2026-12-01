# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        if not root.left and not root.right: return True

        if not root.left or not root.right:
            child = root.left if root.left else root.right
            return not child.left and not child.right
        
        if not self.isBalanced(root.left) or not self.isBalanced(root.right):
            return False
        
        def getHeight(r: Optional[TreeNode]) -> int:
            if not r: return 0
            if not r.left and not r.right: return 1
            return 1 + max(getHeight(r.left), getHeight(r.right))
        
        return abs(getHeight(root.left) - getHeight(root.right)) < 2