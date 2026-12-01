# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: TreeNode, pathMax):
            good = 1 if node.val >= pathMax else 0
            left = 0 if not node.left else dfs(node.left, max(pathMax, node.val))
            right = 0 if not node.right else dfs(node.right, max(pathMax, node.val))

            return good + left + right
        
        return dfs(root, float("-inf"))
