# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def getHeightSegments(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.getHeightSegments(root.left), self.getHeightSegments(root.right))
        

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        return max(self.getHeightSegments(root.left) + self.getHeightSegments(root.right), self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))