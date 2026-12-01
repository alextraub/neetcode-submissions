# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return TreeNode(val)
        
        cur = root
        while cur:
            if cur.val < val and not cur.right:
                cur.right = TreeNode(val)
                break
            
            if cur.val > val and not cur.left:
                cur.left = TreeNode(val)
                break
            
            cur = cur.right if cur.val < val else cur.left

        return root
        