# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        
        leave1 = []
        leave2 = []

        def findLeaves (node , leave):
            if node is None:
                return
            
            if node.left is None and node.right is None:
                leave.append(node.val)
                return
            
            findLeaves(node.left, leave)
            findLeaves(node.right, leave)


        findLeaves(root1 , leave1)
        findLeaves(root2 , leave2)


        return leave1 == leave2