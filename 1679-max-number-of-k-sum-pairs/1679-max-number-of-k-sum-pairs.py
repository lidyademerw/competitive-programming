class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        x=defaultdict(int)
        res=0
        for i in nums:
            diff=k-i
            if x[diff]>0:
                res+=1
                x[diff]-=1
            else:
                x[i]+=1

        return res
