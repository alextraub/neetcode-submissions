# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        q = deque([(root, root.val)])
        count = 0

        while q:
            node, pathMax = q.popleft()

            if node.val >= pathMax:
                count += 1
            
            if node.left:
                q.append((node.left, max(pathMax, node.val)))
            if node.right:
                q.append((node.right, max(pathMax, node.val)))
            


        return count