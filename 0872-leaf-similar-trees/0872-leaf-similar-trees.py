# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        leaf1=[]
        leaf2=[]
        def dfs(root,res):
            if root.left is None and root.right is None:
                res.append(root.val)
            if root.left:
                dfs(root.left,res)
            if root.right:
                dfs(root.right,res)
        dfs(root1,leaf1)
        dfs(root2,leaf2)
        return leaf1==leaf2
