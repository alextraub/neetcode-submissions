# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []

        cur = root

        while cur:
            stack.append(cur)
            cur = cur.left
        
        i = 1
        while i < k:
            node = stack.pop()
            i += 1
            
            if node.right:
                node = node.right
                while node:
                    stack.append(node)
                    node = node.left
        

        return stack[-1].val