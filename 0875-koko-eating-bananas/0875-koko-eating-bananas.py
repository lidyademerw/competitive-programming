class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def helper(val):
            res=0
            for i in piles:
                res+=ceil(i/val)
            return res
        low=1
        high=max(piles)
        while low<=high:
            mid=(low+high)//2
            total=helper(mid)
            if total<=h:
                high=mid-1
            else:
                low=mid+1
        return low
        
       
        