class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        n=len(nums)
        target=n-k
        def quickselect(low,high):
            pivot=nums[(low+high)//2]
            l=low
            r=high
            while l<=r:
                while nums[l]<pivot:
                    l+=1
                while nums[r]>pivot:
                    r-=1
                if l<=r:
                    nums[l],nums[r]=nums[r],nums[l]
                    l+=1
                    r-=1
            if target<=r:
                return quickselect(low,r)  
            if target>=l:
                return quickselect(l,high)  
            return nums[target]
        return quickselect(0,n-1)

    
       
    