# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        q = deque()
        def dfs(n: Optional[TreeNode]):
            if not n:
                return
            dfs(n.right)
            q.append(n)
            dfs(n.left)

        dfs(root)
        while len(q) > k:
            q.popleft()
        
        return q[0].val
