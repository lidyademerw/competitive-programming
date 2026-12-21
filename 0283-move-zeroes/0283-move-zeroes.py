class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        p1=0
        p2=0
        n=len(nums)
        while p1 <n and p2 <n:
            if nums[p1]!=0:
                nums[p1],nums[p2]=nums[p2],nums[p1]
                p2+=1
            p1+=1
        return nums

        
            

