class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def helper(piles,speed):
            total=0
            for i in piles:
                total+=math.ceil(i/speed)
            return total
        low=1
        high=max(piles)
        while low<=high:
            mid=(low+high)//2
            total=helper(piles,mid)
            if total<=h:
                high=mid-1
            else:
                low=mid+1
        return low
            

       
        