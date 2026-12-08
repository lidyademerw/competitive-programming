class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def helper(weights,capacity):
            day=1
            load=0
            for i in weights:
                if load + i<=capacity:
                    load=load+i
                else:
                    day+=1
                    load=i
            return day
        low=max(weights)
        high=sum(weights)
        while low<=high:
            mid=(low + high)//2
            day=helper(weights,mid)
            if day<=days:
                high=mid-1
            else:
                low=mid+1
        return low