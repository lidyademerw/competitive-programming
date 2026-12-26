# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        def dfs(root,isleft,path):
            if root is None:
                return path-1
            if isleft:
                path=max(path,dfs(root.right,False,path+1), dfs(root.left,True,1))
            else:
                path=max(path,dfs(root.left,True,path+1),dfs(root.right,False,1))

            return path
        return max(dfs(root,True,0),dfs(root,False,0))
        