# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        q=deque([root])
        ans=[]
        if root is None:
            return 0
        while q:
            res=[]
            for i in range(len(q)):
                x=q.popleft()
                res.append(x.val)
                if x.left:
                    q.append(x.left)
                if x.right:
                    q.append(x.right)
            ans.append(sum(res))
        y=max(ans)
        return ans.index(y) +1

