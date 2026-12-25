# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def ancestor(root):
            if root is None or root==p or root==q:
                return root
            left=ancestor(root.left)
            right=ancestor(root.right)
            if left and right:
                return root
            if left:
                return left 
            if right:
                return right
        return ancestor(root)
               

        